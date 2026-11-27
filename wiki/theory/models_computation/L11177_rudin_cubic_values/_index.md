---
name: theory/models_computation/L11177_rudin_cubic_values
title: "Cubic Rudin value bounds from relation multiples"
desc: "A complete order-180 certificate bounds cubic 2-adic Rudin values at three fixed ratios, using three relation multiples and every denominator degree."
tags: []
sources: []
id: L11177
statement: |
  Let R,S be integer formal power series with constant coefficients 1 and satisfy
  R(X)=R(X^2)+X S(X^2), S(X)=R(X^2)-X S(X^2). Put
  C=125110743590438054476567530594814350072229970960215396764713490807022943740318120270341261767791259306075884276138188911562312432381986537182984402894848.
  For odd p>q=2^a, a>=1, every nonzero P in Z[U,V] of total
  degree at most 3, H=sum of absolute coefficients of P, and t=2^k,
  k>=0, the inequality (q^180/p^155)^t>C H^3/(p-q)^11 implies
  v2(P(R(q/p),S(q/p)))<180 a t, where evaluation is in Q_2 and
  v2(0)=infinity. In particular there is no such nonzero polynomial
  relation at (p,q)=(243,128),(9,8),(2187,2048), since q^180>p^155.
  An exact integer approximant matrix on all 15 monomials of total
  degree at most 4 has order 180, row degrees at most 12 and nonzero
  determinant c X^180. The three propagated rows P,U P,V P and twelve
  approximant rows give denominator exponent 155t-11 and real bound
  C H^3 (p/(p-q))^11, yielding the stated value estimate.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T09:08:58Z
updated: 2026-10-29T09:08:58Z
---

# Cubic Rudin value bounds from relation multiples

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11177_rudin_cubic_values/_proof|_proof]]: Three propagated relation multiples and an exact order-180 basis retain every denominator degree and bound the 2-adic value.

[[theory/models_computation/L11177_rudin_cubic_values/evidence/_index|evidence/]]: The complete integer matrix is checked against 180 contacts, its determinant, row norms, coefficient constant and strict ratio thresholds.

***

The [proof](_proof.md) supplies the complete integer-determinant reduction.
Its [exact evidence](evidence/_index.md) retains the coefficient matrix
and checks every contact equation, its nonzero determinant and the full
coefficient constant. No external lifting or regular-singular theorem is
used as a premise.

**Scope.** The statement concerns these fixed analytic functions and
polynomial degree at most three. It does not assert algebraic independence
in unbounded degree, automatic encoding of arbitrary native paths or a
Collatz pillar. The ratio3/2 fails the strict numerical threshold. Original
source charts, all original coefficients/content and nonunit endpoints
must be supplied separately when applying the estimate to an orbit.

**Verification.** Author-recorded, tier0. The integer certificate is
replayable under ordinary and optimized Python. There is no independent
whole-statement examination, Lean proof or higher standing. The proof
explains how this finite certificate gives the infinite valuation bound.

## Roadmap

The displayed fixed-degree theorem is complete. The proof's limitations
identify the separate growing-degree approximant and original-source
acquisition questions. The broader
[[research/models_computation/source_arithmetic_tools/_index|arithmetic construction families retain those native application obligations]].
