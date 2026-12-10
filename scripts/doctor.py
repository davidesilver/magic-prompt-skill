#!/usr/bin/env python3
"""Read-only inventory of optional Agent Skills files; not a runtime loader."""

import argparse
from pathlib import Path
import re
import shutil


EXAMPLES = ("find-skills", "brainstorming", "grill-me", "diagnosing-bugs", "tdd", "claudex-loop")
DEFAULT_PROJECT_ROOTS = (".agents/skills", ".claude/skills")
DEFAULT_HOME_ROOTS = (
    ".agents/skills", ".claude/skills", ".codex/skills", ".gemini/config/skills",
    ".openclaw/skills", ".hermes/skills",
)
SKILL_NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")


def _is_windows_terminal_wt(wt_path):
    if not wt_path:
        return False
    norm = wt_path.replace("/", "\\").lower()
    return "windowsapps" in norm and norm.endswith("\\wt.exe")


def check_optional_tools():
    wt_path = shutil.which("wt")
    if _is_windows_terminal_wt(wt_path):
        wt_path = None
    runners = {
        "codex": ("Builder economico (livello 2)", "npm install -g @openai/codex"),
        "agy": ("Builder per task semplici o ripetitivi (livello 1)", "Antigravity CLI"),
        "lms": ("Modelli locali LM Studio (livello 0): elenca con `lms ls`", "LM Studio CLI"),
        "ollama": ("Modelli locali Ollama (livello 0): elenca con `ollama list`", "https://ollama.com"),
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
            "install_hint": "brew install max-sixty/worktrunk/wt or cargo install worktrunk"
        }
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--only", action="append", metavar="NAME", help="Check a specific skill; repeatable")
    parser.add_argument("--root", action="append", type=Path, help="Override default search roots; repeatable")
    parser.add_argument("--tools", action="store_true", help="Also list selected optional command-line tools")
    parser.add_argument("--fix", action="store_true", help=argparse.SUPPRESS)
    args = parser.parse_args()
    if args.fix:
        parser.error("Doctor is read-only; use your host's installer after approving a specific skill and scope.")
    names = tuple(dict.fromkeys(args.only or EXAMPLES))
    for name in names:
        if len(name) > 64 or not SKILL_NAME.fullmatch(name):
            parser.error(f"invalid skill name: {name!r}")
    roots = (
        [p.expanduser() for p in args.root]
        if args.root
        else [Path.cwd() / p for p in DEFAULT_PROJECT_ROOTS] + [Path.home() / p for p in DEFAULT_HOME_ROOTS]
    )
    print("Core workflow needs no external skills. Results are file presence, not runtime activation.")
    for name in names:
        matches = [root for root in roots if (root / name / "SKILL.md").is_file()]
        if matches:
            print(f"present on disk: {name} ({', '.join(map(str, matches))})")
        else:
            print(f"not found on disk: {name}")
    if args.tools:
        for name, result in check_optional_tools().items():
            state = "available on PATH" if result["installed"] else "not found on PATH"
            print(f"{state}: {name}")


if __name__ == "__main__":
    main()
