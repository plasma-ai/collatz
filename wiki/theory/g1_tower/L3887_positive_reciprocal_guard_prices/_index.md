---
name: theory/g1_tower/L3887_positive_reciprocal_guard_prices
desc: Positive quadratic guards can gain from odd content, while exact-source square and split-norm padding have explicit primitive height prices.
tags: []
sources: []
id: L3887
statement: |
  Fix an ordinary integer M>=1. For g(X)=a^2(X-M)^2+c^2 with
  integers a,c and c nonzero, its primitive part G has
  2^v2(G(M))/||G||_1<=1. For odd integers u_j,v_j defined by
  u_1=v_1=1, u_(j+1)=(u_j-7v_j)/2, v_(j+1)=(u_j+v_j)/2,
  let P_(j,a)(X)=(2a(X-M)+u_j)^2+7v_j^2, j>=1 and a integral.
  Then P is strictly positive, P(M)=2^(j+2), its full content t is a
  power of two, and its primitive ratio equals
  2^(j+2)/((2|a|+|u_j-2aM|)^2+7v_j^2)<=M^2. The exact integer
  optimum occurs at zero or an integer neighbor of u_j/(2M).
  There is no source-independent constant bound for primitive positive
  quadratics: for even r>=2, c=2^r, a=c+1, b=c+1-2^(r/2), and M=b,
  the primitive part of (aX-b)^2+c^2 has ratio at least 2^r/4.
  The sources vary in the last family; no fixed-source cofinal gain is
  asserted.
status: proved
tier: 0
depends_on: [L3885]
created: 2026-10-28T01:33:20Z
updated: 2026-10-28T01:45:38Z
---

# theory/g1_tower/L3887_positive_reciprocal_guard_prices

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3887_positive_reciprocal_guard_prices/_proof|_proof]]: Positive quadratic guards can gain from odd content, while exact-source square and split-norm padding have explicit primitive height prices.

***

**Standing.** Author-recorded, tier 0. The complete [proof](_proof.md)
has no independent whole-statement review or formal warrant. No
whole-target conclusion or strictly weaker keystone is asserted.

**Dependency roles.** [[theory/g1_tower/L3885_fixed_source_reciprocal_moment_price/_index|L3885 supplies the complete pole-clearing multiplier and the fixed-source reciprocal comparison]] used for the guard applications.

**Significance.** This decides a stated construction step in the
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/_index|original-source reciprocal proof sketch]],
while retaining its ordinary-source and cofinal gaps.

**How to verify.** Read the complete proof and its scope qualifications.
From the repository root run
`uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/evidence/main.py`.
The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/evidence/_index|exact finite controls]]
exercise the algebra and named witnesses; infinite statements rest on
the written argument, not on finite testing.

## Roadmap

These specified guard prices are proved. A source-selected positive numerator with useful full clearing and cofinal gain remains open; the stated family bounds do not prohibit an H1-dependent construction.
