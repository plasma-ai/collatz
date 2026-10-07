---
name: research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/mcld_program
title: The moving-conductor LCM decay program
desc: |
  Program page for route (ii)'s surviving obligation. The
  completion-side clause of universal_crossing_collision is false as
  posed (an occupied fiber forces C >= L/M), and the corner's dense
  regime has measure 2^-2.4e20. Wherever the exact per-prefix
  criterion holds, the carry map is injective mod the actual lcm, the
  completion count is 0/1, and the whole obligation is one
  interval-membership count for the moving-modulus tail target.
tags: []
sources: []
status: open
created: 2026-08-01T01:04:56Z
updated: 2026-10-07T21:35:31Z
---

# The moving-conductor LCM decay program

[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/_index|..]]

***

**Tier: 0 (author-recorded).** Rungs per result below. No consequence for L526
is asserted, and no claim on this page is promoted by its author.

## Object

On the residual crossing band `R_r`, with `u_ν` the conductors
(`x_ν + 1 = 2^{s_ν} u_ν`), write `u_ν = 3^{b_ν} v_ν` with `3 ∤ v_ν`:

    L'_r = lcm_ν (v_ν)    (the genuinely 3-free conductor lcm — every
                           power of 3 removed, the convention of this
                           page's claims and of the evidence engine),
    D(W, x) = S(W) − x Δ,                  Δ = 2^A − 3^K,

A partially reduced carrier `c_ν(f) = u_ν/3^{min(b_ν, f_ν)}` under any
removal budget `f_ν` (per-block ones or cumulative) yields the mixed
modulus `L_r(f) = lcm_ν c_ν(f) = 3^{E_r(f)}·L'_r` with
`E_r(f) = max_ν max(b_ν − f_ν, 0)` — NOT 3-free whenever some
`v_3(u_ν) > f_ν` (witness `x = 17`: `x + 1 = 2·9`, block-budget carrier
`9/3^{min(2,1)} = 3`). Since `L'_r | L_r(f)`, incidence at `L'_r`
majorizes incidence at every mixed modulus; the count below is stated
at `L'_r` and is a majorant for every partially reduced variant, never
an exact rewriting.

the target is the exact survivor count

    N_r = #{ (x, W) ∈ R_r : L'_r(x) | D(W, x) }.

The completion ensemble is `V_{a,k} = {0 ≤ q_1 < … < q_k < a}` with
`S(q) = Σ_i 3^{k−i} 2^{q_i}`, `N_L(t) = #{V : S(V) ≡ t (mod L)}`,
`M = binom(a,k)`. For a start `x` whose first `r` crossings leave the residual
tail cell `(a_r, k_r)` — observed prefix `U_r` of length `n_r` with `f_r`
ones, `k_r = K − f_r`, next odd element `x_{n_r}` — the prefix law
`S(U_r) = 2^{n_r}x_{n_r} − 3^{f_r}x` and the concatenation identity
`S(U_rV) = 3^{k_r}S(U_r) + 2^{n_r}S(V)` (the companion wall page's Result 1)
turn the survivor condition into one congruence on the free tail:

    L'_r(x) | D(W,x)   ⟺   S(V) ≡ t_x(r) := 2^{A−n_r}x − 3^{k_r}x_{n_r}   (mod L'_r(x))

— the phase is two modular exponentiations and the current trajectory point.
At `r = 1` with `U = 1^s0^d` this is Result 1's `2^{−d}3^{K−s} − 2^{A−s−d}`
exactly. The `+1` enters through `x_ν + 1 = 2^{s_ν} u_ν` and through the
phase `t_x(r)`; writing the phase as `xΔ` (the full-word closure residue) in
place of `t_x(r)` is a DIFFERENT residue and fails as the incidence target —
witnessed in the evidence. The completion side is sign-free; its only lawful
use is inside that sign-sensitive target. No twin transport is claimed.

## T — the exact transfer substrate

*Rung: candidate proof awaiting adversarial audit (elementary).*

In `R_L = Z[X]/(X^L − 1)`, with `F_{0,0} = 1` and `F_{0,h} = 0` for `h > 0`,

    F_{q+1,h} = F_{q,h} + X^{3^{k−h} 2^q} F_{q,h−1},      N_L(t) = [X^t] F_{a,k}.

*Proof.* Skipping slot `q` leaves the state; selecting it as the `h`-th one
fixes its rank weight `3^{k−h}2^q`, which no later selection revises, so the
exponent of every monomial of `F_{q,h}` is the partial carry of an increasing
`h`-tuple, each occurring once. ∎

Evaluating the same recurrence under `X ↦ ζ^j` (`ζ = e^{2πi/L}`) gives the
`(k+1)`-state transfer product `Ŝ_L(j) = e_k^T T_{a−1}(j)⋯T_0(j) e_0` with
`T_q(j)_{h,h} = 1`, `T_q(j)_{h,h−1} = ζ^{j3^{k−h}2^q}`, and character
orthogonality gives `N_L(t) = L^{−1} Σ_j ζ^{−jt} Ŝ_L(j)`. Nothing here uses a
hypothesis on `L`: the identity holds for every modulus, 3-free or not. This is
the explicit form of the operator named on the companion page's N9; it supplies
no decay.

