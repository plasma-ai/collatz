---
name: theory/g0_cycles/L2880_fixed_block_cut_compression/evidence
desc: |
  Exact native controls, adjacent reciprocity, bounded defect searches,
  fixed-block formula checks, and common-gcd repair witnesses.
tags: []
sources: []
created: 2026-10-27T15:08:20Z
updated: 2026-10-27T15:08:20Z
---

# theory/g0_cycles/L2880_fixed_block_cut_compression/evidence

[[theory/g0_cycles/L2880_fixed_block_cut_compression/_index|..]]

[[theory/g0_cycles/L2880_fixed_block_cut_compression/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L2880_fixed_block_cut_compression/evidence/main.py
```

The full deterministic run uses exact integers, GMP Jacobi symbols,
SymPy factorization for the small census, and the repository's rational
logarithm enclosure. It takes about a minute, with a few minutes allowed
for machine variation, below 2 GiB. There is no reduced mode. Checks use
the shared Checker and remain active under `python -O`.

- Native controls: 3x-1 cycles through 1,5,17; the three specified 5x+1
  words (1,1,5), (1,3,3), (1,4); signed 3x+1 cycles -1,-5; and the
  3x+19 word (1,1,2,4,3). Determinants use native forcing c, and
  cancelled tests use |Delta|/gcd(c,Delta).
- Parity laws: 2520 cells, 1<=K<=40 and 3<=A<=65.
- Adjacent recursion: j<=43 from mod-eight data, with direct exact
  Jacobi and Wronskian checks through j=14. No integer at j=30 is built.
- L576: every unordered pair of distinct cyclic seams and both signs
  at j=4..8 on the standard representative. Counts distinguish 369347
  valid configurations from 709489 formal invalid configurations; each
  has a rejecting cut. The latter are evaluated in Z[1/2] modulo the
  odd conductor. Direct modular evaluation cross-checks 19104 sparse
  updates: every level-4 configuration/cut and the explicitly selected
  higher-level seams/cuts in `util/validation.py`.
- L717: 2<=K<=16, 1<=h,h'<=16, and all remaining parameters allowed
  by (m-1)k+k'=K, with distinct circuits and C' first. Counts are
  parameter representations, not necklaces. The plus domain has 76947
  representations, 214 passing; the minus domain has 2893, two passing.
- The two family formulas are compared directly through n=257. Seven
  additional block-pair domains with 1<=n<=64 give 445 positive-cell
  comparisons of the compressed and direct cut evaluations.
- Common-gcd cancellation rejects five of the 214 bounded plus
  representations and leaves 209. It rejects the ordinary saturation
  fixture and preserves the native controls. The two prime-conductor
  survivors are checked independently by direct cut enumeration and
  trial-division primality.
- The secondary necklace census uses increasing (A,K), starting A=3,
  with a hard ceiling A=21. It completes 40 cells and stops at
  (K,A)=(5,12), whose 66 nonintegral, unsaturated necklaces include
  exactly one all-cut pass. No census through A=30 is claimed.

All defining words, domains and expected counts are retained in the
programs. The [supporting page](../comparisons.md) gives the per-level
counts and mathematical limitations. Disposable JSON goes only to
`output/`. The driver regenerates the L717 witness set before the repair
reads it; no cached success output is accepted as evidence.

These are author checks, not independent verification. Infinite residue
classifications rest on the [proof](../_proof.md). The bounded search
does not prove a uniform cut formula for L576 or all of L717.
