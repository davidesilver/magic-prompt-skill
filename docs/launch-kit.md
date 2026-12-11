# Reorient Launch & Cutover Kit

## 1. Verified Name Collision Audit (`reorient`)

Checked against GitHub Search, GitHub Code Search (`filename:SKILL.md`), `skills.sh`, and public agent skill directories prior to cutover:

- **GitHub repositories containing `reorient`**: highest-starred repo is `wkentaro/reorientbot` (58★, robotics object reorientation); exact `*/reorient` repositories top out at 10★ (`evolutioneer/reorient`, `neuroanatomy/reorient`). Zero 1k+★ coding-agent conflicts.
- **`SKILL.md` name collisions**: 0 results on GitHub Code Search for `"name: reorient"`.
- **`skills.sh` & skill directories**: 0 existing skills named `reorient` on `skills.sh`, `skillsdirectory.com`, `tessl.io`, `mcpmarket.com`, or `skills-hub.ai`.
- **Target GitHub slug**: `davidesilver/reorient` is available.

---

## 2. Launch Status & Manual UI Checks

The repository cutover (`davidesilver/reorient`, v2 merge to `master`, GitHub Pages via [`.github/workflows/pages.yml`](../.github/workflows/pages.yml), `v2.0.0` release, and initial `skills.sh` indexing) is complete. Remaining manual checks live in the UI and host terminal:

- **Manual host scenarios:** Run the 3 demo states in [routing-scenarios.md](routing-scenarios.md) (`Rough idea`, `Half-built ticket`, `Ready PR`) in Claude Code and Codex and record the ~20-second terminal clip.
- **Social Preview:** Verify [`site/og.png`](../site/og.png) is configured under GitHub repository `Settings → General → Social preview`.
- **Optional `skills.sh` badge:** Once partner security audits pass, you can add the `skills.sh` badge to [`README.md`](../README.md):
  ```markdown
  [![skills.sh](https://skills.sh/b/davidesilver/reorient)](https://skills.sh/davidesilver/reorient)
  ```

---

## 3. 20-Second 3-State Demo Recording Script

Record one continuous terminal session showing `/reorient` adapting across three distinct domains with zero mode flags:

1. **0–6s (Rough idea: Product / Ops non-code):** Prompt `"/reorient Maybe we should validate a B2B customer delay-notification brief"` → agent checks existing workspace docs first and asks one decision-changing question (audience/channel rule with a default) without drafting outreach.
2. **6–13s (Half-built ticket: Backend / CLI engineering):** Prompt `"/reorient Resume ticket #42"` on a branch with an existing retry/CLI diff and 1 failing test → agent keeps existing work intact, isolates the gap, patches, and runs the focused check.
3. **13–20s (Ready PR: OSS Repo / Docs & CI review):** Prompt `"/reorient Review the current local diff for PR #7"` covering script and docs changes where CI ran only on an older commit → agent inspects the current diff, re-runs local checks, and reports verified results honestly.

---

## 4. Copy-Ready Launch Posts

### Show HN

- **Title:** `Show HN: Reorient – One Agent Skill that reads git/PR state before acting`
- **Body:**
  ```text
  Most coding-agent workflows assume you are starting from zero: invoke a kickoff command, answer 15 planning questions, and walk through fixed phases. In real sessions I am usually mid-flight with a half-built branch, a failing test, or a PR whose CI only ran on an older commit.

  I built Reorient (formerly magic-prompt-skill), a 51-line SKILL.md for Claude Code, Codex, Cursor, and Antigravity (MIT, zero plugins, optional read-only stdlib Doctor script).

  Yes, the core is one small Markdown file. I packaged it this way to stop four concrete failure modes I kept hitting across sessions:
  - Restarting planning from scratch when a partial diff already exists
  - Trusting stale ticket labels or CI checks from an older commit
  - Looping past three failed patches on the same error without diagnosing root cause or rewinding
  - Counting a single agent's self-review as independent review on risky changes (auth, billing, migrations, public contracts)

  How `/reorient` routes from live repository evidence:
  - Rough idea: inspects existing repo code and docs first, then asks one decision-changing question with a default
  - Partial diff: keeps unrelated edits untouched and closes the first evidenced gap
  - Ready PR: checks the current diff against acceptance criteria and re-runs native repo tests

  If you already have atomic skills installed (`grill-me`, `tdd`, `diagnosing-bugs`, `find-skills`), Reorient delegates to them when warranted. On an empty host, it works with native tools alone.

  Install: `npx skills add davidesilver/reorient`
  Repo: https://github.com/davidesilver/reorient
  Docs and 9 scenarios: https://davidesilver.github.io/reorient/

  Curious where this routing makes the wrong call on messy repos.
  ```

### X / Twitter Thread (4 posts)

1. `[attach 20s 3-state demo clip] Most coding-agent workflows assume a blank slate. Real work starts mid-flight with a partial diff, a broken test, or stale PR checks. I condensed my workflow into one 51-line Agent Skill (/reorient) that reads repo state before picking the next step.`
2. `Same /reorient command across three completely different starting points: product ops rough idea -> reads existing docs and asks 1 question; backend partial diff -> keeps existing edits and fixes the failing test; ready PR -> ignores old CI and audits the current diff.`
3. `Four guardrails inside those 51 lines (0 plugins): surface ticket vs diff conflicts before editing, stop and rewind after 3 failed patches on the same error, check existing repo code before building new, and never label self-review as independent review.`
4. `MIT licensed, works in Claude Code, Codex, Cursor, and Antigravity, standalone or alongside mattpocock/skills (grill-me, tdd, diagnosing-bugs). Install: npx skills add davidesilver/reorient | Repo: https://github.com/davidesilver/reorient`

### Reddit (`r/ClaudeAI` / `r/codex`)

- **Title:** `I replaced my multi-phase kickoff pipeline with one 51-line Agent Skill (/reorient) that reads git/ticket/test evidence before acting`
- **Body:**
  ```text
  I used to maintain a heavy 4-phase kickoff skill (`magic-prompt-skill`). Every time I opened a session mid-ticket with an existing diff or a failing test, I ended up fighting my own prompt because it wanted to run planning from scratch.

  So v2 became **Reorient**: a 51-line `SKILL.md` (with optional read-only `scripts/doctor.py`) built around four practical guardrails:
  - Routes across 8 states (unclear goal, unknown-cause bug, uncertain plan, clean start, partial diff, unverified PR, defect loop, verified done) from current git/issue/test evidence
  - Surfaces contradictions between ticket text and the current diff before editing anything
  - Stops patching after 3 identical failures to isolate root cause or rewind to a clean baseline
  - Works with native tools on an empty host, or routes to installed atomic skills (`grill-me`, `tdd`, `diagnosing-bugs`) when warranted

  To be transparent: Markdown instructions are behavioral guidance, not hard programmatic enforcement (actual gates still live in your tests and CI).

  Install: `npx skills add davidesilver/reorient` (or `git clone` into `.claude/skills/reorient` / `.agents/skills/reorient`).
  Repo: https://github.com/davidesilver/reorient
  ```

### Awesome-Lists / Skill Directory PR Blurb

```markdown
- [Reorient](https://github.com/davidesilver/reorient) - Zero-dependency, evidence-first Agent Skill (`/reorient`) for Claude Code, Codex, Cursor, and Antigravity that inspects live diffs, tickets, and tests before routing between framing, debugging, TDD implementation, and risk-gated review.
```
