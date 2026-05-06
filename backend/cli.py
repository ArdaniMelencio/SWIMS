from backend.server import first_start, require_login, launch_engine, get_engine, CONFIG_URL
from shared.log_handler import set_level
import sys

def main(use_memory):
    if not first_start():
        require_login()
    
    launch_engine(CONFIG_URL, use_memory=use_memory)

    actions = {
        "1": view_inventory,
        "2": add_product,
        "3": add_order,
        "4": add_employee,
        "5": view_employees,
    }

    while True:
        print("\n--- Main Menu ---")
        for i, x in enumerate(
            ["View Inventory", "Add Product", 
             "Add Order of Product", "Add Employee", 
             "View Employees", "Exit"],
            start=1
        ):
            print(f"{i}. {x}")

        choice = input("Select: ")

        action = actions.get(choice)

        if action:
            action()
        elif choice == "6":
            print("\nExiting CLI...\n")
            break
        else:
            print("Invalid option")

############ FUNCTIONS #################

def view_inventory():
    print("\n--- INVENTORY ---")
    pass

def add_product():
    print("\n--- ADD PRODUCT ---")
    pass

def add_order():
    print("\n--- ADD ORDER ---")
    pass

def add_employee():
    print("\n--- ADD EMPLOYEE ---")
    pass

def view_employees():
    print("\n--- EMPLOYEES ---")
    pass

######################################

if __name__ == "__main__":
    use_memory = False

    if "--memory" in sys.argv:
        use_memory = True

    if "--debug" in sys.argv:
        set_level(debug_mode=True)

    main(use_memory)