## W — the completion-side clause is false as posed

*Rung: candidate proof awaiting adversarial audit (pigeonhole plus an explicit
family).*

The clause posed on
[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/universal_crossing_collision|universal_crossing_collision]]
N5 is `max_t N_L(t) ≤ C·binom(a,k)/L` for odd 3-free `L`, with the
second-moment analog `Σ_t N_L(t)^2 ≤ C·M^2/L`. Both are false without a
size hypothesis, for one reason:

    Σ_t N_L(t)^2 ≥ Σ_t N_L(t) = M   and   max_t N_L(t) ≥ 1,

so at an occupied fiber either form forces `C ≥ L/M`. **`L ≤ CM` is a necessary
dense-range hypothesis, not a technical convenience.**

The natural repair — hypothesizing `ord_L(2) > a`, since N5 records the
periodicity floor `≳ a/ord_L(2)` as the known obstruction — does not work. The
integer carry map is injective on `V_{a,k}` (parity decoding: `S` is odd iff
slot 0 is selected, its weight `3^{k−1}` being the only odd term; subtract and
halve to recurse), with

    S_min = 3^k − 2^k,      S_max = 2^{a−k}(3^k − 2^k).

Hence for odd `B > a` and `L_B = 2^B − 1 > S_max − S_min`: `L_B` is odd,
`L_B ≡ 1 (mod 3)`, reduction stays injective, every occupied fiber has size
one, and `ord_{L_B}(2) = B > a` (no `0 < d < B` can work since
`0 < 2^d − 1 < L_B`). Exact rows: `(a,k,B) = (12,7,17), (16,10,23), (20,13,29)`
force `C ≥ 165.4936…, 1047.5283…, 6925.5793…`. **The obstruction is sparse
cardinality, not low positional order.**

## R — the corner thresholds

*Rung: candidate proof awaiting adversarial audit (exact integer arithmetic);
the operative reading is conditional — see the scope line.*

With `e(r) = 11⌊r/2⌋ + 5(r mod 2)`, from `46^2 = 2116 > 2048` and `46 > 32` one
gets `46^r > 2^{e(r)}`; and `M_r ≤ 2^{a_r} ≤ 2^A`. The least `r` with
`e(r) ≥ A` is

    r_0 = 59258064700803994249     (e(r_0) = A + 4, e(r_0 − 1) = A − 1),

and the least with `e(r) ≥ A + r` — the full-bit allowance `C ≤ 2^r` — is

    r_1 = 72426523523204881859     (e(r_1) = A + r_1 exactly, and 46^{r_1} > 2^{e(r_1)}).

Counting inclusively against N3's unconditional crossing bound `r ≤ H = A − K`:
`H − r_0 + 1 = 61029072280219377861` bands and
`H − r_1 + 1 = 47860613457818490251` bands.

*Scope (load-bearing, do not drop).* These are thresholds on `e(r)` versus `A`.
Their operative reading — "the relative estimate is integer-impossible from
`r_0` on" — is conditional on the pointwise scale `L'_r ≥ 46^r`, which is not
proved; the start-side moment is a statement in the mean. The band counts are
counts of integers in an index range and are not probabilities: a hypothetical
corner cycle has one determined `r`. `M_r ≤ 2^A` is lossy by ≈5% in the
exponent, which enlarges `r_0` and so understates the walled range.

## D — under the program's own start-side moment, the dense branch is void

*Rung: candidate proof awaiting adversarial audit (Markov).*

Let the start-side moment hold as posed, `E_{x ∈ X_r}[1/L'_r(x)] ≤ C_s θ^r`
with `θ < 1/46`. Since `M_r(x) ≤ 2^A`, Markov gives

    #{x ∈ X_r : L'_r(x) ≤ M_r(x)} / |X_r|  ≤  2^A C_s θ^r  <  C_s 2^{A − e(r)},

and at the corner's own crossing count `r = ⌊K/2⌋ = 102816109436699298128`,

    A − e(K/2) = 325919355854421968365 − 565488601901846139704
               = −239569246047424171339.

So the regime in which a relative multiplicity bound could have any content has
measure at most `C_s · 2^{−2.3957e20}`. **A dense/sparse case split is therefore
not a correction to the completion clause; the dense case is empty.**

## X — the surviving obligation is cancellation in `x`, not a gap in `j`

*Rung: candidate proof awaiting adversarial audit (elementary, given T).*

By T, `N_L(t_x(r)) = M/L + L^{−1} Σ_{j≠0} ζ^{−j t_x(r)} Ŝ_L(j)`, whose `j = 0`
term is exactly the start-side moment's summand. If the fiber is occupied then
`N_L(t_x(r)) ≥ 1`, so

    | Σ_{j≠0} ζ^{−j t_x(r)} Ŝ_L(j) |  ≥  L·N_L(t_x(r)) − M  ≥  L − M,

