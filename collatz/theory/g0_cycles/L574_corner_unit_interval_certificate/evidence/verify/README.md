---
name: theory/g0_cycles/L574_corner_unit_interval_certificate/evidence/verify/README
title: L574 independent verifier
desc: Rerun instructions for the independent L574 verifier -- the harness audits a frozen commit, imports no author module in its independent legs, runs the real legs plus every planted negative control, exhibits the statement-surface attack, and re-runs the frozen author evidence from committed bytes.
tags: []
sources: []
created: 2026-07-30T13:12:38Z
updated: 2026-09-05T00:54:50Z
---

# L574 independent verifier

***

This harness audits claim L574 at frozen commit
`cc80536bce517002b68f5ef7319a0ccdbaa940da`. The independent legs import no
author module.

Run the independent mathematical legs:

```sh
python3 collatz/theory/g0_cycles/L574_corner_unit_interval_certificate/evidence/verify/main.py --repo-root . \
  --out-dir /tmp/l574-independent
```

Run the same legs and demonstrate every planted negative control:

```sh
python3 collatz/theory/g0_cycles/L574_corner_unit_interval_certificate/evidence/verify/main.py --repo-root . \
  --out-dir /tmp/l574-controls --controls
```

Exhibit the frozen numerical-sentence refutation and its one-token repaired
control:

```sh
python3 collatz/theory/g0_cycles/L574_corner_unit_interval_certificate/evidence/verify/statement_surface_attack.py --repo-root .
python3 collatz/theory/g0_cycles/L574_corner_unit_interval_certificate/evidence/verify/statement_surface_attack.py --repo-root . --controls
```

Leg A brackets `T` with correctly-rounded Decimal logarithms/exponentials,
widened by explicit ulps and converted to exact fractions. This is disjoint from
the author's hand-rolled integer atanh series and degree-eight exponential
enclosure. Leg C independently enumerates all 10,395 depth-two pairs using that
bracket and exact rational liveness predicates. Leg B uses bounded pure-integer
threshold scans. Leg D checks the repaired infinite-tail formula symbolically
and numerically; it certifies that the predecessor bound missed by between
`2^522` and `2^523` ulps of `2^-1200`. Leg E recursively enumerates all words
with `K <= 8` and letters at most 6 while carrying the closure sum directly.

The small-cell leg also records an audit finding: all eight positive-cell
integral words in this range are all-2 words, while the certificate requires
first letter 1. Thus there are zero certificate-eligible integral inputs, and
the author's “zero false kills” subcheck is vacuous even though the separate
1,003-fire count is not. The broadened/drop-correction planted control admits
the exact integral witness `(2,2)`, with `S = Delta = 7`. A separate count
control rejects the frozen proof's “both signs” description: the full word cube
has 2,015,538 words, while the author skips the 953 words with nonpositive
`Delta` and reports only the 2,014,585 positive-side words as tested.

All loops are bounded in source: 10,395 pairs, threshold caps of 1,000, and
`sum(K=1..8) 6^K = 2,015,538` recursively generated words. Standard library
only; typical runtime is under 20 seconds.
