---
name: spine_potential/L527_g1_tower_kill/leads/positional_height_complexity_fence
desc: |
  Lead: the L528 exclusion mechanism's firing test, stated with no
  reference to a realizer. A universal ceiling H_w(N) + 1 <= 2(3/2)^N on
  the positional height H_w(N) = P_N(1+S_N) makes the firing class the
  purely positional condition (F) liminf_K H*_w(p_w(K))/2^K = 0, and (F)
  is EXACTLY the mechanism's M-uniform firing class. Now two-sided: the
  factor-height inequality (every factor's supercritical excess is under
  log2(H*+1)) and the positional-height dictionary
  (1/2) 2^E <= H* <= (1+O_N) 2^E identify the positional height with the
  maximal window excess up to the ones-count's log, so H*-divergence is
  a window-density condition up to log N (DIV* implies the window form;
  the converse is refuted by an exhibited word), and any height envelope
  caps all runs -- hence all pd depths -- at O(log of the envelope). Two
  branches: any
  DIV* word of polynomial positional height and SUBEXPONENTIAL subword
  complexity has no nonnegative-integer realizer (the G = 0 branch the
  filed growth-grading skips -- there the complexity floor is 2^{N/D},
  not linear); and any DIV* word with liminf p_w(K)/K < kappa = 1.7095
  has none either (the published slope, recovered positionally). Kills
  the whole polynomial-height zero-entropy stratum of L527's supply
  class, which contains W-star and the entire schedule family as
  slivers; the subexponential hypothesis cannot be widened to the
  full-exponential stratum (strata map, full_entropy_corridor witness).
  States the residual exactly and records the open question
  whether H1 forces superlinear complexity -- if it does, the sub-kappa
  branch is vacuous on L527. Candidate proof, tier 0.
tags: []
sources: []
status: open
created: 2026-07-30T20:28:07Z
updated: 2026-07-31T04:31:42Z
---

# spine_potential/L527_g1_tower_kill/leads/positional_height_complexity_fence

[[spine_potential/L527_g1_tower_kill/leads/_index|..]]

[[spine_potential/L527_g1_tower_kill/leads/positional_height_complexity_fence/evidence/_index|evidence/]]: Exact evidence for the positional height-complexity fence.
fhi_main.py (no arguments, exit 0 = green, CHECKS=10): LEMMA 2' against
every window of every length on seven structurally different words;
LEMMA 1' on the same; COROLLARY R' at t in {4,8,16,32,64}; the exact
suffix-multiplier identity at 18 sample N per word; the least-good-q
table rows by exhaustive upward scan from q = 1 -- true minima, pinned
to q = 3, 3, 4, 15, 27, 63 at K = 2..7 (the no-argument gate covers
2 <= K <= 7; the K = 8 row, least q = 140, reproduces via
fhi_main.py <out.json> 8, ~1 min, deliberately not the gate).
fhi_dictionary.py (no arguments, exit 0 = green, CHECKS=11):
THEOREM D' both bounds at every N over every factor on ten words, no
floating-point log2(3) -- every comparison an exact Fraction
comparison -- with five controls pinning the statement's shape (the
half-coefficient mutation, the (1+O_N) mutation, the per-time
all-window regression on 0^m 1 words, the H*-form control, and the
E-unbounded-but-not-DIV* word prod 1^i 0^{2i+2}, whose block-end
heights collapse under (1/2)(3/8)^i while the window excess grows).
main.py (no
arguments, exit 0 = green): three independent computations of the
positional height H_w agree (cylinder carry, P(1+S), seed-1 trajectory);
LEMMA 1's exact integer ceiling on five structured and pseudorandom
words, attained with ratio 1 by the all-ones word; inequality (2.1)
against real integer T-orbits at six seeds; COROLLARY 3's firing at
exact least K for five family members at three seed scales, against
exact integer surrogates for (A*lambda, C_B), with the realizer-aware
and positional firing depths compared; COROLLARY 4's firing at exact
least K on Sturmian complexity; L614's word failing (F) with its
exponential-height signature measured; DIV* status measured for every
test word (the Fibonacci word is NOT DIV*, the slope-1/sqrt(2) word
IS); and the H1-superlinearity probe with its prefix-truncation
artifact diagnosed. vacuity_probe.py: the H1 ceiling on
single-zero-gap geometric words (anchor nonincrease, 3d_{i+1} <=
5d_i + 2, is the pd condition: strict rates below 5/3 pass, the c=2
control's anchor scores rise, and the rounded 5/3 boundary recurrence
with equality steps at (35,59), (59,99), (275,459) keeps every anchor
pd -- the strictness control), H1 and DIV* verified at every swept
rate, the measured LINEAR complexity of those DIV*+H1 words, the slope
sweep to the H1 ceiling showing the floor plateau at 1.9141 > kappa =
1.7095, and the refutation of this pass's own conjectured
p(K) >= L(K) lower bound.
slope_floor_probe.py: the 19/10 floor — extremal pd/H1 exactness,
closed form == direct enumeration, worst-phase ascent to 19/10, the
mass-floor DP, and the open-boundary probes; 22 checks, 5 mutations
fired, exit 0. Thirteen firing mutations across the three main
drivers. Stdlib only; every verdict an integer or Fraction comparison
(floats appear only in display formatting). Checks printed: main.py 76
(+6 mutations), vacuity_probe.py 27 (+2 mutations),
slope_floor_probe.py 22 (5 of them mutation controls), fhi_main.py 10,
fhi_dictionary.py 11 -- 0 failures everywhere.

***

