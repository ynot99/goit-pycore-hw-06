import re
from collections import UserDict
from typing import Generic, TypeVar

T = TypeVar("T")


class Field(Generic[T]):
    """
    A generic field class to store a value of one type.

    The value is managed through getter and setter properties.

    For extra validation, subclasses can override the setter.
    """

    _value: T

    def __init__(self, value: T) -> None:
        self.value = value

    @property
    def value(self) -> T:
        return self._value

    @value.setter
    def value(self, value: T) -> None:
        self._value = value

    def __str__(self) -> str:
        return str(self.value)


class Name(Field[str]):
    """
    A field for storing a name.
    """

    pass


class Phone(Field[str]):
    """
    A field for storing a phone number.

    Validates that the phone number consists of exactly 10 digits.
    """

    @Field.value.setter
    def value(self, value: str) -> None:
        """
        Sets the phone number after validating its format.

        Args:
            value (str): The phone number to set (must be 10 digits).

        Raises:
            ValueError: If the phone number is not exactly 10 digits.
        """
        if not re.fullmatch(r"^\d{10}$", value):
            raise ValueError(
                f"Wrong phone number was passed {value}, expected format 10 digits: 0123456789"
            )
        self._value = value


class Record:
    """
    Represents a contact record containing a name and multiple phone numbers.
    """

    __name: Name
    __phones: list[Phone]

    def __init__(self, name: str) -> None:
        self.__name = Name(name)
        self.__phones = []

    @property
    def name(self) -> str:
        return self.__name.value

    def add_phone(self, phone: str) -> None:
        """
        Adds a new phone number to the list.

        Args:
            phone (str): The phone number to add.

        Raises:
            ValueError: If the phone number is invalid.
        """
        self.__phones.append(Phone(phone))

    def remove_phone(self, phone: str) -> None:
        """
        Removes a phone number from the list.

        Args:
            phone (str): The phone number string to remove.

        Raises:
            ValueError: If the phone number is not found.
        """
        phone_to_remove = self.find_phone(phone)
        self.__phones.remove(phone_to_remove)

    def edit_phone(self, old_phone: str, new_phone: str) -> None:
        """
        Replaces an existing phone number with a new one.

        Args:
            old_phone (str): The existing phone number to find.
            new_phone (str): The new valid phone number to set.

        Raises:
            ValueError: If the old_phone is not found or new_phone is invalid.
        """
        old_phone_inst = self.find_phone(old_phone)
        old_phone_inst.value = new_phone

    def find_phone(self, phone: str) -> Phone:
        """
        Finds a Phone object by its number.

        Args:
            phone (str): The phone number to search for.

        Returns:
            Phone: The found Phone object.

        Raises:
            ValueError: If the phone number is not found in the list.
        """
        try:
            # We assume phone numbers are unique, therefore we return the first match.
            return next(
                (
                    iter_phone
                    for iter_phone in self.__phones
                    if iter_phone.value == phone
                )
            )
        except StopIteration:
            raise ValueError(f"Phone number {phone} was not found")

    def __str__(self) -> str:
        return f"Contact name: {self.name}, phones: {'; '.join(p.value for p in self.__phones)}"


class AddressBook(UserDict[str, Record]):
    """
    Represents an address book containing multiple records.
    """

    def add_record(self, record: Record) -> None:
        """
        Adds a new record to the address book.

        The record's name is used as the key.

        Args:
            record (Record): The record to add.
        """
        self.data[record.name] = record

    def find(self, name: str) -> Record:
        """
        Finds and returns a record by its name.

        Args:
            name (str): The name of the record to find.

        Returns:
            Record: The found Record object.

        Raises:
            KeyError: If no record with specified name is found.
        """
        return self.data[name]

    def delete(self, name: str) -> None:
        """
        Deletes a record from the address book by its name.

        Args:
            name (str): The name of the record to delete.

        Raises:
            KeyError: If no record with that name is found.
        """
        del self.data[name]


# Створення нової адресної книги
book = AddressBook()

# Створення запису для John
john_record = Record("John")
john_record.add_phone("1234567890")
john_record.add_phone("5555555555")

# Додавання запису John до адресної книги
book.add_record(john_record)

# Створення та додавання нового запису для Jane
jane_record = Record("Jane")
jane_record.add_phone("9876543210")
book.add_record(jane_record)

# Виведення всіх записів у книзі
for name, record in book.data.items():
    print(record)

# Знаходження та редагування телефону для John
john = book.find("John")
john.edit_phone("1234567890", "1112223333")

print(john)  # Виведення: Contact name: John, phones: 1112223333; 5555555555

# Пошук конкретного телефону у записі John
found_phone = john.find_phone("5555555555")
print(f"{john.name}: {found_phone}")  # Виведення: 5555555555

# Видалення запису Jane
book.delete("Jane")
