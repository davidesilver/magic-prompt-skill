# Magic Prompt

**One command that picks up where your work actually is.**

Start with a rough idea, a ticket with unfinished code, or a PR awaiting review. Magic Prompt reads the evidence it can access and takes the next useful step. It asks only when the answer changes the work or permission is needed.

| You have | It does next |
| --- | --- |
| A vague idea | Explores options and asks the question that changes the plan. |
| A ticket and a partial diff | Checks what's already done and continues the first real gap. |
| A PR ready for review | Checks acceptance criteria, runs native tests, and seeks independent review when warranted and available. |

## Quick Start

Install as an ordinary [Agent Skill](https://agentskills.io/specification), not a plugin. Here is a project-local example for a POSIX shell:

```bash
# From the project you want to work on, choose ONE host directory:
skill_dir=.claude/skills   # Claude Code; use .agents/skills for Codex
mkdir -p "$skill_dir"
git clone https://github.com/davidesilver/magic-prompt-skill.git "$skill_dir/magic-prompt-skill"
```

Open your coding agent in that project. In Claude Code, use `/magic-prompt-skill`; in Codex, invoke `$magic-prompt-skill` from the skills picker. Where an existing installation exposes `/kickoff`, that alias still works; it is not a second skill. If the host has no skill loader, point it at [SKILL.md](SKILL.md) and ask it to follow the workflow.

Example: “Resume the checkout retry ticket. Keep the public API unchanged.” A linked ticket helps, but isn't required. For setup diagnostics, `python3 <skill-directory>/scripts/doctor.py --only find-skills` checks files on disk and does not install anything. Python is optional.

## No stack required

Start with native tools and project checks. If an optional skill materially improves the next step, Magic Prompt proposes one vetted candidate, gives its source and intended scope, and asks before installing. If it isn't installed, the skill explains the fallback and continues when it can. See the [discovery protocol](references/skill-discovery.md).

With multiple agents, separate the builder from the reviewer when that buys something. With one agent, run native checks and label the second pass self-review, not independent review. Councils, richer planning, and cross-agent review are [optional recipes](references/advanced-workflows.md), not a checklist.

Try the [three starting-state scenarios](docs/routing-scenarios.md) to evaluate the workflow on your own host.

## Further reading

- [Anthropic's study of Claude Code usage](https://www.anthropic.com/research/claude-code-expertise)
- [Riccardo Belli Contarini's practical brief](https://www.riccardobelli.com/manager/)

MIT · [License](LICENSE)
