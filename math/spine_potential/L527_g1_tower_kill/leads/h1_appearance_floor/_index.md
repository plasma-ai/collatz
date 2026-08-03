---
name: spine_potential/L527_g1_tower_kill/leads/h1_appearance_floor
desc: |
  The H1 appearance-horizon height floor and the (H)-cap dichotomy floor.
  COROLLARY F'' (Proved, own chain): H1 alone -- pd depths to infinity --
  supplies the 1^K factor for every K, so log2 H*_w(R_w(K)+K) exceeds
  lambda K - 1 on every H1 word (carriers R'/D' on the positional fence,
  Proved tier 0); F' with the p_w(K) = 2^K hypothesis dropped. COROLLARY C1
  (Proved): any DIV* cap H1 word meeting the (H) cap has p_w(K) >
  poly(K)(lambda K - 1) -- the for-all-A form forces superpolynomial
  complexity. COROLLARY C3 (Proved, own chain; carriers F'' + W53-M +
  W53-C): the universal cap is FALSE at every denominator with liminf >
  2.5/lambda = 4.27 -- every unbounded denominator, every nonconstant
  monotone polynomial, every constant >= 5 -- witnessed by the extremal
  single-zero word W_{5/3} (in DIV* and H1 by own-chain proof; linear
  complexity p <= 2.5K + 2 log2 K). COROLLARY C2 (Conditional on the
  schedule-family theorem): superlinear denominators independently die on
  the W(D) family. Denominator-1..4 readings fail at every probed K on
  W_{5/3} (computational evidence, 17 exact probes). Together with the
  equal-composition de Bruijn class (Horn B): the (H) instrument is dead
  universally, alive exactly at forced superpolynomial complexity.
  Positional only; no integer realizer asserted; nothing here closes
  L527.
status: open
created: 2026-07-31T07:12:25Z
updated: 2026-07-31T07:13:30Z
---

# spine_potential/L527_g1_tower_kill/leads/h1_appearance_floor

[[spine_potential/L527_g1_tower_kill/leads/_index|..]]

[[spine_potential/L527_g1_tower_kill/leads/h1_appearance_floor/evidence/_index|evidence/]]: ...

***

**Lead, tier 0 (author-recorded).** Rungs per clause: COROLLARY F″,
COROLLARY C1, LEMMA W53-M, LEMMA W53-C, and COROLLARY C3 are *Proved* (own
chain, elementary, from Proved-rung carriers); COROLLARY C2 is *Conditional*
on the filed SCHEDULE-FAMILY THEOREM (`pd_ladder_and_h1_reach`, candidate
proof) and inherits that rung; the tables and the denominator-1..4 battery
are *computational evidence* at exactly their stated ranges.

Conventions are `positional_height_complexity_fence`'s: `λ = log₂(3/2)`,
`κ = 1/λ = 1.70951…`, `H*_w(N)`, `E_w(N)`, the appearance horizon `R_w(K)`
(`1 +` the largest first-occurrence start of a length-`K` factor) and
`h_K := R_w(K)+K`. `H1` is the positional pd-depth predicate: pd depths `→ ∞`.

## The floor

The filed COROLLARY F′ derives a height floor at the appearance horizon from
the hypothesis `p_w(K) = 2^K` — the full binary language. That hypothesis is
far stronger than L527's supply class supports. It can be dropped: `H1` alone
already supplies the one factor F′ actually uses.

> **COROLLARY F″ (`H1` replaces the full language).** Let `w` satisfy `H1`.
> Then for every `K ≥ 1` the run `1^K` is a factor of `w`; it therefore occurs
> inside `w[0..h_K)`, and
> ```
> H*_w(h_K) > (3/2)^K − 1,     E_w(h_K) >= K·log₂3 − K = λK,
> ```
> hence `log₂H*_w(h_K) > λK − 1` for every `K ≥ 2`.

*Proof.* `H1` says the pd depths tend to infinity, and the pd depth at a pd
time `k` is `v_k`, the length of the `1`-run starting at `k` — so `w` has
`1`-runs of every length and `1^K` is a factor for every `K`. By the definition
of the appearance horizon every length-`K` factor has its first occurrence
starting at some position `< R_w(K)`, so `1^K` lies inside `w[0..R_w(K)+K)`.
COROLLARY R′ applied at `N = h_K` and `t = K` gives `H*_w(h_K) > (3/2)^K − 1`;
equivalently `1^K` is a window of `w[0..h_K)` with excess
`K log₂3 − K = λK`, so `E_w(h_K) ≥ λK` and THEOREM D′'s lower half
(`H*_w(N) ≥ ½·2^{E_w(N)}`) gives `log₂H*_w(h_K) ≥ E_w(h_K) − 1 ≥ λK − 1`. ∎

