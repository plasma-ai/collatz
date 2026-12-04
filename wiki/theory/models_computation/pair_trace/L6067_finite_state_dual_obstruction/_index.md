---
name: theory/models_computation/pair_trace/L6067_finite_state_dual_obstruction
desc: "A strict sub-power dual certificate cannot identify integers by fixed logarithmic bins and ternary moduli smaller than their height."
tags: []
sources: []
id: L6067
statement: |
  For p=3 define K_s g(x)=2^(-s)g(2x)+(3/2)^s 1_(x=2 mod 3)g((2x-1)/3).
  Fix b>1, s>0, 0<=a<s and ternary moduli Q_j=3^k_j, k_j>=0, with
  liminf_{j->infinity} Q_j/b^j=0. There do not exist nonnegative g,
  strictly positive h and a function H such that g>=h+K_s g at all
  positive integers and g(x)=x^a H(x mod Q_j,j), j=floor(log_b x).
  The same conclusion holds if H also records any fixed finite list
  of defined valuations v_3(u_i x+v_i), with integral u_i,v_i not both zero.
  In particular the obstruction applies to every fixed ternary modulus.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T08:11:19Z
---

# theory/models_computation/pair_trace/L6067_finite_state_dual_obstruction

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6067_finite_state_dual_obstruction/_proof|_proof]]: Full-conductor expanding heads obstruct fixed or sub-height arithmetic cells.

[[theory/models_computation/pair_trace/L6067_finite_state_dual_obstruction/evidence/_index|evidence/]]: Exact executable checks and scope for L6067.

***

The argument retains the full incoming conductor while finding two
distinct positive integers that the proposed certificate identifies.
It does not exhibit an expanding positive cycle or refute the existence
of unrestricted certificates.

## Verification

Author-recorded, tier 0. Read [_proof.md](_proof.md). From the repository
root run `uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6067_finite_state_dual_obstruction/evidence/main.py`.
The finite certificates check the displayed witnesses; the general
obstruction follows from the written congruence argument.

## Roadmap

The stated ansatz is excluded. [[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/center_bridge_supply/source_entry/arithmetic_selection/green_boundary|The operator sketch]] retains exact-integer finite systems and their unpaid uniform boundary.
