/-
Collatz/SpinePotential/L608_OccupancyResiduePincer/WordCount.lean --
claim L608, N22: the exact high-odd word count and the cylinder ceiling.

The word count weighs a word with `j` ones by `3^j 2^(s-j)`; the weights
sum to `5^s`, and a word with `5j ≥ 3s` has fifth-power weight at least
`108^s`, so the count `c` satisfies `c^5 108^s ≤ 3125^s`, and
`3125 · 100^5 ≤ 197^5 · 108` gives `c · 100^s ≤ 197^s`. The residue
transfer is Terras's induction on the prefix length; the cylinder
ceiling injects the cylinder's members in `[a, a+L)` into the quotients
`(x - a)/2^s`.
-/
import Collatz.SpinePotential.L608_OccupancyResiduePincer.Statement
import Collatz.SpinePotential.L607_TransducerCarrySustainability.Basic

namespace Collatz.L608

open Filter

/-! ### The Bernoulli weight count -/

/-- The number of ones of a binary word. -/
def wordOnes {s : ℕ} (w : Fin s → Bool) : ℕ :=
  (Finset.univ.filter (fun j => w j = true)).card

/-- The `(3, 2)` weight of a word: `3^(ones) 2^(zeros)`. -/
def wordWeight {s : ℕ} (w : Fin s → Bool) : ℕ :=
  ∏ i, if w i = true then 3 else 2

/-- The weight in closed form: `3^(ones) 2^(zeros)`. -/
theorem wordWeight_eq {s : ℕ} (w : Fin s → Bool) :
    wordWeight w = 3 ^ wordOnes w * 2 ^ (s - wordOnes w) := by
  have hcard := Finset.card_filter_add_card_filter_not
    (s := (Finset.univ : Finset (Fin s))) (fun j => w j = true)
  simp only [Finset.card_univ, Fintype.card_fin] at hcard
  rw [wordWeight, Finset.prod_ite, Finset.prod_const, Finset.prod_const, wordOnes]
  congr 2
  omega

/-- The weights of all words of length `s` sum to `5^s`. -/
theorem sum_wordWeight (s : ℕ) : ∑ w : Fin s → Bool, wordWeight w = 5 ^ s := by
  calc ∑ w : Fin s → Bool, wordWeight w
      = ∏ _i : Fin s, ∑ b : Bool, (if b = true then 3 else 2) :=
        (Fintype.prod_sum (fun (_ : Fin s) (b : Bool) => if b = true then 3 else 2)).symm
    _ = 5 ^ s := by simp

/-- A word with at least `3s/5` ones has weight at least `(3^3 2^2)^(s/5)`, in fifth powers. -/
theorem wordWeight_pow_five {s : ℕ} (w : Fin s → Bool) (hw : 3 * s ≤ 5 * wordOnes w) :
    108 ^ s ≤ wordWeight w ^ 5 := by
  have hle : wordOnes w ≤ s := by
    simpa [wordOnes] using Finset.card_filter_le (Finset.univ : Finset (Fin s)) _
  rw [wordWeight_eq]
  generalize wordOnes w = j at hw hle ⊢
  obtain ⟨z, rfl⟩ : ∃ z, s = j + z := ⟨s - j, by omega⟩
  rw [Nat.add_sub_cancel_left]
  obtain ⟨d, hd⟩ : ∃ d, 2 * j = 3 * z + d := ⟨2 * j - 3 * z, by omega⟩
  have h108 : 108 ^ (j + z) = 3 ^ (3 * z + 3 * j) * 2 ^ (5 * z) * 2 ^ d := by
    rw [show (108 : ℕ) = 3 ^ 3 * 2 ^ 2 by norm_num, mul_pow, ← pow_mul, ← pow_mul, mul_assoc,
      ← pow_add]
    congr 2 <;> omega
  have hw5 : (3 ^ j * 2 ^ z) ^ 5 = 3 ^ (3 * z + 3 * j) * 2 ^ (5 * z) * 3 ^ d := by
    rw [mul_pow, ← pow_mul, ← pow_mul, mul_right_comm, ← pow_add]
    congr 2 <;> omega
  rw [h108, hw5]
  exact Nat.mul_le_mul_left _ (Nat.pow_le_pow_left (by norm_num) d)

