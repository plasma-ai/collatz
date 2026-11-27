---
name: theory/g1_tower/L12568_paid_endpoint_certificates/evidence
desc: |
  Exact replay of complete source prefixes, native integral contact lattices, paid seed and correction vectors, rational duals and endpoint gains.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T21:08:21Z
---

# theory/g1_tower/L12568_paid_endpoint_certificates/evidence

[[theory/g1_tower/L12568_paid_endpoint_certificates/_index|..]]

[[theory/g1_tower/L12568_paid_endpoint_certificates/evidence/main.py|main.py]]: ...

***

Run from the repository root:

~~~sh
uv run --no-sync python wiki/theory/g1_tower/L12568_paid_endpoint_certificates/evidence/main.py
~~~

Expected runtime is under one minute; the dependency is the repository's
Python environment with python-flint. The default and `--quick` both run
the whole finite domain. The same command with `python -O` retains all
checks. No optimizer or lattice reduction is run; only exact integer and
rational obligations are accepted. Diagnostic logarithms are displays.

The [owning proof](../_proof.md) gives every source, order and finite range.
The assets retain complete vectors from constructive searches, including
ordinary source integers, full coefficient norms and content. The replay
reconstructs source words from their definitions and ordinary integer
iteration, verifies every polynomial contact and prescribed class, and
reconstructs whole integer kernels by unimodular HNF before accepting a
dual. The affine lower bounds therefore cover the full declared fiber.
No claimed minimum relies on a convenient rational basis.

`util/seeds.py` checks all seeds and corrections, planted-run whole bases
and unit duals, and the periodic countermodel. `util/duals.py` reconstructs
the two full surplus lattices and checks their ambient rational duals.
`util/dyadic.py` constructs all 18 complete endpoint systems and checks
both endpoint identities. `util/endpoint_gain.py` computes the full finite
range of row gains and verifies the surplus comparisons and ordinary odd
cofactors. `util/corrections.py` verifies the translated phases and complete
fresh jets. They share exact arithmetic from `util/arithmetic.py`.

An input is a mathematical witness, not a cached success. The checker
fails on an invalid obligation, including under optimization. It writes
no output files. Author checking does not supply independent verification,
and these finite inputs prove no cofinal actual-H1 supplier.
