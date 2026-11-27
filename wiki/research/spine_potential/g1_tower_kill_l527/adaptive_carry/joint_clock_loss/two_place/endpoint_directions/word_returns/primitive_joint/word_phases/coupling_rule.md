---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/coupling_rule
desc: "A source-dependent two-residual rule recovers finite joint minima, but its complete price has no cofinal upper bound."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/coupling_rule

***

This finite test retains the normalized integer histories and full price
of [[theory/g1_tower/L11803_primitive_chain_full_content/_index|L11803]].
It tests a genuinely shared middle center, not a product of independently
optimized contents. The cofinal selection remains open in
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/_index|the complete-word sketch]].

Fix cuts 0<p<j. Let the two complete links have clocks (n_1,s_1) and
(n_2,s_2), banks M,m_p,m_j and actual tolls

    R_1=2^n_1 m_p-3^s_1 M,
    R_2=2^n_2 m_j-3^s_2 m_p.

Fix a common denominator L and an integer u_0, so q_0=u_0/L. The first
residual class is

    t_1=L R_1-3^s_1 u_0,
    sigma_1=t_1+2^n_1 u_1.

Choosing u_1 changes the second class:

    t_2(u_1)=L R_2-3^s_2 u_1,
    sigma_2=t_2(u_1)+2^n_2 u_2.

These are the actual cleared residuals of the single triple of centers
(u_0/L,u_1/L,u_2/L). The admissible candidates here have L<=16,
|u_0|<=8, |u_1|,|u_2|<=256, positive shifted banks, and
sigma_i=+/-2^alpha 3^beta c with 1<=c<=256 prime to six. The actual lcm
of the reduced center denominators must equal L, both residuals must be
nonzero, and the primitive four-term relation must be nondegenerate.
Every candidate pays W_star with all center heights and one full gcd.

The candidate enumeration is complete in this stated bounded family.
If sigma=t modulo 2^n and t is not zero modulo 2^n, its binary valuation
is forced to be v2(t); otherwise that valuation is at least n.
The bound |sigma-t|<=256*2^n bounds |sigma| and hence both smooth
exponents. Enumerating the two signs and every c in the interval obtained
from that bound covers exactly the permitted nonzero residuals. This is
a chosen finite rule, not the height-independent cover of all centers.

The joint rule minimizes complete W_star over the candidates. A
first-link rule, for each (L,u_0), first minimizes
(M+1)H(q_0)H(q_1)out(sigma_1), breaking ties by |u_1|, among first
residuals which admit a legal completion, and then minimizes the complete
price over their second residuals. The extendibility qualification is
part of this rule: it is not an unconditional causal selection. The
global minimum over (L,u_0) is then taken for each rule.

| Retained word and cuts | Total N | Both rule prices | Joint centers | Actual residuals |
|---|---:|---|---|---|
| 27, (0,1,2) | 11 | 16 | (0,0,-1/2) | (2,-18) |
| 27, (0,1,3) | 15 | 128 | (0,0,-3/16) | (16,-16) |
| 27, (0,2,3) | 15 | 144 | (-4/9,-2,-1) | (-27,27) |
| regular ramp, (0,1,2) | 25 | 49(M+1) | (0,0,0) | (7,7) |
| shallow burst, (0,1,2) | 22 | 49(M+1) | (0,0,0) | (7,7) |

The first three prices equal the unrestricted joint minima certified by
[[theory/g1_tower/L11804_complete_primitive_center_covers/_index|L11804's complete rational-center cover]].
The independent two-center minima at prefixes 2 and 3 are 89208/1415 and
4440/23 respectively. Thus the rule finds the genuine finite shared-center
gain. It does not distinguish the two tested selection variants: their
best complete prices agree in every row. No cofinal advantage of look-ahead
selection is inferred.

For the ramp and burst, no candidate in this bounded residual rule beats
the natural zero-center price. Their original sources are large, and
this is a finite comparison with that price fully retained. It excludes
neither arbitrary-height rational centers nor any cofinal construction
on one unchanged history.

## Bank-free controls

The sharper price V of
[[theory/g1_tower/L12056_primitive_terminal_component_clock/_index|L12056]]
removes some of the cost of matching the actual banks. Eight exact
nondegenerate integer tuples are retained in the evidence assets. At
the five displayed two-link skeletons their witness prices are
2,4,10,46,10. They obey the exact height bound
H<=2^N*3^(2N), equivalently log2 H<=(1+2log2 3)N.
They are witnesses, not certified minima: their discovery search used
bounded numerator and smooth-exponent ranges and a floating height
filter. The checker recomputes their identities, V, H and nondegeneracy
exactly, without rerunning or relying on that filter.

Small bank-free witnesses do not give correspondingly small paid prices
on the actual word. Conversely, the fixed-dimensional lower consumer
does not prove that no H1-specific upper construction can be established;
constructing a consumer-forbidden object from a hypothetical H1 history
is precisely the proposed contradiction proof. Neither this finite test
nor the bank-free lower bound closes that open implication.

The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/evidence/_index|portable evidence]]
replays the bounded coupling rule and all eight exact skeleton witnesses.
