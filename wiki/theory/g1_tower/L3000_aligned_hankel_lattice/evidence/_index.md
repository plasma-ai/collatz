---
name: theory/g1_tower/L3000_aligned_hankel_lattice/evidence
desc: |
  Reconstructible exact coefficient lattices, seed and derivative valuations,
  squarefree witnesses, local closure obstructions, and finite repair tests.
tags: []
sources: []
created: 2026-10-26T07:30:00Z
updated: 2026-10-26T07:49:28Z
---

# theory/g1_tower/L3000_aligned_hankel_lattice/evidence

[[theory/g1_tower/L3000_aligned_hankel_lattice/_index|..]]

[[theory/g1_tower/L3000_aligned_hankel_lattice/evidence/main.py|main.py]]: ...

***

From the repository root, in the repository environment:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3000_aligned_hankel_lattice/evidence/main.py
```

Dependencies are the shared `tools.Checker`, `tools.evidence_parser`, and
python-flint from the declared repository environment. The program builds
its inputs from the stated rational recurrence; it needs no downloaded
files, saved reduction matrices, or local scratch data. It writes no files.
The full computation takes roughly a few minutes, with the rational
inverse at n=28 the dominant part, and uses a single computation thread.

The default checks seven families: orders 7,14,21,28 at shifts
`-n/7,...,6n/7`; order 21 at shifts 0,...,21; multiplier 5 at order
14; and negative offset at order 7. It constructs all 119 primitive
polynomials, checks the rational pencils at M=0,1, clears full content,
and verifies seed and first-derivative valuations by modular evaluation.
The seed is summed until every omitted term has valuation at least the
working precision. A zero residue fails rather than counting as finite
nonvanishing.

Integer LLL is a discovery routine inside the computation. Its returned
transform is checked by exact matrix multiplication and determinant ±1.
Every relied-on coefficient norm, evaluation, and modular squarefree witness
is checked separately. The recorded finite certificate is the verified
height bound, not an assumed performance guarantee for LLL.

For orders 7,14,21,28 it also computes the exact rational derivative action
on the lattice and its minimal dyadic denominator, plus the index beyond
individual Taylor-divisibility conditions. These provide finite
counterexamples to cheap derivative closure. Further probes reconstruct the
first norm comparison, the mixed-sign leading residuals, all 50 coefficients
modulo 29^9 for order 49, bilateral exponent identities, a rigorous bound
for the specified phase-merge rank model, and the squarefree-generator
countermodels.

`--quick` omits main orders above 14, the alternative shift family,
structure computations above 7, leading residuals above 7, and countermodels
above 7. Both controls and the full order-49 content check remain. The
checks remain active under `python -O`; failure raises or returns nonzero.

All certificate arithmetic is integer, rational, polynomial, or finite
modular arithmetic. Printed logarithms summarize exact integer quantities
and are not used to certify a strict asymptotic inequality. The program
verifies finite statements supporting
[[theory/g1_tower/L3000_aligned_hankel_lattice/_index|L3000's lattice construction]] and
[[theory/g1_tower/L3001_three_phase_first_jet/_index|L3001's derivative conventions]].
It does not prove full rank at every order, a cofinal short squarefree supply,
an arithmetic-content upper bound, or any infinite tape exclusion.
