"""
Edge-case checks for address_book.py

Run: python3 test_address_book.py
"""

from address_book import AddressBook, Phone, Record


def expect_error(error_type: type[Exception], func, *args) -> None:
    """Check that func(*args) raises error_type."""
    try:
        func(*args)
    except error_type:
        return
    raise AssertionError(f"{error_type.__name__} expected for {args!r}")


def make_book() -> AddressBook:
    """Return a book with John: 1112223333; 5555555555."""
    book = AddressBook()
    john = Record("John")
    john.add_phone("1112223333")
    john.add_phone("5555555555")
    book.add_record(john)
    return book


def test_phone() -> None:
    """Phone accepts exactly 10 ASCII digits."""
    for bad in ("123", "12345678901", "12345abcde", "123 456 78",
                "+380501234", "", "١٢٣٤٥٦٧٨٩٠"):
        expect_error(ValueError, Phone, bad)
    assert Phone("0501234567").value == "0501234567"


def test_name() -> None:
    """Name is required, spaces around it are removed."""
    expect_error(ValueError, Record, "")
    expect_error(ValueError, Record, "   ")
    assert Record("  Ann ").name.value == "Ann"


def test_add_phone() -> None:
    """Invalid numbers and duplicates are not added."""
    john = make_book().find("John")
    expect_error(ValueError, john.add_phone, "123")
    expect_error(ValueError, john.add_phone, "5555555555")
    assert len(john.phones) == 2


def test_edit_phone() -> None:
    """The record stays the same after any error."""
    john = make_book().find("John")
    before = str(john)
    expect_error(ValueError, john.edit_phone, "0000000000", "1231231234")
    expect_error(ValueError, john.edit_phone, "1112223333", "bad")
    expect_error(ValueError, john.edit_phone, "1112223333", "5555555555")
    assert str(john) == before

    john.edit_phone("1112223333", "1112223333")  # same number is fine
    john.edit_phone("1112223333", "0001112222")
    assert str(john) == "Contact name: John, phones: 0001112222; 5555555555"


def test_find_and_remove_phone() -> None:
    """Missing phone: find returns None, remove raises."""
    john = make_book().find("John")
    assert john.find_phone("0000000000") is None
    assert john.find_phone("5555555555").value == "5555555555"
    expect_error(ValueError, john.remove_phone, "0000000000")
    john.remove_phone("5555555555")
    assert str(john) == "Contact name: John, phones: 1112223333"


def test_address_book() -> None:
    """Duplicate name, missing name, delete."""
    book = make_book()
    expect_error(ValueError, book.add_record, Record("John"))
    expect_error(KeyError, book.delete, "Jane")
    assert book.find("Nobody") is None
    book.delete("John")
    assert book.find("John") is None


def test_empty() -> None:
    """Empty book and a record without phones."""
    assert str(AddressBook()) == "Address book is empty."
    assert str(Record("Bob")) == "Contact name: Bob, phones: "


if __name__ == "__main__":
    test_phone()
    test_name()
    test_add_phone()
    test_edit_phone()
    test_find_and_remove_phone()
    test_address_book()
    test_empty()
    print("All checks passed.")
