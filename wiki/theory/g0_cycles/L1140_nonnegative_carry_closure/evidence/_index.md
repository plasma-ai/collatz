---
name: theory/g0_cycles/L1140_nonnegative_carry_closure/evidence
desc: "The L1140 entry point reruns every small-word carry check and the required rational, sign and multiplier controls."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T15:33:02Z
---

# theory/g0_cycles/L1140_nonnegative_carry_closure/evidence

[[theory/g0_cycles/L1140_nonnegative_carry_closure/_index|..]]

[[theory/g0_cycles/L1140_nonnegative_carry_closure/evidence/main.py|main.py]]: ...

***

`main.py` executes the `carries` section of the
[[research/g0_cycles/integer_root_arithmetic/evidence/_index|shared checker]],
whose exact finite coverage and limitations are stated there. Default and
`--quick` are identical. The universal lemma is supported by its proof;
these finite checks do not replace it or confer independent standing.
