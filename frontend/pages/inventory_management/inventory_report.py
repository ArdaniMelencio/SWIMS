from PySide6.QtWidgets import QWidget, QLabel, QVBoxLayout, QHeaderView, QTableView, QSizePolicy, QScrollArea, QListView, QComboBox, QPushButton, QFileDialog
from PySide6.QtCore import Qt
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader
from PySide6.QtGui import QStandardItemModel, QStandardItem
import csv
import os

class InventoryReportPage(QWidget):
    def __init__(self, services):
        super().__init__()

        self.services = services

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)

        layout.addWidget(self.report_cards())

        self.report_tables()
        self.set_controls()
        self.load_report_cards_data()

        #cards
    def report_cards (self):

        loader = QUiLoader()

        report_dashboard_file = QFile("frontend/pages/inventory_management/ui/reportpage.ui")
        report_dashboard_file.open(QFile.ReadOnly)
        self.report_dashboard = loader.load(report_dashboard_file, self)

        report_dashboard_file.close()

        self.report_dashboard.layout().setSpacing(5)
        self.report_dashboard.layout().setContentsMargins(0, 0, 0, 0)

        return self.report_dashboard
    
    def reload_tables(self):
        self.load_report_cards_data()

    def set_controls (self):
        self.report_filter = self.report_dashboard.findChild(QComboBox, "combobox_report")
        self.export_button = self.report_dashboard.findChild(QPushButton, "export_button")
        self.refresh_button = self.report_dashboard.findChild(QPushButton, "refresh_button")

        self.report_filter.currentTextChanged.connect(self.load_report_cards_data) #to connect combobox choice with data in cards

        self.export_button.clicked.connect(self.export_report)
        self.refresh_button.clicked.connect(self.reload_tables)
    
    #to set up 4 tables in each card
    def report_tables(self):
        self.stock_in_table = self.report_dashboard.findChild(QTableView, "table_stockin")
        self.current_stock_table = self.report_dashboard.findChild(QTableView, "table_current")
        self.stock_pull_table = self.report_dashboard.findChild(QTableView, "table_stockpull")
        self.stock_out_table = self.report_dashboard.findChild(QTableView, "table_stockout")

        report_tables = [
            self.stock_in_table,
            self.current_stock_table,
            self.stock_pull_table,
            self.stock_out_table
        ]

        for table in report_tables:
            if table:
                table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
                table.verticalHeader().setVisible(False)

    #to create models per tables
    def model_creation (self, headers, rows):
        model = QStandardItemModel()
        model.setHorizontalHeaderLabels(headers)

        for row_data in rows:
            items = [ ]

            for value in row_data:
                item = QStandardItem(str(value))
                item.setTextAlignment(Qt.AlignCenter)
                items.append(item)

            model.appendRow(items)
        
        return model
    
    def load_report_cards_data (self):
        
        if self.report_filter:
            period = self.report_filter.currentText() #if user select, use the current selection
        else:
            period == "Weekly Report" #if not, default it to weekly filter

        row_stock_in = self.get_stock_in(period)
        row_current_stock = self.get_current_stock()
        row_stock_pull = self.get_stock_pull(period)
        row_stock_out = self.get_stock_out(period)

        self.stock_in_model = self.model_creation(
            ["Product Name", "Quantity"], row_stock_in
        )

        self.current_stock_model = self.model_creation(
            ["Product Name", "Quantity"], row_current_stock
        )

        self.stock_pull_model = self.model_creation(
            ["Product Name", "Quantity"], row_stock_pull
        )

        self.stock_out_model = self.model_creation(
            ["Product Name", "Quantity"], row_stock_out
        )

        #set each models to respective tables
        self.stock_in_table.setModel(self.stock_in_model)
        self.current_stock_table.setModel(self.current_stock_model)
        self.stock_pull_table.setModel(self.stock_pull_model)
        self.stock_out_table.setModel(self.stock_out_model)

    def get_stock_in(self, period):
        report_map = {
            "Weekly Report": self.services.inventory_management.get_weekly_stock_in,
            "Monthly Report": self.services.inventory_management.get_monthly_stock_in,
        }

        stock_in = report_map.get(period, lambda: [])()

        return [
            [
                item.get("product_name", ""),
                item.get("quantity", 0)
            ]
            for item in stock_in
        ]


    def get_current_stock(self):
        products = self.services.inventory_management.product_inventory()

        rows = []

        for item in products:
            stock_count = (
                (item.get("stock_in") or 0)
                - (item.get("stock_out") or 0)
            )

            rows.append([
                item.get("product_name", ""),
                stock_count
            ])

        return rows


    def get_stock_pull(self, period):
        report_map = {
            "Weekly Report": self.services.inventory_management.get_weekly_stock_pull,
            "Monthly Report": self.services.inventory_management.get_monthly_stock_pull,
        }

        stock_pull = report_map.get(period, lambda: [])()

        return [
            [
                item.get("product_name", ""),
                item.get("quantity", 0)
            ]
            for item in stock_pull
        ]


    def get_weekly_stock_pull(self):
        return self._get_stock_pull_report(
            "/inventory/stockpull/get_weekly"
        )

    def get_monthly_stock_pull(self):
        return self._get_stock_pull_report(
            "/inventory/stockpull/get_monthly"
        )


    def get_stock_out(self, period):
        stock_out = self.services.inventory_management.stock_out_report(period)

        rows = []

        for item in stock_out:
            rows.append([
                item.get("product_name", ""),
                item.get("quantity", 0)
            ])

        return rows
    
    def unique_file_path (self, file_path):

        if not file_path.endswith(" .csv"):
            file_path += ".csv"

        if not os.path.exists(file_path):
            return file_path
        
        file_name, file_extension = os.path.splitext(file_path)
        counter = 2

        new_file_path = f"{file_name}_{counter}{file_extension}"

        while os.path.exists(new_file_path):
            counter+=1
            new_file_path = f"{file_name}_{counter}{file_extension}"
        
        return new_file_path
    
    def export_report (self):
        if self.report_filter:
            period = self.report_filter.currentText()
        else:
            period = "Weekly Report"

        clean_period = period.lower().replace(" ", "_")

        file_path, _ = QFileDialog.getSaveFileName(
            self, 
            "Export Inventory Report",
            f"inventory_report_{clean_period}.csv",
            "CSV Files (*.csv)"
        )

        if not file_path:
            return
        
        file_path = self.unique_file_path(file_path)
        
        with open (file_path, "w", newline="", encoding="utf-8") as file: #opens a file named "file"
            write = csv.writer(file) #creates a csv writer

            write.writerow([f"Inventory Report - {period}"]) #writes the title at the top of csv file
            write.writerow([]) #writes a blank line used as spacing

            self.model_writing_to_csv(write, "Stock In", self.stock_in_model)
            self.model_writing_to_csv(write, "Current Stock", self.current_stock_model)
            self.model_writing_to_csv(write, "Stock Pull", self.stock_pull_model)
            self.model_writing_to_csv(write, "Stock Out", self.stock_out_model)

    def model_writing_to_csv (self, write, title, model):
        #writes the table title e.g.,"Stock In"
        write.writerow([title])

        #fetch table headers
        table_headers = []

        for columns in range (model.columnCount()):
            header = model.headerData(columns, Qt.Horizontal)
            table_headers.append(header)

        #to write headers in csv
        write.writerow(table_headers)

        #fetch rows from model

        for rows in range(model.rowCount()):
            row_data = []

            #get all values in column for the row

            for columns in range (model.columnCount()):
                items = model.item(rows, columns)

                if items:
                    row_data.append(items.text())
                else:
                    row_data.append("")
        
            #to write rows in csv
            write.writerow(row_data)
        write.writerow([])

                            
            

        
    




        