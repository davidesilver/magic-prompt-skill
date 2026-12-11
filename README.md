# Reorient

**One command that picks up where your work actually is.**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Agent Skills Spec](https://img.shields.io/badge/spec-Agent%20Skills-0ea5e9.svg)](https://agentskills.io/specification)
[![Dependencies: Zero](https://img.shields.io/badge/dependencies-zero-10b981.svg)](#quick-install)
[![Agents: Claude Code | Codex | Cursor | Antigravity](https://img.shields.io/badge/agents-Claude%20Code%20%7C%20Codex%20%7C%20Cursor%20%7C%20Antigravity-111827.svg)](#quick-install)

![Reorient: evidence-first Agent Skill](site/og.png)

Reorient is an open-source, zero-dependency [Agent Skill](https://agentskills.io/specification) for **Claude Code**, **OpenAI Codex**, **Cursor**, and **Antigravity** (formerly `magic-prompt-skill`). It reads live repository state (issues, PRs, git diffs, and test output) first and routes your coding agent to the shortest step that moves the work forward.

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

Reorient is a thin router that works alongside your existing skills. When `grill-me`, `tdd`, `diagnosing-bugs`, or `find-skills` are installed, Reorient routes to them as the evidence calls for them. On an empty host, it runs with native tools alone.

| Dimension | Reorient | Heavy Multi-Agent Frameworks (Superpowers, BMAD, GSD) | Atomic Single-Purpose Skills (e.g., `mattpocock/skills`) |
| --- | --- | --- | --- |
| **Entry point** | One evidence-first command (`/reorient`) | Fixed multi-stage ceremony from scratch | Separate manual slash command per phase |
| **Required stack** | Zero dependencies (`SKILL.md` + optional stdlib Doctor) | Plugins, state files, trackers, or node runners | Individual skills per capability |
| **Mid-flight resumption** | Resumes partial diffs, tickets, or PRs without restarting | Often re-runs discovery or overwrites state | User manually decides which skill fits |
| **Compatibility** | Routes to installed atomic skills when evidence calls for them | Tends to own the full process end-to-end | High, when manually sequenced |
| **Review honesty** | Separates labeled self-review from independent review | Varies by harness | Per-skill (`code-review`, etc.) |

---

## Core Guardrails

- Inspects repo instructions, diffs, and CI read-only before acting; stale ticket labels and checks from older commits never count as proof.
- Surfaces contradictions between tickets and diffs before editing, resolving blocking ambiguities first, then bugs, implementation gaps, and review.
- Stops iterative patching after three failures on the same error so the agent isolates root cause or rewinds to a clean baseline.
- Inspects existing modules, tests, and conventions before designing or scaffolding new code.
- Reserves separate reviewer sessions for security, billing, migrations, public contracts, or multi-file architecture; single-agent passes stay labeled as self-review.
- Proposes one vetted skill with source, scope, and fallback when a missing capability clearly helps, and pauses for approval before any install ([discovery protocol](references/skill-discovery.md)).

---

## Frequently Asked Questions

### What is Reorient and how is it different from a prompt template?

Reorient is a portable Agent Skill (`SKILL.md`) that reads real repository state before choosing the next action. A static prompt template pushes every task through one fixed checklist, whereas Reorient skips ceremony on small fixes, picks up partial diffs without restarting, and asks only questions that change the outcome.

### Which AI coding agents support Reorient?

Reorient follows the open [Agent Skills specification](https://agentskills.io/specification) and works across **Claude Code**, **OpenAI Codex**, **Cursor**, **Antigravity**, **GitHub Copilot**, **Windsurf**, and any Markdown-capable coding agent. It can be installed via `npx skills add davidesilver/reorient`, cloned into `.claude/skills` or `.agents/skills`, or referenced directly from `SKILL.md`.

### Does Reorient install third-party skills or modify config automatically?

No. Reorient never downloads packages, edits global configs, or executes installers silently. Its optional [read-only Doctor script](scripts/doctor.py) inspects local disk paths and `PATH` tools without modifying anything, and any missing skill recommendation requires explicit per-project user approval under the [discovery protocol](references/skill-discovery.md).

### How does Reorient work with mattpocock/skills or find-skills?

Reorient sits in front of atomic skills and sequences them. If `grill-me`, `wayfinder`, `diagnosing-bugs`, `tdd`, or `find-skills` are already active in your runtime, Reorient calls them only when current evidence warrants that step. With no extra skills installed, it falls back to native tools and repo checks.

### How does Reorient handle single-agent vs multi-agent code review?

Reorient keeps builder and reviewer roles distinct. On high-risk edits (security, billing, migrations, public APIs, or multi-file architecture), it asks for an independent reviewer session. When only one agent is available, it runs repository checks and labels the second pass explicitly as self-review.

### Why was magic-prompt-skill renamed to Reorient?

The project began as `magic-prompt-skill` (v1), a multi-phase kickoff pipeline. Version 2 dropped the fixed phase order in favor of inspecting git diffs, tickets, and tests to orient the agent mid-flight. Renaming to `reorient` reflects what the skill actually does and separates it from image-prompt tools.

---

## Documentation & References

- [SKILL.md](SKILL.md): Core routing instructions and guardrails
- [references/skill-discovery.md](references/skill-discovery.md): Skill discovery and approval rules
- [references/clear-instructions.md](references/clear-instructions.md): Clear instructions guidelines (ASD-STE100 adapted)
- [references/advanced-workflows.md](references/advanced-workflows.md): Optional advanced recipes and cost tiers
- [docs/routing-scenarios.md](docs/routing-scenarios.md): Nine behavioral acceptance scenarios
- [docs/reorient-v2.md](docs/reorient-v2.md): Design notes (v2)
- [docs/launch-kit.md](docs/launch-kit.md): Launch and cutover kit
- [scripts/doctor.py](scripts/doctor.py): Read-only environment inventory

## Further reading

- [Anthropic's study of Claude Code usage](https://www.anthropic.com/research/claude-code-expertise)
- [Riccardo Belli Contarini's practical brief (IT)](https://www.riccardobelli.com/manager/)
- [Agent Skills specification](https://agentskills.io/specification)

MIT · [License](LICENSE)
