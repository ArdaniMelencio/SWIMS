from sqlalchemy import func
from backend.db.models import BundleInstance, Customer, Employee, Order, OrderItem, Product
from backend.db.session_helper import get_session
from backend.server import first_start, require_login, start_server
from shared.log_handler import set_level
import sys, os

use_memory, use_sqlite = False, False

def main():
    if not first_start():
        require_login()
    
    start_server(use_memory, use_sqlite)

    actions = {
        "1": product_menu,
        "2": order_menu,
        "3": employee_menu,
    }

    while True:
        clear()
        print("\n--- Main Menu ---")
        for i, x in enumerate(
            ["Product Menu", "Order Menu", 
             "Employees Menu", "Exit"],
            start=1
        ):
            print(f"{i}. {x}")

        choice = input("Select: ")

        action = actions.get(choice)

        if action:
            action()
        elif choice == "4":
            print("\nExiting CLI...\n")
            break
        else:
            print("Invalid option")

############ FUNCTIONS #################

def product_menu():
    actions = {
        "1": view_inventory,
        "2": add_product,
        "3": delete_product
    }
    
    while True:
        clear()
        print("\n--- Product Menu ---")
        for i, x in enumerate(
            ["View Inventory", "Create Product", "Delete Product", "Return"],
            start=1
        ):
            print(f"{i}. {x}")
            
        choice = input("\nSelect: ")
        action = actions.get(choice)
        
        if action:
            action()
            input("\nPress ENTER to continue...")
        elif choice == "4":
            return
        else:
            print("Invalid option")

def order_menu():
    actions = {
        "1": view_customers,
        "2": view_orders,
        "3": create_order
    }
    
    while True:
        clear()
        print("\n--- Order Menu ---")
        for i, x in enumerate(
            ["View Customers", "View Orders", "Create Order", "Return"],
            start=1
        ):
            print(f"{i}. {x}")
            
        choice = input("\nSelect: ")
        action = actions.get(choice)
        
        if action:
            action()
            input("\nPress ENTER to continue...")
        elif choice == "4":
            return
        else:
            print("Invalid option")
    

def employee_menu():
    pass

