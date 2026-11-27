---
name: research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/evidence
desc: "Complete finite seed-return comparisons and exact countercontrols for proposed replacements."
tags: []
sources: []
created: 2026-10-26T20:22:00Z
updated: 2026-10-26T20:22:00Z
---

# research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/evidence

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/_index|..]]

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/evidence/main.py|main.py]]: ...

***

The default `main.py` checks the non-strict seed-return comparison by
complete closure at every height through 31, using the three-free modulus.
Seeds are visited in increasing order: a previously visited tail was already
checked against a seed no larger than the current one. This is why tail
merging proves the comparison for every seed, not merely for one path per
component. The C source in `assets/return_scan.c` is recompiled under ignored
`output/`; a cap or overflow returns failure. High vertices can repeat in its
printed output, which counts occurrences only.

The default also enumerates all one-normal-two words of full length at most
256 at every height permitted by L2333's failure bound, a total of 9354687
cylinders. This is bounded in word length and uniform in height; it is not the
unbounded one-two theorem. `util/sparse_words.py` computes the domain afresh
and fails on a counterexample or an incorrect domain count.

The input `assets/diagnostic_witnesses.json` retains the complete seed-255
width path, the multiplier-five path, and the H13 gain-prefix word with its
exact rational gain. The checker replays every edge and valuation and checks
the local ordinary transition. These witnesses came from finite exact seed
enumeration; no success receipt is an input.

From the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/evidence/main.py
```

Python uses exact integers and fractions; C uses guarded unsigned 128-bit
integers. A compatible C compiler is required. Runs are sequential, normally
minutes, using at most about 0.4 GiB for the bitmap. `--quick` stops SD closure
at H18 and omits the bounded-word census; it retains the exact countercontrols.
All checks are author evidence. The open uniform SD and ordinary-source
questions are not certified by these finite tests.
