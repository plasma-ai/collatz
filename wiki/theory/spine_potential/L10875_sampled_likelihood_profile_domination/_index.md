---
name: theory/spine_potential/L10875_sampled_likelihood_profile_domination
desc: "A moving positive-integer family defeats every polynomial valuation profile under the sampled likelihood transfer."
tags: []
sources: []
id: L10875
statement: |
  Let T be the positive shortcut Collatz map. Fix any beta>0 and any real a.
  Put u(x)=2^(a v_3(x+1))/(x+1)^beta,
  ell(x)=max(1,floor(log_2 x)), R(x)=T^ell(x)(x),
  q(x)=(3/2)^o_ell(x)(x)/(5/4)^ell(x), and
  (P_q u)(y)=sum_(x>=1:R(x)=y)u(x)q(x).
  There exists C<infinity such that (P_q u)(y)<=C u(y) for every y>=1.
status: refuted
tier: 0
depends_on: []
created: 2026-10-29T04:27:30Z
updated: 2026-10-29T04:27:30Z
---

# theory/spine_potential/L10875_sampled_likelihood_profile_domination

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L10875_sampled_likelihood_profile_domination/_refutation|_refutation]]: Author argument for L10875 at its stated scope.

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
