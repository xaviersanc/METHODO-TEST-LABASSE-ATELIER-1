import os
import shutil

from interfaces import FileSystem


class LocalFileSystem(FileSystem):
    """Implémentation réelle basée sur os et shutil."""

    def exists(self, path):
        return os.path.exists(path)

    def join(self, directory, name):
        return os.path.join(directory, name)

    def basename(self, path):
        return os.path.basename(path)

    def dirname(self, path):
        return os.path.dirname(path)

    def copy(self, source, destination):
        shutil.copy2(source, destination)

    def move(self, source, destination):
        shutil.move(source, destination)

    def delete(self, path):
        if os.path.isdir(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
