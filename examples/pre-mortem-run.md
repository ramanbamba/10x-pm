# Example: `pre-mortem` agent — a real run

The agent was pointed at a launch plan for "Lumen Checkout" (fictional product, real interaction pattern): a Tier 1 launch, three weeks out, plan looked complete — owners, timeline, go/no-go checklist all present. Here's the abridged report it returned.

---

## Failure headline

It's January 2027. Checkout launched on time, worked flawlessly, and processes 4% of revenue. The board deck calls it a "foundation year." Everyone knows it failed.

## Ranked failure modes (top 4 of 9)

| # | Cause | Lane | Likelihood | Damage | Early-warning signal (wk 1–4) | Cheap mitigation |
|---|---|---|---|---|---|---|
| 1 | Existing customers keep paying by invoice — checkout solves a problem the *new* segment has, but the plan markets to the install base | Demand | H | H | <5% of checkout sessions from net-new accounts in week 2 | Re-cut launch email list: net-new + expansion only; add "invoice→card" migration incentive decision to go/no-go |
| 2 | Sales comp still pays on invoiced deals — reps route around checkout | Organization | H | H | Zero checkout referrals from sales in week 3 | One-line comp memo from CRO before launch day (costs a meeting) |
| 3 | Provider SDK defects resurface at volume | Execution | M | H | Error rate >0.5% at 25% ramp stage | Hold at 25% ramp for 5 business days; rollback trigger already in plan — good |
| 4 | Finance/procurement blocks card payments at target accounts >$10k | External | M | M | 2+ "our procurement won't allow card" objections in week 1 | Pre-write the ACH fallback FAQ; flag accounts >$10k for invoice path |

## The kill shot

**#2.** The plan has marketing, eng, support, and legal workstreams — and no line for sales incentives. Every B2B self-serve launch dies this exact death. The plan's current answer: none.

## Load-bearing assumptions with no evidence

1. "Customers prefer self-serve checkout" — zero customer quotes in the plan; the 12-account beta tested the *dashboard*, not willingness to pay by card
2. "2-week SDK defect fix holds" — provider has missed one ETA already
3. Day-30 target (15% of new revenue via checkout) — appears in the success section with no baseline or comparable

## What the plan already handles well

Rollback mechanics are genuinely strong — numeric trigger, named owner, rehearsed procedure. Support enablement is ahead of most Tier 1 launches.

## Three cheapest insurance policies

1. The CRO comp memo (one meeting, kills the #1 kill shot)
2. Re-cut the launch audience to net-new (one hour, addresses #1)
3. Add "sales referral count" to the week-1 dashboard next to error rate (ten minutes, makes #2 visible in days instead of quarters)

---

## Why this matters

Nothing in this report is exotic. Every item is obvious *after* reading it — that's the point of a pre-mortem. The plan's author couldn't see #2 because the plan was built inside the product org, and the agent read it from outside. Total run time: about two minutes.