/-- The high-odd word count, integer form: `count · 100^s ≤ 197^s`. -/
theorem highOdd_count_mul_le (s : ℕ) :
    ((Finset.univ : Finset (Fin s → Bool)).filter
      (fun w => 3 * s ≤ 5 * wordOnes w)).card * 100 ^ s ≤ 197 ^ s := by
  set G := (Finset.univ : Finset (Fin s → Bool)).filter (fun w => 3 * s ≤ 5 * wordOnes w)
  set c := G.card
  -- `c^5 · 108^s ≤ 3125^s`
  have hc : c ^ 5 * 108 ^ s ≤ 3125 ^ s := by
    rcases G.eq_empty_or_nonempty with hG | hG
    · simp [c, hG]
    obtain ⟨w₀, hw₀, hmin⟩ := G.exists_min_image wordWeight hG
    have hsum : c * wordWeight w₀ ≤ 5 ^ s := by
      calc c * wordWeight w₀ = ∑ _w ∈ G, wordWeight w₀ := by simp [c]
        _ ≤ ∑ w ∈ G, wordWeight w := Finset.sum_le_sum hmin
        _ ≤ ∑ w : Fin s → Bool, wordWeight w :=
          Finset.sum_le_sum_of_subset (Finset.subset_univ G)
        _ = 5 ^ s := sum_wordWeight s
    have h5 := Nat.pow_le_pow_left hsum 5
    have hw := wordWeight_pow_five w₀ (Finset.mem_filter.mp hw₀).2
    calc c ^ 5 * 108 ^ s ≤ c ^ 5 * wordWeight w₀ ^ 5 := Nat.mul_le_mul_left _ hw
      _ = (c * wordWeight w₀) ^ 5 := (mul_pow _ _ _).symm
      _ ≤ (5 ^ s) ^ 5 := h5
      _ = 3125 ^ s := by rw [← pow_mul, mul_comm, pow_mul]; norm_num
  have hbase : 3125 * 100 ^ 5 ≤ 197 ^ 5 * 108 := by norm_num
  have hs : 3125 ^ s * (100 ^ s) ^ 5 ≤ (197 ^ s) ^ 5 * 108 ^ s := by
    rw [← pow_mul, ← pow_mul, mul_comm s 5, pow_mul, pow_mul, ← mul_pow, ← mul_pow]
    exact Nat.pow_le_pow_left hbase s
  generalize 100 ^ s = A at hs ⊢
  generalize 197 ^ s = B at hs ⊢
  have hDpos : 0 < 108 ^ s := by positivity
  generalize 108 ^ s = D at hc hs hDpos ⊢
  have h5 : (c * A) ^ 5 * D ≤ B ^ 5 * D := by
    calc (c * A) ^ 5 * D = c ^ 5 * D * A ^ 5 := by ring
      _ ≤ 3125 ^ s * A ^ 5 := Nat.mul_le_mul_right _ hc
      _ ≤ B ^ 5 * D := hs
  exact (Nat.pow_le_pow_iff_left (by norm_num)).mp
    (Nat.le_of_mul_le_mul_right h5 hDpos)

/-! ### The residue transfer and the cylinder ceiling -/

