---
name: theory/g1_tower/L772_iterated_evaluation_root_repair
desc: |
  A degree-compatible polynomial relation between evaluated row
  coordinates removes one determinant root without losing contact.
  Iteration removes every such root, with a product bound for the
  complete coefficient-height cost. The bound supplies a conditional
  repeated-root class, not a uniform supplier of cheap relations.
tags: []
sources: []
id: L772
statement: |
  Let M be a positive integer. Let x,D be coprime positive
  integers with x<D, put q=x/D and
  R=Dz-x, and let H be a formal power series over Q.
  Let v=(P,Q) and w=(U,V)
  be integer polynomial rows, of maximum degree L and coefficient
  height C>=1, such that QH-P and VH-U have order at least M at
  zero. Suppose Delta=PV-UQ is nonzero, and let mu be the
  multiplicity of q as a root of Delta.

  The following descent terminates after exactly mu divisions by R.
  If a current row has both coordinates zero at q, divide that
  row by R. Otherwise order the current rows by degrees delta<=beta,
  choose a coordinate f of the first row with f(q)!=0, and let g
  be the same coordinate of the second row. Choose b in Z\{0}
  and F in Z[z], deg F<=beta-delta, with F(q)f(q)=b g(q).
  Replace the second row by (b w-Fv)/R. Such b,F always exist.
  Perform a step only while the determinant vanishes at q.

  All rows stay integral, retain contact M, and have degree at most
  L. Each division reduces the degree sum by at least one and the
  determinant-root multiplicity by exactly one. The terminal rows
  have linearly independent evaluated vectors. For a relation step
  put T=max(1,(|b|+||F||_1)/(D-x)); for a common-row-root step put
  T=1. Every intermediate row, and both terminal rows, have
  coefficient height at most C times the product of preceding T's.
  Here ||F||_1 is the sum of absolute coefficients. Furthermore
  mu<=2L-M and D^mu<=2(L+1)C^2.

  Each relation charge also has an explicit arithmetic bound.
  Put t=beta-delta, fh=D^delta f(q), gh=D^beta g(q), and
  c=gcd(|fh|,|gh|). The admissible b are precisely the nonzero
  multiples of fh/c. If rho_min is the minimum of |b|+||F||_1
  over the nonzero relations of the allowed degree, then
  kappa<=rho_min<=kappa+eta_t, where
  kappa=(|fh|+|gh|/D^t)/c and
  eta_t=(D/2)(t+sum_(j=1)^t q^j).
  The upper bound is supplied by centered residues with b=fh/c.
  It bounds the relation charge, not a lower bound for the
  actual coefficient height after cancellation.

  In a sequence of such inputs with h=log_2 D tending to infinity,
  L=O(M) and log_2 C=o(Mh), the total repair remains of coefficient
  logarithm o(Mh) whenever sum log_2 T=o(Mh). A sufficient
  condition is |b|+||F||_1<=D^K at every relation step for a fixed
  K: the initial multiplicity bound then pays the entire descent.
  These are conditional height conclusions about supplied relations;
  no such uniform bound for arbitrary binary contact rows is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-21T02:59:53Z
updated: 2026-10-21T02:59:53Z
---

# theory/g1_tower/L772_iterated_evaluation_root_repair

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L772_iterated_evaluation_root_repair/_proof|_proof]]: Primitive division preserves integral contact rows. A centered
rational representative supplies each degree-compatible relation.
A coefficient norm inequality prices division, and determinant
multiplicity gives termination and the total asymptotic bound.

***

## Conventions and scope

The degree of a row is the maximum degree of its two coordinates;
the zero polynomial has degree minus infinity. The nonzero determinant
ensures that neither row is zero. The symbol g in a relation step
is a polynomial coordinate, not a greatest common divisor. The
polynomial norm in the price is the coefficient one-norm, rather
than its value at q or its maximum coefficient.
The arithmetic quantity kappa uses the whole evaluated coordinates
and their full integer gcd, with their different homogeneous
degrees retained. It is not a leading-coefficient valuation.

Contact is a formal condition at zero. The evaluation point is
nonzero, so division by R preserves that condition even though
R(0) need not be a unit in an integer coefficient ring. The
quotient rows are nevertheless integral by primitive polynomial
division. A root of both coordinates is handled before a relation
is chosen; a zero evaluated row is never treated as an exit.

The descent allows either coordinate as pivot. Thus a nonzero
numerator with zero denominator causes no algebraic exception.
The arithmetic application can instead use that row immediately.

## Significance

[[theory/g1_tower/L770_value_discounted_evaluation_repair/_index|L770]]
prices a simple-root correction using the common evaluated divisor
and the actual model's real size. This theorem supplies a complete
product price when roots repeat, and allows any cheaper relation
whose degree fits the current degree gap. Its proof is elementary
and does not consume L770 as a premise.

The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/arithmetic_cover/image_index_and_root_descent|arithmetic
application]] gives binary controls for which constant relations
are expensive but a monomial relation is free in this price.
It also gives a nonbinary conductor where the graded price is
large. These distinguish the conditional class from a universal
repair bound.

## How to verify

Read [_proof.md](_proof.md). The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/arithmetic_cover/evidence/_index|arithmetic-cover
evidence]] checks complete descents on prescribed binary inputs,
including repeated roots and common-row roots, and the nonbinary
price control. The proof does not rely on a finite sample.

## Current standing

Complete author-recorded proof by Plasma AI, tier 0. No independent
verification or formal proof is retained. The theorem has no
substantive claim dependency. Its conditional application does
not settle the logarithmic-family cover or L527.

## Roadmap

The algebraic descent and its total price are complete. The remaining
application question is a cofinal supply of degree-compatible
relations whose total price is subleading on every binary profile
outside the already established exits.