i.e. the `j ≠ 0` part exceeds `Ŝ_L(0) = M` by the factor `L/M − 1`. Under R's
hypothesis this is `≥ 2^{e(r) − A} − 1`: already `≥ 15` at `r = r_0`, and
`≥ 2^{239569246047424171339} − 1` at `r = ⌊K/2⌋`.

**Consequence.** No spectral-gap estimate on the twisted operator — no bound
making the `j ≠ 0` sum small relative to the main term, uniformly in `x` — can
hold at any occupied start at the corner. The companion page's N9 framing
("a main-term moment bound plus a spectral gap for that twisted operator") is
inoperative there. What survives is a bound on `Σ_x`, i.e. cancellation across
the start family, equivalently a count of the starts whose fiber is occupied.

*The vacuous alternative is not a cheaper route.* If no start's fiber is
occupied the statement is empty — but a hypothetical corner cycle with start `x`
has `S(W) = xΔ` exactly, so by the Object's transport its own tail word
occupies the fiber at `t_x(r)` by construction. Pointwise emptiness across a band is therefore
logically identical to "no corner cycle with a start in that band", and cannot
serve as an intermediate lemma. Only the aggregate count is a genuine step.

## I — why the door's measured constant did not see this

*Rung: candidate proof awaiting adversarial audit (elementary), with an exact
demonstration.*

N5 demands `C_dem = max_t N_L(t)·L/M`. N8 measures it by exhaustive enumeration
and reports `max/mean`, with the mean taken on the support, i.e.
`C_emp = max_t N_L(t)·|support|/M`. These agree **iff the carry set saturates
`Z/L`**. On the wall family `(a,k,L) = (12,7,2^17−1)`: support `792` of
`131071`, `C_emp = 1.0000`, `C_dem = 165.4937` — the ratio is the whole factor
`L/M`. On an N8-class cell `(18,9,127)` the support is all `127` classes and the
two agree exactly (`1.0866`). N8's ten cells are `binom(18,9) = 48620` against
`L ≤ 127`, so the measurement was taken entirely where the two constants
coincide and quoted where they diverge. The affordability of the completion side
was an artifact of the instrument, not of the arithmetic.

## L — how much room the equidistribution reading has left

*Rung: heuristic composite — the threshold half is exact, the yield half is the
companion page's N7(iv) heuristic; the composite is heuristic.*

By N3's exact identity `r = K/λ`, the wall bites exactly when

    λ ≤ K/r_0 = 3.470114…      (with the full-bit allowance: λ ≤ K/r_1 = 2.839184…).

N7(iv)'s yield curve `yield(λ) = log_2 t_0 − λ − log_2(K/λ) + 2.5` bits per
crossing reproduces that page's own printed values (`yield(2.0) = 7.272`
against its 7.05–7.27; the bare cap `yield ≥ log_2 46` at `λ ≤ 5.0982` against
its 5.10). Adding the one-full-bit clause caps `λ ≤ 3.5937`. Hence the
completion side can still be an equidistribution estimate only for

    λ ∈ (3.4701, 3.5937],      a window of width 0.1236,

and the corner is not in it on either available reading: N7(iv)'s measured
`λ ≈ 2`, and the 32 crossing blocks of the corner-window conductor sample below,
whose mean run length is `41/32 = 1.28125`.

## C — the collapse: at the corner there is no multiplicity to bound

*Rung: candidate proof awaiting adversarial audit (the size argument of W's
injectivity, applied to the actual tail cell).*

Put `r_2 = ⌈(2A − K)/8⌉ = 55775811604430667560`, with
`2A − K = 446206492835445340474`.

**If `L'_r(x) · 2^{Σ_{ν≤r} d_ν} · 3^{Σ_{ν≤r} s_ν} ≥ 2^{2A−K}` — the exact
per-prefix criterion, restated below — the carry map
`V ↦ S(V) mod L'_r(x)` is injective on the tail ensemble, so
`N_{L'_r}(t) ∈ {0,1}` for every `t`. The pointwise scale `L'_r ≥ 46^r`
with `r ≥ r_2` is the criterion's worst case (`s_ν = d_ν = 1`,
`276 > 2^8`) — sufficient, never necessary — and is what fixes
`r_2 = ⌈(2A−K)/8⌉`.**

*Proof.* The integer carry map is injective (W) with range
`S_max − S_min = (2^{a−k} − 1)(3^k − 2^k) < 2^{a−k}3^k`. Every crossing block
spends `s_ν ≥ 1` ones and `d_ν ≥ 1` excess halvings, so `a_r − k_r ≤ H − r` and
`k_r ≤ K − r`; hence

    S_max − S_min < 2^{H−r} 3^{K−r} = 2^H 3^K / 6^r < 2^{H+A}/6^r = 2^{2A−K}/6^r,

