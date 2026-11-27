---
name: theory/g1_tower/L3967_mixed_gap_certificates
desc: "Complete mixed shallow gaps admit two-component certificates with positive quadratic paid gain."
tags: []
sources: []
id: L3967
statement: |
  Fix integers d0>=1 and n0>=0. The unique 2-adic source s for the
  shortcut 3x+1 parity word product_(i>=0) 1^(d0+5i) 0 (11010)^(n0+i)
  is irrational. This formal word has depths tending to infinity at
  pd times. All shallow letters and deposits are included.
  Put R=32/27, q=2^10/3^8, z=2(2/3)^(d0+5)R^n0,
  z0=z, z1=zR, c0=-51/5, c1=(56/5)R^n0,
  f_i=q^binom(i,2)(c0 z0^i+c1 z1^i), c=(2/3)^d0.
  Then s=-1-c sum_i f_i. For n>=1 and m=4n define
  P(X)=product_(u=0,1) product_(r=m+1..m+n)(1-z_u q^r X),
  b_j=q^(-j(j+1)/2)[X^j]P, B=sum_j b_j,
  A=sum_(j=0..2n)b_j sum_(i=0..m-j)f_i.
  Clear (B,B+cA) by its least denominator L and divide its full gcd G.
  The resulting primitive pair (U_n,V_n) has nonzero source value with
  exact valuation H_n=10[binom(5n+1,2)-n(n+1)]
  +(d0+6+5n0)(5n+1)+5n+d0. Its full original coefficient charge
  h_n=(L/G)sum_j|b_j|(2+c sum_(i=0..m-j)f_i)
  dominates |U_n|+|V_n| and satisfies
  H_n-log2(h_n)>=(115-72 log2 3)n^2-O(n) -> infinity.
  Its roots are negative for all sufficiently large n. Every fixed
  complete positive-map prefix preserves the positive quadratic gain
  after its full cost, gcd and actual precision are paid. Thus no
  positive integer orbit has this eventual tail. For d0=7,n0=5,
  H_n=115n^2+210n+45 and a common clearing is
  D_n=5*3^(72n^2+112n+22), with h_n<=C D_n for fixed C.
  In that case the first 5n+2 complete blocks already determine the
  nonzero valuation of each form, independently of later continuation.
  No bounded-defect or arbitrary-H1 cofinal estimate is asserted.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-10-28T07:31:25Z
updated: 2026-11-26T21:53:56Z
---

# theory/g1_tower/L3967_mixed_gap_certificates

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3967_mixed_gap_certificates/_proof|_proof]]: An elementary two-component cancellation with complete denominator, source valuation, shallow toll and prefix budgets.

[[theory/g1_tower/L3967_mixed_gap_certificates/evidence/_index|evidence/]]: Exact mixed-gap forms, full costs, original-source values, signed controls and the bounded-defect repair.

***

**Standing.** Author-recorded proof, tier 0. No independent verification,
external irrationality premise, claim of priority or solution of L527 is
asserted. The [proof](_proof.md) constructs all coefficients and includes
every shallow deposit in its original-source charge.

The two components arise by summing the complete repeated cell `11010`.
Their algebraic coefficients have opposite signs, but every original
deposit and every head weight is positive. The denominator bound therefore
pays the complete coefficient lift, including the constant coordinate.

This extends the
[[theory/g1_tower/L3964_rectangular_single_component_certificates/_index|single-component affine-depth calibration]]
to a family with growing mixed shallow gaps. The formal word lies in the
regime where the real affine multiplier grows quadratically on a logarithmic
scale, faster than the deep depths. It is not excluded by a small-multiplier
realizer bound alone.

## Controls and the remaining gap

The signed $3x-1$ transport changes the source to $1+cF$ and the form to
$(B,-B-cA)$, retaining the same full absolute charge. The seventeen cycle
has bounded depths and fails the growing-family hypothesis. For multiplier
five, the state is $3s+1$ and the leading estimate becomes
$115-72\log_2(5)<0$; the needed positive margin fails. The cycle at one
also has bounded depths. The control $\Delta(s)=9(s-7)/4096$ retains its
actual zero at seven.

Adding the bounded depth defect $\operatorname{popcount}(i)\bmod2$ preserves
formal H1 but destroys the simultaneous cancellations. Rebuilding the
complete aggregate kernel gives positive finite independent gains, with
all original costs paid. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/mixed_gap_selection|word-adapted cofinal estimate remains open]].

## How to verify

Run `uv run --no-sync python wiki/theory/g1_tower/L3967_mixed_gap_certificates/evidence/main.py`.
The [evidence entry point](evidence/_index.md) checks exact cancellation,
grouping, full gcds, coefficient price, independent inverse-parity source
values, fixed-prefix pullback, controls, and the bounded-defect repair.
It uses the retained L3966/L3965 hull and minimum helpers only for the
finite repair calculations. The infinite result follows from the written
elementary proof, with no external theorem presumed.

## Roadmap

The stated calibrated-family theorem has no open proof step. Extending
its fully paid gain to nonperiodic deep depths and arbitrary intervening
gaps, and selecting such certificates on every H1 orbit, remains open.
