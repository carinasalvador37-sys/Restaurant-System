"""Defines the MenuItem class."""

from datetime import datetime


class MenuItem:
    """A dish or drink on the menu."""

    def __init__(
        self,
        name,
        price,
        category="Main Course",
        description="",
        date_added=None
    ):
        """Create a menu item."""
        self.name = name
        self.price = price
        self.category = category
        self.description = description

        # If no date is given, use today's date.
        if date_added is None:
            date_added = datetime.now().strftime("%Y-%m-%d")

        self.date_added = date_added

    def get_name(self):
        """Return the name of the item."""
        return self.name

    def get_price(self):
        """Return the price of the item."""
        return self.price

    def get_category(self):
        """Return the category of the item."""
        return self.category

    def get_description(self):
        """Return the description of the item."""
        return self.description

    def get_date_added(self):
        """Return the date the item was added."""
        return self.date_added

    def set_price(self, new_price):
        """Change the price, provided it is not negative."""
        if new_price < 0:
            print("Price cannot be negative.")
            return False

        self.price = new_price
        return True

    def __str__(self):
        """Return the item as readable text."""
        return (
            f"{self.name} [{self.category}] - PHP {self.price:.2f}"
        )