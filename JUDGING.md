# Self-judging record — Release Notes From Real Life

Judge criteria, in order (from the published brief):
1. Reads as a real one-line changelog/release note about an everyday habit or minor life bug.
2. Lands a real joke or twist a reader gets on the first pass — not a pun with a shrug.
3. Names a concrete moment, object, sound or number from the habit itself.
4. Fewest words, funniest phrase LAST, never explains the joke.
5. Flat, factual, unflattering release-note voice — no motivational uplift.

## Candidate pool (8 drafts, different habits/bugs)

1. **Chair** — "Fixed: the bedroom chair no longer accepts laundry. Regression: the floor does, at the same nightly rate."
2. **Tabs** — "Fixed memory leak: browser now closes tabs older than 30 days; 212 tabs were closed, 212 were reopened from history."
3. **Fridge** — "Known issue: opening the fridge a third time still does not change its contents; user opens it a fourth."
4. **Gym** — "v0.0.1: Gym membership renewed for the 14th consecutive month; attendance module has never been imported."
5. **Snooze** — "v3.2.0: Alarm now fires at 6:30, 6:39 and 6:48 as separate events; all three are dismissed by the same thumb."
6. **Coffee** — "v1.7: Coffee intake reduced from four cups to three; the fourth is now classified as a meeting."
7. **Memory** — "Bug #4417: 'I'll remember it, no need to write it down' — failure rate 100% across 6 years of field testing."
8. **Meal prep** — "Deprecated: the Sunday meal-prep containers. They are stored unopened until they qualify as archaeology."

Working best after drafting: the chair, tightened to
"Fixed: laundry now goes straight to the wardrobe. Closed as duplicate of the chair, which is the wardrobe."

## Round 1 — chair vs invented field rivals

Rivals:
- R1: "v2.0: Snooze limit raised from 3 to 9. Productivity unchanged; the extra hour is now official."
- R2: "Fixed: fridge light no longer the only light on at 2 a.m. User still opens it twice, just in case dinner changed its mind."
- R3: "Deprecated: New Year's resolutions v2024. Superseded by v2025 and v2026, all with identical notes: 'This time for real.'"

Scoring in order:
- C1: all four read as real changelogs about everyday habits. Tie.
- C2: chair's reveal (the chair IS the wardrobe) lands on first pass; R2's "dinner changed its mind" is whimsical rather than a twist; R1 and R3 land but softer. Chair ahead.
- C3: chair is the WEAKEST here — chair/wardrobe are concrete objects, but R1 (3 to 9), R2 (2 a.m.) and R3 (v2024–v2026) all carry numbers or a clock time; the chair line has none.
- C4: chair ends on its funniest phrase ("which is the wardrobe"). Good.
- C5: all flat; no uplift anywhere. Tie.

**Verdict:** chair wins round 1 on C2/C4, but C3 is a real hole.
**Fix applied:** give the chair a date and tracker-native wording →
"Fixed: laundry now goes straight to the wardrobe. Closed as duplicate: the chair has been the wardrobe since 2019." (this is the line first written into main.py)

## Round 2 — revised chair vs fresh rivals

Rivals:
- R4: "v0.9: Alarm moved from 6:30 to 6:15 to 'get up earlier'. Wake-up time unchanged; the betrayal now starts 15 minutes sooner."
- R5: "Patched: the 3 a.m. wake-up. Patch notes advise drinking water and going back to sleep; the patch is the problem wearing a hat."
- R6: "Resolved: 47 browser tabs closed in the spring clean. 46 were documentation. All 47 are back; one is this changelog."

Scoring in order:
- C1/C2: revised chair beats R4 (its "betrayal" drifts editorial) and R5 (the hat metaphor explains its own joke, violating C4 as well). R6 is a genuine threat: clean twist, self-referential closer.
- C3: R6's 47/46 numbers are more specific than the chair's single year.
- C4: chair's two-sentence structure spends words before the reveal; R6 is tighter per beat.

**Findings (the important ones):**
1. The chair still only ties or trails on C3 against strong rivals.
2. **Disqualifying risk:** the sponsor's own brief uses "the chair that quietly became a wardrobe" as one of its three worked examples (alongside the 3 a.m. wake-up and the gym membership at v0.0.1). A chair-wardrobe line reads as a paraphrase of the prompt, and risks colliding with the house anchor texts. The gym candidate dies for the same reason.
3. Decision: retire the chair (and gym). Promote the tabs and coffee candidates — original angles, no overlap with the brief's examples — plus the fridge as third contender.

## Round 3 — tabs vs fridge vs coffee, vs fresh rivals

Contenders (revised):
- Tabs: "v5.2: Tabs now auto-close after 30 days; 212 were closed on Monday, and 212 came back from history on Tuesday."
- Fridge: "Known issue: a third look in the fridge does not change its contents. A fourth look has been scheduled anyway."
- Coffee: "v1.7: Coffee cut from four cups a day to three; the fourth, at 3 p.m., is now logged as a meeting."

Rivals:
- R7: "v4.0.2: 'Five more minutes' now correctly labelled as 40. The snooze button has accepted the correction and ignored it."
- R8: "Known issue #0300: waking at 3 a.m. remains unfixed; the workaround is a glass of water and lying about going back to sleep."
- R9: "Hotfix: coffee machine moved 2 metres closer to the desk. Meetings attended on time as a result: 0."

Scoring in order:
- C1: all read as real release notes on everyday habits. Tie.
- C2: coffee's twist (the "cut" is defeated by reclassifying the fourth cup as a meeting) and R7's relabelled 40 minutes both land first-pass. Tabs' symmetric 212/212 lands too. Fridge's twist is the field's most common fridge gag — predictable.
- C3: tabs is strongest (212, 30 days, Monday/Tuesday). Coffee close behind (four cups, three, 3 p.m.). R8's #0300 is sharp but it is the brief's own 3 a.m. example — same derivative risk as the chair.
- C4: coffee wins **by much more** — it is the shortest line of the three, nothing is explained, and the funniest phrase ("logged as a meeting") is the last phrase. Tabs ends on a weekday with the joke landing mid-line; fridge is tight but its punch ("scheduled anyway") is quieter.
- C5: all flat and unflattering; coffee's failed "cut" is the most unflattering outcome of the three.

**Verdict:** coffee wins round 3. Per the brief's own rule (first differing criterion decides unless a later one differs by much more), C3 slightly favours tabs but C4 favours coffee by a wide margin, and C2 is level — coffee takes it.
**Final fix applied:** "at 3 p.m." was added to the coffee draft during this round to close most of the C3 gap without touching the ending.

## Final line

"v1.7: Coffee cut from four cups a day to three; the fourth, at 3 p.m., is now logged as a meeting."

- 98 characters, single line, UTF-8.
- main.py was first written with the round-2 chair line, then edited to this final line after round 3 — two genuine authorship operations.
