---
name: theory/g1_tower/L12564_positive_quadratic_identity/_proof
desc: |
  Three complete source blocks give an exact residual identity, a translated positive-source guard and a full coefficient-content lifting rule.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T18:50:29Z
---

# theory/g1_tower/L12564_positive_quadratic_identity/_proof

***

Expansion of B at U+V+W leaves -W(V+W)^2. At X=-C the three
terms are (2U-W)C^2, U(3U+2V)C, and U^2(U+V), nonnegative
and the last strictly positive at rho. Translation replaces C by
C+H(rho)>0 and retains EVERY H and H^2 term:

    (B0,B1,B2) -> (B0-H B1+H^2 B2, B1-2H B2, B2).

The quotient by the complete polynomial gcd has integer coefficients.
Division at rho followed by the indicated sign preserves positivity.
Since w_i(rho)=t_i, their positive-weight combination is positive at
every negative real X=-C.

Suppose the rational representation already equals a primitive integral
polynomial A. Taking D to be the least common multiple of every
representation coefficient denominator, the complete integer sum is D A
and its coefficient gcd is exactly D. A large certificate denominator
need not enlarge the FINAL primitive output. This does not authorize
dividing a denominator of an arbitrary nonintegral output.

## Native contact remains separate

Recompute the residual against the COMPLETE F, including the head
and the tail beyond the three blocks. For an output of exact contact
M put m0=max(deg P0+1,deg P1+2,deg P2+2,2). Shifting it by
z^(m-m0) is normal exactly when m0<=m<=M-m0+2.
Polynomial weights can cancel excess degrees, but every excess
coefficient and contact row must be included in the linear system.

For U=7z^6,V=1016z^18,W=64512z^29, division by the complete factor
7z^6 followed by multiplication by z^8 gives

    P0=49z^20+7112z^32,
    P1=-21z^14-2032z^26,
    P2=2z^8-9216z^31.

Its residual has order 67 on the three-deposit prefix, and it is
normal at m=33. The sign condition holds because
W(rho)/U(rho)=8589934592/10460353203<2.
[[theory/g1_tower/L12563_selected_regeneration_certificates/_index|The exact finite certificates]]
retain its full norm and later binary layer, and further positive
polynomial-weight constructions with all rational lifting costs paid.
