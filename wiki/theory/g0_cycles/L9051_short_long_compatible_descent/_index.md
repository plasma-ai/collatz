---
name: theory/g0_cycles/L9051_short_long_compatible_descent
desc: "Compatible short and unbounded one-runs, with complete-divisor transport through three denominator states."
tags: []
sources: []
id: L9051
statement: |
  Let p=4338091 and b_s(x)=1+(p/3^s)(x-1), for s in {12,13,14}.
  For each finite edge (r,s,s',h,X) in the proof, replace a source
  block 1^r 2^n, n>=h, by X 2^(n-h). There is also the edge
  s=s'=13 for every r>=22, h=53, with X=W 1^(r-22) V as
  specified in the proof. Every closed state path preserves the
  complete source counts K,A and gives a positive nonbinary word t.
  With Delta=2^A-3^K and initial state s, its full identity is
  3^s N(t)=p N(w)+(3^s-p)Delta. For Delta>0 and
  g=gcd(N(w),Delta), gcd(N(t),Delta)=g gcd(p,Delta/g).
  On a primitive positive ordinary source this gives a nontrivial
  positive ordinary target of smaller primitive rank (A-K,b),
  where b counts letters above one. In particular it covers every
  cyclic mixture with r in {1,2,3} or r>=21, provided n>=15 for
  r=1,2, n>=13 for r=3, and n>=53 for r>=21.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T09:15:13Z
updated: 2026-10-28T09:26:42Z
---

# theory/g0_cycles/L9051_short_long_compatible_descent

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L9051_short_long_compatible_descent/_proof|_proof]]: Literal edge certificates, cancellation of odd-length changes, and the original primitive rank.

[[theory/g0_cycles/L9051_short_long_compatible_descent/evidence/_index|evidence/]]: Exact core coefficients, closed state paths, complete gcds, primitive ranks, and native controls.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives
literal core certificates and unbounded composition. No independent
verification or Lean warrant is asserted.

The three states permit an intermediate change in odd length while
preserving the exponent sum of each source block. These changes cancel
around one complete source turn. For example a one-run of length four
can use 13 -> 14, followed by a one-run of length one or two returning
14 -> 13. A one-run of length five uses 13 -> 12; any number of
length-three runs may follow before a length-two run returns to 13.
The proof gives the exact tail thresholds for these statements.

This is a restricted supplier in the
[[research/g0_cycles/recursive_denominator_targets/_index|whole-target sketch]],
not arbitrary binary coverage or a nonbinary supplier. The target need not
remain in the source language. The consequence excludes this language only
for a globally least primitive-rank nontrivial ordinary source. It does
not exclude every cycle in that language separately.

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L9051_short_long_compatible_descent/evidence/main.py
```

## Roadmap

The displayed graph and its common-map sublanguage are complete at author
standing. Arbitrary short-run mixtures and the general nonbinary ordinary
supplier remain open.
