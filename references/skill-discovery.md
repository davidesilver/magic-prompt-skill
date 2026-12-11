# Discovering and installing optional skills

Resolve only a capability needed for the next action, not an entire toolkit.

1. Read the host's skill/tool inventory. If a candidate exists only on disk, don't assume the host can invoke it; verify it in the active runtime. Read project instructions before choosing between candidates.
2. If a specific missing skill is likely to improve this task materially, search in read-only mode: the host's skill catalog, an already available `find-skills`, an approved local catalog, or an upstream repository. Search by generic capability, never by private ticket text, credentials, or customer data. A listing is a lead, not authorization or proof of quality.
3. Offer the best vetted candidate only: **name, source link and version/ref if known, benefit here, host/scope, fallback**. Inspect the actual instructions, scripts and declared permissions when available; reject unverifiable sources or unnecessary install side effects. An install request is not permission to run unrelated scripts, grant new access, write to all hosts or send work to a third party. Use a fixed verified revision when available.
4. Ask once before installation: “Install X from Y for this project, or continue with Z?” Pause and wait for approval before installing or mutating project state. Unless the missing capability is indispensable or the user explicitly says not to continue, you may do safe read-only preparation in the meantime. Default to the smallest supported scope; no global or cross-host install unless explicitly approved. After installing, verify that the host can actually load the skill; if it needs a restart, say so and don't claim activation.
5. On decline, failed install, unavailable installer/source, or no material gain, take the best native fallback and state any effect on the result. Don't ask again for the same candidate in the same scope unless circumstances materially change. If a capability is genuinely required and has no fallback, report the precise blocker.

## Optional sources, not defaults

- [Vercel Labs `find-skills`](https://github.com/vercel-labs/skills/tree/main/skills/find-skills): optional public discovery route; the core does not download or depend on it.
- [Matt Pocock's skill collection](https://github.com/mattpocock/skills): candidate source for interviewing, diagnosis and TDD; validate current names and fit before proposing one.
- [Agent Skills specification](https://agentskills.io/specification): packaging and progressive discovery, not an installer.

Keep examples as replaceable references. Update them by reviewed changes, not silent updates at invocation.
