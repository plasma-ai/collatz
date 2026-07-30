---
name: g1_tower/L427_recycling_funnel/routes/bounded_type_hop_ceiling
desc: |
  The bounded-type hop ceiling: effective depth ceilings for
  bounded-data hops — finitely many EVER on a divergent orbit, in any
  pattern. Sharpened by the two-run collapse: THEOREM U makes every
  bounded-landing-bank source a two-long-run binary number, the
  delivered import row prices both runs, and the gap hypothesis
  deletes — d <= D*(M) explicit for ALL bounded-bank hops, plus a
  single-sided source-bank floor at every low landing. Posed:
  referee the assembly, falsifier sweep, novelty grep, mint.
tags: []
sources: []
status: open
created: 2026-07-29T17:20:00Z
updated: 2026-07-29T16:16:57Z
---

# g1_tower/L427_recycling_funnel/routes/bounded_type_hop_ceiling

[[g1_tower/L427_recycling_funnel/routes/_index|..]]

***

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

## The two-run collapse (the gap-free sharpening; supersedes Leg 1's scope, keeps its audit surface)

By THEOREM U the hop's source number factors through the landing shape:
`3^d·m = 2^g·(m'·2^{d'} − 1) + 1`, so its binary expansion is EXACTLY
`[bits of m' − 1][1^{d'}][0^{g−1}][1]` — for landing bank `m' <= M'` at
most `log2 M' + 4` maximal runs, of which only TWO can be long: the
ones-run of length `d'` and the zero-run of length `g − 1`. The Mersenne
carry — the `+1`'s sign-site — is precisely what forbids a third long
run. Each long run is priced by one leg of the delivered import row
([[g1_tower/L428_shared_break_ledger/routes/linear_forms_import_row/_index|linear_forms_import_row]]):

- **ones-run (archimedean):** the telescope gives
  `0 < d·ln3 + ln(m̃/m̃') − (d'+g)·ln2 = ln f < 2^g/(3^d·m)`, against the
  row's (A.4) Matveev lower bound with height `H <= ln M`-scale;
- **zero-run (2-adic):** `g = v_2(3^d·m − 1)` against the row's
  (C.1)–(C.3) Bugeaud–Laurent cap (`~228.5·ln H_m·max{10, ln(d/ln H_m) +
  0.034}²`; log-d-free regime `d <= 21,300·ln m`), the `m = 3^r` face
  exact by (C.3)'s LTE, the `m̃ = m̃'` face by L328 alone.

Substituting the g-cap into the archimedean display closes a two-sided
fixpoint: **every anchor hop with both endpoint mantissas `<= M` has
`d <= D*(M) ≈ 7.5·10^13·ln M`** — no gap hypothesis, no consecutiveness,
no type fixing; with L29(i), at most `⌈M/2⌉·D*(M)` bounded-bank hops
EVER, with an explicit value threshold `2^{D*(M)}·M`. Single-sided form
(source bank free): the run count depends on `m'` alone, so **every hop
landing at mantissa `<= M'` pays a source-bank floor
`ln m >= d/(C·(ln e·d)^κ) − O(ln M')`** past an explicit threshold
(`κ = 1` in the log-d-free regime, `<= 2` generally) — the first
quantitative statement on the single-sided low-return corner named open
on [[g1_tower/L580_bounded_bank_sunit_exclusion/_index|L580]]'s
complement. It does not bound WHEN low landings occur — the recurrence
question stays open — and it is not a rate law (pairwise-Diophantine;
height-degrading, exactly as the door's no-go 1 forces). It passes the
door's near-critical staircase harness by construction: it prices low
landings, and the staircase's landings are high-bank.

Referee items for the mint pass: (i) exact assembly of the two displays
with the degenerate faces routed (`m̃ = m̃'` → L328; `m = 3^r` → LTE;
`m' = 1` → run count `<= 3`); (ii) certified-interval threshold
bookkeeping; (iii) the Bugeaud–Laurent regime split carried both ways;
(iv) the novelty grep before any novelty language — the method class
(shared-base exponential equations by run/digit dominance) is published
practice (Bennett–Bugeaud–Mignotte 2013; Bugeaud–Kaneko's p-adic
peeling), while the published digit STATEMENTS (Stewart 1980 digit sums;
Bugeaud–Kaneko nonzero-digit counts) provably do NOT cover the hop shape
(its nonzero-digit count is `d' + O(log M)`, unbounded) — the two-run
reading of THEOREM U and the orbit assembly appear corpus-own, but the
family `3^d·m = 2^{g+d'}·m' − 2^g + 1` at small `m, m'` must be grepped
against the exponential-Diophantine literature (Szalay/Luca-style)
first. Falsifier sweep: enumerate all hops with `m' <= 31` over the
standing battery, check both displays and the run-count identity, carry
the carry-sign and planted-third-run mutations. Count context: the
uniform-count upgrade on
[[g1_tower/L580_bounded_bank_sunit_exclusion/leads/evertse_primary_pass/_index|L580's
Evertse pass]] (ESS 2002/E–G 1988) bounds how MANY exceptional hops per
pair; this route's displays bound their SIZE — the two compose, neither
implies the other.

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
