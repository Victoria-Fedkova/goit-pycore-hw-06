# GoIT Python Core - Homework 06

Homework assignment #6 from the GoIT Python Core course: basics of working with classes (OOP).

## Task: Address Book

**File:** `address_book.py`

A system for managing an address book. The bot logic will be added in the next homework.

**Classes:**

- `Field` - base class for record fields
- `Name` - contact name, required field
- `Phone` - phone number, validated: exactly 10 digits
- `Record` - contact: a `Name` object and a list of `Phone` objects
- `AddressBook` - stores records and manages them (based on `UserDict`)

**Methods:**

| Class | Method | What it does |
|---|---|---|
| `AddressBook` | `add_record(record)` | adds a record to `self.data` |
| `AddressBook` | `find(name)` | returns the record or `None` |
| `AddressBook` | `delete(name)` | deletes the record |
| `Record` | `add_phone(phone)` | adds a phone |
| `Record` | `remove_phone(phone)` | removes a phone |
| `Record` | `edit_phone(old, new)` | replaces a phone |
| `Record` | `find_phone(phone)` | returns the `Phone` object or `None` |

**Errors:**

- invalid phone (not 10 digits), empty name -> `ValueError`
- adding a phone that is already in the record -> `ValueError`
- removing / editing a phone that is not in the record -> `ValueError`
- adding a contact whose name already exists -> `ValueError`
- deleting a contact that does not exist -> `KeyError`

**Example:**

```python
book = AddressBook()

john_record = Record("John")
john_record.add_phone("1234567890")
john_record.add_phone("5555555555")
book.add_record(john_record)

john = book.find("John")
john.edit_phone("1234567890", "1112223333")
print(john)  # Contact name: John, phones: 1112223333; 5555555555

found_phone = john.find_phone("5555555555")
print(f"{john.name}: {found_phone}")  # John: 5555555555

book.delete("John")
```

## How to Run

```bash
python3 address_book.py        # example from the task
python3 test_address_book.py   # edge-case checks
```

No external dependencies, only the Python standard library (Python 3.10+).

## Project Structure

```
goit-pycore-hw-06/
├── address_book.py         # Address book classes
├── test_address_book.py    # Edge-case checks
├── .gitignore
└── README.md
```
