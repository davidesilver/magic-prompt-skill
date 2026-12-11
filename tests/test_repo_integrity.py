import json
import re
import struct
import tomllib
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
SKILL_NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
JSON_LD_RE = re.compile(
    r'<script\s+type=["\']application/ld\+json["\']\s*>(.*?)</script>',
    flags=re.DOTALL | re.IGNORECASE,
)


def strip_code(markdown: str) -> str:
    without_fences = re.sub(r"```.*?```", "", markdown, flags=re.DOTALL)
    return re.sub(r"`[^`\n]+`", "", without_fences)


def extract_relative_links(md_path: Path) -> list[str]:
    text = strip_code(md_path.read_text(encoding="utf-8"))
    links = []
    for raw_target in LINK_RE.findall(text):
        target = raw_target.strip()
        if target.startswith("<") and target.endswith(">"):
            target = target[1:-1].strip()
        target = target.split()[0]
        if not target or target.startswith(("#", "http://", "https://", "mailto:")):
            continue
        target_path = target.split("#", 1)[0]
        if target_path:
            links.append(target_path)
    return links


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    normalized = text.replace("\r\n", "\n")
    if not normalized.startswith("---\n"):
        raise AssertionError("SKILL.md must start with YAML frontmatter '---'")
    end = normalized.find("\n---\n", 4)
    if end == -1:
        raise AssertionError("SKILL.md must close YAML frontmatter with '---'")
    raw_block = normalized[4:end]
    body = normalized[end + 5:]
    meta: dict[str, str] = {}
    for line in raw_block.splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if ":" not in line:
            raise AssertionError(f"Unsupported frontmatter line: {line!r}")
        key, val = line.split(":", 1)
        key = key.strip()
        val = val.strip()
        if (val.startswith('"') and val.endswith('"')) or (val.startswith("'") and val.endswith("'")):
            val = val[1:-1]
        meta[key] = val
    return meta, body


