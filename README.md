# Restaurant Management System

## Project Purpose

This is a Python program I built to help a small restaurant run its
day-to-day work. It lets the staff manage the menu, take customer
orders, handle payments, and look back at past receipts.

I wanted to make the basic work of a restaurant easier to keep track of,
so orders and payments don't have to be written down and calculated by
hand.

## Installation and Execution

### Requirements
- Python 3.15.2
- You don't need to install any extra packages.

### Installation
1. Download or clone this repository.
2. If you downloaded it as a ZIP file, extract it first.
3. Open a terminal or command prompt.
4. Go to the project folder.

### Running the Program

Type this command:

```bash
python main.py
```

The main menu will show up, and you can pick what you want to do from
there.

## Example Usage

When you start the program, this is what you'll see:

```text
=== Welcome to the Restaurant System ===
1. Menu Management
2. Order Management
3. Generate Bill
4. Exit
Enter your choice (1-4):
```

Here's what you can do:

1. Choose **Menu Management** to view, add, update, or delete menu items.
2. Choose **Order Management** to create, view, or cancel customer orders.
3. Choose **Generate Bill** to take payment for orders that are still pending.
4. Choose **Order History** to look at transactions that were already completed.

## Key Features

- **Menu Management:** Lets you view, add, update, and delete the
  restaurant's menu items.
- **Order Management:** Lets you place new orders, check pending ones,
  and cancel orders.
- **Bill Generation:** Works out the total of an order and handles the
  customer's payment.
- **Payment Validation:** Stops payments that are invalid or not enough.
- **Receipt Generation:** Shows a receipt once a payment is complete.
- **Order History:** Saves finished transactions so you can look them up
  later.
- **Input Validation:** Deals with wrong menu choices, quantities, and
  numbers that don't make sense.
- **File Handling:** Loads and saves the menu items and finished
  receipts using text files.


File Description 
main.py - The main menu. It controls how the program runs.
menu.py -  Manages the menu items and reads and writes the menu file.
menu_item.py - Defines the MenuItem class with its attributes and methods. 
order.py - Manages customer orders, their details, and cancellations.
bill.py - Manages payments, creates receipts, and keeps the transaction history.
data/menu_items.txt -  Holds the menu items and their prices.
data/bill_history.txt -  Holds the receipts of completed transactions.

## Data Storage

The menu items are kept in `data/menu_items.txt`, and they get loaded
when you open menu or order management.

Customer orders are only held in memory while the program is running, so
they're gone once you close it.

Finished payment receipts are saved in `data/bill_history.txt`, so you
can look at the records again later.

## Author
Carina Salvador