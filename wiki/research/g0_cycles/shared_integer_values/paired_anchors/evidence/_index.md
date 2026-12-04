---
name: research/g0_cycles/shared_integer_values/paired_anchors/evidence
desc: >-
  Exact witnesses, complete small necklace and rational-box tests, and deterministic primitive block perturbations.
tags: []
sources: []
created: 2026-10-27T17:23:23Z
updated: 2026-12-04T02:12:50Z
---

# research/g0_cycles/shared_integer_values/paired_anchors/evidence

[[research/g0_cycles/shared_integer_values/paired_anchors/_index|..]]

[[research/g0_cycles/shared_integer_values/paired_anchors/evidence/main.py|main.py]]: ...

***

From the repository root, run

```sh
uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/paired_anchors/evidence/main.py
```

The full check uses exact integers, Fraction and python-flint. Allow
several minutes. It reads the six principal words and seven physical
controls from the neighboring cyclic-norm evidence asset, and constructs
the additional witnesses explicitly in `util/coupled_checks.py` and
`util/paired_checks.py`. The offset-47 and offset-125 controls make
nine controls in all. No source file in private working storage or
cached success output is needed. The arithmetic imports the retained
balanced-return helper by path in this repository.

The witness checks cover the actual thirty-six-state common cyclic
factor, its coupled odometer identity, four integer Sylvester
determinants, the sharp stabilization example, the nonintegral stable
counterexample, all 99 primitive minimum-three necklaces at (8,13),
the wrong-root example, the distinct roots at nineteen, repeated
words with 6,12,18 blocks, sixteen exact block perturbations, the
three-swap failure, the nonpolygon vanishing sum and the 27 transient.
Every physical positive integer control preserves its complete D;
signed controls are checked at their literal forcing and closing edge.

The default also reruns these three domains:

- **Necklaces.** All positive compositions for 2<=K<=14 and every E
  with 3^K<2^E and 2^E*3^K<=10^K. Keep the strictly smallest cyclic
  rotation, rejecting repeated words, and then check all exact source
  heights. The 30,424 admitted minimum-three necklaces each use the
  first minimum-discrepancy cut of that rotation. Both C_pm and C_pm0
  are strict on every admitted input. This does not enumerate all
  possible minimum-discrepancy cuts of each word.
- **Rational cycles.** For every odd c<=3001 coprime to three, enumerate
  the finite odd map 3n+c inside n<=300000. Keep cycles wholly in that
  box with gcd(c,n)=1 and minimum n>=3c; there are 248. None exceeds
  the checked maximum length 200. All give strict opposite-anchor
  bounds. A strict upper bound for C_2 is reached at the first stable
  state in 224 cases and at the second in 24. An orbit leaving the
  box is not followed; no assertion about larger cycles is made.
- **Block trials.** Use (3,1,1) and (2,2,1) blocks. All 64 and 4096
  patterns of lengths six and twelve are proposed; 48 and 3924 remain
  after rejecting repeated words and sources below three. At lengths
  24 and 36 use 400 seeded random patterns at each length, followed
  by the specified sparse patterns in `util/finite_domains.py`, seed
  250627. There are 448 and 472 proposals, admitting 438 and 458 trials.
  These larger trials may repeat. Both opposite-anchor bounds are
  strict on all 4868 admitted trials in total.

`--quick` checks the witnesses and the complete 99-necklace exclusion,
but omits these three larger domains. It explicitly reports reduced
coverage. Every failed obligation exits nonzero, also under `python -O`.
No files are written. The finite results do not prove either uniform
supplier, and this author evidence does not confer independent standing.
