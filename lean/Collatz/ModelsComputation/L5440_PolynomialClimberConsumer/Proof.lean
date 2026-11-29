/-
Collatz/ModelsComputation/L5440_PolynomialClimberConsumer/Proof.lean -- proof of
claim L5440.

Wiki claim: wiki/theory/models_computation/moving_scale_hubs/L5440_polynomial_climber_consumer
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Consumed substrate (claim L5432's boxed floor, `Collatz.L5432.claim`): at
  height `X = R / 2 ≥ 64 w` at least `2^(-46) (X / w)^(21/32)` fertile odd
  integers at most `X` reach the fertile odd root `w` along the charter path;
  a charter path to an odd value merges into a shortcut path (`reach_T`), so
  the predecessors are counted by `climbCount`-type sets below `R`
  (`pred_count`).
* The lower count (part 1): an unbounded root reaches every height, hence so
  does every predecessor (`lower_count`).
* The record decomposition: every orbit passes, within the prefix bounded by
  `2n`, through a fertile odd `w ≤ 2n` (`orbit_root`); an orbit bound for `w`
  transfers to `n` (`orbit_split`).
* The criterion (part 2): an unbounded orbit gives an unbounded fertile root,
  and an upper count `≤ ε R^theta` along a subsequence of dyadic `R`
  contradicts the lower count for `ε` small against that fixed root.
* The record bound (part 3): for a fertile odd `w`, the first dyadic `R` above
  `A w^e` (`e = theta / (theta - β)`) beats the eventual upper count, so `w`
  never reaches `⌈R^κ⌉` and its orbit stays below `((2A)^κ + 1) w^(e κ)`.
-/
import Collatz.ModelsComputation.L5440_PolynomialClimberConsumer.Statement
import Collatz.ModelsComputation.L5432_BoxedFloorMod243.Proof

namespace Collatz.L5440

open Collatz

/-! ## Charter paths merge into shortcut paths -/

/-- A charter path to an odd value is a shortcut path to it. -/
theorem reach_T {w : ℕ} (hw : w % 2 = 1) :
    ∀ k n : ℕ, collatzC^[k] n = w → ∃ t : ℕ, collatzT^[t] n = w := by
  intro k
  induction k using Nat.strong_induction_on with
  | _ k ih =>
    intro n hn
    rcases k with _ | k
    · exact ⟨0, by simpa using hn⟩
    · rw [Function.iterate_succ_apply] at hn
      by_cases hne : n % 2 = 0
      · rw [collatzC_of_even hne] at hn
        obtain ⟨t, ht⟩ := ih k (by omega) _ hn
        refine ⟨t + 1, ?_⟩
        rw [Function.iterate_succ_apply, collatzT_of_even hne]
        exact ht
      · have hno : n % 2 = 1 := by omega
        rw [collatzC_of_odd hno] at hn
        rcases k with _ | k
        · simp at hn
          omega
        · rw [Function.iterate_succ_apply, collatzC_of_even (by omega)] at hn
          obtain ⟨t, ht⟩ := ih k (by omega) _ hn
          refine ⟨t + 1, ?_⟩
          rw [Function.iterate_succ_apply, collatzT_of_odd hno]
          exact ht

/-! ## The predecessor count -/

/-- Predecessors below `R` of a fertile odd root `w`, under the shortcut map. -/
def predSet (w : ℕ) (R : ℝ) : Set ℕ :=
  {u : ℕ | 1 ≤ u ∧ (u : ℝ) < R ∧ ∃ t : ℕ, collatzT^[t] u = w}

theorem finite_below (R : ℝ) (p : ℕ → Prop) :
    {u : ℕ | 1 ≤ u ∧ (u : ℝ) < R ∧ p u}.Finite := by
  refine (Set.finite_Iio ⌈R⌉₊).subset ?_
  intro u hu
  have : (u : ℝ) < ⌈R⌉₊ := lt_of_lt_of_le hu.2.1 (Nat.le_ceil R)
  exact_mod_cast this

theorem pred_count {w : ℕ} (hw : w % 2 = 1) (hw3 : ¬ 3 ∣ w) {R : ℝ}
    (hR : 128 * (w : ℝ) ≤ R) :
    (2 : ℝ) ^ (-46 - theta) * (R / w) ^ theta ≤ ((predSet w R).ncard : ℝ) := by
  have h := Collatz.L5432.claim
  unfold Collatz.L5432.statement at h
  have hw1 : (1 : ℝ) ≤ w := by exact_mod_cast (show 1 ≤ w by omega)
  have hX : 64 * (w : ℝ) ≤ R / 2 := by linarith
  have h1 := (h.1 w hw hw3 (R / 2) hX).1
  have hsub : {n : ℕ | n % 2 = 1 ∧ ¬ 3 ∣ n ∧ ∃ k : ℕ, collatzC^[k] n = w ∧
      (∀ j ≤ k, (collatzC^[j] n : ℝ) ≤ R / 2) ∧
      Collatz.L5428.oddEdges n k ≤ 1 + ⌈32 * Real.logb 2 (R / 2)⌉₊} ⊆ predSet w R := by
    intro n ⟨hn, _, k, hk, hbox, _⟩
    refine ⟨by omega, ?_, reach_T hw k n hk⟩
    have := hbox 0 (Nat.zero_le _)
    simp only [Function.iterate_zero, id] at this
    linarith
  have hmono := Set.ncard_le_ncard hsub (finite_below R _)
  have hR0 : (0 : ℝ) < R := by linarith
  have hpos : (0 : ℝ) < R / w := by positivity
  have hq : (R / 2 / w : ℝ) = (R / w) / 2 := by ring
  have heq : (2 : ℝ) ^ (-46 - theta) * (R / w) ^ theta =
      1 / 2 ^ 46 * (R / 2 / w) ^ ((21 : ℝ) / 32) := by
    rw [hq, Real.div_rpow hpos.le (by norm_num), sub_eq_add_neg, Real.rpow_add (by norm_num),
      Real.rpow_neg (by norm_num)]
    have : theta = 21 / 32 := rfl
    rw [this]
    rw [Real.rpow_neg (by norm_num)]
    ring
  rw [heq]
  exact h1.trans (by exact_mod_cast hmono)

/-! ## Part 1: the lower count -/

theorem lower_count {w : ℕ} (hw : w % 2 = 1) (hw3 : ¬ 3 ∣ w) {H : ℕ}
    (hreach : ∃ t : ℕ, H ≤ collatzT^[t] w) {R : ℝ} (hR : 128 * (w : ℝ) ≤ R) :
    (2 : ℝ) ^ (-46 - theta) * (R / w) ^ theta ≤ (climbCount R H : ℝ) := by
  refine (pred_count hw hw3 hR).trans ?_
  have hsub : predSet w R ⊆ {u : ℕ | 1 ≤ u ∧ (u : ℝ) < R ∧ ∃ t : ℕ, H ≤ collatzT^[t] u} := by
    intro u ⟨h1, h2, t, ht⟩
    obtain ⟨t0, ht0⟩ := hreach
    refine ⟨h1, h2, t0 + t, ?_⟩
    rw [Function.iterate_add_apply, ht]
    exact ht0
  exact_mod_cast Set.ncard_le_ncard hsub (finite_below R _)

/-! ## The root of an orbit -/

theorem root_aux : ∀ m : ℕ, 1 ≤ m → ¬ 3 ∣ m →
    ∃ w s : ℕ, w % 2 = 1 ∧ ¬ 3 ∣ w ∧ w ≤ m ∧ collatzT^[s] m = w ∧
      ∀ t ≤ s, collatzT^[t] m ≤ m := by
  intro m
  induction m using Nat.strong_induction_on with
  | _ m ih =>
    intro hm hm3
    by_cases hodd : m % 2 = 1
    · exact ⟨m, 0, hodd, hm3, le_rfl, rfl, fun t ht => by
        obtain rfl : t = 0 := by omega
        simp⟩
    · obtain ⟨w, s, hw, hw3, hwm, hs, hpre⟩ := ih (m / 2) (by omega) (by omega) (by omega)
      refine ⟨w, s + 1, hw, hw3, by omega, ?_, ?_⟩
      · rw [Function.iterate_succ_apply, collatzT_of_even (by omega)]
        exact hs
      · intro t ht
        rcases t with _ | t
        · simp
        · rw [Function.iterate_succ_apply, collatzT_of_even (by omega)]
          have := hpre t (by omega)
          omega

/-- Every orbit passes, within a prefix bounded by `2n`, through a fertile odd
`w ≤ 2n`. -/
theorem orbit_root : ∀ n : ℕ, 1 ≤ n →
    ∃ w s : ℕ, w % 2 = 1 ∧ ¬ 3 ∣ w ∧ w ≤ 2 * n ∧ collatzT^[s] n = w ∧
      ∀ t ≤ s, collatzT^[t] n ≤ 2 * n := by
  intro n
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    intro hn
    by_cases h3 : 3 ∣ n
    · by_cases hodd : n % 2 = 1
      · obtain ⟨w, s, hw, hw3, hwm, hs, hpre⟩ :=
          root_aux ((3 * n + 1) / 2) (by omega) (by omega)
        refine ⟨w, s + 1, hw, hw3, by omega, ?_, ?_⟩
        · rw [Function.iterate_succ_apply, collatzT_of_odd hodd]
          exact hs
        · intro t ht
          rcases t with _ | t
          · simp; omega
          · rw [Function.iterate_succ_apply, collatzT_of_odd hodd]
            have := hpre t (by omega)
            omega
      · obtain ⟨w, s, hw, hw3, hwm, hs, hpre⟩ := ih (n / 2) (by omega) (by omega)
        refine ⟨w, s + 1, hw, hw3, by omega, ?_, ?_⟩
        · rw [Function.iterate_succ_apply, collatzT_of_even (by omega)]
          exact hs
        · intro t ht
          rcases t with _ | t
          · simp; omega
          · rw [Function.iterate_succ_apply, collatzT_of_even (by omega)]
            have := hpre t (by omega)
            omega
    · obtain ⟨w, s, hw, hw3, hwm, hs, hpre⟩ := root_aux n hn h3
      exact ⟨w, s, hw, hw3, by omega, hs, fun t ht => by have := hpre t ht; omega⟩

/-- Every value of the orbit of `n` lies in the prefix (at most `2n`) or on the
orbit of its root `w`. -/
theorem orbit_split {n w s : ℕ} (hs : collatzT^[s] n = w)
    (hpre : ∀ t ≤ s, collatzT^[t] n ≤ 2 * n) (t : ℕ) :
    collatzT^[t] n ≤ 2 * n ∨ ∃ t' : ℕ, collatzT^[t] n = collatzT^[t'] w := by
  by_cases hts : t ≤ s
  · exact Or.inl (hpre t hts)
  · refine Or.inr ⟨t - s, ?_⟩
    rw [← hs, ← Function.iterate_add_apply]
    congr 1
    omega

