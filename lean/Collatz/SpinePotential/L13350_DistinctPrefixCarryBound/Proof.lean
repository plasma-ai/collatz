/-
Collatz/SpinePotential/L13350_DistinctPrefixCarryBound/Proof.lean -- proof
of claim L13350.

Wiki claim: wiki/theory/spine_potential/L13350_distinct_prefix_carry_bound
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Orbit positivity: `T` maps positive integers to positive integers
  (`collatzT_pos`, `orbit_pos`).
* The carry identity (1): one step updates `o_t`, `lambda_t` and `E_t`
  by parity (`oddCount_succ`, `carry_succ`); an even step halves `x`
  and an odd step is `(3x+1)/2 = (3/2) x (1 + 1/(3x))`, so induction on
  `t` gives `x_t = m lambda_t E_t` (`carry_identity`).
* The polynomial inequality (2): `(1 + 1/(3x))^6 (x-1) <= x+1`, since
  `(3x)^6(x+1) - (3x+1)^6(x-1)` is a polynomial with positive
  coefficients (`factor_pow_six_mul_le`); the first factor is at most
  `4/3` (`factor_le_four_thirds`).
* Telescoping: inserting the distinct odd states in increasing order,
  the `r`-th one is at least `2r-1`, so its factor's sixth power is at
  most `r/(r-1)`, and the product is at most `(4/3)^6 r`
  (`prod_odd_le`).
* On a distinct prefix the odd states `x_j`, `j < t`, are `r <= t`
  distinct positive odd integers (`carry_pow_six_le`); with
  `(4/3)^6 < 6` this gives `E_t^6 <= 6(t+1)`, and taking sixth roots in
  (1) gives the bound on `x_t` (`orbit_le`).
-/
import Collatz.SpinePotential.L13350_DistinctPrefixCarryBound.Statement

namespace Collatz.L13350

/-! ## Orbit positivity -/

theorem collatzT_pos {n : ℕ} (hn : 1 ≤ n) : 1 ≤ collatzT n := by
  unfold collatzT
  split_ifs <;> omega

