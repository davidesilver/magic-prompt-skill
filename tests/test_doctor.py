import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from unittest.mock import patch

# Add scripts directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "scripts")))

import doctor

SKILL_MD_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "SKILL.md"))

class TestDoctor(unittest.TestCase):
    def test_check_optional_tools_when_wt_missing(self):
        with patch("shutil.which", return_value=None):
            optional = doctor.check_optional_tools()
            self.assertIn("worktrunk (wt)", optional)
            self.assertFalse(optional["worktrunk (wt)"]["installed"])
            self.assertIsNone(optional["worktrunk (wt)"]["path"])
            self.assertIn("brew install", optional["worktrunk (wt)"]["install_hint"])

    def test_check_optional_tools_when_wt_present(self):
        with patch("shutil.which", return_value="/usr/local/bin/wt"):
            optional = doctor.check_optional_tools()
            self.assertIn("worktrunk (wt)", optional)
            self.assertTrue(optional["worktrunk (wt)"]["installed"])
            self.assertEqual(optional["worktrunk (wt)"]["path"], "/usr/local/bin/wt")

    def test_check_optional_tools_ignores_windows_terminal_wt(self):
        win_wt = r"C:\Users\davide\AppData\Local\Microsoft\WindowsApps\wt.EXE"
        with patch("shutil.which", side_effect=lambda cmd: win_wt if cmd == "wt" else None):
            optional = doctor.check_optional_tools()
            self.assertFalse(optional["worktrunk (wt)"]["installed"])
            self.assertIsNone(optional["worktrunk (wt)"]["path"])

    def test_gstack_removed_from_required_skills(self):
        self.assertNotIn("gstack", doctor.EXAMPLES)

    def test_skill_md_excludes_gstack_and_rstack_bundle(self):
        with open(SKILL_MD_PATH, "r", encoding="utf-8") as f:
            content = f.read()
        self.assertNotIn("/gstack", content)
        self.assertNotIn("## Fonti rstack", content)
        playbook = os.path.join(os.path.dirname(SKILL_MD_PATH), "references", "advanced-workflows.md")
        with open(playbook, "r", encoding="utf-8") as f:
            self.assertIn("unslop", f.read())

DOCTOR = Path(__file__).resolve().parents[1] / "scripts" / "doctor.py"

class DoctorTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.home = self.root / "home"
        self.home.mkdir()
        self.env = {**os.environ, "HOME": str(self.home), "USERPROFILE": str(self.home)}
        self.repo = self.root / "repo"
        self.repo.mkdir()

    def run_doctor(self, *args):
        return subprocess.run(
            [sys.executable, str(DOCTOR), *args], cwd=self.repo, env=self.env,
            capture_output=True, text=True, timeout=5,
        )

    def add_skill(self, root, name):
        skill = root / name
        skill.mkdir(parents=True)
        (skill / "SKILL.md").write_text("---\nname: " + name + "\n---\n", encoding="utf-8")

    def test_empty_install_is_valid(self):
        result = self.run_doctor()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("Core workflow needs no external skills", result.stdout)

    def test_only_requested_name_and_custom_runtime_root(self):
        path = self.repo / "custom-skills"
        self.add_skill(path, "example")
        self.add_skill(path, "unrelated")
        result = self.run_doctor("--only", "example", "--root", str(path))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("present on disk: example", result.stdout)
        self.assertNotIn("unrelated", result.stdout)

    def test_dangling_link_is_not_available(self):
        root = self.home / ".claude" / "skills"
        root.mkdir(parents=True)
        try:
            (root / "grill-me").symlink_to(self.root / "missing", target_is_directory=True)
        except (OSError, NotImplementedError):
            self.skipTest("symlinks unavailable")
        result = self.run_doctor("--only", "grill-me")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("not found on disk: grill-me", result.stdout)

    def test_legacy_fix_cannot_install_anywhere(self):
        source = self.home / "OneDrive" / "Skills" / "canonical"
        self.add_skill(source, "tdd")
        target = self.home / ".claude" / "skills"
        target.mkdir(parents=True)
        result = self.run_doctor("--fix", "--only", "tdd")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("read-only", result.stderr)
        self.assertFalse((target / "tdd").exists())

    def test_traversal_name_is_rejected(self):
        result = self.run_doctor("--only", "../outside")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("invalid skill name", result.stderr)

if __name__ == "__main__":
    unittest.main()
