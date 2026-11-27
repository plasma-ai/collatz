---
name: theory/g1_tower/L3872_pure_phase_reward_bound/_proof
desc: Full argument and exact limitations of L3872.
tags: []
sources: []
created: 2026-10-28T07:00:00Z
updated: 2026-10-28T07:00:00Z
---

# theory/g1_tower/L3872_pure_phase_reward_bound/_proof

***

All logarithms are base two. For a nonzero integer, out removes all factors of 2 and q from its absolute value. In every zero relation divide the full gcd, let H be the maximum absolute coordinate, and put R=H/product out(coordinate), Phi=log2 R.

The common selected family admits an all-phase calculation. For q=3
or 5 and m>=1, the primitive triple (q^m,-1,1-q^m) has

    f_q(m) := Phi-epsilon*log H
      = v2(q^m-1) + log(q^m/(q^m-1)) - epsilon*m*log q.        (P8)

For q=3, v2(3^m-1)=1 at odd m and 2+v2(m) at even m.
For q=5 it is 2+v2(m) for every m. These follow by factoring off
the odd part of m and then repeatedly using q^(2r)-1=(q^r-1)(q^r+1).
Thus v2(q^m-1)<=2+log m. For every fixed epsilon>0, (P8) is
bounded above by

    2+log m+log(q/(q-1))-epsilon*m*log q,

which has a finite maximum. This covers arbitrarily large phase
changes in this family, not just the tested phase window.

At epsilon=1/64 the exact maximum is at m=64 for q=3, with reward
6.415037499..., and m=32 for q=5, with reward 5.839035953....
For fixed v2(m), (P8) decreases as m increases, so only m=2^s and
the odd case m=1 need consideration. At consecutive powers of two
its increment is strictly less than 1-2^s*log(q)/64. It is therefore
negative for s>=6 in q=3 and s>=5 in q=5. Exact rational comparisons
of the finitely many remaining powers give the stated maxima; the
driver additionally checks every m<=256. Displayed decimals do not
round away the small positive term log(q^m/(q^m-1)) in the proof.

Consequently, selecting ell=o(K) comparisons from this family gives
only O(ell)=o(K) total weighted reward. On a hypothetical positive
H1 source, the original lower bound Phi_original>=delta*K-o(K)
then implies epsilon*S+D>=delta*K-o(K), incompatible with a fixed
positive c in the desired consumer. This refutes THIS proposed
supplier, not H1 or general signed reassignment. The calculation is
control-neutral and cancels the bank; it supplies no new use of
positive integrality. The mixed relation (3^53,-2^84,-(3^53-2^84)) is outside the one-parameter family.

**Verification.** This is an author proof of [[theory/g1_tower/L3872_pure_phase_reward_bound/_index|the stated claim]]. The [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/carry_consumers/valuation_coupling/evidence/_index|exact finite evidence]] tests its formulas and counterexamples; it does not prove an H1 supplier. No external theorem is a premise of the algebraic calculation.
