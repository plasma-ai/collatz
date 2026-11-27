---
name: theory/g1_tower/L828_single_run_companion_cover_bound
desc: |
  All smaller predecessors of 2n+1 formed by one odd block and then
  even steps reduce to one ternary congruence per even-step count.
  Their seeds have relative upper density at most 1/6 in every
  fixed binary residue class, so no finite parity prefix forces one.
tags: []
sources: []
id: L828
statement: |
  For integers n>=1, q>=1 and k>=0 define
  z_(q,k)(n)=2^q*(2^k*(2n+1)+1)/3^q-1. Let E be the set of
  positive integers n for which some z_(q,k)(n) is an integer
  with 0<z_(q,k)(n)<n. Let q_k be the least positive integer q
  satisfying 3^q>2^(q+k+1). Then n belongs to E exactly when,
  for some k>=0, 3^(q_k) divides 2^k*(2n+1)+1. Every such
  value at q=q_k has actual parity prefix 1^q 0^k and reaches
  2n+1. For M=2^L with integer L>=0, any residue R modulo M,
  and integer N>=1,
  the number of n in E with 1<=n<=N and n=R mod M is at most
  N/(6M)+max(0,floor(log_2 N)-1). Consequently E has relative
  upper density at most 1/6 in every such residue class.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L827]
created: 2026-10-20T15:26:00Z
updated: 2026-11-26T21:53:56Z
---

# theory/g1_tower/L828_single_run_companion_cover_bound

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L828_single_run_companion_cover_bound/_proof|_proof]]: Positive integral inversion makes contraction equivalent to a
strict slope inequality. Minimal odd depth then gives one residue
class per even count; an explicit summable bound survives every
fixed binary cylinder.

[[theory/g1_tower/L828_single_run_companion_cover_bound/evidence/_index|evidence/]]: Complete bounded-height single-block inversion, compared with
the reduced congruence criterion, actual branch words and the
binary-cylinder counting bound.

***

## Significance

The
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/prefix_mergers|prefix-merger construction]]
joins `n` to the companion `2n+1` when the first even gap of the
odd seed is one. A smaller predecessor of the companion would
then give a smaller seed with the same infinite future.

The present result tests all inverse paths of the form `1^q 0^k`,
without a bound on either exponent. They cannot provide a merger
forced by any fixed finite parity prefix: in every corresponding
binary cylinder at least five sixths of seeds, in lower relative
density, admit no smaller predecessor in this family. This does
not exclude an H1-dependent construction using this family, or
an inverse path with several odd blocks.

## Proof

The
[[theory/g1_tower/L828_single_run_companion_cover_bound/_proof|proof gives the exact contraction and congruence test]]
and counts its residue classes. It consumes
[[theory/g1_tower/L827_positive_anchor_backtrace_bound/_index|L827's elementary integer-endpoint branch lemma]],
as proved in that claim's proof,
not an external density or back-tracing theorem.

## Scope and sign-site

The positive `+1` is retained in
`2^k*(2n+1)+1`. The path contains one block of `q` odd steps,
followed by `k` even steps. When `k=0`, that block need not be a
maximal odd run. No assertion is made about inverse paths with
interleaved odd blocks.

The density statement concerns natural seeds in a finite binary
cylinder. It is not a density statement about hypothetical natural
H1 seeds, and it supplies no counterexample to the G1-K conclusion.
The full unbounded H1 quantifier remains in the linked sketch.

## How to verify

From the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L828_single_run_companion_cover_bound/evidence/main.py
```

The
[[theory/g1_tower/L828_single_run_companion_cover_bound/evidence/_index|finite evidence]]
compares the reduced criterion with all possible smaller members
of this family for seeds through 10000, checks actual parity guards,
and replays the bound in binary residue classes. The proof supplies
the universal and asymptotic conclusions.

## Current standing

Proved, tier 0: author-recorded by Plasma AI. No independent
verification, formalization, claim of priority or horn exclusion is
asserted.

## Roadmap

The tested family has an exact complete membership test. The
remaining G1 obligation is to connect a smaller merger to the
entire H1 tail. Enlarging a finite search in this single-block
family cannot establish uniform coverage of a finite cylinder.
