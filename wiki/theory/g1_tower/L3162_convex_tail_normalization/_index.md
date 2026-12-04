---
name: theory/g1_tower/L3162_convex_tail_normalization
desc: |
  Exact nonvanishing, primitive dyadic precision, and original-bank restart accounting for convex sampled reset tails.
tags: []
sources: []
id: L3162
statement: |
  Let d_j,g_j be positive integers, A_j=2^g_j-1, S_0=T_0=E_0=0,
  S_(j+1)=S_j+d_j, T_(j+1)=T_j+g_j+d_(j+1), and
  E_(j+1)=3^d_j E_j+A_j 2^T_j. Set u_j=E_j/3^S_j and
  rho=-sum_(j>=0) A_j 2^T_j/3^S_(j+1) in Q_2. Choose increasing
  nonnegative indices t_l such that W_l=T_(t_l) has strictly increasing
  successive differences. For n>=2, H_n(X)=det(X+u_(t_(i+j)))_(i,j<n)
  is affine a_n X+b_n, with v2(H_n(rho))=n W_(n-1) and
  v2(a_n)=v2(b_n)=(n-1)W_(n-2). After clearing odd denominators and
  full coefficient-gcd division, P_n=A_n X+B_n has both coefficients odd
  and exact valuation V_n=n W_(n-1)-(n-1)W_(n-2) at rho. A positive
  integer M realizing the entire reset tape equals rho in Q_2 and obeys
  2^V_n <= M (|A_n|+|B_n|). Such convex samples always exist.
  If g_j=1 for every j>=0, t_0=0, and J_l=S_(t_l) is also strictly
  convex, the minimal denominator is 3^D, D=sum_(i<n) J_(2i), the
  primitive slope is a 3-adic unit and the primitive intercept is
  divisible by 3. On such a tape, restart at a reset s>=1 with local
  samples starting at s whose local clocks W and J are strictly
  convex, and let A X+B be the local P_n, with exact valuation
  V_local. Then the original-bank pullback A 3^S_s X+(A E_s+B 2^T_s)
  is primitive, has valuation T_s+V_local at the compatible original
  bank, and has coefficient 1-norm at least 3^S_s |A|.
status: proved
tier: 0
lean: Collatz.L3162.claim
depends_on: []
created: 2026-10-26T08:39:05Z
updated: 2026-12-04T04:00:22Z
---

# theory/g1_tower/L3162_convex_tail_normalization

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3162_convex_tail_normalization/_proof|_proof]]: Exact nonvanishing, primitive dyadic precision, and original-bank restart accounting for convex sampled reset tails.

***

**Standing.** Author-recorded, tier 0. The [complete argument](_proof.md)
is not independently reviewed. The declaration named in the `lean:` field,
`Collatz.L3162.claim`, exists in the Lean corpus and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide). No
`Fidelity.lean` pins and no independent whole-statement fidelity audit of that
declaration are retained, so the tier stays as recorded. The finite exact
checks exercise the formulas and their controls; no asymptotic conclusion is
inferred from a finite table.

**Integrality and scope.** The reset identity is
`2^(g_j+d_(j+1)) m_(j+1)=3^d_j m_j+(2^g_j-1)`.
Only a single positive integer realizing the whole tape permits evaluation
at M=rho. Finite realizers and the real sum of the same rational terms
supply no such premise. This construction uses no periodicity or H1
assumption; its primitive height is not bounded by the proposition.

The [[research/spine_potential/g1_tower_kill_l527/normalized_tail/controls|control maps and restart tests]]
explain why exact nonvanishing does not exclude known cycles.

**How to verify.** Read the proof and run the common
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/evidence/_index|exact evidence for the normalized-tail constructions]]
from the repository root as documented there. It includes both positive and
negative controls and retains the same original bank throughout.

## Roadmap

The stated proposition is closed at author standing. The
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/_index|whole-target sketch]] keeps primitive-content growth,
cofinal selection, and arbitrary-H1 coverage separate from this proposition.
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/reported_determinants_ramps_free_tapes|A page of reports on the chain determinant has a windowed form of this evaluation, which reads L hops beyond each anchor and needs no convexity]];
it is a report there, not derived, and no outside reader has read it.
