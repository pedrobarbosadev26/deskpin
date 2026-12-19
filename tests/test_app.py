import tempfile
import unittest
from pathlib import Path

from app.catalog import Application, search, discover
from app.shortcuts import copy_shortcut


class AppTests(unittest.TestCase):
    def test_search(self):
        apps = [Application("Visual Studio Code", Path("code.desktop"), "Editor", "vscode", None),
                Application("Editor de Imágens", Path("paint.desktop"), "", "", None)]
        self.assertEqual(search(apps, "VISUAL code"), apps[:1])
        self.assertEqual(search(apps, "vscode"), apps[:1])
        self.assertEqual(search(apps, "VS Code"), apps[:1])
        self.assertEqual(search(apps, "imagens"), apps[1:])
        self.assertEqual(search(apps, "abc"), [])
        self.assertEqual(search(apps, ""), apps)

    def test_discover(self):
        self.assertIsInstance(discover(), list)

    def test_copy_and_no_overwrite(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            original = root / "app.desktop"
            original.write_text("[Desktop Entry]\nType=Application\nName=Teste\nExec=true\n")
            result = copy_shortcut(original, root / "desktop")
            self.assertEqual(result.path.read_bytes(), original.read_bytes())
            self.assertTrue(result.path.stat().st_mode & 0o100)
            with self.assertRaises(FileExistsError):
                copy_shortcut(original, root / "desktop")
            self.assertTrue(original.exists())

    def test_invalid_file(self):
        with self.assertRaises(ValueError):
            copy_shortcut("invalid.txt")


if __name__ == "__main__":
    unittest.main()
