from interfaces import Explorer, FileSystem, UserInterface


class FileManager:

    def __init__(self, explorer: Explorer, file_system: FileSystem, ui: UserInterface):
        self.explorer = explorer
        self.file_system = file_system
        self.ui = ui

    def copy_files(self, destination):
        return self.run("copy", destination)

    def move_files(self, destination):
        return self.run("move", destination)

    def delete_files(self):
        return self.run("delete", None)

    def run(self, operation, destination):
        # fait l'operation sur chaque fichier selectionne
        # retourne le nombre de fichiers traites
        files = list(self.explorer.get_selected_files())
        count = 0
        ignore_all = False
        undo_list = []  # pour le rollback : (operation, source, cible)

        for file in files:
            try:
                if not self.file_system.exists(file):
                    raise FileNotFoundError(file + " does not exist")

                if operation == "copy":
                    target = self.file_system.join(destination, self.file_system.basename(file))
                    already_there = self.file_system.exists(target)
                    self.file_system.copy(file, destination)
                    if not already_there:
                        undo_list.append((operation, file, target))
                elif operation == "move":
                    target = self.file_system.join(destination, self.file_system.basename(file))
                    self.file_system.move(file, destination)
                    undo_list.append((operation, file, target))
                else:
                    self.file_system.delete(file)

                count = count + 1
            except Exception as e:
                if ignore_all:
                    continue
                choice = self.ui.error_choice(operation + " error on " + file + ": " + str(e))
                if choice == UserInterface.IGNORE:
                    continue
                elif choice == UserInterface.IGNORE_ALL:
                    ignore_all = True
                elif choice == UserInterface.ROLLBACK:
                    self.rollback(undo_list)
                    return 0
                else:
                    # stop (ou choix inconnu)
                    self.ui.show_message(operation + " stopped after " + str(count) + " file(s)")
                    return count

        if operation == "copy":
            word = "copied"
        elif operation == "move":
            word = "moved"
        else:
            word = "deleted"
        self.ui.show_message(str(count) + " file(s) " + word)
        self.explorer.clear_selection()
        return count

    def rollback(self, undo_list):
        # on annule dans l'ordre inverse
        undone = 0
        for operation, source, target in reversed(undo_list):
            try:
                if operation == "copy":
                    self.file_system.delete(target)
                else:
                    self.file_system.move(target, self.file_system.dirname(source))
                undone = undone + 1
            except Exception as e:
                self.ui.show_message("Rollback error: " + str(e))
        self.ui.show_message("Operation cancelled, " + str(undone) + " operation(s) rolled back")
