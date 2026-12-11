# Discovering Optional Capabilities

Resolve only a capability needed for the next action, not an entire toolkit.

1. Read the host's active skill/tool inventory first. Do not assume a file on disk is loaded in the runtime; verify active availability and read project instructions before picking candidates.
2. Do not fetch, browse, or download unverified third-party repositories or install scripts at runtime. If a missing capability would materially help, search only the host's built-in catalog or an already-installed read-only catalog using generic capability terms (never private ticket text, secrets, or customer data).
3. Recommend at most one generic capability or host-catalog entry with: capability needed, expected benefit, smallest scope (project over global), and the native fallback.
4. Never install skills or modify host configuration yourself without explicit user action and approval; let the user run their host's installer if they want the optional capability. Pause before any mutating step and verify runtime activation only after the user confirms installation.
5. If declined, unavailable, or unnecessary, take the native fallback immediately and state any limitation in the final report. Never ask again for the same capability in the same scope unless circumstances materially change.

## Reference

- [Agent Skills specification](https://agentskills.io/specification): open packaging and progressive discovery format.
