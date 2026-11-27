---
name: theory/g0_cycles/L12551_charged_pair_mean_transport
desc: "The charged two-class four-phase carry is an actual iterate of an integer pair mean."
tags: []
sources: []
id: L12551
statement: |
  Let four distinct positive odd phases of an integer 3x+c source,
  gcd(c,6)=1, have signs (+,+,-,-), signed value zero and a common
  length-t literal exponent context. Suppose the next exponents are a
  on the positive pair and b on the negative pair, with a<b. The two
  pair means agree through the common context and form a positive odd
  literal trajectory Z_0,...,Z_t. At the split let Y_a,Y_b be the two
  successor means; then 2^a Y_a=3Z_t+c=2^b Y_b. The nonzero binary
  carries are Y_a,Y_a/2,...,2Y_b, up to a common sign. Each has the same
  fully 2,3-stripped value, exactly S_c(Z_t). No recurrence or membership
  in the original source basin is asserted. This statement concerns only
  the two-class split with signed counts +2 and -2.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T20:48:16Z
updated: 2026-10-29T20:48:16Z
---

# theory/g0_cycles/L12551_charged_pair_mean_transport

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L12551_charged_pair_mean_transport/_proof|_proof]]: Complete author argument and qualifications for L12551.

***

**Standing.** Author-recorded, tier 0. The retained argument and exact computations have not received independent review.

The [_proof.md](_proof.md) gives the complete argument at the stated scope.



The [[research/g0_cycles/source_context_carries/_index|context-carry sketch]] explains the use of this auxiliary result and the remaining ordinary selection gap.

**How to verify.** Read the proof and run the full exact evidence:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/source_context_carries/evidence/main.py
```

## Roadmap

This result supplies its stated auxiliary conclusion. Useful ordinary carry selection and L526 remain open.
