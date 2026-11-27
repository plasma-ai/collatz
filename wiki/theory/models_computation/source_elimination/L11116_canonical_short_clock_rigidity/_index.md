---
name: theory/models_computation/source_elimination/L11116_canonical_short_clock_rigidity
title: "Canonical donor rigidity at short remaining clocks"
desc: "Original price excludes meetings during every donor initial odd run and forces short post-run meetings to use a pure-power donor with matched affine data."
tags: []
sources: []
id: L11116
statement: >-
  Let T be shortcut 3x+1, let h>=1 and A be integers with A even
  and A>=33h, and put N=3(A-2)/2 and y=3^A-10.
  Suppose Q<R<2^N are positive canonical ranks, and write
  Q=2^B*w with B>=1, w positive odd and 3-free.
  For all 0<=s<=h and 0<=l<=B, T^s(y) differs from T^l(Q-1).
  If 0<=s,t<=h and T^s(y)=T^(B+t)(Q-1), then w=1 and s=t.
  Writing the two post-entry word values as
  (3^(A+o_s)+C_s)/2^s and (3^(B+o_d)*w+C_d)/2^t,
  where o_s,o_d count their odd letters, additionally
  A+o_s=B+o_d and C_s=C_d.
  No restriction on longer post-run donor clocks is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T23:10:00Z
updated: 2026-10-28T23:28:55Z
---

# Canonical donor rigidity at short remaining clocks

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L11116_canonical_short_clock_rigidity/_proof|_proof]]: Integer height and 3-adic separation prove the short-clock restriction for every canonical donor, including partial initial odd runs.

[[theory/models_computation/source_elimination/L11116_canonical_short_clock_rigidity/evidence/_index|evidence/]]: Exact native words and arithmetic checks supporting the stated elementary proof, without universal source coverage.

***

The [self-contained proof](_proof.md) compares actual heights and then
uses exact 3-adic divisibility. It includes every partial initial odd
run and every positive odd cofactor w; it is not a power-bank census.
Standing is author-recorded, tier 0, with no independent review.

**Research role.**
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/late_donor_payments|The late-donor construction uses this obstruction to distinguish short suffixes from genuinely long originally affordable donor paths]].
The negative-five merger supplies such a long path on its own guard;
this theorem is not an obstruction to that path or to all mergers.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O wiki/theory/models_computation/source_elimination/L11116_canonical_short_clock_rigidity/evidence/main.py
```

The finite checks cover the displayed boundary inequalities, all word
constants through length 12 and actual finite native tails. The
universal assertion follows from the written inequalities.

## Roadmap

The stated clock restriction is proved at author scope. Unbounded
post-run donor clocks remain available to the
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/source_selected_words|source-dependent original-price supplier]].
