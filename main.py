"""Main Menu for the Rina's Ordering System."""

from menu import Menu
from order import Order
from bill import Bill


# Shared order manager for the entire application.
order_manager = Order()


def main():
    """Main function to run the restaurant system."""

    while True:
        print("\n=== Welcome to the Rina's Ordering System ===")
        print("1. Menu Management")
        print("2. Order Management")
        print("3. Generate Bill")
        print("4. Exit")

        try:
            choice = int(input("Enter your choice (1-4): "))

            if choice < 1 or choice > 4:
                print("***Please enter a number between 1 and 4.***")

            elif choice_handler(choice):
                break

        except ValueError:
            print("***Invalid input. Please enter a valid number.***")


def choice_handler(choice):
    """Handle the user's choice from the main menu."""

    if choice == 1:
        menu_management()
        return False

    elif choice == 2:
        order_management()
        return False

    elif choice == 3:
        print()
        generate_bill()
        return False

    elif choice == 4:
        print("Exiting the system. . . Goodbye!")
        return True

    return False


def menu_management():
    """Show the Menu Management options until the user goes back."""

    menu = Menu()
    menu.load_from_file("data/menu_items.txt")

    while True:
        print("\n=== Menu Management ===")
        print("1. View Menu Items")
        print("2. Add Menu Item")
        print("3. Update Menu Item")
        print("4. Delete Menu Item")
        print("5. Back")

        try:
            menu_choice = int(input("Enter your choice (1-5): "))

        except ValueError:
            print("***Please enter a valid number.***")
            continue

        if menu_choice == 1:
            print()
            print("=== Menu Items ===")
            menu.show_menu()

        elif menu_choice == 2:
            name = input("Enter the name of the new item: ")

            try:
                price = float(
                    input("Enter the price of the new item: ")
                )

                if price < 0:
                    print("***Price cannot be negative.***")
                    continue

                category = input(
                    "Enter the category (e.g. Main Course, Drink): "
                )
                description = input("Enter a short description: ")

                menu.add_item(name, price, category, description)

                print()
                print(
                    f"=== Added {name} - PHP {price:.2f} "
                    "to the menu. ==="
                )

                menu.save_to_file("data/menu_items.txt")

            except ValueError:
                print("***Invalid price. Please enter a valid number.***")

        elif menu_choice == 3:
            print()
            print("=== Update Menu Item ===")
            menu.show_menu()

            try:
                number = int(
                    input("Enter the item number to update: ")
                )

                new_price = float(
                    input("Enter the new price: ")
                )

                if new_price < 0:
                    print("***Price cannot be negative.***")

                elif menu.update_item(number, new_price):
                    print()
                    print(
                        f"=== Updated item {number} "
                        f"to PHP {new_price:.2f}. ==="
                    )

                    menu.save_to_file("data/menu_items.txt")

                else:
                    print("***Invalid item number. Please try again.***")

            except ValueError:
                print("***Please enter valid numbers.***")

        elif menu_choice == 4:
            print()
            print("=== Delete Menu Item ===")
            menu.show_menu()

            try:
                number = int(
                    input("Enter the item number to delete: ")
                )

                if menu.delete_item(
                    number,
                    "data/menu_items.txt"
                ):
                    print(
                        f"=== Item {number} has been deleted. ==="
                    )

                else:
                    print("***Invalid item number. Please try again.***")

            except ValueError:
                print("***Please enter a valid number.***")

        elif menu_choice == 5:
            break

        else:
            print("***Please enter a number between 1 and 5.***")


def order_management():
    """Handle the restaurant's order management menu."""

    menu = Menu()
    menu.load_from_file("data/menu_items.txt")

    while True:
        print("\n=== Order Management ===")
        print("1. View Menu Items")
        print("2. Place a New Order")
        print("3. View Orders")
        print("4. Cancel an Order")
        print("5. Back")

        try:
            order_choice = int(
                input("Enter your choice (1-5): ")
            )

        except ValueError:
            print("*** Invalid input. Please enter a valid number. ***")
            continue

        if order_choice == 1:
            print("\n=== Menu Items ===")
            menu.show_menu()

        elif order_choice == 2:
            if order_manager.place_order(menu):
                print("Order placed successfully.")

        elif order_choice == 3:
            order_manager.show_pending_orders()

        elif order_choice == 4:
            order_manager.cancel_order()

        elif order_choice == 5:
            print("Returning to main menu...")
            break

        else:
            print("*** Invalid choice. Please select from 1 to 5. ***")


def generate_bill():
    """Handle payment and order history."""

    bill = Bill()

    while True:
        print("\n========== GENERATE BILL ==========")
        print("1. Make a Payment")
        print("2. Order History")
        print("3. Exit")

        try:
            choice = int(input("Enter your choice (1-3): "))

        except ValueError:
            print("*** Invalid input. Please enter a valid number. ***")
            continue

        if choice == 1:
            bill.make_payment(order_manager)

        elif choice == 2:
            bill.show_order_history()

        elif choice == 3:
            print("Returning to main menu...")
            break

        else:
            print("*** Please select from 1 to 3. ***")


if __name__ == "__main__":
    main()