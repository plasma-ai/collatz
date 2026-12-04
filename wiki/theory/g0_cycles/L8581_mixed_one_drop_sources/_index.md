---
name: theory/g0_cycles/L8581_mixed_one_drop_sources
desc: "Literal mixed one-drop sources with a random closing exponent."
tags: []
sources: []
id: "L8581"
statement: "For sufficiently large upper convergents E/K to log_2(3), let ell in {1,2,3,4} satisfy ell=K mod 4, M=(K-ell)/4 and k0=E-6M-(ell-1). Independently choose each four-row block to be 1111 with probability 1/2 or each permutation of 1113 with probability 1/8; append ell-1 ones and k=k0+2 times the number of 1111 blocks. Every draw is a literal positive rational shortcut cycle of primitive period K and exponent sum E, with D=2^E-3^K prime to six. Its minimum height has a deterministic lower bound tending to infinity, maximum height is O(K), each width-W height band occupies at most 16W+128 nonclosing rows, k>=k0>=c0*K for an absolute c0>0, and the virtual identity and aligned norm separation of L8569 hold."
status: "proved"
tier: 0
depends_on: ["L8569"]
created: "2026-10-28T04:30:00Z"
updated: 2026-10-28T04:37:06Z
---

# theory/g0_cycles/L8581_mixed_one_drop_sources

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8581_mixed_one_drop_sources/_proof|_proof]]: Literal mixed one-drop sources with a random closing exponent.

***

For sufficiently large upper convergents E/K to log_2(3), let ell in {1,2,3,4} satisfy ell=K mod 4, M=(K-ell)/4 and k0=E-6M-(ell-1). Independently choose each four-row block to be 1111 with probability 1/2 or each permutation of 1113 with probability 1/8; append ell-1 ones and k=k0+2 times the number of 1111 blocks. Every draw is a literal positive rational shortcut cycle of primitive period K and exponent sum E, with D=2^E-3^K prime to six. Its minimum height has a deterministic lower bound tending to infinity, maximum height is O(K), each width-W height band occupies at most 16W+128 nonclosing rows, k>=k0>=c0*K for an absolute c0>0, and the virtual identity and aligned norm separation of L8569 hold.

[[theory/g0_cycles/L8581_mixed_one_drop_sources/_proof|The full author argument]] retains its hypotheses and exceptions. Standing: author-recorded, tier 0; no independent verification, full-supplier conclusion or integer-cycle exclusion is asserted.

## Roadmap

The stated argument is complete at author scope. [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/_index|The mixed-source sketch]] states the remaining full bounded-family, nonshared-gap and integral-return inputs.

[[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/evidence/_index|The exact finite replay]] tests algebra, literal sources and the retained witnesses; it does not certify asymptotic probability bounds. From the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/evidence/main.py
```

Dependency roles: [[theory/g0_cycles/L8569_one_drop_literal_sources/_index|L8569 supplies the literal numerator, virtual-orbit construction and one-drop height estimates]].
