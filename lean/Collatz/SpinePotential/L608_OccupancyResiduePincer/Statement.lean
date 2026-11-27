/-
Collatz/SpinePotential/L608_OccupancyResiduePincer/Statement.lean -- the
statement of claim L608 (the occupancy-residue pincer).

Wiki claim: wiki/theory/spine_potential/L608_occupancy_residue_pincer.
Statement field: for a positive shortcut orbit, with `ell`, `n_k`,
`s_k = ⌈n_k/2⌉`, `W_k`, `V_k`, the drift `d_i` and the discrepancy `D_N`
of L607's derivation, as recorded on the working lead (sections N22,
N22.C, N23, N23*, N23**, N23.1): (N22) the high-odd word count
`≤ (197/100)^s` and the cylinder count `≤ L/2^s + 1`; (N22.C) the
certificate family (C1)-(C6) at `theta = 49/50`, `K = 4000`; (N23)
every divergent orbit has `W_k < s_k/k^2` for `k ≥ 4000`, hence finite
drift and N19's arm 3 empty, the terminal cycle witnessing necessity;
(N23*) `V_k < s_k/k^2` for `k ≥ 4000` on every divergent orbit; (N23**)
`sum_i d_i < 6001`, `|D_N| < 6003`, and `sum_l ||M_l alpha|| < 6033` on
every divergent boundary-hit orbit; (N23.1) every divergent H1-TENDING
orbit lies in arm 1 or arm 2, the finite-drift hypothesis of N20.2 is
automatic, and on the finite-hit tail `s_i = sum_{j ≥ i} d_j` is
defined and tends to zero. H1 is consumed nowhere. [map: T]

Rendering notes:

* The vocabulary is L607's (`Machine.lean`; the pass gap `M_l` is
  `L607.hitGap`, the occupancy fraction `W_k/s_k` is
  `L607.occupancyFraction`). Divergence is `L529.DivergentOrbit`; H1 is
  L527's `PdDepthsTendToInfinity` (equivalent on divergent orbits to
  L577(E)'s anchor form by L607's restatement).
* `W_k < s_k/k^2` and `V_k < s_k/k^2` are rendered in `ℕ∞` as
  `W_k · k^2 < s_k` (an infinite count is `⊤` and fails the bound).
* A parity word of length `s` is a function `Fin s → Bool`; the
  length-`s` shortcut parity prefix of `x` reads `T^j(x)` odd at
  `j < s`. "Sum = infinity" is `¬ Summable`; the sums of N23** are
  `tsum`s of summable nonnegative series.
* `L_k` is the least integer with `L^50 ≥ n_k^49`; real powers are
  `Real.rpow`.
-/
import Collatz.SpinePotential.L607_TransducerCarrySustainability.Statement

namespace Collatz.L608

open Filter

/-- The length-`s` shortcut parity prefix of `x`: `T^j(x)` odd at
`j < s`. -/
def parityPrefix (s x : ℕ) : Fin s → Bool :=
  fun j => collatzT^[j] x % 2 = 1

