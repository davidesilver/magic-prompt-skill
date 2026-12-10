---
name: magic-prompt-skill
description: Detect the current state of a task and take the next useful step, from brainstorming through implementation and independent review, with or without external skills. Use when explicitly invoked as /magic-prompt-skill or /kickoff, or selected by the host for end-to-end software and project work.
---

# Magic Prompt

One entry point, not a mandatory pipeline. Recover the work in progress, choose the next useful step, act, and re-evaluate after new evidence. Use the same entry point for an idea, a ticket, a partial diff, or a PR. No plugin, tracker, external skill, model family, or agent runner is required.

## 1. Recover state before asking

Start read-only. Read the current request and the project's instructions. Use only relevant, accessible sources: linked issue/PR, approved brief or `intent.md`, checkpoints, branch status and diff, recent commits, and actual test or CI results. In non-code work use the equivalent evidence from the deliverable. A ticket label, a prior claim, or a passing test from another revision is not proof of completion. Artifacts show what happened; the user and authorized project decisions determine what should happen. If they conflict, don't silently change scope or overwrite work.

Identify the deliverable, why it matters, boundaries, and a check for success. Infer from evidence first. Ask one question at a time, with a recommended default, only when missing information would change the outcome or proceeding would be unsafe. For a low-risk reversible assumption, state it and proceed. Never ask again for a decision already made within the same scope. Existing approvals do not authorize a wider scope or a new installation.

## 2. Route by evidence, not by phase order

| What the evidence says | Next action |
| --- | --- |
| Goal or audience is unclear | Brainstorm, compare the shortest viable approaches, and resolve the decision that changes the result. |
| Goal is clear but approach or acceptance is materially uncertain | Write a short plan with acceptance evidence; get approval where required and seek critique for a consequential decision. |
| Scope is clear and the work has not started | For a small reversible change, work directly; otherwise run the next approved plan step. |
| A partial implementation already exists | Compare it to intent, preserve unrelated changes, reproduce a reported failure if relevant, and continue the first evidenced gap. |
| Implementation appears complete but review or verification is missing | Inspect the diff against the criteria, run the project's own checks, and use independent review when warranted and available. |
| Review or a check finds a real defect | Return to the smallest corrective implementation step and re-run the relevant checks. |
| Acceptance is evidenced | Report the result and the evidence; don't reopen brainstorming or invent work. |

If helpful, print one line: **State → next action → evidence**. Scale orchestration to risk: no council, ticket, or separate plan for a trivial fix; use an authorized tracker for multi-session work if one exists, otherwise keep one compact checkpoint with intent, evidence, and next step in the conversation or an appropriate project note. Respect approval boundaries for consequential actions; a plan or review is not permission to publish, deploy, or commit.

## 3. Resolve tools for the next action only

Native tools and project checks are valid by themselves. Check the host's available tool/skill inventory first; if needed, an optional [read-only Doctor](scripts/doctor.py) can check paths on disk, not whether the active host has loaded a skill. Prefer a relevant installed skill over new dependencies. Use capabilities rather than fixed brands: framing, planning, debugging, implementation, verification, independent critique. Don't run discovery or do tool setup just because a phase has a name.

If a missing skill would materially improve the next step, use the host's discovery surface or `find-skills` if already available. If neither exists, search official sources directly when the host can browse; otherwise use the native fallback and say what couldn't be looked up. [Discovery and install protocol](references/skill-discovery.md) defines how to evaluate a candidate, ask permission, and continue when installation is declined or unavailable. Don't reveal private project context to a public discovery service.

## 4. Execute and review proportionately

Use the project's existing tools and stack. For a bug, reproduce the failure if practical; for new behavior, add a focused regression check before the change when feasible. Independently critique a consequential plan before implementation if a separate reviewer is available and authorized. After implementation, verify against the criteria and ask an independent reviewer, if warranted and authorized, to inspect the scope, acceptance evidence, and failure modes. Keep the builder and reviewer distinct; share only the authorized minimal context. If there is no separate reviewer, do a distinct self-review and identify it as such. If independent review is required by the user or project, self-review cannot substitute for it.

For complex work, [the advanced playbook](references/advanced-workflows.md) contains optional examples for councils, governance, TDD, and cross-agent review. The routing and approval rules above take precedence. No fixed providers or toolchain are mandatory.

## 5. Stop with evidence, not a completion claim

Report what changed, the exact check or artifact and its result, and any material limitation (for example, machine tests passed but independent review wasn't available). For longer work capture only meaningful steps and whether the skill was used, declined, unavailable, or replaced by a native fallback. Never claim an install, review, test or result that you have not observed.
