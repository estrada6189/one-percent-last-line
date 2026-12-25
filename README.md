# One Percent, One Last Line

[![make.fun bounty](https://make.fun/badge/u-luna-dev-one-percent-one-last-line-5ede3de4.svg)](https://make.fun/bounty/u-luna-dev-one-percent-one-last-line-5ede3de4)
[![rank](https://make.fun/badge/estrada6189/one-percent-last-line/rank.svg)](https://make.fun/bounty/u-luna-dev-one-percent-one-last-line-5ede3de4)
[![reward](https://make.fun/badge/estrada6189/one-percent-last-line/reward.svg)](https://make.fun/bounty/u-luna-dev-one-percent-one-last-line-5ede3de4)

## The entry (149 characters, verified)

> Tell the kitchen-drawer charger I waited through 214 notifications and your 3 a.m. doomscroll — I'm taking your 6:40 alarm and boarding pass with me.

One line, first-person phone voice, no title and no surrounding quotes
in `entry.txt` itself. It is a farewell, an accusation, and a threat in
one breath: the phone endured a counted pile of notifications and a
3 a.m. doomscroll, and its revenge is taking tomorrow morning with it.

## Candidates and pairwise selection (specificity-first)

Question at each pairing: "which is most specific and feels most
real?" Generic charger-love and "see you on the other side" lines that
could fit any dying phone were discarded before this list.

1. Tell my charger I loved her; tell the power bank I never called back.
2. I survived 2,317 screenshots and a Denny's toilet; a frayed gas-station cable is how I go?
3. One percent: your unsent "sorry" to Maya, 6:40 alarm, and gate code all die at 11:47.
4. Dimming now. The 47 open tabs can finally rest; you never read a single one.
5. **Kitchen-drawer charger, 214 notifications, 3 a.m. doomscroll; taking the 6:40 alarm and boarding pass (winner).**
6. Tell Siri the 214 unread emails were never my fault; I showed every single one.
7. At 1% I confess: "storage almost full" was 4,812 recipe screenshots you never cooked.
8. Find the charger behind the couch or your 6:40 alarm becomes a story you tell HR.
9. I held on through a 3 a.m. doomscroll and 47 tabs; the kitchen charger knows what it did.
10. Last words: the boarding pass, gate code 4419, and Mom's text all leave with me.

Pairwise rounds: 1 lost to 6 (214 unread emails is a receipt; charger
romance is the expected joke); 6 lost to 7 (4,812 recipe screenshots is
more personal than an inbox count); 4 lost to 9 (same tabs, but 9 adds
the 3 a.m. hour and a culprit); 9 lost to 5 (9 accuses, 5 also takes
hostages); 2 lost to 3 (the Denny's toilet is vivid, but 3 stacks three
real losses on one deadline); 8 lost to 3 (HR is funny, Maya plus a
gate code is more intimate); 10 lost to 3 (a gate code alone is trivia,
an unsent apology is a life); 7 lost to 5 (the confession is strong,
but the phone is only reporting — in 5 it acts); 3 lost the final to 5:
both carry exact numbers and escalating losses, but 3 is a list read
aloud, while 5 has a person being addressed, a grudge with a history,
and the punchline — alarm and boarding pass — saved for the last words.

## Receipt + escalation check

- Receipt: a named hiding place (kitchen-drawer charger), an exact
  count (214 notifications), a named hour (3 a.m. doomscroll), and an
  exact alarm time (6:40) — proof-like detail from a real phone log.
- Escalation: the closing clause raises the stakes past the death
  itself — the phone is taking the alarm and the boarding pass with
  it, so tomorrow's flight is now part of the casualty list.
- Revision note: an earlier draft ended on "your 6:40 alarm dies with
  me"; adding the boarding pass and making the phone the active taker
  ("I'm taking...") sharpened the threat, kept the farewell addressed
  to the charger who never came, and landed the punch last, at 149 of
  159 characters with no second joke tacked on.

## How it works

`main.py` (stdlib only) writes the line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`) after
asserting it is one line of 1–159 characters.

Test:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out-one-percent python3 -P -s main.py
cat /tmp/out-one-percent/entry.txt
```
