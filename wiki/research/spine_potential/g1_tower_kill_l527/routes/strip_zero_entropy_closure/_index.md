---
name: research/spine_potential/g1_tower_kill_l527/routes/strip_zero_entropy_closure
desc: |
  Strip closure at zero entropy: would deliver that no DIV*-and-H1
  word with O(log N) margin and zero factor entropy has a
  positive-integer realization, upgrading the W-star kill to a
  class statement; residual: the entropy cell h(1+c) >= 1. VERDICT
  OF RECORD: the displayed proof shape is REFUTED (S_N <= N/3
  lacks a P-floor; the defect is inhabited), but the route stays
  open and the would-deliver is not withdrawn: the repair restates
  the step at the complexity address. Lead language.
tags: []
sources: []
status: open
created: 2026-07-30T22:46:36Z
updated: 2026-10-07T20:40:06Z
---

# research/spine_potential/g1_tower_kill_l527/routes/strip_zero_entropy_closure

[[research/spine_potential/g1_tower_kill_l527/routes/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/strip_zero_entropy_closure/evidence/_index|evidence/]]: Exact-integer drivers, stdlib only, exit 0 = green:
strip_gap_probe.py checks the inhabited defect (the greedy strip
word's endpoint band, minimal recoveries, decreasing anchor
scores, positive clearances, finite DIV* floors, and the direct
failure of the route inference S_N <= N/3);
strip_complexity_quadratic.py checks THEOREM Q's finite shadow;
wf_skeleton_probe.py and h1_derivation carry the W_F skeleton's
probe and its candidate H1 proof.

***

