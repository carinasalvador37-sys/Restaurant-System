
"""Bill and Payment Management for the Restaurant System."""

from datetime import datetime
import os
import re


class Bill:
    """Class to manage customer payments and bill history."""

    def __init__(self):
        """Initialize the bill manager."""
        self.history_file = "data/bill_history.txt"

    def show_available_orders(self, order_manager):
        """Display pending orders and their total amounts."""
        pending_orders = [
            order for order in order_manager.orders
            if order["status"] == "Pending"
        ]
    
        if not pending_orders:
            print("\n*** No pending orders available for payment. ***")
            return False

        print("\n========== AVAILABLE ORDERS ==========")
        print(f"{'Order No.':<15}{'Total Amount':>15}")
        print("-" * 30)

        for order in pending_orders:
            print(
                f"{order['order_number']:<15}"
                f"PHP {order['total']:>10.2f}"
            )

        print("-" * 30)
        return True

    def make_payment(self, order_manager):
        """Process payment for a selected pending order."""
        if not self.show_available_orders(order_manager):
            return False

        try:
            order_number = int(
                input("\nEnter the order number to pay (0 to go back): ")
            )

        except ValueError:
            print("*** Invalid input. Please enter a valid number. ***")
            return False

        if order_number == 0:
            return False

        order = order_manager.find_order(order_number)

        if order is None or order["status"] != "Pending":
            print("*** Invalid order number or order is not pending. ***")
            return False

        # Display the selected order before accepting payment.
        self.display_order_breakdown(order)

        while True:
            try:
                payment = float(
                    input("\nEnter payment amount: PHP ")
                )

                if payment <= 0:
                    print("*** Payment must be greater than zero. ***")
                    continue

                if payment < order["total"]:
                    print(
                        "*** Insufficient payment. Please try again. ***"
                    )
                    continue

                break

            except ValueError:
                print(
                    "*** Invalid payment. Please enter a valid amount. ***"
                )

        total = order["total"]
        change = payment - total

        # Generate transaction ID using date and time.
        current_datetime = datetime.now()
        transaction_id = current_datetime.strftime("%Y%m%d%H%M%S")
        bill_date = current_datetime.strftime("%Y-%m-%d %H:%M:%S")

        # Save receipt before completing the order.
        if not self.save_receipt(
            order,
            payment,
            change,
            bill_date,
            transaction_id
        ):
            print(
                "*** Payment was not completed because the receipt "
                "could not be saved. ***"
            )
            return False

        # Update order information after saving the receipt.
        order["status"] = "Completed"
        order["amount_paid"] = payment
        order["change"] = change
        order["bill_date"] = bill_date
        order["transaction_id"] = transaction_id

        # Display the final receipt.
        self.display_receipt(
            order,
            payment,
            change,
            bill_date,
            transaction_id
        )

        print("\nReceipt successfully saved to bill history.")
        return True

    def display_order_breakdown(self, order):
        """Display the selected order before payment."""
        print("\n========== ORDER BREAKDOWN ==========")
        print(f"Order Number: {order['order_number']}")
        print("------------------------------------------")

        print(f"{'Item':<22}{'Qty':>5}{'Subtotal':>15}")
        print("-" * 42)

        for entry in order["items"]:
            item = entry["item"]
            quantity = entry["quantity"]
            subtotal = item.get_price() * quantity

            print(
                f"{item.get_name():<22}"
                f"{quantity:>5}"
                f"{subtotal:>15.2f}"
            )

        print("-" * 42)
        print(f"Total Amount: PHP {order['total']:.2f}")
        print("==========================================")

    def display_receipt(
        self,
        order,
        payment,
        change,
        bill_date,
        transaction_id
    ):
        """Display the completed payment receipt."""
        print("\n")
        print("=" * 50)
        print("                 RESTAURANT RECEIPT")
        print("=" * 50)

        print(f"Transaction ID: {transaction_id}")
        print(f"Order Number: {order['order_number']}")
        print(f"Date: {bill_date}")
        print("-" * 50)

        print(f"{'Item':<22}{'Qty':>5}{'Subtotal':>18}")
        print("-" * 50)

        for entry in order["items"]:
            item = entry["item"]
            quantity = entry["quantity"]
            subtotal = item.get_price() * quantity

            print(
                f"{item.get_name():<22}"
                f"{quantity:>5}"
                f"{subtotal:>18.2f}"
            )

        print("-" * 50)
        print(
            f"{'Total Amount:':<32}"
            f"PHP {order['total']:>12.2f}"
        )
        print(
            f"{'Amount Paid:':<32}"
            f"PHP {payment:>12.2f}"
        )
        print(
            f"{'Change:':<32}"
            f"PHP {change:>12.2f}"
        )

        print("-" * 50)
        print("Order Status: Completed")
        print("=" * 50)
        print("          THANK YOU FOR YOUR ORDER!")
        print("=" * 50)

    def save_receipt(
        self,
        order,
        payment,
        change,
        bill_date,
        transaction_id
    ):
        """Save a completed receipt to the history text file."""
        try:
            # Ensure that the data folder exists.
            os.makedirs("data", exist_ok=True)

            with open(
                self.history_file,
                "a",
                encoding="utf-8"
            ) as file:
                file.write("\n")
                file.write("=" * 50 + "\n")
                file.write("                 RESTAURANT RECEIPT\n")
                file.write("=" * 50 + "\n")

                file.write(
                    f"Transaction ID: {transaction_id}\n"
                )
                file.write(
                    f"Order Number: {order['order_number']}\n"
                )
                file.write(f"Date: {bill_date}\n")
                file.write("-" * 50 + "\n")

                file.write(
                    f"{'Item':<22}{'Qty':>5}{'Subtotal':>18}\n"
                )
                file.write("-" * 50 + "\n")

                for entry in order["items"]:
                    item = entry["item"]
                    quantity = entry["quantity"]
                    subtotal = item.get_price() * quantity

                    file.write(
                        f"{item.get_name():<22}"
                        f"{quantity:>5}"
                        f"{subtotal:>18.2f}\n"
                    )

                file.write("-" * 50 + "\n")
                file.write(
                    f"Total Amount: PHP {order['total']:.2f}\n"
                )
                file.write(f"Amount Paid: PHP {payment:.2f}\n")
                file.write(f"Change: PHP {change:.2f}\n")
                file.write("Order Status: Completed\n")
                file.write("=" * 50 + "\n")

            return True

        except OSError as error:
            print(f"*** Unable to save receipt: {error} ***")
            return False

    def show_order_history(self):
        """Display completed orders and allow transaction ID selection."""
        try:
            with open(
                self.history_file,
                "r",
                encoding="utf-8"
            ) as file:
                history = file.read()

            if not history.strip():
                print("\n*** No bill history available. ***")
                return

            # Extract complete receipts from the history file.
            receipts = re.findall(
                r"(?m)^={50}\n"
                r"                 RESTAURANT RECEIPT\n"
                r"={50}\n.*?^={50}\s*$",
                history,
                re.DOTALL
            )

            order_history = []

            for receipt in receipts:
                transaction_id = None
                order_number = None
                bill_date = None

                for line in receipt.splitlines():
                    if line.startswith("Transaction ID:"):
                        transaction_id = line.split(
                            ":", 1
                        )[1].strip()

                    elif line.startswith("Order Number:"):
                        order_number = line.split(
                            ":", 1
                        )[1].strip()

                    elif line.startswith("Date:"):
                        bill_date = line.split(
                            ":", 1
                        )[1].strip()

                if transaction_id and order_number and bill_date:
                    order_history.append({
                        "transaction_id": transaction_id,
                        "order_number": order_number,
                        "bill_date": bill_date,
                        "receipt": receipt
                    })

            if not order_history:
                print("\n*** No bill history available. ***")
                return

            print("\n========== ORDER HISTORY ==========")
            print(
                f"{'Transaction ID':<18}"
                f"{'Order No.':<12}"
                f"{'Date'}"
            )
            print("-" * 60)

            for order in order_history:
                print(
                    f"{order['transaction_id']:<18}"
                    f"{order['order_number']:<12}"
                    f"{order['bill_date']}"
                )

            print("-" * 60)

            while True:
                selected_id = input(
                    "\nEnter transaction ID to view receipt "
                    "(0 to go back): "
                ).strip()

                if selected_id == "0":
                    return

                selected_order = next(
                    (
                        order for order in order_history
                        if order["transaction_id"] == selected_id
                    ),
                    None
                )

                if selected_order:
                    print("\n" + selected_order["receipt"])
                    return

                print(
                    "*** Transaction ID not found. Please try again. ***"
                )

        except FileNotFoundError:
            print("\n*** No bill history available yet. ***")

        except OSError as error:
            print(f"*** Unable to read bill history: {error} ***")


if __name__ == "__main__":
    bill = Bill()
    print("Bill manager initialized.")
