import datetime as dt
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import hooks  # noqa: E402
import notes  # noqa: E402
from fields import FIELDS  # noqa: E402
from mkdocs.exceptions import PluginError  # noqa: E402


class NotesTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.docs = Path(temp.name)
        for folder, _, _ in FIELDS:
            (self.docs / folder).mkdir()

    def make(self, folder="cloud", title="A title", summary="A summary"):
        return notes.create_lesson(folder, title, summary, self.docs, dt.date(2027, 1, 2))

    def test_new_lesson_can_be_read_back(self):
        title = 'DNS: the "phone book" #1'
        path = self.make("networking", title, "It's simple: names -> numbers")
        self.assertEqual(path.name, "dns-the-phone-book-1.md")
        lesson = hooks.read_lessons(self.docs)[0]
        self.assertEqual((lesson["title"], lesson["day"], lesson["date"]), (title, 1, dt.date(2027, 1, 2)))
        self.assertEqual(lesson["summary"], "It's simple: names -> numbers")

    def test_days_count_up_across_fields(self):
        self.make("cloud", "One")
        self.make("grc", "Two")
        self.assertEqual([x["day"] for x in hooks.read_lessons(self.docs)], [1, 2])
        self.assertEqual(notes.next_day(self.docs), 3)

    def test_existing_lesson_is_not_overwritten(self):
        self.make()
        with self.assertRaises(ValueError):
            self.make()

    def test_title_without_english_is_refused(self):
        with self.assertRaises(ValueError):
            self.make(title="درس")

    def test_repeated_day_is_refused(self):
        path = self.make()
        (self.docs / "grc" / "copy.md").write_text(path.read_text(encoding="utf-8"), encoding="utf-8")
        with self.assertRaisesRegex(PluginError, "already used"):
            hooks.read_lessons(self.docs)

    def test_missing_details_are_refused(self):
        (self.docs / "grc" / "bad.md").write_text("Just text", encoding="utf-8")
        with self.assertRaisesRegex(PluginError, "missing title, day, date"):
            hooks.read_lessons(self.docs)

    def test_every_field_has_a_page(self):
        for folder, _, _ in FIELDS:
            self.assertTrue((ROOT / "docs" / folder / "index.md").is_file(), folder)


if __name__ == "__main__":
    unittest.main()
