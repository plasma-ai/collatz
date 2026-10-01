---
name: theory/g1_tower/L428_shared_break_ledger/evidence/verify/README
title: L428-repair independent attack harness
desc: |
  Run sheet for the independent L428-repair attack harness: the exact
  rerun command, the harness's structural disjointness from the frozen
  author program (block-level triples, direct clearance comparison),
  the per-leg failing-input mutations, and the saturation battery.
tags: []
sources: []
created: 2026-07-29T23:41:42Z
updated: 2026-09-05T00:54:50Z
---

# L428-repair independent attack harness

***

Exact rerun from the repository root:

```sh
python3 collatz/theory/g1_tower/L428_shared_break_ledger/evidence/verify/main.py \
  --blocks 160 \
  --saturation-hops 8 \
  --output /tmp/L428_verify_results.json
```

The run writes its summary to the `--output` path given on the command
line; no run output is committed, and a cached summary warrants nothing.

All bounds are explicit. Every claim-bearing comparison uses Python integers;
there is no floating-point arithmetic.

## Structural disjointness

The frozen author program materializes every time of each artificial depth
schedule and computes suffix maxima by a reverse dynamic-programming pass.
This harness works at block level: it generates only `(anchor, depth, gap)`
triples, computes every clearance by direct all-later-anchor comparison, and
checks the two families against closed-form score differences. It therefore
does not share the author's time-array construction, reverse-recurrence, or
finite-horizon-tail bug classes.

The harness also keeps the logical scopes separate. It confirms the two
countermodels in the class of abstract run/gap schedules, but records that
neither object contains an integer seed or the mantissas required by THEOREM U.
Thus those objects do not by themselves witness a failed implication in the
class of positive shortcut-\(T\) orbits.

## Failing inputs

Each leg has a concrete mutation that makes it fail:

- backward separation: replace \(g_i=2i\) by \(g_i=2i-1\); block \(i=3\)
  then has positive clearance;
- forward separation: replace every shallow depth \(1\) by \(2\); block
  \(i=2\) no longer supplies the claimed recurring depth-1 anchor;
- repaired local threshold: replace \(5a\ge Q\) by \(4a\ge Q\); deep block
  \(i=3\), \(a=2\), \(Q=9\) fails;
- pd-anchor index: treat every anchor as pd; shallow block \(i=2\) fails;
- saturation/run-law guard: replace \(v_2(x+1)\) by \(v_2(x-1)\);
  seed \(2^{32}-1\) fails at its first anchor;
- orbit-realizability scope: assert that an `(r,d,g)` schedule with no seed
  or mantissas is already a positive shortcut-\(T\) orbit; the first block of
  the backward witness fails the required data check.

The saturation battery contains \(2^N-1,2^N-3,2^N-5\) for
\(N\in\{32,64,128,256\}\).