Every carrier is *Proved*, tier 0, on
`positional_height_complexity_fence` (COROLLARY R′, THEOREM D′). Nothing here
uses `DIV*`, a realizer, or a schedule.

The point is the direction. That page's consequence block reads the implication
the other way — *a height ceiling caps every run, hence every pd depth, at
`O(log N)`*. F″ is its partner: **`H1` puts a floor under the height at the
appearance horizon, and the floor is linear in `K`.**

## What the floor does to the `(H)` cap

`signed_presentation_inequality` §6 reopens on one condition — a theorem
bounding `log₂H*_w(R_w(K)+K)` by `p_w(K)/poly(K)` on `DIV* ∩ H1` words. F″
prices that condition from below.

> **COROLLARY C1 (the `(H)` complexity floor).** If `w ∈ DIV* ∩ H1` satisfies
> `log₂H*_w(h_K) ≤ p_w(K)/poly(K)` for all large `K`, then
> ```
> p_w(K) > poly(K)·(λK − 1)      for all large K.
> ```
> In particular the `∀A` form — `K^A log₂H*_w(h_K)/p_w(K) → 0` for every fixed
> `A ≥ 0` — forces `p_w(K)` to grow **faster than every polynomial in `K`**.

*Proof.* Immediate from F″. For the `∀A` form take `poly(K) = K^A`: the cap
forces `p_w(K) > K^A(λK − 1)` for every `A`. ∎

> **COROLLARY C2 (no superlinear denominator).** On the filed schedule family
> `W(D)` — `DIV* ∧ H1` with `p_{W(D)}(K) ≤ 256(K+1)²` for every `D ∈ Π` — the
> cap forces
> ```
> poly(K) < 256(K+1)^2 / (λK − 1)  =  (256/λ)·K + O(1)  =  437.63…·K + O(1).
> ```
> So `(H)` is **false** on `DIV* ∩ H1` at every denominator with
> `poly(K)/K → ∞`; concretely `poly(K) = K²` is impossible from `K = 442` on.
> `(H_∞)` fails on the whole family, `W★` included.

*Conditional* on the SCHEDULE-FAMILY THEOREM's rung (candidate proof).

## The dichotomy floor: every usable denominator dies

C2's witness has quadratic complexity, so it reaches only superlinear
denominators. The corpus's own extremal LOW-complexity supply word reaches
essentially all of them. Let `W_{5/3}` be the single-zero word
`d_0 = 21`, `d_{i+1} = ⌊(5d_i+2)/3⌋` of the fence page's 19/10-floor section
(runs `21, 35, 59, 99, 165, 275, …`, every gap one zero).

> **LEMMA W53-M (membership; Proved, own chain, elementary).**
> `W_{5/3} ∈ DIV* ∧ H1`.

*Proof.* (H1) With anchors `r_i` and scores `B_i = 3d_i − 2r_i`:
`B_i − B_{i+1} = 5d_i − 3d_{i+1} + 2 = (5d_i+2) mod 3 ∈ {0,1,2}` exactly, so
anchor scores are non-increasing; a run point at offset `j ≥ 1` scores
`B_i − 5j < B_{i+1}` (it would need `5j ≤ 2`), and a zero scores `−2k`; so the
pd times are exactly the anchors, with depths `d_i → ∞`: `H1`. `A_k → −∞`
(anchors drift down, interiors fall linearly), so suffix maxima are attained
and pd is well defined. (DIV*) `d_{i+1} ≥ (5d_i−1)/3 ≥ 1.6·d_i`, so the zero
count `Z_N` is `O(log N)` and `log₂P_N = λN − Z_N·log₂3 → ∞`; `H ≥ P`. ∎

(The fence's EXTREMAL block files this membership at candidate-proof rung
inside its package; the proof above is an independent re-derivation, not a
consumption.)

