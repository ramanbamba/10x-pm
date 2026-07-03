# Claude for PMs — zero to first skill in 15 minutes

You don't need to be technical. If you can install an app and paste a command, you can run everything in this toolkit.

## 1. Pick your surface (2 min)

**Claude Desktop / Cowork** — an app. Best if you live in docs, decks, and spreadsheets and never want a terminal. Download the latest `10x-pm.plugin` from [Releases](https://github.com/ramanbamba/10x-pm/releases), open it, click install. You're done — skip to step 3.

**Claude Code** — a terminal tool. Best if you want the full agent experience: it reads and writes files in a folder, runs the red-team agents, and connects to tools. The rest of this guide assumes Claude Code.

## 2. Install Claude Code + the toolkit (5 min)

```bash
# Install Claude Code (see docs.claude.com for your platform)
npm install -g @anthropic-ai/claude-code

# Sign in happens on first run
claude

# Install the toolkit
claude plugin marketplace add ramanbamba/10x-pm
claude plugin install 10x-pm@10x-pm-marketplace
```

## 3. Set up a product workspace (3 min)

Make a folder for your product work — not code, just documents:

```
lumen-pm/
├── CLAUDE.md          ← copy from templates/CLAUDE.md, fill the brackets
├── docs/              ← PRDs, plans, memos live here
├── research/          ← interview notes, survey exports
└── data/              ← feedback CSVs, metric exports
```

The `CLAUDE.md` is the highest-leverage file: Claude reads it automatically at every session start, so your product context, vocabulary, and standards apply to everything without repeating yourself.

## 4. First runs (5 min)

Open a terminal in that folder, run `claude`, and try:

```
> write a PRD for bulk CSV export
```

Notice what happens: it doesn't write. It asks you who exactly this is for, what breaks without it, and how you'll measure success. Answer, and the PRD it produces has your answers load-bearing in it. That's the difference between a skill and a prompt.

```
> here's our feedback export — triage it   (drag the CSV in)
> write my exec update: [paste your raw notes]
> use the pre-mortem agent on docs/launch-plan.md
```

## The daily loop that compounds

The pattern that actually changes your week, once the pieces are installed:

1. **Draft with a skill** — PRD, update, plan. 10 minutes instead of 90.
2. **Attack with an agent** — `pre-mortem` on plans, `exec-reviewer` on upward docs, `customer-voice` on anything customer-facing. This is the step no prompt library has.
3. **Revise and ship.** The agent found the buried lead and the missing ask; you fixed them before your VP did.

Time cost of step 2: ~2 minutes. It's the highest-ROI habit in this repo.

## Leveling up

- **Connect your tools.** Claude Code supports MCP servers for Jira, Linear, Slack, Google Drive and hundreds more — so "triage this feedback" becomes "pull the last 30 days from our feedback board and triage it." Start at [docs.claude.com](https://docs.claude.com) → MCP.
- **Make the skills yours.** Fork the repo, edit output formats to match your company templates, keep the quality bars. Your team can install *your* fork.
- **Add your own failure modes.** Every time a document of yours gets torn up in review, ask: which check would have caught that? Add it to the relevant skill's quality bar. This is how the toolkit compounds — and a great first PR.

## Troubleshooting

- **Skill didn't trigger?** Name it: "use the prd skill to spec this out."
- **Wrong questions?** Your `CLAUDE.md` probably lacks product context — the more it knows, the fewer questions skills need to ask.
- **Output too generic?** Feed it evidence: point it at real files in `research/` and `data/`. Skills are built to refuse invention, so with no evidence they'll mark everything `[assumption]`.
