# Contributing to 10x-pm

Thanks for wanting to make this better. The bar for contributions is simple: **encode judgment, not templates.** A skill that just formats headings is noise. A skill that knows what to ask first, what good looks like, and what to refuse to hand-wave is signal.

## What makes a good contribution

- **New failure modes** for an existing skill's quality bar (the most valuable PR type — you found a way outputs go wrong; teach the skill to catch it)
- **Sharper interrogation questions** — questions that change the output, not checklist filler
- **A new skill** for a real PM workflow not yet covered (e.g., pricing analysis, sales enablement briefs, board-deck prep)
- **Trigger-phrase improvements** so skills fire when they should

## What gets declined

- Prompt-snippet dumps with no workflow or quality bar
- Skills that duplicate an existing one with cosmetic changes
- Anything requiring paid external services to function

## How to contribute

1. Fork, branch, and edit or add under `skills/<skill-name>/SKILL.md` or `agents/<agent-name>.md`
2. Follow the house format — every skill has these sections:
   - **Frontmatter**: `name` + third-person `description` with concrete trigger phrases
   - **Before writing anything**: the interrogation questions
   - **Workflow**: numbered steps
   - **Output format**: the template
   - **Quality bar**: explicit self-checks / failure modes
3. Test it: install your fork locally and run the skill on a real (sanitized) input. Paste the before/after in the PR description.
4. Open a PR with a one-paragraph rationale: what judgment does this add?

## Style rules

- Skill bodies are instructions **for Claude**, written imperative and verb-first ("Ask the user…", not "You should ask…")
- Keep SKILL.md under ~200 lines; move deep reference material to a `references/` subdirectory
- kebab-case for all file and directory names
- No hardcoded absolute paths, no credentials, no company-confidential examples

## Versioning

Semver. New skills bump minor; fixes bump patch.