def view_inventory():
    
    print("\n--- INVENTORY ---\n")
    with get_session() as session:
        
        # Easy CRUD
        products = session.query(Product).all()
        # ================================================================= #
        # SQL EQUIVALENT QUERY                                              #
        # ================================================================= #
        # SELECT * FROM product                                             #
        # ================================================================= #

        print("┌────────────────────┬────────────────────────┬─────────────────────────────────────┬───────────┬────────┐")
        print("│         SKU        │          name          │             description             │ category  │ price  │")
        print("├────────────────────┼────────────────────────┼─────────────────────────────────────┼───────────┼────────┤")
        
        for product in products:
            if len(product.product_name) < 24:
                prod_name = product.product_name 
            else: prod_name = product.product_name[:21] + "..."
            
            if product.description: 
                if len(product.description) < 37:
                    description = product.description 
                else: description = product.description[:34] + "..."
            else:
                description = "None"
            
            print(f"│{product.stock_keeping_unit if product.status == "Active" else product.stock_keeping_unit+"[INACTIVE]":^20}│{prod_name:^24}│{description:^37}│{product.category:^11}│{product.unit_price:^8.2f}│")
        print("└────────────────────┴────────────────────────┴─────────────────────────────────────┴───────────┴────────┘")
            
        # Medium CRUD
        results = session.query(
            Product.stock_keeping_unit,
            Product.status,
            Product.unit_price,
            func.sum(OrderItem.product_quantity).label("total_sold")
        ).join(
            OrderItem
        ).group_by(
            Product.stock_keeping_unit, Product.product_name
        ).order_by(
            func.sum(OrderItem.product_quantity).desc()
        )
        # ================================================================= #
        # SQL EQUIVALENT QUERY                                              #
        # ================================================================= #
        # SELECT                                                            #
        #   product.stock_keeping_unit,                                     #
        #   product.status,                                                 #
        #   product.unit_price,                                             #
        #   SUM(order_item.product_quantity) AS total_sold                  #
        # FROM product                                                      #
        # JOIN order_item ON product.id = order_item.product_id             #
        # GROUP BY product.stock_keeping_unit, product.product_name         #
        # ORDER BY SUM(order_item.product_quantity) DESC;                   #
        # ================================================================= #
        
        print()
        print("┌────────────────────┬─────────────┬─────────────┐")
        print("│        SKU         │    price    │ amount sold │")
        print("├────────────────────┼─────────────┼─────────────┤")
        for result in results:
            print(f"│{result.stock_keeping_unit if result.status=="Active" else result.stock_keeping_unit+"[INACTIVE]":^20}│{result.unit_price:^13.2f}│{result.total_sold:^13}│")
        print("└────────────────────┴─────────────┴─────────────┘")
        
        # Hard CRUD
        results = session.query(
            Product.stock_keeping_unit,
            Product.product_name,
            func.sum(OrderItem.product_quantity).label("total_sold"),
            
            # Compare to avg
            func.avg(func.sum(OrderItem.product_quantity)).over().label("avg_sold"),
            
            # Difference
            (
                func.sum(OrderItem.product_quantity) - 
                func.avg(func.sum(OrderItem.product_quantity)).over()
            ).label("diff_avg"),
            
            # Percentage 
            (
                func.sum(OrderItem.product_quantity) / 
                func.nullif(func.avg(func.sum(OrderItem.product_quantity)).over(), 1)
            ).label("ratio_to_avg"),
        ).join(
            Product
        ).group_by(
            Product.stock_keeping_unit, Product.product_name
        ).order_by(
            func.sum(OrderItem.product_quantity).desc()
        ).all()
        # ================================================================= #
        # SQL EQUIVALENT QUERY                                              #
        # ================================================================= #
        # SELECT                                                            #
        #     product.stock_keeping_unit,                                   #
        #     product.product_name,                                         #
        #     SUM(order_item.product_quantity) AS total_sold,               #
        #                                                                   #
        #     -- Window function: average (same query, no subquery!)        #
        #     AVG(SUM(order_item.product_quantity)) OVER() AS avg_sold,     #
        #                                                                   #
        #     -- Difference from average                                    #
        #     SUM(order_item.product_quantity) -                            #
        #     AVG(SUM(order_item.product_quantity)) OVER() AS diff_avg,     #
        #                                                                   #
        #     -- Ratio to average                                           #
        #     SUM(order_item.product_quantity) /                            #
        #     NULLIF(AVG(SUM(order_item.product_quantity)) OVER(), 1)       #
        #          AS ratio_to_avg                                          #
        #                                                                   #
        # FROM product                                                      #             
        # JOIN order_item ON product.id = order_item.product_id             #                                                      
        #                                                                   # 
        # GROUP BY                                                          #          
        #     product.stock_keeping_unit,                                   #                                 
        #     product.product_name                                          #                         
        #                                                                   # 
        # ORDER BY                                                          #          
        #     SUM(order_item.product_quantity) DESC;                        #
        # ================================================================= #
        
        avg = results[0].avg_sold
        print()
        print(f"Average Sold: {avg}")
        print("┌────────────────────┬────────────────────┬────────────────────┐")
        print("│        SKU         │   Diff from Avg    │   Ratio from Avg   │")
        print("├────────────────────┼────────────────────┼────────────────────┤")
        for result in results:
            print(f"│{result.stock_keeping_unit:^20}│{result.diff_avg:^20}│{result.ratio_to_avg:^20.2f}│")
        print("└────────────────────┴────────────────────┴────────────────────┘")

def add_product():
    """
    SQL QUERY:
    INSERT INTO product (stock_keeping_unit, product_name, description, category, unit_price, status) VALUES ('SKU123', 'Widget', 'SKINCARE', 9.99)"""
    
    print("\n--- ADD PRODUCT ---")
    with get_session() as session:
        session.add(
            Product(stock_keeping_unit=input("Enter SKU: "),
                    product_name=input("Enter Product Name: "),
                    description=input("Add description: "),
                    category=input("Add category: "),
                    unit_price=float(input("Product price: ")),
                    status="Active"
            )
        )

