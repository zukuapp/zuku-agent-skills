"""Use temporary directories and no network. Run with python3 -B scripts/test_catalog.py."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase, main
from unittest.mock import patch

import catalog


class CatalogTests(TestCase):
    def setUp(self):
        self.index = catalog.inventory()
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name).resolve()
        self.dest = self.base / "skills"
        self.skill = "zuku-game-development"

    def install(self, names):
        with redirect_stdout(StringIO()):
            catalog.install(self.index, names, self.dest)

    def test_search(self):
        self.assertIn("zuku-play-measure-jumps", catalog.select(self.index, ["점프", "PlAy"]))
        self.assertNotIn("zuku-play-measure-jumps", catalog.select(self.index, ["점프"], "block"))
        self.assertEqual(list(catalog.select(self.index, ["not-a-registered-phrase"])), [])

    def test_packs(self):
        names = sum(self.index["sets"].values(), [])
        self.install(names)
        self.assertEqual(set(names), {p.name for p in self.dest.iterdir()})
        for name in set(names):
            files = catalog.files_for(name)
            self.assertEqual({str(p.relative_to(self.dest / name).as_posix()): p.read_bytes()
                              for p in (self.dest / name).rglob("*") if p.is_file()}, files)

    def test_name_refused_before_copy(self):
        for bad in ["../unknown", "/etc", "", "unknown", "zuku-unknown-example"]:
            with self.assertRaises(ValueError):
                self.install([self.skill, bad])
        self.assertFalse(self.dest.exists())

    def test_reinstall_refused_before_copy(self):
        self.install([self.skill])
        user_file = self.dest / self.skill / "SKILL.md"
        user_file.write_text("custom", encoding="utf-8")
        with self.assertRaises(ValueError):
            self.install(["zuku-zwf", self.skill])
        self.assertEqual(user_file.read_bytes(), b"custom")
        self.assertFalse((self.dest / "zuku-zwf").exists())

    def test_source_modified(self):
        with patch.object(catalog, "files_for", return_value={"SKILL.md": b"changed"}):
            with self.assertRaises(ValueError):
                self.install([self.skill])
        self.assertFalse(self.dest.exists())

    def test_linked_destination(self):
        try:
            self.dest.symlink_to(self.base / "new", target_is_directory=True)
        except OSError:
            self.skipTest("Symlinks require privileges on this host")
        with self.assertRaises(ValueError):
            self.install([self.skill])
        self.assertFalse((self.base / "new").exists())

    def test_linked_source(self):
        source = self.dest / self.skill
        source.mkdir(parents=True)
        try:
            (source / "SKILL.md").symlink_to(self.base / "missing")
        except OSError:
            self.skipTest("Symlinks require privileges on this host")
        with patch.object(catalog, "ROOT", self.base):
            with self.assertRaises(ValueError):
                catalog.files_for(self.skill)


if __name__ == "__main__":
    main()
