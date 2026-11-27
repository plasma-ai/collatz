---
name: research/g2_original_source_carry/original_arithmetic/evidence
title: Evidence for fixed-original arithmetic
desc: Exact rerunnable original-bank, rational-base, Newton, zero-lift, changed-count, depth
  and control checks with no scratch dependencies.
tags: []
sources: []
created: '2026-10-29T00:00:00Z'
updated: 2026-10-29T09:58:33Z
---

# Evidence for fixed-original arithmetic

[[research/g2_original_source_carry/original_arithmetic/_index|..]]

[[research/g2_original_source_carry/original_arithmetic/evidence/main.py|main.py]]: ...

***

From the repository root:

    uv run --no-sync python -O wiki/research/g2_original_source_carry/original_arithmetic/evidence/main.py

The default runs the whole declared finite domain in one thread using
Python integer and Fraction arithmetic, the shared Checker, and explicit
failure propagation under optimization. Expected runtime is below five
minutes and memory below 2 GiB. It needs only the repository environment,
the local implementation helpers, the declared original-atlas arithmetic
helpers, and the exact
[[research/g2_original_source_carry/run_clearing/evidence/assets/original_bank.json|original bank input]].
No network, private file, cached result or discovery search is required.
Other witnesses are the exact integers or formulas printed in the
mathematical pages and encoded in the local helpers. Outputs are not
accepted as evidence inputs.

The covered domains are:

- All 1,025 frozen stride sources on eighty cuts, all retained literal
  joins, thirteen cheapest original representatives through native one
  and their first exact ninth-power credit crossings. Both clocks and
  full original normalization factors are checked.
- Complete $D$ at 1,040 cuts of those same thirteen originals, and
  original-clock scores of every observed closed crossing burst.
- Length-fourteen real intervals at five stated widths, every positive
  realizer of each retained word, all $4^7$ two-sided 9/8 words and
  $4^5$ words at the two other ratios with their exact cosets.
  The 8,191-origin finite predictor census and the one 247-block
  retained ordinary source are distinct tests.
- Signed Newton carries for the retained source, $h_0=9664$,
  the 23-block survivor $20591462165567$, and the 300-step $q=2$
  control; every dyadic coefficient for $2\le r\le9$; sixty coupled
  rows; support counts for $1\le L\le6$; alternating-word sharp
  bounds for $1\le N\le17$; the positive exponential-carry family
  for $N=8,16,\ldots,1024$.
- Exact exponent lifting for the three zero-run families at their
  displayed finite precision sets. Origins and endpoints are full
  symbolic integer expressions when too large to expand; cases with
  $N\le10000$ are expanded and followed block by block. The proof,
  not the finite list, supplies arbitrary length.
- The complete 44-segment language-overlap comparison; five
  fourteen-block changed-count trees with exact cone entries and
  unequal-clock uniform join checks; four three-divisible ordinary
  inputs with fifteen original sources and 345 complete-depth cuts.
- The prescribed GE original, every primitive switch and full
  cofactor, next lifts 5 and 81, and eight endpoint precisions.
  The seven paid Mersenne-depth originals, input pd certificates,
  first floor losses and convergence times.
- Six native signed/quinary cycles and both literal paid-graph
  identities against those controls.

Complete depth uses a full-future cutoff, not a sampled horizon:
$z_t\le(3/2)^tz_0$ gives
$3d(z_t-1)-2t\le3\log_2z_0-(2-3\log_2(3/2))t$.
The coefficient exceeds $1/5$ (equivalently $3^{15}<2^{24}$).
Thus every later score is negative after
$15\operatorname{bitlength}(z_0)$, while $D\ge0$.

The checker supports only these finite assertions and algebraic
certificates. The all-length theorems have explicit proofs at
L11548–L11552. Neither finite enumeration, success counts nor the
cutoff prove an infinite original continuation or promote a tier.
