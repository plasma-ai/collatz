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
  the corner against NT. A density-2/9 candidate c survives the
  100,275-letter census with S0=906, but the proposed infinite
  inventory proof has a false gap-sum lemma. It is finite evidence,
  not an infinite law-affordable member. THEOREM V (candidate): the
  varying-pattern fixed-point form of the law -- any occurrence
  sequence with qL_sigma - D_sigma log2 3 - rho_j -> infinity forces
  infinite binary support; overlap-free codes (Thue-Morse, excess
  >= 5b/2 at b = 2^m) are INSIDE the reach, and the honest dividing
  line is bounded repetition demand, not bounded exponent.
tags: []
sources: []
status: open
created: 2026-07-30T00:07:18Z
updated: 2026-07-30T23:22:49Z
---

# spine_potential/L528_g2_prime_top_density_kill/leads/repetition_length_rigidity

[[spine_potential/L528_g2_prime_top_density_kill/leads/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/leads/repetition_length_rigidity/evidence/_index|evidence/]]: Machine evidence for the repetition-length rigidity lead: the law
on 97k real repetitions with a sharpness control firing on every
case; the enemy grammar's prefixes obeying the law with the exact
crossover table; the 8^j | x+5 form with saturation; the
member-family checks on four words; the early-square demo; the
scans of the four dead constructions; the density-wall windows;
and the candidate-member census (survivor_word.py: T-A no
early squares on the 100,275-letter prefix, guarded S0 = 906
affordability ranking on 78,401 stretches with 33 near-binding
exact checks, family membership, and the (F) gamma/rho closure).
The census uses guarded float ranking plus exact controls; every
driver exits 0 = green.

***

**Lead, tier 0 (author-recorded).** Rungs, per clause: this page's law,
corollary, and early-square kill lemma are **candidate proofs awaiting
adversarial audit** (the cited L11/L35 mechanisms retain their ledger
standing); the reach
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

**One face (pointer).** This law,
[[spine_potential/L528_g2_prime_top_density_kill/leads/escape_time_complexity_floor/_index|escape_time_complexity_floor]]'s
Theorem A with its envelope pigeonhole and Corollary B2, and the two-sided
repeat-excess theorem are **one face**: each is Proposition F of the tier-0
[[spine_potential/L528_g2_prime_top_density_kill/leads/collision_face_ceiling/_index|collision_face_ceiling]]
lead plus a choice of what to feed it; that lead records the face's exact
reach and its ceiling (Theorems CF/CG, Corollary CG′).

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
- **The pinch conjecture (heuristic, precisely posed).** Every `{1,2}/g≡1`
  word with 1-density < `2 − 1/(L3−1)` has unbounded parity repetition
  demand. The intended kill needs the stronger demand-minus-supply
  statement: unbounded `L(j−1) − log2 A(t)` over the word's stretches.
  The word c below is a serious finite challenge—its run-power demands
  are unbounded in the definition, while its entire 100,275-letter census
  is affordable at `S0=906`—but the proposed proof of its infinite
  affordability is invalid. The conjecture and its kill-consequence both
  remain open.
- **Test-relative honesty.** A bounded-demand member evades the law AS
  STATED (consecutive repetitions); it is not thereby realizable —
  non-consecutive recurrence arithmetic (L579/L580's face) is untouched by
  this page, and a WALL from a greedy 60k-backtrack search is evidence,
  never proof. **The wall's extrapolation is now scoped by the member
  below**: the search's proxy predicate (no large squares ANYWHERE,
  exponent < 5) is strictly stronger than law-affordability — late long
  squares can be affordable — so the wall's measurement stands at its own
  predicate. The density-2/9 candidate supplies finite counter-pressure,
  not an infinite counterexample.

## Candidate ceiling witness: a finite census and an open inventory

**The word.** With `P = B_3B_4`, `Q = B_4B_3` (`B_m = 10(110)^m`), the
{P,Q} code

> **c = PQQQPQPPPPPP · P³ Q P⁴ Q P⁵ Q P⁶ Q …**

— a machine-picked 12-code early-square-survivor start, then
arithmetic P-runs of strictly increasing length separated by single Q
defects. c's parity word is a `{1,2}/g≡1` d-word of 1-density exactly
2/9 < 0.29048 (NT margin gaining ≥ 19/53 bits per macroletter,
certificate `2^84 < 3^53`). At the level of the formal equality grammar
(not an orbit-realizability assertion), its anchor and H2 membership is
direct: if the scheduled anchor positions obey
`p_{i+1}=p_i+d_i+1` and `B_i=3d_i−2p_i`, then

