---
name: theory/g1_tower/L578_clearance_financing_cap/evidence/verify/README
title: L578 independent attack harness
desc: |
  Run sheet for the independent L578 attack harness: the exact rerun
  command, structural disjointness from the frozen author evidence
  (anchor-to-anchor batch map, window values from 3^t 2^(d-t) m - 1,
  direct all-later-anchor clearances), the per-leg mutation failing
  inputs, and the realized O = 0 positive-clearance boundary window.
tags: []
sources: []
created: 2026-07-29T23:41:42Z
updated: 2026-09-05T00:54:50Z
---

# L578 independent attack harness

***

Exact rerun from the repository root:

```sh
python3 collatz/theory/g1_tower/L578_clearance_financing_cap/evidence/verify/main.py \
  --seed-limit 3000 \
  --hop-cap 20000 \
  --output /tmp/L578_verify_results.json
```

The run writes its summary to the `--output` path given on the command
line; no run output is committed, and a cached summary warrants nothing.

All bounds are explicit. The program uses only Python integers, `Fraction`, and
the standard library. No floating-point value decides a claim check.

## Structural disjointness

The frozen author evidence advances every shortcut-\(T\) orbit one step at a
time and computes \(D3\) by one reverse suffix recurrence. This harness instead
jumps anchor-to-anchor with the closed batch map, reconstructs odd window values
from \(3^t2^{d-t}m-1\), and obtains clearances and pd status by direct
all-later-anchor score comparisons. Thus a parity-transition error or a suffix
recurrence error is not shared.

The battery includes every seed from 1 through 3000, 27, 703, 26623, and all
twelve saturation skeletons \(2^N-1,2^N-3,2^N-5\) for
\(N\in\{32,64,128,256\}\).

## Failing inputs and boundary controls

Every actual identity/cap/canonical-witness mismatch exits nonzero with its
exact seed and anchor indices. Each asserted leg has a concrete mutation
failing input printed by the run: the pd coefficient \(5\to4\), certificate
exponent \(5\tau\to6\tau\), endpoint factor \(8\to4\), the \(O/E\) swap, even
budget base \(32\to64\), deleted funding, and “next anchor” in place of “next
pd anchor.” The proposed mutation \(5\tau\to4\tau\) is rejected rather than
misreported: it decreases the left side and therefore cannot fail; it is
decoration under the verifier checklist.

The run also prints a realized positive-clearance window with \(O=0\).
L134(iii) requires \(O\ge1\), and L63 handles \(O=0\) separately, so this is the
boundary input against L578(d)'s unfenced \(\log_2 O\) display. The witness is
not presented as a divergent orbit; it demonstrates that the local window
definitions themselves do not imply \(O\ge1\).
