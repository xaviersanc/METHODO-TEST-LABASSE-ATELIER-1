from interfaces import UserInterface


class ConsoleUI(UserInterface):
    def show_message(self, message):
        print(message)
