from decorators import input_error
from models import Record


@input_error
def add_contact(args, book):

    name, phone = args

    record = book.find(name)

    message = "Contact updated."

    if record is None:

        record = Record(name)
        book.add_record(record)

        message = "Contact added."

    record.add_phone(phone)

    return message


@input_error
def change_contact(args, book):

    name, old_phone, new_phone = args

    record = book.find(name)

    if record is None:
        return "Contact not found."

    record.edit_phone(old_phone, new_phone)

    return "Phone updated."


@input_error
def show_phone(args, book):

    name = args[0]

    record = book.find(name)

    if record is None:
        return "Contact not found."

    return "; ".join(phone.value for phone in record.phones)


@input_error
def add_birthday(args, book):

    name, birthday = args

    record = book.find(name)

    if record is None:
        return "Contact not found."

    record.add_birthday(birthday)

    return "Birthday added."


@input_error
def show_birthday(args, book):

    name = args[0]

    record = book.find(name)

    if record is None:
        return "Contact not found."

    if record.birthday is None:
        return "Birthday not set."

    return record.birthday.value.strftime("%d.%m.%Y")


@input_error
def birthdays(args, book):

    upcoming = book.get_upcoming_birthdays()

    if not upcoming:
        return "No birthdays in the next week."

    return "\n".join(upcoming)


def show_all(book):

    if not book.data:
        return "Address book is empty."

    return "\n".join(str(record) for record in book.data.values())


def show_help():

    return """
Available commands:

add [name] [phone] -> Add a new contact or add a phone to an existing contact.

change [name] [old_phone] [new_phone] -> Change a phone number for the contact.

phone [name] -> Show all phone numbers for the contact.

all -> Show all contacts.

add-birthday [name] [DD.MM.YYYY] -> Add birthday to contact.

show-birthday [name] -> Show contact birthday.

birthdays -> Show upcoming birthdays within the next week.

help -> Show this help message.

exit / close -> Exit the program.
"""