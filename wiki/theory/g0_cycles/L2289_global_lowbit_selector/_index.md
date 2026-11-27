---
name: theory/g0_cycles/L2289_global_lowbit_selector
desc: "Explicit sparse rational cycles refute the global pair-or-canonical-lowbit-circuit selector."
tags: []
sources: []
id: L2289
statement: "For every primitive positive rational 3x+1 odd cycle x_0,...,x_(K-1) with min x_i>1, either some difference x_i-x_j has nonzero two-prime norm below one, or some canonical lowbit circuit Z has nonzero two-prime norm below one. Here N(z)=|z||z|_2|z|_3; H=max floor(log2 x_i), l_i=2^(H-floor(log2 x_i)), u_i=l_i*x_i; each unordered triple is ordered by increasing u and uses primitive coefficients (l_j-l_k,l_k-l_i,l_i-l_j), divided by their gcd, or (1,-2,1) if all three lowbits agree. All periods and exponent totals, including noncoprime ones, are quantified."
status: refuted
tier: 0
depends_on: []
created: 2026-10-26T21:35:00Z
updated: 2026-10-26T22:49:26Z
---

# theory/g0_cycles/L2289_global_lowbit_selector

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2289_global_lowbit_selector/_refutation|_refutation]]: Two sparse near-critical rational cycles pass every pair and canonical lowbit triangle test.

[[theory/g0_cycles/L2289_global_lowbit_selector/evidence/_index|evidence/]]: Exact pair and triangle refutations, the second word's height-three obstruction, and larger-family certificates delimiting their scope.

***

This sufficient supplier is false. Two explicit primitive positive
rational 3x+1 odd cycles, each with K=306 and exponent total 485,
have minimum above one. On each of them every odd-state pair
difference and every canonical lowbit triangle has nonzero two-prime
norm at least one, so neither alternative of the statement holds.
The words, the exact checks and the construction are in
[_refutation.md](_refutation.md).

The counterexamples have a 476-bit reduced denominator; they say
nothing about positive integer cycles or L526. A nonzero integer still
has norm at least one, so any certificate that occurs remains valid.
What fails is the existence of a pair or canonical triangle
certificate on every rational cycle, which is what a uniform proof
through this route required.

The second word also defeats the enlargement to every primitive
zero-sum three-term combination with coefficients in [-3,3]. Its least
such norm is exactly one, attained by the universal row relation
3x_3-x_4-2x_5=-2, which holds on every orbit with exponents (2,1) at
those positions. This does not persist to every larger family: both
words have exact four-point certificates in the constant-and-lowbit
kernel, and the second has a three-term certificate of coefficient
height five. The checked coefficients and the sparsity heuristic are in
[[research/g0_cycles/dyadic_hole_lifting/lowbit_circuits|the lowbit-circuit page]].
Unrestricted zero-sum combinations satisfy the exact gcd criterion
on [[research/g0_cycles/dyadic_hole_lifting/affine_lattice|the affine-lattice page]].

[[theory/g0_cycles/L2286_nonlocal_lowbit_certificates/_index|The finite certificates]],
[[theory/g0_cycles/L2287_proper_support_exchange_trap/_index|the exchange trap]]
and [[theory/g0_cycles/L2291_nonsparse_circuit_certificate/_index|the nonclosed control]]
remain exact statements about their own inputs.

## How to verify

Run from the repository root
`uv run --no-sync python -O wiki/theory/g0_cycles/L2289_global_lowbit_selector/evidence/main.py`.
It takes about a minute; `--quick` checks the first word only. It
rebuilds each cycle with the literal-exponent and closure checks of
the research helper, then checks all 46665 pairs, all 4728720
canonical triangles and, on the second word, all height-three
combinations, in exact integer arithmetic. It also checks the explicit
larger-family certificates and a local zero that delimit the refutation.

## Roadmap

Closed as refuted by explicit counterexamples.
