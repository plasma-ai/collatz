---
name: theory/g1_tower/L3742_zero_row_schur
desc: Exact elimination of the whole positive spatial zero row gives a full normalized Schur reduction and rigorously enclosed complete-return corrections.
tags: []
sources: []
id: L3742
statement: |
  Let N>=1 and F_N=sum_(t<N)s^t u^x_t with integer x_t, W_N=1+|F_N|^2,
  E_N(h)=integral |h|^2 W_N and M_N=integral log W_N. All measures
  are normalized Haar. Let P_0 select time zero and strictly positive
  spatial frequencies, and P_+ all positive-time Laurent rows H_+.
  Let A_N multiply by W_N, lambda_N=N+1, b_N=P_+ W_N,
  R_N=P_0 A_N|H_+, and S_N=P_+ A_N|H_+-R_N*R_N/lambda_N.
  For every finite polynomial h supported on the constant and these
  two cones with constant coefficient h_(0,0)=1, Z=P_0(A_N h) gives
  E_N(h-Z/lambda_N)=E_N(h)-||Z||^2/lambda_N and P_0 A_N(h-Z/lambda_N)=0.
  The correction retains the required nonnegative logarithmic time-zero
  normalization. S_N>=I, R_N annihilates time rows t>=N, and the
  infimum in this full-cone polynomial class is
  exp(M_N)=lambda_N-<b_N,S_N^(-1)b_N>.
  This is not an equality with the bidisk polynomial minimum or the
  minimum with the entire time-zero row fixed. At source 3, cut three,
  the displayed polynomial has complete energy 714/209<24/7, the
  latter being the same three-direction minimum with zero row fixed.
  At source 65535, transport of the retained cut-23 polynomial to cut
  26 and fitting the complete 48120-direction gradient support gives
  a finite-space minimum in
  [19669813082909600471/10^18,19669813082912837633/10^18],
  above its old energy 23796585862173137/1250000000000000.
  The class restriction and this finite failure leave larger supports
  and a cumulative H1 source estimate open.
status: proved
tier: 0
depends_on: [L3740]
created: 2026-10-28T07:45:00Z
updated: 2026-10-28T08:09:37Z
---

# theory/g1_tower/L3742_zero_row_schur

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3742_zero_row_schur/_proof|_proof]]: Full-cone Jensen, an exact spatial row elimination and finite residual enclosures retain every return and terminal coefficient while isolating the open cumulative inverse estimate.

[[theory/g1_tower/L3742_zero_row_schur/evidence/_index|evidence/]]: Fixed rational full-support and zero-row certificates checked by complete integer convolution and an exact residual enclosure.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) establishes
the full normalization and operator identities. The
[evidence](evidence/_index.md) replays fixed rational coefficients and
encloses the specified finite minimum; it does not confer independent
standing or prove a bound at cofinal H1 cuts.

**Dependency roles.**
[[theory/g1_tower/L3740_mixed_conditional_grams/_index|L3740 supplies the conditional reference and the inherited deep-return polynomial whose next complete return is tested]].
The Schur identities themselves apply to any finite integer graph.

**Roadmap.** The
[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/coset_transport|source-conditioned cumulative construction]]
must obtain <b_N,S_N^(-1)b_N>>=N+1-C(n) at cofinal complete
returns. No such estimate is proved; eliminating the zero row removes
a normalization restriction, not the original mass cost.