**Lead, tier 0 (author-recorded).** Rungs per clause: LEMMA 1 and
PROPOSITION 2 are *Proved* (own chain, elementary); THEOREM 1 and
COROLLARIES 3–6 are **candidate proofs**, and they cannot exceed the rung of
the imported firing condition, which is filed as a candidate proof awaiting
adversarial audit; every measured table is *computational evidence* at exactly
its stated range; the vacuity question of the last section is an **open
question**, asserted as nothing else.

Conventions: `T(x) = (3x+1)/2` at odd `x`, `x/2` at even. For a parity word
`w = (ω_0, ω_1, …)`, `O_N = Σ_{k<N}ω_k`, `P_N = 3^{O_N}/2^N`, `C_0 = 0`,
`C_{N+1} = 3^{ω_N}C_N + ω_N2^N`, `S_N = Σ_{k<N}ω_k2^k3^{−O_{k+1}} = C_N/3^{O_N}`.
A nonnegative integer `M` **realizes** `w` when `x_N = T^N(M)` has parity word
`w`; the cylinder identity `2^Nx_N = 3^{O_N}M + C_N` then gives
`x_N = P_N(M + S_N)`. `DIV*(w) :≡ P_N(1+S_N) → ∞`, and `H1` is the positional
pd-depth predicate — both per
[[g1_tower/L601_tape_infinitude_form/_index|L601]]. `λ = log₂(3/2)`,
`κ = 1/λ = 1.70951…`.

## The positional height

> **DEFINITION.** `H_w(N) := P_N(1+S_N) = (3^{O_N}+C_N)/2^N` and
> `H*_w(N) := max_{m ≤ N}H_w(m)`.

`H_w` is a function of the word alone. It is the quantity `DIV*` sends to
infinity, and by the cylinder identity it is the trajectory of the seed `1`
along `w`'s instructions, taken in `Q_{>0}` whether or not `1` realizes `w`.

> **LEMMA 1 (universal ceiling).** For every word and every `N`,
> ```
> H_w(N) + 1 <= 2 (3/2)^N,      i.e.   3^{O_N} + C_N + 2^N <= 2*3^N.
> ```

*Proof.* `y_N := H_w(N)` satisfies `y_0 = 1`, `y_{N+1} = (3y_N+1)/2` on a one
and `y_N/2` on a zero. With `U_N = y_N+1 ≥ 1`: on a one `U_{N+1} = (3/2)U_N`;
on a zero `U_{N+1} = (U_N+1)/2 ≤ U_N`. So `U_N ≤ 2(3/2)^N`. ∎
(Executed as the exact integer form on five structured and pseudorandom words;
the all-ones word attains it with ratio exactly `1`, and the mutant constant
`2 → 1` is violated.)

This is
[[spine_potential/L528_g2_prime_top_density_kill/leads/escape_time_complexity_floor/_index|escape_time_complexity_floor]]'s
`U`-ledger read positionally: the same `3/2`-per-odd-step accounting applied to
the seed-`1` trajectory rather than to a hypothetical realizer.

## The factor–height inequality and the positional-height dictionary

Rungs per clause: LEMMA 1′, LEMMA 2′, THEOREM D′, COROLLARY R′, and
COROLLARY F′ are **Proved** (own chain, tier 0); the F1-face reading at the
end is **prose judgment**, labelled. Evidence: `evidence/fhi_main.py` and
`evidence/fhi_dictionary.py` (run commands on the evidence card).

> **LEMMA 1′ (ceiling, ones-count form).** For every word and every `N`,
> ```
> H*_w(N) + 1 <= 2 (3/2)^{O_N},
> ```
> hence `1 + log₂(H*_w(N)+2) ≤ 3 + O_N·log₂(3/2)`.

*Proof.* Exactly LEMMA 1's proof, keeping the ones-count: with `U_j = H_w(j)+1`,
`U` is multiplied by `3/2` on each one and satisfies `U_{j+1} = (U_j+1)/2 ≤ U_j`
on each zero (as `U_j ≥ 1`), so `U_j ≤ (3/2)^{O_j}U_0 ≤ 2(3/2)^{O_N}` for every
`j ≤ N`. ∎

This is LEMMA 1 with `N` replaced by `O_N`; it bites only on zero-heavy words and
is recorded because Corollary F′ below reads the ones-count.

> **LEMMA 2′ (FACTOR–HEIGHT INEQUALITY, the lower-bound companion).** For every
> word `w`, every `N`, and every factor `v` of `w[0..N)`,
> ```
> H*_w(N) + 1 > 3^{O(v)} / 2^{|v|},
> ```
> where `O(v)` is `v`'s ones-count. Equivalently, writing
> `E_w(N) := max{ O(v)·log₂3 − |v| : v a factor of w[0..N), the empty factor
> included }` for the maximal supercritical window excess (so `E_w(N) ≥ 0`),
> `log₂(H*_w(N)+1) > E_w(N)`.

*Proof.* Let `v` occur at `[i, i+|v|) ⊆ [0,N)`. With `U_j = H_w(j)+1`: `U` is
multiplied by exactly `3/2` on each of `v`'s `O(v)` ones and by more than `1/2`
on each of its `|v| − O(v)` zeros (`U_{j+1} = (U_j+1)/2 > U_j/2`, as `U_j > 1`
because `H_w > 0` throughout from `H_w(0) = 1`). So
`U_{i+|v|} ≥ (3/2)^{O(v)}2^{−(|v|−O(v))}U_i = (3^{O(v)}/2^{|v|})U_i > 3^{O(v)}/2^{|v|}`
(the first comparison is an equality when `v` has no zeros; the final strictness
is `U_i > 1` either way), and `H*_w(N)+1 ≥ U_{i+|v|}`. For the empty factor the
claim is `H*_w(N)+1 > 1`, i.e. `H*_w(N) > 0`, immediate from `H_w(0) = 1`. ∎

