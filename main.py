from parser import parse_input
from storage import load_data, save_data
from commands import *
from models import AddressBook


def main():

    book = load_data()

    print("Welcome to the assistant bot!")
    print("Type 'help' to see available commands.")

    commands = {
        "add": add_contact,
        "change": change_contact,
        "phone": show_phone,
        "add-birthday": add_birthday,
        "show-birthday": show_birthday,
        "birthdays": birthdays
    }

    while True:

        user_input = input("Enter command: ")

        command, args = parse_input(user_input)

        if command in ["close", "exit"]:
            save_data(book)
            print("Good bye!")
            break

        if command == "help":
            print(show_help())
            continue

        if command == "all":
            print(show_all(book))
            continue

        handler = commands.get(command)

        if handler:
            print(handler(args, book))
        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()