> **LEMMA W53-C (linear complexity; Proved, own chain, elementary).**
> `p_{W_{5/3}}(K) ≤ 2.5K + 2log₂K` for every `K ≥ 2`.

*Proof.* A length-`K` factor is (1) `1^K`; or (2) one-zero, `1^a01^{K−1−a}` —
at most `K` strings; or (3) has ≥ 2 zeros, hence contains a complete run
`d_j ≤ K−2` between its first two zeros, and is determined by `(j, a)`
(`a` = its first-run-suffix length, `a ≤ min(d_{j−1}, K−2−d_j)`), because run
values are strictly increasing (each occurs once) and the word right of run
`j` is fixed. Count `≤ 1 + K + Σ_{d_j ≤ K−2}(d_{j−1}+1)`; `d_{j−1} ≤ (3/5)d_j`
exactly (`3d_j = 5d_{j−1} + 2 − r`), so the sum telescopes geometrically to
`≤ (3/5)(5/2)(K−2) = 1.5(K−2)`, and the index count is `≤ log_{5/3}(K/21)+2`. ∎

> **COROLLARY C3 (the dichotomy floor; Proved, own chain — carriers F″,
> W53-M, W53-C, all Proved).** For every denominator function with
> `liminf_K poly(K) > 2.5/λ = 4.2738…` — in particular EVERY unbounded
> denominator, every nonconstant monotone polynomial, and every constant
> `≥ 5` — the universal cap
> ```
> log₂H*_w(h_K) ≤ p_w(K)/poly(K)   for all large K, on every w ∈ DIV* ∩ H1
> ```
> is **false**, witnessed by `W_{5/3}`.

*Proof.* The cap on `W_{5/3}` plus F″ forces
`p(K) > poly(K)(λK−1) ≥ (2.5/λ+ε)(λK−1) = 2.5K + ελK − O(1)`, contradicting
W53-C for large `K`. ∎

C3 supersedes C2's superlinear restriction on a stronger rung; C2 is retained
as an independent witness on an independent carrier. **Below the `2.5/λ`
threshold the cap is still not safe:** measured on `W_{5/3}`, even the
denominator-1 reading (`log₂H* ≤ p`) fails at every probed `K` — see Measured.
Only bounded denominators survive at all, and a bounded-denominator "cap" is
bookkeeping, not a storage instrument.

**Consequence for the SPI reopening clause.** The condition is not merely
unmet — it is **unmeetable at every denominator with `liminf ≥ 5`, in
particular every unbounded one** (C3, Proved-rung carriers), independently of
C2's conditional route. What survives is `poly(K) ≤ 4.27` constant — too weak
to contradict any entropy bar. Filing note: this does not resurrect or retire
SPI clauses 1–3, and it is a bound on what any future `(H)` theorem can say,
not a proof about L527.

**Consequence for the `W_dB` construction.** C1 explains it. A
de-Bruijn-coded class satisfying `(H_∞)` cannot have polynomial complexity, so
the coding that lifts `p_w(K)` from `Θ(K²)` to `2^{Θ(√K)}` at unchanged height,
`DIV*`, `H1` and appearance is **forced, not chosen** — and the results
together are the completed dichotomy: **Horn A holds as a theorem in every
usable reading of the universal (H)** (C3), **and Horn B holds exactly where
C1 says it must — at forced superpolynomial complexity — inhabited by
`W_dB`** at `2^{Θ(√K)}` (candidate proof, at its own rung).

**Successor at the full-exponential stratum.** The complexity floor C1 is
not only met at `2^{Θ(√K)}`: equal-composition coding of every gap cell
raises the construction to `2^{Θ(K)}` from below while preserving the greedy
height band and H1, and the coordinate closes at the full shift
`p_w(K) = 2^K` ([[spine_potential/L527_g1_tower_kill/leads/full_entropy_corridor/_index|full_entropy_corridor]],
candidate proof). At that stratum `log₂ H*(h_K) = O(K)`, so the `(H∞)` ratio
still vanishes — Horn B is inhabited all the way up.

## Measured

