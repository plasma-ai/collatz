---
name: research/spine_potential/g2_prime_top_density_kill_l528/routes/tape_anchor_bridge_package
desc: |
  Route: the cross-front bridge package — the affine bridge
  nu(w) = 2^{d_0} m_*(W) - 1 identifying the tape and anchor charts,
  and the two-prime ladder congruence — with repaired approximant
  semantics: literal periodization returns only at matching terminal
  depth d_N = d_0 (witness (1,2,1)). Transport vocabulary, not an
  instrument — the demand-law lead proves the conductor coordinate
  lossless and fences coordinate changes. Posed: mint + audit. Tier 0.
tags: []
sources: []
status: open
created: 2026-07-30T15:25:00Z
updated: 2026-10-07T22:47:23Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/routes/tape_anchor_bridge_package

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/tape_anchor_bridge_package/evidence/_index|evidence/]]: Exact Fraction/integer evidence for the bridge package: the affine
bridge nu = 2^{d_0} m_* - 1 on all 340 boundary-compatible periodic
words of period <= 4 (twin constant word included); both two-prime
ladder congruences and dyadic nesting on the 64 prefixes of the
single constant word (d, g) = (2, 1), whose closure rational is -1
at every length; the periodization-semantics audit (returns exactly
at d_N = d_0, 340/340 vs 0/340, hand witness (1,2,1)); firing
bridge-constant and denominator mutations. main.py exit 0 = green;
< 1 s.

***

**Route, tier 0 (author-recorded).** Two exact identities and one repaired
semantics, all machine-verified from this directory (`evidence/main.py`,
exit 0, < 1 s). Consumed rows at live tiers: L601 (tape identity, tier 0),
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]] where cited by
the tape side (tier 1), the anchor-layer lifting fence L10(a′), tier 1, and L115(i),
tier 0, the coset-floor identity carried on
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/floor_forced_word_law/_index|floor_forced_word_law]]
(tier 0), L268(a) (tier 0),
[[theory/g2_divergence/c2/L16_negation_transfer_isomorphism/_index|L16]]
(tier 0), and — the load-bearing consumption —
[[research/spine_potential/no_divergent_orbit_l529/leads/dual_completion_demand_law/_index|dual_completion_demand_law]]
(tier 0). This entry asserts transport, never standing.

## The package (two clauses, repaired)

For an infinite anchor word `W = ((d_0,g_0),(d_1,g_1),…)`, the anchor
chart's 2-adic point is `m_*(W)` (one cylinder class per depth — the
lifting fence L10(a′)/L115(i), with per-hop uniqueness as proved on the
demand-law page), and `ν(w)` is the tape chart's seed functional (L601).
With `H_N, D_N, C_N` the accumulated exponents and carry of the
length-`N` prefix and `m†_N := C_N/(2^{H_N} − 3^{D_N})` the
finite-prefix closure rational:

> **(i) Affine bridge.** `ν(w) = 2^{d_0}·m_*(W) − 1` — the tape and
> anchor charts are one affine coordinate change (run-length decoding).
>
> **(ii) Two-prime ladder congruence.** At every `N`:
> `m†_N ≡ m_*(W) (mod 2^{H_N})` and `m†_N ≡ b_N (mod 3^{D_N})`, where
> `b_N` is the 3-adic reduction of the rung rational — and the rungs
> nest in the dyadic cylinders (dyadic only: the ternary residues do
> not nest, by the exact two-hop witness on `evidence/verify/`).

**The repaired approximant semantics (part of the statement).** The rung
rational `m†_N` is the **finite-prefix closure rational**, not a
"periodization fixed point at every `N`": literal repetition of the first
`N` `(d_j, g_j)` pairs restarts with depth `d_0` while `H_N` is built with
the terminal depth `d_N`, so the literal periodization returns exactly
when `d_N = d_0` and never otherwise. Smallest witness
`(d_0, d_1, g_0) = (1, 2, 1)`: the claimed closure is `m = 1/5`, i.e.
`x = 2m − 1 = −3/5`, and the literal parity period `10` sends `−3/5` to
`−1/5` — the true `(1,1)` pair-period has `m = 1`. Exhaustively at period
≤ 4: 340/340 returns when `d_N = d_0`, 0/340 accidental returns when
`d_N ≠ d_0` (evidence). Either honest form works downstream: read the
rungs as closure rationals at every `N`, or restrict periodic
approximants to return indices `d_N = d_0`. The affine bridge and both
congruences survive verbatim under either reading — the semantics defect
killed only the literal-periodization gloss and any direct invocation of
the periodic sign criterion at non-return indices.

