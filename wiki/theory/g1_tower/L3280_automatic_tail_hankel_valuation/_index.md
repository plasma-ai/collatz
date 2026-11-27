---
name: theory/g1_tower/L3280_automatic_tail_hankel_valuation
desc: |
  A one-bit perturbation of linear reset depths has only linear raw
  bank-Hankel valuation on explicit cofinal windows, despite formal H1.
tags: []
sources: []
id: L3280
statement: |
  Let t_j be the parity of the number of ones in the binary expansion of j,
  d_j=1+j+t_j, and g_j=1. Fix an odd integer A>=3 and eta in {1,-1}.
  Define S_0=T_0=E_0=0, S_(j+1)=S_j+d_j,
  T_(j+1)=T_j+1+d_(j+1), E_(j+1)=A^d_j E_j+eta 2^T_j,
  rho=-eta sum_(j>=0) 2^T_j/A^S_(j+1) in Z_2, and
  M_j(X)=(A^S_j X+E_j)/2^T_j. Write s=v2(A-1).
  If n is a positive power of two and a is a power of two satisfying
  a>=max(2n,s(n-1)), then
  v2(det(M_(a+i+j)(rho))_(0<=i,j<n))=s(n-1).
  In particular a=2n works for A=3 and A=5, giving n-1 and 2(n-1).
  For A=3 and eta=1, the formal shortcut orbit starting at 2rho-1
  realizes the stated resets and satisfies H1: every sufficiently late
  present-dominated time has depth tending to infinity. No positive
  integer realizer is asserted. The determinant is the raw bank-normalized
  determinant; no claim about its primitive integer coefficient norm,
  other sample windows, or exclusion of an integer orbit is made.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T10:39:00Z
updated: 2026-10-26T10:41:20Z
---

# theory/g1_tower/L3280_automatic_tail_hankel_valuation

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3280_automatic_tail_hankel_valuation/_proof|_proof]]: Binary block identities give an exact Hankel valuation, and the tail
expansion transfers it to the compatible reset bank without an integer premise.

[[theory/g1_tower/L3280_automatic_tail_hankel_valuation/evidence/_index|evidence/]]: Exact finite binary Hankel identities and same-bank tail valuations,
including multiplier and offset controls.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) derives the
infinite valuation law from two binary block determinant identities and
then proves formal H1 directly. No independent review or Lean proof is
recorded. The [finite checks](evidence/_index.md) construct the same bank
both from its prefix congruence and from its convergent tails.

The [[research/spine_potential/g1_tower_kill_l527/normalized_tail/_index|whole-target sketch requires an orbit-selected replacement for periodic determinants]].
The present example refutes a uniform positive cubic raw-valuation law
for all bank-Hankel windows on formal H1 tapes, even when their depths
differ from `1+j` by at most one. It does not refute existence of useful
selected windows on this tape, and it supplies no integer counterexample
to L527. Full coefficient content and archimedean height remain separate.

Both offset signs have the same determinant valuation. The multiplier
parameter retains its exact factor `v2(A-1)`. Thus this obstruction
does not exclude any cyclic bank or discard an admissible root.

## Roadmap

The stated raw valuation and formal-H1 assertions are closed at author
standing. Selecting useful samples on actual integer H1 orbits remains open.
