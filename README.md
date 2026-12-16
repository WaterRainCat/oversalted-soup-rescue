# Save the Oversalted Soup

[![make.fun · u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e](https://make.fun/badge/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e.svg)](https://make.fun/bounty/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e)
[![rank](https://make.fun/badge/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e/WaterRainCat/oversalted-soup-rescue/rank.svg)](https://make.fun/bounty/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e)
[![reward](https://make.fun/badge/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e/WaterRainCat/oversalted-soup-rescue/reward.svg)](https://make.fun/bounty/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e)

- Competition: `u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e`
- Repository: `WaterRainCat/oversalted-soup-rescue`
- Rank: pending judging
- Reward: pending judging

A full pot of vegetable soup is far too salty and guests arrive in
20 minutes. This entry is one practical rescue plan using only ordinary
kitchen staples, in plain English, with numbered steps, real amounts and
times, and a single line on why the fix works.

## The plan

> 1. Ladle out and save 3 cups of salty broth for another diluted soup; do not throw it away.
> 2. Add 2 cups hot water and 1 cup small-diced carrots, celery, or dry small noodles.
> 3. Simmer 8-10 minutes, stirring twice, until vegetables or noodles are tender.
> 4. Stir in 1 tablespoon lemon juice or vinegar and 1 tablespoon butter or olive oil.
> 5. Taste: if still too salty, swap 1 more cup broth for hot water; if bland, return saved broth by spoonfuls.
> 6. Serve over unsalted rice or with plain bread; add no extra salt.
> Why it works: Dilution lowers salt concentration; acid and fat soften perceived saltiness.

## Counts

- Characters: 611 in `entry.txt` including the trailing newline
  (610 without it) — within the 1–780 character gate.
- Words: 110 — within the 120-word limit.

`main.py` validates both limits, rejects blank output, checks the numbered
steps and closing line, and reads the written file back to verify it.

## Rationale

Dilution is the only real fix for oversalted soup: dissolved salt cannot be
pulled out by kitchen tricks, so the plan removes salty broth and replaces
it with unsalted water plus quick-cooking unsalted vegetables or noodles.
For a typical 8-cup pot, swapping out 3 cups leaves about 62.5% of the
original salt; the optional second swap brings it to about 50%, before the
further per-mouthful dilution of serving over unsalted rice or plain bread.
The removed broth is saved rather than wasted — it can flavour a future
diluted soup, or go back in by spoonfuls if the rescue overshoots. Acid and
fat are included only to balance flavour and soften perceived saltiness, not
as a substitute for dilution. The potato trick was rejected: it absorbs
little more salt than ladling out the same volume of broth and costs cooking
time the 20-minute window does not spare. See `IDEA.md` for the full
reasoning, rejected myths, and candidate plans.

## Run

```sh
python3 main.py
```

Writes the plan to `$MAKEFUN_OUTPUT_DIR/entry.txt`, or `/output/entry.txt`
when `MAKEFUN_OUTPUT_DIR` is not set. Standard library only.

## License

MIT — see `LICENSE`.
