# LESSONS.md - One Perfect Dish: The Indonesian Recipe Bounty

## What was built
`main.py` writes one concrete recipe (944 characters) to
`/output/entry.txt`: Nasi Goreng for two, with amounts, six timed
steps, and a runny fried egg on top.

## Why it should beat the judge brief
- Concrete and cookable: every ingredient has an amount, every step
  has a time, a heat level or a doneness cue ("30 seconds until
  fragrant", "3 minutes until browned", "dark and crackling").
- Authentic: day-old jasmine rice, kecap manis, shrimp paste,
  shallot, chilli, garlic - the real aromatics of Indonesian fried
  rice, with no shortcut that changes the dish. The fried egg on top
  is the classic serving.
- Desirable: the opening lines sell aroma and texture before any
  instruction - garlic and chilli in hot oil, sweet soy
  caramelising, every grain dark, glossy and separate.
- One dish, first line to last: nothing in the text belongs to any
  other recipe.
- Dish choice: rendang would need hours and a long ingredient list
  that eats the 1000-character budget; soto ayam needs a broth
  section of its own. Nasi goreng fits the budget and still reads
  like real food.

## Verification
- Ran `python3 main.py` twice with `ENTRY_OUTPUT` redirected to two
  temp dirs: outputs byte-identical (deterministic).
- Output: 944 characters, 14 lines, valid UTF-8, zero non-ASCII -
  inside the 1-1000 character gate.
- Kit check (`node <kit>/cli/makefun.mjs check --kit <kit> --repo
  <entry dir> --worktree`): 4 passed (competition_open, snapshot,
  license_osi, entrypoint), 1 failed (transcripts_present - expected
  at this stage, the parent bundles transcripts later), 14 skipped,
  5 checked at submission.
- Grep for non-ASCII characters across the entry dir: zero CJK.
  The only non-ASCII left is the middle dot in the README badge alt
  text and footer, copied from the standard readme template.