def delete_product():
    
    print("\n--- DELETE PRODUCT ---")
    print("Current SKUs: ")
    with get_session() as session:
        
        for product in session.query(Product).all():
            print(f"{product.stock_keeping_unit:<15}-- Status: {product.status}")
            
        sku = input("Enter SKU to delete: ").split()[0]
        
        if sku == "":
            return
        
        selected = session.query(Product).filter(Product.stock_keeping_unit == sku)
        
        while True:
            match input("Soft Delete? [Y/N]").upper():
                case "Y":
                    selected.update({'status':'Inactive'})
                    break
                case "N":
                    selected.delete()
                    break
                case _:
                    print("Invalid Answer")

def view_customers():
    print("\n--- CUSTOMERS ---")
    with get_session() as session:
        for customer in session.query(Customer).all():
            print("Customer:", customer.customer_name)
            print(" - Orders:", len(customer.order))
            count = 0
            for order in customer.order:
                for order_item in order.order_item:
                    count += order_item.product_quantity
            print("    - Item count: ", count)

def view_orders():
    print("\n--- ORDERS ---")
    with get_session() as session:
        for order in session.query(Order).all():
            print("Order ID:", order.order_id)
            print(" - Order Items")
            for order_item in order.order_item:
                print("    - Item: ", order_item.stock_keeping_unit, " QTY: ", order_item.product_quantity)

def create_order():
    print("\n--- CREATE ORDER ---")
    
    with get_session() as session:
        customer_list = session.query(Customer).all()
        _ = [print(f"ID: {customer.customer_id:<5}│ Name: {customer.customer_name}") for customer in customer_list]
        
        selected = int(input("Create new order as customer [enter ID]: "))
        
        if not selected in [customer.customer_id for customer in customer_list]:
            match input("Customer does not exist, do you want to create? [Y/N]").upper():
                case 'Y':
                    create_customer(selected)
                case _:
                    print("Returning to Order Menu")
                    return
        
        order_items = []
        while True:
            print("Available Bundles: ")
            _ = [print(f"{bundle.bundle_id:<20} = {bundle.bundle_name}") for bundle in session.query(BundleInstance).filter(BundleInstance.status == "Active").all()]
            print("Available Products: ")
            _ = [print(f"{product.stock_keeping_unit:<20} = {product.product_name}") for product in session.query(Product).filter(Product.status == "Active").all()]
            
            order = Order(
                platform_id=1,
                shipping_fee=0,
                customer_id=selected,
                total_amount=0
            )
            
            entry = input("Selected product: ")
            selected_stock = session.query(Product).filter(Product.stock_keeping_unit==entry).one() or session.query(BundleInstance).filter(BundleInstance.bundle_id==int(entry)).one()
            qty = int(input("Quantity of order: "))
            
            added = (qty * (selected_stock.unit_price or selected_stock.bundle_price))
            total = (added - (selected_stock.discount * added)) if 'discount' in selected_stock.__dict__ else added
            
            order_items.append(OrderItem(
                stock_keeping_unit=selected_stock.stock_keeping_unit,
                product_quantity=qty,
                order_price=selected_stock.unit_price,
                order_id=order.order_id,
                total_price=total
            ))
            
            order.total_amount += total
            
            match input("Do you want to add more? [Y/N]: "):
                case 'Y':
                    continue
                case _:
                    break
        
        
        order.order_item = order_items   
        session.add(order)
        
    
def create_customer(id: int):
    print("\n--- ADD CUSTOMER ---")
    
    with get_session() as session:
        
        customer = Customer( 
            customer_name=input("Enter name: "),
            customer_address=input("Enter address: "),
            contact_number=int(input("Enter contact no.: "))
        )
        
        if id:
            customer.customer_id = id
        
        session.add(customer)
        

def add_employee():
    print("\n--- ADD EMPLOYEE ---")
    with get_session() as session:
        session.add(
            Employee(
                employee_id=input("Enter ID: "),
                employee_name=input("Enter name: "),
                email=input("Enter email: "),
                number=int(input("Enter number: ")),
                role_id=1
            )
        )
    pass

def view_employees():
    print("\n--- EMPLOYEES ---")
    pass

######################################

############### HELPER ###############

def clear():
    if 'nt' in os.name:
        os.system("cls")
    else:
        os.system("clear")

if __name__ == "__main__":
    use_memory = False

    if "--memory" in sys.argv:
        use_memory = True

    if "--debug" in sys.argv:
        set_level(debug_mode=True)
    
    if '--test-mode' in sys.argv:
        use_sqlite = True

    main()
