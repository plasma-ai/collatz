---
name: theory/g1_tower/L3740_mixed_conditional_grams
desc: The full conditional Gram gives normalized mixed corrections that cross the occupied-residue floor, with exact finite polynomial witnesses and charged cumulative mass.
tags: []
sources: []
id: L3740
statement: |
  Let q>=1 and N>=1 be integers, and F_N=sum_(t<N)s^t u^x_t be a finite positive integer graph,
  W_N=1+|F_N|^2, M_N=integral log W_N, V=P_q W_N,
  L=integral log V, and r the number of occupied residues modulo q.
  Then L>=log(1+r). Every q-invariant time-Hardy correction with
  integral log|h(0,u)|>=0 has complete energy at least exp(L).
  Let B be the canonical invariant time outer factor of V and C=W_N/V.
  For distinct positive-time Laurent monomials m_alpha, let
  Gamma_(alpha,beta)=integral C m_beta conjugate(m_alpha) and
  b_alpha=integral C conjugate(m_alpha). Gamma is positive definite.
  The correction exp(L/2)B^(-1)(1-sum (Gamma^(-1)b)_alpha m_alpha)
  has zero logarithmic normalization and complete energy exp(L)Xi,
  Xi=1-b*Gamma^(-1)b in (0,1]. Distinct monomials in the same
  spatial residue are orthogonal in Gamma. At source 3,N=5,q=4,
  the explicit rational Laurent polynomial in the proof has h(0,u)=1,
  time degree six, complete product through time ten, and energy
  169546140211/34359738368<987/200<5, whereas invariant energy is
  at least five. At this source M_N>=log((15+sqrt(221))/10) for
  N>=3, so the complete signed return M_5-M_2 is strictly positive.
  If the timed vectors (t,x_t) have no nontrivial equality of unordered
  three-term sums, the complete first-generation pair-difference Gram
  is (N-1)I+H*H and its normalized minimum is at least N/2+1 for N>=2.
  This condition holds at source 65535,N=23; a retained full mixed
  polynomial there has energy 23796585862173137/1250000000000000.
  These finite and declared-class statements do not prove a cofinal H1 bound.
status: proved
tier: 0
depends_on: [L3739]
created: 2026-10-28T05:41:08Z
updated: 2026-10-28T05:41:08Z
---

# theory/g1_tower/L3740_mixed_conditional_grams

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3740_mixed_conditional_grams/_proof|_proof]]: Vector Jensen gives the residue floor, while the full mixed Gram escapes it with a finite rational polynomial; causal rows and exact incidence Grams delimit local payment.

[[theory/g1_tower/L3740_mixed_conditional_grams/evidence/_index|evidence/]]: Fixed rational and quadratic-field witnesses check complete mixed norms, causal-row bounds and the full incidence Gram.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) establishes
the normalized full Gram, invariant-class lower bound, complete finite
correction, and restricted first-generation limitation. The
[evidence](evidence/_index.md) uses fixed exact coefficients, with no
floating solve in its verification path. It confers no independent tier.

**Dependency roles.**
[[theory/g1_tower/L3739_complete_coset_transport/_index|L3739 supplies the invariant outer reference, its normalization and the complete residue source transfer]].
All off-diagonal Gram entries below retain the original graph.

**Scope.** The source examples use the shortcut map T(x)=x/2 for even x
and T(x)=(3x+1)/2 for odd x. The invariant lower bound is a declared-class obstruction.
The mixed finite correction escapes that class; it is spatial Laurent,
analytic in time, and has its whole time-zero row one. Its full norm
directly bounds the original logarithmic mass, without a bidisk-origin
claim. Neither the finite gain nor the three-sum-free class is asserted
to hold at every cut of an infinite H1 orbit.

## Roadmap

The finite statements are proved at author standing. The
[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/coset_transport|remaining source-dependent Gram rate]]
must offset the full growing conditional reference at cofinal complete
returns of one ordinary source. No such rate is proved here.
