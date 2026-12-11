# Magic Prompt

**One command that picks up where your work actually is.**

Start with a rough idea, a bug report, a ticket with unfinished code, or a PR awaiting review. Magic Prompt reads accessible evidence first and picks the shortest step that handles the risk. It asks only when missing information changes the work or permission is needed.

| You have | It does next |
| --- | --- |
| A vague idea | Explores existing code and options, then asks the decision-changing question. |
| A ticket and a partial diff | Checks what is done against intent and continues the first evidenced gap. |
| A PR ready for review | Verifies the current diff against acceptance criteria, runs native checks, and seeks independent review when warranted. |

## Quick Start

Install as an ordinary [Agent Skill](https://agentskills.io/specification), not a plugin. Here is a project-local example for a POSIX shell:

```bash
# From the project you want to work on, choose ONE host directory:
skill_dir=.claude/skills   # Claude Code; use .agents/skills for Codex/Antigravity (or .agent/skills)
mkdir -p "$skill_dir"
git clone https://github.com/davidesilver/magic-prompt-skill.git "$skill_dir/magic-prompt-skill"
```

Global Antigravity installs also support `~/.gemini/config/skills` or `~/.gemini/antigravity/skills`.

Open your coding agent in that project. In Claude Code, run `/magic-prompt-skill`; in Codex, pick `$magic-prompt-skill`; in Antigravity, invoke `/magic-prompt-skill` (or reference [SKILL.md](SKILL.md)). Existing `/kickoff` aliases keep working as the same entry point.

Example: “Resume the checkout retry ticket. Keep the public API unchanged.” For read-only diagnostics, `python3 <skill-directory>/scripts/doctor.py` checks skill files on disk (`--only`, `--root`, `--tools`, `--json`) and never modifies configuration. Python is optional.

## No stack required

Start with native tools, existing repo conventions, and local tests. If an optional skill would materially help the next step, Magic Prompt proposes one vetted candidate, names its source and scope, and waits for approval before installing—or continues with an explicit native fallback. See the [discovery protocol](references/skill-discovery.md).

With multiple agents, separate builder and reviewer for risky changes (security, billing, migrations, public contracts, or multi-file architecture). With one agent, run native checks and label the second pass self-review, never independent review. Councils, [clear-instructions guidelines](references/clear-instructions.md), and cost-tiered workflows are [optional recipes](references/advanced-workflows.md), not a mandatory checklist.

Try the [nine routing scenarios](docs/routing-scenarios.md) to evaluate behavior on your host.

## Further reading

- [Anthropic's study of Claude Code usage](https://www.anthropic.com/research/claude-code-expertise)
- [Riccardo Belli Contarini's practical brief (IT)](https://www.riccardobelli.com/manager/)

MIT · [License](LICENSE)
