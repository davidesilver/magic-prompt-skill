# Optional Advanced Workflows

Optional modular recipes for complex, high-risk, or multi-stage initiatives. The core rules in [SKILL.md](../SKILL.md) take precedence. Capabilities and tool names below are replaceable examples—never assume any external provider is installed or authorized.

## Session & Telemetry Guardrails

- Keep the active session model and effort setting stable; avoid switching mid-task unless explicitly requested.
- If you advise on model tiering at session start, classify the work by risk and weight (mechanical, ordinary, complex, critical) and state the recommendation in one line; if the host controls model selection, note the constraint honestly without pretending to switch models.
- Never claim context-window thresholds (e.g., 50% or 60% handoff triggers) unless real telemetry is visible in the runtime; otherwise apply only actions you can directly observe, such as writing a clean handoff note at task boundaries.
- Report missing hooks, runners, or tools as unavailable rather than simulating them.
- Sketch an ASCII wireframe and get alignment before building non-trivial graphical interfaces.
- Honor approvals the user already gave in their prompt instead of re-asking.

## Task-Sized Routing & Anti-Reinvention

Choose the shortest workflow that handles the risk and state it in one line before starting:

| Situation | Optional recipe |
| --- | --- |
| Small edit, isolated bug, doc update | Work directly; use structured debugging (`diagnosing-bugs`) if root cause is unknown. No council. |
| Ambiguous requirements | Framing + breadth/frontier mapping (`wayfinder`) + relentless Q&A (`grill-me`), one decision round or question at a time with recommended defaults. |
| Significant architectural trade-off | Convene an engineering critique (`llm-council`) scoped to that specific decision. |
| Concrete commercial decision (pricing, offer, positioning) | Run a business stress-test (`roast-room`), sized by reversibility and cost, grounded in authorized product/strategy files in the workspace. |
| Distinct technical and commercial decisions | Run each critique separately so concerns stay sharp. |

Classify non-trivial efforts explicitly as `Spike`, `Bounded`, or `Architectural`. Before designing from scratch, inspect what already exists in the repository (or use repository/skill discovery helpers such as `ponytail` or `skill-compass` if installed) and check alignment with any authorized project strategy brief. Missing optional skills follow the [skill discovery protocol](skill-discovery.md).

## Proportionate Approval Gates

- **Gate 1 (Scope & Map):** Confirm destination, scope boundaries, and open decisions before running heavy councils or writing code on non-trivial work.
- **Gate 2 (Council Synthesis):** Summarize agreements, disagreements, and blind spots—only when a council was actually convened.
- **Gate 3 (Contract & Tests):** Confirm `intent.md` and the proposed test plan before modifying production behavior on multi-step initiatives.

For small or already-approved changes, collapse to one gate or proceed directly.

## Governance & Adaptive Spec Checklist

For multi-step or multi-session projects, maintain a concise `intent.md` at the repo root capturing verbatim requirements, non-negotiable constraints, explicit non-goals, and measurable acceptance criteria.

Extend `intent.md` with only the sections the task touches:
- Full application: Product brief (what/who), technical design (components/seams), user flow (screens and actions), design brief, backend schema, and incremental delivery plan.
- Focused change: only the affected sections (often just acceptance criteria and impacted interfaces).

Keep `CLAUDE.md` or `AGENTS.md` current (tracker conventions, domain glossary, ADRs) using your host setup or available workflow skills after verifying real installed names. Use [clear-instructions.md](clear-instructions.md) when writing `intent.md`, `CLAUDE.md`/`AGENTS.md`, or agent runbooks (not for marketing or legal contracts).

## Implementation, Isolation & Verification

1. **Branch & worktree isolation:** When isolating concurrent or risky edits, run `wt switch -c "$BRANCH"` only if `worktrunk` is installed (note: on Windows, `WindowsApps\wt.EXE` is Windows Terminal, not `worktrunk`); otherwise use `git worktree add "../$BRANCH" -b "$BRANCH" <base-branch>`. Optional secret-free, non-executing template: [`templates/wt.toml`](../templates/wt.toml) (never auto-copy secret files or auto-run install hooks).
2. **Deep modules & TDD:** Design deep modules (small, clean interfaces hiding thorough internals) and drive changes with risk-proportionate Red-Green-Refactor cycles (`implement` / `tdd`). For UI or browser automation, prefer semantic/DOM-first selectors with coordinate fallback only when necessary.
3. **3-strike circuit breaker:** After 3 failed attempts on the same error, stop iterating patches; diagnose from fresh evidence (`diagnosing-bugs`) or rewind to a clean baseline.
4. **Toolchain conservation:** Preserve the repository's existing stack. Adopt alternative bundlers or doc engines (such as Rsbuild/Rslib/Rspress/Rsdoctor) only for a demonstrated technical need, and measure build/HMR behavior instead of assuming wins.
5. **Native verification:** Discover and run the repository's native build, typecheck, and test commands (`pytest`, `npm test`, `cargo test`, etc.). For web UI visual checks, use the host's built-in browser tool/subagent or local Playwright rather than delegating verification to external meta-routers.
6. **Independent cross-family review:** For high-risk changes, inspect the final diff against every `intent.md` criterion using a distinct reviewer session (for example, `/claudex-loop` with cost-tiered roles below). Never count the builder as an independent inspector.
7. **Pre-commit prose polish:** Run `unslop` (if available) on commit messages, PR descriptions, and modified documentation.

## Cost-Tiered Roles (Capable Inspector, Economical Builder)

Principle: assign the most capable available reviewer to inspect risk, and the most economical builder that can reliably execute the work. Verify actual cost and availability in the active runtime rather than assuming them.

| Tier | Work profile | Builder | Inspector (fresh session) |
| --- | --- | --- | --- |
| 0 | Mechanical routing or classification with explicit criteria | Local model if running | Coordinator re-checks the choice; no delegated approval |
| 1 | Simple or repetitive: fixtures, renames, docs, isolated tested helpers | Economical fast runner (e.g. `agy`, `builder=antigravity`) | Peer runner for low risk, otherwise strongest reviewer |
| 2 | Ordinary implementation with clear criteria and tests | Mid-tier builder (e.g. `codex`, `builder=codex`) | Strongest reviewer (e.g. Claude in a fresh session) |
| 3 | Architecture, security, billing, migrations, ambiguous or irreversible work | Strongest builder (e.g. Claude) | Independent cross-family inspector in a fresh session + coordinator verification |

- **Local models:** Before assigning Tier 0, verify loaded models (`lms ls`, `ollama list`; `doctor.py --tools` only checks if binaries exist on `PATH`). Fall back to Tier 1 if none are available. Local models propose only and never approve reviews or handle high-risk/irreversible actions.
- **Cross-agent review hint:** Pass `builder=codex|antigravity` when invoking `/claudex-loop` if that skill is installed.
- **Unavailable tiers:** If a tier's CLI is absent, quota-limited, or unstarted, state the gap explicitly and escalate one tier rather than simulating execution.
- **Attribution:** Record both requested and observed builder/inspector roles in the evidence log.

## Evidence Log & Wrap-Up

For complex multi-step work, record one concise line per meaningful step in `kickoff-log.md` or the final report:

`skill or step | resolved path | reason | status (executed / skipped + reason / blocked) | artifact | command or proof`

Never mark a step complete without an observed artifact or command result; strict enforcement requires a programmatic runner rather than Markdown instructions alone. At wrap-up, summarize the diff and check outputs, close resolved decision tickets, remove ephemeral worktrees (`wt remove` or `git worktree remove`), and create a `/handoff` note if resuming later.
