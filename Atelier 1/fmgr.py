# File Manager Console Application
# Code de depart genere avec Claude 3.5 Haiku, puis refactorise pour l'atelier 1
from console_ui import ConsoleUI
from file_explorer import FileExplorer
from file_manager import FileManager
from local_file_system import LocalFileSystem


def main_menu():
    explorer = FileExplorer()
    file_manager = FileManager(explorer, LocalFileSystem(), ConsoleUI())

    while True:
        print("\n--- File Explorer ---")
        print("1. Display Directory")
        print("2. Navigate")
        print("3. Go to Parent Directory")
        print("4. Select Files")
        print("5. Copy")
        print("6. Move")
        print("7. Delete")
        print("8. Quit")

        choice = input("Your choice: ")

        try:
            if choice == '1':
                explorer.display_directory_contents()
            elif choice == '2':
                index = int(input("Enter navigation index: "))
                explorer.navigate(index)
            elif choice == '3':
                explorer.go_to_parent_directory()
            elif choice == '4':
                explorer.display_directory_contents()
                indices = input("Enter file indices to select (comma-separated): ")
                explorer.file_selector.select_files_by_indices(indices, explorer.current_path)
            elif choice == '5':
                dest = input("Enter destination path for copying: ")
                file_manager.copy_files(dest)
            elif choice == '6':
                dest = input("Enter destination path for moving: ")
                file_manager.move_files(dest)
            elif choice == '7':
                file_manager.delete_files()
            elif choice == '8':
                print("Goodbye!")
                break
            else:
                print("Invalid choice")
        except Exception as e:
            print("An error occurred: " + str(e))


if __name__ == "__main__":
    main_menu()
