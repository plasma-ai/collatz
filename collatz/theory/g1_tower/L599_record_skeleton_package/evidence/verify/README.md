---
name: theory/g1_tower/L599_record_skeleton_package/evidence/verify/README
title: L599 independent attack harness
desc: |
  Run sheet for the independent L599 attack harness: the exact
  bounded rerun command, structural disjointness (direct all-pairs
  maxima against the author's suffix pass, explicit 1,2-cycle tail),
  what the leg establishes — parts (a)-(h), the fences, and the
  twin-cycle certificate behind PLUS-LANE ONLY — and the three
  printed failing inputs.
tags: []
sources: []
created: 2026-07-30T15:57:27Z
updated: 2026-09-05T00:54:50Z
---

# L599 independent attack harness

***

Exact bounded rerun from the repository root:

```sh
python3 collatz/theory/g1_tower/L599_record_skeleton_package/evidence/verify/l599_direct_pairs.py \
  --seed-max 1000 --boundary-max-n 64 --step-cap 2000000 --tail-steps 96
```

The bounds are explicit on the command line. The program is
standalone, uses only Python integers and exact `Fraction`
arithmetic, and exits nonzero on the first failed assertion; no
floating-point value enters a claim-bearing check.

## Structural disjointness

The author harness computes suffix maxima by a backward dynamic pass.
This leg compares every relevant time/anchor directly with every
later one, so the maximum, first-attainer, tie, and pd decisions do
not share the author's suffix-array primitive. The post-1 tail is the
explicit `1, 2` cycle; its two-step score loss of four proves the
finite direct scan contains the infinite suffix maximum.

## What the leg establishes

Parts (a)–(h) at every relevant time/anchor/hop of every swept orbit
(all odd seeds through 1000 plus the standing boundary family
`2^N − 1, 2^N − 3, 2^N − 5` at `N ∈ {16, 32, 64}`), the seed-3
`Q = 0` fence, the seed-27 reset tie and all-anchor predecessor
convention, and — a refuting input, not merely a mutation — the exact
twin-cycle certificate behind the statement's PLUS-LANE ONLY fence:
on the `3x − 1` cycle `5 → 7 → 10 → 5` (twin depth `d = v_2(x − 1)`)
the anchor hop satisfies `m'·2^{d'+g} = 3^d·m − (2^g − 1) = 8`, so
the twin telescope factor is `8/9 < 1` against the plus lane's
`10/9 > 1`.

## Failing inputs

Seed 3, anchor 0 rejects extending part (f)'s iff to `Q = 0`; seed
27, pd anchors `r = 26` and `r = 33` reject reading (g)'s `h` as the
previous pd anchor rather than the immediately previous anchor
(`16 ≠ 10`); replacing the factor `3^t` in part (a) by 1 fails in the
swept suite (the `drop_growth` counter must be positive). All three
print their witness lines on a green run.
