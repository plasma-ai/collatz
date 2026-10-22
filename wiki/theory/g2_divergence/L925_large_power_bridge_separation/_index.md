---
name: theory/g2_divergence/L925_large_power_bridge_separation
desc: |
  L925: two long near-critical mechanical powers with bounded nonzero
  signed lifts require a separator of length asymptotically at least
  rA+sB/log_2(3/2). A four-term S-unit estimate permits a growing
  actual bridge defect. It supplies no events or recurrence.
tags: []
sources: []
id: L925
statement: |
  (a) For every integer C>=1 and real 0<epsilon<1 there is a positive
  constant kappa(C,epsilon) with the following property. Let A,B,r>=1,
  s>=2 and K,N,L,J>=0 be integers, let y,z be nonzero integers with
  |y|,|z|<=C, and suppose 2^B>C. Put E=L+sB, F=J+rK,
  M_1=z*2^(E+A), M_2=-z*2^E*3^K, M_3=-y*2^B*3^F,
  M_4=y*3^(F+N), H=max_i |M_i| and W=sum_i M_i. No nonempty
  subsum of the four M_i is zero, and |W|>=kappa*H^(1-epsilon).
  (b) Put beta=log_2(3/2). For every integer C>=1 and real 0<eta<1
  there is an integer Q(C,eta) such that the following holds. Suppose
  a positive shortcut Collatz orbit has an actual segment u^r h v^s,
  where u and v are any cyclic rotations of the mechanical binary
  words with ones at floor(iA/K), 0<=i<K, and floor(iB/N), 0<=i<N,
  respectively; 1<=K<=A, 1<=N<=B; A,B,r,s>=Q; and
  2^(A-2)<=3^K<=2^(A+2), 2^(B-2)<=3^N<=2^(B+2).
  Let h have length L and weight J. Write c_w for the carry in
  F_w(x)=(3^weight(w)*x+c_w)/2^length(w), delta_u=2^A-3^K,
  delta_v=2^B-3^N, and x,x' for the actual starts of u^r,v^s.
  If the original integer lifts y=(delta_u*x-c_u)/2^(rA) and
  z=(delta_v*x'-c_v)/2^(sB) satisfy 1<=|y|,|z|<=C, then
  L>=(1-eta)*(rA+sB/beta). The constants and threshold are qualitative
  and ineffective. No actual event supply, common lift ceiling,
  divergent-orbit exclusion or all-address window floor is asserted.
  [map: shortcut T for (b)]
status: proved
tier: 0
depends_on: []
created: 2026-10-21T06:55:00Z
updated: 2026-10-21T07:32:54Z
---

# theory/g2_divergence/L925_large_power_bridge_separation

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L925_large_power_bridge_separation/_proof|_proof]]: A strict two-adic valuation ladder makes Evertse's four-term estimate
applicable. Mechanical carry bounds then price both the odd and even
steps of a separating actual word and give the macroscopic spacing law.

[[theory/g2_divergence/L925_large_power_bridge_separation/evidence/_index|evidence/]]: Exact finite checks of the nonvanishing-subsums predicate, sharp
separator carry bound, mechanical rotations and actual signed bridges.
The qualitative S-unit estimate and asymptotic threshold are not computed.

***

**Standing.** Author-recorded by Plasma AI, tier 0. The
[proof](_proof.md) applies the published Theorem 2 of
[[../library/evertse_1984_sums_of_s_units/_index|Evertse's held paper on
sums of S-units]], with the full nonvanishing-subsums hypothesis proved
by valuations. The source dependence and reading limits are stated there.
No independent verification or effective threshold is claimed.

**Use.** The
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/nonlocal_deep_supply/_index|nonlocal
DEEP sketch]] seeks an operation on one fixed actual orbit. This result
retains the full separating carry and allows its defect to grow. It
replaces a uniform defect bound by a quantitative restriction on the
actual separator. It remains conditional on both events and both lift
bounds. In particular it does not cover an orbit on which such an
inventory is absent.

Part (a) permits arbitrary exponent data, including zero weights.
Part (b) uses positive-weight mechanical periods and both repetitions
large. It need not have Farey parents. The proof treats their cyclic
rotations without changing the actual start, sign, or period. No modular
order or alternative physical address is used.

For a sequence of actual pairs with A,B,r,s tending to infinity and
one fixed C, part (b) says

\[
 \liminf\frac{L}{rA+sB/\log_2(3/2)}\ge1.
\]

This is a necessary spacing law. A sequence with much longer separators
is not excluded. The result does not assert the finite inequality with
eta=0 or a computable onset for any positive eta.

**How to verify.** Read the proof and, from the repository root, run
`uv run --no-sync python wiki/theory/g2_divergence/L925_large_power_bridge_separation/evidence/main.py`.
The finite driver checks valuation separation, carry bounds, signed
actual bridges and essential boundary controls. It does not compute the
ineffective constants or verify the published Subspace Theorem input.

## Roadmap

The stated arithmetic and spacing implications are proved at author
standing. DEEP still requires actual common-cofinal supply with one
lift ceiling and a return theorem at a consumable scale, or a different
argument for the sparse-event and absent-inventory cases.
