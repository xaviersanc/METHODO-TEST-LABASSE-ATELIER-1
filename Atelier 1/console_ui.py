from interfaces import UserInterface


class ConsoleUI(UserInterface):

    def show_message(self, message):
        print(message)

    def error_choice(self, message):
        print("Error: " + message)
        print("0. Ignore and continue")
        print("1. Always ignore errors")
        print("2. Stop the operation")
        print("3. Cancel the operation and roll back")
        choice = -1
        while choice not in (0, 1, 2, 3):
            try:
                choice = int(input("Your choice: "))
            except ValueError:
                print("Please enter a number")
        return choice