> `B_i−B_{i+1}=5d_i+2−3d_{i+1} ≥ 1`

for every adjacent pair in `{1,2}²`. Thus anchor scores strictly decrease.
Inside the `i`th odd run the score drops by five per step, and its depth-one
point exceeds the next anchor score by

> `B_i−5(d_i−1)−B_{i+1}=7−3d_{i+1} ∈ {1,4}`.

Consequently every formal block has a depth-one pd point, while the next
anchor realizes positional clearance
`Q_i=3d_{i+1}−2∈{1,4}`: H2 holds at `V=1` in this grammar model. This
derivation is checked in `survivor_word.py` and consumes no conclusion of
the tier-0
[[spine_potential/L528_g2_prime_top_density_kill/leads/aggregate_clearance_is_ledger_visible/_index|aggregate-clearance lead]],
which is linked only to identify the family vocabulary. Hence c is a
candidate formal member of that joint NT∧H2 equality family and of its
fixed-length `{P,Q}` sub-family (the counting fence's page), but no positive
integer realization is asserted.

**Finite census A (computational evidence).** On the generated
100,275-letter prefix, c has no square of period `L > 25` starting at
`t ≤ L`. This does not establish the assertion for every prefix.

**Finite census B (computational evidence).** The same prefix has 78,401
maximal periodic stretches. Float values rank their deficits; the 33
stretches within a 50-bit guard of the proposed boundary are rechecked by the
exact certificate
`2^{L(j−1)+t} ≤ 2^{906}·3^{O_t}`. Thus `S0=906` is a guarded
finite-prefix result, attained near `t≈60,500`, not a theorem about every
stretch of the infinite word. The remaining 78,368 stretches are separated
from the boundary only by the stated floating-point guard.

**Why the proposed infinite proof fails.** (1) The marker
lemma: in any {P,Q} parity word, "010" occurs exactly at segment
boundaries (segments S3 = 10(110)³, S4 = 10(110)⁴; zeros are 3 apart
within a segment, 2 apart across a boundary), so a parity square of
period L ≥ 26 forces the segment-type word to repeat — with a REAL
one-unit edge slop (S3 is both prefix-11 and suffix-11 of S4; P and Q
differ at exactly parity positions {12,13} of the code), which is what
killed naive starts. (2) The claimed gap rigidity is false: strictly
increasing gaps do not make consecutive sums unique (`5+6+7=18`).
Therefore a code window with multiple defects is not classified by the filed
argument. The exact remaining obligation is a uniqueness theorem for the
particular quadratic defect-position sequence, including edge-slop windows;
the adjacent individual-gap comparison alone is insufficient. (3)
Within-run rigidity: inside P-runs the d-word is
(122212222)^g, 1-set at {0,4} mod 9, and {0,4}+ρ ≡ {0,4} (mod 9)
forces ρ ≡ 0 (mod 9) — long within-run periodicities are exactly the
run powers. (4) Inventory and budget: sub-code constants, run powers
P^g (demand 25(g−1)), defect-pair squares (demand ≈ 25g), edge-slop
variants — all at parity position ≈ 25g²/2 where the clock supply is
0.3594·g²/2 + O(g) bits, so the deficit is bounded; and every
period->25 item sits at `t ≫ L` in the observed prefix. Items not covered by
the failed multi-defect classification remain unproved.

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
`3^16 > 2^25`. The tested prefix of c is both sieve-clean and
law-affordable at the stated finite scope. No infinite conclusion follows.
Sieve-survivorship must never be read as law-affordability.

**Scope, stated loud.** c is NOT claimed realizable — realizability of
an infinite word by one positive integer is PF-H2⁻'s own subject. Nor is c
proved to defeat consecutive-repetition arithmetic at infinite depth: that
claim is the open inventory obligation above. The orbit-level O(log N / N)
density pinch on
bounded-depth pd times already excludes every fence-family word — c
included — as an actual orbit word; nothing here weakens that. What c
establishes at present is a demanding finite test case for instrument
inventory. The law's twin form is
sign-blind (the same affine composition runs at v_2(x−1)), so c's
evasion is twin-valid and no plus/twin separation is claimed. The L34
ghost is not a {P,Q} word (it fails the exact odd-step relation at its
first transition); the ghost duty is carried by the fence pages cited.
`evidence/survivor_word.py` is the census driver (T-A, guarded S0 = 906
ranking with 33 near-binding exact checks, family membership, and the
(F) γ/ρ closure), ~3 minutes, exit 0 on its finite checks.

## How to verify

`evidence/main.py` (stdlib only, exact `int`/`Fraction`, exit 0) runs four
legs, each printing its own numbers (count corrected of record: the page
previously advertised three — the pooled repair-regrade steward's fresh run
prints four headers and `EVIDENCE PASS: all four legs passed`):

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
4. `repair_controls.py` — the repair-wave controls (each rebuilt object
   failing its named predicate), run as the aggregate's fourth leg.

The reach-and-limits section is carried by two further standalone drivers
(each exits 0, printed output is the record): `family_and_evasion.py` — the
member-family checks on four words (schedule, L577(C), NT margins, the lift,
a completion each), the early-square demo, the occurrence scans of the four
dead constructions, and the search with its density-free control — and
`pinning.py` — the density-wall windows. No second implementation is claimed
without a filed driver.

## THEOREM V — the varying-pattern defect floor (the law's fixed-point form)

**Standing: tier 0, candidate proof awaiting adversarial audit.** The consumed
rows keep their own standing: L260 (tier 2) through THEOREM A's bound; I.1,
I.5, THEOREM A, and Lemma E0 of
[[spine_potential/L528_g2_prime_top_density_kill/leads/confinement_digit_ledger/_index|confinement_digit_ledger]]
(tier 0; Lemma E0 optional).

**Statement.** Let `ε` be an admissible unit-gap code with all `d_j ≥ 2`.
Suppose there are block positions `j_i`, periods `b_i ≥ 1` and exponents
`q_i ≥ 2` such that the blocks `[j_i, j_i + q_i b_i)` carry `σ_i^{q_i}`, where
`σ_i` is the block word on `[j_i, j_i + b_i)`. Write `D_i = Σ` depths of `σ_i`
and `L_i = D_i + b_i` (its parity length). If

  `q_i L_i − D_i·log_2 3 − ρ_{j_i} → +∞`

then `ν(W_ε)` has infinitely many nonzero binary digits; equivalently THEOREM
C's normalisation does not annihilation-stabilise; equivalently `Φ_j → ∞`
(I.6).

**Proof.** Suppose `ν = n` has finite support. By (0.1) and I.5, `n ≥ 1` is
*the* positive realizer of `W_ε`, so every `x_{N_j}` is a positive integer.

Fix `i` and drop the subscript. Let `x*` be the unique 2-adic integer whose
`T`-itinerary is `σ^∞`. It is the fixed point of the `σ`-block affine map
`x ↦ (3^{D}x + α)/2^{L}`, so `x* = −α/G` with `G = 3^{D} − 2^{L}` and `α ≥ 0`
integers, `G` odd. `G > 0` because `3^d > 2^{d+1}` for every `d ≥ 2` (9 > 8,
27 > 16), so the block profile is supercritical. Applying I.1 to the periodic
word `σ^∞` gives `x* = −1 − Σ_k q_k` with `Σ_k q_k ≤ 4`, hence
`|x*| = α/G ≤ 5`.

The realizer's orbit and `x*` share their first `qL` parities, and two 2-adic
integers with the same length-`ℓ` parity word are congruent mod `2^ℓ`. Hence
`2^{qL}` divides `x_{N_j} − x*` in `Z_2`; multiplying by the odd `G`,
`2^{qL}` divides the **integer** `G·x_{N_j} + α`. That integer is nonzero:
`σ` contains at least one odd step, so `α > 0` and `x* < 0 < x_{N_j}`.
Therefore

  `G·x_{N_j} + α ≥ 2^{qL}`,  i.e.
  `x_{N_j} + 5 ≥ x_{N_j} + α/G ≥ 2^{qL}/G > 2^{qL}/3^{D}`.

Against Lemma E0's `x_{N_j} + 5 ≤ 2e²(n+1)2^{ρ_j}` this gives
`qL − D·log_2 3 − ρ_j ≤ log_2(2e²(n+1))` for every `i`, contradicting the
hypothesis. ∎

**Lemma E0 is a convenience, not a dependency.** With THEOREM A's own cruder
bound `x_{N_j} + 5 ≤ 3(n+1)(3/2)^{D_j}` the same proof gives the unsharpened
criterion `qL − D·log_2 3 − D_jλ → +∞`.

**Why it is strictly stronger than the filed forms.** THEOREM A takes `σ` =
one zero block; THEOREM E sharpens its budget; the pattern-occurrence
strengthening allows any **fixed** `σ` with `q → ∞`, absorbing
`log_2(δ_σ + α_σ)` into a constant. THEOREM V lets `σ` **vary** and pays that
constant explicitly as `D_σ·log_2 3`. Hence `Z ⊊ Z′ ⊊ V`. The `q = 1` case is
vacuous, as it must be: `L_σ − D_σ·log_2 3 < 0` always, since `D_σ ≥ 2b_σ`
forces `L_σ = D_σ + b_σ ≤ (3/2)D_σ < D_σ·log_2 3`. And THEOREM V's excess
equals this page's law's demand excess term by term under the sharp supply
`ρ` — the two are one instrument; the contribution is the
varying-`σ` statement with its cost paid explicitly, not a new bound.

**The corollary that matters: overlap-free codes are not out of reach.** For
the Thue–Morse code `d_j = 2 + t_j` and `b = 2^m`,
`s_2(b+i) = s_2(2b+i) = 1 + s_2(i)` for `0 ≤ i < b`, so
`t_{b+i} = t_{2b+i} = 1 − t_i` and the blocks `[b, 3b)` carry a square of
period `b` blocks. Using `S_{2n} = n`:

  `D_σ = 5b/2`,  `L_σ = 7b/2`,  `D_b = 5b/2`,  `ρ_b = (5b/2)λ − b`,

so the excess is `2L_σ − D_σ(1+λ) − ρ_b = b(11/2 − 5λ) ≥ 5b/2` using the
corpus's own enclosure `λ < 3/5` (certified by `3^5 < 2^8`). It diverges, so
the Thue–Morse code, its complement, all their shifts and all their finite
perturbations lie in `V`. Exact contradiction certificate, from the code data
with no floats (`n + 1 ≥ 2^{2L_σ}/(3G_σ(3/2)^{D_b})`): `b = 8 → n+1 ≥ 2^{~12}`;
`b = 32 → 2^{~49}`; `b = 128 → 2^{~201}`. Bounded repetition *exponent*
(overlap-freeness) therefore does not fence this mechanism off; the honest
dividing line is bounded repetition **demand** (`qL_σ − D_σ·log_2 3 − ρ_j =
O(1)` over all occurrences), whose ground is certified nonempty — with a
2-automatic witness — on
[[spine_potential/L528_g2_prime_top_density_kill/leads/carry_nonstabilisation_principle/_index|carry_nonstabilisation_principle]].

**Weld (the collision face).** THEOREM V is a subinstrument of the
equal-factor collision face. Its excess at an occurrence is literally the
collision score at `(s,t,M) = (j, j+b, (q−1)b)` (RC1 on
[[spine_potential/L528_g2_prime_top_density_kill/leads/collision_face_ceiling/_index|collision_face_ceiling]]),
so `V` fires only where `E(d) = ∞`. The `λ` on this page means `log₂(3/2)`;
the printed `ρ_b = (5b/2)λ − b` and excess `b(11/2 − 5λ)` convert to
`(5b/2)log₂3 − 7b/2` and `b(21/2 − 5log₂3)` under `log₂3 = 1 + λ`, and the
inequality `≥ 5b/2` is `2^8 > 3^5`. There is no arithmetic conflict between
this page and `collision_face_ceiling`'s Corollary CG′: CG′ says the face is
silent on the nonempty `E < ∞` stratum, not that it is silent on Thue–Morse.

**Evidence.** `evidence/bounded_demand_sharp.py` (this page: the sharp-supply
demand profiles — Thue–Morse excess doubling at every `b = 2^m` — and the
bounded-demand search whose finds are mid-density low-repetition codes at
1-density ≈ 0.31; output `evidence/bounded_demand_sharp_report.txt`), and the
sibling lead's `evidence/converge_independent_check.py` §E (the square
identity for `m = 1…11`; the block data; the divisibility `2^{2L} | Gx + α`
on honest least realizers of `σσ` at `b = 2, 4, 8`; the excess enclosure; the
contradiction certificate).

## Scope, stated loud

This is a statement about **parity words with long consecutive block
repetitions**. It says nothing about non-consecutive recurrences — L579/L580's
territory, whose surviving face is explicitly *sparse non-consecutive
recurrence* — and it does not bound clearances, does not constrain the mantissa
stream, and is not a G2′ kill. It removes one enemy family from the H2 design
space and names the currency the survivors must be priced in.
