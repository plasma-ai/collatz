---
name: research/models_computation/nonlinear_divisibility_reserves/inverse_history/newton_reserves
title: "Newton reserves on actual native histories"
desc: "Exact contracting envelopes isolate three separate unbounded-switch floors; current-size alternatives move the gap to payment."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T00:42:45Z
---

# Newton reserves on actual native histories

[[research/models_computation/nonlinear_divisibility_reserves/inverse_history/_index|..]]

[[research/models_computation/nonlinear_divisibility_reserves/inverse_history/newton_reserves/evidence/_index|evidence/]]: Seven deterministic legs replay native dictionaries, root histories, bounded-switch exception domains, counterexamples and controls.

[[research/models_computation/nonlinear_divisibility_reserves/inverse_history/newton_reserves/failure_analysis|failure_analysis]]: Actual alternating paths and small roots distinguish failed formulas from still-open native floors; bounded integer forcing loses the binary history.

***

The full conjecture still needs the
[[research/models_computation/nonlinear_divisibility_reserves/joint_energies/odd_core/_index|all-input odd-core unit reserve]].
The three block languages here are separate necessary obligations, not
a replacement for that construction. Every root, carry, switch and
quotient belongs to one positive integer with its actual finite history.
All retained results are author-recorded; no strictly weaker keystone
or independent verification is claimed.

[[theory/models_computation/L9918_native_arc_dictionary/_index|The native dictionary]]
gives qK'=pK+e'-e and its exact cosets, with finite entry/exit
qualifications. On its unique inverse history let k=K_0,
A_B=Delta^B K_0, r count changes in the binary labels, and
M_B=max((3q-p)|A_B|,2^B). The
[[theory/models_computation/L9919_max_newton_reserve/_index|max envelope]]
M_next<=2M makes

```text
G_B=k^5(7q/16)^r M_B/q^B,
N_B=min{j>=0:(7/8)^j G_B<=1}
```

total and natural, with strict payment exactly when G_B>1 at the
nonterminal source. The whole-height bounded-switch theorem covers
r<=3,5,4 in the three respective languages. For unbounded r the
floor is still an exact missing arithmetic input.

## Separate residual obligations

| Native language | Arc domain | Held floor domain | Still open |
| --- | --- | --- | --- |
| 1101110 / 1110110 | p=243,q=128,y=106 mod115 | r<=3 | All-r MF; signed R_* common floor; guarded L9913 floor |
| 110 / 101 | p=9,q=8,no extra coset | r<=5 | Its own all-r MF and guarded L9914 floor |
| 11110111000 / 11110110100 | p=2187,q=2048,y=0 mod139 | r<=4 | Its own all-r MF and guarded L9915 floor |

For each row, its global MF would give its own paid natural block
rank, hence exclude that language. For a continuing native boundary use
1+N, and for the final native block exit use 0. The bounded entry/exit
clocks from the dictionary cover the endpoints; no infinite path can
remain outside the normalized coordinates. The conclusions are separate:
a GE floor does not discharge either added block obligation, and even
all three exclusions together do not construct a full unit reserve.

For GE the precise extra consequence is
[[theory/models_computation/L9920_conditional_newton_clock_bounds/_index|MF implies the uniform original-clock bound R_*>-745]].
This implication is stronger than a mere per-root exit observation and
remains conditional. The older sum floor NF implies R_*>-642, and
the sufficient amplitude condition M_B>=4*2^B implies R_*>-1174.
No antecedent is proved for unbounded histories.

The [[theory/models_computation/L9921_current_size_newton_reserve/_index|current-size alternative]]
has an unconditional floor on every finite native history. Its
payment is proved when M_B>=S*2^B, with S=4,8,4 respectively.
Its global 9/8 payment is false at the literal edge
10939210859 to 12306612217; the corresponding GE and eleven-step
formulas remain open after their first tests. Direct payment there
would give different paid block reserves. Only the stronger GE amplitude
hypothesis is shown to repair the original signed clock.

## What a sufficient input must preserve

The recurrence qA_next=(p-q)A+c and the bound |c_B|<=2^B alone
do not give a floor. [[theory/models_computation/L9922_free_forcing_floor_counterexample/_index|An explicit relaxed continuation]]
starts with a genuine GE root and seven native edges but then requires
e_8=-76. The needed input must keep c_B=Delta^(B+1)e_0, all
reconstructed e_j in {0,1}, the actual current quotient and the native
coset. Independent residues, free small carries and separate run
realizers do not meet this obligation.

The [[theory/models_computation/L9923_switched_sum_newton_reserve/_index|sum-envelope construction]]
and its k^2 variant retain their exact open scope. Their tested failures
and the positive carry-energy failures are in [the failure analysis](failure_analysis.md).
The original guarded candidates L9913-L9915 remain open; their proved
exit branches are not invalidated by a different formula's failure.

A natural-rank existence equivalence does not prohibit constructing
one. For a computable partial map with decidable domain, termination
allows the exit-time rank by simulation, and a natural paying rank
proves termination. That logical equivalence supplies no formula or
proof of its local inequalities. A finite natural lexicographic tuple
also proves termination; a drop in one coordinate can reset a later
coordinate arbitrarily high, so scalar path-length bounds do not apply
coordinatewise. The finite future-switch tuple (1,2),(1,1),(0,1),(0,0)
on 386520,733784,1393043,2644605 is valid, but a total all-input
method of computing its future-switch coordinate is unproved.

The supplied GE chains 12888 to 24467 to 46449 and
386520 to 733784 to 1393043 to 2644605 retain actual incoming and
outgoing constraints. On their continuing arc portions N has values
458,451 and 611,574,567; the last native exit uses the separate clock.
These are finite checks only. The signed 3x-1 cycles through 5 and 17
and the 5x+1 cycles through 13 and 17 still preclude global strict
descent. The partial-map expanding-positive-coordinate hypotheses do
not hold on those whole cycles. Isolated positive affine centres are
not a separator.

The invariant term 100bitlen(native root)^2 can be added to any paid
block reserve without affecting payment. The one-edge root family
88+31104*2^j from L9910 gives an explicit quadratic output, escaping
fixed additive O(H) readouts. A new feature name or an unbounded signed
output is not itself such an escape. These constructions are not
sparse min-plus series.

The published conjectural implications remain those in the
[[research/models_computation/nonlinear_divisibility_reserves/inverse_history/root_reserves|source comparison for the three block obligations]]:
the general stopped-ceiling question specializes to
(243,128,{18,87}), (9,8,{0,6}), (2187,2048,{0,1664}), and the
Periodicity Conjecture separately implies the bare exclusions. Neither
question is a premise or supplies the quantitative floors here. No
converse to Mahler's Z-number problem is claimed.
