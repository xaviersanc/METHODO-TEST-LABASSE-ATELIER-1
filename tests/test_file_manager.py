import unittest

from fakes import FakeExplorer, FakeFileSystem, FakeUI
from file_manager import FileManager


def build(selection, existing=None, failing=()):
    fs = FakeFileSystem(selection if existing is None else existing, failing)
    ui = FakeUI()
    explorer = FakeExplorer(selection)
    return FileManager(explorer, fs, ui), fs, ui, explorer


class TestNominal(unittest.TestCase):
    def test_copy_copies_each_selected_file(self):
        fm, fs, ui, ex = build(['/a/x', '/a/y'])
        fm.copy_files('/dst')
        self.assertEqual(fs.calls, [('copy', '/a/x', '/dst'), ('copy', '/a/y', '/dst')])
        self.assertIn('2 file(s) copied', ui.messages)
        self.assertEqual(ex.files, [])

    def test_move_moves_each_selected_file(self):
        fm, fs, ui, ex = build(['/a/x'])
        fm.move_files('/dst')
        self.assertEqual(fs.calls, [('move', '/a/x', '/dst')])
        self.assertIn('1 file(s) moved', ui.messages)

    def test_delete_deletes_each_selected_file(self):
        fm, fs, ui, ex = build(['/a/x', '/a/y'])
        fm.delete_files()
        self.assertEqual(fs.calls, [('delete', '/a/x'), ('delete', '/a/y')])
        self.assertIn('2 file(s)/folder(s) deleted', ui.messages)

    def test_empty_selection_does_nothing(self):
        fm, fs, ui, ex = build([])
        fm.delete_files()
        self.assertEqual(fs.calls, [])


if __name__ == '__main__':
    unittest.main()
