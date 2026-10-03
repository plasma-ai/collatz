---
name: theory/g2_divergence/div/L582_finite_word_convergent_completion/evidence/verify/README
title: L582 independent attack harness
desc: Rerun and sensitivity recipe for the batch verification's keeper harness verify_l582.py and its completion table kept in this directory.
tags: []
sources: []
created: 2026-08-05T01:06:43Z
updated: 2026-09-05T00:54:50Z
---

# L582 independent attack harness

***

This verifier is structurally disjoint from the frozen author evidence.  The
author enumerates words with `itertools.product`, brute-forces each discrete
logarithm, and advances every completion to \(1\).  This harness instead:

- composes the affine branches to derive the carry;
- enumerates residues modulo \(2^N\) to reconstruct the parity cylinders;
- uses cached baby-step/giant-step tables for discrete logarithms; and
- evaluates the infinite \(0^{E-N}(10)^\infty\) tail by an exact closed-form
  maximum in the \(D3\) score.

All arithmetic is Python integer arithmetic.  The exhaustive fence is stated
on the command line; the universal result still rests on the proof's algebra
and L260(T1), not extrapolation from the finite fence.

From the repository root, rerun with `<scratch>` replaced by a fresh
extraction of the tree as it stood on 2026-07-29 (taken with `git archive`
while the history holds that state). Include `math/g2_divergence` and
`math/wall/wallb/d1/L260_schedule_rigidity` at their frozen paths:

```sh
python3 \
  collatz/theory/g2_divergence/div/L582_finite_word_convergent_completion/evidence/verify/verify_l582.py \
  --root <scratch> \
  --max-length 10 \
  --jsonl collatz/theory/g2_divergence/div/L582_finite_word_convergent_completion/evidence/verify/completion_table.jsonl
```

The table contains one deterministic row per nonzero word.  The exact witness
is reconstructed as

\[
  n_E=(2^E-\mathrm{carry})/3^O.
\]

It stores that formula's integer inputs rather than enormous decimal
expansions, plus the independently enumerated residue, endpoint exponent,
finite-prefix \(D3\) values, pd positions, and largest post-cutoff score.

Sensitivity check (must print a carry mismatch and exit nonzero):

```sh
python3 \
  collatz/theory/g2_divergence/div/L582_finite_word_convergent_completion/evidence/verify/verify_l582.py \
  --root <scratch> \
  --max-length 6 \
  --negative-control
```
