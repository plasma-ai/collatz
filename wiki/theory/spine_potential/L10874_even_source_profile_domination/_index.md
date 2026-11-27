---
name: theory/spine_potential/L10874_even_source_profile_domination
desc: "Moving all-odd originals refute every finite pointwise domination constant for the even-return source profile."
tags: []
sources: []
id: L10874
statement: |
  Let sigma(E)=(3/2)^((7/4)v_3(E+1))/(E+1)^(3/2) on positive even E,
  and (P f)(Y)=sum_(0<=l<=v_3(Y+1))(3^l/2^(l+1))^(1/4)
  *f(2^(l+1)(Y+1)/3^l-2). There exists C<infinity such that
  (P sigma)(Y)<=C sigma(Y) for every positive even Y.
status: refuted
tier: 0
depends_on: []
created: 2026-10-29T04:27:30Z
updated: 2026-10-29T04:27:30Z
---

# theory/spine_potential/L10874_even_source_profile_domination

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L10874_even_source_profile_domination/_refutation|_refutation]]: Author argument for L10874 at its stated scope.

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
