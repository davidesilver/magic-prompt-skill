# Reorient Launch & Cutover Kit

## 1. Verified Name Collision Audit (`reorient`)

Checked against GitHub Search, GitHub Code Search (`filename:SKILL.md`), `skills.sh`, and public agent skill directories prior to cutover:

- **GitHub repositories containing `reorient`**: highest-starred repo is `wkentaro/reorientbot` (58★, robotics object reorientation); exact `*/reorient` repositories top out at 10★ (`evolutioneer/reorient`, `neuroanatomy/reorient`). Zero 1k+★ coding-agent conflicts.
- **`SKILL.md` name collisions**: 0 results on GitHub Code Search for `"name: reorient"`.
- **`skills.sh` & skill directories**: 0 existing skills named `reorient` on `skills.sh`, `skillsdirectory.com`, `tessl.io`, `mcpmarket.com`, or `skills-hub.ai`.
- **Target GitHub slug**: `davidesilver/reorient` is available.

---

## 2. Exact Launch Cutover Checklist (Execute in Order)

**Important:** Complete the rename **before** merging and running the first `npx skills add` command. `skills.sh` indexes by `owner/repo/slug` and does not merge install counts across a later rename.

1. **Run manual host acceptance scenarios (`Claude Code` + `Codex`)**
   - Test the 3 demo states in [routing-scenarios.md](routing-scenarios.md) (`Rough idea`, `Half-built ticket`, `Ready PR`) and record a ~20-second terminal clip.
2. **Rename the GitHub repository**
   ```bash
   gh repo rename reorient -R davidesilver/magic-prompt-skill
   git remote set-url origin https://github.com/davidesilver/reorient.git
   ```
3. **Upload the 1280×640 Social Preview image**
   - In GitHub: `Settings → General → Social preview → Edit → Upload an image...` and select [`site/og.png`](../site/og.png).
4. **Mark PR #1 Ready for Review & merge to `master`**
   ```bash
   gh pr ready 1 -R davidesilver/reorient
   gh pr merge 1 -R davidesilver/reorient --squash --delete-branch
   ```
5. **Enable GitHub Pages & set repository homepage**
   - In GitHub: `Settings → Pages → Build and deployment → Source: GitHub Actions`.
   - Wait for [`.github/workflows/pages.yml`](../.github/workflows/pages.yml) to go green, verify `https://davidesilver.github.io/reorient/` and `https://davidesilver.github.io/reorient/llms.txt`, then set the homepage:
   ```bash
   gh repo edit davidesilver/reorient --homepage "https://davidesilver.github.io/reorient/"
   ```
6. **Publish Release `v2.0.0`**
   ```bash
   git checkout master && git pull
   gh release create v2.0.0 -R davidesilver/reorient \
     --title "Reorient v2.0.0 — Evidence-first Agent Skill" \
     --notes "Rebranded from magic-prompt-skill to reorient. Evidence-first 8-state routing, 3-strike rewind circuit breaker, read-only doctor (--json/--tools), and zero required dependencies."
   ```
7. **Trigger `skills.sh` indexing & security audits**
   - In a scratch project directory (with `DISABLE_TELEMETRY` unset):
   ```bash
   npx skills add davidesilver/reorient
   ```
   - Wait a few minutes for `skills.sh` telemetry + automatic partner audits (`Gen Agent Trust Hub`, `Socket`, `Snyk`, `Runlayer`, `ZeroLeaks`), then verify `https://skills.sh/davidesilver/reorient/reorient`.
   - Once indexed, optionally add the `skills.sh` badge to [`README.md`](../README.md):
   ```markdown
   [![skills.sh](https://skills.sh/b/davidesilver/reorient)](https://skills.sh/davidesilver/reorient)
   ```

---

## 3. 20-Second 3-State Demo Recording Script

Record one continuous terminal session showing `/reorient` adapting across three distinct domains with zero mode flags:

1. **0–6s (Rough idea — Product / Ops non-code):** Prompt `"/reorient Maybe we should validate a B2B customer delay-notification brief"` → agent checks existing workspace docs first and asks one decision-changing question (audience/channel rule with a default) without drafting outreach.
2. **6–13s (Half-built ticket — Backend / CLI engineering):** Prompt `"/reorient Resume ticket #42"` on a branch with an existing retry/CLI diff and 1 failing test → agent keeps existing work intact, isolates the gap, patches, and runs the focused check.
3. **13–20s (Ready PR — OSS Repo / Docs & CI review):** Prompt `"/reorient Check PR #7"` covering script and docs changes where CI ran only on an older commit → agent inspects the current diff, re-runs local checks, and reports verified results honestly.

