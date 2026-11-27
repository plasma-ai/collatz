---
name: theory/g1_tower/L3290_finite_ramp_window_transfer
desc: |
  Mixed-grid Hasse bounds preserve the calibrated nonzero value on finite
  ramp cylinders and exclude sufficiently long regular windows in one orbit.
tags: []
sources: []
id: L3290
statement: |
  Fix an odd a>=3, eta in {1,-1}, and d>=1. Put q=a/2,
  z=2q^(-d), phi(3u+r)=3u(u+1)/2+r(u+1), 0<=r<3,
  rho=-eta*a^(-d)*sum_(j>=0)z^j*q^(-phi(j)), and
  v_j(X)=q^phi(j)*(-a^d*X-eta*sum_(l=0)^j z^l*q^(-phi(l))).
  For 3|n, n>=3, put D_n=det(v_(3i+j))_(0<=i,j<n) and let
  P_n,d be its primitive integer normalization. For r>=0 define
  R_(r,d)=(r^3-r)/6+(d+1)(5r^2-3r)/2+r*phi(r)-sum_(j<r)phi(j),
  and A_(n,d)=R_(n,d)-R_(n-1,d)+phi(4n-4).
  Every kth Hasse derivative, 0<=k<=n, satisfies
  v2(Hasse_k(D_n)(rho))>=R_(n-k,d)-k*phi(4n-4).
  If v2(x-rho)>=A_(n,d)+1, then v2(D_n(x))=R_(n,d), hence
  P_n,d(x) has the same finite value valuation as P_n,d(rho).
  Every odd bank satisfying the unit-gap resets d_j=d+ceil(j/3)
  through reset J=5n lies in this cylinder. At a=3, uniformly along
  3|n tending to infinity and d=d(n)=o(n), the primitive margin has
  liminf (v2(P_n,d(rho))-log2||P_n,d||_1)/n^3
  >=7/6-(103/144)log2(3)>1/45.
  Consequently no positive integer shortcut orbit contains such blocks
  cofinally with limsup d/n<=1/20 and limsup s/n^2<=1/100, where s is
  the shortcut start time. In particular d=o(n), s=o(n^2) are excluded.
  All history before each block is retained in its original-seed polynomial.
status: proved
tier: 0
depends_on: [L3335]
created: 2026-10-26T21:45:00Z
updated: 2026-10-26T21:48:13Z
---

# theory/g1_tower/L3290_finite_ramp_window_transfer

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3290_finite_ramp_window_transfer/_proof|_proof]]: Rectangular moment minors bound every jet; a finite reset cylinder
preserves the least value and a full affine pullback pays for all history.

[[theory/g1_tower/L3290_finite_ramp_window_transfer/evidence/_index|evidence/]]: Rebuilt canonical pencils, all finite Hasse bounds, cylinder perturbations,
actual integer reset prefixes and original-seed pullbacks with controls.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) establishes
all Hasse bounds, finite-cylinder stability, uniform depth dependence,
and the complete prefix transport. It consumes the exact nonvanishing
and coefficient estimates of
[[theory/g1_tower/L3335_three_phase_mixed_grid_supplier/_index|L3335's canonical supplier]].
No independent examination or whole-pillar conclusion is recorded.
The [evidence](evidence/_index.md) checks every jet in its stated finite
domain, actual finite integer realizers, and the transported polynomials.

The determinant is the same canonical polynomial, scaled by
q^(-2dn(n-1)) and transposed. The new assertion is its stability under
an arbitrary continuation after a finite reset block, and the resulting
original-seed transfer. It does not require an eventually periodic future.
In particular it excludes the formal H1 tape with one extra depth at
each reset index 64^m, m>=1, by selecting the regular windows between
those defects. The polynomial crossing a defect need not retain its
periodic content bound.

Here a block through reset J means depths d_j=d+ceil(j/3) for
0<=j<=J and gaps g_j=1 for 0<=j<J. Depth and gap conditions after
that point are unrestricted. The times s in the final conclusion count
shortcut steps from one fixed positive integer seed.

**Exact limitation.** H1 does not by itself provide the stated regular
windows. The formal H1 tape d_j=1+ceil(j/3)+t_j, where t_j is binary
digit-sum parity, has no exact ramp of seven consecutive reset depths.
This is a counterexample to that symbolic window-selection premise,
not a positive-integer counterexample to L527. The proof gives the
short combinatorial argument. Arbitrary H1, the nonperiodic projected
value-class height, and the original L3002 lattice remain open.

**Controls and integrality.** The finite jet and stability arguments
hold at a=5 and for both signs; the cubic height lower rate is negative
at a=5. Cyclic words fail the ramp hypothesis. The actual seed-seven
root remains at its own bank and is not removed. The closing inequality
uses the same fixed positive integer seed for every transported
polynomial; separate finite realizers cannot replace it.

## Roadmap

This gives a restricted nonperiodic transfer of the calibrated
construction. The
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/_index|whole-target argument]]
still needs a certificate for words without sufficiently long exact
ramps, or an independent arithmetic restriction on positive-integer H1
orbits that supplies useful windows. A bounded perturbation cannot
inherit the periodic content divisor without a separate proof.
