---
name: theory/g0_cycles/L2900_changing_mass_trace_descent
desc: "A multi-phase normalized trace with constant odd mass gives a literal shorter word and an integer descent under a conductor gcd condition."
tags: []
sources: []
id: L2900
statement: |
  Let e be a primitive positive exponent word of length K=d*t and total A=d*a,
  d>=2, with positive rational cycle x_i and Delta=2^A-3^K>0. Put
  E_i(l)=sum_(0<=h<l)e_(i+h), b_(i,j)=E_i(j*t)-j*a for 0<=j<d,
  m_i=min_j b_(i,j), r_(i,j)=b_(i,j)-m_i, Q_i=sum_j 2^r_(i,j),
  and S_i=sum_j 2^r_(i,j)*x_(i+j*t). If the odd part of Q_i is a
  constant c, write Q_i=c*2^beta_i. Then Z_i=S_i/Q_i is a positive
  rational cycle with t-periodic positive integer word
  v_i=e_i+m_(i+1)-m_i+beta_(i+1)-beta_i of total a.
  If all x_i are integers, den(Z_i) divides gcd(c,2^a-3^t).
  If all x_i are integers, that gcd is 1 and the source is nontrivial,
  Z is a nontrivial
  positive odd integer cycle with primitive odd period at most t<K
  and strictly smaller maximum. In particular this source cannot be
  a least-period or least-maximum nontrivial positive integer cycle.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T06:06:41Z
updated: 2026-10-26T06:06:41Z
---

# theory/g0_cycles/L2900_changing_mass_trace_descent

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2900_changing_mass_trace_descent/_proof|_proof]]: Normalized weight transport, integer denominator intersection and the mass-nine three-phase family.

***

The [proof](_proof.md) constructs the clock from the source exponents;
it does not first assume a target word. The masses may change by powers of two.
The family with blocks (3,P,7,Q), (1,P,7,Q), (5,P,1,Q), for binary strings P,Q,
has odd mass 9 and target (4,P,4,Q). Its denominator condition is automatic.
A primitive (51,81) rational fixture has minimum above 29 and discrepancy 4
at both eligible shifts, so this family extends beyond a max-two discrepancy
hypothesis. The fixture does not supply an integer countercycle.

**Standing.** Author-recorded proof, tier 0. Ordinary integrality is used
only in the denominator intersection. The claim is a conditional descent,
not a supplier for every source and not a proof of
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]].
The half-order case recovers the construction in
[[theory/g0_cycles/L1071_constant_magnitude_half_sum_fold/_index|L1071]];
that card is context, not a premise of the proof here.

**Verification.** Read the proof and run `uv run --no-sync python -O wiki/research/g0_cycles/changing_mass_trace/evidence/main.py`.
The [[research/g0_cycles/changing_mass_trace/evidence/_index|shared exact evidence]] checks the two declared
finite trace cells, the family, a noncoprime-mass control and literal sign and
multiplier controls. The written argument supplies the universal conclusion.

## Roadmap

The stated conditional construction is complete at author standing.
[[research/g0_cycles/changing_mass_trace/_index|The whole cycle sketch]] still needs coverage of varying
odd mass, surviving conductor factors and coprime totals. The
[[theory/g0_cycles/L2901_support_cover_obstruction/_index|support-cover obstruction]] rules out one rational positive
mixture extension; it does not settle integer-conditioned selection.
