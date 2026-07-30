---
name: spine_potential/L528_g2_prime_top_density_kill/leads/repetition_length_rigidity
desc: |
  Lead: repetition-length rigidity on the H2 face -- the finite,
  effective form of L11(3)'s mechanism: j consecutive copies of a
  parity block of length L force 2^{L(j-1)} | x_{k+L} - x_k. Refutes
  the aggregate-clearance obstruction record's aperiodic enemy
  grammar as an infinite object, kills every equality-corner member
  with unbounded early squares, and re-aims the H2 enemy design
  space into word complexity, where a measured density wall pinches
  the corner against NT. The law's reach has an explicit ceiling:
  the law-affordable member c (density 2/9, sieve-clean, entire
  repetition inventory affordable past seed 906 bits) — the pinch
  conjecture's kill-consequence reading is false as posed and must
  be demand-minus-supply-relative to carry a kill.
tags: []
sources: []
status: open
created: 2026-07-30T00:07:18Z
updated: 2026-07-30T15:29:00Z
---

# spine_potential/L528_g2_prime_top_density_kill/leads/repetition_length_rigidity

[[spine_potential/L528_g2_prime_top_density_kill/leads/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/leads/repetition_length_rigidity/evidence/_index|evidence/]]: Machine evidence for the repetition-length rigidity lead: the law
on 97k real repetitions with a sharpness control firing on every
case; the enemy grammar's prefixes obeying the law with the exact
crossover table; the 8^j | x+5 form with saturation; the
member-family checks on four words; the early-square demo; the
scans of the four dead constructions; the density-wall windows;
and the law-affordable member census (survivor_word.py: T-A no
early squares on the 100k prefix, the S0 = 906 affordability
certificate on every near-binding stretch, family membership, the
(F) gamma/rho closure). Exact int/Fraction, stdlib only; every
driver exits 0 = green.

***

**Lead, tier 0 (author-recorded).** Rungs, per clause: the law, its corollary
and the early-square kill lemma are **proved statements** (the lemma at
candidate-proof strength) with exact-integer certificates; the reach
measurements (four dead constructions, the density wall) are **computational
evidence**; the currency judgment and the pinch conjecture are **heuristic**,
labelled where they appear. No tier is asserted: nothing here has been through
an independent pass.

## The law

Let `x` be a positive integer whose shortcut-`T` orbit (`T(x) = (3x+1)/2` at odd
`x`, `x/2` at even) has, from time `k`, parity word `w^j` — `j` consecutive
copies of a block `w` of length `L` with `O` odd letters. Then

> **`2^{L(j−1)}` divides `x_{k+L} − x_k`.**

Hence either `x_{k+L} = x_k` (the orbit is a period-`L` cycle) or
`L(j−1) ≤ log₂|x_{k+L} − x_k| ≤ log₂ max(x_k, x_{k+L})`. On a divergent orbit
values are pairwise distinct (consumed: L29(i); L29 is stated for the charter
map `C`, and the transfer is the orbit inclusion — every shortcut-`T` iterate
is a `C`-iterate, so a divergent `T`-orbit makes the `C`-orbit unbounded,
hence divergent, hence pairwise distinct, hence the `T`-subsequence pairwise
distinct), so the second alternative always applies.

**Proof.** On the repetition every `L`-step passage is the *same* affine map
`φ(y) = (3^O y + c_w)/2^L`, so the consecutive differences
`D_m = x_{k+mL} − x_{k+(m−1)L}` satisfy `D_{m+1} = (3^O/2^L)·D_m` and therefore
`D_m = (3^O/2^L)^{m−1}·D_1`. Each `D_m` is a difference of integers, and `3` is
odd, so `2^{L(m−1)} | D_1` for every `m ≤ j`; take `m = j`. ∎

**Sharp form when `|3^O − 2^L| = 1`.** Then the affine fixed point is an integer
and the shifted value is multiplied exactly: for `w = 110` (`O=2, L=3, c=5`,
fixed point `−5`), `x + 5 → (9/8)(x+5)` exactly, so

> word from `t` is `(110)^j` ⟺ (given the parities) `8^j | x_t + 5`,

i.e. `log₂(x_t + 5) ≥ 3j`. For `w = 10` (`O=1, L=2, c=1`, fixed point `+1`),
`x − 1 → (3/4)(x−1)` exactly.

