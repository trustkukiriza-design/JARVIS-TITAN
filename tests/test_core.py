import tempfile
import unittest
from pathlib import Path
from jarvis_titan.calculator import calculate
from jarvis_titan.storage import Storage
from jarvis_titan.assistant import Assistant


class CalculatorTests(unittest.TestCase):
    def test_arithmetic(self):
        self.assertEqual(calculate("2 + 3 * 4"), 14)
        self.assertEqual(calculate("(10 - 4) / 2"), 3)

    def test_rejects_code(self):
        with self.assertRaises(ValueError):
            calculate("__import__('os').system('whoami')")

    def test_rejects_large_power(self):
        with self.assertRaises(ValueError):
            calculate("2 ** 99")


class StorageTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.storage = Storage(Path(self.temp.name) / "test.db")

    def tearDown(self):
        self.temp.cleanup()

    def test_notes_and_tasks(self):
        note_id = self.storage.add_note("test note")
        self.assertEqual(self.storage.list_notes()[0][0], note_id)
        self.assertTrue(self.storage.delete_note(note_id))
        task_id = self.storage.add_task("test task")
        self.assertTrue(self.storage.complete_task(task_id))
        self.assertEqual(self.storage.list_tasks()[0][2], 1)


class AssistantTests(unittest.TestCase):
    def test_basic_commands(self):
        with tempfile.TemporaryDirectory() as folder:
            assistant = Assistant(Storage(Path(folder) / "assistant.db"))
            self.assertEqual(assistant.handle("who are you"),
                             "I am J.A.R.V.I.S. TITAN, your lightweight personal assistant.")
            self.assertEqual(assistant.handle("calc 6*7"), "42")
            self.assertIn("COMMANDS", assistant.handle("help"))


if __name__ == "__main__":
    unittest.main()