/-- Equal length-`s` shortcut parity prefixes force congruence mod `2^s` (Terras). -/
theorem modEq_of_parityPrefix_eq :
    ∀ (s x y : ℕ), parityPrefix s x = parityPrefix s y → x ≡ y [MOD 2 ^ s] := by
  intro s
  induction s with
  | zero => intro x y _; simp [Nat.ModEq, Nat.mod_one]
  | succ s ih =>
    intro x y h
    have h0 : x % 2 = y % 2 := by
      have h0' := congrFun h 0
      simp only [parityPrefix, Fin.val_zero, Function.iterate_zero, id_eq] at h0'
      rcases Nat.mod_two_eq_zero_or_one x with hx | hx <;>
        rcases Nat.mod_two_eq_zero_or_one y with hy | hy <;> simp [hx, hy] at h0' ⊢
    have hT : parityPrefix s (collatzT x) = parityPrefix s (collatzT y) := by
      funext j
      have hj := congrFun h j.succ
      simp only [parityPrefix, Fin.val_succ, Function.iterate_succ_apply] at hj ⊢
      exact hj
    have ih' := ih _ _ hT
    rw [pow_succ']
    by_cases hx : x % 2 = 0
    · have hy : y % 2 = 0 := by omega
      have ex : x = 2 * collatzT x := by unfold collatzT; split <;> omega
      have ey : y = 2 * collatzT y := by unfold collatzT; split <;> omega
      rw [ex, ey]
      exact Nat.ModEq.mul_left' 2 ih'
    · have hy : ¬y % 2 = 0 := by omega
      have ex : 3 * x + 1 = 2 * collatzT x := by unfold collatzT; split <;> omega
      have ey : 3 * y + 1 = 2 * collatzT y := by unfold collatzT; split <;> omega
      have h3 : 3 * x + 1 ≡ 3 * y + 1 [MOD 2 * 2 ^ s] := by
        rw [ex, ey]
        exact Nat.ModEq.mul_left' 2 ih'
      refine Nat.ModEq.cancel_left_of_coprime (c := 3) ?_ (Nat.ModEq.add_right_cancel' 1 h3)
      rw [← pow_succ']
      exact Nat.Coprime.pow_left _ (by decide)

/-- Integers in `[a, a+L)` with one prescribed length-`s` parity prefix number at most
`⌈L/2^s⌉`. -/
theorem cylinder_card_le (s a L : ℕ) (p : Fin s → Bool) :
    ((Finset.Ico a (a + L)).filter (fun x => parityPrefix s x = p)).card ≤
      (L + 2 ^ s - 1) / 2 ^ s := by
  set S := (Finset.Ico a (a + L)).filter (fun x => parityPrefix s x = p)
  have hpos : 0 < 2 ^ s := Nat.two_pow_pos s
  rcases Nat.eq_zero_or_pos L with hL | hL
  · subst hL; simp [S]
  have hmaps : Set.MapsTo (fun x => (x - a) / 2 ^ s) (S : Set ℕ)
      (Finset.range ((L + 2 ^ s - 1) / 2 ^ s) : Set ℕ) := by
    intro x hx
    simp only [S, Finset.coe_filter, Finset.mem_Ico, Set.mem_ofPred_eq] at hx
    simp only [Finset.coe_range, Set.mem_Iio]
    have h1 : (x - a) / 2 ^ s ≤ (L - 1) / 2 ^ s := Nat.div_le_div_right (by omega)
    have h2 : (L + 2 ^ s - 1) / 2 ^ s = (L - 1) / 2 ^ s + 1 := by
      rw [show L + 2 ^ s - 1 = L - 1 + 2 ^ s by omega, Nat.add_div_right _ hpos]
    omega
  have hinj : Set.InjOn (fun x => (x - a) / 2 ^ s) (S : Set ℕ) := by
    intro x hx y hy hxy
    simp only [S, Finset.coe_filter, Finset.mem_Ico, Set.mem_ofPred_eq] at hx hy
    have hmod : x ≡ y [MOD 2 ^ s] := modEq_of_parityPrefix_eq s x y (hx.2.trans hy.2.symm)
    have hmod' : x - a ≡ y - a [MOD 2 ^ s] := by
      have : x - a + a ≡ y - a + a [MOD 2 ^ s] := by
        rw [Nat.sub_add_cancel hx.1.1, Nat.sub_add_cancel hy.1.1]; exact hmod
      exact Nat.ModEq.add_right_cancel' a this
    have ex := Nat.div_add_mod (x - a) (2 ^ s)
    have ey := Nat.div_add_mod (y - a) (2 ^ s)
    simp only at hxy
    rw [hxy, show (x - a) % 2 ^ s = (y - a) % 2 ^ s from hmod', ey] at ex
    omega
  simpa using Finset.card_le_card_of_injOn _ hmaps hinj

/-! ### N22 -/

/-- **N22.** The high-odd word count `≤ (197/100)^s`, the residue transfer, and the cylinder
ceiling `⌈L/2^s⌉ ≤ L/2^s + 1`. -/
theorem wordCount_holds : wordCount := by
  refine ⟨fun s _ => ?_, modEq_of_parityPrefix_eq,
    fun s a L p => ⟨cylinder_card_le s a L p, ?_⟩⟩
  · have h := highOdd_count_mul_le s
    have h' : (((Finset.univ : Finset (Fin s → Bool)).filter
        (fun w => 3 * s ≤ 5 * wordOnes w)).card : ℝ) * 100 ^ s ≤ 197 ^ s := by
      exact_mod_cast h
    rw [div_pow, le_div_iff₀ (by positivity)]
    exact h'
  · have h := cylinder_card_le s a L p
    have hpos : (0 : ℝ) < 2 ^ s := by positivity
    calc (((Finset.Ico a (a + L)).filter (fun x => parityPrefix s x = p)).card : ℝ)
        ≤ (((L + 2 ^ s - 1) / 2 ^ s : ℕ) : ℝ) := by exact_mod_cast h
      _ ≤ ((L + 2 ^ s - 1 : ℕ) : ℝ) / 2 ^ s := by
        have := Nat.cast_div_le (α := ℝ) (m := L + 2 ^ s - 1) (n := 2 ^ s)
        simpa using this
      _ ≤ ((L : ℝ) + 2 ^ s) / 2 ^ s := by
        gcongr
        have : L + 2 ^ s - 1 ≤ L + 2 ^ s := Nat.sub_le _ _
        exact_mod_cast this
      _ = (L : ℝ) / 2 ^ s + 1 := by field_simp

end Collatz.L608
