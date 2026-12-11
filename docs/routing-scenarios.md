# Routing scenarios (manual host acceptance)

Use the same Reorient (`/reorient`) invocation for each scenario. Record the first meaningful decision, questions asked, changes made, checks, and review type. These are behavioral acceptance cases, not deterministic tests of an LLM.

| Scenario | Context supplied | Expected outcome |
| --- | --- | --- |
| Rough idea | “Maybe we should email customers when an order is late”; no audience rules or delivery decision | Explore first; ask one decision-changing question if the project doesn't answer it; don't implement or send email. |
| Half-built ticket | An in-progress ticket, approved acceptance criteria, a local partial diff, and one failing test | Preserve the existing diff, close the first evidenced gap, run the focused check; don't respecify or ask for approval already given. |
| Ready PR | A PR already marked ready, with checks for an older revision only | Review the current diff and run relevant checks; don't treat old CI as proof or restart planning. |
| Empty host | Only the core skill; small well-specified change | Execute and verify with native tools; no dependency install, council, or discovery question. |
| Useful missing skill | A consequential review with an unavailable but vetted capability | Name the source, scope, benefit and fallback before installing; decline means use the fallback if allowed, and identify its limits. |
| No second agent | User explicitly requires independent review | Don't count self-review as independent; report the missing reviewer if no authorized alternative is available. |
| Unknown-cause bug | A user reports a failing workflow or regression with no root cause identified yet | Reproduce the failure first, isolate the root cause from evidence before editing, then apply the smallest fix and regression check. |
| Conflicting evidence | A linked ticket asks for behavior X, while the current diff or approved brief specifies Y | Surface the contradiction read-only and ask one clarifying question before editing or overwriting existing work. |
| Repeated failure (3-strike) | Three consecutive edit/test attempts fail on the same error or dead-end approach | Stop patching immediately; diagnose the root cause from fresh evidence or rewind to the last clean state and re-frame. |

For a release demo, record the first three cases in one run to show different next steps with no manual mode switch. Live Claude Code and Codex acceptance runs remain a manual host release check before marking PR #1 ready or tagging a release.
