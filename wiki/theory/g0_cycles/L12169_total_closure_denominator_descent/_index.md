---
name: theory/g0_cycles/L12169_total_closure_denominator_descent
desc: "Total fixed-coefficient closure forces every correction into Z[1/3] and permits no coefficient denominator prime outside the template forcing."
tags: []
sources: []
id: L12169
statement: |
  Set g=1004872583. For a positive exponent word w=(e_0,...,e_(n-1)),
  put rho(w)=sum_(i=0)^(n-1) 3^(n-1-i)*2^(sum_(j<i)e_j).
  Let gamma be rational and S a nonempty set of rational delta with
  v2(delta)=0. Suppose that for every delta in S and every integer l>=0
  there are delta' in S and a positive exponent word w of length 21+l
  and total exponent 36+l satisfying
  rho(w)=gamma*2^l*g+2^(36+l)*delta'-3^(21+l)*delta.
  Then gamma is nonzero, v2(gamma)>=1, S is contained in Z[1/3],
  and gamma*g belongs to Z[1/3]. If the reduced denominator of gamma
  is coprime to g, then gamma=53*2^26/3^13 and S contains
  -50264659/3^13 and -40698721/3^13. In particular, adjoining primes p
  with ord_p(3/2) dividing 1398020 and ord_p(2^40/3^25) even to the
  allowed coefficient denominators does not extend the total-closure
  coefficient class beyond L12163. The hypotheses require every label
  at every state; source-conditioned partial transition graphs are excluded.
status: proved
tier: 0
depends_on: [L12163]
created: 2026-10-29T12:15:27Z
updated: 2026-10-29T12:15:27Z
---

# theory/g0_cycles/L12169_total_closure_denominator_descent

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L12169_total_closure_denominator_descent/_proof|_proof]]: Large-label shadowing and the label-zero identity descend rational coefficients before the retained finite classification.

[[theory/g0_cycles/L12169_total_closure_denominator_descent/affine_constructions|affine_constructions]]: The common-coefficient affine family, its local valuation repairs and the partial-graph selection gap beyond total closure.

[[theory/g0_cycles/L12169_total_closure_denominator_descent/evidence/_index|evidence/]]: Exact affine-family checks, prime orders and positive rational target windows calibrating the total-closure denominator theorem.

***

The [proof](_proof.md) extends the denominator step before the finite
classification. Arbitrarily large labels force each correction to reach
the exponent-one fixed point. The label-zero identity then restricts the
coefficient denominator.

**Dependency roles.**
[[theory/g0_cycles/L12163_fixed_coefficient_total_closure/_index|L12163 supplies the classification after the coefficient has descended to Z[1/3]]].
The denominator descent itself is proved here without its finite carry
calculation. The [affine constructions](affine_constructions.md) retain
the prime-exclusion rule, local repairs and their exact remaining gap.

**Standing.** Author-recorded proof, tier 0. The finite checker calibrates
the affine construction and local valuations; the proof supplies the
universal denominator conclusion. No independent review or solution of
the complete ordinary half-target implication is claimed.

**Area frame.**
[[theory/g0_cycles/_index|The cycle chapter supplies the ordinary least-period descent context]].
[[research/g0_cycles/full_u_weighted_selection/actual_order_selection|The actual-order sketch retains partial graphs and the arbitrary-source gap outside this total-closure obstruction]].

## How to verify

Read the proof and its L12163 dependency, then run the finite author checks:

    uv run --no-sync python -O wiki/theory/g0_cycles/L12169_total_closure_denominator_descent/evidence/main.py

## Roadmap

The stated total-closure denominator restriction is closed at author
standing. Periodic selection with source-conditioned outgoing labels
remains open in the linked actual-order sketch.
