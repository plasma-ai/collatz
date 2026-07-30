---
name: g1_tower/L427_recycling_funnel/routes/bounded_type_hop_ceiling
desc: |
  The bounded-type hop ceiling: effective depth ceilings for
  bounded-data hops — finitely many EVER on a divergent orbit, in any
  pattern. Sharpened by the two-run collapse: THEOREM U makes every
  bounded-landing-bank source a two-long-run binary number, the
  delivered import row prices both runs, and the gap hypothesis
  deletes — d <= D*(M) explicit for ALL bounded-bank hops, plus a
  single-sided source-bank floor at every low landing; the per-hop
  inhomogeneous-reduction sharpening and the endpoint-bank window
  ceiling (the effective companion to L580(b) at every hop distance)
  ride the same import gate, with the bounded-arm map as navigation.
  Posed: referee the assembly, falsifier sweep, novelty grep, mint.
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

## The per-hop reduction (the constants sharpening; the lineage's transportable half)

The published cycle lineage's reduction technology transports per hop:
Steiner's convergent + partial-quotient floor and Simons–de Weger's
champion table with de Weger's two-dimensional lattice reduction (CWI
Tract 65 machinery, in corpus hands per the L579 source-pass lead) —
applied per THEOREM-U hop instead of per cycle. On the `m̃ = m̃'` and
`m = 3^r` faces the hop form is homogeneous
(`Λ = (d'+g)·log 2 − d·log 3 ∈ (0, 2^g/(3^d·m))`): the computed CF of
`log2 3` replaces the generic 14.3-measure and caps `d` with constant
`a_max + 2 ≈ 10^5`-scale (the champion table's computation reached
`q > 10^{103139}`) instead of `360·d^{13.3}`, for all `d` below the
computed range. On the general face the form is INHOMOGENEOUS with
constant `β = log(m̃'/m̃)` — de Weger's inhomogeneous lattice reduction
applies PER MANTISSA PAIR `<= M`: finitely many reductions, each
shrinking the Matveev-scale ceiling `D*(M) ≈ 7.5·10^13·ln M` to a
computed per-pair certificate. The ingredient is the archimedean CF —
nonperiodic, exactly what the periodic-filter negative above demands;
this sharpens constants of the already-posed displays, opening no new
pricing lane. Posed probe: for all odd pairs `(m̃, m̃') <= 31`, run the
inhomogeneous reduction against the standing battery; acceptance =
every battery hop obeys its reduced ceiling AND reduced ceilings beat
`D*(31)` by `>= 8` orders; mutation harness = the planted `3x+q` family
(`q = 2^r − 3^s`, including `q = 5077565` with its planted word
`(1023, 17, 10)`) must NOT be excluded (carry-sign and `q`-scaling
mutations flip the verdict).

**The periodic-stream harness (witnesses for every falsifier sweep on
this route).** m-cycles are exactly the period-m orbits of THEOREM U's
hop map, so every per-hop display here must be satisfiable on the
trivial cycle AND on the published inhabited words — the twin-lane
circuit cycles (`(k, ℓ, h) = (2, 1, −1) ↔ {−5, −7, −10}`), the `3x−1`
circuits `(1)` and `(5, 7)` with the `3x−1` 2-cycle at 17, and the
planted `3x+q` 1-cycles — and must NOT exclude them under the q-axis
mutation. These are the lineage's own inhabited poles; they ride the
mutation battery beside the creature.

## The endpoint-bank window ceiling (the companion display at hop distance)

The same three moves survive deleting the cycle closure, with the bank
drift as a third log. Over ANY `W` consecutive anchor hops of a
positive T-orbit with pairwise-distinct values, L579(vi)'s exact
telescope gives

```
Λ_W := A_W·ln2 − D_0·ln3 + ln(m_W/m_0) = Σ_{n<W} ln f_n ∈ (0, W/x_min],
```