using `3^K < 2^A`, which is the corner cell's own `Δ = 2^A − 3^K > 0`. So
`L ≥ 46^r > S_max − S_min` as soon as `46^r·6^r = 276^r > 2^{2A−K}`, and
`276 > 2^8` makes `8r ≥ 2A − K` sufficient. Two carries differing by less than
the modulus are incongruent. ∎

*Sharpness of the worst case (computational evidence).* In the one
exactly enumerable toy cell that reaches its own threshold —
`(K,A) = (41,65)`, `2A−K = 89`, `r_2 = 12` — the criterion fails for
9/4,564 starts at `r = 12` and for zero starts at every band
`13 ≤ r ≤ 20`, while the pointwise scale `L'_r ≥ 46^r` fails for
35.6%/38.3% there (separation 180.8× at `r_2`, infinite above it).
The criterion, not the scale, is the collapse's true boundary.

**In λ coordinates:** injectivity holds on a non-empty band range exactly for
`λ < K/r_2 = 3.686763…` (the collapse band `r_2 ≤ r ≤ r_total = K/λ` is
non-empty under the strict inequality), which is **above the bar's own
one-bit cap of 3.5937** (section L). So across the entire λ range this bar
admits, the completion count is a 0/1 indicator: N5's "decay needs its
multiplicity" is void, N8's constant is the constant 1, and N9's gap is the
difference between an indicator and a number below 1.

**Corollary (the two obstructions are mutually exclusive).** Moving a word's top
one from `q` to `q+e` changes `S` by exactly `2^q(2^e − 1)`, so
`ord_L(2) = e ≤ a − k` forces a collision. Injectivity therefore forces
`ord_L(2) > a_r − k_r`: N5's periodicity floor cannot occur precisely where this
wall bites, which is why only one of the two was ever visible from the door.

**And what it collapses to.** The same bound gives `L > S_max`, so every tail
carry is its own residue and the survivor condition `L'_r(x) | S(W) − xΔ` is the
**equality of integers** `S(V) = (t_x(r) mod L'_r(x))` — the free tail's carry
equals the canonical representative of the Object's computable phase. Hence

    N_r ≤ #{ x ∈ X_r : (t_x(r) mod L'_r(x)) ∈ [S_min(a_r,k_r), S_max(a_r,k_r)] },

an interval-membership count for the moving-modulus tail target, of relative
measure below `2^{2A−K−e(r)}` — exactly `2^{−119282109066400799230}` at
`r = ⌊K/2⌋`. (The full-word reading "`S(W) = xΔ mod L'`" is false here:
`S(W)`'s range is `2^{2A−K}`, above the modulus until `e(r) ≥ 2A − K`, and
`xΔ mod L'` is a different residue from `t_x(r)` — the evidence exhibits
survivors whose `xΔ mod L'` lies outside the interval.) The
bands `r_2 ≤ r ≤ H` are 64511325376592704550 of the 120287136981023372109
unconditional bands (0.5363…); against the crossing count at `λ = 2` they are
47040297832268630569 of 102816109436699298128 (0.4575…) — the deep bands, which
are exactly the ones N7(vi) records as undecided.

*Not vacuous:* a hypothetical corner cycle satisfies its own survivor condition
by construction, so its tail target does land in the interval. This is a
necessary condition on survivors, not an emptiness claim.

**The criterion behind `r_2`, per prefix and exact.** Reading the proof without
discarding the prefix data, `S_max − S_min < 2^{2A−K}/(2^{Σ d_ν} 3^{Σ s_ν})`, so

> if `L'_r(x) · 2^{Σ_{ν≤r} d_ν} · 3^{Σ_{ν≤r} s_ν} ≥ 2^{2A−K}` then the carry map
> is injective mod `L'_r(x)`.

This is an exact integer test on the actual prefix — no asymptotics and no
hypothesis on the lcm scale; `r_2` is exactly its worst case (`L'_r ≥ 46^r`,
`s_ν = d_ν = 1`, `46·2·3 = 276 > 2^8`). With the exact `log₂276 = 8.108524…`
the worst case falls to `55029308379584078996` (certified by exact-rational
interval bounds on `log₂276`; equality `276^r = 2^{2A−K}` is impossible since
`276^r` has odd part `69^r > 1`) and the λ band widens to `3.736776…`; the
certified integer form is the one stated above.

*Under uniform word statistics (heuristic).* The cell ties the two valuations
exactly, `d̄/s̄ = H/K = A/K − 1 = log₂3 − 1 = 0.5849625…`, and the criterion
first holds at `r > (2A−K)/(ρ + d̄ + λ log₂3)` with `ρ` the lcm's bits per
crossing: the top **56.00%** of bands at `λ = 2` with P2's minimum rate
`log₂46`, **61.73%** at N7(iv)'s measured 7 bits per crossing, and never less
than **33.30%** anywhere in `λ ≤ 5.0982` (section L's bare cap; **41.46%**
under its one-bit cap `λ ≤ 3.5937`). Escape from the
certified band requires `s̄ = mean_ν v₂(x_ν+1) ≥ 3.686763…` (against the
generic 2) — equivalently `d̄ = mean_ν v₂(3^{s_ν}u_ν − 1) ≥ 2.156618…`
(against the generic 2). Both generic readings fall inside the band: `s̄ = 2` gives `λ = 2`,
and `d̄ = 2` gives `λ = 2K/H = 3.419023`. The `d̄` margin is only 7.8%, so this
**locates** the escape hatch in the corner's own coordinates rather than closing
it.

