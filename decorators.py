def input_error(func):

    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)

        except ValueError as e:
            return str(e)

        except KeyError:
            return "Contact not found."

        except IndexError:
            return "Invalid command format."

        except Exception as e:
            return f"Unexpected error: {e}"

    return wrapper