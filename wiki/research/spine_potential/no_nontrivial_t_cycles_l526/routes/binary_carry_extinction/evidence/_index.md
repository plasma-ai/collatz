---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/binary_carry_extinction/evidence
desc: |
  Exact binary carry and full-gcd recovery checks, a complete integer
  path with one altered closing row, and three primitive constant-forcing
  controls. Finite identity checks support the proofs and do not establish
  a unit-forcing extinction-time lower bound or cycle exclusion.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T07:50:45Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/binary_carry_extinction/evidence

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/binary_carry_extinction/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/binary_carry_extinction/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python -O wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/binary_carry_extinction/evidence/main.py
```

The deterministic full check takes a few seconds, uses exact integer and
rational arithmetic, and writes no files. Its runtime dependencies are
the standard library and `tools.Checker` / `tools.evidence_parser`.
Every failed obligation exits nonzero under normal and optimized Python.

The input grid is every positive composition with
\(1\le K\le6\), \(K<A\le2K\), and \(2^A>3^K\): 1146 words.
At heights 0 through 10 it checks the original Cramer numerator,
whole-gcd invariance, all row recovery equations, independent 2-adic
residues and the finite carry box. The word set is not restricted to
primitive words; repeated trivial words explicitly test that distinction.

The complete forty-state path is retained as `PATH` in `main.py` and
displayed on the [mathematical page](../_index.md). Its actual steps,
one altered closing forcing, primitive word, exact extinction, three
surviving unit-start carries and original gcd are recomputed. The
negative attained cycle tests the sign restriction. A changed-carry
control must break the original recovery identity.

The family controls use parameters \(r=8,32,74\), \(s=r+1\).
Their whole words and integer state vectors are constructed from the
displayed formulas. The checker verifies primitivity, exact forcing,
distinctness, original numerator/gcd/denominator, real state bounds,
binary heights and the last nonzero quotient. It checks division at
the stated selected heights, including the last transition; it does
not claim to simulate every intermediate height of a large member.
The original unit-start vectors are separately iterated twelve times.

The three exact power inequalities check the endpoint of the qualified
height consumer. The written monotonicity argument covers its whole
tail. The infinite-family result, unit-multiplier identity and
extinction equivalence rest on the mathematical proofs, not finite
sampling. Neither L328's primary-source proof nor a Hercher computation
is verified here. No independent standing is asserted.
