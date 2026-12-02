
"""Order Management for the Restaurant System."""


class Order:
    """Class to manage all customer orders."""

    def __init__(self):
        """Initialize an empty collection of orders."""
        self.orders = []
        self.next_order_number = 1

    def place_order(self, menu):
        """Create and place a new customer order."""
        if not menu.items:
            print("No menu items available.")
            return False

        order_number = self.next_order_number
        order_items = []

        print("\n========== PLACE NEW ORDER ==========")
        print(f"Order #{order_number}")

        while True:
            menu.show_menu()

            try:
                choice = int(input("\nEnter your order: "))

                if choice < 1 or choice > len(menu.items):
                    print("Invalid menu selection.")
                    continue

                selected_item = menu.items[choice - 1]
                quantity = int(input("Enter quantity: "))

                if quantity <= 0:
                    print("Quantity must be greater than zero.")
                    continue

                order_items.append({
                    "item": selected_item,
                    "quantity": quantity
                })

            except ValueError:
                print("Invalid input. Please enter a valid number.")
                continue

            while True:
                add_another = input(
                    "\nAdd another item? [Y/N]: "
                ).strip().upper()

                if add_another == "Y":
                    break

                elif add_another == "N":
                    total = sum(
                        entry["item"].get_price() * entry["quantity"]
                        for entry in order_items
                    )

                    new_order = {
                        "order_number": order_number,
                        "items": order_items,
                        "total": total,
                        "status": "Pending"
                    }

                    self.orders.append(new_order)
                    self.next_order_number += 1

                    print("\nOrder successfully placed!")
                    self.show_order(order_number)

                    return True

                else:
                    print("Invalid choice. Please enter Y or N.")

    def find_order(self, order_number):
        """Find an order using its order number."""
        for order in self.orders:
            if order["order_number"] == order_number:
                return order

        return None

    def show_order(self, order_number):
        """Display the details of a specific order."""
        order = self.find_order(order_number)

        if order is None:
            print("Order not found.")
            return False

        print("\n========== ORDER DETAILS ==========")
        print(f"Order #{order['order_number']}")
        print(f"Status: {order['status']}")

        for entry in order["items"]:
            item = entry["item"]
            quantity = entry["quantity"]
            subtotal = item.get_price() * quantity

            print(
                f"{item.get_name():<20} "
                f"x{quantity:<5} "
                f"PHP {subtotal:.2f}"
            )

        print("-----------------------------------")
        print(f"Total: PHP {order['total']:.2f}")

        return True

    def show_all_orders(self):
        """Display all customer orders."""
        if not self.orders:
            print("No orders available.")
            return

        for order in self.orders:
            self.show_order(order["order_number"])

    def show_pending_orders(self):
        """Display all pending customer orders."""
        pending_orders = [
            order for order in self.orders
            if order["status"] == "Pending"
        ]

        if not pending_orders:
            print("\nNo pending orders available.")
            return

        print("\n========== PENDING ORDERS ==========")

        for order in pending_orders:
            self.show_order(order["order_number"])

    def cancel_order(self):
        """Cancel an existing pending order."""
        pending_orders = [
            order for order in self.orders
            if order["status"] == "Pending"
        ]

        if not pending_orders:
            print("\nNo pending orders available to cancel.")
            return False

        # Display pending order numbers.
        print("\n========== CANCEL ORDER ==========")
        print("Pending Order Numbers:")

        for order in pending_orders:
            print(f"Order #{order['order_number']}")

        try:
            order_number = int(
                input("\nEnter the order number to cancel: ")
            )

        except ValueError:
            print("Invalid input. Please enter a valid order number.")
            return False

        order = self.find_order(order_number)

        if order is None or order["status"] != "Pending":
            print("Invalid order number or order is not pending.")
            return False

        # Ask for cancellation confirmation.
        confirmation = input(
            f"\nAre you sure you want to cancel Order "
            f"#{order_number}? [Y/N]: "
        ).strip().upper()

        if confirmation == "Y":
            order["status"] = "Cancelled"
            print(f"\nOrder #{order_number} has been cancelled.")
            return True

        elif confirmation == "N":
            print("\nOrder cancellation aborted.")
            return False

        else:
            print("Invalid choice. Please enter Y or N.")
            return False
