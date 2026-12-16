import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'Atelier 1'))

from interfaces import Explorer, FileSystem, UserInterface


class FakeExplorer(Explorer):
    def __init__(self, files):
        self.files = list(files)

    def get_selected_files(self):
        return self.files

    def clear_selection(self):
        self.files = []


class FakeFileSystem(FileSystem):
    # faux systeme de fichiers en memoire, failing = fichiers qui plantent

    def __init__(self, existing=(), failing=()):
        self.files = set(existing)
        self.failing = set(failing)
        self.calls = []

    def _check(self, path):
        if path in self.failing:
            raise OSError(f"locked: {path}")

    def exists(self, path):
        return path in self.files

    def join(self, directory, name):
        return f"{directory}/{name}"

    def basename(self, path):
        return path.rsplit('/', 1)[-1]

    def dirname(self, path):
        return path.rsplit('/', 1)[0]

    def copy(self, source, destination):
        self._check(source)
        self.calls.append(('copy', source, destination))
        self.files.add(self.join(destination, self.basename(source)))

    def move(self, source, destination):
        self._check(source)
        self.calls.append(('move', source, destination))
        self.files.discard(source)
        self.files.add(self.join(destination, self.basename(source)))

    def delete(self, path):
        self._check(path)
        self.calls.append(('delete', path))
        self.files.discard(path)


class FakeUI(UserInterface):
    def __init__(self, choices=()):
        self.messages = []
        self.choices = list(choices)
        self.error_prompts = []

    def show_message(self, message):
        self.messages.append(message)

    def error_choice(self, message):
        self.error_prompts.append(message)
        return self.choices.pop(0)
