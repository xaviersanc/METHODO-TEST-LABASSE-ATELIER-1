"""Abstractions dont dépend FileManager (inversion de dépendances)."""
from abc import ABC, abstractmethod


class Explorer(ABC):
    """Fournit la sélection courante (ISP : rien d'autre n'est exigé)."""

    @abstractmethod
    def get_selected_files(self):
        """Return the list of selected paths"""

    @abstractmethod
    def clear_selection(self):
        """Clear the selection"""


class FileSystem(ABC):
    """Opérations sur les fichiers, remplace les appels directs à os / shutil."""

    @abstractmethod
    def exists(self, path):
        """True if path exists"""

    @abstractmethod
    def join(self, directory, name):
        """Build a path"""

    @abstractmethod
    def basename(self, path):
        """Last element of a path"""

    @abstractmethod
    def dirname(self, path):
        """Parent folder of a path"""

    @abstractmethod
    def copy(self, source, destination):
        """Copy source into destination"""

    @abstractmethod
    def move(self, source, destination):
        """Move source into destination"""

    @abstractmethod
    def delete(self, path):
        """Delete a file or a folder"""


class UserInterface(ABC):
    """Ce que FileManager attend d'une interface utilisateur."""

    @abstractmethod
    def show_message(self, message):
        """Inform the user"""

    # Choix possibles retournés par error_choice
    IGNORE = 0
    IGNORE_ALL = 1
    STOP = 2
    ROLLBACK = 3

    @abstractmethod
    def error_choice(self, message):
        """Inform the user of an error and return his choice as an int:
        0 ignore and continue, 1 always ignore errors, 2 stop the operation,
        3 cancel the operation and roll back what was done."""