theorem orbit_succ (m j : ℕ) : orbit m (j + 1) = collatzT (orbit m j) := by
  rw [orbit, orbit, Function.iterate_succ_apply']

theorem orbit_pos {m : ℕ} (hm : 1 ≤ m) (j : ℕ) : 1 ≤ orbit m j := by
  induction j with
  | zero => simpa [orbit] using hm
  | succ j ih =>
    rw [orbit_succ]
    exact collatzT_pos ih

/-! ## The carry identity -/

theorem oddCount_succ (m t : ℕ) :
    oddCount m (t + 1) = oddCount m t + if orbit m t % 2 = 1 then 1 else 0 := by
  unfold oddCount
  rw [Finset.range_add_one, Finset.filter_insert]
  split_ifs with h
  · rw [Finset.card_insert_of_notMem (by simp)]
  · rfl

theorem carry_succ (m t : ℕ) :
    carry m (t + 1) =
      carry m t * if orbit m t % 2 = 1 then 1 + 1 / (3 * (orbit m t : ℝ)) else 1 := by
  unfold carry
  rw [Finset.range_add_one, Finset.filter_insert]
  split_ifs with h
  · rw [Finset.prod_insert (by simp), mul_comm]
  · rw [mul_one]

theorem carry_identity {m : ℕ} (hm : 1 ≤ m) (t : ℕ) :
    (orbit m t : ℝ) = m * coeffLambda m t * carry m t := by
  induction t with
  | zero =>
    rw [show orbit m 0 = m from rfl]
    simp [coeffLambda, carry, oddCount]
  | succ t ih =>
    have hx : (1 : ℝ) ≤ orbit m t := by exact_mod_cast orbit_pos hm t
    unfold coeffLambda at ih ⊢
    rw [oddCount_succ, carry_succ, orbit_succ]
    rcases Nat.mod_two_eq_zero_or_one (orbit m t) with h | h
    · have hne : ¬ orbit m t % 2 = 1 := by omega
      simp only [hne, ↓reduceIte]
      rw [collatzT_of_even h,
        Nat.cast_div (Nat.dvd_of_mod_eq_zero h) (by norm_num), ih]
      push_cast
      rw [pow_succ]
      ring
    · simp only [h, ↓reduceIte]
      rw [collatzT_of_odd h,
        Nat.cast_div (Nat.dvd_of_mod_eq_zero (by omega)) (by norm_num)]
      have key : ((3 * orbit m t + 1 : ℕ) : ℝ) / ((2 : ℕ) : ℝ) =
          (orbit m t : ℝ) * (3 / 2) * (1 + 1 / (3 * (orbit m t : ℝ))) := by
        push_cast
        field_simp
      rw [key, pow_succ, pow_succ]
      nth_rw 1 [ih]
      ring

/-! ## The factor bounds -/

/-- (2) of the proof: `(1 + 1/(3x))^6 (x-1) ≤ x+1`. -/
theorem factor_pow_six_mul_le {x : ℝ} (hx : 0 < x) :
    (1 + 1 / (3 * x)) ^ 6 * (x - 1) ≤ x + 1 := by
  have h : 1 + 1 / (3 * x) = (3 * x + 1) / (3 * x) := by
    field_simp
  have hpoly : (x + 1) * (3 * x) ^ 6 - (3 * x + 1) ^ 6 * (x - 1) =
      243 * x ^ 5 + 675 * x ^ 4 + 405 * x ^ 3 + 117 * x ^ 2 + 17 * x + 1 := by
    ring
  have hpos : 0 ≤ 243 * x ^ 5 + 675 * x ^ 4 + 405 * x ^ 3 + 117 * x ^ 2 + 17 * x + 1 := by
    positivity
  rw [h, div_pow, div_mul_eq_mul_div, div_le_iff₀ (by positivity)]
  linarith

/-- The first factor: `1 + 1/(3x) ≤ 4/3` for `x ≥ 1`. -/
theorem factor_le_four_thirds {x : ℝ} (hx : 1 ≤ x) :
    1 + 1 / (3 * x) ≤ 4 / 3 := by
  have : 1 / (3 * x) ≤ 1 / 3 := by
    apply one_div_le_one_div_of_le (by norm_num)
    linarith
  linarith

/-- The `r`-th odd state `a ≥ 2r-1` (here `a ≥ 2r+1` with `r ≥ 1`
earlier ones): its factor's sixth power is at most `(r+1)/r`. -/
theorem factor_pow_six_mul_card_le {a r : ℝ} (hr : 1 ≤ r) (ha : 2 * r + 1 ≤ a) :
    (1 + 1 / (3 * a)) ^ 6 * r ≤ r + 1 := by
  have ha0 : 0 < a := by linarith
  have h1 := factor_pow_six_mul_le ha0
  have hF : 0 ≤ (1 + 1 / (3 * a)) ^ 6 := by positivity
  set F := (1 + 1 / (3 * a)) ^ 6
  have h2 : (F * r - (r + 1)) * (a - 1) ≤ 0 := by
    nlinarith
  have h3 : 0 < a - 1 := by linarith
  nlinarith

/-! ## Telescoping over distinct odd states -/

/-- A nonempty finite set of odd naturals has carry product at most
`(4/3)^6` times its size. -/
theorem prod_odd_le (s : Finset ℕ) (hs : ∀ y ∈ s, y % 2 = 1) (hne : s.Nonempty) :
    ∏ y ∈ s, (1 + 1 / (3 * (y : ℝ))) ^ 6 ≤ (4 / 3 : ℝ) ^ 6 * (s.card : ℝ) := by
  induction s using Finset.induction_on_max with
  | empty => exact absurd hne (by simp)
  | insert a s ha ih =>
    have has : a ∉ s := fun h => lt_irrefl a (ha a h)
    have hodd : a % 2 = 1 := hs a (by simp)
    have hs' : ∀ y ∈ s, y % 2 = 1 := fun y hy => hs y (by simp [hy])
    have ha1 : (1 : ℝ) ≤ a := by exact_mod_cast (show 1 ≤ a by omega)
    rw [Finset.prod_insert has, Finset.card_insert_of_notMem has]
    rcases s.eq_empty_or_nonempty with rfl | hne'
    · have h := factor_le_four_thirds ha1
      have h0 : (0 : ℝ) ≤ 1 + 1 / (3 * (a : ℝ)) := by positivity
      simp only [Finset.prod_empty, mul_one, Finset.card_empty, zero_add, Nat.cast_one]
      exact pow_le_pow_left₀ h0 h 6
    · have ih' := ih hs' hne'
      have hcard : s.card ≤ (Finset.range (a / 2)).card := by
        apply Finset.card_le_card_of_injOn (fun y => y / 2)
        · intro y hy
          have := ha y hy
          have := hs' y hy
          simp only [Finset.coe_range, Set.mem_Iio]
          omega
        · intro y₁ hy₁ y₂ hy₂ h
          have := hs' y₁ hy₁
          have := hs' y₂ hy₂
          simp only at h
          omega
      rw [Finset.card_range] at hcard
      have hr : 1 ≤ s.card := Finset.card_pos.mpr hne'
      have hr' : (1 : ℝ) ≤ s.card := by exact_mod_cast hr
      have ha' : 2 * (s.card : ℝ) + 1 ≤ a := by exact_mod_cast (show 2 * s.card + 1 ≤ a by omega)
      have hstep := factor_pow_six_mul_card_le hr' ha'
      have hF : 0 ≤ (1 + 1 / (3 * (a : ℝ))) ^ 6 := by positivity
      push_cast
      calc (1 + 1 / (3 * (a : ℝ))) ^ 6 * ∏ y ∈ s, (1 + 1 / (3 * (y : ℝ))) ^ 6
          ≤ (1 + 1 / (3 * (a : ℝ))) ^ 6 * ((4 / 3) ^ 6 * s.card) :=
            mul_le_mul_of_nonneg_left ih' hF
        _ = (4 / 3) ^ 6 * ((1 + 1 / (3 * (a : ℝ))) ^ 6 * s.card) := by ring
        _ ≤ (4 / 3) ^ 6 * (s.card + 1) := by gcongr

/-! ## The distinct-prefix bounds -/

theorem carry_pow_six_le {m : ℕ} (t : ℕ)
    (hd : ∀ i j : ℕ, i ≤ t → j ≤ t → orbit m i = orbit m j → i = j) :
    carry m t ^ 6 ≤ 6 * ((t : ℝ) + 1) := by
  set S := (Finset.range t).filter (fun j => orbit m j % 2 = 1) with hS
  have hinj : Set.InjOn (orbit m) S := by
    intro i hi j hj hij
    simp only [hS, Finset.coe_filter, Finset.mem_range, Set.mem_ofPred_eq] at hi hj
    exact hd i j (by omega) (by omega) hij
  have hcarry : carry m t ^ 6 = ∏ y ∈ S.image (orbit m), (1 + 1 / (3 * (y : ℝ))) ^ 6 := by
    rw [Finset.prod_image hinj, carry, Finset.prod_pow]
  have hcard : (S.image (orbit m)).card ≤ t := by
    rw [Finset.card_image_of_injOn hinj]
    exact (Finset.card_filter_le _ _).trans (by simp)
  have ht : (0 : ℝ) ≤ t := by positivity
  rcases (S.image (orbit m)).eq_empty_or_nonempty with he | hne
  · rw [hcarry, he, Finset.prod_empty]
    linarith
  · rw [hcarry]
    refine (prod_odd_le _ ?_ hne).trans ?_
    · intro y hy
      obtain ⟨j, hj, rfl⟩ := Finset.mem_image.mp hy
      exact (Finset.mem_filter.mp hj).2
    · have hc : ((S.image (orbit m)).card : ℝ) ≤ t := by exact_mod_cast hcard
      have hc0 : (0 : ℝ) ≤ (S.image (orbit m)).card := by positivity
      have h43 : ((4 : ℝ) / 3) ^ 6 ≤ 6 := by norm_num
      nlinarith

theorem orbit_le {m : ℕ} (hm : 1 ≤ m) (t : ℕ)
    (hd : ∀ i j : ℕ, i ≤ t → j ≤ t → orbit m i = orbit m j → i = j) :
    (orbit m t : ℝ) ≤ m * coeffLambda m t * (6 * ((t : ℝ) + 1)) ^ ((1 : ℝ) / 6) := by
  rw [carry_identity hm t]
  have hE : 0 ≤ carry m t := Finset.prod_nonneg (fun j _ => by positivity)
  have hc : 0 ≤ (m : ℝ) * coeffLambda m t := by
    unfold coeffLambda
    positivity
  apply mul_le_mul_of_nonneg_left _ hc
  calc carry m t = (carry m t ^ 6) ^ ((1 : ℝ) / 6) := by
        rw [← Real.rpow_natCast, ← Real.rpow_mul hE]
        norm_num
    _ ≤ (6 * ((t : ℝ) + 1)) ^ ((1 : ℝ) / 6) :=
        Real.rpow_le_rpow (by positivity) (carry_pow_six_le t hd) (by norm_num)

theorem claim : statement :=
  ⟨fun _ hm t => carry_identity hm t,
    fun _ hm t hd => ⟨carry_pow_six_le t hd, orbit_le hm t hd⟩⟩

end Collatz.L13350