with `x_min` the window's least anchor value, `A_W = Σ(d_{i+1}+g_i)`,
`D_0 = Σ d_i` — interior mantissas CANCEL; only the endpoint banks
enter (the archimedean mirror of L580(b)'s place-set observation).
Strict positivity is carry positivity (the sign-site; the ghost has
`f_n ≡ 1`, `Λ_W ≡ 0`, and the instrument correctly dies there).
Against the import row's (A.4) Matveev leg (the `m̃_0 = m̃_W` face
routes to L328 at polynomial grade — the K-dagger mantissa-return
witnesses' face; `m = 3^r` to LTE):

```
x_min < W·(e·max(D_0, A_W))^{C_A·ln3·ln2·H},  H = max(ln max(m̃_0, m̃_W), 0.16),
```

so on a divergent tail (running floor `V → ∞`), any two anchors with
mantissas `<= M` at hop distance `W <= V/2` ride a window of exponent
budget `max(D_0, A_W) > (V/W)^{1/(C_A·ln3·ln2·max(ln M, 0.16))}/e` —
an effective, fence-free, explicit-constant budget cost for
bounded-bank returns at ANY hop distance, interior banks free. This is
the EFFECTIVE companion to L580(b)'s per-fixed-distance ineffective
bridge exclusion; the two compose (counts from the Evertse pass's
uniform-count upgrade; sizes from this display). Honest constants:
`C_A·ln3·ln2 ≈ 2.6·10^12` — asymptotic force, same Matveev order as
`D*(M)`; priced as a shape. Not an exit-price bar from clearance size,
not adaptive congruences, not per-hop L328 deficit summing (one form
per WINDOW, height-degrading exactly as the door's no-go 1 forces), no
pd conditioning (the pd_pair route prices the consecutive-pd case with
a stronger engine on a narrower class; this is the unconditional
flank). H2 screen: H1-free, demand-side fragment, shared credit. Posed
probe: the falsifier sweep (exact integers) over the standing battery —
all anchor pairs with `m̃_0, m̃_W <= 31` at distances `W <= 64` in odd
seeds < 20,000; both sides of the telescope identity, the ceiling
display, carry-sign and ghost mutations (must fail exactly there), the
`m̃_0 = m̃_W` face against L328 at the K-dagger witnesses
`x_0 = 3, 23, 39, 5631` and the creature's word (periodic ⟹ the
`m_W = m_0` face — the ceiling must HOLD there, not exclude it); plus
the one-page referee of the (A.4) hypotheses at the reduced pair
(parity nonvanishing = carry positivity; gcd reduction rides the
cofactor law), the degenerate-face routing, and the `W >= x_min`
vacuity boundary. Gated on the same unminted import row as the
trichotomy route — no mint before the row and an independent
re-derivation.

## The bounded-arm map (navigation for L427(b)'s bounded-bank face; map grammar)

1. HELD — L379 THEOREM U + L577(D) (tiers read live): the hop identity
   and the anchor clock; everything below is stated in its coordinates.
2. HELD — L579(i),(vi) (tier 0): type rigidity (LTE ladder) and the
   exact bank telescope; buys the window form `Λ_W` and type-recurrence
   sparsity on any distinct-value orbit.
3. HELD — L580(a),(b) + the Evertse pass (tier 0; ineffective,
   divergence consumed at L29(i) only): finitely many low–low hops and
   low–low pairs per fixed distance; with the ESS/E–G count upgrade
   (import owed on that pass), at most `⌈M/2⌉²·A_0` low–low hops ever —
   finiteness where link 5 buys sizes.
4. GAP — the linear-forms import row minted as a claim (owner:
   [[g1_tower/L428_shared_break_ledger/routes/linear_forms_import_row/_index|linear_forms_import_row]];
   the same gate the trichotomy and pd_pair routes name).
5. GAP — the endpoint-bank window ceiling above proved as a claim
   (owner: this route's falsifier sweep, then the mint): deletes
   "bounded bank recurring at unbounded hop distance" as a FREE face —
   recurrence forces budget divergence at an explicit rate.
6. HELD (route-grade) — the two-run collapse above (import-gated like
   4): per-hop `d <= D*(M)` caps the depth any single bounded-bank hop
   carries; composed with 5, a bounded-bank return's budget must spread
   over `>= B/D*(M)` hops — the return cannot be depth-concentrated.
7. GAP — the churn conversion (owner: the demand_rate_law door's
   executor): the composition lemma turning "budget → ∞ along every
   `<= M`-bank return subsequence" plus per-hop depth caps into the
   door's currency without re-entering its two dead classes (this chain
   prices RETURNS, not exits; the flat family's `m' < m` decreasing
   bank is a return-side event the ceiling here does price). First
   check: state the composed statement for the wall's own family and
   find which link it stresses — if it slips through 1–6, the slippage
   IS the gap statement.

Sign-site of the path: carry positivity at every link (`Λ_W > 0`; the
S-unit nondegeneracy; the LTE site). Ghost: dies at links 2, 3, 5. The
composed warrant today is the held prefix 1–3; links 4–7 are the
ordered gap docket, link 4 the posed sub-problem of record.

## Divergent-side novelty (the completed sweep's verdicts for this route)

No published text prices binary-digit runs of orbit VALUES on
non-periodic 3x+1 trajectories, by any method; the run objects in print
are parity-word runs, and Rozier–Terracol's Appendix A (Lemma A.1 —
no paradoxical window with parity vector `1^q 0^{j−q}`, proved by
elementary manipulation, their own text noting the cyclic analogue
needed transcendence) is the PARITY-WORD shadow of the two-run
collapse, not the object: no digit reading of values, no depth ceiling,
no bank pricing. The per-hop two-log + Rhin shape on non-cycle windows
exists in print exactly once and conditionally (Rozier–Terracol §6,
under their stopping-time Conjecture 6.2); the 2-adic leg is absent
from the entire indexed literature. The route's unconditional,
identity-driven displays have no published relative; the
small-coefficient census grep (referee item (iv)) remains the one owed
check before novelty language.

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
