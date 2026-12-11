# Magic Prompt v2: resume from evidence

- Keep the existing repo, public name, and `/magic-prompt-skill` (`/kickoff`) entry point; no plugin, mandatory registry, fixed providers, or new runtime dependencies.
- Replace kickoff-first phase gates with an evidence-first routing loop covering framing, root-cause bug diagnosis, planning, implementation, verification, 3-strike/rewind recovery, conflict surfacing, and risk-gated independent review.
- Use installed native tools first; check existing repo code before building new; discover a missing capability only when it matters, ask scoped approval before installing, and make any fallback explicit.
- Keep `scripts/doctor.py` a strictly read-only inventory (`--only`, `--root`, `--tools`, `--json`, deduplicated project/home roots including Antigravity); reject legacy `--fix`.
- Keep all `SKILL.md` references one level deep in English (`references/`), exclude personal paths or private metadata, enforce repository integrity tests via CI, and maintain manual host scenarios in `docs/routing-scenarios.md`.
