---
name: theory/g1_tower/L12591_selected_clearance_price/implication
title: "The aligned selected clearance-price estimate \u2014 conditional implication"
desc: |
  The open full-source price premise asks for cumulative clearance savings at the same pd endpoints, with every integer correction paid.
tags: []
sources: []
created: 2026-10-30T11:15:00Z
updated: 2026-10-30T11:15:00Z
---

# The aligned selected clearance-price estimate — conditional implication

***

Put rho=2/3, beta=log2(3/2), gamma=log2(4/3)=1-beta. For a
binary word, d_t is its remaining odd-run length and a pd time is a suffix
maximum of the score 3d_t-2t. At odd ordinal j, E_j counts all preceding
even letters, c_0=2^E_0-1 and c_j=2^E_j-2^E_(j-1) for j>0.
Thus F=sum c_j z^j is the complete literal series. The native integral
lattice at m has degree caps (m-1,m-2,m-2), contact A(z,F)=O(z^(2m-2))
and full norm sum_(a,j)|P_j[a]|rho^a. Selection means A(rho,-C)!=0
at the unchanged ordinary positive C. A nonzero nonnegative point image
(P0(rho),-P1(rho),P2(rho)) is a sufficient selection condition.

This handles endpoint alignment directly; it does not intersect unrelated
cofinal sets. At these SAME endpoint orders m_i=floor(U_i/2)+1 set
`e_i=E_(ceil(m_i/2)-1)`. A sufficient replacement for a fixed linear saving
below R2 is the following selected-price premise, including finite presence:

    min_selected B(A) <= K_C m_i^k (4/3)^(m_i-1)
                           2^(e_i-eta S_i),                 (AC)

at cofinally many i, for some fixed eta>0. The original norm can replace B.
For bounded s, [[theory/g1_tower/L12588_residue_graph_norm/_index|the paid graph norm comparison]] makes the two versions equivalent up to a polynomial
factor. By [[theory/g1_tower/L12589_accumulated_pd_clearance/_index|accumulated clearance dominating logarithms]], eta S_i dominates k log m_i+log K_C+2log C. [[theory/g1_tower/L12586_quadratic_source_plateau/_index|The literal original-source lower bound]] for every nonzero original integer value then contradicts (AC).
Thus (AC) would prove L527; it remains target-equivalent on actual H1 orbits,
not a strict K. An extension to all clock-compatible literal H1 words is also open; the larger domain alone does not prove a strict logical-strength comparison.

An illustrative sufficient transport estimate would be

    log(mu_(i+1)/mu_i)
      <= gamma(m_(i+1)-m_i)+(e_(i+1)-e_i)-eta Q_i

for the full selected graph minima, eventually, or a block/amortized version
with total error O(log m_i). A per-step O(log m_i) loss is NOT harmless:
its sum could overwhelm slowly growing Q_i. Source values and heads must
vary throughout; no old-cap multiplier recurrence is being revived.
The implication above is proved; the displayed price premise is open. Restricted to actual divergent H1 orbits it is target-equivalent: it contradicts their original integer floor, and is vacuous if no such orbit exists. Covering a larger class of formal words does not by itself establish a strict logical-strength claim. No strict K or independent referee ruling is asserted.
