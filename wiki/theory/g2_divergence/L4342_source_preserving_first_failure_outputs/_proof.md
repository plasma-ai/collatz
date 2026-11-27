---
name: theory/g2_divergence/L4342_source_preserving_first_failure_outputs/_proof
title: Exact primitive outputs for source-preserving first failures — proof
desc: |
  Exact argument, full coefficient accounting and control scope.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T14:56:03Z
---

# Exact primitive outputs for source-preserving first failures — proof

***

Let n>=1, so that at least the initial evaluated row is constrained to zero.
The source-null circuits and the odd period matrix are those of
[[theory/g2_divergence/L4341_logarithmic_source_period_windows/_index|L4341, which supplies their occurrence and paid construction]]. Use n+1 rows in
that construction. If their matrix is D and \(\delta=\det D\), the
adjugate produces a genuine vector G cancelling all n+1 evaluated rows.
The same circuits, with coefficients \(\operatorname{adj}(D)e_n\),
give U with normalized evaluations \(\delta e_n\) and source coefficient
zero at every one of these rows. Every original coefficient, including
the weight \(2^{S-t}\), remains charged.

At J=n, let \(L=T+S+n\). The complete rows are

\[
 G_J=\delta a_L(1,-z),\qquad U_J=(0,\delta2^L).
\]

Therefore \(F_m=G+mU\) first fails at n for m nonzero, and for m odd
its complete leading coordinate is odd. Its full gcd is

\[
 |\delta|\gcd(a_L,2^Lm-a_Lz)
       =|\delta|\gcd(a_L,m)=|\delta|h.
\]

Division gives both primitive coordinates in the statement. Their value
at z is \(\pm2^L(m/h)\), with m/h odd, hence exact primitive precision L.
The entire odd determinant is a removable scalar, not a quality gain.

For m=1 the primitive row is \((a_L,2^L-a_Lz)\), so

\[
 Q=\frac{2^L}{a_L+|2^L-a_Lz|}\le\frac{2^L}{a_L}
       =\frac{z+E_L/a_L}{z_L}.
\]

If \(z_L\to\infty\) and \(E_L/a_L\) remains bounded, this tends to
zero. This explicitly conditional implication needs no unproved real
limit for another map. It proves failure only for the unit-target choice.
Changing m changes h and pays its multiple of U. Mixing source-changing
directions in the full kernel is allowed and is not covered by this failure.

The finite evidence reconstructs 28 banks and 166 odd targets, including
the unit target, primes, nearby leading approximants and m=a_L. It checks
original coefficients, the first failure, the complete gcd and both
primitive coordinates in the ternary, signed and quinary settings. The
quinary shift lattice and signed cycles remain explicit controls. No
qualitative recurrence theorem or real convergence is used to assert the
constructed nonzero first failure.
