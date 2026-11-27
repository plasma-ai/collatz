---
name: theory/g1_tower/L3347_uniform_curved_band_budget
desc: A uniform prefix oscillation estimate pays the curved H1 clock's carry budget at every large order, with the character-height supplier still conditional.
tags: []
sources: []
id: L3347
statement: |
  Form the infinite parity word by concatenating d odd steps, one even
  step, and r_d copies of (odd,even), for d=3,4,..., where
  R_d=2^floor(log2 d) and r_d=floor(d^2/(4R_d)). Let s_j count
  earlier odd steps at even step j, and f_x(q)=sum_j x^j q^(s_j).
  This is a formal H1 word. At lambda=7/25, the global oscillation of
  j-lambda*s_j through s_j<N is at most (2/85)N+O(sqrt N),
  and L3345's gamma is at least -(2/85)N-O(sqrt N).
  For every sufficiently large n, put N=floor(9n/5), D=ceil(17n/200),
  and use q-degree at most n-1 and lambda*l<=i<=lambda*l+2D.
  Let v count the permitted coefficients and m the nonempty scalar
  polynomial cancellation equations for n<k<N. Then v-m>=n^2/8500-o(n^2),
  and the kernel contains a nonzero integer vector A of polynomial
  coefficient norm.
  Its L3345 deflated nonzero affine image has weighted precision at least
  (4806/2125)n-o(n) and logarithmic height at most
  (log2(7/2)+17/100)n+O(log n), with its bank value allowed to vanish.
  For any cofinal sequence of exact band vectors with
  chi(A)=[q^n](A(2,q)f_2(q)) nonzero modulo 3, let
  (alpha,beta)=3^n(A(2,2/3),[A(2,q)f_2(q)]_(<=n)(2/3)) and
  g=gcd(alpha,beta). If log2(||A||_1/odd(g))<=n/2+o(n), their
  primitive valuation-minus-height margins exceed
  (113/17000)n-o(n), and no integer realizes this entire word.
  Existence of such a character sequence is not asserted. This is one
  formal clock, not an arbitrary-H1 supplier or a proof of L527.
status: proved
tier: 0
depends_on: [L3345]
created: 2026-10-27T01:30:00Z
updated: 2026-10-27T01:47:14Z
---

# theory/g1_tower/L3347_uniform_curved_band_budget

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3347_uniform_curved_band_budget/_proof|_proof]]: A positive cubic inequality controls every phase of the curved source and pays the wider-band precision and height constants.

[[theory/g1_tower/L3347_uniform_curved_band_budget/evidence/_index|evidence/]]: Exact uniform oscillation constants and compressed-source budgets at multiple phases of the curved clock.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is
uniform in the phase of the cutoff. No independent review or
integer realization of the formal clock is claimed.

**Dependency role.**
[[theory/g1_tower/L3345_sheared_carry_image/_index|L3345 supplies the coefficient count, integer deflations, derivative height and full-source precision]].
The proof retains the entire original prefix and treats the
nonzero-character norm bound as an explicit hypothesis.

The [exact checks](evidence/main.py) test the polynomial inequality,
dimension constants and discrete source errors. Run from the
repository root with
`uv run --no-sync python -O wiki/theory/g1_tower/L3347_uniform_curved_band_budget/evidence/main.py`.
They take a few seconds and do not establish the infinite norm supplier.

The [character construction](../../../research/spine_potential/g1_tower_kill_l527/normalized_tail/prime_character.md)
keeps the remaining integer-lift and height obligations separate.

## Roadmap

The uniform first-image budget and conditional character implication
are closed at author standing. Cofinal affordable character vectors,
rigid source tails and arbitrary-H1 selection remain open.
