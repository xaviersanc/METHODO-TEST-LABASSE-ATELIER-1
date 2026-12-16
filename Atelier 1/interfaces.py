# Interfaces dont FileManager a besoin (inversion de dependances)
from abc import ABC, abstractmethod


class Explorer(ABC):
    # donne la selection de fichiers

    @abstractmethod
    def get_selected_files(self):
        pass

    @abstractmethod
    def clear_selection(self):
        pass


class FileSystem(ABC):
    # remplace les appels directs a os et shutil

    @abstractmethod
    def exists(self, path):
        pass

    @abstractmethod
    def join(self, directory, name):
        pass

    @abstractmethod
    def basename(self, path):
        pass

    @abstractmethod
    def dirname(self, path):
        pass

    @abstractmethod
    def copy(self, source, destination):
        pass

    @abstractmethod
    def move(self, source, destination):
        pass

    @abstractmethod
    def delete(self, path):
        pass


class UserInterface(ABC):
    # choix possibles pour error_choice
    IGNORE = 0
    IGNORE_ALL = 1
    STOP = 2
    ROLLBACK = 3

    @abstractmethod
    def show_message(self, message):
        pass

    @abstractmethod
    def error_choice(self, message):
        # affiche l'erreur et retourne le choix de l'utilisateur (0, 1, 2 ou 3)
        pass
