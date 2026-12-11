# Clear Instructions (Adapted ASD-STE100 Principles)

Guidelines for writing instructions that neither humans nor AI agents can easily misread. Adapted from ASD-STE100, the Simplified Technical English specification used for aircraft maintenance manuals (53 rules, ~900 approved words; Issue 9, January 2025; free PDF at [asd-ste100.org](https://asd-ste100.org)), as discussed by Andrej Karpathy (Oct 2, 2026) and Javi Gil's guide (Nov 21, 2026).

This is not an official standard or certifiable compliance: only the clarity principles are adapted here. No controlled study establishes general LLM accuracy gains from these rules; the published examples are single-model anecdotes. Never label a document "ASD-STE100 compliant"—ASD is a trademark of the AeroSpace and Defence Industries Association of Europe, which does not certify third-party texts.

## When to use

- Step-by-step instructions someone or an agent must execute: `intent.md`, `CLAUDE.md`, `AGENTS.md`, operational SOPs, runbooks, and structured prompts.

## When not to use

- Tone-driven prose that should sound like the author: marketing, sales, or sensitive communications.
- Contracts and legal language, where subtle phrasing carries legal force. For compliance documents, only use it with the rule "keep every figure, condition, and caveat verbatim" and audit line by line.
- 100% literal enforcement: full STE is overly rigid for everyday work; aim for roughly 80% adherence and skip any rule that makes a sentence unnatural.

## The seven principles

1. **One word per concept.** If the draft uses two names for the same thing, pick one term and use it consistently.
2. **Everyday words.** Replace ornate phrasing with plain verbs and nouns ("send", not "proceed to effectuate the transmission of").
3. **Short sentences.** Keep instructions under ~20 words, explanations under ~25 words, and paragraphs under ~6 sentences. Keep normal grammar and articles—do not write telegraphic fragments.
4. **One instruction per sentence.** For multi-step procedures, use a numbered list in exact execution order.
5. **Direct commands and active voice.** Write "Send the invoice", not "The invoice should be sent." If another person or system owns a step, name the actor explicitly.
6. **Put the condition first.** Write "If X fails, do Y", not "Do Y if X fails."
7. **Preserve technical terms.** Keep product names, tools, APIs, flags, and established domain terminology unchanged and spelled identically throughout.

## Rewrite prompt (full template)

Fill in the bracketed placeholders before pasting:

```text
I am pasting an instruction document. It will be read by [AUDIENCE: A NEW TEAMMATE, CUSTOMER, OPERATIONS TEAM, OR AI AGENT].

Rewrite it in clear English using these seven rules adapted from aircraft maintenance manuals (ASD-STE100). Apply them at 80%: if a rule makes a sentence unnatural, skip it in that sentence.

1. One word per concept. If the draft names the same thing two ways, choose one term and use it throughout.
2. Everyday words. Replace formal or padded words with plain language.
3. Short sentences. Aim for at most 20 words per instruction and 25 words per explanation.
4. One instruction per sentence. Turn multi-step procedures into a numbered list in execution order.
5. Direct commands in active voice. Write "Send the invoice", not "The invoice must be sent." Name the owner whenever another role executes a step.
6. Condition first. Write "If X happens, do Y", rather than putting the condition at the end.
7. Keep my technical terms untouched: [PRODUCT NAMES, TOOLS, FLAGS, DOMAIN TERMS].

Keep these three hard limits:
- Do not alter any facts: figures, deadlines, prices, names, and conditions must stay identical.
- Do not add steps, advice, or data that are missing from the source text.
- If something is unclear or missing, do not guess. Leave it as-is and list it at the end under "Open Questions".

At the end, list which terms you unified: which term you kept and which synonyms you removed.

Here is the text:

[PASTE TEXT HERE]
```

Short tail prompt for quick edits: `Rewrite these instructions for clarity following ASD-STE100 principles at 80%; preserve all facts and conditions verbatim.`

## Mandatory checks before use

1. **Facts one by one:** Check every figure, deadline, price, identifier, and safety condition against the original. Shorter prose can accidentally drop critical constraints.
2. **Open Questions:** Answer every flagged ambiguity and regenerate if needed.
3. **Unified terms:** Verify the chosen terms and scan for any stray synonym.
4. **Dry run:** Have someone unfamiliar with the task follow the instructions unassisted (or test an agent on ~5 realistic cases) and fix every step where they stall.

## Sources

- ASD-STE100 specification (Issue 9, Jan 2025): [asd-ste100.org](https://asd-ste100.org)
- Andrej Karpathy X post (Oct 2, 2026): [x.com/karpathy/status/2105819303471976479](https://x.com/karpathy/status/2105819303471976479)
- Javi Gil guide (ES, Nov 21, 2026): [javiggil.com/2aecd05a20c5](https://www.javiggil.com/2aecd05a20c5)
