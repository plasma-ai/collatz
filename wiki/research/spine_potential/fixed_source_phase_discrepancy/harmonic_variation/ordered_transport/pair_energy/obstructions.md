---
name: research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/obstructions
desc: "Exact atomic, cumulative, phase-prefix and source-prefix failures delimit local proofs of the signed time estimate."
tags: []
sources: []
created: 2026-10-28T15:30:00Z
updated: 2026-10-28T15:57:24Z
---

# research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/obstructions

***

The live estimate is the fixed-cut time bound [[theory/models_computation/pair_trace/L10434_source_time_arithmetic_bound/_index|STA]].
The following exact failures explain why its proof cannot assume a local
payment. They do not refute the complete signed time relation.

| Proposed local payment | Exact witness | What remains possible |
|---|---|---|
| Frozen one-step old-pair nonexpansion | At n=1, D_1<286/1000 but its frozen-weight successor exceeds 307/1000. | Actual carry and two-step integration. |
| Gamma_n<=0 | [[theory/models_computation/pair_trace/L10437_nonpositive_quadratic_forcing/_index|The full n=10 law has positive Gamma]]. | Absorption against (1-kappa^4)E and signed time sums. |
| Atomic two-step absorption | At reached state (7,9), Gamma>347/1000 while payment<33/1000. Source149 reaches it after six steps. | Actual prefix weights and complete companions. |
| Each row pays itself after all companions are averaged | R_4(41)>3/500. | Transfer between original sources. |
| Each initial center prefix pays itself | At n=14, theta<=2867200/59049 selects [2,5,11,14,41,8,17,23,29,38,47] and debt>11/2500. | Transfer across center cuts. |
| Each dyadic center band pays itself | At n=14, band [32,64) has debt>3/400. | Transfer across scales. |
| Each original-source prefix pays itself at each time | [[theory/models_computation/pair_trace/L10431_instantaneous_source_prefix_payment/_index|At n=14, cut47 has debt>9/10000]]. | Signed time payment for that same cut. |
| Cumulative old-source weight domination | [[theory/models_computation/pair_trace/L10438_old_source_cumulative_domination/_index|The actual carried cut at n=14 has surplus>17/100]]. | Integrated pair energy instead of pointwise order. |
| Every fixed-interval energy is nonincreasing | Original I_16=(16,32] increases from time20 to21; source27 increases at its first step. | A source-dependent accumulated bound. |

The state-7 atomic debt grows like q^2 on the actual family
(7,3^(h+1)); the inverse-source construction of L10423 gives its reachability.
Its actual small prefix weight cannot be replaced by one. The certificate
also tests the cycle states r=1,2 without claiming they decide the family.

For the quadratic growth assertion, the OO phase is 17/(9q), while the
other three phases are at least 1/4. The squared biased and fair OO masses,
including the kappa^2 prefactor, are 3/32 and kappa^4/16. Thus the atomic
absorption debt is

    [81(3/32-kappa^4/16)/578-(1-kappa^4)/98]q^2+O(1).

The coefficient equals (243/18496-1/98)+kappa^4(1/98-81/9248), with
both parentheses positive. All other pair kernels are bounded by 15/2,
so the O(1) is uniform in q. This proves positive quadratic growth along
the family; the displayed q=9 failure is separately certified.

For a translated all-odd singleton m_H=2^H-1, its exact terminal value is
3^H-1 and D_H^2=3^(5H)/(2^(5H)(3^H-1)^4). This tends to zero even though
D_H/D_0 grows. It refutes source-uniform atomic contraction, not a bound
for any fixed original interval. [[theory/models_computation/pair_trace/L10436_binary_block_energy_obstruction/_index|The binary-block family]]
extends that uniformity obstruction to bounded odd-run depth.

The stronger aggregate absorption Gamma_n<(1-kappa^4)E_n, and the
old-source comparison D_old<kappa^4 D_n, pass at every input n=0,...,14.
The two-step frozen-center comparison also passes there. These are exact
finite inequalities, not arbitrary-depth premises. The evidence retains
the original starts 27/31, their pair, anchors 41/47 and the entire I_16 at
H=0,22,55,120,400,2000, with direct versus sorted-pair comparisons.

The mathematical repair is to keep the literal original cut and sum its
rows over time. The recurrence L10432 preserves the fair remainder and
fresh-child leakage; the consumer L10433 permits a triangular time debt
smaller than K^(11/9) along a subsequence. That allowance lies outside the
failed instantaneous signs. It has an all-horizon test at M=47, but an
arbitrary fixed-cut proof is still missing.
