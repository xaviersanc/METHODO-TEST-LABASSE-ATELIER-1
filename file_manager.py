"""Traitements (copie, déplacement, suppression) sur la sélection."""
from interfaces import Explorer, FileSystem, UserInterface


class FileManager:
    def __init__(self, explorer: Explorer, file_system: FileSystem, ui: UserInterface):
        self.explorer = explorer
        self.file_system = file_system
        self.ui = ui

    def copy_files(self, destination):
        """Copy selected files. Returns the number of files copied."""
        fs = self.file_system

        def copy(file):
            target = fs.join(destination, fs.basename(file))
            existed = fs.exists(target)
            fs.copy(file, destination)
            return None if existed else (lambda: fs.delete(target))

        return self._run("copied", "Copy", copy)

    def move_files(self, destination):
        """Move selected files. Returns the number of files moved."""
        fs = self.file_system

        def move(file):
            target = fs.join(destination, fs.basename(file))
            fs.move(file, destination)
            return lambda: fs.move(target, fs.dirname(file))

        return self._run("moved", "Move", move)

    def delete_files(self):
        """Delete selected files (irreversible: no rollback possible)."""
        return self._run("deleted", "Delete", self.file_system.delete)

    def _run(self, done, label, action):
        """Applique action à chaque fichier sélectionné.

        action(file) peut retourner une fonction d'annulation (undo).
        Les erreurs sont soumises à l'utilisateur via ui.error_choice.
        """
        files = list(self.explorer.get_selected_files())
        undos = []
        count = 0
        ignore_all = False
        for file in files:
            try:
                if not self.file_system.exists(file):
                    raise FileNotFoundError(f"{file} does not exist")
                undo = action(file)
            except Exception as e:
                if ignore_all:
                    continue
                choice = self.ui.error_choice(f"{label} error on {file}: {e}")
                if choice == UserInterface.IGNORE:
                    continue
                if choice == UserInterface.IGNORE_ALL:
                    ignore_all = True
                    continue
                if choice == UserInterface.ROLLBACK:
                    self._rollback(undos)
                    return 0
                self.ui.show_message(f"{label} stopped: {count} file(s) {done}")
                return count
            count += 1
            if undo:
                undos.append(undo)
        self.ui.show_message(f"{count} file(s) {done}")
        self.explorer.clear_selection()
        return count

    def _rollback(self, undos):
        restored = 0
        for undo in reversed(undos):
            try:
                undo()
                restored += 1
            except Exception as e:
                self.ui.show_message(f"Rollback error: {e}")
        self.ui.show_message(f"Operation cancelled: {restored} operation(s) rolled back")
