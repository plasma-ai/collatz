---
name: theory/g2_divergence/L9407_direct_finite_depth_audit
title: "A direct finite audit certifies the full depth envelope"
desc: "Exact finite run scores and a terminal cube bound control the whole future without source parity agreement."
tags: []
sources: []
id: L9407
statement: |
  Let y_j=T^j(m) for one positive integer m under shortcut 3x+1,
  d(j)=v2(y_j+1), and D(t)=max_{j>=0}(3d(t+j)-2j).
  Let V>=0 be an integer and h>=0 an integer such that
  M_t(h)=max_{0<=j<=h}(3d(t+j)-2j)<=V and
  (y_(t+h)+1)^3<=2^(V+2h). Then D(t)<=V.
  The first h satisfying the terminal inequality always exists;
  at that h the condition M_t(h)<=V is equivalent to D(t)<=V.
  No even endpoint, second orbit, or common parity window is required.
  No cofinal recurrence of successful audits is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T19:08:25Z
updated: 2026-10-28T19:08:25Z
---

# A direct finite audit certifies the full depth envelope

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L9407_direct_finite_depth_audit/_proof|_proof]]: The terminal height bounds every later run score using the positive constant log2(32/27).

***

**Standing.** Author-recorded proof, tier 0. The [proof](_proof.md)
bounds the unseen tail by positive-three growth and $27<32$.

**Construction role.**
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/paid_returns|A fixed paid witness succeeds after its initial bit length and before original descent]].
The same page explains why one successful audit does not regenerate amplitude.

**How to verify.** Read the tail estimate and run the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/evidence/_index|exact evidence for the named paid witness and quinary failure control]].

## Roadmap

The finite consumer and stopping procedure are proved. Cofinal successful
audits on the same smaller output remain open.
