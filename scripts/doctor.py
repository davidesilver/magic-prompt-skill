#!/usr/bin/env python3
"""Read-only inventory of optional Agent Skills files; not a runtime loader."""

import argparse
import json
import os
from pathlib import Path
import re
import shutil


EXAMPLES = ("find-skills", "brainstorming", "grill-me", "diagnosing-bugs", "tdd", "claudex-loop")
DEFAULT_PROJECT_ROOTS = (".agents/skills", ".agent/skills", ".claude/skills")
DEFAULT_HOME_ROOTS = (
    ".agents/skills",
    ".claude/skills",
    ".codex/skills",
    ".gemini/config/skills",
    ".gemini/antigravity/skills",
    ".openclaw/skills",
    ".hermes/skills",
)
SKILL_NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
READ_ONLY_NOTE = "Core workflow needs no external skills. Results are file presence, not runtime activation."


def _is_windows_terminal_wt(wt_path):
    if not wt_path:
        return False
    norm = wt_path.replace("/", "\\").lower()
    return "windowsapps" in norm and norm.endswith("\\wt.exe")


def resolve_roots(custom_roots=None, cwd=None, home=None):
    if custom_roots:
        candidates = [Path(p).expanduser() for p in custom_roots]
    else:
        base_cwd = cwd or Path.cwd()
        base_home = home or Path.home()
        candidates = [base_cwd / p for p in DEFAULT_PROJECT_ROOTS] + [base_home / p for p in DEFAULT_HOME_ROOTS]
    seen = set()
    unique = []
    for root in candidates:
        key = os.path.normcase(str(root.resolve(strict=False)))
        if key not in seen:
            seen.add(key)
            unique.append(root)
    return unique


def check_optional_tools():
    wt_path = shutil.which("wt")
    if _is_windows_terminal_wt(wt_path):
        wt_path = None
    runners = {
        "codex": ("Low-cost implementation runner (tier 2)", "npm install -g @openai/codex"),
        "agy": ("Antigravity CLI runner for scoped tasks (tier 1)", "Antigravity CLI"),
        "lms": ("LM Studio local models CLI (tier 0; list with `lms ls`)", "LM Studio CLI"),
        "ollama": ("Ollama local models CLI (tier 0; list with `ollama list`)", "https://ollama.com"),
    }
    extra = {}
    for exe, (desc, hint) in runners.items():
        path = shutil.which(exe)
        extra[exe] = {"installed": path is not None, "path": path, "description": desc, "install_hint": hint}
    return {
        **extra,
        "worktrunk (wt)": {
            "installed": wt_path is not None,
            "path": wt_path,
            "description": "High-concurrency Git worktree isolation & lifecycle hooks (optional accelerator)",
            "install_hint": "brew install max-sixty/worktrunk/wt or cargo install worktrunk",
        },
    }


def inspect_skills(names, roots):
    results = []
    for name in names:
        matches = [str(root) for root in roots if (root / name / "SKILL.md").is_file()]
        results.append({
            "name": name,
            "present_on_disk": bool(matches),
            "paths": matches,
        })
    return results


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--only", action="append", metavar="NAME", help="Check a specific skill; repeatable")
    parser.add_argument("--root", action="append", type=Path, help="Override default search roots; repeatable")
    parser.add_argument("--tools", action="store_true", help="Also list selected optional command-line tools")
    parser.add_argument("--json", action="store_true", help="Emit machine-readable JSON output")
    parser.add_argument("--fix", action="store_true", help=argparse.SUPPRESS)
    args = parser.parse_args(argv)
    if args.fix:
        parser.error("Doctor is read-only; use your host's installer after approving a specific skill and scope.")
    names = EXAMPLES if args.only is None else tuple(dict.fromkeys(args.only))
    for name in names:
        if len(name) > 64 or not SKILL_NAME.fullmatch(name):
            parser.error(f"invalid skill name: {name!r}")
    roots = resolve_roots(args.root, cwd=Path.cwd(), home=Path.home())
    skills = inspect_skills(names, roots)
    if args.json:
        payload = {
            "core_requires_external_skills": False,
            "note": READ_ONLY_NOTE,
            "skills": skills,
        }
        if args.tools:
            payload["tools"] = {
                name: {
                    "installed": result["installed"],
                    "path": result["path"],
                    "description": result["description"],
                }
                for name, result in check_optional_tools().items()
            }
        print(json.dumps(payload, indent=2))
        return

    print(READ_ONLY_NOTE)
    for entry in skills:
        if entry["present_on_disk"]:
            print(f"present on disk: {entry['name']} ({', '.join(entry['paths'])})")
        else:
            print(f"not found on disk: {entry['name']}")
    if args.tools:
        for name, result in check_optional_tools().items():
            if result["installed"]:
                print(f"available on PATH: {name} ({result['path']}) - {result['description']}")
            else:
                print(f"not found on PATH: {name} - {result['description']}")


if __name__ == "__main__":
    main()
