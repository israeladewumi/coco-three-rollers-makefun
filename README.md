# Three Rollers, One Coco - Coco Mademoiselle inspired-by perfume recipe

[![Bounty](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186.svg)](https://make.fun/competitions/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)
[![Rank](https://make.fun/badge/israeladewumi/coco-three-rollers-makefun/rank.svg)](https://make.fun/competitions/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)
[![Reward](https://make.fun/badge/israeladewumi/coco-three-rollers-makefun/reward.svg)](https://make.fun/competitions/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)

Entry for The Coco Mademoiselle Copycat Perfume Recipe Contest on make.fun.
`main.py` deterministically writes the pinned recipe below to
`/output/entry.txt` (797 chars, inside the 1-800 character gate), after
validating length, plain ASCII, the required note phrases in brief order and
the drop arithmetic, and read-back checking the file.

## The recipe

```
Three Rollers, One Coco: layer it on skin, ready in 15 minutes
Buy once: a fragrance-oil starter set with all nine notes below, jojoba oil, three 10 ml rollers. Label them Top, Heart, Base.
Top roller: 6 Sicilian (sweet) orange, 4 bergamot (FCF, sun-safe) = 10 drops.
Heart roller: 5 May rose, 4 jasmine, 3 lychee = 12 drops.
Base roller: 2 patchouli, 1 vetiver, 3 vanilla, 2 white musk = 8 drops.
Total: 10 + 12 + 8 = 30 drops. Fill each roller with jojoba, cap, roll in palms 1 minute. No rest needed.
Patch-test Base on your inner elbow. To wear: roll Base on wrists/neck, wait 30 seconds, add Heart, then Top last, so citrus sparkle sits over the rose-jasmine-lychee bloom and soft musk trail instead of fading in the bottle.
Brighter tomorrow? One extra Top pass. Deeper? One extra Base pass.
```

## Why it works

- Every public note is visibly mapped to its layer: Sicilian orange and
  bergamot on top; May rose, jasmine and lychee in the heart; patchouli,
  vetiver, vanilla and white musk at the base.
- The arithmetic sums exactly and is stated per roller and in total:
  10 + 12 + 8 = 30 drops. No scale, no percentages, no alcohol, no
  maceration - ready in 15 minutes.
- Sourcing is one purchase, not a nine-bottle shopping list: one
  fragrance-oil starter set, jojoba oil and three roller bottles.
- Its own idea is layering on skin in reverse order - Base first, Heart,
  then Top last - so the citrus opening sits on top instead of fading in
  the bottle, and the wearer can tune each day brighter or deeper with one
  extra pass.
- Safety is built in: jojoba dilution, FCF (sun-safe) bergamot and a patch
  test before wear.

## Weakest leg

It is still a starter-set purchase: May rose, lychee and white musk are
fragrance oils, not supermarket items, and not every set carries all nine
notes. Three rollers is also more kit than one spray bottle, and a jojoba
roller wears softer and closer than an alcohol spray.

## Run

```sh
python3 -P -s main.py
cat /output/entry.txt
```

## Licence

MIT - see [LICENSE](LICENSE).