> **COROLLARY R′ (runs).** If `1^t` is a factor of `w[0..N)` then
> `H*_w(N) > (3/2)^t − 1`.

> **COROLLARY F′ (full language forces height).** Let `R_w(K)` be the appearance
> horizon (`1 +` the largest first-occurrence start of a length-`K` factor —
> under this convention `p_w(K) ≤ R_w(K)` for every word, since distinct factors
> have distinct first-occurrence starts, all `< R_w(K)`) and `h_K := R_w(K)+K`.
> If `p_w(K) = 2^K` then `1^K` occurs inside `w[0..h_K)`, so
> ```
> H*_w(h_K) > (3/2)^K − 1     and     1 + log₂(H*_w(h_K)+2) > 1 + K·log₂(3/2).
> ```
> More generally, for any `K` and any factor `v` of `w[0..h_K)`,
> `log₂(H*_w(h_K)+1) > O(v)log₂3 − |v|`.

> **THEOREM D′ (POSITIONAL-HEIGHT DICTIONARY — LEMMA 2′ made two-sided).** Write
> `ε(i,j) := (O_j − O_i)log₂3 − (j − i)` for the supercritical excess of the
> window `[i,j)`, so `E_w(N) = max{ε(i,j) : 0 ≤ i ≤ j ≤ N}` (the empty factor
> included, `E_w(N) ≥ 0`). Then for every word and every `N`,
> ```
> (1/2)·2^{E_w(N)}  <=  H*_w(N)  <=  (1 + O_N)·2^{E_w(N)},
> ```
> i.e. `log₂H*_w(N) = E_w(N) + θ` with `−1 ≤ θ ≤ log₂(1+O_N)`.

*Proof.* L601's `C_N = Σ_{k<N, ω_k=1}3^{O_N−O_{k+1}}2^k` divided by `2^N` and
added to `P_N` gives the exact expansion

> `H_w(j) = 2^{ε(0,j)} + ½·Σ_{k<j, ω_k=1} 2^{ε(k+1,j)}` — **the `½` is
> load-bearing** — whose window-starts are `0` and the one-successors.

*Upper:* at each `j ≤ N` the expansion has `1 + O_j` terms, each at most
`2^{ε(i,j)} ≤ 2^{E_w(N)}` and all but the first carrying the coefficient `½`, so
`H_w(j) ≤ (1 + O_j/2)·2^{E_w(N)} ≤ (1+O_N)·2^{E_w(N)}`; take the max over `j`.
*Lower:* by LEMMA 2′ at a maximising factor, `H*_w(N) + 1 > 2^{E_w(N)}`. If
`2^{E_w(N)} ≥ 2` this gives `H*_w(N) > 2^{E_w(N)} − 1 ≥ ½·2^{E_w(N)}`; if
`2^{E_w(N)} < 2` then already `H*_w(N) ≥ H_w(0) = 1 > ½·2^{E_w(N)}`. ∎

The lower half is deliberately **not** argued from the expansion: a maximising
window absorbs ones leftward (extending across a one raises the excess by
`log₂3 − 1 > 0`), so its start is `0` or a zero-successor — and zero-successor
windows are exactly the ones the expansion does not carry. Per-time the
expansion cannot give the bound at all: on `0^m1` (`m ≥ 3`),
`H_w(m+1) = 3/2^{m+1} + ½ < ¾ = ½·2^{E_w(m+1)}`. The two-sided statement is
about `H*`, and its lower half is LEMMA 2′; `evidence/fhi_dictionary.py` pins
this with a regression control.

**Consequences.**

- **The dictionary reads on `H*`, not on `H`:**
  `E_w(N) → ∞ ⟹ H*_w(N) → ∞` (the lower half) and
  `DIV*(w) ⟹ E_w(N) + log₂(1+O_N) → ∞` (the upper half). The
  converse-shaped strengthening `E_w(N) → ∞ ⟹ DIV*(w)` is **false**: `E` is
  a prefix maximum and survives any later collapse of `H`. Counterexample,
  recorded as a firing control in `evidence/fhi_dictionary.py`: on
  `w = ∏_{i≥1} 1^i 0^{2i+2}` the prefix through block `i` contains `1^i`, so
  `2^{E_w(N)} ≥ (3/2)^i → ∞`, while the exact block-end heights obey
  `H ≤ (1/2)(3/8)^i → 0` — a subsequence of `H_w` tends to `0` and `DIV*(w)`
  fails. So `DIV*` is not itself a window-density condition; it is sandwiched
  one-sidedly as displayed, and only `H*`-divergence is pinned to window
  density up to `log N`.
- **A height envelope caps every window:** `H*_w(N) ≤ Φ(N)` gives
  `O(v)log₂3 ≤ |v| + 1 + log₂Φ(N)` for every factor `v` of `w[0..N)`, and every
  `1`-run in the prefix has length `< κ·(1 + log₂Φ(N))`, `κ = 1.70951`.
  **Polynomial positional height caps all runs — hence all pd depths — at
  `O(log N)`.** So an L527 counterexample of polynomial positional height has H1
  depths growing no faster than logarithmically. This reaches the
  positive-entropy polynomial-height case that this page's COROLLARY 3 does not
  (COROLLARY 3 needs `p_w(K) = 2^{o(K)}`).

