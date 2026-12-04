---
name: theory/models_computation/pair_trace/L6031_center_bridge_height_bound
desc: "An exact cycle-center bridge has a literal source-height length bound, even with excess odd count."
tags: []
sources: []
id: L6031
statement: |
  Let T be the shortcut 3x+1 map and F_w its chronological affine word map.
  Let negative integers c_i be fixed by nonempty words u_i of lengths l_i
  and odd counts p_i, and suppose F_X(c_1)=F_Y(c_2). If a positive integer
  x follows u_1^k X, k,k' are nonnegative integers, and
  E_3=p_1 k+#1X-p_2 k'-#1Y, E_2=l_2 k'+|Y|-l_1 k-|X|,
  then m=c_2+3^E_3 2^E_2(x-c_1) is integral exactly when
  E_2+v_2(x-c_1)>=0 and E_3+v_3(x-c_1)>=0. When integral it is
  positive, literally follows u_2^k'Y to the same endpoint and has local
  clock K=3^(-E_3)2^(-E_2). Writing M=l_2 k'+|Y|, one has
  M<=|X|+v_2(m-c_2). If x=T^s(n), that endpoint is x_t,
  A_t=3^O_t/2^t, and this donor is a strict global gain on an orbit of
  finite completion L, then M<=|X|+log_2(L+|c_2|). In particular,
  |X|<=D and |c_2|<=C imply A_t<(3/2)^D (L+C)^(log_2(3/2)).
status: proved
tier: 0
depends_on: []
created: 2026-10-27T09:28:00Z
updated: 2026-12-04T02:12:50Z
---

# theory/models_computation/pair_trace/L6031_center_bridge_height_bound

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6031_center_bridge_height_bound/_proof|_proof]]: An exact cycle-center bridge has a literal source-height length bound, even with excess odd count.

[[theory/models_computation/pair_trace/L6031_center_bridge_height_bound/evidence/_index|evidence/]]: Exact checks and scope for L6031.

***

The [proof](_proof.md) establishes the stated scope. All arguments and
computational reductions are author-recorded, tier 0; no independent review
or Lean proof is asserted.

**Research role.** [[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/center_bridge_supply/_index|The source-conditioned construction]]
uses this result as a local construction or scoped obstruction. It supplies
no all-source coverage theorem.

## Roadmap

The exact bridge and bound are closed at author standing. The open selection problem must allow growing tails or rational effective centers; this bound does not rule out their coverage.

## Verification

The [evidence](evidence/_index.md) names the shared executable and its
coverage. Universal statements use the written proof, not extrapolation
from the finite checks.