**Standing against the corpus (cite, do not re-mint).** The mechanism is filed
and proved: [[g2_divergence/b1/L11_divergent_aperiodic_parity/_index|L11]](3) —
an eventually periodic parity word with an expanding block is realized by no
positive orbit whatsoever, tier 1, its proof carrying the explicit iterate bound
`m = v₂(s₀)+1` — and [[g2_divergence/b2/L35_periodic_itinerary_rigidity/_index|L35]],
which records the 2-adic valuation drop along a repeated affine block as *the
template for every itinerary-forces-orbit argument in the area*. This page adds
only the finite, coordinate-free, effective statement and its consequences; it
mints nothing.

**Map-convention honesty.** L11 is stated for the charter map `C`
(`n → 3n+1` at odd `n`, `n/2` at even); the law above is the shortcut-`T` form,
which is the convention of L577/L578 and of this shell. The affine-composition
argument is convention-blind — it uses only that each pass through a fixed parity
block is one fixed affine map with denominator a power of two, which is L35's
"template" language — but the citation is therefore to L11's **mechanism**, not
to its literal statement. The `T`-form proof is given in full above precisely so
that nothing rides on a cross-convention transfer.

## What it kills

**The aperiodic enemy grammar of the aggregate-clearance obstruction record (`aggregate_clearance_is_ledger_visible`, this ladder) has no
infinite honest realization.** That grammar (`g_i = 1`; `d_i = 2` except
`d_i = 1` at positive powers of two) contains, between the exceptional indices
`2^k` and `2^{k+1}`, a run of `j_k = 2^k − 1` consecutive copies of the single
block `110`. The law demands `log₂(x_{t_k}+5) ≥ 3(2^k − 1)` at the run's start,
while both grammar blocks satisfy `x' + 7 ≤ (9/8)(x + 7)`, so
`log₂(x_{t_k}+5) ≤ log₂(x_0+7) + 2^k·log₂(9/8) < log₂(x_0+7) + 0.17·2^k`
(certificate `9^100 < 8^100·2^17`). Three bits demanded per block against
`< 0.17` supplied: `2.83·2^k < log₂(x_0+7) + 3` fails for every fixed seed at
large `k`.

Effective form: a seed of `S` bits abandons the grammar by an explicitly
computed block index — `S = 64 → 2^5 = 32`; `S = 1024 → 2^9 = 512`;
`S = 10^6 → 2^19 = 524288` (both the decimal-constant and the pure-integer
crossover computations agree).

**No conflict with finite-prefix realizability.** Every finite prefix *is*
honestly realizable (the parity-cylinder completion mechanism, already recorded
on L428's ladder at `uniform_flat_run_law` and `schedule_level_insufficiency`),
because the cylinder pays ~3 seed bits per block while the longest run inside
`n` blocks is only ~`n/2`. Measured on minimal cylinder seeds, the rigidity is
**saturated, not slack**: at `n = 8…512` blocks, `v₂(x_t+5)` is
`9, 21, 45, 96, 190, 383, 768` against demands `9, 21, 45, 93, 189, 381, 765` —
a margin of at most 3 bits at 1,562-bit values. The enemy's cylinder spends
essentially its whole 2-adic budget on this one repetition.

## The corollary that re-aims the face

On a bounded-depth divergent orbit, `log₂ x_t ≤ log₂(x_0+4) + (L3−1)·O_t`, so a
repeated segment occupying `[t, t+M)` satisfies

> `M ≤ log₂(x_0+4) + (L3−1)·t + O(L)`, with `L3−1 < 0.585`
> (certificate `3^1000 < 2^1585`):

**no single block may repeat consecutively across more than a `0.585` fraction
of the elapsed timeline.** The low-complexity H2 enemies — those whose word
spends a positive-density stretch inside one repeated block above that fraction
— are therefore dead by elementary means, and the surviving family is the
high-word-complexity one.

**Heuristic (labelled, not proved).** The live currency on this face is word
complexity rather than clearance. The same constant appears on the other side of
that lane: [[g2_divergence/L544_deep_funnel_single_inequality/_index|L544]](c)'s
complexity floor `p_w(N) > 1.7095(N − log₂ y*)`, whose `1.7095` is — per
L544's own row — the four-decimal floor of `1/(L3−1)` (the row brackets
`1.7095 < 1/(L3−1) < 1.7096` and declines the literal decimal equality), the
reciprocal of the constant here. L544 is tier 0 at recorded standing and
carries rider (e) — no consumer may spend its margins until the source repair
re-mints — and this page reaches the same currency without touching it, so the
lane is enterable while L544 stays quarantined. That floor now has an in-tree
proof, free of L544(e)'s rider and in a sharper constant-free form:
[[spine_potential/L528_g2_prime_top_density_kill/leads/escape_time_complexity_floor/_index|escape_time_complexity_floor]]
gives `p_w(N) ≥ τ(N)` with `τ(N)` the escape time to height `2^N`, of which
the `1.7095` slope is the maximal-growth-rate case.

