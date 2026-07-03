---
name: exec-update
description: Write a concise executive status update or weekly memo in SCR (Situation-Complication-Resolution) style. Use when the user says "write my exec update", "status update for leadership", "weekly update", "steering committee summary", or shares raw notes about project progress to be turned into an upward-facing memo.
---

# Exec Update

Write the update a busy executive actually reads: the headline is the message, asks are explicit, and bad news arrives before they hear it elsewhere.

## Before writing

1. Ask what changed since the last update — an update is a *delta*, not a project description.
2. Ask what the user needs from the readers: a decision, resources, air cover, or nothing. If nothing, say so in the memo ("FYI, no asks").
3. Ask about anything at risk. If the user hesitates, remind them: executives forgive slips they hear early and punish slips they discover late.

## Workflow

1. **Write the headline last, place it first.** One sentence carrying the whole message: status + most important change + the ask. The reader must get the message even if they stop there. "Project update — week 12" is a subject line, not a headline.
2. **Status with trend, not just color.** On track ↗ / At risk → / Off track ↘, against the *original* commitment. Re-baselining without saying so is lying with extra steps.
3. **Structure as SCR** — situation (where we are), complication (what's changed or threatens), resolution (what we're doing about it, what we need).
4. **Make asks decidable.** Each ask: what, from whom, by when, and what happens if not. "We need alignment" is not an ask; "Need [VP] to approve the vendor contract by Friday or launch slips 2 weeks" is.
5. **Compress ruthlessly.** 250 words max for the body. Details go in a linked appendix, not the memo.

## Output format

```markdown
**[Project] — [date]**

**Headline:** [The one sentence.]

**Status:** [🟢/🟡/🔴] [On track ↗ / At risk → / Off track ↘] vs. commitment of [original date/target]

**Since last update**
- [Material change 1 — outcome, not activity]
- [Material change 2]

**Risks & what we're doing**
- [Risk → mitigation → date it resolves or escalates]

**Asks**
- [What · from whom · by when · consequence if missed]
[or: "No asks — FYI only."]

**Numbers**
[The 2–3 metrics this project is accountable to, current vs. target]

[Appendix link for detail]
```

## Quality bar — self-check

- **Headline carries the message alone.** Cover the rest of the memo; would the exec still know what's happening and what you need?
- **Status is against original commitment**, with slips named.
- **Progress is outcomes, not activity.** "Held 6 meetings" fails; "cut checkout latency 40%" passes.
- **Bad news is in the first half**, never buried under wins.
- **Every ask has a deadline and a consequence.**
- **≤250 words.** Count them.
