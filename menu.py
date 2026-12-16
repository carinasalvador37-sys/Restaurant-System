"""Menu Management for the Dishes or Items in the Restaurant System."""

import csv

from menu_item import MenuItem


class Menu:
    """Class to manage the menu items."""

    def __init__(self):
        """Create an empty menu."""
        self.items = []

    def add_item(
        self,
        name,
        price,
        category="Main Course",
        description=""
    ):
        """Add a new item to the menu."""
        self.items.append(
            MenuItem(name, price, category, description)
        )

    def load_from_file(self, filename):
        """Read menu items from a CSV text file.

        Each row: name,price,category,description,date_added
        (old rows with only name,price still work.)
        """
        try:
            with open(
                filename, "r", encoding="utf-8", newline=""
            ) as file:
                reader = csv.reader(file)

                for row in reader:
                    if not row:
                        continue

                    try:
                        if len(row) < 2:
                            raise ValueError("Invalid file format.")

                        name = row[0].strip()
                        price = float(row[1].strip())

                        category = "Main Course"
                        description = ""
                        date_added = None

                        if len(row) > 2:
                            category = row[2].strip()

                        if len(row) > 3:
                            description = row[3].strip()

                        if len(row) > 4:
                            date_added = row[4].strip()

                        self.items.append(
                            MenuItem(
                                name,
                                price,
                                category,
                                description,
                                date_added
                            )
                        )

                    except ValueError:
                        print(f"Skipping bad line: {row}")

        except FileNotFoundError:
            print("Menu file not found. Starting with an empty menu.")

    def show_menu(self):
        """Print all menu items with numbers."""
        if not self.items:
            print("The menu is empty.")
            return

        for number, item in enumerate(self.items, start=1):
            print(f"{number}. {item}")

    def save_to_file(self, filename):
        """Write all menu items to a CSV text file."""
        with open(
            filename, "w", encoding="utf-8", newline=""
        ) as file:
            writer = csv.writer(file)

            for item in self.items:
                writer.writerow([
                    item.get_name(),
                    item.get_price(),
                    item.get_category(),
                    item.get_description(),
                    item.get_date_added()
                ])

    def update_item(self, number, new_price):
        """Change the price of the item at this menu number.

        Return True if successful, or False if the number is invalid.
        """
        if number < 1 or number > len(self.items):
            return False

        self.items[number - 1].set_price(new_price)
        return True

    def delete_item(self, number, filename):
        """Delete an item from the menu and save the changes."""
        if number < 1 or number > len(self.items):
            return False

        deleted_item = self.items[number - 1]
        self.items.remove(deleted_item)

        self.save_to_file(filename)

        print(
            f"{deleted_item.get_name()} "
            "has been successfully deleted."
        )

        return True


if __name__ == "__main__":
    menu = Menu()
    menu.load_from_file("data/menu_items.txt")
    menu.show_menu()