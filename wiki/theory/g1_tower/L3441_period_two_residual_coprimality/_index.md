---
name: theory/g1_tower/L3441_period_two_residual_coprimality
desc: Newton differences and two-node Hasse interpolation prove coprimality of the two periodic residual determinants at every order.
tags: []
sources: []
id: L3441
statement: |
  For the alternating binary tape b_j=j mod 2, let D_(epsilon,n)
  be the normalized Hankel determinants of L3439, with start parity
  epsilon in {0,1}. Put A_j=3^(8j)-2^(8j),
  V_n=product_(j=1..floor((n-1)/2)) A_j^(n-2j),
  R_(epsilon,n)=D_(epsilon,n)/V_n, and R_(epsilon,0)=1.
  Then gcd(R_(0,n),R_(1,n))=1 for every n>=0.
  Consequently the actual three-order image of L3437 satisfies
  Omega_(m,n,2) dividing product_(j=1..floor((n-2)/2)) A_j
  for every m>n>=3. This is a periodic residual-index theorem,
  not a bound on an escaping character minimum or an H1 supplier.
status: proved
tier: 0
depends_on: [L3439]
created: 2026-10-26T20:35:00Z
updated: 2026-10-26T20:37:58Z
---

# theory/g1_tower/L3441_period_two_residual_coprimality

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3441_period_two_residual_coprimality/_proof|_proof]]: Removing parity Vandermondes gives Gaussian-binomial rows whose complete blocks interpolate at the two distinct nodes 1 and -1.

[[theory/g1_tower/L3441_period_two_residual_coprimality/evidence/_index|evidence/]]: Exact Newton-quotient, Gaussian-binomial, and finite-field Schur-complement checks for periodic residual coprimality.

***

**Standing.** Proved, tier 0: the argument is author-recorded. No
independent verification or Lean warrant is claimed. The all-order
conclusion rests on the written proof; the exact finite checks test
the Gaussian-binomial reduction and its Schur complement.

**Dependency role.**
[[theory/g1_tower/L3439_period_two_residual_index/_index|L3439 supplies
the integral residuals, the two-parity rank calculation, and the
index divisor involving their common gcd]]. The proof divides the
parity Vandermondes before reducing modulo a prime, so its argument
retains the multiplicities lost by a prime-support statement alone.

The [proof](_proof.md) identifies an invertible leading block of the
normalized residual matrix. If h=2/3 modulo a prime ell>=5 and d is
the order of h^8, the Schur complement at n=2kd+r, 0<=r<2d, is
exactly 2^k times the residual matrix of size r. Common zeros thus
reduce to the range already excluded by rank.

From the repository root, run:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3441_period_two_residual_coprimality/evidence/main.py
```

The
[[research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/released_orders|released-order sketch
uses the index bound while retaining the separate coefficient-dependent
character-height obligation]]. No finite positive realizer replaces
the one original integer in that sketch.

## Roadmap

The residual coprimality and resulting index divisor are closed at
author standing. A cofinal escaping-height estimate for the actual
image, the deterministic binary calibration, and arbitrary-H1
selection remain separate open obligations.