## P — the phase, measured

*Rung: computational evidence. Not a distribution theorem and not a cycle
sample.*

Section C and the Object's tail-target transport leave one question: where
does the tail target `t_x(r) = 2^{A−n_r}x − 3^{k_r}x_{n_r} mod L'_r(x)` sit inside
`[0, L'_r(x))`? Nothing else in this door measures the phase — N8 measures
fiber multiplicities, N7 measures lcm waste, neither touches it. Measured
here: the tail target (the obligation's own residue), and beside it the
full-word variant `xΔ mod L'_r(x)` (per fixed `x` an affine
reparameterization of the same class structure; the two agreeing on
uniformity is itself information).

`Δ` has ≈3.3e20 bits and is never formed: every quantity is one modular
exponentiation each for `2^{A−n_r}`, `3^{k_r}`, `2^A`, `3^K`, and the 3-free
conductor lcm needs no factorization, so this measurement shares no machinery
with the exact battery.

Two structurally different start populations strictly inside the corner window
(2000 evenly spaced odd starts; 2000 on a fixed odd stride of `2·1000003` from
a point one third into the window), at `r = 1, 2, 4, 8`, binned into 20 equal
parts of `[0,1)`:

| population | r | χ² target (19 df) | mean target/L' | χ² xΔ-variant | mean xΔ/L' |
|---:|---:|---:|---:|---:|---:|
| even | 1 | 28.48 | 0.512334 | 14.10 | 0.496337 |
| even | 2 | 10.50 | 0.494665 | 28.46 | 0.499670 |
| even | 4 | 22.94 | 0.492301 | 17.84 | 0.493079 |
| even | 8 | 17.12 | 0.504928 | 21.20 | 0.492561 |
| stride | 1 | 13.36 | 0.494258 | 14.68 | 0.498257 |
| stride | 2 | 19.36 | 0.493526 | 23.86 | 0.516950 |
| stride | 4 | 24.90 | 0.496674 | 19.34 | 0.486545 |
| stride | 8 | 22.58 | 0.508425 | 16.66 | 0.493710 |

Every entry is below even the 5% critical value 30.14, let alone the 0.1%
value 43.82: **the moving-modulus tail target — and its full-word variant —
is consistent with equidistribution at every depth measured, on both
populations.**

*Scope.* This supports the census's main term and says the obstruction is not a
visible arithmetic bias in the phase — worth knowing before anyone hunts
for one. It is not evidence about section C's regime (`r ≤ 8` against
`r_2 ≈ 5.6e19`), the starts are ordinary window odds rather than cycle minima,
and no extrapolation is claimed.

## The fixed bar

**BAR (mechanical; all clauses mandatory).** A program passes this door only
if, for at least one crossing band `r` — with the λ-range its verdict excludes
stated exactly: a corner cycle survives every band up to its own crossing
count, so `N_r = 0` at a single band `r` excludes every corner cycle with at
least `r` crossings, i.e. every cycle with `λ < K/r`, and the natural band is
`r = r_2` — it constructs the exact count from `O(poly(r))` band states and
proves the following, in this order.

1. **Incidence.** Bound `Σ_{x ∈ X_r} N_{L'_r(x)}(t_x(r))` directly, at the
   actual phase (the Object's tail target; `xΔ` in its place is the wrong
   residue, witnessed in the evidence). A per-fiber bound of the form
   `C M_r / L'_r` is inadmissible: by W it forces `C ≥ L'_r/M_r`, and by D
   the regime where it could have content has measure `≤ C_s 2^{A−e(r)}`.
   Any spectral-gap clause must state, and defeat, the amplification factor
   of X. For `r ≥ r_2` the clause is discharged, on the band clause 2
   certifies, by C's reduced form — an interval-membership count for
   `t_x(r)` — and a program that still poses a multiplicity estimate
   there has misidentified its own quantity.
