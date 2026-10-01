---
name: research/spine_potential/g2_prime_top_density_kill_l528/routes/tape_anchor_bridge_package/evidence/verify/HARNESS_NOTES
title: Bridge-package verifier harness
desc: |
  How to run the structurally disjoint reproduction
  (verify_tape_anchor_bridge.py) — reverse radix decoding, homogeneous bit and
  pair matrices with direct fixed points, exact rational shortcut
  iteration — and the catalog of inputs that make each leg fail,
  from the bridge-constant mutation to the two-hop ternary
  non-nesting witness.
tags: []
sources: []
created: 2026-08-05T00:00:00Z
updated: 2026-09-05T00:54:50Z
---

# Bridge-package verifier harness

***

Run from the repository root (stdlib only, exact `int`/`Fraction`
arithmetic; about five seconds):

```sh
python3 collatz/research/spine_potential/g2_prime_top_density_kill_l528/routes/tape_anchor_bridge_package/evidence/verify/verify_tape_anchor_bridge.py
```

Exit 0 with the printed `TAPE_ANCHOR_BRIDGE_DISJOINT_REPRO PASS` line is the
record; a failing leg prints its exact refuting input. The script never imports
the route's author code.

## Structural disjointness

The author's utility recurs on `(H, D, C)` with `itertools.product`, forms
the anchor closure, substitutes the displayed bridge, and simulates it.
This leg instead:

1. decodes finite populations from integer radix codes in the reverse
   order;
2. composes the literal parity maps as homogeneous bit matrices and solves
   their tape fixed point directly;
3. independently composes pair-level homogeneous matrices and solves their
   anchor fixed point; and
4. directly iterates rational shortcut maps for the boundary-return audit.

Thus a wrong author carry recurrence, terminal-depth index,
tuple-population generator, or bridge substitution is not shared by this
reproduction.

## Legs and concrete failing inputs

- **Periodic affine bridge / count.** The exact period-one word
  `d=(1), g=(1)` fails after the bridge mutation `-1 -> +1`: its anchor
  closure is `m=1`, its true tape seed is `1`, and the mutant gives `3`.
  The radix population must total `340`; omitting period-4 radix code
  `255`, `d=g=(2,2,2,2)`, makes it `339`.
- **Ladder congruences / author population.** Prefix `d=(1,2), g=(1)`
  fails after the denominator mutation `2^H-3^D -> 2^H+3^D`: the correct
  and mutant dyadic residues are respectively `5` and `3` modulo `8`. The
  author's 64-prefix family must recount as 64 rows; all 64 are prefixes
  of the constant word and have only one distinct closure rational.
- **Nesting attack.** The valid two-hop prefix `d=(1,2,1), g=(1,1)` is an
  actual failing input for a two-prime reading of "the rungs nest": its
  3-adic residues are `2 (mod 3)` and `25 (mod 27)`, but `25 mod 3 = 1`.
  Its dyadic residues do nest: `29 mod 8 = 5`. It lies in the
  infinite-word domain by continuing with `d_j = g_j = 1`.
- **Return biconditional.** The hand input `(d_0,d_1,g_0) = (1,2,1)` would
  make the leg fail if the mismatched boundary returned; exact iteration
  sends `-3/5` to `-1/5`. The broader census exhausts `d_j in {1,2,3}`,
  `g_j in {1,2,3}`, and `1 <= N <= 5`; omitting its terminal
  `N=5, depth_code=728, gap_code=242` input makes the total `199286`.
- **Twin cycle.** The input `5` makes the leg fail if the `3n-1` shortcut
  images are not exactly `5 -> 7 -> 10 -> 5`.

The two mutation controls deliberately exit nonzero (3) when detection
succeeds:

```sh
python3 collatz/research/spine_potential/g2_prime_top_density_kill_l528/routes/tape_anchor_bridge_package/evidence/verify/verify_tape_anchor_bridge.py --mutation bridge-plus
python3 collatz/research/spine_potential/g2_prime_top_density_kill_l528/routes/tape_anchor_bridge_package/evidence/verify/verify_tape_anchor_bridge.py --mutation denominator-plus
```

File names. The verifier's legs retained under `evidence/verify/` keep the
checks they had when frozen and are filed under names that say what they check;
their printed sentinels and docstrings name the subject rather than the batch
label they were frozen with, and no check, datum or verdict was edited.
