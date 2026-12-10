# Magic Prompt v2 Implementation Plan

**Goal:** Route work from evidence and keep optional skill installation explicit.

**Architecture:** Keep `SKILL.md` as the entry point; move advanced recipes into a reference and keep the optional diagnostic read-only.

**Tech Stack:** Agent Skills Markdown and Python standard library.

**Spec:** [Magic Prompt v2](../../magic-prompt-v2.md).

## Scope

- [x] Record behavioral scenarios for idea, partial ticket, PR, clean host and unavailable review.
- [x] Add Doctor regression tests for a clean install, custom roots, stale links, unsafe names, and retired installer behavior.
- [x] Implement native routing and scoped discovery; update the Quick Start.
- [ ] Run the behavioral scenarios in Claude Code and Codex before release.