2. **Collapse universality.** At the chosen band `r`, prove that the
   exact per-prefix criterion of C,
   `L'_r(x)·2^{Σ_{ν≤r} d_ν}·3^{Σ_{ν≤r} s_ν} ≥ 2^{2A−K}`, holds for
   every `x ∈ X_r` — equivalently `E_r := {x ∈ X_r : criterion
   fails} = ∅`. Then the completion count is a 0/1 indicator on all of
   `X_r` by C, and clause 1 is the interval-membership count on the
   whole band; no inverse-lcm moment enters, and no population term
   enters clause 3's exponent. The band may be chosen anywhere in
   `[r_2, ⌊K/3.5937⌋]` — 1444384536983083242 bands, `+2.589625…%` of
   headroom above `r_2` — with the verdict still covering every λ the
   bar admits (section L's one-bit cap). Emptiness, not smallness, is
   the demand: under the honest per-start charge `I_x ≤ M_r(x)` (the
   0/1 collapse is exactly what fails on `E_r`), clause 3's decay
   allowance `C Θ^r |R_r|` is below `C·2^{−9·10^{19}}` at every band in
   the range (certified: `r_2·log₂46 > (A − 2r_2) + 72 + 9·10^{19}`,
   using `a_r ≤ A − 2r` from C's own proof and `|X_r| < 2^{72}`), so a
   single exceptional start overshoots it, and the outright-kill route
   needs the exceptional term to vanish identically. For bands below
   `r_2`, where no collapse is available, the statewise fallback binds:
   a partition `X_r = ⊔_b X_{r,b}` into `O(poly(r))` states, each
   supplying either a direct actual-phase incidence bound or a paired
   zero-mode + signed nonzero-mode bound at the same actual phases —
   never an unpaired moment. Status note: no clause of this bar
   discharges section D's opening hypothesis (the start-side moment "as
   posed"); D stands verbatim as a conditional, and clause 1's
   per-fiber no-go rests on W alone, which is unconditional.
3. **Composition.** Substitute into the exact band census at the chosen
   band(s) and obtain `N_r = 0` outright — a complete kill for the stated
   λ-range — or `N_r/|R_r| ≤ C Θ^r` with `Θ < 1/46`, preserving at least one
   full bit per crossing beyond the 46-fold growth and preserving the
   minimum-order inequalities, as the route by which an empty band is
   reached.

**No-go form.** The program fails the bar if its completion clause is any
unrestricted `max_t N_L(t) ≤ C M/L` or `Σ_t N_L(t)^2 ≤ C M^2/L`; if it measures
the completion constant with a support-normalized measurement (I); if it
supplies a pointwise emptiness lemma in place of the aggregate count (X, the
vacuous-alternative clause); or if it proves a decay law across bands that
never reaches an empty band — decay is how a program reaches an empty band,
never itself the kill. These are mechanical failures, not open-ended requests
for better constants.

The bar is fixed in advance. Altering it requires a deliberate, recorded
correction preserving W, D, X and I verbatim.

## Frontier

- **Held provisionally (rungs above):** T, W, R, D, X, C, I; the universal
  crossing-collision and rotation-defect identities on the companion pages;
  L620's bounded-depth survival-density currency.
- **Open, and the whole program:** for `r ≥ r_2`, how many corner-window
  starts `x` have the tail target `t_x(r) = 2^{A−n_r}x − 3^{k_r}x_{n_r}
  mod L'_r(x)` inside `[S_min(a_r,k_r), S_max(a_r,k_r)]`? One interval, one
  modulus that moves with the start, no ensemble average over completions.
  By the bar's quantifier, `N_r = 0` at the single band `r = r_2` already
  kills every corner cycle with `λ < K/r_2`. For `r < r_2` the completion
  side is still a genuine multiplicity question, but N7(vi) records that the
  instrument decides bands only to `r ≈ 12` there.
- **Open — clause 2's demand:** does
  `E_r = {x ∈ X_r : L'_r(x)·2^{Σd_ν}·3^{Σs_ν} < 2^{2A−K}}` vanish for
  some band `r ∈ [r_2, ⌊K/3.5937⌋]`? Equivalently: the distribution of
  `log₂L'_r(x) + Σd_ν + Σs_ν·log₂3` against the fixed integer `2A−K`,
  at one band. In the enumerable cell `(41,65)` (`r_2 = 12`) the
  population is 9/4,564 at `r_2` and zero at every band `13..20`; the
  toy motivates the question and cannot settle it (its one-band raise
  is +8.3% against the corner's +2.589625…% headroom). The inverse-lcm
  moment at Mertens strength remains a lawful derivation route but is
  no longer a bar clause: on the toys it overprices the criterion
  population by up to `3.89·10^{11}×` and carries no information
  (`> 1`) from `r = 3`.
- **Instrument offer for collapse universality.** The unconditioned
  annealed moment is floor-dominated and already exceeds `46^{-r}` on
  the filed toy range
  ([[research/spine_potential/no_nontrivial_t_cycles_l526/leads/mcld_start_moment_stratification/_index|mcld_start_moment_stratification]]),
  so it cannot be clause 2. A lawful route to `E_r = ∅` must instead
  prove a survivor-conditioned, uniform stratified tail
  `Pr(log₂L'_r ≤ yr) ≤ 2^{-g(y)r}`, composed with the exact
  `Σd_ν + log₂(3)·Σs_ν` criterion. The quenched toy separation
  motivates that theorem but proves no corner asymptotic.
- **Clause 2's original moment form: under-quantified, not
  unsatisfiable.** At a fixed cell the admissible depth set is finite
  (`r ≤ min(K−1, A−K)`), so a finite-window measurement cannot refute
  an eventual-decay clause there and the finite-horizon prefactor
  discharges it vacuously; the operative defect was the missing
  uniformity domain, and the correction above replaces the clause with
  the hypothesis the collapse actually consumes. The conductor display
  ambiguity (mixed modulus vs 3-free projection) is resolved in the
  Object; projected incidence majorizes mixed-modulus incidence.
- **Open:** constants preserving the fixed one-bit margin under composition.
- **Closed by W (do not re-open without defeating it):** the unrestricted
  relative multiplicity clause, and its repair by an `ord_L(2)` hypothesis.
- **Closed by C for `r ≥ r_2`:** any multiplicity estimate at all — the
  quantity is a 0/1 indicator there. N5's periodicity floor is vacuous in the
  same range.
- **Closed above `r_2` — completion-fiber magnitude bounds.** The corrected
  `(4/3)`-escape block estimate
  ([[research/spine_potential/no_nontrivial_t_cycles_l526/leads/completion_fiber_escape_bound/_index|completion_fiber_escape_bound]])
  is a valid magnitude bound, but C makes `N_{L'_r}(t_x(r)) ∈ {0,1}` on the
  active band. Neither a max/mean bound nor the lead's fixed-weight and
  large-modulus repairs can distinguish zero from one there. Reopen on this
  band only as a signed theorem at the actual target forcing the value
  zero; ordinary multiplicity improvements remain relevant solely below
  `r_2`.
- **Closed as a deciding input — alpha-only crossing decay.** The periodic
  survivor cylinder `g = 5, δ_i = 1, h_i = 2` gives `σ_n ≥ 2^{-3n-4}` for
  every `n`
  ([[research/spine_potential/no_nontrivial_t_cycles_l526/leads/alpha_survivor_cylinder_floor/_index|alpha_survivor_cylinder_floor]]).
  Hence no alpha-only survival estimate reaches the bar's `Θ < 1/46`, and
  conditioning cannot lawfully be replaced by the unconditional run law.
  This closes crossing-filter-only implementations, not the
  moving-conductor lane. Reopen as a deciding input only with an
  actual-phase conductor statement that nonhomogeneously exploits primitive
  `c = 1` arithmetic; that statement belongs to the interval-avoidance
  count above.
- **Checked and does not transfer:** the saturation results of
  [[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/moving_cofactor_saturation_wall|moving_cofactor_saturation_wall]]
  cannot supply non-emptiness at the actual moduli. Result 2's bar is
  `min{k−b, a−k−5b}+1 ≈ 1.2e20` (≈ 67 bits) and the actual conductor lcms are
  71–73 bits at the first crossing and 501–546 bits by the eighth.

## Evidence

`evidence/mcld_program/main.py` — exact integers and `Fraction`s, standard
library only, exit 0 required. Forty checks over nine sections: the
transfer identity against direct enumeration on five cells including a
non-3-free modulus; the occupied-fiber wall on four cells and the three
order-independent witness rows with `ord_L(2)` exhausted rather than argued;
the corner thresholds with `46^r > 2^{e(r)}` verified literally for
`1 ≤ r < 400`; the Markov step and the corner exponent; the amplification
factor; the two constants on a saturating and a non-saturating cell; the
`λ` window with N7(iv)'s calibration reproduced; the collapse — the exact
range identity, injectivity above the range with collision below it, the
threshold `r_2` derived from an atom the control can break, the λ band, the
interval measure, the per-prefix criterion with the r = 8 corner sample shown
below it (largest criterion exponent 584 against 2A − K =
446206492835445340474), and the periodicity-translation identity; and the
tail-target transport — on literal shortcut trajectories over two toy corner
cells with every tail enumerated and the survivor condition tested on the
full-word carry directly, the transport identity `survivor ⟺ S(V) ≡ t_x(r)`,
the closed form against the prefix-law route, Result 1's `r = 1`
specialization, the 0/1 collapse count with interval necessity, and the
witnesses that `xΔ mod L'` is the wrong incidence residue. Eight planted
controls, each mutating a live decision path and each exiting 1:
`--control transfer` (a group-ring transition exponent), `wall` (the
fiber-uniqueness detector), `threshold` (the `46^2 > 2^{11}` atom), `amplify`
(the `L/M − 1` factor), `instrument` (the support/modulus divisor), `lambda`
(the `K/r_0` threshold), `collapse` (the `276 > 2^8` atom, which moves the
derived `r_2`), `phase` (`xΔ` in place of the tail target in the transport
check). Expected clean terminal line: `RESULT: PASS (40/40 checks)`.

The corner conductor-lcm sample referenced in L (four deterministic odd starts
strictly inside the window, `r = 1,2,4,8`, 3-free lcms with recursively
Lucas-certified prime factors and minimality-checked orders) is finite
measurement only — not a cycle sample and not a distribution theorem — and its
tail-completion columns are nominal, since the sampled orbits are not
corner-cycle words.

`evidence/mcld_program/phase_distribution.py` — the section P measurement,
standard library only, exit 0 required; two populations x four depths x 2000
starts x two phases (the tail target and the `xΔ` variant), χ² over 20 bins
against the 43.82 critical value, with one planted control (`--control`,
replacing both phases by `x` itself) that flips all sixteen rows at
χ² = 38000. Expected clean terminal line: `RESULT: PASS (16/16 checks)`.

Three engines carry the clause-2 adjudication and the collapse
restatement, standard library only, exact arithmetic, exit 0 required.
`evidence/mcld_program/converge_independent_moment.py` — an independent
exact re-derivation of the two-cell annealed census from the block law
(cells `(41,65)` and `(306,485)`, exhaustive floor-anchored windows), with
the prime-to-three projection identity `L_r(f) = 3^{E_r(f)} L'_r` verified
on 636 live depth-7 prefixes under both removal budgets; expected terminal
line `RESULT: PASS (0 failures)` (21 checks).
`evidence/mcld_program/converge_collapse_population.py` — the criterion
population against the pointwise-scale population and the Markov route
(`P_r`/`C_r`/`M_r` columns), the `r_2` sharpness measurement (criterion
failures 9/4,564 at `r_2 = 12` and zero at every band 13..20 in the
enumerable cell), the separation table, and the 56.0005% band fraction
against section C's printed 56.00%; expected terminal line
`RESULT: PASS (0 failures)` (12 checks).
`evidence/mcld_program/resolve_composition_check.py` — the corner
constants read against this page, the certified rational bound on
`log₂46` by big-int power comparison, the clause-3 decay-allowance
forcing at `r_2` and at `r_max = ⌊K/3.5937⌋` (the `E_r = ∅` demand of
clause 2), and the exact `r_max`/band-count/headroom values; one planted
control (`--control lossy-M`, dropping `a_r ≤ A − 2r`) must exit 1.
Expected clean terminal line: `RESULT: PASS (16/16 checks)`.

## Independent-verification debt

The transfer, wall, threshold, dense-branch, cancellation, and instrument
parts, together with their clean and planted-control evidence, are
author-recorded at tier 0 and owe independent fresh-context adversarial
verification before tier promotion. Provisional reuse retains their tier-0
standing and does not itself trigger review. The collapse-to-interval-membership
result, the tail-target transport identity,
and the pointwise clause-2 universality statement owe the same verification.

The program also owes the full primary-source literature audit. A partial
pass is on the record at
[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/universal_crossing_collision|the
crossing-collision page]] (Literature standing): the adjacent case of the
collision law is verbatim in Simons–de Weger 2005 §2.1 with the gcd
corollary unstated, the general law and the N4/N6/N7/N8 instruments are
NOT-FOUND in the Collatz literature, and the Mertens-type lcm yield shape is
published in the random-integer world (CRSZ 2014, Fernández–Fernández,
Hilberdink–Luca–Tóth) — cite it there; the conductor instance remains the
novelty surface. That pass aims the remaining audit; it does not discharge
it.

## Roadmap

- [x] State the bar in advance.
- [x] Make the rank-weighted transfer operator exact.
- [x] Wall the unrestricted relative completion clause and remove the
      order-hypothesis repair.
- [x] Show the dense regime is void under the program's own moment.
- [x] Identify the surviving obligation as an incidence count in `x`.
- [x] Name the instrument gap that hid the wall.
- [x] Collapse the completion side to interval membership above `r_2`, with the
      exact per-prefix criterion that generates it.
- [x] Pin the survivor phase to the computable tail target `t_x(r)` (the
      transport identity, engine-checked on literal trajectories, with the
      `xΔ` misreading witnessed as wrong).
- [ ] Prove the interval-avoidance count for the moving-modulus tail target —
      one empty band kills its whole λ-range.
- [ ] Prove collapse universality at one band (`E_r = ∅` for some
      `r ∈ [r_2, ⌊K/3.5937⌋]`) and execute the exact composition.

**Next.** The interval-membership count is the entire program above `r_2`: how
many corner-window starts `x` have `t_x(r)` in
`[S_min(a_r,k_r), S_max(a_r,k_r)]`? The transfer operator of T is the tool for
the image's structure, not for a fiber estimate — there is no fiber to
estimate. Section P says the phase shows no visible bias at measurable depth.
The obligation is *not* an equidistribution theorem: this door's index records
`2999134612042387894158` live odd minima (≈ 2^{71.345}) against a modulus above
2^{5.5e20} at `r = ⌊K/2⌋`, so there are vastly fewer starts than residue classes
and a point set cannot equidistribute among more classes than it has points. It
is an **avoidance** statement — for each band `r ≥ r_2`, each of the ≈3e21 live
starts contributes one explicitly computable residue `t_x(r) = 2^{A−n_r}x −
3^{k_r}x_{n_r} mod L'_r(x)`, and all of them must miss
`[S_min(a_r,k_r), S_max(a_r,k_r)]` — and by the bar's quantifier, ONE band of
certificates suffices for its λ-range. A union bound needs only
relative measure below 2^{−71.35} against the interval's
2^{−119282109066400799230}; what is missing is not size but any averaging input
at all, which is exactly why this bar's "O(poly(r)) band states" clause is
load-bearing.
