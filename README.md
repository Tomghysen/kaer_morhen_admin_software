# Kaer Morhen Admin Software

A command-line admin system for a fictional witcher school, written in Python with a SQLite database. It keeps track of witchers, monarchs, monsters, contracts, products and purchases, runs reports on them, and generates HTML emails.

I built it for a computer science subject at UQ College.

![Monster of the Week email](screenshots/monster_of_the_week.png)

## What it does

- **Records:** list, add, remove and update witchers, monarchs, monsters, products, contracts and purchases
- **Stock control:** a purchase is refused if there isn't enough stock, and stock goes back up when a purchase is removed or reduced
- **Reports:** witcher earnings, monarch spending, open contracts, contracts completed, best-selling products and most-killed monsters
- **Emails:** builds a purchase receipt, a marketing email, contract messages and a Monster of the Week as HTML pages that open in the browser
- **Login:** the password is stored in the operating system's keyring, not in the code
- **Input checking:** IDs, dates, times, numbers and file paths are all validated before they reach the database

![Purchase receipt](screenshots/purchase_receipt.png)

## Database

Six tables. Contracts and purchases link the others together.

| Table | Links to |
|---|---|
| `witcher` | |
| `monarch` | |
| `monster` | |
| `product` | |
| `contract` | `witcher`, `monarch`, `monster` |
| `purchase` | `monarch`, `product` |

## Example report

```
 ID | Witcher              | Earnings
--------------------------------------
  3 | Lambert              | 2310
  1 | Eskel                | 2170
  5 | Vesemir              | 1605
  4 | Letho of Gulet       | 880
  2 | Geralt of Rivia      | 350
--------------------------------------
```

## Running it

Needs Python 3.12 or newer.

```
pip install keyring
python kaer_morhen_admin_software.py
```

Set a password the first time it asks, then choose **1** to create the database with sample data.

## Files

| File | Purpose |
|---|---|
| `kaer_morhen_admin_software.py` | Login and menus |
| `create_database.py` | Creates the tables and sample data |
| `custom_functions.py` | Database access and input checking |
| `witcher.py`, `monarch.py`, `monster.py`, `product.py`, `contract.py`, `purchase.py` | One file per table |
| `analysis.py` | Reports |
| `email_functions.py` | HTML emails |

The Witcher names and artwork belong to CD Projekt Red. This is a student project and isn't affiliated with them.
