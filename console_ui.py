from interfaces import UserInterface


class ConsoleUI(UserInterface):
    def show_message(self, message):
        print(message)

    def error_choice(self, message):
        print(f"Error: {message}")
        print("0. Ignore and continue")
        print("1. Always ignore errors")
        print("2. Stop the operation")
        print("3. Cancel the operation and roll back")
        while True:
            try:
                choice = int(input("Your choice: "))
            except ValueError:
                continue
            if choice in (self.IGNORE, self.IGNORE_ALL, self.STOP, self.ROLLBACK):
                return choice
