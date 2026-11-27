---
name: theory/g0_cycles/L9050_two_anchor_long_run_descent
desc: "A nonbinary two-anchor identity lowers primitive rank on arbitrary mixtures of long one-runs and two-runs."
tags: []
sources: []
id: L9050
statement: |
  Put V=(2,1,1,3,1,2,2,1,1,2,2,1,3,1,1,4) and
  W=(1,1,2,1,1,1,1,1,1,1,1,2). For every cyclic concatenation
  w of blocks 1^r 2^n with r,n>=14, replace each block by
  1^(r-14) V 2^(n-14) W to obtain t. The presented odd length K
  and total exponent A are unchanged, and each block saves four
  exponents above one. In the convention T_w(x)=(3^K x+N(w))/2^A,
  with Delta=2^A-3^K, one has
  16384 N(t)=614269 N(w)+597885 Delta. If Delta>0 and
  g=gcd(N(w),Delta), then gcd(N(t),Delta)=g gcd(614269,Delta/g).
  On a primitive positive ordinary source, t is a nontrivial
  positive ordinary target of strictly smaller primitive rank
  (A-K,number of exponents above one). Consequently a globally
  least-rank nontrivial positive ordinary cycle cannot have all
  maximal one-runs and two-runs of length at least fourteen.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T08:26:05Z
updated: 2026-10-28T08:26:05Z
---

# theory/g0_cycles/L9050_two_anchor_long_run_descent

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L9050_two_anchor_long_run_descent/_proof|_proof]]: Exact core conjugacies, full numerator transport and primitive descent for independent long runs.

[[theory/g0_cycles/L9050_two_anchor_long_run_descent/evidence/_index|evidence/]]: Replay both core coefficients, composed full divisors, repetitions, primitive ranks and native controls.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives the
two affine core equalities, their composition for independent unbounded run
lengths, full-divisor transfer and primitive-rank comparison. No independent
review or Lean warrant is asserted.

This supplies a cofinal binary language in the
[[research/g0_cycles/recursive_denominator_targets/_index|same-total supplier sketch]].
It refutes the assertion that every closed chain anchored at the fixed
points of the one-step and two-step must have binary cores. The coefficients
have denominators supported on two and three; no divisor of every two-run
length is required. The [research account](../../../research/g0_cycles/recursive_denominator_targets/two_anchor_cores.md)
explains the construction and the remaining mixed-language obligation.

The conclusion concerns a globally least primitive rank. It does not exclude
every cycle in the displayed source language, since the target leaves that
language. Exact rational gcd equality requires the displayed extra factor to
be one. Ordinary closure transfers without that extra hypothesis.

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L9050_two_anchor_long_run_descent/evidence/main.py
```

## Roadmap

The stated substitution is complete at author standing. Arbitrary mixtures
with shorter runs and the general nonbinary ordinary supplier remain open.
