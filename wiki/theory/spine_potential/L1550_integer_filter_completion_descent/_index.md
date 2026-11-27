---
name: theory/spine_potential/L1550_integer_filter_completion_descent
desc: An admissible contracting integer macro filter decreases the original positive source and may change its orbit component.
tags: []
sources: []
id: L1550
statement: |
  Suppose one positive divergent shortcut orbit has anchors
  x_(7t)=36v_t-5 with integer v_t and
  128v_(t+1)=243v_t-9+epsilon_t, epsilon_t in {0,1}.
  Let F be an integer polynomial with F(1)=1, F(S)epsilon binary at
  every index, and 0<F(243/128)<1. Then z=36F(S)v_0-5 is a
  positive integer less than x_0, its actual orbit diverges in the
  same macro grammar, and L(z)=F(243/128)L(x_0).
  For any two divergent positive sources with a common future their
  completion ratio lies in 2^Z*3^Z. Thus the polynomial
  F=-1-X^2+X^4+X^5+X^6+X^7-X^8, when admissible on the actual tape,
  has factor 804341908383071/2^56 and yields a different orbit component.
  No actual-source coverage or arbitrary late-entry payment is asserted.
status: proved
tier: 0
depends_on: [L6000]
created: 2026-10-26T16:17:00Z
updated: 2026-10-26T16:27:29Z
---

# theory/spine_potential/L1550_integer_filter_completion_descent

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L1550_integer_filter_completion_descent/_proof|_proof]]: Complete author argument with exact integer guards and stated scope.

***

The all-index binary output condition is a hypothesis on one actual
integer orbit. A finite prefix certificate or a formally admissible tape
does not supply that hypothesis for a prescribed divergent source.

**Standing.** Author-recorded, tier 0. The exact statement has a complete
author argument in [_proof.md](_proof.md); no independent review or Lean
verification is asserted. Its qualifications apply to every use.

**How to verify.** Read the stated proof and run the finite checks described
in the [[research/spine_potential/adjacent_pair_trace/arithmetic_correction/profile_descent/_index|profile-descent research page]]. From the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/adjacent_pair_trace/arithmetic_correction/profile_descent/evidence/main.py
```

The finite program is evidence for the specified finite classifications and
witnesses. General parameter assertions rest on the written arguments.

## Roadmap

The stated result is established at author standing. The research page names
the actual-source selection and original-prefix obligations it leaves open.
