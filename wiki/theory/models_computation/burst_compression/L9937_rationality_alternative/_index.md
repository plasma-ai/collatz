---
name: theory/models_computation/burst_compression/L9937_rationality_alternative
title: "A rationality alternative for short ternary-gap forms"
desc: "Failure of the cofinal supplier forces one three-integral rational pencil across consecutive orders."
tags: []
sources: []
id: L9937
statement: |
  Fix one infinite binary sequence and the notation and integral forms of
  L9933. Let B_n^ (n+1)=(2n+1)^n 3^((7n^3+3n^2+2n)/3).
  There are arbitrarily large n with an integral local-kernel vector r,
  0<||r||_infinity<=B_n and v3(A)<v3(B), if and only if the two-adic
  value F(z) is not a rational number integral at three.
  Moreover, at each n>=1 all nonzero evaluated pairs within B_n that fail
  the valuation gap lie in one rational pencil. If the cofinal supplier
  fails, the pencil selected by L4470 is constant across all sufficiently
  large consecutive orders, and its ratio equals F(z).
status: proved
tier: 0
depends_on: ["L4470", "L9933"]
created: 2026-10-28T05:03:04Z
updated: 2026-10-28T05:06:14Z
---

# A rationality alternative for short ternary-gap forms

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L9937_rationality_alternative/_proof|_proof]]: Failure of the cofinal supplier forces one three-integral rational pencil across consecutive orders.

***

**Statement.** Fix one infinite binary word and the original rectangular
forms of L9933. Let

$$\mathcal B_n^{n+1}=(2n+1)^n3^{(7n^3+3n^2+2n)/3}.$$

There are arbitrarily large $n$ with an integral local-kernel vector $r$,
$0<\|r\|_\infty\le\mathcal B_n$ and $v_3(A)<v_3(B)$, if and only if
the two-adic value $F(z)$ is not a rational number integral at three.

Moreover, at every $n\ge1$ all nonzero evaluated pairs within
$\mathcal B_n$ that fail this valuation gap lie in one rational pencil.
If the cofinal supplier fails, the pencil selected by L4470 is constant
across all sufficiently large consecutive orders and its ratio equals $F(z)$.

**Current verification record.** Author-recorded, tier 0. No independent mathematical review or formal verification is claimed.

The [proof](_proof.md) divides only the known common factor $3^{36n^2+36n}$
and makes a paid determinant comparison at consecutive orders of the
same word. It does not use a free primitive gcd.

**Dependency roles.** [[theory/models_computation/burst_compression/L4470_uniform_rectangular_certificate/_index|L4470 supplies a nonzero evaluated pair at each order and its full precision and height]];
[[theory/models_computation/burst_compression/L9933_ternary_valuation_consumer/_index|L9933 excludes a fixed three-integral rational value when cofinal gaps exist]].

**How to verify.** Read the uniform inequalities in the proof. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/valuation_selection/evidence/_index|exact checker]] verifies their power-raised
forms through order sixteen.

## Roadmap

The equivalence is proved at author standing; neither side is established
for every binary word. [[theory/models_computation/burst_compression/L9934_cofinal_valuation_supplier/_index|The universal supplier remains open]].
