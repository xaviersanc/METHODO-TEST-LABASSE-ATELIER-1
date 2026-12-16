"""Traitements (copie, déplacement, suppression) sur la sélection."""
from interfaces import Explorer, FileSystem, UserInterface


class FileManager:
    def __init__(self, explorer: Explorer, file_system: FileSystem, ui: UserInterface):
        self.explorer = explorer
        self.file_system = file_system
        self.ui = ui

    def copy_files(self, destination):
        """Copy selected files"""
        try:
            selected_files = self.explorer.get_selected_files()
            for file in selected_files:
                if self.file_system.exists(file):
                    self.file_system.copy(file, destination)
            self.ui.show_message(f"{len(selected_files)} file(s) copied")
            self.explorer.clear_selection()
        except Exception as e:
            self.ui.show_message(f"Copy error: {e}")

    def move_files(self, destination):
        """Move selected files"""
        try:
            selected_files = self.explorer.get_selected_files()
            for file in selected_files:
                if self.file_system.exists(file):
                    self.file_system.move(file, destination)
            self.ui.show_message(f"{len(selected_files)} file(s) moved")
            self.explorer.clear_selection()
        except Exception as e:
            self.ui.show_message(f"Move error: {e}")

    def delete_files(self):
        """Delete selected files"""
        try:
            selected_files = self.explorer.get_selected_files()
            for file in selected_files:
                if self.file_system.exists(file):
                    self.file_system.delete(file)
            self.ui.show_message(f"{len(selected_files)} file(s)/folder(s) deleted")
            self.explorer.clear_selection()
        except Exception as e:
            self.ui.show_message(f"Delete error: {e}")
