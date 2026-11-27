---
name: research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/carry_credit
desc: "Exact carry credit and a positive literal boundary isolate the remaining signed source-time estimate; instantaneous and boundary-only payment fail."
tags: []
sources: []
created: 2026-10-28T17:24:00Z
updated: 2026-10-28T17:24:00Z
---

# research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/carry_credit

***

The target remains [[theory/spine_potential/L529_no_divergent_orbit/_index|exclusion of divergent ordinary positive integer orbits]]. The argument is inherited and all closed results here are author-recorded tier 0. The arbitrary-source time bound remains open.

## End-to-end argument

1. [[theory/models_computation/pair_trace/L10427_integer_energy_consumer/_index|Distinct-integer occupation]] gives sum h_n(m)^2>=c_m H^(11/9) on any unbounded fixed orbit, without L6000.
2. [[theory/models_computation/pair_trace/L10429_ordered_pair_energy/_index|The ordered pair kernel]] retains each fixed diagonal and every terminal phase.
3. [[theory/models_computation/pair_trace/L10432_source_cut_energy_identity/_index|The literal fixed-cut recurrence]] gives E_next-E=R+g-L. It bounds g only above; it never asserts |g|<=u.
4. [[theory/models_computation/pair_trace/L10692_carry_credited_cut_identity/_index|Credit the actual positive carry loss]] C to obtain Rhat=R-C and E_next-E=Rhat+I-L, with 0<=I<=u.
5. [[theory/models_computation/pair_trace/L10693_positive_cut_boundary_budget/_index|Four-child domination]] proves 0<=L<=(8/9)I. Thus J=I-L is nonnegative and summable, with an exact future correction and computable remainder.
6. **[GAP]** [[theory/models_computation/pair_trace/L10695_credited_source_time_arithmetic_bound/_index|Bound the signed triangular time sum of Rhat for each fixed M]], or bound both parity partial sums above by M-dependent constants. No universal bound is obtained by the boundary theorem.
7. L10692 consumes that estimate to exclude divergence and yield finite coefficient stopping on each original interval, without cycle exclusion.

L10435's all-horizon result for M=47 transfers to corrected debt because Rhat<=R. It uses convergence of sixteen specified sources and an analytic complete-companion envelope. It does not prove the arbitrary-M quantifier. Conversely, L529 together with exclusion of nontrivial positive cycles would imply raw STP and STA by the per-source envelope in L10692. That additional hypothesis stays explicit; the hardest link's strict strength is unknown.

## Failed payments and exact scope

At n=14,M=47 the full raw debt exceeds 0.0009040990943179, but the actual carry credit exceeds 0.0548448036786886, leaving corrected debt below -0.0539407045843706. The ideal strip lies in [0.0006082585204844,0.0006082585204845] and leakage in [0.0003515705358183,0.0003515705358184]. All four actual wraps and companion multiplicities are retained.

Two simpler comparisons fail in the retained exact tests. Freezing all descendant phases at their ideal wrapped phases while keeping actual biased suffix weights gives debt greater than 0.0035 at that same n=14,M=47. The normalized single-state law (r,q)=(7,9), reached by source 149 at depth 6, gives credited debt greater than 19/100. The latter refutes a universal statewise/positive-mixture shortcut, not the actual full canonical law.

For the statewise test, the initial phase is 7/9 with mass one. Its four ordinary suffix inputs are 7+9j. Their two-step (endpoint, odd-count) pairs are (17,2),(4,0),(19,1),(26,1). The actual phases are x/(9*3^o) and actual scaled weights (3^o/4)^(1/4)/4; ideal phases are (7+9j)/36 with fair scaled weights kappa^2/4. The failed debt is the actual pair energy minus the ideal fair pair energy minus (1-kappa^4)P(7/9,7/9). Exact enclosures give a lower bound 482002710196579/2500000000000000>19/100. This definition distinguishes the point-law comparison from the complete-source witness.

[[theory/models_computation/pair_trace/L10694_instantaneous_credited_cut_payment/_index|The complete-law fixed-cut counterexample]] at n=26,M=47 has Rhat>1/200. Its rigorous full-companion completion shows that the whole future boundary credit is already below 10^(-6). Consequently nonnegative correction from that credit alone cannot make energy nonincreasing. A more precise estimate on the same small credit cannot pay this excursion. Earlier signed current or an additional source-dependent potential is needed.

Positivity of the energy is no obstruction to cancellation of its increments: E_n=2+(-1)^n has cancelling differences. Likewise high Walsh characters equal to one on a source interval do not prohibit cancellation of their coefficients: (1-chi_bit)/2 vanishes below its bit threshold. These examples refute those general impossibility inferences only; they do not supply the missing Collatz coefficient relations.

## The surviving source-time repair

For the same original-source cut define Bhat_(r,K)=sum_(j<K)Rhat_(r+2j). The exact identity is

    E_(r+2K)=E_r+Bhat_(r,K)+U_(r,K),  0<=U_(r,K)<=A_r.

A potential P_(r,K)=C_(M,r)-Bhat_(r,K) would give E+P=E_r+C+U. Its nonnegativity is precisely the missing arithmetic assertion. At M=47, C=4730649 works at every horizon; arbitrary M is open.

The next attempted mechanism uses ordered original-source summation by parts on time antiderivatives. With m_i=3i+2 and Q_n(k)=sum_(i=0)^k Rhat_n(m_i),

    sum_(i=0)^k v_i Rhat_n(m_i)
      =v_k Q_n(k)+sum_(i<k)(v_i-v_(i+1))Q_n(i).

Use this identity on parity time antiderivatives before taking absolute values. Retain the source births, all wraps m to m+3*2^n, the original and terminal phases, and the exact cut leakage. The n=26 counterexample forbids demanding Q_n(k)<=0 at each time. The reached-state example forbids arbitrary positive-mixture domination. The unresolved input is an arithmetic bound on the actual joint source/time incidence, beyond these two false shortcuts. The first all-horizon test at M=47 passes; no counterexample to the general signed-time estimate is known here.

## Integrality and controls

All first-copy masks and endpoints belong to the same ordinary integers at every horizon. The complete second-copy law grows but its multiplicities are retained. No Haar typicality or changing congruence realizer replaces the source. The native 3x-1 cycle 5,7,10 defeats the diagonal bound and lacks rightward carry. For 5x+1 the fair factor exceeds one, so the summable reference budget is lost; no divergent five-map orbit is assumed.

Exact tests retain starts 27,31,41,47 at H=22,55,120,400,2000. Moving canonical all-odd sources m=3*2^H-1 at H=12,16,20,24 have terminal value 3^(H+1)-1; the complete fair window contains every canonical atom. Such changing sources test uniformity, not an infinite fixed orbit. [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/evidence/_index|The retained executable evidence]] includes all required inputs and the analytic tail specification.

Recognized open-problem implications: none known beyond the assigned Collatz/no-divergence problem. No implication to an unrelated open problem is asserted.
