---
name: theory/g0_cycles/L12545_native_quotient_graph_obstruction
desc: "A complete primitive native source has acyclic quotient and ternary-ladder prefix graphs."
tags: []
sources: []
id: L12545
statement: |
  For the explicit binary exponent word in the source_normalization evidence
  asset quotient_graph_witness.json, let K=306, A=485, D=2^A-3^K and
  c=D. Exact reconstruction gives a primitive positive integer S_c-cycle,
  where S_c(x)=(3x+c)/2^v2(3x+c), of rank (A-K,number of high letters)
  =(179,179), with minimum greater than 33c and A/K<8/5. The minimum
  odd part of every difference of two distinct shortcut phases exceeds c.
  Cut before each exponent one, let t_j count its following twos, and set
  u_j=(x_j-c)/(2*3^t_(j-1)). All u_j exceed 5c. The graph on the 127
  u_j, and the graph on all 306 distinct odd parts of x_i-c, join z to w
  when a nonempty literal S_c-prefix from z stays above c and ends within
  strict distance 2c of w. These complete graphs are acyclic, with 336
  and 1223 edges respectively. Every seed exits strictly below c before
  any rank or period cutoff. Nevertheless |u_32-u_34|/24 is a paid positive
  odd integer strictly below c. This is a native c>1 obstruction and
  repair, not an ordinary-cycle counterexample.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T17:32:49Z
updated: 2026-10-29T17:32:49Z
---

# theory/g0_cycles/L12545_native_quotient_graph_obstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L12545_native_quotient_graph_obstruction/_proof|_proof]]: Proof and exact scope of L12545.

***

**Standing.** Author-recorded proof, tier 0; no independent examination or standing promotion is claimed.

The [_proof.md](_proof.md) contains the argument and exact scope. The [[research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/joint_selection/source_normalization/_index|source-normalization argument]] places it in the complete ordinary-cycle sketch.

**How to verify.** Read the proof and run the full exact replay:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/joint_selection/source_normalization/evidence/main.py
```

## Roadmap

The finite obstruction is complete at author standing. Ordinary source-conditioned selection remains open.
