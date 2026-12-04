---
name: theory/g1_tower/L3754_independent_head_barrier/evidence
desc: Exact private-divisor, finite-word, complete-energy, lattice-order and periodic-control checks; sampled Haar exploration is separate.
tags: []
sources: []
created: 2026-10-28T19:54:03Z
updated: 2026-12-04T04:00:12Z
---

# theory/g1_tower/L3754_independent_head_barrier/evidence

[[theory/g1_tower/L3754_independent_head_barrier/_index|..]]

[[theory/g1_tower/L3754_independent_head_barrier/evidence/main.py|main.py]]: ...

[[theory/g1_tower/L3754_independent_head_barrier/evidence/produce.py|produce.py]]: ...

***

Run `uv run --no-sync python wiki/theory/g1_tower/L3754_independent_head_barrier/evidence/main.py`.
Default and `--quick` have the same finite scope, using integer and Fraction
arithmetic plus SymPy integer Hermite bases. Expected runtime is under one
minute and memory below 2 GiB. The program writes nothing. Failure returns
nonzero, including under `python -O`; success reports `ALL CHECKS PASS`.

The checker recomputes the original source's complete block graphs, private
divisors and second/fourth moments; the two finite CRT realizers; all retained
rational correction energies and literal old-weight transport; stationary
coefficients of the three-dimensional covariance-square trials; exact joint
time/character orders on four small sources; the order-27 certificate and
its uniform bound; and the complete norms of the positive cycle controls.

The four exact input files preserve the accepted witnesses, not discovery
logs. `heads.json` contains source values, private divisors and CRT inputs.
`polynomials.json` contains rational coefficients or the exact coefficients
of 1,P,P^2 with P the positive-time covariance. `fibres.json` contains
integer prefixes, claimed minimal orders and the modular order-27 witness.
`scopes.json` retains six varying realizers and the explicit non-orbit
moment controls. Their finite counts and complete costs are replayed too.
Floating optimization proposed the coordinate dictionaries' coefficients;
their rounded rational values are independently replayed by full sparse
products. No floating optimizer is needed for this check.

The finite correction and lattice tests also support the linked
[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/multiplicative_returns/_index|source-conditioned construction]].
They do not certify any asymptotic H1 estimate, the whole symbolic proofs,
or a sampled logarithmic integral. The optional `produce.py` writes only
exploratory Haar samples to ignored `output/`.

`assets/README.md` and `util/README.md` describe the files in those
folders.