## What the demand-law page already settles (consumed, not re-derived)

The bridge's coordinate family is the same one
`dual_completion_demand_law`'s **affine-square identity** carries
(`σC = Q(s−r) + δr`, conductor residue independent of the integer lift),
and that page proves two facts this route consumes whole:

- **The conductor coordinate is lossless** (its lane-closure lemma):
  `(r̄_N)` bounded ⟺ `(r_N)` bounded ⟺ `m_* ∈ Z_{>0}` — so nothing the
  bridge transports weakens or strengthens the realization demand.
- **A further coordinate change on the CARRY corner is not progress;
  only an instrument on `(r_N)` is.** This route therefore claims
  transport value only: it is the vocabulary in which every front's
  statement moves between the tape, anchor, and conductor charts, never
  a new attack surface on the corner.

## What the transport buys

Every statement on any front's chart moves verbatim to the other two;
[[theory/g2_divergence/L568_coset_minimum_reduction/_index|L568]]'s coset
machinery (tier 0) meets the aperiodic corner point only conditionally
— its purchase rides that row's unproved exhaustive
lift/anchor-carrying inventory hypothesis; and the periodic sign
criterion (L268(a), tier 0) becomes rung 0 of an explicit ladder whose
rungs are L568's `−b/D` objects at S-unit conductors — the cross-front
integrality reduction in this vocabulary WOULD follow from L568's named
inventory plus its named-missing windowed coset-minimum bound, and
neither exists there. On the
twin every rung negates exactly (`C → −C`, `ν⁻ = −ν`, L16 tier 0), and
the constant word's twin rung `+1` is realized by the `5 → 7 → 10 → 5`
cycle — the ladder is sign-honest rung by rung. The `+1` enters as the
Mersenne weights in the tape functional and the bridge's `−1` constant at
the anchor center; the Z₃ side-car is literal (`b_N` is the 3-adic
reduction of the rung rational).

## Posed sub-problem and first probe

**Posed sub-problem:** mint the package as one claim with two clauses —
both proofs are short (the bridge is run-length decoding plus the anchor
recursion; the congruences are the telescope read modulo each prime
power) — carrying the repaired approximant semantics in the statement,
with a fresh-context non-author audit of the two congruence proofs at
minting; the mint decision is not made on this page. **First cheap
probe:** `evidence/main.py` re-certifies the whole
finite record from this directory (affine bridge on all 340
boundary-compatible periodic words of period ≤ 4, including the twin
constant word `(m, ν) = (−1, −5)`; both ladder congruences and dyadic
nesting on 64 structured prefixes, which are all prefixes of the one
constant word `(d_j, g_j) = (2, 1)` with a single closure rational — a
weak control, as the verify record notes; the periodization audit above;
the `−1 → +1` bridge-constant and `2^H−3^D → 2^H+3^D` denominator
mutations both firing).

## Standing note

Retained as transport vocabulary at the rung the page itself states —
an identity package with repaired approximant semantics, not an
instrument; nothing here is consumed as standing. The posed
mint-plus-audit remains open. Its load-bearing consumption (the
demand-law lead) sits on L529's ladder — any strengthening of that
lead changes this package's standing from there.

An independent fresh-context verification of the route as frozen on
2026-07-30 returned refuted-as-stated (record under `evidence/verify/`).
Two of its three findings are repaired on this page: nesting is restricted
to the dyadic cylinders, and the L568 consequence is stated conditional on
that row's inventory hypothesis. The third is not repaired: the
load-bearing demand-law consumption, with further premises consumed below
the tier the verification charter requires of load-bearing inputs, stays
as it was, so the package remains tier 0 until the consumed chain is
minted and independently verified or the page keeps only the
independently checked identities. The affine bridge, both pointwise
congruences, dyadic nesting, the return-index biconditional and the twin
cycle survived that pass.
