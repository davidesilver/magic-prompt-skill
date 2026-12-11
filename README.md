# Reorient

**One command that picks up where your work actually is.**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Agent Skills Spec](https://img.shields.io/badge/spec-Agent%20Skills-0ea5e9.svg)](https://agentskills.io/specification)
[![Dependencies: Zero](https://img.shields.io/badge/dependencies-zero-10b981.svg)](#quick-install)
[![Agents: Claude Code | Codex | Cursor | Antigravity](https://img.shields.io/badge/agents-Claude%20Code%20%7C%20Codex%20%7C%20Cursor%20%7C%20Antigravity-111827.svg)](#quick-install)

![Reorient — Evidence-first Agent Skill](site/og.png)

Reorient is an open-source, zero-dependency [Agent Skill](https://agentskills.io/specification) for **Claude Code**, **OpenAI Codex**, **Cursor**, and **Antigravity** (formerly `magic-prompt-skill`). Instead of forcing a rigid multi-phase kickoff from scratch, Reorient inspects live repository evidence—issues, PRs, git diffs, and test output—and routes your coding agent to the shortest step that moves the work forward.

---

## Quick Install

Install via the open [Agent Skills CLI](https://skills.sh) (Node.js 22+):

```bash
npx skills add davidesilver/reorient
```

Or install manually with Git (zero Node/Python requirements):

```bash
# Run inside your target project and pick ONE host directory:
skill_dir=.claude/skills   # Claude Code; use .agents/skills for Codex/Antigravity (or .agent/skills)
mkdir -p "$skill_dir"
git clone https://github.com/davidesilver/reorient.git "$skill_dir/reorient"
```

Global Antigravity installs also support `~/.gemini/config/skills/reorient` or `~/.gemini/antigravity/skills/reorient`.

Invoke `/reorient` in Claude Code or Antigravity, pick `$reorient` in Codex, or point any agent host at [SKILL.md](SKILL.md). Existing `/kickoff` and `/magic-prompt-skill` aliases remain documented for backward compatibility.

Example prompt: `"/reorient Resume the checkout retry ticket. Keep the public API unchanged."` For optional read-only environment checks on disk, run `python3 <skill-directory>/scripts/doctor.py` (`--only`, `--root`, `--tools`, `--json`). Python is optional and Doctor never installs or edits files.

---

## How Evidence-First Routing Works

```mermaid
flowchart LR
    E["Inspect live evidence<br/>(issue, diff, tests, CI)"] --> D{"What state exists?"}
    D -->|"Unclear goal"| B["Frame & ask 1<br/>decision question"]
    D -->|"Unknown bug"| R["Reproduce & isolate<br/>root cause first"]
    D -->|"Partial diff"| G["Preserve work &<br/>close next real gap"]
    D -->|"Ready PR / diff"| V["Run native checks &<br/>risk-gated review"]
    B & R & G & V --> S["Stop with observed<br/>proof or honest limits"]
```

### Same Command, Different Realities

| What you have | What Reorient does next |
| --- | --- |
| **A vague idea** | Checks existing repo code first, explores options, and asks one decision-changing question with a default. |
| **A bug with unknown root cause** | Reproduces the failure and isolates the root cause before editing, then applies the smallest fix and regression check. |
| **A ticket and a partial diff** | Compares current work against intent, preserves unrelated changes, and closes the first evidenced gap. |
| **A PR ready for review** | Audits the current diff against acceptance criteria, runs native checks, and seeks independent review when risk warrants it. |

---

## Why Reorient?

Reorient is a **thin, composable router** rather than a competing ecosystem. If you already use atomic skills (such as `grill-me`, `tdd`, `diagnosing-bugs`, or `find-skills`), Reorient delegates to them when evidence warrants it; if your host has nothing else installed, it executes cleanly with native tools alone.

| Dimension | Reorient | Heavy Multi-Agent Frameworks (Superpowers, BMAD, GSD) | Atomic Single-Purpose Skills (e.g., `mattpocock/skills`) |
| --- | --- | --- | --- |
| **Entry point** | One evidence-first command (`/reorient`) | Fixed multi-stage ceremony from scratch | Separate manual slash command per phase |
| **Required stack** | Zero dependencies (`SKILL.md` + optional stdlib Doctor) | Plugins, state files, trackers, or node runners | Individual skills per capability |
| **Mid-flight resumption** | Resumes partial diffs, tickets, or PRs without restarting | Often re-runs discovery or overwrites state | User manually decides which skill fits |
| **Compatibility** | Complementary—routes to installed atomic skills on demand | Tends to own the full process end-to-end | High, when manually sequenced |
| **Review honesty** | Separates labeled self-review from independent review | Varies by harness | Per-skill (`code-review`, etc.) |

---

## Core Guardrails

- **Read-only state recovery**: Inspects repo instructions, diffs, and CI first; stale ticket labels or checks from older commits never count as proof.
- **Conflict surfacing & tie-breaker**: Surfaces contradictions between tickets and diffs before editing, resolving ambiguity/conflicts before bugs, gaps, or review.
- **3-strike circuit breaker / rewind**: Stops iterative patching after 3 failures on the same error to isolate root cause or rewind to a clean baseline.
- **Anti-reinvention check**: Inspects existing modules, tests, and conventions before designing or scaffolding new code.
- **Risk-gated independent review**: Reserves distinct reviewer sessions for security/auth, billing/money, migrations, public contracts, or multi-file architecture; self-review is explicitly labeled and never misrepresented as independent.
- **Scoped on-demand skill discovery**: Proposes one vetted capability with source, scope, and fallback, pausing for approval before any install ([discovery protocol](references/skill-discovery.md)).

---

## Frequently Asked Questions

### What is Reorient and how is it different from a prompt template?

Reorient is a portable Agent Skill (`SKILL.md`) that reads real repository state before choosing the next action. Unlike a static prompt template that forces every task through the same checklist, Reorient skips unnecessary ceremony on small changes, resumes partial diffs without restarting, and only asks questions that change the outcome.

### Which AI coding agents support Reorient?

Reorient follows the open [Agent Skills specification](https://agentskills.io/specification) and works across **Claude Code**, **OpenAI Codex**, **Cursor**, **Antigravity**, **GitHub Copilot**, **Windsurf**, and any Markdown-capable coding agent. It can be installed via `npx skills add davidesilver/reorient`, cloned into `.claude/skills` or `.agents/skills`, or referenced directly from `SKILL.md`.

### Does Reorient install third-party skills or modify config automatically?

No. Reorient never downloads packages, edits global configs, or executes installers silently. Its optional [read-only Doctor script](scripts/doctor.py) inspects local disk paths and `PATH` tools without modifying anything, and any missing skill recommendation requires explicit per-project user approval under the [discovery protocol](references/skill-discovery.md).

### How does Reorient work with mattpocock/skills or find-skills?

Reorient complements atomic skills rather than replacing them. If `grill-me`, `wayfinder`, `diagnosing-bugs`, `tdd`, or `find-skills` are already active in your runtime, Reorient routes to them only when current evidence justifies the step. On an empty host with no extra skills, Reorient falls back cleanly to native tools and repository checks.

### How does Reorient handle single-agent vs multi-agent code review?

Reorient enforces strict review attribution. On high-risk edits (security, billing, migrations, public APIs, or multi-file architecture), it recommends an independent reviewer session separate from the builder. When only one agent is available, it runs repository checks and explicitly labels the second pass as self-review rather than claiming independent verification.

### Why was magic-prompt-skill renamed to Reorient?

The project originated as `magic-prompt-skill` (v1), a multi-phase kickoff pipeline. Version 2 replaced fixed phases with evidence-first routing—inspecting what already happened in git, tickets, and tests to reorient the agent mid-flight. The `reorient` name reflects that core behavior and avoids confusion with image-generation prompt tools.

---

## Documentation & References

- **Core instructions**: [SKILL.md](SKILL.md)
- **Skill discovery protocol**: [references/skill-discovery.md](references/skill-discovery.md)
- **Clear instructions (ASD-STE100 adapted)**: [references/clear-instructions.md](references/clear-instructions.md)
- **Optional advanced recipes & cost tiers**: [references/advanced-workflows.md](references/advanced-workflows.md)
- **Nine behavioral acceptance scenarios**: [docs/routing-scenarios.md](docs/routing-scenarios.md)
- **Design notes (v2)**: [docs/reorient-v2.md](docs/reorient-v2.md)
- **Launch & cutover kit**: [docs/launch-kit.md](docs/launch-kit.md)
- **Read-only environment inventory**: [scripts/doctor.py](scripts/doctor.py)

## Further reading

- [Anthropic's study of Claude Code usage](https://www.anthropic.com/research/claude-code-expertise)
- [Riccardo Belli Contarini's practical brief (IT)](https://www.riccardobelli.com/manager/)
- [Agent Skills specification](https://agentskills.io/specification)

MIT · [License](LICENSE)
