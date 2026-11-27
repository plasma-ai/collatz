---
name: theory/spine_potential/L10880_inherited_image_local_induction
desc: "Reachable integer images refute one-, two-, four- and eight-extension local superharmonicity for the proposed likelihood."
tags: []
sources: []
id: L10880
statement: |
  For a reachable first-word image state (o,b), let F(o,b)=q(3^o+b),
  where ell(y)=max(1,floor(log_2 y)), o_ell(y)(y) is its actual odd
  count, and q(y)=(3/2)^o_ell(y)(y)/(5/4)^ell(y). From (o,b), take the
  two transitions (o+epsilon,T(b+t3^o)), t=0,1,
  epsilon=(b+t3^o) mod 2, with probability
  1/3 when epsilon=0 and 2/3 when epsilon=1; let Q act on functions
  by this expectation. There exists L in {1,2,4,8} such that
  Q^L F<=F at every reachable state.
status: refuted
tier: 0
depends_on: []
created: 2026-10-29T04:27:30Z
updated: 2026-10-29T04:27:30Z
---

# theory/spine_potential/L10880_inherited_image_local_induction

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L10880_inherited_image_local_induction/_refutation|_refutation]]: Author argument for L10880 at its stated scope.

***

**Standing.** Refuted, author tier 0. No independent review or formal verification is claimed.

The complete argument is in [_refutation.md](_refutation.md).

**Significance.** [[research/spine_potential/late_source_green/source_paid_returns/_index|The source-paid return sketch locates this result, its controls and its remaining gap]].

**How to verify.** Read the argument and [[research/spine_potential/late_source_green/source_paid_returns/evidence/_index|the exact scope of the portable evidence]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/source_paid_returns/evidence/main.py
```

Finite diagnostics do not prove uniform suppliers or confer independent standing.

## Roadmap

The stated claim is resolved at author standing. The aggregate supplier in [[theory/spine_potential/L10872_fixed_source_return_power_bound/_index|L10872]] remains open.