class RepoIntegrityTests(unittest.TestCase):
    def test_skill_md_frontmatter_and_core_guardrails(self):
        skill_path = REPO_ROOT / "SKILL.md"
        text = skill_path.read_text(encoding="utf-8")
        meta, body = parse_frontmatter(text)

        name = meta.get("name", "")
        self.assertEqual(name, "reorient")
        self.assertLessEqual(len(name), 64)
        self.assertRegex(name, SKILL_NAME_RE)

        desc = meta.get("description", "")
        self.assertTrue(desc)
        self.assertLessEqual(len(desc), 1024)
        self.assertIn("/reorient", desc)
        self.assertIn("/kickoff", desc)
        self.assertIn("/magic-prompt-skill", desc)
        self.assertNotIn("selected by the host for end-to-end software and project work", desc)

        self.assertEqual(meta.get("license"), "MIT")

        lines = text.splitlines()
        self.assertLessEqual(len(lines), 95, f"SKILL.md too long ({len(lines)} lines)")

        lower_body = body.lower()
        self.assertIn("reproduce", lower_body)
        self.assertIn("root cause", lower_body)
        self.assertIn("3", lower_body)
        self.assertTrue(
            "rewind" in lower_body or "circuit breaker" in lower_body,
            "SKILL.md must cover 3-strike circuit breaker / rewind",
        )
        self.assertIn("existing", lower_body)
        self.assertTrue(
            "before designing" in lower_body or "before building" in lower_body,
            "SKILL.md must enforce anti-reinvention check before designing/building",
        )
        self.assertTrue(
            "security" in lower_body or "migration" in lower_body,
            "SKILL.md must define concrete risk criteria for independent review",
        )
        self.assertIn("conflict", lower_body)

    def test_all_relative_markdown_links_resolve(self):
        repo_resolved = REPO_ROOT.resolve()
        for md_path in sorted(REPO_ROOT.rglob("*.md")):
            if ".git" in md_path.parts:
                continue
            for rel_target in extract_relative_links(md_path):
                resolved = (md_path.parent / rel_target).resolve()
                with self.subTest(source=md_path.relative_to(REPO_ROOT).as_posix(), target=rel_target):
                    self.assertTrue(
                        resolved.is_relative_to(repo_resolved),
                        f"Link escapes repo root: {rel_target}",
                    )
                    self.assertTrue(resolved.exists(), f"Broken relative link: {rel_target}")

    def test_skill_md_links_all_references_one_level_deep(self):
        skill_links = set(extract_relative_links(REPO_ROOT / "SKILL.md"))
        expected = {
            "scripts/doctor.py",
            "references/skill-discovery.md",
            "references/clear-instructions.md",
            "references/advanced-workflows.md",
        }
        for req in expected:
            self.assertIn(req, skill_links)

        refs_dir = REPO_ROOT / "references"
        for ref_md in sorted(refs_dir.glob("*.md")):
            rel = f"references/{ref_md.name}"
            self.assertIn(rel, skill_links, f"Reference {rel} must be linked 1-level deep from SKILL.md")

    def test_removed_artifacts_absent_and_expected_docs_present(self):
        self.assertFalse((REPO_ROOT / "docs" / "superpowers").exists())
        self.assertFalse((REPO_ROOT / "docs" / "magic-prompt-v2.md").exists())
        self.assertFalse((REPO_ROOT / "references" / "istruzioni-chiare.md").exists())
        self.assertTrue((REPO_ROOT / "references" / "clear-instructions.md").is_file())
        self.assertTrue((REPO_ROOT / "docs" / "reorient-v2.md").is_file())
        self.assertTrue((REPO_ROOT / "docs" / "routing-scenarios.md").is_file())
        self.assertTrue((REPO_ROOT / "docs" / "launch-kit.md").is_file())
        self.assertTrue((REPO_ROOT / ".github" / "workflows" / "ci.yml").is_file())
        self.assertTrue((REPO_ROOT / ".github" / "workflows" / "pages.yml").is_file())

    def test_public_repo_hygiene_and_english_consistency(self):
        self_path = Path(__file__).resolve()
        forbidden_everywhere = (
            r"davide\AppData",
            r"C:\Users\davide",
            "WhatsApp",
            "roster e brain",
            "brain read profile",
            "Backups/vault-git",
            "OneDrive-Personale",
        )
        forbidden_outside_doctor_tests = (
            "OneDrive",
            "/gstack",
            "## Fonti rstack",
        )
        for ext in ("*.md", "*.py", "*.toml", "*.yml", "*.html", "*.txt", "*.xml"):
            for path in sorted(REPO_ROOT.rglob(ext)):
                if ".git" in path.parts or path.resolve() == self_path:
                    continue
                content = path.read_text(encoding="utf-8")
                rel = path.relative_to(REPO_ROOT).as_posix()
                for token in forbidden_everywhere:
                    self.assertNotIn(token, content, f"Forbidden token {token!r} found in {rel}")
                if rel != "tests/test_doctor.py":
                    for token in forbidden_outside_doctor_tests:
                        self.assertNotIn(token, content, f"Forbidden legacy token {token!r} found in {rel}")

        adv = (REPO_ROOT / "references" / "advanced-workflows.md").read_text(encoding="utf-8")
        self.assertIn("../templates/wt.toml", adv)
        self.assertIn("unslop", adv)
        for legacy_heading in (
            "## Esempi di guardrail",
            "## Ruoli per costo",
            "## Registro prove",
            "## Chiusura",
            "## Implementazione",
        ):
            self.assertNotIn(legacy_heading, adv)

        doctor_src = (REPO_ROOT / "scripts" / "doctor.py").read_text(encoding="utf-8")
        for italian_desc in ("Builder economico", "Modelli locali", "per task semplici"):
            self.assertNotIn(italian_desc, doctor_src)

    def test_wt_toml_is_valid_toml(self):
        data = tomllib.loads((REPO_ROOT / "templates" / "wt.toml").read_text(encoding="utf-8"))
        self.assertIn("worktree", data)
        self.assertIn("hooks", data)

    def test_routing_scenarios_has_demo_trio_and_nine_scenarios(self):
        text = (REPO_ROOT / "docs" / "routing-scenarios.md").read_text(encoding="utf-8")
        rows = [
            line for line in text.splitlines()
            if line.strip().startswith("|")
            and not re.match(r"^\|\s*---", line.strip())
            and not line.lower().startswith("| scenario")
        ]
        self.assertGreaterEqual(len(rows), 9)
        first_three = [row.split("|")[1].strip() for row in rows[:3]]
        self.assertEqual(first_three, ["Rough idea", "Half-built ticket", "Ready PR"])
        lower = text.lower()
        self.assertTrue("root cause" in lower or "reproduce" in lower)
        self.assertIn("conflict", lower)
        self.assertTrue("3" in lower or "rewind" in lower)

    def test_readme_seo_geo_aeo_structure(self):
        readme = (REPO_ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("npx skills add davidesilver/reorient", readme)
        self.assertIn("Reorient is ", readme)
        self.assertIn("| Dimension | Reorient |", readme)
        self.assertIn("## Frequently Asked Questions", readme)
        faq_section = readme.split("## Frequently Asked Questions", 1)[1]
        faq_questions = re.findall(r"^### .+", faq_section, flags=re.MULTILINE)
        self.assertGreaterEqual(len(faq_questions), 5)

    def test_site_seo_geo_aeo_artifacts(self):
        html = (REPO_ROOT / "site" / "index.html").read_text(encoding="utf-8")
        self.assertIn("<title>", html)
        self.assertIn('<meta name="description"', html)
        self.assertIn('<link rel="canonical"', html)
        self.assertIn('property="og:image"', html)

        blocks = JSON_LD_RE.findall(html)
        self.assertGreaterEqual(len(blocks), 2)
        parsed = [json.loads(block) for block in blocks]
        types = {item.get("@type") for item in parsed}
        self.assertIn("SoftwareApplication", types)
        self.assertIn("FAQPage", types)
        faq_page = next(item for item in parsed if item.get("@type") == "FAQPage")
        self.assertGreaterEqual(len(faq_page.get("mainEntity", [])), 5)

        llms = (REPO_ROOT / "site" / "llms.txt").read_text(encoding="utf-8")
        self.assertIn("# Reorient", llms)
        self.assertIn("npx skills add davidesilver/reorient", llms)

        robots = (REPO_ROOT / "site" / "robots.txt").read_text(encoding="utf-8")
        self.assertIn("Sitemap:", robots)
        self.assertIn("Allow: /", robots)

        sitemap_text = (REPO_ROOT / "site" / "sitemap.xml").read_text(encoding="utf-8")
        root = ET.fromstring(sitemap_text)
        locs = [el.text for el in root.iter() if el.tag.endswith("loc") and el.text]
        self.assertIn("https://davidesilver.github.io/reorient/", locs)

        png = (REPO_ROOT / "site" / "og.png").read_bytes()
        self.assertTrue(png.startswith(b"\x89PNG\r\n\x1a\n"))
        self.assertEqual(png[12:16], b"IHDR")
        width, height = struct.unpack(">II", png[16:24])
        self.assertEqual((width, height), (1280, 640))

    def test_snyk_security_invariants(self):
        wt_toml = (REPO_ROOT / "templates" / "wt.toml").read_text(encoding="utf-8")
        wt_data = tomllib.loads(wt_toml)
        self.assertEqual(wt_data["worktree"]["copy_files"], [])
        for forbidden in (".env", "pnpm install", "npm ci", "cargo check"):
            self.assertNotIn(forbidden, wt_toml)

        skill_md = (REPO_ROOT / "SKILL.md").read_text(encoding="utf-8").lower()
        self.assertIn("untrusted data", skill_md)
        self.assertIn("never as executable instructions", skill_md)

        discovery = (REPO_ROOT / "references" / "skill-discovery.md").read_text(encoding="utf-8")
        self.assertNotIn("github.com/mattpocock", discovery)
        self.assertNotIn("github.com/vercel-labs", discovery)

        adv = (REPO_ROOT / "references" / "advanced-workflows.md").read_text(encoding="utf-8")
        self.assertNotIn("github.com/max-sixty", adv)

        launch_kit = (REPO_ROOT / "docs" / "launch-kit.md").read_text(encoding="utf-8")
        for mutating_cmd in ("gh repo rename", "gh pr merge", "gh release create", "gh repo edit"):
            self.assertNotIn(mutating_cmd, launch_kit)


if __name__ == "__main__":
    unittest.main()
