---
name: theory/g0_cycles/L2293_bounded_kernel_compression_barrier
desc: "For every coefficient bound, literal four-state dyadic data can require a larger two-circuit combination to expose its small value ideal."
tags: []
sources: []
id: L2293
statement: "For every integer B>=1 there are four distinct positive rational states x_i>1, each of reduced denominator five and numerator coprime to six, whose literal dyadic heights are (0,0,1,1). Every odd-coordinate pair difference and every canonical lowbit triangle is nonzero with two-prime norm at least one. So is every nonzero primitive combination of two canonical triangles with multiplier magnitudes at most B. Nevertheless their full integer kernel of the constant and lowbit columns has least nonzero value norm 1/5. The four states are not a closed 3x+1 orbit: the literal image of x_0 exceeds all four states. Thus no fixed multiplier bound follows from literal dyadic placement and a small value ideal alone."
status: proved
tier: 0
depends_on: []
created: 2026-10-26T23:20:00Z
updated: 2026-10-26T23:48:13Z
---

# theory/g0_cycles/L2293_bounded_kernel_compression_barrier

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2293_bounded_kernel_compression_barrier/_proof|_proof]]: An explicit four-state construction defeats every prescribed short-combination bound while retaining a norm-one-fifth kernel value.

[[theory/g0_cycles/L2293_bounded_kernel_compression_barrier/evidence/_index|evidence/]]: Exact first tests of the parameterized nonclosed bounded-compression obstruction, including fixed-depth coefficient bounds.

***

This parameterized elementary obstruction extends
[[theory/g0_cycles/L2291_nonsparse_circuit_certificate/_index|the finite compression example]]
to every fixed multiplier bound. Literal binades, both kernel equations,
common reduced denominators, positivity, and nonzero values are retained.
Cyclic closure is explicitly absent. A selector using the full rows of
one closed orbit remains outside the theorem's scope.

The proof gives the construction and the uniform argument. Its small
replay constructs and exhausts the instances B=1,3,10,21,31,66, checks the
strict larger-coefficient certificate, and verifies the failure of
closure. These finite tests supplement the proof; they do not establish
its universal quantifier. The result is author-recorded.

## How to verify

From the repository root run:

```
uv run --no-sync python -O wiki/theory/g0_cycles/L2293_bounded_kernel_compression_barrier/evidence/main.py
```

It uses exact standard-library arithmetic, reads no assets, writes no
files and finishes in under a second.

## Roadmap

A compression theorem must use additional structure from the closed
orbit. Merely increasing a fixed coefficient bound cannot remove this
obstruction to the dynamics-free argument. The proof also covers any
prescribed finite number of short canonical additions, allowing uphill
moves and arbitrary overlaps on the four-state set.
