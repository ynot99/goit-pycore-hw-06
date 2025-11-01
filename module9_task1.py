import re
from collections import UserDict
from typing import Generic, TypeVar

T = TypeVar("T")


class Field(Generic[T]):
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
    pass


class Phone(Field[str]):
    @Field.value.setter
    def value(self, new_value: str) -> None:
        if not re.fullmatch(r"^\d{10}$", new_value):
            raise ValueError(
                f"Wrong phone number was passed {new_value}, expected format 10 digits: 0123456789"
            )
        self._value = new_value


class Record:
    __name: Name
    __phones: list[Phone]

    def __init__(self, name: str) -> None:
        self.__name = Name(name)
        self.__phones = []

    @property
    def name(self) -> str:
        return self.__name.value

    def add_phone(self, phone: str) -> None:
        self.__phones.append(Phone(phone))

    def remove_phone(self, phone: str) -> None:
        phone_to_remove = self.find_phone(phone)
        self.__phones.remove(phone_to_remove)

    def edit_phone(self, old_phone: str, new_phone: str) -> None:
        old_phone_inst = self.find_phone(old_phone)
        old_phone_inst.value = new_phone

    def find_phone(self, phone: str) -> Phone:
        try:
            return next(
                (
                    iter_phone
                    for iter_phone in self.__phones
                    if iter_phone.value == phone
                )
            )
        except StopIteration:
            raise ValueError(f"Phone number {phone} was not found.")

    def __str__(self) -> str:
        return f"Contact name: {self.name}, phones: {'; '.join(p.value for p in self.__phones)}"


class AddressBook(UserDict[str, Record]):
    def add_record(self, record: Record) -> None:
        self.data[record.name] = record

    def find(self, name: str) -> Record:
        return self.data[name]

    def delete(self, name: str) -> None:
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
