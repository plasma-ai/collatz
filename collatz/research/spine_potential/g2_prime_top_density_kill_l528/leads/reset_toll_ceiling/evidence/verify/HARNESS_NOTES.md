---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/reset_toll_ceiling/evidence/verify/HARNESS_NOTES
title: Independent harness (the batch report's Subject 1)
desc: |
  How to run the structurally disjoint verification harness
  (verify_reset_toll.py) — backward-generated honest hops, the autonomous
  anchor recurrence, exhaustive max-plus recursion, suffix-score
  dynamic programming — and the catalog of inputs that make each
  leg fail, from the exclusive reset/carry counterexample to the
  seed-4 tiling boundary.
tags: []
sources: []
created: 2026-07-30T13:34:09Z
updated: 2026-09-05T00:54:50Z
---

# Independent harness (the batch report's Subject 1)

***

Run from the repository root:

```sh
python3 collatz/research/spine_potential/g2_prime_top_density_kill_l528/leads/reset_toll_ceiling/evidence/verify/verify_reset_toll.py
```

The program uses only exact Python integers and `fractions.Fraction`.

## Structural disjointness

The frozen author driver advances thousands of shortcut-\(T\) orbits one time
step at a time and computes clearance from their terminating tails. This leg
does not use that enumeration. It generates honest hops backwards from
\((d',g,m')\), iterates the autonomous anchor recurrence without expanding
individual orbit steps, exhausts the max-plus recursion as an abstract integer
system, and computes periodic/finitely supported clearances by suffix-score
dynamic programming.

## Inputs that make legs fail

- The backward-hop leg prints the exact \((d',g,m')\) whose hop, cubed
  identity, window, or odd-part inequality fails.
- The exhaustive recursion leg prints the exact \((d',g,Q')\) whose
  inclusive-max conclusion fails.
- The chain leg prints `(start=(d,m), terminal Q, s, t)` for any failed
  transfer, summed recursion, window, or bank-slack identity.
- Treating reset and carry as exclusive fails at
  \((d',g,Q')=(1,1,5)\), where both attain \(1\).
- Dropping the positive bank from the ceiling implication fails at
  \((S_1,\sum Q,P)=(1,0,4/3)\), whose slack is \(32/27>1\).
- Replacing “consecutive tail” by “cofinal selection” fails on the two periodic
  words printed by the harness.
- The H2 suffix leg prints the complete `(ds, gs, anchor, run index)` word
  whose pd/clearance equivalence fails.
- The prosecution leg prints the binary depth word, rational lift state, or
  `(N,C,j)` honest-completion input whose asserted identity fails.
- Extending block tiling across the opening even segment fails on seed \(4\):
  time \(0\) is a depth-zero pd time before the first anchor.

File names. The verifier's legs retained under `evidence/verify/` keep the
checks they had when frozen and are filed under names that say what they check;
their printed sentinels and docstrings name the subject rather than the batch
label they were frozen with, and no check, datum or verdict was edited.
