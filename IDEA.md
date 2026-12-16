# Save the Oversalted Soup — idea notes

## The problem

A full pot of vegetable soup is far too salty, guests arrive in 20 minutes,
and only ordinary kitchen staples are available. The entry must be one
practical rescue plan in plain English, at most 120 words and 780 characters,
with numbered steps, real amounts and times, and one line explaining why it
works. No brands, no links.

## Rescue science: dilution is the only real fix

Salt dissolved in soup cannot be pulled back out by anything in a normal
kitchen. The salt concentration is simply:

    concentration = total salt / total liquid volume

So there are only two levers:

1. **Remove salty liquid** — every cup of broth ladled out takes its share of
   the salt with it.
2. **Add unsalted volume** — water, unsalted vegetables, noodles, or serving
   over unsalted rice/bread spreads the remaining salt over more food.

Worked example for a typical 8-cup pot:

- Ladle out 3 cups of broth: 5/8 of the salt remains (62.5%).
- Add back 2 cups hot water plus 1 cup unsalted vegetables or noodles:
  volume is restored to about 8 cups, but the salt is still only 62.5% of
  the original — a noticeable, roughly one-third-plus cut.
- If it is still too salty, swapping one more cup of broth for hot water
  takes the remaining salt to about 4/8 = 50% of the original.
- Serving over unsalted rice or with plain bread dilutes each mouthful
  further without changing the pot.

Saving the ladled-out broth instead of discarding it wastes the least food:
it can flavour a future soup once diluted, and spoonfuls can be returned if
the rescue overshoots and the soup tastes bland. That makes the plan
reversible in both directions, which matters under time pressure.

Acid (lemon juice or vinegar) and fat (butter or olive oil) do not remove
salt, but they balance flavour and soften how salty each spoonful tastes.
They are a supporting step, not the fix itself — the plan says so honestly
in its closing line.

Timing fits the 20 minutes: ladling and adding hot water takes about
2 minutes, small-diced vegetables or small noodles simmer tender in
8–10 minutes, and tasting/adjusting/serving takes the last few minutes.
Hot water (not cold) keeps the pot near a simmer so no time is lost
reheating.

## Rejected myths and weak ideas

- **Raw potato halves to "absorb" the salt**: a potato absorbs salty liquid
  roughly in proportion to the liquid it takes up, so it removes little more
  salt than ladling out the same volume — and it needs cooking time the
  20-minute window does not spare. Weak and unreliable; not used.
- **Sugar to cancel salt**: a pinch can mask harshness, but at the amounts
  needed for a far-too-salty pot it makes sweet soup, and the salt is still
  there. Rejected as the main fix.
- **Just add more water to the full pot**: a full pot has no room; it would
  overflow or need a second pot and far more vegetables to stay soup rather
  than salty water. Removing broth first is what makes room.
- **Bread slices floated on top to soak up salt**: absorbs a little surface
  broth, far too little to matter, and leaves soggy bread. Rejected.
- **Boiling it down**: evaporation concentrates salt — the opposite of the
  goal. Rejected outright.
- **Dairy alone (cream/milk)**: fat softens perception, but without dilution
  the salt level barely moves, and it changes the soup's character. Fat is
  kept only as a small supporting step.

## Candidate plans considered

1. **Potato + sugar folk remedy** — cheap and famous, but does not credibly
   cut salt in 20 minutes. Rejected.
2. **Double the soup** (second pot, equal unsalted batch, combine) — halves
   the concentration, but needs double vegetables, a second pot, and more
   cooking than 20 minutes comfortably allows; also leaves twice as much
   soup. Rejected on time and waste.
3. **Ladle-out-and-replace dilution** — remove 3 cups broth (save it), add
   2 cups hot water + 1 cup quick unsalted vegetables/noodles, simmer
   8–10 minutes, finish with acid and fat, taste and adjust either way,
   serve over unsalted rice or plain bread. Chosen.
4. **Serve as a sauce over lots of unsalted rice** — works per mouthful but
   abandons the soup the guests were promised and still tastes salty.
   Kept only as the final serving step of plan 3, not the whole plan.

## Why the chosen plan wins

- **It really works**: the salt cut is arithmetic, not folklore — about
  37% less salt after the first swap, about 50% if the second swap is
  needed, before counting the unsalted rice or bread at serving.
- **Doable under stress**: six short numbered steps, one pot, ordinary
  staples, amounts in cups/tablespoons, one simmer time, and a taste test
  with a clear fix in either direction.
- **Fits 20 minutes**: roughly 2 minutes to swap, 8–10 minutes to simmer,
  a few minutes to finish and serve.
- **Wastes least**: the removed broth is saved for a future diluted soup or
  returned by spoonfuls; nothing is thrown away.
- **Honest mechanism**: the closing line credits dilution for lowering the
  salt and acid/fat only for softening perceived saltiness.

## Length discipline

The plan is written to satisfy both limits at once: at most 120 words and
at most 780 characters in `/output/entry.txt`. `main.py` validates both
counts, rejects blank output, and reads the file back to verify what was
written. Exact counts are reported in `README.md`.