**Contrapositive reading, which is the usable direction.** A height ceiling
forbids supercritical windows: if `H*_w(N) ≤ B` then **every** factor `v` of
`w[0..N)` obeys `O(v)·log₂3 ≤ |v| + log₂(B+1)` — a uniform per-window density
ceiling with additive slack `log₂(B+1)/log₂3`, positional, with no realizer and
no per-orbit constant. In L261's face vocabulary: a bounded-height prefix has no
`F2` (supercritical) window at all beyond that slack, so it lives entirely on the
`F1` side. **Prose judgment** on the face identification; the inequality itself is
*Proved*.

## The fence

> **THEOREM 1 (candidate proof, tier 0, own chain).** Let `DIV*(w)` hold and
> ```
> liminf_{K→∞}  H*_w(p_w(K)) / 2^K  =  0.                       (F)
> ```
> Then no nonnegative integer realizes `w`; equivalently `w`'s least cylinder
> representatives are unbounded and `ν(w)` has infinitely many nonzero binary
> digits.

*Proof.* `M = 0` realizes only `0^∞`, for which `H(N) = 2^{−N} → 0`, so
`DIV*(w)` excludes it. Let `M ≥ 1` realize `w`. Since `M ≥ 1` and `S_N ≥ 0`,
`M + S_N ≤ M + MS_N`, so

```
x_N = P_N(M+S_N) <= M P_N(1+S_N) = M H_w(N) <= M H*_w(N),
```

and `Φ(N) := M·H*_w(N) + 1` is a nondecreasing envelope with `x_N + 1 ≤ Φ(N)`.
`DIV*` gives `x_N ≥ H_w(N) → ∞`, so the orbit's values are pairwise distinct (a
repeat forces an eventually periodic, hence bounded, forward orbit). The
firing condition of
[[spine_potential/L528_g2_prime_top_density_kill/leads/height_complexity_collision/_index|height_complexity_collision]]
(candidate proof; its own input is
[[wall/wallb/d1/L260_schedule_rigidity/_index|L260]](T1), tier 2) then forces
`2^K + 2 ≤ M·H*_w(p_w(K)) + 1` for every `K ≥ 1`, which (F) contradicts at some
`K`. The passage from "no nonnegative integer realizes `w`" to the tape
statement is the elementary direction of the CYLINDER EQUIVALENCE on
[[spine_potential/L529_no_divergent_orbit/leads/dual_completion_demand_law/_index|dual_completion_demand_law]];
**no converse "rational tape ⟹ eventually periodic" is used.** ∎

> **PROPOSITION 2 (F is exactly the `M`-uniform firing class).** (F) holds iff
> for every `M ≥ 1` the set of `K` at which the firing inequality fails is
> infinite.

*Proof.* (⇒) as above, along the liminf subsequence. (⇐) given `ε > 0` take
`M = ⌈1/ε⌉`: infinitely many `K` give `H*_w(p_w(K)) < ε(2^K+1)`, so the liminf
is `≤ ε`. ∎

So (F) is not a convenient sufficient condition — it is the filed mechanism's
own firing test with the realizer eliminated.

## The two branches

> **COROLLARY 3 (polynomial-height branch).** If `DIV*(w)`,
> `H*_w(N) = O(N^D)` for some fixed `D ≥ 0`, and `p_w(K) = 2^{o(K)}`, then (F)
> holds: no nonnegative integer realizes `w`.

*Proof.* `H*_w(p_w(K)) = O(2^{o(K)·D}) = 2^{o(K)} = o(2^K)`. ∎

Equivalently in the filed vocabulary: Theorem A of
`escape_time_complexity_floor` gives `p_w(N) ≥ τ(N) = min{j : x_j+1 > 2^N}`,
and a polynomially bounded orbit `x_j ≤ cj^D` has
`τ(N) ≥ ((2^N−1)/c)^{1/D}`, i.e. an **exponential** complexity floor
`p_w(N) ≥ 2^{N/D}/c^{1/D}`. **This is the branch the filed gradings skip.**
Corollary A1 grades the floor at the maximal growth rate (`κ`, the published
slope); Theorem B grades it at `G = limsup log₂(x_j+1)/j ∈ (0,λ]` as
`liminf p_w(N)/N ≥ 1/G` — linear in `N`, and vacuous as `G → 0`. Polynomial
height is exactly `G = 0`, where the floor is exponential.

> **COROLLARY 4 (exponential-height branch — the published slope,
> positionally).** If `DIV*(w)` and `liminf_K p_w(K)/K < κ`, then (F) holds.

*Proof.* Lemma 1 gives `H*_w(n) ≤ 2^{λn+1}` for every word with no hypothesis;
along a subsequence `λp_w(K)+1−K → −∞`. ∎

Corollary 4 is not new mathematics — it is Corollary A1, i.e. the published
Dubickas floor this corpus already records at slope `1.7095`. What Lemma 1 adds
is that the threshold needs no realizer and no per-orbit constant.

> **COROLLARY 5 (intermediate heights).** If `H*_w(N) ≤ c·2^{N^θ}` with
> `θ ∈ (0,1)` and `p_w(K) = o(K^{1/θ})`, then (F) holds.

The three are one monotone conjugacy: **an envelope on the positional height
forces the complexity floor `Φ^{-1}(2^K)`, and the mechanism fires exactly
where a word's complexity sits below its own conjugate floor.**

## What this kills on L527's supply class, and the exact residual

> **COROLLARY 6 (stratum kill).** (TIF\*)'s conclusion holds at every
> `w ∈ DIV* ∧ H1` satisfying either (1) `H*_w(N) = O(N^D)` and
> `p_w(K) = 2^{o(K)}`, or (2) `liminf_K p_w(K)/K < κ`. **The
> polynomial-height subexponential-complexity stratum of L527's supply class
> is dead.**

