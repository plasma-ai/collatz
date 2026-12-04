---
name: theory/g0_cycles/shifted_gcd/L10137_adaptive_residue_reconstruction/evidence
desc: "Exact adaptive reconstruction checks and two compressed complete cyclic countermodels."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T22:41:39Z
---

# theory/g0_cycles/shifted_gcd/L10137_adaptive_residue_reconstruction/evidence

[[theory/g0_cycles/shifted_gcd/L10137_adaptive_residue_reconstruction/_index|..]]

[[theory/g0_cycles/shifted_gcd/L10137_adaptive_residue_reconstruction/evidence/fixed_floors.py|fixed_floors.py]]: ...

[[theory/g0_cycles/shifted_gcd/L10137_adaptive_residue_reconstruction/evidence/main.py|main.py]]: ...

[[theory/g0_cycles/shifted_gcd/L10137_adaptive_residue_reconstruction/evidence/minimum_phase.py|minimum_phase.py]]: ...

[[theory/g0_cycles/shifted_gcd/L10137_adaptive_residue_reconstruction/evidence/reconstruction.py|reconstruction.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/shifted_gcd/L10137_adaptive_residue_reconstruction/evidence/main.py
```

The default and `--quick` run the same domain, in a few seconds.
`reconstruction.py` tests the repaired criterion on the named clearing
controls and six balanced words, and verifies the naive counterexample.
`fixed_floors.py` retains the complete Q B^322522 word descriptor,
checks every base phase and the insert and seam inequalities, and
rejects the same closed cycle at the larger adaptive precision. It
also checks the complete (H,d)=(3,5) balanced control.
`minimum_phase.py` retains the exact F,P,r,s and logarithm approximant;
directed rational intervals certify full closure, the high domain,
the unique minimum and all smooth moduli in the stated interval.

All asserted bounds use integers or fractions. Floating output is
descriptive only. The huge words are represented by affine powers;
no expanded word or saved result file is required. Every obligation
uses `tools.Checker` and is active under `python -O`. A failed check
exits nonzero. The general reconstruction theorem is proved in the
adjacent proof; finite successful tests do not prove universal rejection.
