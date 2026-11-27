---
name: theory/spine_potential/L10871_return_power_bound_consumer
desc: "Subcritical polynomial growth of one fixed even-return source mass implies eventual periodicity of every positive integer."
tags: []
sources: []
id: L10871
statement: |
  Use S,b,B_g,sigma,P from L10870. For theta in {0,1/4}, let
  M_g(theta)=sum_(E>=2, even)sigma(E)B_g(E)(S^g(E)+1)^theta.
  If there exist C<infinity and 0<=eta<theta+1/8 such that
  M_g(theta)<=C(1+g)^eta for every integer g>=0, then every positive
  integer shortcut Collatz orbit is eventually periodic (L529).
  For theta=1/4 the same hypothesis bounds the number of actual even
  returns before the first repeated even state by
  O((z+1)^(2/(3/8-eta))) for each positive original z, with a constant
  independent of z. The hypothesis itself is not asserted.
status: proved
tier: 0
depends_on: [L10870]
created: 2026-10-29T04:27:30Z
updated: 2026-10-29T04:27:30Z
---

# theory/spine_potential/L10871_return_power_bound_consumer

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L10871_return_power_bound_consumer/_proof|_proof]]: Author argument for L10871 at its stated scope.

***

**Standing.** Proved, author tier 0. No independent review or formal verification is claimed.

The complete argument is in [_proof.md](_proof.md).

**Dependency roles.** [[theory/spine_potential/L10870_even_return_source_identity/_index|L10870 supplies the actual even-return identity and complete original-price payment]].

**Significance.** [[research/spine_potential/late_source_green/source_paid_returns/_index|The source-paid return sketch locates this result, its controls and its remaining gap]].

**How to verify.** Read the argument and [[research/spine_potential/late_source_green/source_paid_returns/evidence/_index|the exact scope of the portable evidence]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/source_paid_returns/evidence/main.py
```

Finite diagnostics do not prove uniform suppliers or confer independent standing.

## Roadmap

The stated claim is resolved at author standing. The aggregate supplier in [[theory/spine_potential/L10872_fixed_source_return_power_bound/_index|L10872]] remains open.
