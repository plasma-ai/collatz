/-
Collatz/SpinePotential/L112_GermChannelLockin/Statement.lean -- the
statement of claim L112 (germ channel lock-in, stage 2).

Wiki claim: wiki/theory/spine_potential/L112_germ_channel_lockin.
Statement field: Let Syr(n) = (3n + 1)/2^{v(n)} on odd n. A germ is a negative
rational T-periodic point xi with odd denominator (an odd 2-adic
unit); its channel is its periodic Syracuse v-word rotated to
xi's phase. The known Collatz germ system is the three known
negative cycles: -1 with word (1); (-5, -7) with word (1, 2);
(-17, -25, -37, -55, -41, -61, -91) with word
(1, 1, 1, 2, 1, 1, 4). For odd n and germ point x,
depth(n, x) := v2(n - x); the local height of germ point xi'
seen from cycle point c != xi' is H(c, xi') := v2(c - xi');
H_max := max over ordered pairs of distinct points = 5 for the
known system, attained at H(-5, -37). Let n be odd with exact
entry depth d = depth(n, xi) >= 1. Then: (i) LOCK-IN: n's v-word
agrees with xi's channel until a first divergence block with
valuations (A, B) (orbit's vs channel's, A != B); at every
in-lock odd point after h agreement halvings the residual depth
is exactly d - h; the residual at the divergence point is
exactly min(A, B); the halvings consumed THROUGH the divergence
block are exactly d + (A - B)^+ >= d, with equality iff A < B
(undershoot exit); divergence always occurs, and every odd orbit
point with consumed < d is in-lock. (ii) HEIGHT CAP / TIE
DICHOTOMY: at every in-lock odd point m with residual r >= 1,
against every germ point xi' != c of the system (c the flowed
cycle point at that phase; same cycle included): if
r != H(c, xi') then depth(m, xi') = min(r, H(c, xi')); if
r = H(c, xi') (the tie) then depth(m, xi') >= H(c, xi') + 1,
with no upper bound. Hence strictly inside the halvings horizon
(consumed < d), above-height arrival <=> tie, and the
above-height, non-tie, in-horizon region is EMPTY. (iii)
BOUNDARY SHARPNESS: for every ordered pair of germ points
(xi_1, xi_2) (same cycle allowed), every exit configuration (j
full periods plus i blocks of xi_1's word, next channel
valuation B := W_1[i] >= 2), and EVERY target depth d2 >= 1, the
composite word U = W_1-prefix (e_agree halvings) . (A = B - 1) .
W_2-prefix (e_2 halvings) . closing divergence block is realized
by exactly one nonempty odd class mod 2^{e(U)+1}, and every
member n satisfies depth(n, xi_1) = e_agree + A =: d1 exactly,
consumed at the exit point m' = d1 exactly (undershoot), and
depth(m', xi_2) = d2 exactly. Since d2 may exceed H_max, these
are above-height non-tie arrivals AT the horizon boundary
consumed = d: no congruence obstruction exists there, from every
germ point whose word has a valuation >= 2 slot (all points of
both nontrivial cycles; from the fixed point -1, word (1), the
boundary is unreachable -- exits from -1 always overshoot). (iv)
EPISODE BUDGET (prefix form): for any collection of
block-disjoint completed episodes (entry depth d_i >= 2, exit
residual r_i: 0 at divergence exits, the last in-lock residual
<= H_max at tie exits) inside a K-block PREFIX of the orbit of
n_0 with p odd steps and e(K) total halvings:
sum_i (d_i - r_i) <= sum_i consumed_i <= e(K), and
2^{e(K)} <= 4^p n_0 exactly (positive orbits; logarithmic
paraphrase 3 e(K) <= 2k + log_2 n_0, k = p + e(K)). The charge
inequality is window-safe (episode-local bookkeeping); the cap
is PREFIX-ONLY -- for a mid-orbit window it holds with the
window start x_s in place of n_0 and is FALSE with n_0 [map:
Syr]

Rendering notes:

* The map is the odd block map `Syr(n) = (3n + 1)/2^{v(n)}` of claim
  L93 at `(a, b) = (3, 1)`: `L93.syr 3 1` and `L93.vval 3 1` on ℤ. The
  orbit of `n` is `orbitPt n k = Syr^k(n)` with block valuations
  `vOrb n k`, and `halv n K` is `e(K)`, the halvings of the first `K`
  blocks (`halvBetween n s t` those of blocks `s, ..., t - 1`). The
  claim's `n` is an odd integer of either sign in (i)-(iii) (the proof
  uses only that `n` is an odd integer), a positive odd integer in (iv).
* `v2` is the 2-adic valuation on ℚ in `ℕ∞` with `v2 0 = ⊤`
  (`padicValRat` truncated at 0; every difference met is a 2-adic
  integer, so the truncation is inert). `depth(n, x)` is
  `v2 (n - x)`: "exact entry depth `d`" is `v2 (n - ξ) = d` with `d : ℕ`
  (finite). `H(c, ξ')` is `v2 (c - ξ')`. Depths against rational germ
  points are read on ℚ, which for odd denominators is the card's
  numerator form `v2(n den(ξ) - num(ξ))`.
* The rational Syracuse map is `syrQ q = (3q + 1)/2^{vq q}` with
  `vq q = v2(3q + 1)`. A germ (`Germ`) is a negative rational with odd
  numerator and odd denominator (an odd 2-adic unit) periodic under
  `syrQ`: for an odd point, periodicity of the shortcut map `T` is
  periodicity of its Syracuse return map, which is the rendering of
  "T-periodic". Its channel at its own phase is `chan ξ k = vq (syrQ^[k] ξ)`,
  the periodic v-word read as an infinite sequence, so "the channel
  word rotated to ξ's phase, repeated" is `chan ξ`, and "the flowed
  cycle point at phase `h`" is `syrQ^[h] ξ`. Parts (i) and (ii) quantify
  over every germ `ξ`; (iii) and (iv) over points of the known system.
* The known system `sysPoints` lists the points of the three cycles
  `{-1}`, `{-5, -7}`, `{-17, -25, -37, -55, -41, -61, -91}`. The part
  `germSystem` states that all ten points are germs and that the
  channels of `-1`, `-5`, `-17` are the words `(1)`, `(1, 2)`,
  `(1, 1, 1, 2, 1, 1, 4)` repeated (the channel of every other point is
  the rotation, by the dynamics). `hMax` is the maximum, over ordered
  pairs of distinct system points, of `v2 (c - ξ')`, written as a
  supremum in ℕ; `heightSpectrum` states `hMax = 5` and the
  attainment `H(-5, -37) = 5` (the value 5 is a supremum in ℕ, so
  boundedness and attainment are part of `hMax = 5`).
* (i) `FirstDiv n ξ k` says block `k` is the first block where the
  orbit of `n` leaves the channel of `ξ`: agreement `vOrb n j = chan ξ j`
  for `j < k` and `A = vOrb n k ≠ B = chan ξ k`. "Divergence always
  occurs" is `∃ k, FirstDiv n ξ k`. An in-lock odd point is `x_h` with
  `h ≤ k` (the divergence point included), its residual is
  `v2 (x_h - c_h)` with `c_h = syrQ^[h] ξ`, and the halvings of the
  agreement blocks before it are `halv n h`; the residual equals
  `d - halv n h` (with `halv n h ≤ d`). "Consumed through the
  divergence block" is `halv n (k + 1)`; `(A - B)^+` is truncated
  subtraction. "Every odd orbit point with consumed < d is in-lock" is:
  `halv n h < d` implies the first `h` blocks agree.
* (ii) the residual is `r = d - halv n h` (hypothesis `1 ≤ r`), the
  local height is `H` with `v2 (c_h - ξ') = H` (finite exactly when
  `ξ' ≠ c_h`), `min` is on ℕ, and "depth `≥ H + 1`, no upper bound" is
  the lower bound alone (the depth may be `⊤`, as `ℕ∞` allows). Strictly
  inside the horizon (`halv n h < d`), "above-height arrival" is
  `H < v2 (x_h - ξ')`, the equivalence with the tie `r = H` and the
  emptiness of the above-height non-tie region are stated separately.
* (iii) the exit configuration "`j` full periods plus `i` blocks of
  ξ_1's word" is the number `L₁ = j |W_1| + i` of agreement blocks, and
  `B = W_1[i]` is `chan ξ₁ L₁`, so `L₁` ranges over every such
  configuration (`2 ≤ chan ξ₁ L₁`); `W_1^j . W_1[:i]` is the first `L₁`
  letters of the channel. The W_2 side is the first `L₂` letters of
  ξ_2's channel, where `L₂` is the stopping index of `StopsAt ξ₂ d₂`
  ("take agreement blocks while `e_2 + next < d2`, stop at the first
  block with `1 ≤ rest ≤ B_2`"; its existence is the first conjunct),
  `rest = d₂ - tailSum ξ₂ L₂`, and the closing valuation
  `A_2 = closeVal B₂ rest` (`rest` if `rest < B_2`, else `B_2 + 1`).
  "Exactly one nonempty odd class mod `2^{e(U)+1}`" is Lemma V (V1) of
  L93 at `U`: an odd realizer exists, and the odd integers realizing `U`
  are exactly the residue class `classRes`. Conclusions for every odd
  member `n`: `v2 (n - ξ₁) = e_agree + A` exactly (`tailSum ξ₁ L₁` is
  `e_agree`), the first divergence block is `L₁`, the halvings consumed
  through it are `halv n (L₁ + 1) = e_agree + A` (hence equal to the
  entry depth: undershoot), and the exit point `m'` is
  `orbitPt n (L₁ + 1)` with `v2 (m' - ξ₂) = d₂`. `fixedPointOvershoot`
  is the remark that every exit from `-1` overshoots
  (`d < halv n (k + 1)`), and `nontrivialSlots` that every point of the
  two nontrivial cycles has a channel valuation `≥ 2`.
* (iv) an `Episode` is data (`ξ`, entry block `s`, `len` blocks, entry
  depth `d`, exit residual `r`); `IsEpisode n₀ E` says: `ξ` is a system
  point, `d ≥ 2`, `v2 (x_s - ξ) = d`, and either a divergence exit
  (`r = 0`, the last of the `len = m + 1` blocks is the first divergence
  block of the ride from `x_s`) or a tie exit (`r ≥ 1`, all `len`
  blocks agree with the channel, the residual `v2 (x_{s+len} - c) = r`
  equals a local height `v2 (c - ξ')` against a distinct system point
  `ξ'`). `consumed` counts the episode's own blocks. The episodes are
  indexed by `Fin N`, lie inside the first `K` blocks
  (`s + len ≤ K`) and are block-disjoint (disjoint `Finset.Ico`s); the
  start `s` is unrestricted, so the charge inequality is window-safe as
  the statement says. `chargeInequality` states `r_i ≤ H_max` and the
  chain `sum (d_i - r_i) ≤ sum consumed_i ≤ e(K)` (`d - r` is truncated
  subtraction, never truncating because `r ≤ d`). `prefixCap` states
  `2^{e(K)} ≤ 4^p n_0` with `p = K` odd steps, in ℤ, and the
  logarithmic paraphrase `3 e(K) ≤ 2k + log_2 n_0`, `k = p + e(K)`, in
  ℝ. `windowCap` is the mid-orbit window form with the window start
  `x_s = orbitPt n₀ s` in place of `n_0`, and `windowCounterexample`
  the falsity with `n_0`: some window of some positive odd orbit has
  `4^p n_0 < 2^{e}`.
-/
import Collatz.SpinePotential.L93_EntrySequenceRealizer.Statement
import Mathlib.NumberTheory.Padics.PadicVal.Basic
import Mathlib.Analysis.SpecialFunctions.Log.Base
import Mathlib.Data.Nat.Cast.WithTop

namespace Collatz.L112

/-! ### Valuations, germs, channels -/

/-- The 2-adic valuation on ℚ, valued in `ℕ∞` with `v2 0 = ⊤`
(`padicValRat` truncated at 0; every difference of two odd 2-adic
units met below is a 2-adic integer, so the truncation is inert). -/
noncomputable def v2 (q : ℚ) : ℕ∞ :=
  if q = 0 then ⊤ else ((padicValRat 2 q).toNat : ℕ∞)

/-- The valuation `v(q) = v2(3q + 1)` of the Syracuse block at a
rational `q`. -/
noncomputable def vq (q : ℚ) : ℕ := (padicValRat 2 (3 * q + 1)).toNat

/-- The rational Syracuse map `Syr(q) = (3q + 1)/2^{v(q)}`. -/
noncomputable def syrQ (q : ℚ) : ℚ := (3 * q + 1) / 2 ^ vq q

/-- A germ: a negative rational that is an odd 2-adic unit (odd
numerator and odd denominator) and periodic under the Syracuse return
map. -/
def Germ (ξ : ℚ) : Prop :=
  ξ < 0 ∧ Odd ξ.num ∧ Odd ξ.den ∧ ∃ P : ℕ, 0 < P ∧ syrQ^[P] ξ = ξ

/-- The channel of `ξ`: its periodic Syracuse v-word at its own
phase, read as the sequence `chan ξ k = v(Syr^k(ξ))`. -/
noncomputable def chan (ξ : ℚ) (k : ℕ) : ℕ := vq (syrQ^[k] ξ)

/-- The known germ system: the three known negative cycles `{-1}`,
`{-5, -7}`, `{-17, -25, -37, -55, -41, -61, -91}`. -/
def sysPoints : List ℚ := [-1, -5, -7, -17, -25, -37, -55, -41, -61, -91]

/-- `H_max`: the maximum over ordered pairs of distinct points of the
system of the local height `H(c, ξ') = v2(c - ξ')`. -/
noncomputable def hMax : ℕ :=
  sSup {h : ℕ | ∃ c ∈ sysPoints, ∃ ξ' ∈ sysPoints, c ≠ ξ' ∧ v2 (c - ξ') = h}

/-! ### Orbits of odd integers -/

/-- The `k`-th odd orbit point `Syr^k(n)` of `n`. -/
def orbitPt (n : ℤ) (k : ℕ) : ℤ := (L93.syr 3 1)^[k] n

/-- The `k`-th block valuation of the orbit of `n`. -/
def vOrb (n : ℤ) (k : ℕ) : ℕ := L93.vval 3 1 (orbitPt n k)

/-- The halvings of the first `K` blocks of the orbit of `n`. -/
def halv (n : ℤ) (K : ℕ) : ℕ := ∑ j ∈ Finset.range K, vOrb n j

/-- The halvings of the blocks `s, ..., t - 1` of the orbit of `n`. -/
def halvBetween (n : ℤ) (s t : ℕ) : ℕ := ∑ j ∈ Finset.Ico s t, vOrb n j

/-- Block `k` is the first divergence block of the orbit of `n` from
the channel of `ξ`. -/
def FirstDiv (n : ℤ) (ξ : ℚ) (k : ℕ) : Prop :=
  (∀ j < k, vOrb n j = chan ξ j) ∧ vOrb n k ≠ chan ξ k

/-! ### The named statement parts -/

/-- **The germ system.** The ten points are germs; the channels of the
three cycles are the words `(1)`, `(1, 2)`, `(1, 1, 1, 2, 1, 1, 4)`
repeated. -/
def germSystem : Prop :=
  (∀ ξ ∈ sysPoints, Germ ξ) ∧
  (∀ k, chan (-1) k = 1) ∧
  (∀ k, chan (-5) k = [1, 2].getD (k % 2) 0) ∧
  (∀ k, chan (-17) k = [1, 1, 1, 2, 1, 1, 4].getD (k % 7) 0)

/-- **The height spectrum.** `H_max = 5`, attained at `H(-5, -37)`. -/
def heightSpectrum : Prop :=
  hMax = 5 ∧ v2 ((-5 : ℚ) - (-37 : ℚ)) = 5

/-- **(i) Lock-in.** -/
def lockIn : Prop :=
  ∀ ξ : ℚ, Germ ξ → ∀ n : ℤ, Odd n → ∀ d : ℕ, 1 ≤ d → v2 ((n : ℚ) - ξ) = d →
    (∃ k, FirstDiv n ξ k) ∧
    (∀ k, FirstDiv n ξ k →
      (∀ h ≤ k, halv n h ≤ d ∧
        v2 ((orbitPt n h : ℚ) - syrQ^[h] ξ) = ((d - halv n h : ℕ) : ℕ∞)) ∧
      v2 ((orbitPt n k : ℚ) - syrQ^[k] ξ) = ((min (vOrb n k) (chan ξ k) : ℕ) : ℕ∞) ∧
      halv n (k + 1) = d + (vOrb n k - chan ξ k) ∧ d ≤ halv n (k + 1) ∧
      (halv n (k + 1) = d ↔ vOrb n k < chan ξ k)) ∧
    (∀ h, halv n h < d → ∀ j < h, vOrb n j = chan ξ j)

/-- **(ii) Height cap / tie dichotomy.** -/
def heightCap : Prop :=
  ∀ ξ : ℚ, Germ ξ → ∀ n : ℤ, Odd n → ∀ d : ℕ, 1 ≤ d → v2 ((n : ℚ) - ξ) = d →
    (∀ k, FirstDiv n ξ k → ∀ h ≤ k, 1 ≤ d - halv n h →
      ∀ ξ' ∈ sysPoints, ξ' ≠ syrQ^[h] ξ → ∀ H : ℕ, v2 (syrQ^[h] ξ - ξ') = H →
        (d - halv n h ≠ H →
          v2 ((orbitPt n h : ℚ) - ξ') = ((min (d - halv n h) H : ℕ) : ℕ∞)) ∧
        (d - halv n h = H → ((H + 1 : ℕ) : ℕ∞) ≤ v2 ((orbitPt n h : ℚ) - ξ'))) ∧
    (∀ h, halv n h < d →
      ∀ ξ' ∈ sysPoints, ξ' ≠ syrQ^[h] ξ → ∀ H : ℕ, v2 (syrQ^[h] ξ - ξ') = H →
        ((((H : ℕ) : ℕ∞) < v2 ((orbitPt n h : ℚ) - ξ') ↔ d - halv n h = H) ∧
          ¬ (((H : ℕ) : ℕ∞) < v2 ((orbitPt n h : ℚ) - ξ') ∧ d - halv n h ≠ H)))

/-- The halvings of the first `L` blocks of the channel of `ξ`. -/
noncomputable def tailSum (ξ : ℚ) (L : ℕ) : ℕ := ∑ k ∈ Finset.range L, chan ξ k

/-- `L` is the stopping index of the channel of `ξ` for depth `d`: the
first `L` blocks sum below `d` and the first `L + 1` reach it. -/
noncomputable def StopsAt (ξ : ℚ) (d L : ℕ) : Prop :=
  tailSum ξ L < d ∧ d ≤ tailSum ξ (L + 1)

/-- The closing valuation `A_2 = rest` if `rest < B_2`, else `B_2 + 1`. -/
def closeVal (B rest : ℕ) : ℕ := if rest < B then rest else B + 1

/-- The composite word `U = (first L₁ letters of ξ₁'s channel) . (A = B - 1)
. (first L₂ letters of ξ₂'s channel) . (closing block)`. -/
noncomputable def compositeWord (ξ₁ ξ₂ : ℚ) (L₁ L₂ d₂ : ℕ) : List ℕ :=
  (List.range L₁).map (chan ξ₁) ++ (chan ξ₁ L₁ - 1) ::
    ((List.range L₂).map (chan ξ₂) ++
      [closeVal (chan ξ₂ L₂) (d₂ - tailSum ξ₂ L₂)])

/-- **(iii) Boundary sharpness.** -/
def boundarySharpness : Prop :=
  ∀ ξ₁ ∈ sysPoints, ∀ ξ₂ ∈ sysPoints, ∀ L₁ : ℕ, 2 ≤ chan ξ₁ L₁ → ∀ d₂ : ℕ, 1 ≤ d₂ →
    (∃ L₂, StopsAt ξ₂ d₂ L₂) ∧
    ∀ L₂, StopsAt ξ₂ d₂ L₂ →
      ((∃ n : ℤ, Odd n ∧ L93.Realizes 3 1 (compositeWord ξ₁ ξ₂ L₁ L₂ d₂) n) ∧
        ∀ n : ℤ, (Odd n ∧ L93.Realizes 3 1 (compositeWord ξ₁ ξ₂ L₁ L₂ d₂) n) ↔
          n ≡ L93.classRes 3 1 (compositeWord ξ₁ ξ₂ L₁ L₂ d₂)
            [ZMOD 2 ^ ((compositeWord ξ₁ ξ₂ L₁ L₂ d₂).sum + 1)]) ∧
      ∀ n : ℤ, Odd n → L93.Realizes 3 1 (compositeWord ξ₁ ξ₂ L₁ L₂ d₂) n →
        v2 ((n : ℚ) - ξ₁) = ((tailSum ξ₁ L₁ + (chan ξ₁ L₁ - 1) : ℕ) : ℕ∞) ∧
        FirstDiv n ξ₁ L₁ ∧
        halv n (L₁ + 1) = tailSum ξ₁ L₁ + (chan ξ₁ L₁ - 1) ∧
        v2 ((orbitPt n (L₁ + 1) : ℚ) - ξ₂) = d₂

/-- **(iii), the fixed point.** From `-1` every exit overshoots. -/
def fixedPointOvershoot : Prop :=
  ∀ n : ℤ, Odd n → ∀ d : ℕ, v2 ((n : ℚ) - (-1 : ℚ)) = d →
    ∀ k, FirstDiv n (-1) k → d < halv n (k + 1)

/-- **(iii), the slots.** Every point of both nontrivial cycles has a
valuation `≥ 2` slot in its channel. -/
def nontrivialSlots : Prop :=
  ∀ ξ ∈ sysPoints, ξ ≠ -1 → ∃ k, 2 ≤ chan ξ k

/-- A completed episode of the orbit of `n₀`: it enters at block `s`
at depth `d ≥ 2` against the system point `ξ`, occupies `len` blocks,
and exits with residual `r`: `r = 0` at a divergence exit (the last
block is the first divergence block), or `r ≥ 1` at a tie exit (the
episode closes in lock, at a residual equal to a local height). -/
structure Episode where
  ξ : ℚ
  s : ℕ
  len : ℕ
  d : ℕ
  r : ℕ

/-- `E` is a completed episode of the orbit of `n₀`. -/
def IsEpisode (n₀ : ℤ) (E : Episode) : Prop :=
  E.ξ ∈ sysPoints ∧ 2 ≤ E.d ∧ v2 ((orbitPt n₀ E.s : ℚ) - E.ξ) = E.d ∧
  ((E.r = 0 ∧ ∃ m, E.len = m + 1 ∧ (∀ j < m, vOrb n₀ (E.s + j) = chan E.ξ j) ∧
      vOrb n₀ (E.s + m) ≠ chan E.ξ m) ∨
   (1 ≤ E.r ∧ (∀ j < E.len, vOrb n₀ (E.s + j) = chan E.ξ j) ∧
      v2 ((orbitPt n₀ (E.s + E.len) : ℚ) - syrQ^[E.len] E.ξ) = E.r ∧
      ∃ ξ' ∈ sysPoints, ξ' ≠ syrQ^[E.len] E.ξ ∧ v2 (syrQ^[E.len] E.ξ - ξ') = E.r))

/-- The halvings consumed by an episode: those of its own blocks. -/
def consumed (n₀ : ℤ) (E : Episode) : ℕ := ∑ j ∈ Finset.range E.len, vOrb n₀ (E.s + j)

/-- **(iv) Charge inequality.** For block-disjoint completed episodes
inside the first `K` blocks of the orbit of a positive odd `n₀`:
`r_i ≤ H_max` and `sum (d_i - r_i) ≤ sum consumed_i ≤ e(K)`. -/
def chargeInequality : Prop :=
  ∀ n₀ : ℤ, 0 < n₀ → Odd n₀ → ∀ (K N : ℕ) (E : Fin N → Episode),
    (∀ i, IsEpisode n₀ (E i)) → (∀ i, (E i).s + (E i).len ≤ K) →
    (∀ i j, i ≠ j → Disjoint (Finset.Ico (E i).s ((E i).s + (E i).len))
      (Finset.Ico (E j).s ((E j).s + (E j).len))) →
    (∀ i, (E i).r ≤ hMax) ∧
    ∑ i, ((E i).d - (E i).r) ≤ ∑ i, consumed n₀ (E i) ∧
    ∑ i, consumed n₀ (E i) ≤ halv n₀ K

/-- **(iv) Prefix cap.** `2^{e(K)} ≤ 4^p n_0` with `p = K`, and its
logarithmic paraphrase `3 e(K) ≤ 2k + log_2 n_0`, `k = p + e(K)`. -/
def prefixCap : Prop :=
  ∀ n₀ : ℤ, 0 < n₀ → Odd n₀ → ∀ K : ℕ,
    (2 : ℤ) ^ halv n₀ K ≤ 4 ^ K * n₀ ∧
    3 * (halv n₀ K : ℝ) ≤ 2 * ((K + halv n₀ K : ℕ) : ℝ) + Real.logb 2 (n₀ : ℝ)

/-- **(iv) Window form.** For a mid-orbit window of `K` blocks starting
at block `s`, the cap holds with the window start in place of `n_0`. -/
def windowCap : Prop :=
  ∀ n₀ : ℤ, 0 < n₀ → Odd n₀ → ∀ s K : ℕ,
    (2 : ℤ) ^ halvBetween n₀ s (s + K) ≤ 4 ^ K * orbitPt n₀ s

/-- **(iv) The cap is prefix-only.** The window form with `n_0` in
place of the window start is false: some window of some positive odd
orbit violates it. -/
def windowCounterexample : Prop :=
  ∃ n₀ : ℤ, 0 < n₀ ∧ Odd n₀ ∧ ∃ s K : ℕ, 4 ^ K * n₀ < (2 : ℤ) ^ halvBetween n₀ s (s + K)

/-- **L112 (germ channel lock-in).** The germ system and height
spectrum, lock-in (i), the height cap and tie dichotomy (ii), boundary
sharpness (iii) with the fixed-point and slot remarks, and the episode
budget (iv) with its prefix cap, window form and counterexample. -/
def statement : Prop :=
  germSystem ∧ heightSpectrum ∧ lockIn ∧ heightCap ∧
    boundarySharpness ∧ fixedPointOvershoot ∧ nontrivialSlots ∧
    chargeInequality ∧ prefixCap ∧ windowCap ∧ windowCounterexample

end Collatz.L112
