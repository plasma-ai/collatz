---
name: g1_tower/L427_recycling_funnel/routes/bounded_type_hop_ceiling
desc: |
  The bounded-type hop ceiling: Baker-era Pillai bounds bound single
  solutions, not solution pairs, so a per-hop effective depth
  ceiling d <= B*(G,M) holds for every bounded-data hop — with
  L29(i), a divergent orbit performs only finitely many bounded-type
  hops EVER, in any pattern however sparse. Closes L427(b)'s
  bounded-data face fence-free; the elementary co-mint is the
  type-ladder law. Posed sub-problem: referee the one-line
  application, mint the import row, file the ceiling.
tags: []
sources: []
status: open
created: 2026-07-29T17:20:00Z
updated: 2026-07-29T16:16:57Z
---

# g1_tower/L427_recycling_funnel/routes/bounded_type_hop_ceiling

[[g1_tower/L427_recycling_funnel/routes/_index|..]]

***

The two-run sharpening of this route is minted as
[[g1_tower/L610_two_run_hop_ceiling/_index|L610]] (displayed ceiling,
corrected calibration `9.4e13·λ_M` in place of the posed `7.5e13·ln M`).

**Status: open route (tier-0 throughout). Serves gap g2's bounded face
(L427(b)'s sparse-recurrence territory) and hardens link 4 of
[[spine_potential/L527_g1_tower_kill/routes/clearance_rate_path/_index|the
map of record]]; it does NOT touch gap g1's churning face — the surviving
complement is named below.**

## The mechanism, two independent legs

Notation per [[g1_tower/L579_bounded_recycling_exclusion/_index|L579]]
(tier 0, read live): hop type `(mu, mu', c) = (m', m, 2^g − 1)`, solution
coordinates `(a, b) = (d' + g, d)`; `m̃, m̃'` the mantissa pair divided by
`gcd(m, m')` (which divides the carry — the cofactor law,
[[g1_tower/L428_shared_break_ledger/leads/cofactor_divides_carry/_index|L428's
lead]]).

**Leg 1 — the per-solution ceiling (the headline).** Tijdeman's S-unit
gap theorem (quoted verbatim in de Weger, CWI Tract 65, p. 102: for
S-integers `x > y >= 3`, `x − y > y/(log y)^c` with `c` computable from
the largest prime alone) applied to the reduced hop
`2^{d'+g}·m̃' − 3^d·m̃ = (2^g − 1)/gcd`: a per-hop, fence-free,
sparse-immune depth ceiling `d <= B*(G, M)` for every hop with `g <= G`,
`m̃, m̃' <= M`. With L29(i) (values → ∞, pairwise distinct), each bounded
type's hops occupy distinct anchor values below `2^{B*}·M`, so a
divergent orbit performs only FINITELY MANY bounded-type hops EVER —
consecutive, sparse, or isolated. This deletes the "bounded data
recurring in sparse non-consecutive patterns" arm of the door's fragment
complement, no window, no pigeonhole, no consecutiveness. The named
a-side growth-control obstruction was an artifact of the two-solution
(pair-collision) route; single-solution ceilings never needed it.

**Leg 2 — the elementary co-mint (the type-ladder law).** At two hops of
ONE type, dividing the two instances of the type equation:
`2^{Δa} = (3^{b_2}mu' + c)/(3^{b_1}mu' + c)`, hence
`3^{Δb}·2^{−g} < 2^{Δa} < 3^{Δb}` strictly (upper leg: `c < 3^{Δb}·c`;
lower leg from the hop law `c <= 3^b·mu'`) — the a-side is pinned by the
type equation itself, with zero orbit input; resets between occurrences
are irrelevant by construction. With L579(i)'s LTE display and
depth-injectivity (same type + same depth = same anchor value, barred by
L29(i)): each type's occurrence depths form a base-3 tower ladder
(`b_next − b > (2/5)·3^{b − v_3(mu)}`; certificates `2^3 < 3^2`,
`3^5 < 2^8`), so cheap hops number at most
`⌈M/2⌉²·G·(log*_3 D + O(log_3 M))` up to depth `D` — a fence-free
counting law with tiny constants, independent of Leg 1's import.

## Evidence and corrections (exact integers, inlined)

- Pure-3-power types (`m = 3^σ, m' = 3^τ`) die from the in-corpus
  tier-1 row alone: Rhin's certified bound
  ([[g1_tower/L328_rhin87_effective_measure/_index|L328]]) gives
  `D·ln3 <= ln(2^g − 1) + 13.3·ln(⌈L3·D⌉ + g + 1)`, failing for all
  `D >= 55` at `g = 1`. Exhaustive census of `3^D + 2^g − 1 = 2^k·3^τ`
  over `g <= 6, D <= 200`: exactly
  `(D,g,k,τ) ∈ {(1,1,2,0), (2,3,4,0), (4,4,5,1)}` — no `g = 1` row with
  `D >= 55`, as displayed. CORRECTION carried: the `2^N − 1` skeleton
  DOES enter this family at `N = 1, 2, 4` (e.g. `3^4 + 2^4 − 1 =
  2^5·3`), so "the skeleton never enters" is false as a control and must
  not ride the mint's evidence.
- The ladder's displays verified on L579's grid (the 7 recurrent types;
  two-sided pinch, ladder, injectivity all green); the in-vivo census
  (4,359 types, max two distinct occurrences) is consistent with the
  published at-most-two ceiling (Bennett 2001, Thm 1.1).
- NEGATIVE, load-bearing: finite auxiliary-prime completeness
  certificates for per-type solution lists are mathematically INVALID
  whenever a type has a genuine solution — modular filters are periodic,
  and the solution's residue class survives every congruence (witness:
  type `(7,1,1)`, solution `(a,b) = (6,2)`, translations
  `(Δa, Δb) = (5760, 2160)` pass 17 auxiliary primes and both pins).
  Any bank-floor ladder must therefore rest on a NONPERIODIC ingredient
  — exactly this route's Leg 1 — never on congruence certificates alone.

