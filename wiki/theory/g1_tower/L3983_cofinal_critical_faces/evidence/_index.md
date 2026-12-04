---
name: theory/g1_tower/L3983_cofinal_critical_faces/evidence
desc: Rebuild the complete finite subject with exact primitive coefficients, literal values and explicit controls.
tags: []
sources: []
created: 2026-10-29T03:14:08Z
updated: 2026-12-04T04:00:12Z
---

# theory/g1_tower/L3983_cofinal_critical_faces/evidence

[[theory/g1_tower/L3983_cofinal_critical_faces/_index|..]]

[[theory/g1_tower/L3983_cofinal_critical_faces/evidence/main.py|main.py]]: ...

***

These author checks support
[[theory/g1_tower/L3983_cofinal_critical_faces/_index|the stated mathematical result]].
They do not establish an infinite theorem by sampling or confer an
independent verification tier.

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3983_cofinal_critical_faces/evidence/main.py
```

The same command accepts `--quick`; replacing `python` with `python -O`
retains every obligation. Exact Python integers and python-flint
rationals use the repository environment. The default normally takes
a few minutes; its finite scope is detailed below. Every check uses the
shared Checker and exits nonzero on failure, including under optimization.
Full coefficient transcripts are disposable `output/result.json` products,
never inputs or cached success certificates.

The default constructs the full integer resolvent recurrence through
dyadic depth 15, compares exact rational inverses and determinants
through matrix order 64, and propagates Taylor jets at w=1 modulo
3^20 through depth 96. The jets are compared against the freshly
constructed full recurrence on their overlap. At depth 39 the exact
ternary valuation is two, so the early pattern of valuations at most
one is false. No uniform upper bound is inferred from these jets.

Seven exact polynomial identities in the quadratic algebra over F_2
check the continued-fraction cycle. Binary Gaussian elimination tests
the parity criterion at orders 1 through 128, 130 and 258. Complete
critical pencils are rebuilt at start zero and orders 2,4,8,16, and at
start one and orders 4,6,10,18. Every full coefficient gcd, source
valuation and norm-to-leading interval is checked; the finite contents
C6 are one. The original source is independently replayed at two
cutoffs. Exact rational row-sum inequalities check the real root guard.
`--quick` uses recurrence depth 8, jets through depth 40, binary ranks
through order 32 and pencils of order at most six. It still tests the
depth-39 counterexample. The infinite selection follows from the
written multiplicity argument, not any finite jet computation.

The reusable complete-source engine is owned by L3981 and calls the
existing L3980 determinant/source helpers. The literal-letter replay
uses a separate recurrence. Sign reflection, multiplier-five cycles
and the actual seed-seven zero are tested without extending the TM
coefficient formulas to those other multipliers.

`assets/README.md` and `util/README.md` describe the files in those
folders.
