from collections import UserDict
from datetime import datetime, timedelta


class Field:

    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)


class Name(Field):

    def __init__(self, value):

        if not value.strip():
            raise ValueError("Name cannot be empty")

        super().__init__(value)


class Phone(Field):

    def __init__(self, value):
        self.value = value

    @property
    def value(self):
        return self._value

    @value.setter
    def value(self, new_value):

        if not new_value.isdigit() or len(new_value) != 10:
            raise ValueError("Phone must contain exactly 10 digits")

        self._value = new_value


class Birthday(Field):

    def __init__(self, value):

        try:
            self.value = datetime.strptime(value, "%d.%m.%Y").date()
        except ValueError:
            raise ValueError("Invalid date format. Use DD.MM.YYYY")


class Record:

    def __init__(self, name):

        self.name = Name(name)
        self.phones = []
        self.birthday = None

    def add_phone(self, phone):

        phone_obj = Phone(phone)
        self.phones.append(phone_obj)

    def remove_phone(self, phone):

        phone_obj = self.find_phone(phone)

        if phone_obj:
            self.phones.remove(phone_obj)

    def edit_phone(self, old_phone, new_phone):

        phone_obj = self.find_phone(old_phone)

        if phone_obj:
            self.phones.remove(phone_obj)
            self.phones.append(Phone(new_phone))

    def find_phone(self, phone):

        for p in self.phones:
            if p.value == phone:
                return p

        return None

    def add_birthday(self, birthday):

        self.birthday = Birthday(birthday)

    def __str__(self):

        phones = "; ".join(phone.value for phone in self.phones)

        birthday = ""
        if self.birthday:
            birthday = f", birthday: {self.birthday.value.strftime('%d.%m.%Y')}"

        return f"Contact name: {self.name.value}, phones: {phones}{birthday}"


class AddressBook(UserDict):

    def add_record(self, record):

        self.data[record.name.value] = record

    def find(self, name):

        return self.data.get(name)

    def delete(self, name):

        if name in self.data:
            del self.data[name]

    def get_upcoming_birthdays(self):

        today = datetime.today().date()

        upcoming = []

        for record in self.data.values():

            if not record.birthday:
                continue

            birthday = record.birthday.value

            birthday_this_year = birthday.replace(year=today.year)

            if birthday_this_year < today:
                birthday_this_year = birthday_this_year.replace(year=today.year + 1)

            days_diff = (birthday_this_year - today).days

            if 0 <= days_diff <= 7:

                weekday = birthday_this_year.weekday()

                if weekday == 5:
                    congratulation_date = birthday_this_year + timedelta(days=2)

                elif weekday == 6:
                    congratulation_date = birthday_this_year + timedelta(days=1)

                else:
                    congratulation_date = birthday_this_year

                upcoming.append(
                    f"{record.name.value} - {congratulation_date.strftime('%d.%m.%Y')}"
                )

        return upcoming