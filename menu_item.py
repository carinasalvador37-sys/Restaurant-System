
"""Defines the MenuItem class."""


class MenuItem:
    """A dish or drink on the menu."""

    def __init__(self, name, price):
        """Create a menu item with a name and a price."""
        self.name = name
        self.price = price

    def get_name(self):
        """Return the name of the item."""
        return self.name

    def get_price(self):
        """Return the price of the item."""
        return self.price

    def set_price(self, new_price):
        """Change the price, provided it is not negative."""
        if new_price < 0:
            print("Price cannot be negative.")
            return False

        self.price = new_price
        return True

    def __str__(self):
        """Return the item as readable text."""
        return f"{self.name} - PHP {self.price:.2f}"
