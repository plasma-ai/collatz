---
name: research/models_computation/nonlinear_divisibility_reserves/source_ordered/block_interfaces
title: "Three distinct bare exclusions and their optional floor interfaces"
desc: "Full unit coverage or SP* implies each bare exclusion; the GE and two added quantitative floor obligations remain separate and open."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T11:15:59Z
---

# Three distinct bare exclusions and their optional floor interfaces

***

Use COV_U as defined by
[[theory/models_computation/L12006_source_ordered_natural_reserve/_index|L12006]]
and SP* as defined in [the arithmetic analysis](descent_arithmetic.md).
The target in each row is bare exclusion of an infinite native
nonterminal block concatenation. Each follows from C. The quantitative
floors below are optional sufficient tools; C is not shown to imply them.

All native dictionaries and endpoint allowances are retained. The GE
clock is still R_*=bitlen(t^100)-200B+105r on the unique finite
inverse history of 128t'=243t-d, d in {8,9}. Neither a common
R_* floor nor its substitutes have been established here. The actual
chains 12888->24467->46449 and
386520->733784->1393043->2644605 retain both incoming mod243 and
outgoing mod128 requirements, root history and final-exit allowances.

**PROVED conditional implications.** Global COV_U supplies the full
rank R and hence C, so it excludes each of the three languages.
Their separate expanding block recurrences are unchanged. This implication
does not prove COV_U or any quantitative block floor.

SP* also implies the three **bare** exclusions directly, with the following bounded-cut argument for the 9/8 language. GE and eleven have
all positive coefficient prefixes within every block. For 110/101,
each complete block has coefficient ratio 9/8, and the only downward
internal ratio is 3/4 after the first two letters of 101.
Since (3/4)(9/8)^3=2187/2048>1, the minimum prefix coefficient
of any infinite concatenation is at the start or after the first two
letters of its first 101 among the first three blocks. Thus there is
a cut

```text
j0 in {0,2,5,8}
```

after which every coefficient prefix is strictly supercritical.
The exact first test checks all 32 five-block strings; the inequality
above proves that no later block lowers that minimum. Along a hypothetical
infinite native concatenation the block values diverge, so choose a late
boundary large enough that its bounded-cut state is >=2^25. SP* then
contradicts kappa=infinity there. The original halt and source guards
remain necessary. This gives a direct conditional implication for the
added 9/8 language, without first proving the entire C statement.

**OPEN, separately:**

| Obligation | Exact missing input and actual consequence |
| --- | --- |
| GE original clock | A common lower bound for R_* on all actual histories; fixed-switch constants do not supply it. |
| GE guarded L9913 | Its root-check failure branch has the stated positive floor; success would pay this block reserve. |
| GE MF/NF | Full binary reconstruction with unbounded switches and the native coset; MF gives R_*>-745, NF gives R_*>-642. |
| GE current-size/HA | Payment on actual low-amplitude states, or the stronger HA; HA gives R_*>-1174. Direct payment alone has no proved R_* bridge. |
| 110/101 L9914 | Its own guarded nonterminal floor on u>=8; success excludes this language only. |
| 110/101 MF/NF | Its own all-switch floor. The current-size payment formula is already false at 10939210859->12306612217; this does not refute MF/NF. |
| Eleven L9915 | Its own guarded nonterminal floor on u>=18; success excludes this language only. |
| Eleven MF/NF/current-size/HA | Its own all-switch floor or compatible low-amplitude payment input. No GE or 9/8 result substitutes for it. |

L9919's whole-height bounded-switch floors r<=3,5,4 and L9923's
zero/one-switch floors retain their exact scope. Free integer forcing
is still invalid by L9922; the reconstructed binary labels and actual
quotient cannot be discarded. No implication from C, SP*, GC or
COV_U to these stronger quantitative floors is proved here. The absence of a proved implication is not a proved logical nonimplication. Even all three bare exclusions do not construct the
full unit rank.



The expanding recurrences are 128t'=243t-d, d in {8,9}, n=36t-5;
8u'=9u+c, c in {-1,1}, u=n+6>=8; and
2048u'=2187u+128e, e in {0,1}, u=n+17>=18. Their native
cosets, finite final-exit allowances and binary labels remain those in
[[research/models_computation/nonlinear_divisibility_reserves/inverse_history/newton_reserves/_index|the inverse-history owner]].
The arc dictionaries are qK'=pK+e'-e, y=qK-e, with
(p,q,y mod(p-q))=(243,128,106),(9,8,unrestricted),(2187,2048,0).
For root k, history depth B and switch count r, the max signal is
M=max((3q-p)|Delta^B K_0|,2^B) and
G=k^5(7q/16)^r M/q^B. The sum version is
k^5(q/4)^r(|Delta^B K_0|+2^B)/q^B.
Each candidate uses one finite actual inverse history. Finite-switch
bounds do not establish the separate all-switch inputs.

The [real-window reductions](../inverse_history/real_windows.md) supply three further sufficient conditions. Their nonexistence assertions are not known consequences of C; the zero-overlap coding obstruction concerns the relaxed real system only.


[[theory/models_computation/L12017_alternating_run_clock_floor/_index|Alternating-run divisibility supplies the separate GE floor R_*>=-4608 on B-r<=29]],
allowing unbounded switch count. The [digit account](continuation_accounting/digit_accounting.md)
retains its exact proof, the paired-congruence limitation and finite
census scope. Histories with both unbounded switches and equal adjacent
pairs remain open. No nine or eleven floor, real-window converse, or
full-unit rank is obtained from this partial result.
