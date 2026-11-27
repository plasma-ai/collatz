---
name: theory/spine_potential/L10877_expanding_periodic_word_exclusion
desc: "A repeated expanding parity word forces an exact denominator divisibility bound and cannot persist for one positive integer."
tags: []
sources: []
id: L10877
statement: |
  Let U be a nonempty shortcut Collatz parity word with affine map
  x -> (P x+C)/Q, P=3^o, Q=2^length(U), and P>Q. If one positive
  integer z realizes n consecutive copies of U, then
  Q^n divides (P-Q)z+C and Q^n<=(P-Q)z+C. Consequently no positive
  integer realizes U forever, or an ultimately periodic concatenation
  of expanding blocks forever. This applies to ultimately periodic
  schedules over each of the block pairs {1101110,1110110}, {110,101},
  and {11110111000,11110110100}.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T04:27:30Z
updated: 2026-10-29T04:27:30Z
---

# theory/spine_potential/L10877_expanding_periodic_word_exclusion

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L10877_expanding_periodic_word_exclusion/_proof|_proof]]: Author argument for L10877 at its stated scope.

***

**Standing.** Proved, author tier 0. No independent review or formal verification is claimed.

The complete argument is in [_proof.md](_proof.md).

**Significance.** [[research/spine_potential/late_source_green/source_paid_returns/_index|The source-paid return sketch locates this result, its controls and its remaining gap]].

**How to verify.** Read the argument and [[research/spine_potential/late_source_green/source_paid_returns/evidence/_index|the exact scope of the portable evidence]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/source_paid_returns/evidence/main.py
```

Finite diagnostics do not prove uniform suppliers or confer independent standing.

## Roadmap

The stated claim is resolved at author standing. The aggregate supplier in [[theory/spine_potential/L10872_fixed_source_return_power_bound/_index|L10872]] remains open.