## Bridge price and referee items

1. The linear-forms import row (shared with
   [[g1_tower/L428_shared_break_ledger/routes/dlog_linear_forms_trichotomy/_index|the
   trichotomy route]]): Matveev (verbatim with constants, arXiv
   1707.07229 §2) and/or Tijdeman via de Weger; Yu (2-adic side) if the
   demand-mirror form is wanted.
2. Referee the one-line application against THEOREM U conventions — the
   gcd-reduction and smoothness bookkeeping are the only leak points
   (the reduced pair must be P-smooth for `P = max(3, largest prime <=
   M)`; the carry divisor makes it so).
3. Transcriptions in hand (sources fetched, named substitutes recorded
   on [[g1_tower/L579_bounded_recycling_exclusion/leads/pillai_source_pass/_index|L579's
   source-pass lead]]): Tijdeman 1973 (S2 p.102), Bennett 2001 Thm
   1.1/1.3 (author PDF pp.1–6), Stroeker–Tijdeman 1982 (`c_0(3,2) = 13`),
   Scott–Styer 2011 (coefficient equation, `<= 2` off an explicit
   `8·10^14` box), Ellison 1971, de Weger's Theorems 5.1/5.5/6.1–6.2
   (finished censuses for toy-grade certificates).

## Lens

Completion pair: the b-side `3^{min b}` demand is the deep Z_3 side; the
a-side is the archimedean financing side, pinned by the type equation.
The `+1` enters at the carry `c = 2^g − 1` — the subtracted term whose
two same-type instances cancel in the rigidity ratio, and L579(i)'s LTE
site. Ghost input: the exact integer hop identity per occurrence (the
ghost has no hop arithmetic at all). Fragment class: no H1/H2 quantifier
anywhere (same standing as L579); the counting law's bound GROWS with
depth — no vacuity against the kernel fact. Surviving complement, named
exactly: hop data unbounded in liminf — the churning `g ≡ 1` face with
consecutively-coprime, height-diverging mantissas — where every published
statement's fixed-parameter uniformity fails and the correlated-chain
question (types selected by the carry recursion) is the provably-new
mathematics. That face is gap g1's, not this route's.
