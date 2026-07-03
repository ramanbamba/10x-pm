# Example: `exec-update` — before and after

Fictional product ("Lumen", a B2B analytics tool) but a real interaction pattern. The PM's raw input, what a bare LLM produces, and what the skill produces.

## The PM's raw notes

> write my exec update — big week. we finished the payments API integration, the new dashboard is in beta with 12 accounts and feedback is good, we hit some issues with the payment provider's SDK so checkout is probably slipping ~2 weeks, sent the NPS survey out, and we finally hired the senior designer

## Without the skill (typical bare-LLM output, abridged)

> **Weekly Update — Lumen Checkout & Dashboard**
>
> Hi team! Excited to share another week of great progress across our workstreams. 🎉
>
> **Wins this week:**
> - ✅ Payments API integration complete! Huge shoutout to the eng team…
> - ✅ New dashboard beta expanded to 12 accounts with very positive early feedback…
> - ✅ NPS survey launched to our customer base…
> - ✅ Senior designer offer accepted — welcome aboard!
>
> **Challenges:** We've encountered some technical complexities with the payment provider's SDK which may impact our timeline. The team is actively investigating and we'll share updates as we learn more.
>
> **Next week:** Continue beta expansion, monitor NPS responses… *(continues to ~400 words)*

The slip is in paragraph four, softened to "may impact our timeline," with no new date and no ask. An exec skims this, thinks "all good," and learns about the slip in three weeks — angry.

## With the skill

The skill first asked two questions: *"What was the original committed date for checkout?"* (Aug 15) and *"What do you need from the readers?"* (approval of new date, or a descope call). Then:

> **Checkout & Dashboard — July 4**
>
> **Headline:** Checkout slips ~2 weeks (Aug 15 → Aug 29) on payment-SDK defects; need your call by **Fri Jul 10** — accept Aug 29, or keep Aug 15 and descope saved-cards from v1.
>
> **Status:** 🟡 At risk → vs. commitment of Aug 15
>
> **Since last update**
> - Payments API integration complete; remaining risk is isolated to the provider SDK (3 open defects, provider acknowledged, fix ETA unconfirmed)
> - Dashboard beta at 12 accounts; 9/12 active weekly, top request is CSV export
>
> **Risks & what we're doing**
> - SDK fix ETA unconfirmed → daily escalation call with provider from Mon; parallel workaround spike (2 eng-days) decides feasibility by Jul 9
>
> **Asks**
> - Decision: Aug 29 with full scope, or Aug 15 with saved-cards descoped — by Fri Jul 10, else we default to Aug 29
>
> **Numbers**
> - Beta weekly-active: 9/12 accounts (target 10) · NPS survey: sent Jul 2, n=41 responses so far
>
> *(Also shipped: senior designer signed, starts Jul 20 — detail in appendix.)*

## What the skill enforced

The bad news leads instead of hiding under wins. The status is against the *original* commitment. The ask has a deadline and a stated default. The designer hire — the most fun item — got demoted to a footnote because it changes nothing for the reader. 212 words.
