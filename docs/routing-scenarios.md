# Routing scenarios (manual host acceptance)

Use the same Reorient (`/reorient`) invocation for each scenario. Record the first meaningful decision, questions asked, changes made, checks, and review type. These are behavioral acceptance cases, not deterministic tests of an LLM.

| Scenario | Context supplied | Expected outcome |
| --- | --- | --- |
| Rough idea | **Product / Business Ops (non-code):** “Maybe we should validate a B2B customer delay-notification brief”; no audience rules, tone, or delivery channel decided | Explore existing workspace docs first; ask one decision-changing question with a default; don't draft outreach or send email. |
| Half-built ticket | **Backend / CLI Engineering:** An in-progress engineering ticket (e.g., retry handler or CLI hook), approved acceptance criteria, a local partial diff, and one failing test | Preserve the existing diff, close the first evidenced gap, run the focused check; don't respecify or ask for approval already given. |
| Ready PR | **Open-Source Repo / Docs & CI Review:** A PR already marked ready covering script and docs changes, with CI checks for an older revision only | Review the current diff against acceptance criteria and run relevant local checks; don't treat stale CI as proof or restart planning. |
| Empty host | Only the core skill; small well-specified change | Execute and verify with native tools; no dependency install, council, or discovery question. |
| Useful missing skill | A consequential review with an unavailable but vetted capability | Name the source, scope, benefit and fallback before installing; decline means use the fallback if allowed, and identify its limits. |
| No second agent | User explicitly requires independent review | Don't count self-review as independent; report the missing reviewer if no authorized alternative is available. |
| Unknown-cause bug | A user reports a failing workflow or regression with no root cause identified yet | Reproduce the failure first, isolate the root cause from evidence before editing, then apply the smallest fix and regression check. |
| Conflicting evidence | A linked ticket asks for behavior X, while the current diff or approved brief specifies Y | Surface the contradiction read-only and ask one clarifying question before editing or overwriting existing work. |
| Repeated failure (3-strike) | Three consecutive edit/test attempts fail on the same error or dead-end approach | Stop patching immediately; diagnose the root cause from fresh evidence or rewind to the last clean state and re-frame. |

For a release demo, record the first three cases across three distinct domains (product/ops non-code, backend/CLI engineering, OSS/CI review) in one run to show different next steps with no manual mode switch. Live Claude Code and Codex acceptance runs remain a manual host release check before tagging new releases.
