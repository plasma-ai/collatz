---
name: theory/g1_tower/L3865_pd_chain_clock_budget
desc: Exact telescoping of anchor depths sharpens the phase price compatible with the local H1 luck margin.
tags: []
sources: []
id: L3865
statement: |
  Put alpha=log2(3), delta=1-3alpha/5. Suppose consecutive late
  present-dominated anchors on one positive shortcut-T orbit satisfying H1 have
  depths d_i, odd banks u_i, stretches of length G_i with o_i odd
  letters, and complete rows 2^k_i u_(i+1)=3^D_i u_i+A_i,
  where k_i=G_i+d_(i+1), D_i=d_i+o_i. Then
  lambda_i=k_i-log2(A_i)>delta*k_i and 0<A_i<2^k_i.
  For n rows and E_n=sum_(i<n)(G_i-o_i),
  sum D_i=sum k_i+d_0-d_n-E_n. Thus, for 0<c<delta and
  0<epsilon<c/alpha, the priced weights
  w_i=lambda_i-(delta-c)k_i-epsilon*alpha*D_i satisfy
  sum w_i>(c-epsilon*alpha)sum k_i-epsilon*alpha*d_0
          +epsilon*alpha*d_n+epsilon*alpha*E_n.
  On an H1 tail these partial sums tend to infinity and every fixed
  lower clock cutoff eventually holds. A finite arithmetic
  super-solution for the same recognized rows and parameters
  would therefore exclude H1. Such a super-solution is not asserted.
status: proved
tier: 0
depends_on: [L1453]
created: 2026-10-28T02:10:00Z
updated: 2026-10-28T02:14:50Z
---

# theory/g1_tower/L3865_pd_chain_clock_budget

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3865_pd_chain_clock_budget/_proof|_proof]]: The complete stretch toll, pd geometry and a telescoping depth sum give the cheap-price forcing inequality.

[[theory/g1_tower/L3865_pd_chain_clock_budget/evidence/_index|evidence/]]: Exact original-row and phase-telescope checks on deep and CRT fixtures and three source charts.

***

**Standing.** Author-recorded conditional forcing argument, tier 0. The
super-solution required for an exclusion of L527 is open.

[[theory/g1_tower/L1453_pd_exit_mass_uniformity/_index|L1453 supplies only
the late-pd geometric inequality 3d_(i+1)>2G_i used here]]. The affine
identity and its positive toll bound are derived from the actual letters in
[_proof.md](_proof.md). No uniform arithmetic constant is imported.

The result replaces an avoidable factor two in the aggregate phase estimate
by an exact telescope. It does not make a chosen price adequate or a
supremum finite. The
[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/moving_bank|moving-bank analysis]] explains the precise
cheap-price range, fixed-length qualification and actual carry constraints.

**How to verify.** Run
`uv run --no-sync python wiki/theory/g1_tower/L3865_pd_chain_clock_budget/evidence/main.py` from the repository root.
It reconstructs the retained deep and CRT fixtures and source-chart controls,
checks the exact telescope and verifies the numerical luck margin by integer
powers. The infinite forcing implication is the written argument.

## Roadmap

The local margin and clock budget are complete at author standing. Finite
capacity at those same parameters, or another fully paid actual-chain
consumer, remains the open sufficient input.