## Reach and limits of the law (measured, not assumed)

The law's reach over the H2 equality corner — the member family of the
`aggregate_clearance_is_ledger_visible` lead on this ladder: any d-word over
`{1,2}` with `g ≡ 1` and 1-density below `2 − 1/(L3−1)` (= 0.29047…) is a
joint NT∧H2 equality model — was measured with an exact occurrence scanner
(every maximal periodic stretch `(t, L, j)` of the parity word; demand
`L(j−1)` bits against the certified supply rate; brackets
`0.5849 < L3−1 < 0.585` by integer certificate, upper bound for kills, lower
for evasions).

- **Early-square kill lemma (candidate proof).** Any member's parity
  odd-density is ≤ 2/3 termwise, so the supply rate is ≤ 0.39 bits/step; a
  square `w²` at parity position `t ≤ |w| = L` has excess ≥ `0.22·L − c`.
  **A member word with unbounded early squares — in particular unbounded
  prefix squares — is realized by no positive orbit.** This kills every
  characteristic-type arrangement: the characteristic Sturmian member (slope
  `√5−2`) has prefix squares at parity `L = 47, 94, 843, 1686, 15127` with
  excess growing to 3,831 bits.
- **Four constructions dead, one instructively.** The dossier's enemy (N2's
  kill, excess 3,750 bits and growing); the characteristic Sturmian (above);
  a naive morphic candidate (`0↦0100, 1↦0000` — its own inflation
  manufactures 4-powers, `σ²(1) = (σ(0))⁴`, excess 17,552 bits); and a
  square-free-coded word (Thue source through the suffix-nested code
  `221/2221/22221`) — the source is square-free by exact check, yet source
  NEAR-squares `uXu` right-align through the suffix-nested images into
  genuine parity squares of period 11,264 (excess 2,881 bits). The last is
  recorded as a machine refutation of the naive synchronization argument:
  source square-freeness does NOT bound image demand under suffix-nested
  block codes — and the family's own block code `110/10` is suffix-nested.
- **The density wall (computational evidence).** A parity-level backtracking
  search for bounded-demand members (no square of period > 12, exponent < 5
  at small periods, density window enforced): with the density window OPEN
  it finds bounded-demand words immediately (a found word at 1-density
  0.3317 carries max demand 22 bits over its whole 3,202-step parity
  prefix); under the NT window it WALLS — every window up through
  `[0.295, 0.310]` walls at 60k backtracks, `[0.310, 0.340]` finds
  instantly. **Empirically, bounded-demand members start near density ~1/3
  while NT requires < 0.29047: the two constraints did not overlap at any
  tested parameter.**
