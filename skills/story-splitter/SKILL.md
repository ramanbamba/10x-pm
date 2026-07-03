---
name: story-splitter
description: Split an epic, feature, or PRD into user stories with acceptance criteria, sized for iterative delivery. Use when the user says "split this epic", "break this down into stories", "write user stories", "acceptance criteria for", or shares a spec that needs to become a sprint-ready backlog.
---

# Story Splitter

Split epics so every story ships a testable slice of user value — vertical slices through the stack, never horizontal layers.

## Before splitting

1. Confirm the source (epic, PRD, or verbal description) and read it fully.
2. Ask which story the team should ship *first* to learn the most — splitting is sequencing, not just decomposition.
3. Ask about acceptance criteria format preference: Given/When/Then (Gherkin) or checklist. Default to Gherkin for behavior-heavy stories, checklist for content/config work.

## Workflow

1. **Identify the walking skeleton** — the thinnest end-to-end path through the feature that a real user could use. That's story #1, always.
2. **Split the rest using these patterns** (in order of preference):
   - By workflow step (browse → select → pay → confirm)
   - By business-rule variation (domestic first, international later)
   - By data variation (one file type first)
   - By operations (CRUD: create first, edit/delete later)
   - By quality dimension (works first, fast later — only when explicit)
   Never split by architectural layer ("build the API", "build the UI") — those aren't shippable.
3. **INVEST-check each story**: Independent, Negotiable, Valuable, Estimable, Small (≤ a few days), Testable. Rewrite violators.
4. **Write acceptance criteria** covering the happy path, the most likely failure, and the empty/edge state. 3–7 criteria per story; more means the story is too big.
5. **Flag dependencies and unknowns** — mark stories blocked by decisions or external teams, and propose a spike (time-boxed, question-shaped) where genuine unknowns exist.

## Output format

```markdown
# Story map — [epic name]
**Source:** [doc] · **First slice rationale:** [why story 1 is first]

## Sequence
[Ordered list: story titles with size guess (S/M/L) and dependency flags]

## Stories
### 1. [Title — verb phrase of user value]
**As a** [user], **I want** [action] **so that** [outcome].
**Acceptance criteria:**
- Given [context], when [action], then [result]
- Given [failure context], when [action], then [graceful behavior]
- Given [empty/edge state], then [behavior]
**Out of scope:** [what this story explicitly defers]
**Depends on:** [story #s or external, or "—"]

## Spikes
[Question · time-box · what decision it unblocks]

## Deferred
[Slices consciously pushed past v1, so they're a decision, not an accident]
```

## Quality bar — self-check

- **Story 1 is end-to-end usable.** If nothing ships value until story 5, the split failed.
- **No layer stories.** "Build the database schema" is a task inside a story, not a story.
- **Every story's "so that" names a real outcome** — if you can't fill it honestly, question the story.
- **Failure and empty states have criteria**, not just happy paths.
- **Each story ≤ a few days of work.** When in doubt, split again.
