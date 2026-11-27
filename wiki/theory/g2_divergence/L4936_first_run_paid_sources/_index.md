---
name: theory/g2_divergence/L4936_first_run_paid_sources
title: "Original sources paid by a first block run"
desc: "An expanding block graph pays a depth-five original exactly through delay seventeen; first-run stripping pays an original for every delay but need not preserve divergence."
tags: []
sources: []
id: L4936
statement: |
  For the positive ternary shortcut map, let I=110,J=101 and Z=n+1.
  On any whole I/J orbit starting I^k J I, k>=1, H(Z)=(5Z+12)/2
  gives a positive literal output in {110,011}. The ordinary source
  p+1=(5/6)(9/8)^k(Z+4)-1 has depth five, joins that output,
  diverges and has H2. Its original J9 price is strict exactly for
  1<=k<=17, and is greater than J9(n) for every k>=18.
  Independently, an ordinary input prefix I^k J, k>=1, pays
  m+1=(Z+4)/2^(k+1), of depth 2k, with J9(m)<J9(n).
  At clocks 3k and 2k its exact relation is Y=X/2+2.
  A following J^r I gives output 0 1^(3r-1) and relation
  Y=(3^(r-1)/2)(X+6). There is a three-divisible family with
  k=18 and arbitrarily long finite forward J9 floors on I^18 J I^ell
  for which these stripped originals all converge to 1.
  No complete global minimum or unrestricted I/J exclusion is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T01:00:00Z
updated: 2026-10-29T01:27:52Z
---

# Original sources paid by a first block run

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4936_first_run_paid_sources/_proof|_proof]]: An expanding block graph pays a depth-five original exactly through delay seventeen; first-run stripping pays an original for every delay but need not preserve divergence.

***

The [proof](_proof.md) is author-recorded, tier 0. No independent
verification or formalization is claimed. Its conclusions have exactly the
conditional and finite scope in the statement. L528 remains open.

## How to verify

Read the proof and run the [[research/g2_original_source_carry/run_clearing/evidence/_index|exact evidence and its declared domains]]
from the repository root:

```sh
uv run --no-sync python -O wiki/research/g2_original_source_carry/run_clearing/evidence/main.py
```

## Roadmap

[[research/g2_original_source_carry/run_clearing/_index|The current original-source sketch]]
keeps arbitrary-H2 acquisition and cofinal complete source depth separate.
The stated proposition has no missing proof step; neither those open inputs
nor the global target is claimed here.