- **The pinch conjecture (heuristic, precisely posed — consequence
  ADJUDICATED, see the law-affordable member below).** Every `{1,2}/g≡1`
  word with 1-density < `2 − 1/(L3−1)` has unbounded parity repetition
  demand. The literal statement is TRUE on the explicit member c below
  (its run-power demands `25(g−1)` are unbounded) — **and toothless
  there**: the unbounded demands sit where the orbit supply has already
  outgrown them, so the intended kill-consequence ("this law alone
  kills the ENTIRE equality corner as infinite honest realizations")
  is **FALSE** — c is an infinite corner member the law rejects at no
  sufficiently large seed. The conjecture carries a kill only if
  re-posed demand-MINUS-SUPPLY-relative (unbounded `L(j−1) − log2 A(t)`
  over the word's stretches), and in that form it is OPEN with c as
  the first mandatory test case. The constraint tree is finitely
  branching, so the infinite-member question is equivalent to all
  finite lengths being legal (König) — and the sieve tree's
  infinitude is now settled constructively (below).
- **Test-relative honesty.** A bounded-demand member evades the law AS
  STATED (consecutive repetitions); it is not thereby realizable —
  non-consecutive recurrence arithmetic (L579/L580's face) is untouched by
  this page, and a WALL from a greedy 60k-backtrack search is evidence,
  never proof. **The wall's extrapolation is now scoped by the member
  below**: the search's proxy predicate (no large squares ANYWHERE,
  exponent < 5) is strictly stronger than law-affordability — late long
  squares are affordable — so the wall's measurement stands at its own
  predicate, and its reading as "the law's reach covers all densities
  below 0.29047" does not: a density-2/9 law-affordable member exists.

## The law's reach has an explicit ceiling: the law-affordable member

**The word.** With `P = B_3B_4`, `Q = B_4B_3` (`B_m = 10(110)^m`), the
{P,Q} code

> **c = PQQQPQPPPPPP · P³ Q P⁴ Q P⁵ Q P⁶ Q …**

— a machine-picked 12-code early-square-survivor start, then
arithmetic P-runs of strictly increasing length separated by single Q
defects. c's parity word is a `{1,2}/g≡1` d-word of 1-density exactly
2/9 < 0.29048 (NT margin gaining ≥ 19/53 bits per macroletter,
certificate `2^84 < 3^53`), every anchor pd, H2 at V = 1 — a full
member of the joint NT∧H2 equality family
([[spine_potential/L528_g2_prime_top_density_kill/leads/aggregate_clearance_is_ledger_visible/_index|aggregate_clearance_is_ledger_visible]])
and of its fixed-length {P,Q} sub-family (the counting fence's page).

**Claim A (sieve leg; candidate proof + machine check to 302,400
letters).** c's parity word has NO square of period L > 25 starting at
t ≤ L. Hence every code prefix of c is an early-square survivor: the
survivor tree is infinite by explicit branch, the König step above
discharged constructively.

**Claim B (law leg; candidate proof + machine check).** There is a
finite S0 (the census measures S0 = 906 bits, attained near
t ≈ 60,500) such that EVERY maximal periodic stretch (t, L, j) of c
satisfies `L(j−1) ≤ S0 + log2 A(t)`, `A(t) = 3^{O_t}/2^t`, with
exact-integer certificate `2^{L(j−1)+t} ≤ 2^{S0}·3^{O_t}` on every
near-binding stretch — identical S0 at the 100k and 300k horizons,
per-bucket worst deficits rising to 904.99 bits (t ≈ 60.5k), turning,
and flipping sign (−131 bits at t ≈ 265k): every new repetition past
t ≈ 240k is affordable outright, matching the design arithmetic
(deficit ≈ 25g − 0.1797g², maximal near g = 70, negative past
g = 139). Since on a divergent realization
`log2 x_t = log2 x_0 + log2 A(t) + log2 P̃` with `P̃ ≥ 1` exactly
(L325's ledger), every demand of the law is AFFORDABLE for every seed
with `log2 x_0 ≥ S0`: **the law rejects no sufficiently large seed as
a realizer of c — the strongest currently-filed word-arithmetic
instrument on this ladder admits an explicit infinite equality-corner
word.**

**Why c works (proof architecture, candidate rung).** (1) Marker
lemma: in any {P,Q} parity word, "010" occurs exactly at segment
boundaries (segments S3 = 10(110)³, S4 = 10(110)⁴; zeros are 3 apart
within a segment, 2 apart across a boundary), so a parity square of
period L ≥ 26 forces the segment-type word to repeat — with a REAL
one-unit edge slop (S3 is both prefix-11 and suffix-11 of S4; P and Q
differ at exactly parity positions {12,13} of the code), which is what
killed naive starts. (2) Gap rigidity: the defect gaps strictly
increase, so sums of consecutive gaps never repeat — a code window
holding ≥ 2 defects in its left copy would repeat one; single-defect
windows ARE periodic (the defect-pair squares, present by
construction). (3) Within-run rigidity: inside P-runs the d-word is
(122212222)^g, 1-set at {0,4} mod 9, and {0,4}+ρ ≡ {0,4} (mod 9)
forces ρ ≡ 0 (mod 9) — long within-run periodicities are exactly the
run powers. (4) Inventory and budget: sub-code constants, run powers
P^g (demand 25(g−1)), defect-pair squares (demand ≈ 25g), edge-slop
variants — all at parity position ≈ 25g²/2 where the clock supply is
0.3594·g²/2 + O(g) bits, so the deficit is bounded; and every
period->25 item sits at t ≫ its period, so never early past the
machine-checked start.

**The sieve is not the law (standing correction).** The early-square
sieve (kill iff a period-L square starts at t ≤ L) is the reach of the
early-square KILL LEMMA above, not of the law: on this family the
law's true supply is the clock (≈ 0.0144 bits/letter), so at seed S it
kills every square of period `L > (S + 0.0144t)/(1 − 0.0144)` — at
t = 10^5 roughly 66× more than the sieve. The survivor tree therefore
mixes law-dead branches with law-affordable ones: every P-padded tail
(`PQQQPQ P^k`, k → ∞) is sieve-clean yet realized by NO positive
integer — divergent horn: demand 25(k−1) beats S + 0.3594k + log2 P_∞
at an explicit k (k = 4 at S = 64); bounded horn: a bounded positive
orbit is eventually periodic with a subcritical cycle word, while
every rotation of P^∞ has (O, L) = (16k, 25k), supercritical by
`3^16 > 2^25`. c, by contrast, is BOTH sieve-clean AND law-affordable.
Sieve-survivorship must never be read as law-affordability.

**Scope, stated loud.** c is NOT claimed realizable — realizability of
an infinite word by one positive integer is PF-H2⁻'s own subject; this
member defeats ONE instrument (consecutive-repetition arithmetic at
word level). The orbit-level O(log N / N) density pinch on
bounded-depth pd times already excludes every fence-family word — c
included — as an actual orbit word; nothing here weakens that. What c
establishes is instrument-inventory information: an out-(ii) killer
must consume MORE than word data + consecutive-repetition arithmetic —
exactly the counting fence's barrier line ("one fixed integer at
unbounded precision — the value side"), now with the last word-level
mechanism on this ladder fence-crossed. The law's twin form is
sign-blind (the same affine composition runs at v_2(x−1)), so c's
evasion is twin-valid and no plus/twin separation is claimed. The L34
ghost is not a {P,Q} word (it fails the exact odd-step relation at its
first transition); the ghost duty is carried by the fence pages cited.
`evidence/survivor_word.py` is the census driver (T-A, the S0 = 906
certificate with near-binding exact checks, family membership, and the
(F) γ/ρ closure), ~3 minutes, exit 0 = green.

## How to verify

`evidence/main.py` (stdlib only, exact `int`/`Fraction`, exit 0) runs three
legs, each printing its own numbers:

1. `repetition_law.py` — every odd seed `< 4000`, all block lengths `L ≤ 6`:
   **97,337 consecutive repetitions, zero law violations**, the affine
   composition independently checked on each, and a sharpness control that must
   fire on every case (`2^{Lj}` fails to divide in 97,337/97,337 — the exponent
   `L(j−1)` cannot be raised).
2. `enemy_refutation.py` — the enemy's finite prefixes obey the law at
   `n = 8…256` blocks; the exact `(x+1)`-clock recursions; the demand/supply
   crossover table.
3. `sharpened.py` — the inequality-free `8^j | x_t + 5` form, the saturation
   measurement to `n = 512`, and the crossover computed twice (decimal constant
   and pure integer comparison) as a mutual control.

The reach-and-limits section is carried by two further standalone drivers
(each exits 0, printed output is the record): `family_and_evasion.py` — the
member-family checks on four words (schedule, L577(C), NT margins, the lift,
a completion each), the early-square demo, the occurrence scans of the four
dead constructions, and the search with its density-free control — and
`pinning.py` — the density-wall windows. An independent second
implementation (different seeds, different corpus: all seeds < 3000, L ≤ 7,
132,516 repetitions, sharpness 132,516/132,516) reproduced the law, the
`8^j | x_t + 5` biconditional both directions, and all three N2 crossovers
by pure-integer comparison.

## Scope, stated loud

This is a statement about **parity words with long consecutive block
repetitions**. It says nothing about non-consecutive recurrences — L579/L580's
territory, whose surviving face is explicitly *sparse non-consecutive
recurrence* — and it does not bound clearances, does not constrain the mantissa
stream, and is not a G2′ kill. It removes one enemy family from the H2 design
space and names the currency the survivors must be priced in.