/-- **N22 (exact high-odd word count and the cylinder ceiling).** For
`s ≥ 1` at most `(197/100)^s` binary words of length `s` have at least
`3s/5` ones; integers with a common length-`s` parity prefix are
congruent mod `2^s` (L601's residue transfer); hence any `L`
consecutive integers hold at most `⌈L/2^s⌉ ≤ L/2^s + 1` members of one
length-`s` cylinder. -/
def wordCount : Prop :=
  (∀ s : ℕ, 1 ≤ s →
    (((Finset.univ : Finset (Fin s → Bool)).filter
      (fun w => 3 * s ≤ 5 * (Finset.univ.filter (fun j => w j = true)).card)).card : ℝ) ≤
      (197 / 100 : ℝ) ^ s) ∧
  (∀ s x y : ℕ, parityPrefix s x = parityPrefix s y → x ≡ y [MOD 2 ^ s]) ∧
  (∀ (s a L : ℕ) (p : Fin s → Bool),
    ((Finset.Ico a (a + L)).filter (fun x => parityPrefix s x = p)).card ≤
        (L + 2 ^ s - 1) / 2 ^ s ∧
      (((Finset.Ico a (a + L)).filter (fun x => parityPrefix s x = p)).card : ℝ) ≤
        (L : ℝ) / 2 ^ s + 1)

/-- `L_k`: the least integer with `L^50 ≥ n_k^49`. -/
noncomputable def capacityCut (k : ℕ) : ℕ :=
  sInf {L : ℕ | afsClassStart k ^ 49 ≤ L ^ 50}

/-- **N22.C (the exact constant certificate).** For `k ≥ 1`:
`r^(k-1) ≤ n_k ≤ 2 r^(k-1) - 1`, `s_k ≥ r^(k-1)/2`,
`n_k^(49/50) ≤ L_k ≤ 2 n_k^(49/50)` and `L_k ≤ n_k`; and for every
`k ≥ 4000`, with `s = ⌈k/2⌉`: (C1) `2k ≤ 3 r^(49(k-1)/50)`; (C2)
`2^(50s) > 4^50 · 2 r^(k-1) · 3^(30s)`; (C3) `4k^2 (197/200)^s < 1`;
(C4) `8k^2 (197/100)^s < r^(k-1)`; (C5) `16k^3 < r^((k-1)/50)`; (C6)
`(1 + 1/(3 L_k))^s ≤ 2`. -/
def certificate : Prop :=
  (∀ k : ℕ, 1 ≤ k →
    ((3 : ℝ) / 2) ^ (k - 1) ≤ afsClassStart k ∧
    (afsClassStart k : ℝ) ≤ 2 * ((3 : ℝ) / 2) ^ (k - 1) - 1 ∧
    ((3 : ℝ) / 2) ^ (k - 1) / 2 ≤ afsClassSize k ∧
    Real.rpow (afsClassStart k) (49 / 50) ≤ capacityCut k ∧
    (capacityCut k : ℝ) ≤ 2 * Real.rpow (afsClassStart k) (49 / 50) ∧
    capacityCut k ≤ afsClassStart k) ∧
  ∀ k : ℕ, 4000 ≤ k →
    2 * (k : ℝ) ≤ 3 * Real.rpow (3 / 2) (49 * ((k : ℝ) - 1) / 50) ∧
    (4 : ℝ) ^ 50 * 2 * ((3 : ℝ) / 2) ^ (k - 1) * (3 : ℝ) ^ (30 * ((k + 1) / 2)) <
      (2 : ℝ) ^ (50 * ((k + 1) / 2)) ∧
    4 * (k : ℝ) ^ 2 * (197 / 200 : ℝ) ^ ((k + 1) / 2) < 1 ∧
    8 * (k : ℝ) ^ 2 * (197 / 100 : ℝ) ^ ((k + 1) / 2) < ((3 : ℝ) / 2) ^ (k - 1) ∧
    16 * (k : ℝ) ^ 3 < Real.rpow (3 / 2) (((k : ℝ) - 1) / 50) ∧
    (1 + 1 / (3 * (capacityCut k : ℝ))) ^ ((k + 1) / 2) ≤ 2

/-- **N23 (the drift arm is empty).** Every divergent positive orbit
has `W_k < s_k/k^2` for every `k ≥ 4000`, hence summable drift and
summable occupancy fractions (N19's arm 3 empty); the terminal cycle,
not divergent, has infinite class-1 pass occupancy and non-summable
drift. -/
def driftArmEmpty : Prop :=
  (∀ n : ℕ, 1 ≤ n → L529.DivergentOrbit n →
    (∀ k : ℕ, 4000 ≤ k → afsPassOccupancy n k * ((k : ℕ∞) ^ 2) < afsClassSize k) ∧
    Summable (afsDrift n) ∧ Summable (L607.occupancyFraction n)) ∧
  afsPassOccupancy 1 1 = ⊤ ∧ ¬ Summable (afsDrift 1)

/-- **N23\* (the all-visit count).** Every divergent positive orbit has
`V_k < s_k/k^2` for every `k ≥ 4000`. -/
def visitCount : Prop :=
  ∀ n : ℕ, 1 ≤ n → L529.DivergentOrbit n →
    ∀ k : ℕ, 4000 ≤ k → afsClassVisits n k * ((k : ℕ∞) ^ 2) < afsClassSize k

/-- **N23\*\* (absolute drift and discrepancy bounds).** Every divergent
positive orbit has `sum_i d_i < 6001` and `|D_N| < 6003` for every `N`;
on a divergent orbit with infinitely many thin hits,
`sum_l ||M_l alpha|| < 6033`. -/
def uniformBounds : Prop :=
  ∀ n : ℕ, 1 ≤ n → L529.DivergentOrbit n →
    Summable (afsDrift n) ∧ ∑' i, afsDrift n i < 6001 ∧
    (∀ N : ℕ, |afsDiscrepancy n N| < 6003) ∧
    ({i : ℕ | afsPassSource n i ∈ afsThinSet}.Infinite →
      Summable (fun l => afsDistZ ((L607.hitGap n l : ℝ) * afsAlpha)) ∧
      ∑' l, afsDistZ ((L607.hitGap n l : ℝ) * afsAlpha) < 6033)

/-- **N23.1 (the consequence cascade).** Every divergent H1 orbit lies
in N19's arm 1 (finitely many thin hits, finite drift) or arm 2 (a
boundary-seed tail returning to `B` infinitely often); on every
divergent boundary-hit orbit the drift is summable and so is
`||M_l alpha||`; on a divergent orbit with finitely many hits the tail
drift `s_i = sum_{j ≥ i} d_j` is defined and tends to zero. -/
def cascade : Prop :=
  (∀ n : ℕ, 1 ≤ n → L529.DivergentOrbit n → (_h1 : L527.PdDepthsTendToInfinity n) →
    ({i : ℕ | afsPassSource n i ∈ afsThinSet}.Finite ∧ Summable (afsDrift n)) ∨
    (∃ t₀ j : ℕ, 1 ≤ j ∧ collatzT^[t₀] n = afsClassStart j ∧
      {t : ℕ | collatzT^[t] n ∈ afsBoundarySet}.Infinite)) ∧
  (∀ n : ℕ, 1 ≤ n → L529.DivergentOrbit n →
    {i : ℕ | afsPassSource n i ∈ afsThinSet}.Infinite →
    Summable (afsDrift n) ∧ Summable (fun l => afsDistZ ((L607.hitGap n l : ℝ) * afsAlpha))) ∧
  (∀ n : ℕ, 1 ≤ n → L529.DivergentOrbit n →
    {i : ℕ | afsPassSource n i ∈ afsThinSet}.Finite →
    Summable (afsDrift n) ∧ Tendsto (fun i => ∑' j, afsDrift n (i + j)) atTop (nhds 0))

/-- **L608 (the occupancy-residue pincer).** -/
def statement : Prop :=
  wordCount ∧ certificate ∧ driftArmEmpty ∧ visitCount ∧ uniformBounds ∧ cascade

end Collatz.L608