---

## 4. Copy-Ready Launch Posts

### Show HN

- **Title:** `Show HN: Reorient – An evidence-first Agent Skill that picks up mid-flight`
- **Body:**
  ```text
  Most coding-agent workflows assume a blank slate: you invoke a kickoff skill, answer 15 planning questions, and follow fixed phases from scratch. In real work, you are usually mid-flight—holding a vague idea, a ticket with a partial diff and one failing test, or a PR whose CI only ran on an older commit.

  I built Reorient (formerly magic-prompt-skill), a zero-dependency Agent Skill (SKILL.md) for Claude Code, Codex, Cursor, and Antigravity.

  Instead of enforcing fixed ceremony, Reorient starts read-only from live repository evidence (git status/diff, linked issues/PRs, test output) and routes to the shortest step that handles the risk:
  - Unclear goal -> checks existing repo patterns first, asks one decision-changing question
  - Unknown-cause bug -> reproduces and isolates root cause before editing
  - Partial diff -> preserves existing work and closes the first evidenced gap
  - 3 failures on the same error -> circuit breaker stops patching and rewinds/re-frames
  - Risky diff (auth, billing, migrations, public contracts) -> gates on independent review; single-agent runs label self-review explicitly instead of faking independent verification

  It installs with one command (`npx skills add davidesilver/reorient`) or a plain git clone, needs no plugin or Python runtime (though a read-only stdlib doctor script is included), and delegates to atomic skills like `grill-me` or `tdd` only if you already have them.

  Repo: https://github.com/davidesilver/reorient
  Docs & 9 behavioral scenarios: https://davidesilver.github.io/reorient/

  Feedback welcome—especially cases where the routing picks the wrong step on messy repos.
  ```

### X / Twitter Thread (4 posts)

1. `Most AI coding workflows fail because they assume a blank slate. Real engineering starts mid-flight: a half-built branch, a flaky failing test, or a stale PR check. Meet Reorient — an open-source, zero-dependency Agent Skill that inspects real repo state before acting. 🧵`
2. `One command across Claude Code, Codex, Cursor, and Antigravity: /reorient. Same entry point, different behavior from evidence: rough idea -> 1 question; partial diff -> close the gap without wiping work; ready PR -> audit current diff, ignore stale CI.`
3. `Built-in guardrails without plugin bloat: 3-strike circuit breaker after repeated failures, native anti-reinvention check before building new code, and honest review attribution (self-review never counts as independent review).`
4. `Zero dependencies, MIT licensed, works standalone or alongside mattpocock/skills (grill-me, tdd, diagnosing-bugs). Try it in 5 seconds: npx skills add davidesilver/reorient — GitHub: https://github.com/davidesilver/reorient`

### Reddit (`r/ClaudeAI` / `r/codex`)

- **Title:** `I replaced my multi-phase kickoff pipeline with a single zero-dependency Agent Skill (/reorient) that routes from live git/ticket/test evidence`
- **Body:**
  ```text
  Previously I maintained a heavy 4-phase kickoff skill (`magic-prompt-skill`). In practice, I rarely needed ceremony from scratch—I wanted `/reorient` to inspect `git diff`, linked issues, and failing tests first, then pick the smallest right move without re-asking settled questions or wiping partial work.

  So v2 became **Reorient**:
  - **8-state evidence routing** (idea, unknown-cause bug, plan uncertainty, clean start, partial diff, unverified PR, defect loop, verified done)
  - **Conflict surfacing & tie-breaker** when ticket text contradicts the current diff
  - **3-strike circuit breaker** (stop patching after 3 identical failures; diagnose or rewind)
  - **Zero lock-in**: works on an empty host with native tools, or delegates to installed skills like `grill-me` / `tdd` only when warranted
  - **Read-only Doctor** (`scripts/doctor.py --json --tools`): checks disk/PATH without ever modifying configs

  Install: `npx skills add davidesilver/reorient` (or `git clone` into `.claude/skills/reorient` / `.agents/skills/reorient`).
  Repo: https://github.com/davidesilver/reorient
  ```

### Awesome-Lists / Skill Directory PR Blurb

```markdown
- [Reorient](https://github.com/davidesilver/reorient) - Zero-dependency, evidence-first Agent Skill (`/reorient`) for Claude Code, Codex, Cursor, and Antigravity that inspects live diffs, tickets, and tests to route between framing, debugging, TDD implementation, and risk-gated review.
```