`evidence/main.py` (stdlib only, exact `Fraction`/integer comparisons; no float
decides a verdict). On `W★ = W(D(1,20))`, `W(D(2,21))`, `W(D(1,24))` and the
`W_dB` coded class, at `K = 4,8,12,16,20`: `1^K` verified present in `w[0..h_K)`
and `E_w(h_K) ≥ λK` verified exactly, with `E` carried as the integer pair
`(a,b)` meaning `a log₂3 − b`. C1's necessary condition at `poly(K)=K` is
verified to **fail** on the quadratic-complexity members and to hold for
`W_dB`'s `2^{⌊√K/4⌋}` from `K = 16384` on. C2's `O(K)` bound is verified over
`K = 3..199 999` (max ratio `1808.7` at `K = 3`, tending to the asymptote
`256/λ = 437.63`), and the `poly(K)=K²` impossibility from `K = 442`. Three
mutation controls fire. **47 checks, 0 failures, exit 0.**

`evidence/w53_cap_kill.py` (stdlib only; every verdict an exact integer
comparison, big-integer fallback where the bit-length bound is inconclusive).
On `W_{5/3}`: the H1 mechanism executed (brute-force suffix-max pd set equals
the anchor set exactly; depths `21 < 35 < … < 2125`); the DIV* certificate
`3^O ≥ 2^{m+i}` at every block end; global `p_w(K)`, `R_w(K)` by census on the
per-`K` sufficient prefix with a longer-cut stability check; W53-C's bound
exact at every probe (`p/K ∈ [1.30, 1.894]`, phase-start values rising toward
the filed `19/10` liminf); the kill verdicts
`log₂H*(h_K) > p(K)/q` exact at every probe for
`q ∈ {1, ⌈log₂K⌉, ⌈√K⌉, 5, K}`, and the pure-integer F″-route form
`3^{5K} > 2^{5K+p+5}` at every probe; measured `log₂H*(h_K)/p(K) ∈
[1.046, 1.354]` over 17 probes across six schedule phases (within a phase the
horizon is constant — `R = r_{j*+1} − d_{j*−1} − 1`, the last factor to appear
being `1^{d_{j*−1}+1}01^{K−2−d_{j*−1}}` — so the ratio peaks at phase starts
and the denominator-1 failure is **infinitely often**, which is what a
for-all-`K` cap needs to be false; the asymptotic phase-start limit is
measured, not proved). Three mutation controls fire (a flipped mid-run bit
breaks pd==anchors; a `c = 9/5 > 5/3` schedule has rising anchor scores; L614's
linear schedule has `p(300) = 22641 > 900` — linearity needs geometric
growth). **17 checks, 0 failures, exit 0.**

Run: `python3 evidence/main.py` and
`python3 evidence/w53_cap_kill.py <outdir>`

**Scope.** Positional only: no member is asserted to be realized by an integer,
and nothing here closes L527, L529, TIF\*, or Collatz. F″'s sign-site is the
plus run identity `v_k = v_2(x_k+1)` inherited from the pd predicate; the
`3x−1` twin reads `v_2(x_k−1)` and the two are not identified. The
denominator-1..4 regime on `W_{5/3}` is computational evidence at exactly its
probed range, nothing more.

## Owner's grade (the front that owns this ladder)

**ADOPTED — onto the ladder as the settled (H)-gap record, universal
horn.** The universal (H) cap is dead in every usable reading, on this
page's own chain: COROLLARY C3 (carriers F″ + W53-M + W53-C, all
Proved-rung here) refutes every denominator with `liminf ≥ 5` — every
unbounded denominator, every nonconstant monotone polynomial —
witnessed by `W_{5/3}`; COROLLARY C2 independently refutes superlinear
denominators (conditional on the schedule-family theorem's rung); and
the denominator-1 reading fails at every probe (computational evidence
at its stated range). The chain carries two independent countersigns
on the authoring node's own verification chain, recorded as data,
never as a tier — the entry stays tier 0, and rung language above is
exactly what its carriers warrant. Consequence, binding on every future pose: the
storage/height lane on this shell prices construction data
NECESSARILY — the design law of record — because by COROLLARY C1
class-local (H)-survival forces superpolynomial language supply, so
the polynomial-complexity stratum can never carry an (H)-shape cap and
poses there are pre-killed. Verification wake: the `W_dB` candidate
([[spine_potential/L527_g1_tower_kill/leads/equal_composition_debruijn_class/_index|equal_composition_debruijn_class]],
the class-local horn) and this page's F″/C1/C3 chain stand staged for
the pooled verify docket, under the audit-ceiling law — no
self-promotion; tiers move only by that docket's pass.