Neither branch consumes `H1`; it enters only to place the statement inside
L527's supply class.

> **RESIDUAL (exact).** TIF\* remains open exactly on
> `{w : DIV*(w) ∧ H1(w), liminf_K H*_w(p_w(K))/2^K > 0}`. On the sub-part of
> that set with memberwise exponential height and memberwise exponential
> complexity, the corrected CAP law carried by
> `height_complexity_collision` (its content now lives in
> `band_to_digit_transfer`'s demand-law flank) localizes this mechanism's
> possible firing to the finite range `1 ≤ K < K_0(γ,h)` — eventual finite
> localization, **not** a fence: the finite range is undischarged, a fixed
> hypothetical realizer can still be killed at one small `K`, and no broad
> entropy/height class is thereby placed beyond every refinement.

Nothing here closes L527, closes a map gap, or licenses a "reduction" label:
the fourth-lane identification of L527's demand with the dual-completion normal
form remains an **equivalent formulation**
(`dual_completion_demand_law`).

## Subsumption of the filed instance kills

- **W★** (`pd_ladder_and_h1_reach`): `P_n ≤ 2^{14}(n+2)^{3/5}`, `S_n ≤ n/3`
  give `H*(n) = O(n^{8/5})`, and `p_{W★}(K) ≤ 13K²`. Corollary 3 applies.
- **The schedule family `𝒲`** (same lead, the family section): `P_n ≤
  C_B(n+2)^{Aλ}`, `S_n ≤ n/3` give `H*(n) = O(n^{Aλ+1})`, and
  `p_{W(D)}(K) ≤ 256(K+1)²`. Corollary 3 applies to **every** `D ∈ Π` at once,
  with no rotation coding and no per-member firing computation.

So those pages' *kill* steps are Corollary 3 instantiated. What remains their
own content is the construction and its class membership — polynomial height,
`DIV*`, `H1`, and the quadratic complexity bound. That work is not subsumed;
the kill is.

**Cost of the positional form, stated.** Bounding `x_N ≤ M·H_w(N)` is lossier
than `P_n(M+S_n)` by a factor `≤ M` in the `S`-term, shifting the firing depth
by `≤ log₂M` — harmless, since the firing depth already depends on `M`.
Measured on `a = 1, b = 20`: least firing `K` is `52, 74, 158` positionally
against `52, 54, 137` realizer-aware, at `M = 1, 2^{20}, 2^{100}`.

## The full-exponential, polynomial-height stratum (candidate inhabitation)

The exclusion branch above kills every `DIV*` word of polynomial positional
height and **subexponential** subword complexity. That hypothesis **cannot be
widened to the full-exponential stratum**: the balanced corridor
[[spine_potential/L527_g1_tower_kill/leads/full_entropy_corridor/_index|w_FE]]
inhabits `DIV* ∧ H1` with `p_w(K) ≥ 2^{⌊K/3⌋}` and
`H*_w(N) ≤ 2^{16}(N+2)^{23/5}` — polynomial height, exponential complexity —
so the branch does not fire on it, and in fact the strongest
arbitrary-polynomial appearance-height cap `(H_∞)` holds on the witness.

This completes the strata map on this page's own axis:

| complexity stratum | cap `(H_∞)` | instrument status |
|---|---|---|
| `p_w(K) = poly(K)` | impossible (C1) | no instrument — the cap cannot even be stated |
| `p_w(K) = 2^{Θ(√K)}` | holds on `W_dB` | inhabited, cap satisfied |
| `p_w(K) = 2^{Θ(K)}` | holds on `w_FE` | inhabited, cap satisfied |

Consequence, stated at the rung the witnesses hold (candidate proof): no
instrument reading only positional entropy, appearance, and height can thin
the full-exponential stratum — and the stratum question is CLOSED at the top:
the class contains a word whose factor language is the full shift
(`p_w(K) = 2^K` for every `K`, entropy exactly `1`, cap satisfied;
[[spine_potential/L527_g1_tower_kill/leads/full_entropy_corridor/_index|full_entropy_corridor]],
ceiling section, tier 0 candidate proof), so there is no wider single-word
stratum left to inhabit. The metric-size coordinates are the ones that remain
quantitative: `DIV*` pins cumulative ones-density to `≥ log₃2` (sharp) and
class dimension to `≤ H(log₃2) = 0.94996 < 1`
([[spine_potential/L527_g1_tower_kill/leads/corridor_family_dimension/_index|corridor_family_dimension]]),
while integrality of `ν(w)` remains the sole thin layer named by
[[g1_tower/L601_tape_infinitude_form/_index|L601]].

## L614 is not touched

[[g1_tower/L614_supply_side_positional_saturation/_index|L614]]'s saturation
word has linearly growing run depths, hence exponential positional height
(measured `log₂H(N)/N → 0.557`), and complexity `≥ K²/72`. It satisfies neither
branch, and (F) fails for it decisively: measured
`log₂(H*(p(K))/2^K) = −3, 2, 10, 24, 42, 65` at `K = 8, 12, 16, 20, 24, 28`,
rising without bound, and at `M = 2^{64}` the firing inequality holds at every
tested `K`. Consistent with L614's filed all-`K` reverse-firing obstruction,
which this page must and does respect.

## Inhabitation, and one open question

**The sub-`κ` branch is inhabited, by classical words.** A Sturmian word of
irrational slope `δ` has `p(K) = K+1 < κK` and bounded height discrepancy, so
`P_N = 2^{N(δlog₂3−1)+O(1)}`; for `δ > 1/log₂3 = 0.63093…` the positional
height grows exponentially and `DIV*` holds, so Corollary 4 kills the word.
Measured: slope `1/√2 = 0.7071` gives `log₂ sup H = 123, 243, 485, 726` at
`N = 1000, 2000, 4000, 6000` (`DIV*`), while the Fibonacci word
(`δ = 1/φ = 0.618 < 0.63093`) has `sup H = 31.61` over 6000 letters — **not**
`DIV*`, so Corollary 4 says nothing about it.

**But no Sturmian word is in L527's supply class.** Sturmian words have
bounded maximal runs (measured: `3` at slope `1/√2`, `2` for Fibonacci), while
`H1` needs pd depths `→ ∞`, hence unbounded runs.

The question this raises — **does `H1` force `p_w(K)/K → ∞`?** — was asked and
then **answered NO** in the same pass. The answer, and what replaced the
question, is the next section.

## The sub-`κ` stratum of `DIV* ∧ H1`: an H1 slope floor at ≈ 1.914

Take L614's shape with its growth rate as a parameter: single-zero gaps,
`w = 1^{d_0}01^{d_1}01^{d_2}0⋯` with `d_i ≈ d_0c^i`. Two exact constraints
collide.

> **The H1 ceiling (nonincreasing anchor scores; `c ≤ 5/3` at the boundary).**
> With `r_{i+1} = r_i + d_i + 1` and the L577 anchor score `B_i = 3d_i − 2r_i`,
> `B_{i+1} − B_i = 3d_{i+1} − 5d_i − 2`, so the anchor scores are
> **nonincreasing** — every anchor pd — exactly when `3d_{i+1} ≤ 5d_i + 2` at
> every step. Strict decrease (`<`) is sufficient, not necessary: the rounded
> boundary recurrence `d_{i+1} = ⌊(5d_i+2)/3⌋` (the extremal `W₅/₃` below)
> meets equality at `(d_i, d_{i+1}) = (35,59), (59,99), (275,459), …` yet
> keeps every anchor pd with depths `→ ∞` — recorded as a firing control in
> `evidence/vacuity_probe.py`. `H1` needs in addition that the pd predicate is
> defined (`A_k = 3v_k − 2k → −∞`, i.e. `B_i → −∞`: strict drops recur) and
> that the clearance `Q_i = 3d_{i+1} − 2 → ∞` (least pd depth `⌈Q_i/5⌉ → ∞`);
> both hold at every strictly geometric rate `c < 5/3` and on the boundary
> recurrence. On strictly geometric rates the dichotomy is by `c` against
> `5/3`: executed at every rate swept, with the control `c = 2` producing
> *rising* anchor scores (no pd time).

**These words are `DIV* ∧ H1` and have LINEAR subword complexity.** Measured
`p(K)/K` at `K = 32…512`: `2.09 → 2.23` at `c = 3/2`, `1.91 → 2.04` at
`c = 8/5`, `1.84 → 1.96` at `c = 33/20`; `DIV*` holds with exponential
positional height (`log₂H(N)/N → 0.581`, i.e. `→ λ`, so the sub-`κ` branch is
the live one). **So `H1` does not force superlinear complexity.**

> **What is measured instead: an H1 slope floor.** Sweeping `c` up to the
> ceiling — `c = 1.5, 1.6, 1.65, 1.66, 1.666, 1.6666`, `H1` verified exactly at
> each — the slope `min_{K∈{128,256,512}} p(K)/K` falls **monotonically and
> then plateaus**: `2.2305, 2.0234, 1.9492, 1.9219, 1.9141, 1.9141`. It never
> reaches `κ = 1.70951…`. And just **above** the ceiling, at `c = 5/2`, the
> slope drops to `1.3359 < κ` while `H1` fails.

So on this shape `κ` sits in the gap between the H1-feasible slope floor
(`≈ 1.914`) and the H1-infeasible regime (`≈ 1.336`): the mechanism's threshold
lands **just below** what `H1` permits. **On this shape the sub-`κ` stratum of
`DIV* ∧ H1` is empty, by a measured margin of about `0.2` in slope** — hence the
published `κ` floor, and every instrument aimed at the sub-`κ` linear stratum,
do **no work** on this part of L527's supply class.

> **What is NOT established.** (i) This is one shape (single-zero gaps,
> geometric growth); no claim is made for `DIV* ∧ H1` in general. (ii) The
> plateau at `1.9141` is measured on `K ≤ 512` over 400,000-letter prefixes;
> the next section states the floor as exactly `19/10` on the whole
> single-zero eventually-strictly-increasing shape class (candidate proof);
> the finite-`K` ratios along `K_i = d_i+2` sit strictly above `19/10` from
> `i = 58` onward (the earlier from-below clause is refuted — see the
> EXTREMAL block's repair). (iii) **A lower-bound argument for the floor was conjectured and
> refuted by its own measurement**, and is recorded so nobody
> retries it: the tempting claim is that every length-`K` window inside the
> initial segment covering all blocks with `d_i ≤ K` is a distinct factor, giving
> `p(K) ≥ L(K) ≈ (c/(c−1))K`, whence sub-`κ` would need `c > κ/(κ−1) = 2.40944`
> against `c < 5/3`. The arithmetic is sound; **the premise is false** — those
> windows are not pairwise distinct, and `p(K) < L(K)` is measured at
> `(c,K) = (3/2, 128)`: `L = 309`, `p = 289`; also `(3/2, 256)`: `696` vs `587`,
> `(8/5, 128)`: `286` vs `259`, `(8/5, 512)`: `1176` vs `1043`.

> **The sharpened open question.** Is there a constant `κ_{H1} > κ` such
> that every `DIV* ∧ H1` word has `liminf_K p_w(K)/K ≥ κ_{H1}`? On the
> single-zero eventually-strictly-increasing shape class the answer is
> filed at candidate-proof rung: the floor is exactly `19/10` (next
> section). Whether `19/10`
> binds all of `DIV* ∧ H1` — repetitions and bounded gaps measure and
> argue above it; unbounded gaps are the open boundary — is the live form.
> A proof retires the whole sub-`κ` lane as vacuous on L527's supply
> class; a counterexample of slope below `κ` would come pre-killed by
> Corollary 4.

## The floor is exactly `19/10` on the single-zero shape class (candidate proof)

The measured plateau above is a theorem at candidate-proof rung. Let `𝒮` be the class of words
`1^{d_0}01^{d_1}01^{d_2}0⋯` — every gap a single zero — whose run values
`(d_i)` are eventually strictly increasing. `𝒮` contains every sweep word
above and [[g1_tower/L614_supply_side_positional_saturation/_index|L614]]'s
word; it does not contain the `𝒲` family (block gaps).

> **LEMMA (score ceiling ⟹ position floor; Proved, elementary).** If `w`
> admits at least one pd time, then `A*(w) := sup_k(3v_k − 2k) < ∞` and is
> attained, and every maximal run of value `d` anchored at position `r` has
> `3d − 2r ≤ A*`: **a run of value `d` cannot start before position
> `(3d − A*)/2`.** Under `H1` (non-vacuous, pd times recurring — the reading
> [[spine_potential/L527_g1_tower_kill/_index|L527]]'s kernel machinery fixes
> on orbits) the hypothesis holds. Words with no pd time (e.g. factorial run
> growth, anchor scores rising) are outside `H1` and outside every claim
> here.

*Proof.* At the least pd time `k₁`: `A_{k₁} ≥ A_l` for all `l > k₁`, so
`sup A = max_{l ≤ k₁} A_l`, attained; the anchor of a `d`-run scores
`3d − 2r`. ∎

> **MASS FLOOR (Proved).** For `w ∈ 𝒮` with a pd time, enumerating the
> distinct tail run values `v_1 < v_2 < ⋯`: for every `ε > 0` there is `C_ε`
> with `Σ_{v_l < v_j} v_l ≥ (3/2 − ε)v_j − C_ε` for all `j`. (Position `=`
> gap count `+` run mass; gap count is `O(√mass)` since distinct integers
> below `x` have mass `≥ (count)²/2`.)

> **FACTOR COUNT (Proved).** For `w ∈ 𝒮` and `K` past twice the pre-tail
> length:
> `p_w(K) ≥ 1 + K + Σ_{j≥2, v_j ≤ K−2}(min(v_{j−1}, K−2−v_j) + 1)`.
> The three families — `1^K`; `1^a01^{K−1−a}` for all `a` (realized between
> consecutive long runs); and, per tail value `v_j ≤ K−2` and offset
> `a ≤ min(v_{j−1}, K−2−v_j)`, the `≥2`-zero factor `1^a01^{v_j}0⋯` — are
> pairwise disjoint, and within the third family the string determines
> `(v_j, a)` (first-zero position and inter-zero distance; tail values occur
> once).

> **THEOREM (the `19/10` floor; candidate proof, tier 0, own chain).** Every
> `w ∈ 𝒮` admitting a pd time — in particular every supply-class word
> `DIV* ∧ H1` in `𝒮` — satisfies
> ```
> liminf_{K→∞} p_w(K)/K ≥ 19/10.
> ```
> `DIV*` is not used; `H1` enters only through the Lemma.

*Proof.* It suffices that `F(K) := Σ_{j≥2, v_j ≤ K−2} min(v_{j−1}, K−2−v_j)
≥ (9/10 − O(ε))K − O_ε(1)`. Normalize by `L = K−2` (hats). Let `u` be the
largest value `≤ L/2` (it exists for large `K`: the smallest tail value has
empty mass below it, so the mass floor bounds it by a constant), let
`u < w_1 < ⋯ < w_t ≤ L` be the top values, and `m_u` the mass up to `u`.
Values `≤ u` contribute their predecessors, total `m_u − u`; the `w_1` term
is `min(u, L−w_1)`; each `w_s` (`s ≥ 2`) contributes exactly `L − w_s ≥ 0`
(its predecessor exceeds `L/2 ≥ L − w_s`); drop `s ≥ 3`. The mass floor
gives three constraints (up to `ε`, `C_ε`): `m̂_u ≥ (5/2)û` (hereditary at
`u`), `m̂_u ≥ (3/2)ŵ_1`, and `m̂_u + ŵ_1 ≥ (3/2)Ŵ₂` where `Ŵ₂ := ŵ_2` if
`t ≥ 2` else `1` (closing constraint: the next value beyond `L`). If `t = 0`:
`F/L ≥ m̂_u − û ≥ 3/2 − 1/2 = 1`. Case `û ≤ 1−ŵ_1`:
`F/L ≥ m̂_u + (1−Ŵ₂) ≥ max((3/2)ŵ_1, (3/2)Ŵ₂ − ŵ_1) + 1 − Ŵ₂ ≥ (9/10)Ŵ₂ +
1 − Ŵ₂ = 1 − Ŵ₂/10 ≥ 9/10` (the max is minimized at `ŵ_1 = (3/5)Ŵ₂`).
Case `û > 1−ŵ_1`: `F/L ≥ m̂_u − û + (1−ŵ_1)`; if `û ≤ (3/5)ŵ_1` use
`m̂_u ≥ (3/2)ŵ_1`: `F/L ≥ (3/2)ŵ_1 − (3/5)ŵ_1 + 1 − ŵ_1 = 1 − ŵ_1/10`; if
`û > (3/5)ŵ_1` use `m̂_u ≥ (5/2)û`: `F/L ≥ (3/2)û + 1 − ŵ_1 > 1 − ŵ_1/10`.
Let `ε ↓ 0`. ∎

Every constant is a ratio of `2, 3, 5` from the score `A_k = 3v_k − 2k`: the
`3/2` is the position floor, the `3/5` its inverse growth cap, and
`9/10 = (3/2)·(3/5)`; the leading `1` is the single-zero boundary family.

> **EXTREMAL (candidate proof + computational evidence; approach clause
> repaired at the regrade steward's exact finding).** `d_0 = 21`,
> `d_{i+1} = ⌊(5d_i+2)/3⌋`: the word `W₅/₃ ∈ 𝒮` is `DIV* ∧ H1` (anchor drops
> in `{0,1,2}`, all anchors pd, depths `d_i → ∞`; ones-density `→ 1`), its
> factor count is **exactly** `1 + K + Σ_{i≥1, d_i≤K−2}(min(d_{i−1},
> K−2−d_i)+1)`, and `liminf_K p(K)/K = 19/10` — the limit along
> `K_i = d_i+2`, with interior-phase maximum `1 + 15/16`. So `19/10` is
> attained as that limit: the floor is exact on `𝒮`. The exact ratios at
> `K_i = d_i+2` do **not** approach the limit from below: they are strictly
> above `19/10` from `i = 58` onward — the independent repair-regrade
> steward (`main.collatz.verify_fence_regrade`) exhibited the exact
> counterexample at `i = 58`, refuting this page's earlier "approached
> from below" clause and its `≈ (9/10)(3/5)^m` deficit gloss (the author
> evidence leg had checked indices `i < 30` only, and the observed
> below-and-ascending behavior does not persist; the limit value and the
> floor are unaffected — the steward's keeper leg carrying the exact
> computation is runnable under its node's `harness/`). The same phase
> analysis at general
> ratio `c < 5/3` gives `liminf p/K = 1 + min_φ[min(φ/c, 1−φ) + φ/(c(c−1))]`
> — `2.222 (c=3/2)`, `2.026 (c=8/5)` — matching the measured sweep above and
> explaining its plateau.

> **CONSEQUENCE (stratum vacuity on `𝒮`; candidate proof, conditional on the
> floor theorem above).** On `𝒮` the sub-`κ`
> stratum of `DIV* ∧ H1` is empty: `19/10 > κ = 1.70951…` by margin
> `≈ 0.19`. Corollary 4, the published `κ` floor, and every sub-`κ`
> instrument are **vacuous on `𝒮`**, and `19/10` is the exact constant a
> sub-threshold instrument must beat there. The comparison is like-for-like:
> both the floor and the `κ`-instruments are `liminf` statements.

**Boundary of the claim.** Bounded gaps (`≤ Ḡ`): the proof survives verbatim
with `O(Ḡ/K)` degradation (gap mass is `o(run mass)`; measured: the `g ≡ 2`
extremal variant tracks the single-zero count at equal `K` within `0.006`) —
rung candidate proof, stated as a remark. Unbounded gaps are the open
boundary: they relieve the mass floor (position bought with zeros) at the
price of a second boundary family and `DIV*` height pressure (a gap of
length `g` needs banked `log₂`-height `≥ g`, and height buys at most `λ` per
letter — where `κ` re-enters). Probed shapes stay well above: staircase
repetitions at `c = 5/3` measure `2.38…2.74`, a gap-financed shape
(`ρ = 1.9`, `μ = 1/2`) measures `3.49…3.82`. **No general-`κ_{H1}` claim is
made.** No realizer, no L260, no firing condition, and no Bernstein–Lagarias
statement is consumed anywhere in this section.

Evidence: `evidence/slope_floor_probe.py` — exact integers/Fractions, every
leg mutation-controlled; 22 checks, 5 mutations fired, 0 failures, exit 0.

## Novelty, and what is owed

The **mechanism is entirely filed and is not new here** — Theorem A / the
firing condition, resting on L260(T1) (tier 2). Corollary 4 is the filed
Corollary A1, i.e. the published Dubickas slope. What this page adds:
(α) the `G = 0` branch of the growth grading, where the floor is exponential
rather than linear; (β) Lemma 1 and the `M`-uniform positional form (F), with
Proposition 2's exactness; (γ) Corollary 6, the class-level statement.

**Prior art is OWED, not discharged.** Corollary 3 is a two-line consequence
of the same pigeonhole and may be folklore or published. A targeted
web sweep was run (three queries): it confirms Dubickas' linear slope as the
published frontier on Collatz-word complexity and surfaced no statement of the
polynomial-height exponential floor, nor of any H1-conditional slope floor.
Folklore risk remains until a full literature pass, so novelty grading stays
owed. The
corpus-internal rename check WAS run: no door claims this object, and no page
under `math/` states the polynomial-height/subexponential-complexity fence
(the zero-entropy work at
[[wall/wallb/d1/L261_cf_ladder/_index|L261]],
[[g2_divergence/z/L313_critical_line_residue_routing/_index|L313]],
[[g2_divergence/z/L362_zk_fence_sentence/_index|L362]] and
[[g2_divergence/z/L441_cf_lock_partial_closing_theorem/_index|L441]] is the
G2′ CF-ladder mechanism against mechanical words of slope `1/log₂3` — a
different mechanism on a different object).
