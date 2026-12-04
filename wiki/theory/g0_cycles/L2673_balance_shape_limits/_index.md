---
name: theory/g0_cycles/L2673_balance_shape_limits
desc: "Strict prefix width below one implies mechanical shape, while small-slack balance and large-spread one-core implications fail for rational cycles."
tags: []
sources: []
id: L2673
statement: |
  Let a positive unit-forcing rational 3x+1 cycle have positive exponent
  word e, length K, total A, prefix sums S_i, minimum m and maximum M.
  The range of H_i=S_i-iA/K is at most
  B=log2(M/m)+K/(3m ln2). If its exact range is strictly below one,
  S_i=floor(iA/K+theta) for theta=max H_i. The bound B<11/10 does
  not imply closeness within one letter or one transposition to a
  same-length, same-total mechanical word: at K=306,A=485, increase
  floor(485i/306) by one at i=29,82,123,147,188,229,253,294 and
  take successive differences. This primitive positive rational cycle
  has m>3, B<11/10 and minimum Hamming distance 14 from all mechanical
  words in its cell. Also, for every n>=1, the positive rational word
  (12)^n 2^t, with t the least nonnegative integer satisfying
  2^(3n+2t)>3^(2n+t), has no adjacent ones and spread greater than
  (9/8)^n. These counterexamples do not assert an ordinary integer cycle.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T11:33:09Z
---

# theory/g0_cycles/L2673_balance_shape_limits

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2673_balance_shape_limits/_proof|_proof]]: Exact prefix-width identity, the rational small-slack counterexample, and unbounded spread without adjacent ones.

***

**Standing.** Author-recorded proof and exact rational counterexample,
tier 0. No independent verification or Lean warrant is claimed. See
[_proof.md](_proof.md).

Mechanical words here have the actual slope A/K: their prefixes are
floor(iA/K+theta), normalized at i=0. Hamming distance counts unequal
exponent positions, with every intercept tested. A single transposition
can change at most two positions.

The [[research/g0_cycles/trace_integrality/segment_filters/balance_limits|balance-route assessment]]
keeps the remaining arithmetic target-construction gap and the actual
minus and five-map controls. The [[research/g0_cycles/trace_integrality/segment_filters/evidence/_index|evidence contract]]
states the exact finite domains and separates logarithmic diagnostics
from rational inequalities proving the counterexample.

```sh
uv run --no-sync python -O wiki/research/g0_cycles/trace_integrality/segment_filters/evidence/main.py
```

## Roadmap

The stated geometric results are complete at author standing. An
ordinary-source arithmetic hypothesis could be stronger; no such
shape-to-admitted-target theorem is established here.
