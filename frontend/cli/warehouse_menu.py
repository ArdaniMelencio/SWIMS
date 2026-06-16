from shared.schemas import CreateWarehouse

def warehouse_menu(self):
        
        def create_warehouse(self):
            
            request = CreateWarehouse(
                address=input("Enter Address: "),
                contact=input("Enter Contact: ")
            )
            print(request.model_dump())
            input()
            result = self.session.post(
                url = self.url + "/system/warehouse/create",
                json = request.model_dump()
            ).json()
            
            input(result)
        
        def read_warehouse(self):
            
            result = self.session.get(
                url = self.url + "/system/warehouse/read"
            ).json()
            
            input(result)
        
        def update_warehouse(self):
            
            id      = int(input("Enter id: "))
            address = input("Enter new address: ") 
            contact = input("Enter new contact: ")
            result = self.session.post(
                url = self.url + "/system/warehouse/update",
                json = {
                    "id"      : id,
                    "address" : address if address != "" else None,
                    "contact" : contact if contact != "" else None
                }
            ).json()
            
            input(result)
        
        def delete_warehouse(self):
            
            id  = int(input("Enter id: "))
            
            result = self.session.post(
                url = self.url + "/system/warehouse/delete",
                json = {
                    "id" : id
                }
            ).json()
            
            input(result)


        menu = [
            "Create",
            "View All",
            "Update Data",
            "Delete",
            "Exit"
            ]
        
        selection = [
            create_warehouse,
            read_warehouse,
            update_warehouse,
            delete_warehouse
        ]
        
        self.nav(menu_name="Warehouse", texts = menu, functions = selection)