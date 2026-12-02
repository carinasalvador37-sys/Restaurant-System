
"""Menu Management for the Dishes or Items in the Restaurant System."""

from menu_item import MenuItem


class Menu:
    """Class to manage the menu items."""

    def __init__(self):
        """Create an empty menu."""
        self.items = []

    def add_item(self, name, price):
        """Add a new item to the menu."""
        self.items.append(MenuItem(name, price))

    def load_from_file(self, filename):
        """Read menu items from a text file.

        Each line should contain one item in 'name,price' format.
        """
        try:
            with open(filename, "r", encoding="utf-8") as file:
                for line in file:
                    line = line.strip()

                    if not line:
                        continue

                    parts = line.split(",")

                    try:
                        if len(parts) != 2:
                            raise ValueError("Invalid file format.")

                        name = parts[0].strip()
                        price = float(parts[1].strip())

                        self.add_item(name, price)

                    except ValueError:
                        print(f"Skipping bad line: {line}")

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
        """Write all menu items to a text file.

        Each line contains one item in 'name,price' format.
        """
        with open(filename, "w", encoding="utf-8") as file:
            for item in self.items:
                file.write(
                    f"{item.get_name()},{item.get_price()}\n"
                )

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
