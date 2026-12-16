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
        self.assertIn('2 file(s) deleted', ui.messages)

    def test_empty_selection_does_nothing(self):
        fm, fs, ui, ex = build([])
        fm.delete_files()
        self.assertEqual(fs.calls, [])


def build_ui(selection, choices, failing=(), existing=None):
    fm, fs, ui, ex = build(selection, existing, failing)
    ui.choices = list(choices)
    return fm, fs, ui, ex


class TestErrors(unittest.TestCase):
    def test_missing_file_asks_user(self):
        fm, fs, ui, ex = build_ui(['/a/x'], [0], existing=[])
        self.assertEqual(fm.copy_files('/dst'), 0)
        self.assertEqual(len(ui.error_prompts), 1)

    def test_ignore_continues_with_next_file(self):
        fm, fs, ui, ex = build_ui(['/a/x', '/a/y'], [0], failing=['/a/x'])
        self.assertEqual(fm.delete_files(), 1)
        self.assertEqual(fs.calls, [('delete', '/a/y')])
        self.assertEqual(len(ui.error_prompts), 1)

    def test_ignore_all_asks_only_once(self):
        fm, fs, ui, ex = build_ui(['/a/x', '/a/y', '/a/z'], [1], failing=['/a/x', '/a/y'])
        self.assertEqual(fm.delete_files(), 1)
        self.assertEqual(len(ui.error_prompts), 1)

    def test_stop_halts_operation_and_keeps_selection(self):
        fm, fs, ui, ex = build_ui(['/a/x', '/a/y', '/a/z'], [2], failing=['/a/y'])
        self.assertEqual(fm.delete_files(), 1)
        self.assertEqual(fs.calls, [('delete', '/a/x')])
        self.assertEqual(len(ex.files), 3)

    def test_rollback_copy_removes_copies(self):
        fm, fs, ui, ex = build_ui(['/a/x', '/a/y'], [3], failing=['/a/y'])
        fm.copy_files('/dst')
        self.assertNotIn('/dst/x', fs.files)
        self.assertEqual(fs.calls[-1], ('delete', '/dst/x'))

    def test_rollback_copy_keeps_preexisting_target(self):
        fm, fs, ui, ex = build_ui(['/a/x', '/a/y'], [3], failing=['/a/y'],
                                  existing=['/a/x', '/a/y', '/dst/x'])
        fm.copy_files('/dst')
        self.assertIn('/dst/x', fs.files)

    def test_rollback_move_restores_files(self):
        fm, fs, ui, ex = build_ui(['/a/x', '/a/y'], [3], failing=['/a/y'])
        fm.move_files('/dst')
        self.assertIn('/a/x', fs.files)
        self.assertNotIn('/dst/x', fs.files)

    def test_unknown_choice_stops(self):
        fm, fs, ui, ex = build_ui(['/a/x', '/a/y'], [42], failing=['/a/x'])
        self.assertEqual(fm.delete_files(), 0)
        self.assertEqual(fs.calls, [])


if __name__ == '__main__':
    unittest.main()
