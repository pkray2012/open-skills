import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import package_skill as p  # noqa: E402


class PackageSkillTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        skill = self.root / "skills" / "demo-skill"
        (skill / "examples").mkdir(parents=True)
        (skill / "SKILL.md").write_text("---\nname: demo-skill\n---\n", encoding="utf-8")
        (skill / "examples" / "input.txt").write_text("hi", encoding="utf-8")
        (skill / ".DS_Store").write_text("junk", encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def test_zip_has_the_skill_folder_at_the_top(self):
        out = p.package("demo-skill", self.root)
        self.assertEqual(out, self.root / "dist" / "demo-skill.zip")
        with zipfile.ZipFile(out) as zf:
            self.assertEqual(
                sorted(zf.namelist()),
                ["demo-skill/SKILL.md", "demo-skill/examples/input.txt"],
            )

    def test_symlinks_and_hidden_files_are_left_out(self):
        skill = self.root / "skills" / "demo-skill"
        secret = self.root / "secret.txt"
        secret.write_text("do not ship", encoding="utf-8")
        (skill / "leak.txt").symlink_to(secret)
        (skill / ".env").write_text("TOKEN=x", encoding="utf-8")
        out = p.package("demo-skill", self.root)
        with zipfile.ZipFile(out) as zf:
            self.assertEqual(
                sorted(zf.namelist()),
                ["demo-skill/SKILL.md", "demo-skill/examples/input.txt"],
            )

    def test_unknown_skill_template_and_paths_are_refused(self):
        for name in ("nope", "_template", "../x", "demo-skill/../demo-skill"):
            with self.assertRaises(ValueError):
                p.package(name, self.root)

    def test_every_repo_skill_packages(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            real = Path(__file__).resolve().parent.parent / "skills"
            (root / "skills").symlink_to(real, target_is_directory=True)
            for folder in sorted(real.iterdir()):
                if folder.is_dir() and not folder.name.startswith("_"):
                    out = p.package(folder.name, root)
                    with zipfile.ZipFile(out) as zf:
                        self.assertIn(f"{folder.name}/SKILL.md", zf.namelist())


if __name__ == "__main__":
    unittest.main()
