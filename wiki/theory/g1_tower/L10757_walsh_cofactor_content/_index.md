---
name: theory/g1_tower/L10757_walsh_cofactor_content
desc: Exact Walsh-core Smith divisors give small primitive cofactors; one symbol destroys the large guaranteed dyadic divisor.
tags: []
sources: []
id: L10757
statement: |
  Let q=2^r, r>=1, N=q-1, alpha generate F_q^*, epsilon_j=(-1)^Tr(alpha^j),
  and C_ij=epsilon_(i-j mod N). The complete Smith entries of C are
  2^j with multiplicity binom(r,j), 0<=j<r. If E_r(s) is the sum
  of the smallest s exponents in that list, the positive gcd of all
  s-square minors is delta_s=2^E_r(s). Every such minor divided by
  delta_s has magnitude at most 2^(rs/2-E_r(s))<=2^(q sqrt(r)/4).
  For G(z)=sum_(j<N)epsilon_j z^j, 1<=T<=N and 0<=n<T, integer
  pairs spanning the rational solution space QG-R=0 mod z^T,
  deg Q<=n, deg R<n, can be chosen with coefficient 1-norm at most
  (n+1)^2*2^(q sqrt(r)/4). Full primitive division preserves this bound.
  If one epsilon_j is flipped, the gcd delta'_s of all s-square
  minors of the new circulant has exact two-valuation s-1 whenever
  1<=s<=N-r-1. If j is nonzero modulo N, this holds for every
  1<=s<=N: its two-primary Smith entries are 1,2,...,2.
  No assertion about its odd part or an optimal
  primitive Padé height after the flip is made.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T21:55:00Z
updated: 2026-10-28T22:24:20Z
---

# theory/g1_tower/L10757_walsh_cofactor_content

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10757_walsh_cofactor_content/_proof|_proof]]: Walsh Smith invariants cancel large raw cofactors, while a symbol flip removes most guaranteed dyadic content.

[[theory/g1_tower/L10757_walsh_cofactor_content/evidence/_index|evidence/]]: Exact field, Smith-divisor and complete primitive-cofactor checks including a one-symbol perturbation.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) derives
the complete Smith form, the primitive cofactor bound and the exact
two-primary limitation under a symbol flip. It does not assert an
arbitrary-H1 supplier or a solution of L527.

**Context.**
[[theory/g1_tower/L10755_stage_pade_cofactor_bound/_index|The finite-field source is the raw spectral control for the stage-cofactor route]].
Its raw spectral sum is of order N log N. The complete Smith divisor
nevertheless gives a primitive coefficient bound exp(O(N sqrt(log N))).
The arithmetic proof here is self-contained and does not require a
rank or normality hypothesis on a selected Padé submatrix.

The result concerns polynomial coefficient content before clock
specialization. Endpoint content, the specialized affine-form gcd,
nonzero value on one bank and full-prefix height payment are separate.
The sign and multiplier controls preserve this coefficient calculation.

**How to verify.** Read the proof and run
`uv run --no-sync python wiki/theory/g1_tower/L10757_walsh_cofactor_content/evidence/main.py`
from the repository root. Finite author checks do not constitute an
independent verification record.

## Roadmap

The exact structured-family content estimate is closed at author
standing. The one-symbol result explains why its large guaranteed
dyadic divisor cannot simply be carried to arbitrary binary stages.
Odd content and alternative primitive approximants after perturbation
remain open. The [[research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/source_shadows|whole-source sketch still requires useful approximants selected on one actual H1 bank]].
