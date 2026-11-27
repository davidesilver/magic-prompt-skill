import unittest
from unittest.mock import patch
import sys
import os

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
        self.assertNotIn("gstack", doctor.REQUIRED_SKILLS)

    def test_skill_md_excludes_gstack_and_rstack_bundle(self):
        with open(SKILL_MD_PATH, "r", encoding="utf-8") as f:
            content = f.read()
        self.assertNotIn("/gstack", content)
        self.assertNotIn("## Fonti rstack", content)
        self.assertIn("unslop", content)

if __name__ == "__main__":
    unittest.main()
