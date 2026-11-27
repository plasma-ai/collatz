---
name: theory/g1_tower/L1452_fixed_term_run_concentration
desc: |
  Fixed-term depth budgets and bounded-run concentration from Evertse's
  published inequality, with a geometric selected-anchor exclusion.
tags: []
sources: []
id: L1452
statement: |
  For the shortcut 3x+1 map, fix an anchor c_0 on one positive-integer
  orbit, with x_(c_0)+1=2^d_0 m_0. Choose any k later anchors c_1<...<c_k.
  Write F=sum_(i=1..k)d_i and N=e(c_k)-e(c_0), where e(c)=c+d_c.
  Put alpha=log2(3) and p=(alpha-1)/alpha. For every fixed k>=1 and
  epsilon>0 there is c(k,epsilon), independent of the orbit and choices,
  such that F <= (p+epsilon)N + ((1+epsilon)log2(m_0)
  +epsilon*alpha*d_0+c(k,epsilon))/alpha. Consequently the sum of any
  fixed number of complete odd-run lengths before t is at most
  (p+o(1))t. A word with cofinal selected anchors satisfying eventually
  d_(i+1)>=r*d_i and c_(i+1)-e(c_i)<=gamma*d_(i+1), for fixed r>1 and
  0<=gamma<1/log2(3/2), has no positive-integer realizer. The proof uses
  Evertse (1984), Theorem 2, with its dimension-dependent constant.
  No uniform bound as k grows is asserted. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-10-24T21:10:00Z
updated: 2026-10-24T21:13:46Z
---

# theory/g1_tower/L1452_fixed_term_run_concentration

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L1452_fixed_term_run_concentration/_proof|_proof]]: Proof of L1452: Fixed-term depth budgets and bounded-run concentration from Evertse's
published inequality, with a geometric selected-anchor exclusion.

***

**Standing.** Proved, tier 0: author-recorded, conditional only on the cited
published theorem. No independent verification warrant is recorded.

The [proof](_proof.md) derives the exact reset and stretch identities, retains
the outside-{2,3} factors of both banks and tolls, and proves the concentration
and geometric conclusions. The initial bank belongs to the same fixed integer
throughout the argument. A separate finite realizer for each prefix is
insufficient.

The source input is
[[../library/evertse_1984_sums_of_s_units/_index|Evertse's published Theorem 2,
which supplies a fixed-dimension inequality for nondegenerate integral sums]].
It permits nonsmooth coefficients; their heights are charged, not discarded.
The theorem's statement and specialization have been checked against page 228,
display (14). Its full source proof is a published premise, not rederived here.

The [[theory/g1_tower/_index|G1 area]] supplies the target context. This claim
excludes concentrated selected runs even when arbitrary shallow bursts occur
between them. It does not show that every H1 tape has such a subsequence.

## Roadmap

The stated fixed-term theorem is closed at author standing. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/growing_clusters|growing-cluster
argument]] identifies the remaining diffuse H1 case. Its variable-term
constant is a separate open obligation; this claim provides no bound for it.
