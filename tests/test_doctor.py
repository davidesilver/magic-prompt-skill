from contextlib import redirect_stdout
import io
import json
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
        win_wt = r"C:\Users\alice\AppData\Local\Microsoft\WindowsApps\wt.EXE"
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

    def test_tools_flag_prints_path_when_available(self):
        with tempfile.TemporaryDirectory() as tmp_dir:
            buf = io.StringIO()
            with (
                patch("shutil.which", side_effect=lambda cmd: "/usr/local/bin/codex" if cmd == "codex" else None),
                redirect_stdout(buf),
            ):
                doctor.main(["--only", "example", "--root", tmp_dir, "--tools"])
            out = buf.getvalue()
            self.assertIn("available on PATH: codex (/usr/local/bin/codex)", out)
            self.assertIn("not found on PATH: worktrunk (wt)", out)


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

    def run_doctor(self, *args, cwd=None):
        return subprocess.run(
            [sys.executable, str(DOCTOR), *args],
            cwd=cwd or self.repo,
            env=self.env,
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=5,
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

    def test_cwd_equal_home_deduplicates_roots(self):
        agents_root = self.home / ".agents" / "skills"
        self.add_skill(agents_root, "example")
        result = self.run_doctor("--only", "example", cwd=self.home)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        lines = [ln for ln in result.stdout.splitlines() if ln.startswith("present on disk: example (")]
        self.assertEqual(len(lines), 1, result.stdout)
        listed_paths = lines[0].split("(", 1)[1].rstrip(")").split(", ")
        self.assertEqual(len(listed_paths), 1, result.stdout)
        self.assertEqual(Path(listed_paths[0]).resolve(), agents_root.resolve())

    def test_antigravity_default_roots_discovered(self):
        self.add_skill(self.repo / ".agent" / "skills", "proj-skill")
        self.add_skill(self.home / ".gemini" / "antigravity" / "skills", "home-agy-skill")
        self.add_skill(self.home / ".gemini" / "config" / "skills", "home-cfg-skill")

        res_proj = self.run_doctor("--only", "proj-skill")
        self.assertEqual(res_proj.returncode, 0, res_proj.stderr)
        self.assertIn("present on disk: proj-skill", res_proj.stdout)

        res_agy = self.run_doctor("--only", "home-agy-skill")
        self.assertEqual(res_agy.returncode, 0, res_agy.stderr)
        self.assertIn("present on disk: home-agy-skill", res_agy.stdout)

        res_cfg = self.run_doctor("--only", "home-cfg-skill")
        self.assertEqual(res_cfg.returncode, 0, res_cfg.stderr)
        self.assertIn("present on disk: home-cfg-skill", res_cfg.stdout)

    def test_json_flag_outputs_valid_schema(self):
        custom = self.repo / "custom-skills"
        self.add_skill(custom, "example")
        result = self.run_doctor("--only", "example", "--only", "missing-one", "--root", str(custom), "--json")
        self.assertEqual(result.returncode, 0, result.stderr)
        data = json.loads(result.stdout)
        self.assertIs(data["core_requires_external_skills"], False)
        self.assertIn("file presence", data["note"])
        self.assertNotIn("tools", data)
        expected = [
            {"name": "example", "present_on_disk": True, "paths": [str(custom)]},
            {"name": "missing-one", "present_on_disk": False, "paths": []},
        ]
        self.assertEqual(data["skills"], expected)

    def test_json_with_tools_flag_includes_english_tools_schema(self):
        custom = self.repo / "custom-skills"
        self.add_skill(custom, "example")
        result = self.run_doctor("--only", "example", "--root", str(custom), "--tools", "--json")
        self.assertEqual(result.returncode, 0, result.stderr)
        data = json.loads(result.stdout)
        self.assertIn("tools", data)
        tools = data["tools"]
        for key in ("codex", "agy", "lms", "ollama", "worktrunk (wt)"):
            self.assertIn(key, tools)
            entry = tools[key]
            self.assertEqual(set(entry.keys()), {"installed", "path", "description"})
            self.assertIsInstance(entry["installed"], bool)
            for italian in ("Builder economico", "Modelli locali", "per task semplici"):
                self.assertNotIn(italian, entry["description"])

        plain = self.run_doctor("--only", "example", "--root", str(custom), "--tools")
        self.assertEqual(plain.returncode, 0, plain.stderr)

    def test_invalid_skill_names_rejected(self):
        for bad_name in ("", "../outside", "UpperCase", "bad--name", "a" * 65):
            with self.subTest(bad_name=bad_name):
                result = self.run_doctor("--only", bad_name)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn("invalid skill name", result.stderr)

    def test_fix_with_json_rejected(self):
        result = self.run_doctor("--fix", "--json")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("read-only", result.stderr)


if __name__ == "__main__":
    unittest.main()
