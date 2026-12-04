---
name: theory/g1_tower/L3981_two_prime_complete_price/evidence
desc: Rebuild the complete finite subject with exact primitive coefficients, literal values and explicit controls.
tags: []
sources: []
created: 2026-10-29T03:14:08Z
updated: 2026-12-04T04:00:12Z
---

# theory/g1_tower/L3981_two_prime_complete_price/evidence

[[theory/g1_tower/L3981_two_prime_complete_price/_index|..]]

[[theory/g1_tower/L3981_two_prime_complete_price/evidence/main.py|main.py]]: ...

***

These author checks support
[[theory/g1_tower/L3981_two_prime_complete_price/_index|the stated mathematical result]].
They do not establish an infinite theorem by sampling or confer an
independent verification tier.

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3981_two_prime_complete_price/evidence/main.py
```

The same command accepts `--quick`; replacing `python` with `python -O`
retains every obligation. Exact Python integers and python-flint
rationals use the repository environment. The default normally takes
a few minutes; its finite scope is detailed below. Every check uses the
shared Checker and exits nonzero on failure, including under optimization.
Full coefficient transcripts are disposable `output/result.json` products,
never inputs or cached success certificates.

The default rebuilds every parameter in `assets/parameters.json`, including
coarse/fine digit matrices, their rank-one affine deflation, critical
singular examples, reciprocal finite-tail weights and truncated inverse
tail weights. Each entry retains the exact arguments, source valuation,
coefficient three-valuation, integer norm bracket and gain sign.
The matrix is interpolated exactly and checked at an additional point;
least clearing and the gcd of every coefficient are recomputed. Source
values are independently replayed from each ordinary shortcut letter.

There are also fresh independent-prime and singular tests, 21 full-head
rational Schur complements, the exact 45-pair equality plateau and
integer-power comparisons for the uniform price inequality. The two
singular residuals give excess ternary valuations 20 and 104. A failure
of the coefficient formula, retained norm interval or literal source
valuation exits nonzero. `--quick` restricts the parameter grid to
orders at most four, retaining both singular exceptions and all Schur
tests. Floats only describe logarithms; they decide no mathematical check.

The reusable complete-source engine is owned by L3981 and calls the
existing L3980 determinant/source helpers. The literal-letter replay
uses a separate recurrence. Sign reflection, multiplier-five cycles
and the actual seed-seven zero are tested without extending the TM
coefficient formulas to those other multipliers.

`assets/README.md` and `util/README.md` describe the files in those
folders.
