---
name: theory/g0_cycles/L13061_paired_rational_period_superposition
desc: "Primitive paired rational cycles defeat every polylogarithmic period bound in rational height, even with minimum above eleven."
tags: []
sources: []
id: L13061
statement: |
  Use block labels 0=22, 1=122 and 2=1122 for the odd exponents of
  the rational 3x+1 map, and z=(x-1)/18 at block boundaries.
  For every real C>0 and p>0 there is a positive native rational cycle
  with primitive block word, all block states z>11, and r>C(log_2 Y)^p,
  where r counts label-two blocks and Y=17a_min+5d, with a_min/d
  its minimum block state in lowest terms and d positive.
  The reduced denominator d is odd and prime to three and is common
  to all block states. In particular the proposed bounds 2^r<=Y^2
  and d>=2^(r/2)/5 are false on this class. An explicit witness has
  256414 blocks, r=106318, a 49287-bit denominator and Y<2^49295.
  Every member of the guarded superposition family constructed in the
  proof nevertheless has d>B^20, where B is its primitive block period.
  More generally d>B^20 holds for every primitive concatenation of the
  two displayed guarded macros U,V, with arbitrary mixing.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T10:33:27Z
updated: 2026-10-30T11:32:46Z
---

# theory/g0_cycles/L13061_paired_rational_period_superposition

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13061_paired_rational_period_superposition/_proof|_proof]]: Disjoint periodic forcing patterns give primitive long rational cycles with small logarithmic height.

[[theory/g0_cycles/L13061_paired_rational_period_superposition/evidence/_index|evidence/]]: Exact reconstruction, primitive-word tests, native exponent replay and denominator inequalities for periodic superpositions.

***

**Standing.** Elementary author-recorded construction with exact executable
checks, tier 0. No independent verification or formal proof is asserted.
The infinite statement follows from the parametric construction in
[_proof.md](_proof.md), not from an extended census.

The construction adds short-period forcing patterns supported on disjoint
residue classes. Their combined period is a product, whereas the logarithm
of the common denominator is bounded by a sum. Primitivity does not prevent
this cancellation. The real minimum remains above eleven.
Every primitive mixture of the two guarded macros, including that family,
still pays a polynomial denominator bound $d>B^{20}$;
its construction therefore does not rule out every useful rational-height
replacement.

This defeats a rational-height replacement for the ordinary aggregate
estimate in [[theory/g0_cycles/L13059_paired_aggregate_run_budget/_index|L13059,
whose integer hypothesis and zero-return endpoint remain essential]]. It
does not refute that estimate, the proposed ordinary input price, or ordinary
paired-cycle exclusion. Clearing the denominator gives forcing d instead of
forcing one on the integer numerators.

**Area frame.** [[theory/g0_cycles/_index|The cycle chapter places the
ordinary positive-cycle target and its rational controls]].

## How to verify

From the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L13061_paired_rational_period_superposition/evidence/main.py
```

Both modes reconstruct the two stated counterexamples, check word
primitivity, replay every block and every native odd exponent, and check
the exact inequalities. Two additional superpositions check the general
formula at three and four component periods. All inputs are generated from
the displayed finite specifications.
The entry point also checks the short cases of the arbitrary-mixing
extension, its heterogeneous examples, the wider-alphabet limitation,
and the localized-rotation and mechanical-word estimates used by the
linked research argument.

## Roadmap

The stated counterexamples and parametric obstruction are complete at
author standing. An ordinary return estimate remains open; no conclusion
about its truth follows from these nonordinary cycles.
