---
name: theory/g0_cycles/L940_adaptive_inverse_stopping_certificate/evidence
desc: |
  Complete actual inverse enumeration below the stated height,
  exact dyadic enclosures, full geometric boundary tails, and
  small boundary tests for the finite stopping certificate.
tags: []
sources: []
created: 2026-10-21T15:52:51Z
updated: 2026-10-21T15:52:51Z
---

# theory/g0_cycles/L940_adaptive_inverse_stopping_certificate/evidence

[[theory/g0_cycles/L940_adaptive_inverse_stopping_certificate/_index|..]]

[[theory/g0_cycles/L940_adaptive_inverse_stopping_certificate/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L940_adaptive_inverse_stopping_certificate/evidence/main.py
```

Default and quick modes agree. The helper `util/policy.py` visits
every reachable internal state below $86093441000$ from $86093441$,
killing $F=\{1,3,\ldots,199999\}$ and retaining the entire
geometric tail of larger children at each row. The fixed parameters
are $s=3/2$, $c=200001/200000$ and scale $2^{80}$.

The seven checks cover killed, empty and entirely external rows,
complete enumeration, sufficient depth, strict cost and the price
threshold. Every arithmetic decision uses integers or rational
numbers. A cycle or a cap exhaustion is an error. No source file,
cached success or outside input is used; no output file is written.
Expected runtime is under five seconds for the stated certificate.
The general implication uses the proof;
the all-integer certificate hypothesis is not tested or asserted.