/-! ## Part 2: the boundedness criterion -/

theorem part_two : ∀ κ : ℝ, 1 < κ →
    (∀ ε : ℝ, 0 < ε → ∀ J : ℕ, ∃ j : ℕ, J ≤ j ∧
      (climbCount ((2 : ℝ) ^ j) ⌈((2 : ℝ) ^ j) ^ κ⌉₊ : ℝ) ≤ ε * ((2 : ℝ) ^ j) ^ theta) →
    ∀ n : ℕ, 1 ≤ n → ∃ B : ℕ, ∀ t : ℕ, collatzT^[t] n ≤ B := by
  intro κ hκ hyp n hn
  by_contra hcon
  push Not at hcon
  obtain ⟨w, s, hw, hw3, hwn, hs, hpre⟩ := orbit_root n hn
  have hub : ∀ B : ℕ, ∃ t : ℕ, B < collatzT^[t] w := by
    by_contra hb
    push Not at hb
    obtain ⟨B, hB⟩ := hb
    obtain ⟨t, ht⟩ := hcon (max (2 * n) B)
    rcases orbit_split hs hpre t with h | ⟨t', h⟩
    · have := le_max_left (2 * n) B; omega
    · have := hB t'; have := le_max_right (2 * n) B; omega
  have hw1 : (1 : ℝ) ≤ w := by exact_mod_cast (show 1 ≤ w by omega)
  have hc : (0 : ℝ) < (2 : ℝ) ^ (-46 - theta) := by positivity
  have hwt : (0 : ℝ) < (w : ℝ) ^ theta := by positivity
  obtain ⟨j, hj, hcnt⟩ := hyp ((2 : ℝ) ^ (-46 - theta) / (2 * (w : ℝ) ^ theta))
    (by positivity) (128 * w)
  have hjw : 128 * w < 2 ^ j := lt_of_le_of_lt hj (Nat.lt_two_pow_self)
  have hR : 128 * (w : ℝ) ≤ (2 : ℝ) ^ j := by exact_mod_cast hjw.le
  have hlow := lower_count hw hw3 (H := ⌈((2 : ℝ) ^ j) ^ κ⌉₊) (let ⟨t, ht⟩ := hub _; ⟨t, ht.le⟩) hR
  have hRt : (0 : ℝ) < ((2 : ℝ) ^ j) ^ theta := by positivity
  rw [Real.div_rpow (by positivity) (by positivity)] at hlow
  have h := hlow.trans hcnt
  generalize (2 : ℝ) ^ (-46 - theta) = c at *
  generalize ((2 : ℝ) ^ j) ^ theta = a at *
  generalize (w : ℝ) ^ theta = b at *
  rw [mul_div_assoc', div_mul_eq_mul_div, div_le_div_iff₀ hwt (by positivity)] at h
  nlinarith [mul_pos hc hRt, mul_pos (mul_pos hc hRt) hwt]

/-! ## Part 3: the record bound -/

theorem root_bound (κ : ℝ) (hκ : 1 < κ) (β : ℝ) (hβ0 : 0 ≤ β) (hβθ : β < theta)
    (C : ℝ) (J : ℕ) (hyp : ∀ j : ℕ, J ≤ j →
      (climbCount ((2 : ℝ) ^ j) ⌈((2 : ℝ) ^ j) ^ κ⌉₊ : ℝ) ≤ C * ((2 : ℝ) ^ j) ^ β) :
    ∃ K : ℝ, ∀ w : ℕ, w % 2 = 1 → ¬ 3 ∣ w → ∀ t : ℕ,
      (collatzT^[t] w : ℝ) ≤ K * (w : ℝ) ^ (κ * theta / (theta - β)) := by
  have hc : (0 : ℝ) < (2 : ℝ) ^ (-46 - theta) := by positivity
  have hd : 0 < theta - β := by linarith
  have hθ : 0 < theta := by have : theta = 21 / 32 := rfl; rw [this]; norm_num
  have he1 : 1 ≤ theta / (theta - β) := by
    rw [le_div_iff₀ hd]; linarith
  set c := (2 : ℝ) ^ (-46 - theta) with hcdef
  set Cp := max C 1 with hCp
  have hCp1 : 1 ≤ Cp := le_max_right _ _
  set D := Cp / c with hD
  set A := max (max 128 ((2 : ℝ) ^ J)) (D ^ (1 / (theta - β))) with hA
  have hA128 : 128 ≤ A := (le_max_left _ _).trans (le_max_left _ _)
  have hA2J : (2 : ℝ) ^ J ≤ A := (le_max_right _ _).trans (le_max_left _ _)
  have hADd : D ^ (1 / (theta - β)) ≤ A := le_max_right _ _
  refine ⟨(2 * A) ^ κ + 1, ?_⟩
  intro w hw hw3 t
  have hw1 : (1 : ℝ) ≤ w := by exact_mod_cast (show 1 ≤ w by omega)
  have hw0 : (0 : ℝ) < w := by linarith
  set e := theta / (theta - β) with hedef
  have hwe1 : 1 ≤ (w : ℝ) ^ e := Real.one_le_rpow hw1 (by linarith)
  have hwe : (w : ℝ) ≤ (w : ℝ) ^ e := Real.self_le_rpow_of_one_le hw1 he1
  set x := A * (w : ℝ) ^ e with hx
  have hx1 : 1 ≤ x := one_le_mul_of_one_le_of_one_le (by linarith) hwe1
  have hxA : A ≤ x := le_mul_of_one_le_right (by linarith) hwe1
  obtain ⟨j', hj1, hj2⟩ := exists_nat_pow_near hx1 (by norm_num : (1 : ℝ) < 2)
  have hRj : ((2 : ℝ) ^ (j' + 1)) = 2 * 2 ^ j' := by ring
  set R := (2 : ℝ) ^ (j' + 1) with hR
  have hRx : x < R := hj2
  have hR2x : R ≤ 2 * x := by rw [hRj]; linarith
  have hR128 : 128 * (w : ℝ) ≤ R := by
    have := mul_le_mul hA128 hwe hw0.le (by linarith)
    linarith
  have hJj : J ≤ j' + 1 := by
    by_contra hlt
    push Not at hlt
    have : (2 : ℝ) ^ (j' + 1) ≤ 2 ^ J := pow_le_pow_right₀ (by norm_num) hlt.le
    linarith
  have hR0 : 0 < R := by linarith
  have hx0 : 0 < x := by linarith
  have hkey : D * (w : ℝ) ^ theta < R ^ (theta - β) := by
    have h1 : D ≤ A ^ (theta - β) := by
      have : (D ^ (1 / (theta - β))) ^ (theta - β) ≤ A ^ (theta - β) :=
        Real.rpow_le_rpow (by positivity) hADd hd.le
      rwa [← Real.rpow_mul (by positivity), one_div, inv_mul_cancel₀ hd.ne', Real.rpow_one] at this
    have h2 : x ^ (theta - β) = A ^ (theta - β) * (w : ℝ) ^ theta := by
      rw [hx, Real.mul_rpow (by linarith) (by positivity), ← Real.rpow_mul hw0.le, hedef,
        div_mul_cancel₀ _ hd.ne']
    have h3 : x ^ (theta - β) < R ^ (theta - β) := Real.rpow_lt_rpow hx0.le hRx hd
    have hwθ : 0 < (w : ℝ) ^ theta := by positivity
    have h4 := mul_le_mul_of_nonneg_right h1 hwθ.le
    linarith
  have hbelow : ∀ t : ℕ, collatzT^[t] w < ⌈R ^ κ⌉₊ := by
    intro t
    by_contra hge
    push Not at hge
    have hlow := lower_count hw hw3 (H := ⌈R ^ κ⌉₊) ⟨t, hge⟩ hR128
    have hup := hyp (j' + 1) hJj
    have hRθ : R ^ theta = R ^ β * R ^ (theta - β) := by
      rw [← Real.rpow_add hR0]; congr 1; ring
    rw [Real.div_rpow hR0.le hw0.le, hRθ] at hlow
    have hRβ : 0 < R ^ β := by positivity
    have hwθ : 0 < (w : ℝ) ^ theta := by positivity
    have hCC : C * R ^ β ≤ Cp * R ^ β := mul_le_mul_of_nonneg_right (le_max_left _ _) hRβ.le
    have h5 : Cp * (w : ℝ) ^ theta < c * R ^ (theta - β) := by
      have := mul_lt_mul_of_pos_left hkey hc
      have h' : c * (D * (w : ℝ) ^ theta) = Cp * (w : ℝ) ^ theta := by
        rw [hD]; field_simp
      linarith
    have h6 : Cp * R ^ β * (w : ℝ) ^ theta < c * (R ^ β * R ^ (theta - β)) := by
      have := mul_lt_mul_of_pos_left h5 hRβ
      linarith
    have h7 : c * (R ^ β * R ^ (theta - β) / (w : ℝ) ^ theta) ≤ C * R ^ β := hlow.trans hup
    rw [← mul_div_assoc, div_le_iff₀ hwθ] at h7
    have h8 := mul_le_mul_of_nonneg_right hCC hwθ.le
    linarith
  have hlt := hbelow t
  have h8 : (collatzT^[t] w : ℝ) < ⌈R ^ κ⌉₊ := by exact_mod_cast hlt
  have h9 := Nat.ceil_lt_add_one (Real.rpow_nonneg hR0.le κ)
  have h10 : R ^ κ ≤ (2 * x) ^ κ := Real.rpow_le_rpow hR0.le hR2x (by linarith)
  have h11 : (2 * x) ^ κ = (2 * A) ^ κ * (w : ℝ) ^ (κ * theta / (theta - β)) := by
    rw [hx, ← mul_assoc, Real.mul_rpow (by positivity) (by positivity), ← Real.rpow_mul hw0.le]
    congr 2
    rw [hedef]; ring
  have hW : 1 ≤ (w : ℝ) ^ (κ * theta / (theta - β)) :=
    Real.one_le_rpow hw1 (by positivity)
  have hfin : (2 * A) ^ κ * (w : ℝ) ^ (κ * theta / (theta - β)) + 1 ≤
      ((2 * A) ^ κ + 1) * (w : ℝ) ^ (κ * theta / (theta - β)) := by linarith
  have : (collatzT^[t] w : ℝ) ≤ R ^ κ + 1 := by linarith
  rw [h11] at h10
  linarith

theorem part_three : ∀ κ : ℝ, 1 < κ → ∀ β : ℝ, 0 ≤ β → β < theta →
    (∃ C : ℝ, ∃ J : ℕ, ∀ j : ℕ, J ≤ j →
      (climbCount ((2 : ℝ) ^ j) ⌈((2 : ℝ) ^ j) ^ κ⌉₊ : ℝ) ≤ C * ((2 : ℝ) ^ j) ^ β) →
    ∃ C : ℝ, ∀ n : ℕ, 1 ≤ n → ∀ t : ℕ,
      (collatzT^[t] n : ℝ) ≤ C * (n : ℝ) ^ (κ * theta / (theta - β)) := by
  intro κ hκ β hβ0 hβθ ⟨C, J, hyp⟩
  obtain ⟨K, hK⟩ := root_bound κ hκ β hβ0 hβθ C J hyp
  have hd : 0 < theta - β := by linarith
  have hθ : 0 < theta := by have : theta = 21 / 32 := rfl; rw [this]; norm_num
  have he1 : 1 ≤ theta / (theta - β) := by
    rw [le_div_iff₀ hd]; linarith
  set E := κ * theta / (theta - β) with hE
  have hE1 : 1 ≤ E := by
    rw [hE, mul_div_assoc]; nlinarith
  refine ⟨max K 0 * 2 ^ E + 2, ?_⟩
  intro n hn t
  have hn1 : (1 : ℝ) ≤ n := by exact_mod_cast hn
  have hn0 : (0 : ℝ) < n := by linarith
  have hnE : (n : ℝ) ≤ (n : ℝ) ^ E := Real.self_le_rpow_of_one_le hn1 hE1
  have hnE0 : 0 < (n : ℝ) ^ E := by positivity
  have hK0 : 0 ≤ max K 0 := le_max_right _ _
  have hP : (0 : ℝ) ≤ max K 0 * 2 ^ E := by positivity
  obtain ⟨w, s, hw, hw3, hwn, hs, hpre⟩ := orbit_root n hn
  rcases orbit_split hs hpre t with h | ⟨t', h⟩
  · have h' : (collatzT^[t] n : ℝ) ≤ 2 * n := by exact_mod_cast h
    nlinarith
  · rw [h]
    have h1 := hK w hw hw3 t'
    have hw1 : (1 : ℝ) ≤ w := by exact_mod_cast (show 1 ≤ w by omega)
    have h2 : (w : ℝ) ≤ 2 * n := by exact_mod_cast hwn
    have h3 : (w : ℝ) ^ E ≤ (2 * (n : ℝ)) ^ E := Real.rpow_le_rpow (by linarith) h2 (by linarith)
    rw [Real.mul_rpow (by norm_num) hn0.le] at h3
    have h4 := mul_le_mul_of_nonneg_left h3 hK0
    have h5 : K * (w : ℝ) ^ E ≤ max K 0 * (w : ℝ) ^ E :=
      mul_le_mul_of_nonneg_right (le_max_left _ _) (by positivity)
    have h6 : max K 0 * 2 ^ E * (n : ℝ) ^ E ≤ (max K 0 * 2 ^ E + 2) * (n : ℝ) ^ E := by
      nlinarith
    calc (collatzT^[t'] w : ℝ) ≤ K * (w : ℝ) ^ E := h1
      _ ≤ _ := by nlinarith

/-! ## The theorem -/

/-- The polynomial-climber criterion: the lower count for an unbounded fertile
root, the boundedness criterion, and the record bound. -/
theorem claim : statement :=
  ⟨fun _ hw hw3 hub _ hR H => lower_count hw hw3 (H := H) (let ⟨t, ht⟩ := hub H; ⟨t, ht.le⟩) hR,
    part_two, part_three⟩

end Collatz.L5440
