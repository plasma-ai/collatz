---
name: theory/g1_tower/L3195_h1_subpolynomial_carry/evidence/verify
desc: A focused adversarial report and finite exact checks of the source, bank, content, and quotient conventions.
tags: []
sources: []
created: 2026-10-26T21:07:35Z
updated: 2026-10-26T21:07:35Z
---

# theory/g1_tower/L3195_h1_subpolynomial_carry/evidence/verify

[[theory/g1_tower/L3195_h1_subpolynomial_carry/evidence/_index|..]]

[[theory/g1_tower/L3195_h1_subpolynomial_carry/evidence/verify/carry_width_checks.py|carry_width_checks.py]]: ...

[[theory/g1_tower/L3195_h1_subpolynomial_carry/evidence/verify/carry_width_reading|carry_width_reading]]: A focused reading supports the fixed-source uniform carry-to-width transfer and the separate H1 subpolynomial argument, with a rational-lattice convention made explicit.

***

The [report](carry_width_reading.md) supports the intended uniform upper
transfer and the separate subpolynomial proof. It makes explicit the
rational-lattice convention needed for optimal-lift attainment, retains
the actual root exception, and leaves the lower supplier open. This is a
focused assessment, not a whole-target examination or a tier award.

The source snapshots are in the sibling
`evidence/assets/carry_width_reading/subject/` tree relative to the
claim directory. No maintenance edits to those subjects are recorded.

From the repository root, run:

```sh
uv run --no-sync python -O wiki/theory/g1_tower/L3195_h1_subpolynomial_carry/evidence/verify/carry_width_checks.py
```

The driver derives the seed-seven bank and checks both coordinate products,
full even and odd content, a rational optimum with no integral lift of its
primitive target, the affine root, cutoff rank loss, and complete-gap
offsets through length ten. It uses exact integers and fractions, runs in
seconds or less, and does not establish any infinite-orbit assertion.
