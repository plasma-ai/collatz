---
name: theory/g1_tower/L3755_joint_prices_and_signed_relations
desc: Joint conditional tilts retain an exact Jensen deficit; balanced product relations determine the first signed term, and independent-phase concentration has a sharp full-norm cost.
tags: []
sources: []
id: L3755
statement: |
  For a finite sequence of the complete shifted block updates of L3753,
  put g_i=log(K_i/W_(i-1)), gbar_i=integral g_i, E_0=integral S_0 W_0,
  ell=integral log S_0>=0 and dnu_0=S_0 W_0/E_0. For real constants
  theta_i the joint complete price is
  Psi_J=sum_i theta_i gbar_i+log E_nu0 exp(sum_i(1-theta_i)g_i).
  It is convex and equals M_J-M_0+D_J-D_0, where M_i=integral log W_i
  and D_i=log E_i-ell-M_i>=0. Thus its improvement over all theta_i=1
  is at most D_0. For G=B+eta P with N unit-coefficient time rows and
  the new block strictly later than the old rows, let G_free=B+z eta P
  with z independent, and Delta_k=integral|G|^(2k)-integral|G_free|^(2k).
  Then Delta_k are nonnegative integers, Delta_1=0, and a finite joint
  fibre order m forces Delta_k=0 for k<=m. For 0<lambda N^2<1, the signed
  mean is sum_(k>=1)(-1)^(k+1)lambda^k Delta_k/k. Its tail after a first
  nonzero degree d is at most (lambda N^2)^(d+1)/((d+1)(1-lambda N^2)).
  The complete source-27 return at time65 has Delta_2=0, Delta_3=288,
  and positive signed mean at lambda=10^(-13). This does not assert its
  sign at lambda=1. For an independent circle variable tau and analytic
  k with constant coefficient one and E=integral|k|^2, the normalized
  phase error Q/E, Q=integral|1-tau|^2|k|^2, is at least
  2(1-sqrt(1-1/E)), sharply attained by 1/(1-rho tau).
  The corresponding complete source-41 energies at cuts8,10 are
  (52/9)/(1-rho^2) and (68/9)/(1-rho^2). No cofinal H1 bound is asserted.
status: proved
tier: 0
depends_on: [L3752, L3753]
created: 2026-10-28T21:41:17Z
updated: 2026-12-09T08:08:24Z
---

# theory/g1_tower/L3755_joint_prices_and_signed_relations

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3755_joint_prices_and_signed_relations/_proof|_proof]]: Exact cumulative accounting, signed mixed moments, and the full price of concentrating one independent toll phase.

[[theory/g1_tower/L3755_joint_prices_and_signed_relations/evidence/_index|evidence/]]: Exact mixed-product, normalization, full-norm, rank and finite-source certificates for L3755--L3757; numerical Haar fits are a separate optional probe.

***

Author-recorded, tier zero. The [proof](_proof.md) preserves the exact
old density, normalization and both norms. The [exact evidence](evidence/_index.md)
recomputes the complete integer prefixes and rational certificates;
optional numerical fits have no certification role.

**Dependency roles.**
[[theory/g1_tower/L3752_shifted_character_consumer/_index|L3752 supplies the shifted graph and its bounded-mass consumer]].
[[theory/g1_tower/L3753_conditional_character_corrections/_index|L3753 supplies the joint-character conditional factor and normalized update]].
The weights here remain at the time-Hardy character scope; no additive
bidisk-polynomial realization is asserted.

The positive signed example refutes an all-scale local nonpositivity rule,
not the original H1 supplier. The
[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/multiplicative_returns/_index|complete source-conditioned sketch]]
still needs a cumulative signed estimate at a fixed positive graph scale.

## Verification

Read the full argument and run, from the repository root,
`uv run --no-sync python -O wiki/theory/g1_tower/L3755_joint_prices_and_signed_relations/evidence/main.py`.
No independent examination or target proof is claimed.

## Roadmap

The stated joint-tilt Jensen deficit, first signed term, and full-norm cost are closed at author standing (tier 0; no independent review or Lean formalization). Establishing a cumulative signed estimate at a fixed positive graph scale in [[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/multiplicative_returns/_index|the multiplicative-returns sketch]] remains open.