**Status: open. Tier 0 — a candidate corollary, not a claim of record.
Consumed at live tiers: L601 (tier 0), L577 (tier 1); the exclusion law
is a candidate proof on the demand-law flank of
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/band_to_digit_transfer/_index|band_to_digit_transfer]],
into which height_complexity_collision was folded (its audit is this
route's standing gate, and L260(T1), tier 0, is consumed inside it); an
independent re-review recorded there on 2026-10-02 found the firing
condition and the exclusion law refutation-failed and assigned no
tier.** Correction (2026-10-07): this paragraph and the carrier note
below named the exclusion law's carrier as height_complexity_collision,
a folded stub, and contradicted each other on whether the band-to-digit
page's law is the one that fires; it is that page's demand-law flank.

## Would-deliver

> For every w in DIV* ∧ H1 with c(w) = limsup_N margin_N/log2(N+2) < ∞
> and factor entropy h(w) = lim_K log2 p_w(K)/K = 0: the seed ν(w) has
> no positive-integer realization (TIF*'s conclusion on w).

One stroke closes the entire zero-entropy critical strip — every
rotation-coded, substitutive, or quasi-Sturmian schedule at critical
density — converting the W-star kill
([[research/spine_potential/g1_tower_kill_l527/leads/pd_ladder_and_h1_reach/_index|pd_ladder_and_h1_reach]])
into the instance of a class statement. The strip residual is then
exactly the entropy cell h(1+c) ≥ 1, which is REAL and inhabited (the
W_S enemy on
[[research/spine_potential/g1_tower_kill_l527/leads/transfer_gap_complement_atlas/_index|transfer_gap_complement_atlas]]).

## Proof shape (one page, composition of filed instruments)

**REFUTED AS DISPLAYED — read the verdict of record below before
consuming any step.** The `S_N ≤ N/3` inference is not available from
this route's one-sided hypothesis (the defect, its inhabited
counterexample, and the surviving repair direction are the next
section's content). Kept as the route's original shape for the repair
to aim at.

A realizer M has x_N = P_N(M + S_N) with S_N ≤ N/3 (L601's cylinder
identity), so Φ(N) = 2^{C_0}(N+2)^c(M + N/3) + 1 is a nondecreasing
height envelope with log2 Φ(N) ≤ (c+1)·log2(N+2) + C_1(M). DIV* gives
pairwise-distinct orbit values. The exclusion law fires as soon as
2^K + 2 > Φ(p_w(K)); with h = 0, log2 p_w(K) = o(K), so
log2 Φ(p_w(K)) = o(K) + O_M(1) < K for all large K. Obligations, stated:
the exclusion law's audit (that lead's gate), Fekete for the existence
of h (classical), the envelope line (elementary).

## Verdict of record

**Refuted-as-proof at the displayed step, NOT disproved — a verdict plus a
repair direction, not a new claim. Tier-0 labels; the route stays open and
its would-deliver is NOT withdrawn.**

> **Defect of record (candidate proof of refutation, tier 0, own chain).** The
> route's proof shape asserts "a realizer `M` has `x_N = P_N(M + S_N)` with
> `S_N ≤ N/3` (L601's cylinder identity)". That inference is not available from
> the route's own hypothesis. `S_N` increments only at odd steps, by
> `2^k/3^{O_k+1} = 1/(3P_k)`, so `S_N ≤ N/3` requires `P_k ≥ 1` at the odd
> steps; the route's hypothesis `c(w) = limsup_N margin_N/log₂(N+2) < ∞` is a
> one-sided UPPER bound on `P_N` and supplies no floor. The envelope
> `Φ(N) = 2^{C_0}(N+2)^c(M + N/3) + 1` therefore does not follow, and the whole
> firing step rests on it.
>
> **The defect is inhabited on the route's own terrain.** Take `w`: one `1`,
> then for each `j ≥ 4` repeat `j` times [append `0^j`, then append the least
> `d ≥ 1` returning `P` to `[1, 3/2)`]. Then `1 ≤ P < 3/2` at every recovery
> endpoint, so `limsup_N log₂P_N/log₂(N+2) = 0` (the route's strip, at `c = 0`);
> `1/(3P_k) > 2^{j+1}/9` at each post-run odd step gives `S ≥ (j−1)2^j/9`
> before stage `j`'s first run and `H = P(1+S) ≥ (j−1)/9 → ∞` at its exits, so
> DIV* holds; minimality gives `5j/3 − 1 < d ≤ 2j`, hence consecutive anchor
> scores `B' − B = 3d' − 5d − 2j' < 0` for `j ≥ 4` (every anchor is pd, L577(B))
> and clearance `Q = 3d' − 2j' > 3j' − 3 → ∞` (H1 in the TENDING form,
> L577(E)); after stage `K` every run exceeds `K`, so `p_w(K) = O(K³)` and the
> factor entropy is 0. Yet by the end of stage `j`, `H ≥ 2j·2^j/9` with
> `N = O(j³)`, so `H*` is superpolynomial and `S_N > N/3`.
>
> **Scope, loud.** No integer realization is exhibited, so TIF* on the strip is
> NOT refuted — only the displayed proof, and only at this step.

**The repair to prefer.** The two repairs the defect suggests locally —
strengthen to a two-sided margin `|log₂P_N| = O(log N)`, or to polynomial
`H*` outright — both SHRINK the route to a class
[[research/spine_potential/g1_tower_kill_l527/leads/positional_height_complexity_fence/_index|positional_height_complexity_fence]]'s
Corollary 3 already covers, so they cost the route its reason to exist.
Prefer the non-shrinking repair:

> **Restate the route's proof step as (F) at the complexity address.** The
> route's content is "zero factor entropy + this margin class ⟹ (F)", after
> which the fence's THEOREM 1 (not an envelope) does the killing. On the very
> witness that breaks the envelope step, (F) still holds: measured on prefixes
> through stage 48 (`N = 102 989`), `p_w(K) ≈ 0.13·K^{5/2}` against
> `log₂H*_w(N) ≈ 1.03·N^{1/3}`, giving
> `log₂F(K) = −3.157, −5.724, −7.776, −10.553, −13.396, −16.124, −19.074,
> −25.412, −31.685` at `K = 8..48` — falling, so the witness lies in `C_fire`
> and the route's CONCLUSION on it is recovered by THEOREM 1 directly.
>
> **Knife-edge, discharged.** THEOREM Q (this route's "Complexity of the
> witness" section below) proves `p_w(K) = O(K²)` — the greedy recovery
> lengths are a two-arc rotation coding (Sturmian mechanism), which caps the
> per-stage window count at `2m` — so
> `log₂F_w(K) ≤ 3.05K^{2/3} − K + O(log K) → −∞` by proof. The witness lies
> in `C_fire` at candidate-proof rung, the critical face is cleared by a full
> power `K^{1/3}`, and the earlier measured bracket (`5/2 ≤ exponent ≤ 3`,
> local exponents `2.637 → 2.165`) is superseded: the asymptotic order is
> `K²` and the `0.13·K^{5/2}` fit was a transient. The route's conclusion on
> its own counterexample is therefore recovered by the fence's THEOREM 1
> (conditional on the exclusion-law rung, as every (F)-kill is) with no
> measurement left in the chain.

**Open, claim-sized (a separable sub-problem, not this route's next increment).**
Does `p_w(K) = 2^{o(K)}` together with the one-sided margin condition imply
(F)? A proof repairs the route without shrinking it; a counterexample (a
zero-entropy one-sided-strip DIV*∧H1 word with `liminf F > 0`) delimits the
strip residual exactly. THEOREM Q settles the witness, not the class.

Evidence: `evidence/strip_gap_probe.py` (13 checks, zero failures) — the
witness's exact endpoint band and minimal recoveries, strictly decreasing
anchor scores, positive clearances with the stage-minimum tail rising,
finite DIV* floors, and the direct failure of the route inference
`S_N ≤ N/3` at stage 36 (`N = 43 873`).

## Complexity of the witness

**THEOREM Q (candidate proof awaiting adversarial audit; tier 0, own
chain).** Consumes nothing beyond elementary arithmetic and the
construction's own definition (the word is the verdict note's
inhabited-defect witness; L577/L601 enter only through the already-verified
membership facts, which this section does not re-prove). Finite shadow:
`evidence/strip_complexity_quadratic.py` (8 checks, zero failures; exact
integer arithmetic for the word, float log-space labeled for the envelope;
an independent build, cross-validated against `strip_gap_probe.py` at stage
36 and a second independent build at stage 48).

**Setup.** `w` is the greedy one-sided strip witness (the verdict note's
word): the word starts with one `1`; for each stage `j = 4, 5, 6, …` in
turn, `j` cycles are appended, each cycle being `0^j` followed by `1^d`
with `d ≥ 1` least such that the endpoint value `P = 3^{O_N}/2^N` satisfies
`P ≥ 1`. Write `λ = log₂(3/2)`, and for each cycle let `x = log₂P ∈ (0, λ]`
at the cycle's start (every recovery endpoint has `1 ≤ P < 3/2` — the
construction's recovery band — and `P = 1` is impossible since `3^A = 2^B`
has no solutions with `A ≥ 1`; the single boundary case `x = λ` is the
initial `P = 3/2`).

> **(Q1) The rotation-coding law.** Within stage `j`: every recovery length
> equals `d = ⌈(j − x)/λ⌉ ∈ {D_j − 1, D_j}` where `D_j = ⌈j/λ⌉`; and the
> cycle-start coordinates evolve by the rigid rotation
> `x ← (x − j) mod λ` on the circle `R/λZ`. The choice `d = D_j` versus
> `D_j − 1` is the coding of `x` by a partition of the circle into TWO arcs
> (cut points `0` and `c_j = j − (D_j − 1)λ`).

*Proof.* After `0^j` the log-value is `x − j`; the least `d` with
`x − j + dλ ≥ 0` is `d = ⌈(j − x)/λ⌉`. As `x` ranges over `(0, λ]`,
`y = (j − x)/λ` ranges over `[j/λ − 1, j/λ)`, an interval of length exactly
`1` whose endpoints are irrational (`λ` irrational), so
`⌈y⌉ ∈ {⌈j/λ⌉ − 1, ⌈j/λ⌉}`. The new start value is
`x' = x − j + dλ = λ(⌈y⌉ − y) = (x − j) mod λ`, and `x' ∈ (0, λ)` (`x' = 0`
would force `3^A = 2^B` again). `d = D_j` exactly when `y > D_j − 1`, i.e.
`x < c_j` — one arc; `d = D_j − 1` on the complementary arc. ∎

> **(Q2) The two-arc coding count.** For any circle rotation `R` and any
> partition `P` of the circle into two arcs, the number of distinct coding
> words of length `m` (over ALL starting points of the circle) is at most
> `2m`.

*Proof.* The refinement `⋁_{i<m} R^{−i}P` has at most `2m` arc endpoints
(each pullback contributes the two), hence at most `2m` arcs, and the
length-`m` coding word is constant on each arc. ∎

(The stage-`j` letters are the codings of the orbit
`x, R_j x, …, R_j^{j−1}x` of one circle point, so every window of the
stage's letter sequence is a circle coding word — (Q2) applies with no
equidistribution input. Finite shadow: the maximal number of distinct
length-8 windows of the choice sequence over all stages `j ≤ 80` is **9**
(= the Sturmian value `m + 1`), against the bound 18 and an iid control
measuring 62.)

> **(Q3) The height envelope, both sides.** During stage `j`:
> `log₂H_w(N) ≤ j + log₂j + 3`; and stage `j` starts at a position
> `N ≥ (8/3)Σ_{4≤j'<j}j'² − O(j²) = (8/9)j³(1 − O(1/j))`. Hence
> `log₂H*_w(N) ≤ ((9/8)N)^{1/3} + (1/3)log₂N + O(1)`.

*Proof.* Each cycle of stage `j'` adds at most
`(1/3)·2^{j'}·Σ_{i≥0}(2/3)^i = 2^{j'}` to `S` (the recovery's odd steps have
`P ≥ 2^{−j'}(3/2)^i`, and the increment at an odd step is `1/(3P)` — L601's
carry law), so `S ≤ Σ_{j'≤j} j'2^{j'} ≤ j·2^{j+1}` through stage `j`, while
`P < 3/2` always; `H = P(1+S)` gives the first display. Each
stage-`j'` cycle has length `≥ j' + D_{j'} − 1 ≥ (8/3)j' − 1`
(`1/λ > 5/3`), giving the second. Substitute
`j ≤ ((9/8)N)^{1/3}(1 + O(N^{−1/3}))`. ∎
(Finite shadow: the measured excess over `((9/8)N)^{1/3} + (1/3)log₂N` is at
most `0.798` bits over the whole build, `N ≤ 471 092`.)

> **THEOREM Q (candidate proof).** `p_w(K) = O(K²)`; the count below gives
> `p_w(K) ≤ 25K²` for every `K ≥ 8`.

*Proof.* Classify the length-`K` windows by the stage `j` containing their
start.

1. **Deep starts (`j ≥ K`).** There every `0`-run has length `j ≥ K` and
   every `1`-run has length `≥ D_j − 1 > (5/3)j − 1 ≥ K`, so a window meets
   at most one run boundary: it is `0^K`, `1^K`, `0^a1^{K−a}` or
   `1^a0^{K−a}` — at most `2K + 2` words. (Shadow: 128 distinct at `K = 64`,
   bound 130.)
2. **Windows crossing a stage end.** The part before the end of stage `j` is
   a suffix of a FIXED string, the part after is a prefix of a FIXED string
   (the rest of the word), so the window is determined by the split length
   `s ∈ {1, …, K−1}`: at most `K − 1` words per stage end, and only stage
   ends with `j < K` can be crossed by windows not already covered by case 1
   (crossing a stage end with `j ≥ K` still meets only that one run
   boundary). Total `≤ K(K−1)`.
3. **Interior starts in stage `j < K`.** Such a window is determined by
   `(first letter, offset within that cycle, the length-m_j circle-coding
   word of its start point)` with `m_j = ⌈K/((8/3)j − 1)⌉ + 2`: the letters
   it actually touches are a prefix of that coding word, each letter names
   its cycle word (`0^j1^{D_j−1}` or `0^j1^{D_j}`), and the offset places
   the window. By (Q1)+(Q2) the count is at most
   `(L_j^- + L_j^+)·2m_j ≤ ((38/7)j + 2)·2m_j` (using
   `D_j ≤ (12/7)j + 1` from `1/λ < 12/7`). For `j ≥ 4`,
   `m_j ≤ 3K/(7j) + 3` (because `8j − 3 ≥ 7j` and `⌈y⌉ ≤ y + 1`), so
   `Σ_{j=4}^{K−1} ((38/7)j + 2)·2m_j ≤ (1047/49)K² + 12K`. Adding
   cases 1–2 gives `p_w(K) ≤ (1096/49)K² + 13K + 2 < 25K²` for every
   `K ≥ 8`: the gap `25K² − ((1096/49)K² + 13K + 2)` has numerator
   `129K² − 637K − 98`, positive at `K = 8` and strictly increasing
   thereafter. ∎

(Finite shadow: measured `p(K)/K² = 0.359 → 0.730` over `K = 8..64` on the
`N = 471 092` prefix — far inside the bound, rising sub-quadratically
exactly as the transient boundary terms predict.)

> **COROLLARY (the `C_fire` placement, now proved; candidate proof).**
> `log₂F_w(K) ≤ 3.05·K^{2/3} − K + O(log K) → −∞`, so `F_w(K) → 0` and the
> greedy strip witness lies in `C_fire`. Consequently the strip route's
> conclusion on its own counterexample is recovered by the fence's THEOREM 1
> at the complexity address (conditional on the exclusion-law rung, as every
> (F)-kill is), by PROOF rather than by measurement.

*Proof.* `H*` is nondecreasing, so (Q3) at `N = p_w(K) ≤ 25K²` gives
`log₂H*_w(p_w(K)) ≤ ((9/8)·25K²)^{1/3} + (1/3)log₂(25K²) + O(1)
= (225/8)^{1/3}·K^{2/3} + (2/3)log₂K + O(1)`, and
`(225/8)^{1/3} < 61/20 = 3.05` because `225·20³ < 8·61³` (exact integer
certificate: `1 800 000 < 1 815 848`); subtract `K`. (Recorded caution:
`1.04` is NOT an upper coefficient for `(9/8)^{1/3}` — `(26/25)³ < 9/8` —
and the deficit is a positive constant times `K^{2/3}`, absorbable by
neither the `O(1)` nor the `O(log K)` remainder.) ∎

**Scope, loud.** Nothing here touches TIF* or realizes any word: this is a
complexity statement about one explicit witness word, feeding the verdict of
record above and the strata of record on
[[research/spine_potential/g1_tower_kill_l527/leads/collision_firing_boundary/_index|collision_firing_boundary]].
The rotation-coding law (Q1) is standalone machinery — it applies to any
greedy return-to-band construction on this terrain. H1/DIV* membership of
`w` is the verdict note's verified ground (shadowed by
`evidence/strip_gap_probe.py`), not re-proved here.

## First increment / probe

Write the composition page; then the machine leg: firing certificates
2^K + 2 > Φ(p(K)) at explicit (K, M) grids for three zero-entropy strip
words (W-star rebuilt from its greedy rule, the θ = 1/4 bracket word,
one fresh substitutive schedule), with the strip-entropy enemy W_S fed
to the same harness as the negative control — it must NOT fire.

## Kill tests / sign story

Sign is consumed at target selection: DIV* ∧ H1 membership through
L577's positional test (tier 1), with eventually-periodic words failing
H1 outright. The statement kills words; it transports under ν⁻ = −ν
harmlessly (no divergence force is claimed for either sign).
Ghost-immune: it quantifies integer realization only. Do-not-weaken:
H1 enters in the TENDING form via L577(E); nothing here is quantified
against merely-unbounded depths. Failure mode on record: if the
exclusion law's audit falls, this route falls with it — the dependency
is the gate, never assumed.

## Sharpening: the zero-entropy hypothesis is slack, and the cell boundary is exact

The composition consumes `h = 0` only at its last step, and nothing
else changes under positive entropy: for `w ∈ DIV*` with margin
exponent `c(w) < ∞` and `liminf_K log₂ p_w(K)/K < 1/(1 + c(w))`, the
same envelope-collision fires along the liminf subsequence and no
nonnegative integer realizes `w` (candidate lemma E1 on
[[research/spine_potential/g1_tower_kill_l527/routes/deficit_ceiling_reformulation/_index|deficit_ceiling_reformulation]],
riding this route's same audit gate — the exclusion law's rung). On the
complementary cell `h(1+c) ≥ 1` the mechanism is closed for the cap
law's counting reason in polynomial dress: the occupancy inequality
`N + 1 ≤ p_{w,N}(K)·(Φ(N)/2^K + 1)` is satisfiable at every `(N, K)`
there (candidate lemma E2, same route) — so this route's residual
sentence is a theorem-shaped boundary, liminf-sharp, not a judgment.
Carrier note: this composition consumes the SAME filed exclusion law as
the collision instruments (its carrier, formerly
height_complexity_collision, is band_to_digit_transfer's demand-law
flank); the band-to-digit transfer's own exact layer is a different
instrument and is not what fires here.

## The (F) implication at the strip address: class question answered, residual delimited

The repair direction above poses (F) at the complexity address; the
class question — does `p_w(K) = 2^{o(K)}` plus the one-sided margin
force (F)? — is answered: **NO**, with the residual delimited and the
revival strata named. Candidate proofs on their own chain, tier 0;
machine records under evidence/.

- **The address is enemy-controlled.** Through the fence page's
  THEOREM D′, (F) ⟺ `liminf_K [E_w(p_w(K)) − K] = −∞` up to o(K)
  slack, and the evaluation address `p_w(K)` moves RIGHT under
  complexity inflation that leaves the height skeleton pointwise
  unchanged: equal-composition cells {100, 010} pump `p_w(K)` to
  `2^{Θ(√K)}` at unchanged margin/height/DIV*/H1. The counterexample
  class `W_F`: the greedy strip word above with density-1/3 spacered
  cell corridors in its gaps, bits from a uniformly recurrent stream
  of factor complexity `2^{Θ(√m)}` — zero entropy, c = 0, DIV*, H1
  (tending), and `liminf H*_w(p_w(K))/2^K = +∞`. (F) fails at zero
  entropy: the would-deliver cannot be obtained at the (F) step for the
  full zero-entropy class. Standing obligations for `W_F`: the
  recurrent-stream citation or construction — DISCHARGEABLE BY
  CITATION: J. Cassaigne, "Constructing infinite words of intermediate
  complexity" (DLT 2002, LNCS 2450, 173–184;
  [[../library/cassaigne_2002_intermediate_complexity/_index|carded, claims
  checked]]),
  Theorem 3 with the worked
  `ϕ(n) = √n` example gives a uniformly recurrent BINARY word with
  `log₂ p(n) ∼ √n`; seconded (independent method, minimal-subshift
  form) by Greenfeld–Moreira–Zelmanov, arXiv:2408.03403,
  [[../library/greenfeld_moreira_zelmanov_2024/proposition_1_2|Proposition 1.2]]
  at `f = ⌈2^{√n}⌉` (binary since the construction uses an alphabet of
  size `f(1) = 2`; `f ⪯ p_X ⪯ nf` up to the constants of the asymptotic
  order). The print's v1 Proposition 1.2 lacks "unbounded", which v2
  adds; `f = ⌈2^{√n}⌉` satisfies both, and no version is cited here.
  Caveat carried: both prints deliver at least the exponent form
  `log₂ p(n) = Θ(√n)` (which is all the fence's collision arithmetic
  consumes; Cassaigne's Theorem 3 gives the asymptotic equivalence
  `log₂ p(n) ∼ √n` stated above, weakened here); neither delivers `p(n) ≍ 2^{√n}` with constants outside
  the exponent — Cassaigne's introduction states the sharp form was not
  achieved —; the two-sided in-gap factor supply (uniform recurrence is
  exactly the property feeding it), the infinite DIV* financing floor;
  the H1 and
  stage-excess obligations carry a cell-control-independent candidate
  derivation (evidence/h1_derivation.md), and the finite shadow is
  exact at J = 20 / N = 10004 (evidence/wf_skeleton_probe.py — an
  independent reconstruction matching stage excesses to four digits).
- **Slow financed descent.** H1's re-anchor law forces the ladder
  ARRANGEMENT in every slow descent but floors no descent rate — the
  rungs may themselves carry the tending pd stream (the horn read in
  the enemy's favor). On DIV*∧H1∧strip the ramp `E_w(N) ≥ N/ω(N)` is
  achievable for every ω → ∞ (exchange law `E·h ≍ N` against the
  word's own DIV* modulus), so the implication has counterexample
  room at EVERY superlinear complexity — `2^{o(K)}` was never the
  operative coordinate.
- **The revival strata.** B1 (candidate, sharp on the bare strip):
  strip ⟹ `E_w(N) ≤ N/(1+κ) + O(log N)`, κ = 1.70951 — excess is dug
  at slope −1 before it is climbed at slope λ. B2 (candidate,
  unconditional): strip + `liminf_K p_w(K)/K < 1 + κ = 2.70951` ⟹
  (F), needing neither DIV* nor H1 — improving the fence page's
  COROLLARY 4 threshold κ → 1 + κ on the strip class. Linear revival
  (candidate, one named gap): strip + DIV* + `p_w(K) = O(K)` ⟹ (F)
  at any slope — in-situ and banked financing both ruled out; the
  gap is the mixed-financing accounting (a banking potential pricing
  DEPTH, not height), and it alone decides whether the revival stops
  at 1 + κ or reaches all linear complexity. The boundary of the
  implication is the linear/superlinear line.
- **Design law.** (F)-shaped demand instruments are pump-degradable
  and ramp-evadable; a strip kill lives below the linear boundary or
  consumes ν(w)-integrality — the chart's terminal form re-derived
  from inside the strip.

Sign-site: the S-carry `1/(3P_k)` (L601) is the financing currency of
both the counterexamples and the revivals; at carry 0, strip and DIV*
are outright contradictory. Ghost: word-class statements throughout;
no realizer asserted.
