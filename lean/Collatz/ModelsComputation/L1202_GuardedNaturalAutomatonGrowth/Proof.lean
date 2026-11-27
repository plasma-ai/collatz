/-
Collatz/ModelsComputation/L1202_GuardedNaturalAutomatonGrowth/Proof.lean -- proof of claim L1202.

Wiki claim: wiki/theory/models_computation/guarded_mod8/L1202_guarded_natural_automaton_growth
(see Statement.lean for the statement transcription; the card's _proof.md
and arithmetic.md pages carry the prose proof these modules render).

Proof route:

* Word algebra: `wordMat` is multiplicative over concatenation, and the
  numeral `numOf w = val(1 w)` inverts `digitsBelowLead`.
* Relevance: restricting to relevant indices preserves every entry
  between relevant indices (`relWordMat_eq`).
* Guarded chains (arithmetic.md Sections 1-2): halving, the selected
  inverse table, its band form iterated `t` times (`inverse_bands`),
  the guarded `110` chain and its integer bit-length gain (`log_gain`).
* Counting component crossings: the first-exit inequality
  (`wordMat_le_exit`) gives the 0/1 polynomial bound
  (`polynomialGrowth_of_zeroOne`) and, for a diagonal rate `G`, the
  bound `V(n) ≤ C (l(n)+1)^k G^l(n)` (`value_le_rate`).
* Powers of 2 modulo powers of 3: `v_3(4^s - 1) = 1 + v_3(s)`, 2 is a
  primitive root modulo `3^(t+1)`, residue selection.
* The heavy-family contradiction (arithmetic.md Section 3) with one
  free digit block in place of the covering lemma
  (`heavy_family_false`).
* Rational digit frequencies (proof Section 2): `block_frequency`,
  `sum_blocks_le`, `middle_band_floor`, `toWord_rational_blocks`.
* Components (proof Section 3): products restricted to a component are
  multiplicative there (`compMat_append`); if no component has a uniform
  lower bound, one word `z` contracts every component
  (`exists_contracting_word`), and the first-exit inequality along
  `|z|`-digit blocks bounds every product of `r` blocks by
  `B (r+1)^k G^(|z| r) 2^(-K_z)`, `K_z` the number of blocks equal to `z`
  (`blocks_le`).
* The maximal rate (proof Section 2): a relevant loop of rate close to `G`
  (`exists_good_loop`), pumped and pulled back through `t` selected
  inverse steps, gives values at least its weight on numerals whose middle
  digits are those of a rational `a'/(3^α b'')` (`band_word`); there `z`
  occurs with frequency about `2^(-|z|)` (`count_blocks_ge`), so the
  contraction caps those values below the loop's rate. This direct
  comparison replaces the card's average-rate limits, and gives a
  component with a uniform lower bound (`exists_heavy_component`).
* The heavy family (proof Sections 4-6, `Corner.lean`): the normalized
  products of that component form a compact semigroup whose corner group
  at a minimal-rank idempotent is finite, which gives a family
  `w (β w)^h` heavy in one entry uniformly over the free block `β`
  (`exists_family`); entrance and exit words transfer it to `V`
  (`exists_heavy_family`).
* The claim: no relevant loop has weight 2 or more (`no_heavy_loop`), so
  every internal product is 0 or 1, and the polynomial bound follows.
-/
import Collatz.ModelsComputation.L1202_GuardedNaturalAutomatonGrowth.Corner
import Collatz.ModelsComputation.L1202_GuardedNaturalAutomatonGrowth.Statement
import Mathlib

namespace Collatz.L1202

open Matrix

variable {k : ℕ}

/-! ## Word algebra -/

theorem wordMat_nil (N0 N1 : Matrix (Fin k) (Fin k) ℕ) : wordMat N0 N1 [] = 1 := by
  simp [wordMat]

theorem wordMat_cons (N0 N1 : Matrix (Fin k) (Fin k) ℕ) (b : Bool) (w : List Bool) :
    wordMat N0 N1 (b :: w) = letterMat N0 N1 b * wordMat N0 N1 w := by
  simp [wordMat]

theorem wordMat_append (N0 N1 : Matrix (Fin k) (Fin k) ℕ) (v w : List Bool) :
    wordMat N0 N1 (v ++ w) = wordMat N0 N1 v * wordMat N0 N1 w := by
  simp [wordMat, List.prod_append]

/-- The numeral `val(1 w)`: the leading 1 followed by the digits of `w`,
most significant first. -/
def numOf (w : List Bool) : ℕ :=
  w.foldl (fun a b => 2 * a + cond b 1 0) 1

theorem numOf_nil : numOf [] = 1 := rfl

theorem numOf_append_singleton (w : List Bool) (b : Bool) :
    numOf (w ++ [b]) = 2 * numOf w + cond b 1 0 := by
  simp [numOf, List.foldl_append]

theorem numOf_pos (w : List Bool) : 0 < numOf w := by
  induction w using List.reverseRecOn with
  | nil => simp [numOf_nil]
  | append_singleton w b ih => rw [numOf_append_singleton]; omega

theorem digitsBelowLead_bit (n : ℕ) (b : Bool) (hn : 1 ≤ n) :
    digitsBelowLead (2 * n + cond b 1 0) = digitsBelowLead n ++ [b] := by
  have h1 : 2 * n + cond b 1 0 = Nat.bit b n := by
    cases b <;> simp [Nat.bit_val]
  have hne : Nat.bits n ≠ [] := by
    intro h
    have h2 := Nat.size_eq_bits_len n
    rw [h, List.length_nil] at h2
    have := Nat.size_pos.mpr (show 0 < n by omega)
    omega
  rw [h1, digitsBelowLead, digitsBelowLead, Nat.bits_append_bit n b (by omega),
    List.reverse_cons]
  obtain ⟨a, l, hl⟩ := List.exists_cons_of_ne_nil (List.reverse_ne_nil_iff.mpr hne)
  rw [hl]
  simp

theorem digitsBelowLead_numOf (w : List Bool) : digitsBelowLead (numOf w) = w := by
  induction w using List.reverseRecOn with
  | nil => rfl
  | append_singleton w b ih =>
    rw [numOf_append_singleton, digitsBelowLead_bit _ _ (numOf_pos w), ih]

theorem numOf_digitsBelowLead {n : ℕ} (hn : 1 ≤ n) : numOf (digitsBelowLead n) = n := by
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    rcases Nat.lt_or_ge n 2 with h | h
    · obtain rfl : n = 1 := by omega
      rfl
    · have hm : 1 ≤ n / 2 := by omega
      have hn' : n = 2 * (n / 2) + cond (n % 2 == 1) 1 0 := by
        rcases Nat.mod_two_eq_zero_or_one n with h2 | h2 <;> simp [h2] <;> omega
      rw [hn', digitsBelowLead_bit _ _ hm, numOf_append_singleton, ih _ (by omega) hm]

/-- The value of the digit word `w` without a leading 1. -/
def wval (w : List Bool) : ℕ :=
  w.foldl (fun a b => 2 * a + cond b 1 0) 0

theorem foldl_bits_shift (w : List Bool) (a : ℕ) :
    w.foldl (fun a b => 2 * a + cond b 1 0) a = a * 2 ^ w.length + wval w := by
  induction w using List.reverseRecOn generalizing a with
  | nil => simp [wval]
  | append_singleton w b ih =>
    simp only [List.foldl_append, List.foldl_cons, List.foldl_nil, List.length_append,
      List.length_singleton, wval]
    rw [ih a]
    have := ih 0
    simp only [zero_mul, zero_add] at this
    rw [← wval, ← this, pow_succ]
    ring

theorem numOf_eq (w : List Bool) : numOf w = 2 ^ w.length + wval w := by
  rw [numOf, foldl_bits_shift, one_mul]

theorem wval_append (v w : List Bool) : wval (v ++ w) = wval v * 2 ^ w.length + wval w := by
  rw [wval, List.foldl_append, foldl_bits_shift, ← wval]

theorem wval_lt (w : List Bool) : wval w < 2 ^ w.length := by
  induction w using List.reverseRecOn with
  | nil => simp [wval]
  | append_singleton w b ih =>
    rw [wval_append, List.length_append, List.length_singleton, pow_succ 2 w.length, pow_one]
    have : wval [b] ≤ 1 := by cases b <;> simp [wval]
    omega

theorem numOf_append (v w : List Bool) : numOf (v ++ w) = numOf v * 2 ^ w.length + wval w := by
  rw [numOf, List.foldl_append, foldl_bits_shift, ← numOf]

theorem log_numOf (w : List Bool) : Nat.log 2 (numOf w) = w.length := by
  apply Nat.log_eq_of_pow_le_of_lt_pow
  · rw [numOf_eq]; omega
  · rw [numOf_eq, pow_succ]; have := wval_lt w; omega

theorem length_digitsBelowLead {n : ℕ} (hn : 1 ≤ n) :
    (digitsBelowLead n).length = Nat.log 2 n := by
  conv_rhs => rw [← numOf_digitsBelowLead hn]
  rw [log_numOf]

/-- `V` read on a digit word: `u^T N_w c`. -/
def valueW (N0 N1 : Matrix (Fin k) (Fin k) ℕ) (u c : Fin k → ℕ) (w : List Bool) : ℕ :=
  u ⬝ᵥ (wordMat N0 N1 w *ᵥ c)

theorem value_numOf (N0 N1 : Matrix (Fin k) (Fin k) ℕ) (u c : Fin k → ℕ) (w : List Bool) :
    value N0 N1 u c (numOf w) = valueW N0 N1 u c w := by
  rw [value, digitsBelowLead_numOf, valueW]

/-! ## Relevant indices -/

section Relevance

variable (N0 N1 : Matrix (Fin k) (Fin k) ℕ) (u c : Fin k → ℕ)

theorem reachedFrom_step {i l : Fin k} (hi : ReachedFrom N0 N1 u i) {v : List Bool}
    (hv : 0 < wordMat N0 N1 v i l) : ReachedFrom N0 N1 u l := by
  obtain ⟨w, hw⟩ := hi
  refine ⟨w ++ v, ?_⟩
  rw [wordMat_append, ← Matrix.vecMul_vecMul, Matrix.vecMul]
  calc 0 < (u ᵥ* wordMat N0 N1 w) i * wordMat N0 N1 v i l := Nat.mul_pos hw hv
    _ ≤ _ := by
      unfold dotProduct
      exact Finset.single_le_sum (f := fun m => (u ᵥ* wordMat N0 N1 w) m * wordMat N0 N1 v m l)
        (fun _ _ => Nat.zero_le _) (Finset.mem_univ i)

theorem reachesTo_step {i l : Fin k} (hl : ReachesTo N0 N1 c l) {v : List Bool}
    (hv : 0 < wordMat N0 N1 v i l) : ReachesTo N0 N1 c i := by
  obtain ⟨w, hw⟩ := hl
  refine ⟨v ++ w, ?_⟩
  rw [wordMat_append, ← Matrix.mulVec_mulVec, Matrix.mulVec]
  calc 0 < wordMat N0 N1 v i l * (wordMat N0 N1 w *ᵥ c) l := Nat.mul_pos hv hw
    _ ≤ _ := by
      unfold dotProduct
      exact Finset.single_le_sum (f := fun m => wordMat N0 N1 v i m * (wordMat N0 N1 w *ᵥ c) m)
        (fun _ _ => Nat.zero_le _) (Finset.mem_univ l)

theorem letterMat_relMat (b : Bool) :
    letterMat (relMat N0 N1 u c N0) (relMat N0 N1 u c N1) b =
      relMat N0 N1 u c (letterMat N0 N1 b) := by
  cases b <;> rfl

theorem relWordMat_eq {i j : Fin k} (hi : Relevant N0 N1 u c i) (hj : Relevant N0 N1 u c j)
    (w : List Bool) : relWordMat N0 N1 u c w i j = wordMat N0 N1 w i j := by
  classical
  induction w generalizing i with
  | nil => simp [relWordMat, wordMat_nil]
  | cons b w ih =>
    rw [relWordMat, wordMat_cons, wordMat_cons, letterMat_relMat, Matrix.mul_apply,
      Matrix.mul_apply]
    refine Finset.sum_congr rfl fun l _ => ?_
    by_cases hl : Relevant N0 N1 u c l
    · rw [← relWordMat, ih hl]
      simp [relMat, hi, hl]
    · have h0 : letterMat N0 N1 b i l * wordMat N0 N1 w l j = 0 := by
        by_contra hne
        have hpos := Nat.pos_of_ne_zero hne
        have h1 : 0 < letterMat N0 N1 b i l := Nat.pos_of_ne_zero fun h => by simp [h] at hpos
        have h2 : 0 < wordMat N0 N1 w l j := Nat.pos_of_ne_zero fun h => by simp [h] at hpos
        refine hl ⟨reachedFrom_step N0 N1 u hi.1 (v := [b]) ?_,
          reachesTo_step N0 N1 c hj.2 h2⟩
        simpa [wordMat] using h1
      rw [h0]
      simp [relMat, hl]

end Relevance

/-! ## Guarded chains (arithmetic.md, Sections 1 and 2) -/

section Chains

variable (V : ℕ → ℕ) (H : ℕ)

/-- Weak descent on guarded steps from `n ≥ H` prime to 3. -/
def Descends : Prop :=
  ∀ n : ℕ, H ≤ n → ¬ 3 ∣ n → n % 8 ≠ 7 → V (collatzT n) ≤ V n

variable {V H}

theorem Descends.le_two_pow_mul (hV : Descends V H) {y : ℕ} (hy : H ≤ y) (h3 : ¬ 3 ∣ y)
    (e : ℕ) : V y ≤ V (2 ^ e * y) := by
  induction e with
  | zero => simp
  | succ e ih =>
    have h2 : 2 ^ (e + 1) * y = 2 * (2 ^ e * y) := by ring
    have hev : (2 ^ (e + 1) * y) % 2 = 0 := by rw [h2]; omega
    have hT : collatzT (2 ^ (e + 1) * y) = 2 ^ e * y := by
      rw [collatzT_of_even hev, h2]; omega
    have hge : y ≤ 2 ^ (e + 1) * y := Nat.le_mul_of_pos_left y (by positivity)
    have h3' : ¬ 3 ∣ 2 ^ (e + 1) * y := by
      intro hd
      rcases (Nat.Prime.dvd_mul Nat.prime_three).mp hd with h | h
      · exact absurd (Nat.Prime.dvd_of_dvd_pow Nat.prime_three h) (by norm_num)
      · exact h3 h
    have := hV _ (le_trans hy hge) h3' (by rw [h2]; omega)
    rw [hT] at this
    exact le_trans ih this

/-- The selected guarded inverse (arithmetic.md, Section 1): for `y`
prime to 3, `J` from the table on `y mod 9` makes `n = (2^J y - 1)/3`
an integer with `n ≡ 5 (mod 8)` and `3 ∤ n`. -/
theorem selected_inverse {y : ℕ} (h3 : ¬ 3 ∣ y) :
    ∃ J n : ℕ, 3 ≤ J ∧ J ≤ 6 ∧ 3 * n + 1 = 2 ^ J * y ∧ n % 8 = 5 ∧ ¬ 3 ∣ n := by
  have hy : y % 9 = 1 ∨ y % 9 = 2 ∨ y % 9 = 4 ∨ y % 9 = 5 ∨ y % 9 = 7 ∨ y % 9 = 8 := by
    omega
  rcases hy with h | h | h | h | h | h
  · exact ⟨4, (16 * y - 1) / 3, by norm_num, by norm_num, by omega, by omega, by omega⟩
  · exact ⟨3, (8 * y - 1) / 3, by norm_num, by norm_num, by omega, by omega, by omega⟩
  · exact ⟨6, (64 * y - 1) / 3, by norm_num, by norm_num, by omega, by omega, by omega⟩
  · exact ⟨3, (8 * y - 1) / 3, by norm_num, by norm_num, by omega, by omega, by omega⟩
  · exact ⟨4, (16 * y - 1) / 3, by norm_num, by norm_num, by omega, by omega, by omega⟩
  · exact ⟨5, (32 * y - 1) / 3, by norm_num, by norm_num, by omega, by omega, by omega⟩

/-- Weak descent along the selected inverse: the predecessor `n`
carries at least the value of `y`, and its whole chain stays at or
above `y`. -/
theorem Descends.selected_inverse (hV : Descends V H) {y : ℕ} (hy : H ≤ y)
    (h3 : ¬ 3 ∣ y) :
    ∃ J n : ℕ, 3 ≤ J ∧ J ≤ 6 ∧ 3 * n + 1 = 2 ^ J * y ∧ ¬ 3 ∣ n ∧ V y ≤ V n := by
  obtain ⟨J, n, hJ3, hJ6, hn, h8, hn3⟩ := Collatz.L1202.selected_inverse h3
  refine ⟨J, n, hJ3, hJ6, hn, hn3, ?_⟩
  obtain ⟨J', rfl⟩ : ∃ J', J = J' + 1 := ⟨J - 1, by omega⟩
  have hT : collatzT n = 2 ^ J' * y := by
    rw [collatzT_of_odd (by omega), hn, pow_succ]
    rw [show 2 ^ J' * 2 * y = 2 * (2 ^ J' * y) by ring]
    omega
  have h8y : 8 * y ≤ 2 ^ (J' + 1) * y :=
    Nat.mul_le_mul_right y (by
      calc 8 = 2 ^ 3 := by norm_num
        _ ≤ 2 ^ (J' + 1) := Nat.pow_le_pow_right (by norm_num) hJ3)
  have hny : y ≤ n := by omega
  have := hV n (le_trans hy hny) hn3 (by omega)
  rw [hT] at this
  exact le_trans (hV.le_two_pow_mul hy h3 J') this

/-- One `110` block (arithmetic.md, Section 2): `8m - 5 → 12m - 7 →
18m - 10 → 9m - 5` for `3 ∣ m`, each source guarded and prime to 3. -/
theorem Descends.block110 (hV : Descends V H) {m : ℕ} (hm : 1 ≤ m) (h3 : 3 ∣ m)
    (hH : H ≤ 8 * m - 5) : V (9 * m - 5) ≤ V (8 * m - 5) := by
  have e1 : collatzT (8 * m - 5) = 12 * m - 7 := by
    rw [collatzT_of_odd (by omega)]; omega
  have e2 : collatzT (12 * m - 7) = 18 * m - 10 := by
    rw [collatzT_of_odd (by omega)]; omega
  have e3 : collatzT (18 * m - 10) = 9 * m - 5 := by
    rw [collatzT_of_even (by omega)]; omega
  have s1 := hV (8 * m - 5) hH (by omega) (by omega)
  have s2 := hV (12 * m - 7) (by omega) (by omega) (by omega)
  have s3 := hV (18 * m - 10) (by omega) (by omega) (by omega)
  rw [e1] at s1; rw [e2] at s2; rw [e3] at s3
  omega

/-- The guarded `110` chain: `V(9^j z - 5) ≤ V(8^j z - 5)` for
`3 ∣ z` once the start `8^j z - 5` is at least `H`. -/
theorem Descends.chain110 (hV : Descends V H) {z : ℕ} (hz : 1 ≤ z) (h3 : 3 ∣ z) (j : ℕ)
    (hH : H ≤ 8 ^ j * z - 5) : V (9 ^ j * z - 5) ≤ V (8 ^ j * z - 5) := by
  have key : ∀ i, i ≤ j → V (9 ^ i * 8 ^ (j - i) * z - 5) ≤ V (8 ^ j * z - 5) := by
    intro i
    induction i with
    | zero => intro _; simp
    | succ i ih =>
      intro hi
      have hle := ih (by omega)
      set m := 9 ^ i * 8 ^ (j - (i + 1)) * z with hm
      have hm1 : 1 ≤ m := by
        rw [hm]; exact Nat.mul_pos (Nat.mul_pos (by positivity) (by positivity)) hz
      have hm3 : 3 ∣ m := Dvd.dvd.mul_left h3 _
      have hA : 9 ^ i * 8 ^ (j - i) * z = 8 * m := by
        rw [hm, show j - i = (j - (i + 1)) + 1 by omega, pow_succ]; ring
      have hB : 9 ^ (i + 1) * 8 ^ (j - (i + 1)) * z = 9 * m := by
        rw [hm, pow_succ]; ring
      have hmono : 8 ^ j * z ≤ 8 * m := by
        rw [← hA]
        calc 8 ^ j * z = 8 ^ i * 8 ^ (j - i) * z := by
              rw [← pow_add, show i + (j - i) = j by omega]
          _ ≤ 9 ^ i * 8 ^ (j - i) * z := by
              gcongr; norm_num
      rw [hA] at hle
      rw [hB]
      exact le_trans (hV.block110 hm1 hm3 (by omega)) hle
  have := key j le_rfl
  simpa using this

/-- One selected inverse step on binary bands (arithmetic.md Section 1):
for `y = a 2^(e+L') + Θ 2^e + Y` with `Θ < 2^L'`, `Y < 2^e`, the
predecessor is `(a/3) 2^(e+J+L') + ⌊(Θ + 2^L' (a mod 3))/3⌋ 2^(e+J) + Y'`
with `Y' < 2^(e+J)`: dividing by 3 with remainder 1 changes only the low
band. -/
theorem Descends.inverse_band {V : ℕ → ℕ} {H : ℕ} (hV : Descends V H) {a Θ Y e L' : ℕ}
    (hY : Y < 2 ^ e) (hy : H ≤ a * 2 ^ (e + L') + Θ * 2 ^ e + Y)
    (h3 : ¬ 3 ∣ a * 2 ^ (e + L') + Θ * 2 ^ e + Y) :
    ∃ J n Y' : ℕ, 3 ≤ J ∧ J ≤ 6 ∧
      n = a / 3 * 2 ^ (e + J + L') + (Θ + 2 ^ L' * (a % 3)) / 3 * 2 ^ (e + J) + Y' ∧
      Y' < 2 ^ (e + J) ∧ ¬ 3 ∣ n ∧ a * 2 ^ (e + L') + Θ * 2 ^ e + Y ≤ n ∧
      V (a * 2 ^ (e + L') + Θ * 2 ^ e + Y) ≤ V n := by
  set y := a * 2 ^ (e + L') + Θ * 2 ^ e + Y
  obtain ⟨J, n, hJ3, hJ6, hn, hn3, hVn⟩ := hV.selected_inverse hy h3
  set Θ' := (Θ + 2 ^ L' * (a % 3)) / 3
  set σ := (Θ + 2 ^ L' * (a % 3)) % 3
  set X := a / 3 * 2 ^ (e + J + L') + Θ' * 2 ^ (e + J)
  set R := σ * 2 ^ (e + J) + 2 ^ J * Y
  have ha := Nat.div_add_mod a 3
  have hΘs := Nat.div_add_mod (Θ + 2 ^ L' * (a % 3)) 3
  have hsplit : 2 ^ J * y = 3 * X + R := by
    simp only [y, X, R, Θ', σ]
    zify at ha hΘs ⊢
    rw [pow_add, pow_add, pow_add]
    linear_combination (-(2 : ℤ) ^ J * 2 ^ e * 2 ^ L') * ha + (-(2 : ℤ) ^ e * 2 ^ J) * hΘs
  have hσ : σ < 3 := Nat.mod_lt _ (by norm_num)
  have hR : R + 1 ≤ 3 * 2 ^ (e + J) := by
    have h1 : 2 ^ J * Y + 2 ^ J ≤ 2 ^ J * 2 ^ e := by
      rw [← Nat.mul_succ]; exact Nat.mul_le_mul_left _ hY
    have h2 : 1 ≤ 2 ^ J := Nat.one_le_two_pow
    have h3' : σ * 2 ^ (e + J) ≤ 2 * 2 ^ (e + J) := Nat.mul_le_mul_right _ (by omega)
    rw [pow_add] at h3' ⊢
    simp only [R]
    rw [pow_add]
    nlinarith
  have hR1 : 1 ≤ R := by
    by_contra h0
    have : R = 0 := by omega
    rw [this, add_zero] at hsplit
    omega
  refine ⟨J, n, n - X, hJ3, hJ6, by omega, by omega, hn3, ?_, hVn⟩
  have : 8 * y ≤ 2 ^ J * y := Nat.mul_le_mul_right _ (by
    calc 8 = 2 ^ 3 := by norm_num
      _ ≤ 2 ^ J := Nat.pow_le_pow_right (by norm_num) hJ3)
  omega

/-- `t` selected inverse steps on binary bands (proof Section 2): the
high band is divided by `3^t`, the middle band becomes
`⌊(Θ + 2^L' (Y_hi mod 3^t))/3^t⌋` (nested Euclidean division by 3), and
only a low band of length at most `e + 6t` is uncontrolled. -/
theorem Descends.inverse_bands {V : ℕ → ℕ} {H : ℕ} (hV : Descends V H) {Yhi Θ Y e L' : ℕ}
    (hΘ : Θ < 2 ^ L') (hY : Y < 2 ^ e) (hy : H ≤ Yhi * 2 ^ (e + L') + Θ * 2 ^ e + Y)
    (h3 : ¬ 3 ∣ Yhi * 2 ^ (e + L') + Θ * 2 ^ e + Y) (t : ℕ) :
    ∃ p n Y' : ℕ, p ≤ 6 * t ∧
      n = Yhi / 3 ^ t * 2 ^ (e + p + L') +
        (Θ + 2 ^ L' * (Yhi % 3 ^ t)) / 3 ^ t * 2 ^ (e + p) + Y' ∧
      Y' < 2 ^ (e + p) ∧ ¬ 3 ∣ n ∧ Yhi * 2 ^ (e + L') + Θ * 2 ^ e + Y ≤ n ∧
      V (Yhi * 2 ^ (e + L') + Θ * 2 ^ e + Y) ≤ V n := by
  induction t with
  | zero =>
    refine ⟨0, _, Y, le_rfl, ?_, by simpa using hY, h3, le_rfl, le_rfl⟩
    simp [Nat.mod_one]
  | succ t ih =>
    obtain ⟨p, n, Y', hp, hn, hY', hn3, hle, hVle⟩ := ih
    set Θt := (Θ + 2 ^ L' * (Yhi % 3 ^ t)) / 3 ^ t
    have hΘt : Θt < 2 ^ L' := by
      apply Nat.div_lt_of_lt_mul
      have : Yhi % 3 ^ t < 3 ^ t := Nat.mod_lt _ (by positivity)
      have : 2 ^ L' * (Yhi % 3 ^ t) + 2 ^ L' ≤ 2 ^ L' * 3 ^ t := by
        rw [← Nat.mul_succ]; exact Nat.mul_le_mul_left _ this
      rw [mul_comm (3 ^ t)]
      omega
    rw [hn] at hn3 hle
    obtain ⟨J, n', Y'', hJ3, hJ6, hn', hY'', hn'3, hle', hV'⟩ :=
      hV.inverse_band (a := Yhi / 3 ^ t) (e := e + p) (L' := L') (Θ := Θt) hY' (le_trans hy hle) hn3
    refine ⟨p + J, n', Y'', by omega, ?_, by rwa [← add_assoc], hn'3, ?_, ?_⟩
    · rw [hn', Nat.div_div_eq_div_mul, ← pow_succ, add_assoc e p J]
      congr 3
      rw [Nat.mod_pow_succ, pow_succ, ← Nat.div_div_eq_div_mul]
      congr 1
      rw [show Θ + 2 ^ L' * (Yhi % 3 ^ t + 3 ^ t * (Yhi / 3 ^ t % 3)) =
          (Θ + 2 ^ L' * (Yhi % 3 ^ t)) + (2 ^ L' * (Yhi / 3 ^ t % 3)) * 3 ^ t by ring,
        Nat.add_mul_div_right _ _ (by positivity)]
    · exact le_trans hle (by rw [← hn]; exact hn ▸ hle')
    · exact le_trans hVle (by rw [hn]; exact hV')

end Chains

/-! ## First-exit expansion (proof Sections 1 and 7: counting component crossings) -/

section FirstExit

variable (N0 N1 : Matrix (Fin k) (Fin k) ℕ)

/-- The paths of `w` from `i` to `j` that leave the set `C` at the
letter `p`: inside `C` up to `l`, one letter `l → l'` out of `C`, then
anything. -/
def exitTerm (C : Fin k → Prop) [DecidablePred C] (i : Fin k) (w : List Bool) (p : ℕ)
    (j : Fin k) : ℕ :=
  ∑ l, ∑ l', if C l ∧ ¬ C l' then
    wordMat N0 N1 (w.take p) i l * letterMat N0 N1 (w.getD p false) l l' *
      wordMat N0 N1 (w.drop (p + 1)) l' j else 0

theorem wordMat_snoc_apply (w : List Bool) (b : Bool) (i j : Fin k) :
    wordMat N0 N1 (w ++ [b]) i j = ∑ m, wordMat N0 N1 w i m * letterMat N0 N1 b m j := by
  rw [wordMat_append, Matrix.mul_apply]
  simp [wordMat]

theorem exitTerm_snoc (C : Fin k → Prop) [DecidablePred C] (i : Fin k) (w : List Bool)
    (b : Bool) {p : ℕ} (hp : p < w.length) (j : Fin k) :
    exitTerm N0 N1 C i (w ++ [b]) p j =
      ∑ m, exitTerm N0 N1 C i w p m * letterMat N0 N1 b m j := by
  have h1 : (w ++ [b]).take p = w.take p := List.take_append_of_le_length hp.le
  have h2 : (w ++ [b]).getD p false = w.getD p false := by
    simp [List.getD_eq_getElem?_getD, List.getElem?_append_left hp]
  have h3 : (w ++ [b]).drop (p + 1) = w.drop (p + 1) ++ [b] := List.drop_append_of_le_length hp
  simp only [exitTerm, h1, h2, h3, wordMat_snoc_apply, Finset.sum_mul]
  conv_rhs => rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun l _ => ?_
  conv_rhs => rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun l' _ => ?_
  split_ifs
  · rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun m _ => ?_
    ring
  · simp

theorem exitTerm_last (C : Fin k → Prop) [DecidablePred C] (i : Fin k) (w : List Bool)
    (b : Bool) (j : Fin k) (hj : ¬ C j) :
    exitTerm N0 N1 C i (w ++ [b]) w.length j =
      ∑ m, if C m then wordMat N0 N1 w i m * letterMat N0 N1 b m j else 0 := by
  have h1 : (w ++ [b]).take w.length = w := List.take_left' rfl
  have h2 : (w ++ [b]).getD w.length false = b := by simp [List.getD_eq_getElem?_getD]
  have h3 : (w ++ [b]).drop (w.length + 1) = [] := by simp
  simp only [exitTerm, h1, h2, h3, wordMat_nil]
  refine Finset.sum_congr rfl fun m _ => ?_
  rw [Finset.sum_eq_single j]
  · by_cases hm : C m <;> simp [hm, hj]
  · intro l' _ hl'
    split_ifs <;> simp [Matrix.one_apply_ne hl']
  · simp

/-- The first-exit inequality: a path from `i ∈ C` to `j ∉ C` leaves
`C` at a first letter `p`; for `j ∈ C` the entry is kept as it is. -/
theorem wordMat_le_exit (C : Fin k → Prop) [DecidablePred C] {i : Fin k} (hi : C i)
    (w : List Bool) (j : Fin k) :
    wordMat N0 N1 w i j ≤
      (if C j then wordMat N0 N1 w i j else 0) +
        ∑ p ∈ Finset.range w.length, exitTerm N0 N1 C i w p j := by
  induction w using List.reverseRecOn generalizing j with
  | nil =>
    by_cases hij : i = j
    · subst hij; simp [hi]
    · simp [wordMat_nil, Matrix.one_apply_ne hij]
  | append_singleton w b ih =>
    by_cases hj : C j
    · simp only [hj, ite_true]
      exact Nat.le_add_right _ _
    · simp only [hj, ite_false, zero_add]
      rw [List.length_append, List.length_singleton, Finset.sum_range_succ,
        exitTerm_last N0 N1 C i w b j hj, wordMat_snoc_apply]
      rw [Finset.sum_congr rfl (fun p hp => exitTerm_snoc N0 N1 C i w b
        (Finset.mem_range.mp hp) j)]
      rw [Finset.sum_comm]
      rw [← Finset.sum_add_distrib]
      refine Finset.sum_le_sum fun m _ => ?_
      by_cases hm : C m
      · simp only [hm, ite_true]
        exact Nat.le_add_left _ _
      · simp only [hm, ite_false, add_zero]
        rw [← Finset.sum_mul]
        have := ih m
        simp only [hm, ite_false, zero_add] at this
        exact Nat.mul_le_mul_right _ this

end FirstExit

/-! ## Polynomial growth from 0/1 component products -/

section Growth

variable (N0 N1 : Matrix (Fin k) (Fin k) ℕ) (u c : Fin k → ℕ)

/-- `l` is reachable from `i` by some word. -/
def Reach (i l : Fin k) : Prop :=
  ∃ v : List Bool, 0 < wordMat N0 N1 v i l

theorem reach_refl (i : Fin k) : Reach N0 N1 i i :=
  ⟨[], by simp [wordMat_nil]⟩

theorem wordMat_append_pos {v w : List Bool} {i l j : Fin k} (h1 : 0 < wordMat N0 N1 v i l)
    (h2 : 0 < wordMat N0 N1 w l j) : 0 < wordMat N0 N1 (v ++ w) i j := by
  rw [wordMat_append, Matrix.mul_apply]
  exact lt_of_lt_of_le (Nat.mul_pos h1 h2)
    (Finset.single_le_sum (f := fun m => wordMat N0 N1 v i m * wordMat N0 N1 w m j)
      (fun _ _ => Nat.zero_le _) (Finset.mem_univ l))

theorem reach_trans {i l j : Fin k} (h1 : Reach N0 N1 i l) (h2 : Reach N0 N1 l j) :
    Reach N0 N1 i j := by
  obtain ⟨v, hv⟩ := h1
  obtain ⟨w, hw⟩ := h2
  exact ⟨v ++ w, wordMat_append_pos N0 N1 hv hw⟩

/-- The component of `i`: indices mutually reachable with `i`. -/
def InComp (i l : Fin k) : Prop :=
  Reach N0 N1 i l ∧ Reach N0 N1 l i

/-- The number of relevant indices reachable from `i`. -/
noncomputable def height (i : Fin k) : ℕ := by
  classical
  exact (Finset.univ.filter fun l => Relevant N0 N1 u c l ∧ Reach N0 N1 i l).card

theorem height_lt {i l : Fin k} (hi : Relevant N0 N1 u c i) (hil : Reach N0 N1 i l)
    (hli : ¬ Reach N0 N1 l i) : height N0 N1 u c l < height N0 N1 u c i := by
  classical
  unfold height
  apply Finset.card_lt_card
  refine ⟨fun x hx => ?_, fun hsub => ?_⟩
  · simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hx ⊢
    exact ⟨hx.1, reach_trans N0 N1 hil hx.2⟩
  · have : i ∈ Finset.univ.filter fun x => Relevant N0 N1 u c x ∧ Reach N0 N1 l x :=
      hsub (by simp [hi, reach_refl])
    simp only [Finset.mem_filter, Finset.mem_univ, true_and] at this
    exact hli this.2

theorem height_le (i : Fin k) : height N0 N1 u c i ≤ k := by
  classical
  unfold height
  exact le_trans (Finset.card_filter_le _ _) (by simp)

theorem relevant_of_reach {i l : Fin k} (hi : Relevant N0 N1 u c i) (hj : Relevant N0 N1 u c l)
    {m : Fin k} (h1 : Reach N0 N1 i m) (h2 : Reach N0 N1 m l) : Relevant N0 N1 u c m := by
  obtain ⟨v, hv⟩ := h1
  obtain ⟨w, hw⟩ := h2
  exact ⟨reachedFrom_step N0 N1 u hi.1 hv, reachesTo_step N0 N1 c hj.2 hw⟩

theorem inComp_le_one (h01 : zeroOneEntries N0 N1 u c) {i : Fin k} (hi : Relevant N0 N1 u c i)
    (x : List Bool) {l : Fin k} (hl : InComp N0 N1 i l) : wordMat N0 N1 x i l ≤ 1 := by
  have hlr : Relevant N0 N1 u c l := relevant_of_reach N0 N1 u c hi hi hl.1 hl.2
  have hsc : SameComp N0 N1 u c i l := by
    obtain ⟨v, hv⟩ := hl.1
    obtain ⟨v', hv'⟩ := hl.2
    refine ⟨hi, hlr, ⟨v, ?_⟩, ⟨v', ?_⟩⟩
    · rw [relWordMat_eq N0 N1 u c hi hlr]; exact hv
    · rw [relWordMat_eq N0 N1 u c hlr hi]; exact hv'
  rw [← relWordMat_eq N0 N1 u c hi hlr]
  rcases h01 i l hsc x with h | h <;> omega

/-- An upper bound on every letter entry. -/
def entryBound : ℕ :=
  ∑ a, ∑ b, (N0 a b + N1 a b)

theorem letterMat_le_entryBound (b : Bool) (a a' : Fin k) :
    letterMat N0 N1 b a a' ≤ entryBound N0 N1 := by
  unfold entryBound
  have h1 : letterMat N0 N1 b a a' ≤ N0 a a' + N1 a a' := by
    cases b <;> simp [letterMat]
  refine le_trans h1 (le_trans ?_ (Finset.single_le_sum (f := fun a => ∑ b, (N0 a b + N1 a b))
    (fun _ _ => Nat.zero_le _) (Finset.mem_univ a)))
  exact Finset.single_le_sum (f := fun b => N0 a b + N1 a b) (fun _ _ => Nat.zero_le _)
    (Finset.mem_univ a')

/-- The level constants `B_0 = 0`, `B_(m+1) = 1 + k^2 β B_m`. -/
def levelConst : ℕ → ℕ
  | 0 => 0
  | m + 1 => 1 + k * k * entryBound N0 N1 * levelConst m

theorem level_bound (h01 : zeroOneEntries N0 N1 u c) (m : ℕ) :
    ∀ i : Fin k, Relevant N0 N1 u c i → height N0 N1 u c i ≤ m →
      ∀ j : Fin k, Relevant N0 N1 u c j → ∀ w : List Bool,
        wordMat N0 N1 w i j ≤ levelConst N0 N1 m * (w.length + 1) ^ m := by
  classical
  induction m with
  | zero =>
    intro i hi hh
    exfalso
    have : 0 < height N0 N1 u c i := by
      unfold height
      exact Finset.card_pos.mpr ⟨i, by simp [hi, reach_refl]⟩
    omega
  | succ m ih =>
    intro i hi hh j hj w
    set β := entryBound N0 N1
    set n := w.length
    have hex := wordMat_le_exit N0 N1 (InComp N0 N1 i) ⟨reach_refl N0 N1 i, reach_refl N0 N1 i⟩
      w j
    have hterm : ∀ p ∈ Finset.range n, exitTerm N0 N1 (InComp N0 N1 i) i w p j ≤
        k * k * (β * (levelConst N0 N1 m * (n + 1) ^ m)) := by
      intro p hp
      have hp' : p < n := Finset.mem_range.mp hp
      unfold exitTerm
      have hk : ∑ _l : Fin k, ∑ _l' : Fin k, β * (levelConst N0 N1 m * (n + 1) ^ m) =
          k * k * (β * (levelConst N0 N1 m * (n + 1) ^ m)) := by
        simp [Finset.sum_const, Finset.card_univ, Fintype.card_fin]; ring
      rw [← hk]
      refine Finset.sum_le_sum fun l _ => Finset.sum_le_sum fun l' _ => ?_
      split_ifs with hll
      · set A := wordMat N0 N1 (w.take p) i l
        set L := letterMat N0 N1 (w.getD p false) l l'
        set D := wordMat N0 N1 (w.drop (p + 1)) l' j
        by_cases hz : A * L * D = 0
        · rw [hz]; exact Nat.zero_le _
        have hA : 0 < A := Nat.pos_of_ne_zero fun h => hz (by rw [h]; simp)
        have hL : 0 < L := Nat.pos_of_ne_zero fun h => hz (by rw [h]; simp)
        have hD : 0 < D := Nat.pos_of_ne_zero fun h => hz (by rw [h]; simp)
        have hA1 : A ≤ 1 := inComp_le_one N0 N1 u c h01 hi _ hll.1
        have hL1 : L ≤ β := letterMat_le_entryBound N0 N1 _ _ _
        have hreach : Reach N0 N1 i l' :=
          reach_trans N0 N1 hll.1.1 ⟨[w.getD p false], by
            rw [wordMat_cons, wordMat_nil, Matrix.mul_one]; exact hL⟩
        have hnot : ¬ Reach N0 N1 l' i := fun h => hll.2 ⟨hreach, h⟩
        have hl'r : Relevant N0 N1 u c l' :=
          relevant_of_reach N0 N1 u c hi hj hreach ⟨_, hD⟩
        have hlt := height_lt N0 N1 u c hi hreach hnot
        have hD1 := ih l' hl'r (by omega) j hj (w.drop (p + 1))
        have hlen : (w.drop (p + 1)).length + 1 ≤ n + 1 := by
          rw [List.length_drop]; omega
        have hD2 : D ≤ levelConst N0 N1 m * (n + 1) ^ m :=
          le_trans hD1 (Nat.mul_le_mul_left _ (Nat.pow_le_pow_left hlen m))
        calc A * L * D ≤ 1 * β * (levelConst N0 N1 m * (n + 1) ^ m) := by gcongr
          _ = β * (levelConst N0 N1 m * (n + 1) ^ m) := by ring
      · exact Nat.zero_le _
    have hsum := Finset.sum_le_sum hterm
    rw [Finset.sum_const, Finset.card_range, smul_eq_mul] at hsum
    have hC1 : (if InComp N0 N1 i j then wordMat N0 N1 w i j else 0) ≤ 1 := by
      split_ifs with hij
      · exact inComp_le_one N0 N1 u c h01 hi w hij
      · omega
    calc wordMat N0 N1 w i j ≤ 1 + n * (k * k * (β * (levelConst N0 N1 m * (n + 1) ^ m))) :=
          le_trans hex (Nat.add_le_add hC1 hsum)
      _ ≤ levelConst N0 N1 (m + 1) * (n + 1) ^ (m + 1) := by
          rw [levelConst]
          have h1 : 1 ≤ (n + 1) ^ (m + 1) := Nat.one_le_pow _ _ (by omega)
          have h2 : n * (n + 1) ^ m ≤ (n + 1) ^ (m + 1) := by
            rw [pow_succ]; nlinarith [Nat.zero_le ((n + 1) ^ m)]
          calc 1 + n * (k * k * (β * (levelConst N0 N1 m * (n + 1) ^ m)))
              = 1 + k * k * β * levelConst N0 N1 m * (n * (n + 1) ^ m) := by ring
            _ ≤ (n + 1) ^ (m + 1) + k * k * β * levelConst N0 N1 m * (n + 1) ^ (m + 1) := by
                gcongr
            _ = (1 + k * k * β * levelConst N0 N1 m) * (n + 1) ^ (m + 1) := by ring

/-- The weighted level constants `B_0 = 0`, `B_(m+1) = C1 + k^2 β C1 B_m`. -/
noncomputable def levelConstR (C1 : ℝ) : ℕ → ℝ
  | 0 => 0
  | m + 1 => C1 + k * k * entryBound N0 N1 * C1 * levelConstR C1 m

theorem levelConstR_nonneg {C1 : ℝ} (hC1 : 0 ≤ C1) (m : ℕ) : 0 ≤ levelConstR N0 N1 C1 m := by
  induction m with
  | zero => simp [levelConstR]
  | succ m ih => rw [levelConstR]; positivity

/-- Counting component crossings with a growth rate: if every product
inside a component is at most `C1 G^|x|`, every product between
relevant indices is at most `B (|w|+1)^k G^|w|` (proof Sections 3 and 7). -/
theorem weighted_level_bound {G C1 : ℝ} (hG : 1 ≤ G) (hC1 : 0 ≤ C1)
    (hcomp : ∀ i l : Fin k, Relevant N0 N1 u c i → InComp N0 N1 i l → ∀ x : List Bool,
      (wordMat N0 N1 x i l : ℝ) ≤ C1 * G ^ x.length) (m : ℕ) :
    ∀ i : Fin k, Relevant N0 N1 u c i → height N0 N1 u c i ≤ m →
      ∀ j : Fin k, Relevant N0 N1 u c j → ∀ w : List Bool,
        (wordMat N0 N1 w i j : ℝ) ≤
          levelConstR N0 N1 C1 m * ((w.length : ℝ) + 1) ^ m * G ^ w.length := by
  classical
  induction m with
  | zero =>
    intro i hi hh
    exfalso
    have : 0 < height N0 N1 u c i := by
      unfold height
      exact Finset.card_pos.mpr ⟨i, by simp [hi, reach_refl]⟩
    omega
  | succ m ih =>
    intro i hi hh j hj w
    set β := entryBound N0 N1
    set n := w.length
    set Bm := levelConstR N0 N1 C1 m
    have hBm : 0 ≤ Bm := levelConstR_nonneg N0 N1 hC1 m
    have hG0 : 0 < G := by linarith
    have hex := wordMat_le_exit N0 N1 (InComp N0 N1 i) ⟨reach_refl N0 N1 i, reach_refl N0 N1 i⟩
      w j
    have hexR : (wordMat N0 N1 w i j : ℝ) ≤
        ((if InComp N0 N1 i j then wordMat N0 N1 w i j else 0 : ℕ) : ℝ) +
          ∑ p ∈ Finset.range n, (exitTerm N0 N1 (InComp N0 N1 i) i w p j : ℝ) := by
      exact_mod_cast hex
    have hfirst : ((if InComp N0 N1 i j then wordMat N0 N1 w i j else 0 : ℕ) : ℝ) ≤
        C1 * G ^ n := by
      split_ifs with hij
      · exact hcomp i j hi hij w
      · simp only [Nat.cast_zero]; positivity
    have hterm : ∀ p ∈ Finset.range n, (exitTerm N0 N1 (InComp N0 N1 i) i w p j : ℝ) ≤
        k * k * (C1 * β * (Bm * ((n : ℝ) + 1) ^ m * G ^ n)) := by
      intro p hp
      have hp' : p < n := Finset.mem_range.mp hp
      unfold exitTerm
      push_cast
      have hk : ∑ _l : Fin k, ∑ _l' : Fin k, C1 * β * (Bm * ((n : ℝ) + 1) ^ m * G ^ n) =
          k * k * (C1 * β * (Bm * ((n : ℝ) + 1) ^ m * G ^ n)) := by
        simp [Finset.sum_const, Finset.card_univ, Fintype.card_fin]; ring
      rw [← hk]
      refine Finset.sum_le_sum fun l _ => Finset.sum_le_sum fun l' _ => ?_
      split_ifs with hll
      · set A := wordMat N0 N1 (w.take p) i l
        set L := letterMat N0 N1 (w.getD p false) l l'
        set D := wordMat N0 N1 (w.drop (p + 1)) l' j
        by_cases hz : A * L * D = 0
        · have : ((A : ℝ) * L * D) = 0 := by exact_mod_cast hz
          rw [this]; positivity
        have hL : 0 < L := Nat.pos_of_ne_zero fun h => hz (by rw [h]; simp)
        have hD : 0 < D := Nat.pos_of_ne_zero fun h => hz (by rw [h]; simp)
        have hA1 : (A : ℝ) ≤ C1 * G ^ p := by
          have := hcomp i l hi hll.1 (w.take p)
          rwa [List.length_take, min_eq_left hp'.le] at this
        have hL1 : (L : ℝ) ≤ β := by exact_mod_cast letterMat_le_entryBound N0 N1 _ _ _
        have hreach : Reach N0 N1 i l' :=
          reach_trans N0 N1 hll.1.1 ⟨[w.getD p false], by
            rw [wordMat_cons, wordMat_nil, Matrix.mul_one]; exact hL⟩
        have hnot : ¬ Reach N0 N1 l' i := fun h => hll.2 ⟨hreach, h⟩
        have hl'r : Relevant N0 N1 u c l' :=
          relevant_of_reach N0 N1 u c hi hj hreach ⟨_, hD⟩
        have hlt := height_lt N0 N1 u c hi hreach hnot
        have hD1 := ih l' hl'r (by omega) j hj (w.drop (p + 1))
        rw [List.length_drop] at hD1
        have hlen : ((n - (p + 1) : ℕ) : ℝ) + 1 ≤ (n : ℝ) + 1 := by
          have : ((n - (p + 1) : ℕ) : ℝ) ≤ n := by exact_mod_cast Nat.sub_le n (p + 1)
          linarith
        have hD2 : (D : ℝ) ≤ Bm * ((n : ℝ) + 1) ^ m * G ^ (n - (p + 1)) := by
          refine le_trans hD1 ?_
          gcongr
        have hGsplit : G ^ p * G ^ (n - (p + 1)) ≤ G ^ n := by
          rw [← pow_add]
          exact pow_le_pow_right₀ hG (by omega)
        calc (A : ℝ) * L * D ≤ (C1 * G ^ p) * β * (Bm * ((n : ℝ) + 1) ^ m * G ^ (n - (p + 1))) := by
              gcongr
          _ = C1 * β * (Bm * ((n : ℝ) + 1) ^ m * (G ^ p * G ^ (n - (p + 1)))) := by ring
          _ ≤ C1 * β * (Bm * ((n : ℝ) + 1) ^ m * G ^ n) := by gcongr
      · positivity
    have hsum := Finset.sum_le_sum hterm
    rw [Finset.sum_const, Finset.card_range, nsmul_eq_mul] at hsum
    have hn1 : (1 : ℝ) ≤ ((n : ℝ) + 1) ^ (m + 1) := one_le_pow₀ (by linarith [n.cast_nonneg (α := ℝ)])
    have hn2 : (n : ℝ) * ((n : ℝ) + 1) ^ m ≤ ((n : ℝ) + 1) ^ (m + 1) := by
      rw [pow_succ]
      have : (0 : ℝ) ≤ ((n : ℝ) + 1) ^ m := by positivity
      nlinarith
    have hGn : 0 < G ^ n := by positivity
    calc (wordMat N0 N1 w i j : ℝ)
        ≤ C1 * G ^ n + n * (k * k * (C1 * β * (Bm * ((n : ℝ) + 1) ^ m * G ^ n))) :=
          le_trans hexR (add_le_add hfirst hsum)
      _ = (C1 + k * k * β * C1 * Bm * ((n : ℝ) * ((n : ℝ) + 1) ^ m)) * G ^ n := by ring
      _ ≤ (C1 * ((n : ℝ) + 1) ^ (m + 1) + k * k * β * C1 * Bm * ((n : ℝ) + 1) ^ (m + 1)) *
            G ^ n := by
          gcongr
          · nlinarith
      _ = levelConstR N0 N1 C1 (m + 1) * ((n : ℝ) + 1) ^ (m + 1) * G ^ n := by
          rw [levelConstR]; ring

/-- `G` dominates every relevant diagonal entry: `(N_x)_zz ≤ G^|x|`. -/
def IsDiagRate (G : ℝ) : Prop :=
  1 ≤ G ∧ ∀ (z : Fin k) (x : List Bool), Relevant N0 N1 u c z →
    (wordMat N0 N1 x z z : ℝ) ≤ G ^ x.length

/-- The return-word bound of proof Section 1: inside a component every
product is at most `G^R G^|x|`, `R` the longest chosen return word. -/
theorem inComp_le_rate {G : ℝ} (hG : IsDiagRate N0 N1 u c G) :
    ∃ C1 : ℝ, 0 ≤ C1 ∧ ∀ i l : Fin k, Relevant N0 N1 u c i → InComp N0 N1 i l →
      ∀ x : List Bool, (wordMat N0 N1 x i l : ℝ) ≤ C1 * G ^ x.length := by
  classical
  set R := Finset.univ.sup fun p : Fin k × Fin k =>
    if h : Reach N0 N1 p.2 p.1 then (Classical.choose h).length else 0
  have hG0 : 0 < G := by linarith [hG.1]
  refine ⟨G ^ R, by positivity, fun i l hi hil x => ?_⟩
  have hli : Reach N0 N1 l i := hil.2
  set v := Classical.choose hli
  have hv : 0 < wordMat N0 N1 v l i := Classical.choose_spec hli
  have hvR : v.length ≤ R := by
    have := Finset.le_sup (f := fun p : Fin k × Fin k =>
      if h : Reach N0 N1 p.2 p.1 then (Classical.choose h).length else 0)
      (Finset.mem_univ (i, l))
    simpa [hli] using this
  have h1 : wordMat N0 N1 x i l ≤ wordMat N0 N1 (x ++ v) i i := by
    rw [wordMat_append, Matrix.mul_apply]
    calc wordMat N0 N1 x i l ≤ wordMat N0 N1 x i l * wordMat N0 N1 v l i :=
          Nat.le_mul_of_pos_right _ hv
      _ ≤ _ := Finset.single_le_sum (f := fun m => wordMat N0 N1 x i m * wordMat N0 N1 v m i)
          (fun _ _ => Nat.zero_le _) (Finset.mem_univ l)
  have h2 := hG.2 i (x ++ v) hi
  rw [List.length_append, pow_add] at h2
  have h3 : G ^ v.length ≤ G ^ R := pow_le_pow_right₀ hG.1 hvR
  calc (wordMat N0 N1 x i l : ℝ) ≤ wordMat N0 N1 (x ++ v) i i := by exact_mod_cast h1
    _ ≤ G ^ x.length * G ^ v.length := h2
    _ ≤ G ^ x.length * G ^ R := by gcongr
    _ = G ^ R * G ^ x.length := by ring

/-- The polynomial-times-`G^l` upper bound on `V` (proof Section 7). -/
theorem value_le_rate {G : ℝ} (hG : IsDiagRate N0 N1 u c G) :
    ∃ C : ℝ, ∀ n : ℕ, 1 ≤ n →
      (value N0 N1 u c n : ℝ) ≤ C * ((Nat.log 2 n : ℝ) + 1) ^ k * G ^ (Nat.log 2 n) := by
  classical
  obtain ⟨C1, hC1, hcomp⟩ := inComp_le_rate N0 N1 u c hG
  refine ⟨(∑ i, (u i : ℝ)) * (∑ j, (c j : ℝ)) * levelConstR N0 N1 C1 k, fun n hn => ?_⟩
  set w := digitsBelowLead n
  have hlen : w.length = Nat.log 2 n := length_digitsBelowLead hn
  set Bnd : ℝ := levelConstR N0 N1 C1 k * ((Nat.log 2 n : ℝ) + 1) ^ k * G ^ (Nat.log 2 n)
  have hb : ∀ i j, (u i : ℝ) * wordMat N0 N1 w i j * c j ≤ (u i : ℝ) * Bnd * c j := by
    intro i j
    by_cases hz : u i * wordMat N0 N1 w i j * c j = 0
    · have : (u i : ℝ) * wordMat N0 N1 w i j * c j = 0 := by exact_mod_cast hz
      rw [this]
      have : 0 ≤ Bnd := by
        have := levelConstR_nonneg N0 N1 hC1 k
        have : (0 : ℝ) ≤ G := by linarith [hG.1]
        positivity
      positivity
    have hu : 0 < u i := Nat.pos_of_ne_zero fun h => hz (by rw [h]; simp)
    have hN : 0 < wordMat N0 N1 w i j := Nat.pos_of_ne_zero fun h => hz (by rw [h]; simp)
    have hc : 0 < c j := Nat.pos_of_ne_zero fun h => hz (by rw [h]; simp)
    have hiF : ReachedFrom N0 N1 u i := ⟨[], by simpa [wordMat_nil] using hu⟩
    have hjT : ReachesTo N0 N1 c j := ⟨[], by simpa [wordMat_nil] using hc⟩
    have hi : Relevant N0 N1 u c i := ⟨hiF, reachesTo_step N0 N1 c hjT hN⟩
    have hj : Relevant N0 N1 u c j := ⟨reachedFrom_step N0 N1 u hiF hN, hjT⟩
    have := weighted_level_bound N0 N1 u c hG.1 hC1 hcomp k i hi (height_le N0 N1 u c i) j hj w
    rw [hlen] at this
    gcongr
  calc (value N0 N1 u c n : ℝ) = ∑ i, ∑ j, (u i : ℝ) * wordMat N0 N1 w i j * c j := by
        simp only [value, dotProduct, Matrix.mulVec, Finset.mul_sum]
        push_cast
        refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
        ring
    _ ≤ ∑ i, ∑ j, (u i : ℝ) * Bnd * c j :=
        Finset.sum_le_sum fun i _ => Finset.sum_le_sum fun j _ => hb i j
    _ = (∑ i, (u i : ℝ)) * (∑ j, (c j : ℝ)) * levelConstR N0 N1 C1 k *
          ((Nat.log 2 n : ℝ) + 1) ^ k * G ^ (Nat.log 2 n) := by
        rw [Finset.sum_mul_sum]
        simp only [Finset.sum_mul]
        refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
        ring

theorem wordMat_le_pow (x : List Bool) (i j : Fin k) :
    wordMat N0 N1 x i j ≤ (k * entryBound N0 N1 + 1) ^ x.length := by
  induction x generalizing i with
  | nil =>
    by_cases hij : i = j
    · subst hij; simp [wordMat_nil]
    · simp [wordMat_nil, Matrix.one_apply_ne hij]
  | cons b x ih =>
    rw [wordMat_cons, Matrix.mul_apply, List.length_cons, pow_succ]
    calc ∑ l, letterMat N0 N1 b i l * wordMat N0 N1 x l j
        ≤ ∑ _l : Fin k, entryBound N0 N1 * (k * entryBound N0 N1 + 1) ^ x.length :=
          Finset.sum_le_sum fun l _ =>
            Nat.mul_le_mul (letterMat_le_entryBound N0 N1 b i l) (ih l)
      _ = k * entryBound N0 N1 * (k * entryBound N0 N1 + 1) ^ x.length := by
          simp [Finset.sum_const, Finset.card_univ, Fintype.card_fin]; ring
      _ ≤ (k * entryBound N0 N1 + 1) ^ x.length * (k * entryBound N0 N1 + 1) := by
          rw [mul_comm]; exact Nat.mul_le_mul_left _ (Nat.le_succ _)

/-- The diagonal growth rate `G = max(1, sup_(z,x) ((N_x)_zz)^(1/|x|))`,
as the least `G ≥ 1` dominating every relevant diagonal entry. -/
noncomputable def diagRate : ℝ :=
  sInf {G : ℝ | IsDiagRate N0 N1 u c G}

theorem isDiagRate_diagRate : IsDiagRate N0 N1 u c (diagRate N0 N1 u c) := by
  have hne : (k * entryBound N0 N1 + 1 : ℝ) ∈ {G : ℝ | IsDiagRate N0 N1 u c G} := by
    refine ⟨by have : (0 : ℝ) ≤ k * entryBound N0 N1 := by positivity
               linarith, fun z x _ => ?_⟩
    exact_mod_cast wordMat_le_pow N0 N1 x z z
  have hbdd : BddBelow {G : ℝ | IsDiagRate N0 N1 u c G} := ⟨1, fun G hG => hG.1⟩
  have hclosed : IsClosed {G : ℝ | IsDiagRate N0 N1 u c G} := by
    have : {G : ℝ | IsDiagRate N0 N1 u c G} =
        Set.Ici 1 ∩ ⋂ (z : Fin k) (x : List Bool) (_ : Relevant N0 N1 u c z),
          {G : ℝ | (wordMat N0 N1 x z z : ℝ) ≤ G ^ x.length} := by
      ext G
      simp [IsDiagRate]
    rw [this]
    refine isClosed_Ici.inter (isClosed_iInter fun z => isClosed_iInter fun x =>
      isClosed_iInter fun _ => ?_)
    exact isClosed_le continuous_const (continuous_pow _)
  exact hclosed.csInf_mem ⟨_, hne⟩ hbdd

theorem one_lt_diagRate {z : Fin k} (hz : Relevant N0 N1 u c z) {x : List Bool}
    (hx : 2 ≤ wordMat N0 N1 x z z) : 1 < diagRate N0 N1 u c := by
  have h := (isDiagRate_diagRate N0 N1 u c).2 z x hz
  have h1 := (isDiagRate_diagRate N0 N1 u c).1
  by_contra hle
  have hG : diagRate N0 N1 u c = 1 := le_antisymm (not_lt.mp hle) h1
  rw [hG, one_pow] at h
  have : (2 : ℝ) ≤ wordMat N0 N1 x z z := by exact_mod_cast hx
  linarith

/-- "Consequently V(n) <= C(floor(log_2 n)+1)^d": the 0/1 component
products give polynomial growth by counting component crossings. -/
theorem polynomialGrowth_of_zeroOne (h01 : zeroOneEntries N0 N1 u c) :
    polynomialGrowth N0 N1 u c := by
  classical
  refine ⟨(∑ i, u i) * (∑ j, c j) * levelConst N0 N1 k, k, fun n hn => ?_⟩
  set w := digitsBelowLead n
  have hlen : w.length = Nat.log 2 n := length_digitsBelowLead hn
  have hb : ∀ i j, u i * wordMat N0 N1 w i j * c j ≤
      u i * (levelConst N0 N1 k * (Nat.log 2 n + 1) ^ k) * c j := by
    intro i j
    by_cases hz : u i * wordMat N0 N1 w i j * c j = 0
    · rw [hz]; exact Nat.zero_le _
    have hu : 0 < u i := Nat.pos_of_ne_zero fun h => hz (by rw [h]; simp)
    have hN : 0 < wordMat N0 N1 w i j := Nat.pos_of_ne_zero fun h => hz (by rw [h]; simp)
    have hc : 0 < c j := Nat.pos_of_ne_zero fun h => hz (by rw [h]; simp)
    have hiF : ReachedFrom N0 N1 u i := ⟨[], by simpa [wordMat_nil] using hu⟩
    have hjT : ReachesTo N0 N1 c j := ⟨[], by simpa [wordMat_nil] using hc⟩
    have hi : Relevant N0 N1 u c i := ⟨hiF, reachesTo_step N0 N1 c hjT hN⟩
    have hj : Relevant N0 N1 u c j := ⟨reachedFrom_step N0 N1 u hiF hN, hjT⟩
    have := level_bound N0 N1 u c h01 k i hi (height_le N0 N1 u c i) j hj w
    rw [hlen] at this
    gcongr
  calc value N0 N1 u c n = ∑ i, ∑ j, u i * wordMat N0 N1 w i j * c j := by
        simp only [value, dotProduct, Matrix.mulVec, Finset.mul_sum]
        refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
        ring
    _ ≤ ∑ i, ∑ j, u i * (levelConst N0 N1 k * (Nat.log 2 n + 1) ^ k) * c j :=
        Finset.sum_le_sum fun i _ => Finset.sum_le_sum fun j _ => hb i j
    _ = (∑ i, u i) * (∑ j, c j) * levelConst N0 N1 k * (Nat.log 2 n + 1) ^ k := by
        rw [Finset.sum_mul_sum]
        simp only [Finset.sum_mul]
        refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
        ring

end Growth

/-! ## Powers of 2 modulo powers of 3 (proof Section 2, arithmetic.md Section 3) -/

section ThreeAdic

theorem padicValNat_four_pow_sub_one {s : ℕ} (hs : s ≠ 0) :
    padicValNat 3 (4 ^ s - 1) = 1 + padicValNat 3 s := by
  have : Fact (Nat.Prime 3) := ⟨Nat.prime_three⟩
  have h := padicValNat.pow_sub_pow (p := 3) (x := 4) (y := 1) (by decide) (by norm_num)
    (by norm_num) (by norm_num) hs
  rw [one_pow] at h
  rw [h]
  norm_num

/-- `v_3(4^s - 1) = 1 + v_3(s)`: `3^(t+1)` divides `4^s - 1` exactly when
`3^t` divides `s`. -/
theorem three_pow_dvd_four_pow_sub_one_iff {s : ℕ} (hs : s ≠ 0) (t : ℕ) :
    3 ^ (t + 1) ∣ 4 ^ s - 1 ↔ 3 ^ t ∣ s := by
  have : Fact (Nat.Prime 3) := ⟨Nat.prime_three⟩
  have h4 : 4 ^ s - 1 ≠ 0 := by
    have : 1 < 4 ^ s := Nat.one_lt_pow hs (by norm_num)
    omega
  rw [padicValNat_dvd_iff_le h4, padicValNat_dvd_iff_le hs, padicValNat_four_pow_sub_one hs]
  omega

theorem two_pow_mod_three (d : ℕ) : 2 ^ d % 3 = if d % 2 = 0 then 1 else 2 := by
  induction d with
  | zero => simp
  | succ d ih =>
    rw [pow_succ, Nat.mul_mod, ih]
    split_ifs <;> omega

/-- The powers `2^e`, `e < 2·3^t`, are distinct modulo `3^(t+1)`. -/
theorem two_pow_injective_mod {t a b : ℕ} (hab : a < b) (hb : b < 2 * 3 ^ t) :
    ¬ 3 ^ (t + 1) ∣ 2 ^ b - 2 ^ a := by
  intro hd
  have hsplit : 2 ^ b - 2 ^ a = 2 ^ a * (2 ^ (b - a) - 1) := by
    rw [Nat.mul_sub, mul_one, ← pow_add, show a + (b - a) = b by omega]
  rw [hsplit] at hd
  have hcop : Nat.Coprime (3 ^ (t + 1)) (2 ^ a) :=
    Nat.Coprime.pow _ _ (by norm_num)
  have hd' : 3 ^ (t + 1) ∣ 2 ^ (b - a) - 1 := hcop.dvd_of_dvd_mul_left hd
  have h3 : 3 ∣ 2 ^ (b - a) - 1 := dvd_trans (dvd_pow_self 3 (by omega)) hd'
  have hpos : 1 ≤ 2 ^ (b - a) := Nat.one_le_two_pow
  have hmod := two_pow_mod_three (b - a)
  have heven : (b - a) % 2 = 0 := by
    by_contra hne
    simp only [hne, ite_false] at hmod
    omega
  obtain ⟨s, hs⟩ : ∃ s, b - a = 2 * s := ⟨(b - a) / 2, by omega⟩
  have hs0 : s ≠ 0 := by omega
  rw [hs, pow_mul, show (2 : ℕ) ^ 2 = 4 by norm_num] at hd'
  have := (three_pow_dvd_four_pow_sub_one_iff hs0 t).mp hd'
  have := Nat.le_of_dvd (Nat.pos_of_ne_zero hs0) this
  omega

/-- 2 is a primitive root modulo `3^(t+1)`: every residue prime to 3 is
`2^e` for some `e < 2·3^t`. -/
theorem exists_two_pow_eq_mod {t : ℕ} (x : ℕ) (hx : ¬ 3 ∣ x) :
    ∃ e < 2 * 3 ^ t, 2 ^ e % 3 ^ (t + 1) = x % 3 ^ (t + 1) := by
  classical
  set n := 3 ^ (t + 1) with hn_def
  have hn : 0 < n := by positivity
  have hn3t : n = 3 * 3 ^ t := by rw [hn_def, pow_succ]; ring
  -- the residues prime to 3 below n
  set U := (Finset.range n).filter fun r => ¬ 3 ∣ r
  have hU : U.card = 2 * 3 ^ t := by
    have h1 : (Finset.range n).filter (fun r => 3 ∣ r) =
        (Finset.range (3 ^ t)).image fun m => 3 * m := by
      ext r
      simp only [Finset.mem_filter, Finset.mem_range, Finset.mem_image]
      constructor
      · rintro ⟨hr, ⟨m, rfl⟩⟩
        exact ⟨m, by omega, rfl⟩
      · rintro ⟨m, hm, rfl⟩
        exact ⟨by omega, dvd_mul_right 3 m⟩
    have h2 := Finset.card_filter_add_card_filter_not (s := Finset.range n) (fun r => 3 ∣ r)
    rw [h1, Finset.card_image_of_injective _ (fun a b h => by simpa using h),
      Finset.card_range, Finset.card_range] at h2
    change 3 ^ t + U.card = n at h2
    omega
  set f : ℕ → ℕ := fun e => 2 ^ e % n
  have hmaps : ∀ e ∈ Finset.range (2 * 3 ^ t), f e ∈ U := by
    intro e _
    simp only [U, Finset.mem_filter, Finset.mem_range, f]
    refine ⟨Nat.mod_lt _ hn, fun h3 => ?_⟩
    have : 3 ∣ 2 ^ e := by
      have h := Nat.mod_add_div (2 ^ e) n
      have hn3 : 3 ∣ n := dvd_pow_self 3 (by omega)
      rw [← h]
      exact dvd_add h3 (dvd_mul_of_dvd_left hn3 _)
    exact absurd (Nat.Prime.dvd_of_dvd_pow Nat.prime_three this) (by norm_num)
  have hinj : Set.InjOn f (Finset.range (2 * 3 ^ t)) := by
    intro a ha b hb hfab
    simp only [Finset.coe_range, Set.mem_Iio] at ha hb
    by_contra hne
    rcases Nat.lt_or_gt_of_ne hne with h | h
    · exact two_pow_injective_mod h hb ((Nat.modEq_iff_dvd' (Nat.pow_le_pow_right
        (by norm_num) h.le)).mp hfab)
    · exact two_pow_injective_mod h ha ((Nat.modEq_iff_dvd' (Nat.pow_le_pow_right
        (by norm_num) h.le)).mp hfab.symm)
  have himg : (Finset.range (2 * 3 ^ t)).image f = U := by
    apply Finset.eq_of_subset_of_card_le
    · intro r hr
      obtain ⟨e, he, rfl⟩ := Finset.mem_image.mp hr
      exact hmaps e he
    · rw [Finset.card_image_of_injOn hinj, Finset.card_range, hU]
  have hxU : x % n ∈ U := by
    simp only [U, Finset.mem_filter, Finset.mem_range]
    refine ⟨Nat.mod_lt _ hn, fun h3 => hx ?_⟩
    have h := Nat.mod_add_div x n
    have hn3 : 3 ∣ n := dvd_pow_self 3 (by omega)
    rw [← h]
    exact dvd_add h3 (dvd_mul_of_dvd_left hn3 _)
  rw [← himg] at hxU
  obtain ⟨e, he, hfe⟩ := Finset.mem_image.mp hxU
  exact ⟨e, Finset.mem_range.mp he, hfe⟩

/-- The residue selection of arithmetic.md Section 3: for `Y` prime to
3 some `e < 2·3^t` makes `2^e Y + 5` divisible by `3^(t+1)`. -/
theorem exists_two_pow_mul_add_five_dvd (t : ℕ) {Y : ℕ} (hY : ¬ 3 ∣ Y) :
    ∃ e < 2 * 3 ^ t, 3 ^ (t + 1) ∣ 2 ^ e * Y + 5 := by
  set n := 3 ^ (t + 1) with hn_def
  have hn5 : 5 ≤ 5 * n := by have : 0 < n := by positivity
                             omega
  have hcop : Nat.Coprime Y n := by
    rw [hn_def]
    exact Nat.Coprime.pow_right _ ((Nat.coprime_comm.mp
      ((Nat.Prime.coprime_iff_not_dvd Nat.prime_three).mpr hY)))
  obtain ⟨m, -, hm⟩ := Nat.exists_mul_mod_eq_of_coprime (5 * n - 5) hcop (by positivity)
  have hn3 : 3 ∣ n := dvd_pow_self 3 (by omega)
  have hm' : Y * m ≡ 5 * n - 5 [MOD n] := hm
  have hm3 : ¬ 3 ∣ m := by
    intro h3
    have h1 : Y * m ≡ 5 * n - 5 [MOD 3] := hm'.of_dvd hn3
    have h2 : Y * m % 3 = 0 := Nat.dvd_iff_mod_eq_zero.mp (dvd_mul_of_dvd_right h3 Y)
    unfold Nat.ModEq at h1
    obtain ⟨c3, hc3⟩ := hn3
    omega
  obtain ⟨e, he, hem⟩ := exists_two_pow_eq_mod (t := t) m hm3
  refine ⟨e, he, ?_⟩
  have hem' : 2 ^ e ≡ m [MOD n] := hem
  have := calc 2 ^ e * Y + 5 ≡ m * Y + 5 [MOD n] := (hem'.mul_right Y).add_right 5
    _ = Y * m + 5 := by ring
    _ ≡ (5 * n - 5) + 5 [MOD n] := hm'.add_right 5
    _ = 5 * n := by omega
    _ ≡ 0 [MOD n] := Nat.modEq_zero_iff_dvd.mpr (dvd_mul_left n 5)
  exact Nat.modEq_zero_iff_dvd.mp this

/-- The integer bit-length gain of the `110` chain (arithmetic.md
Section 2): if `9^j z = 2^e y + 5` with `j = 6m`, `z ≥ 1` and `y ≥ 5`,
then `l(8^j z - 5) + m ≤ l(y) + e + 1`. -/
theorem log_gain {m z y e : ℕ} (hz : 1 ≤ z) (hy : 5 ≤ y)
    (hrel : 9 ^ (6 * m) * z = 2 ^ e * y + 5) :
    Nat.log 2 (8 ^ (6 * m) * z - 5) + m ≤ Nat.log 2 y + e + 1 := by
  have h9 : 2 ^ m * 8 ^ (6 * m) < 9 ^ (6 * m) ∨ m = 0 := by
    rcases Nat.eq_zero_or_pos m with h | h
    · exact Or.inr h
    · left
      rw [pow_mul, pow_mul, ← mul_pow]
      exact Nat.pow_lt_pow_left (by norm_num) (by omega)
  have h8 : 1 ≤ 8 ^ (6 * m) * z := Nat.one_le_iff_ne_zero.mpr (by positivity)
  have hn : 1 ≤ 8 ^ (6 * m) * z - 5 ∨ 8 ^ (6 * m) * z - 5 = 0 := by omega
  have hy2 : y < 2 ^ (Nat.log 2 y + 1) := Nat.lt_pow_succ_log_self (by norm_num) y
  have hkey : 2 ^ (Nat.log 2 (8 ^ (6 * m) * z - 5) + m) < 2 ^ (Nat.log 2 y + e + 2) := by
    rcases hn with hn | hn
    · have hl := Nat.pow_log_le_self 2 (show 8 ^ (6 * m) * z - 5 ≠ 0 by omega)
      calc 2 ^ (Nat.log 2 (8 ^ (6 * m) * z - 5) + m)
          = 2 ^ Nat.log 2 (8 ^ (6 * m) * z - 5) * 2 ^ m := by rw [pow_add]
        _ ≤ (8 ^ (6 * m) * z - 5) * 2 ^ m := Nat.mul_le_mul_right _ hl
        _ < 8 ^ (6 * m) * z * 2 ^ m := by
            apply Nat.mul_lt_mul_of_pos_right (by omega) (by positivity)
        _ ≤ 9 ^ (6 * m) * z := by
            rcases h9 with h9 | h9
            · nlinarith
            · subst h9; simp
        _ = 2 ^ e * y + 5 := hrel
        _ ≤ 2 ^ (e + 1) * y := by rw [pow_succ]; nlinarith [Nat.one_le_two_pow (n := e)]
        _ < 2 ^ (e + 1) * 2 ^ (Nat.log 2 y + 1) :=
            Nat.mul_lt_mul_of_pos_left hy2 (by positivity)
        _ = 2 ^ (Nat.log 2 y + e + 2) := by rw [← pow_add]; ring_nf
    · rw [hn, Nat.log_zero_right, zero_add]
      have : m < 2 ^ m := Nat.lt_two_pow_self
      calc 2 ^ m ≤ 2 ^ m * z := Nat.le_mul_of_pos_right _ hz
        _ ≤ 8 ^ (6 * m) * z := by
            apply Nat.mul_le_mul_right
            calc 2 ^ m ≤ 2 ^ (18 * m) := Nat.pow_le_pow_right (by norm_num) (by omega)
              _ = 8 ^ (6 * m) := by rw [show 18 * m = 3 * (6 * m) by ring, pow_mul]; norm_num
        _ < 2 ^ (Nat.log 2 y + e + 2) := by
            have hl2 : 2 ≤ Nat.log 2 y := Nat.le_log_of_pow_le (by norm_num) (by omega)
            have : 2 ^ 4 ≤ 2 ^ (Nat.log 2 y + e + 2) :=
              Nat.pow_le_pow_right (by norm_num) (by omega)
            omega
  have := (Nat.pow_lt_pow_iff_right (by norm_num : 1 < 2)).mp hkey
  omega

/-- The digit word of length `s` of `b mod 2^s`, most significant first. -/
def toWord : ℕ → ℕ → List Bool
  | 0, _ => []
  | s + 1, b => toWord s (b / 2) ++ [b % 2 == 1]

theorem toWord_mod (q X : ℕ) : toWord q X = toWord q (X % 2 ^ q) := by
  induction q generalizing X with
  | zero => rfl
  | succ q ih =>
    rw [toWord, toWord, pow_succ', Nat.mod_mul_right_div_self, Nat.mod_mul_right_mod,
      ih (X / 2), ih (X / 2 % 2 ^ q), Nat.mod_mod]

theorem length_toWord (s b : ℕ) : (toWord s b).length = s := by
  induction s generalizing b with
  | zero => rfl
  | succ s ih => simp [toWord, ih]

theorem wval_toWord (s b : ℕ) : wval (toWord s b) = b % 2 ^ s := by
  induction s generalizing b with
  | zero => simp [toWord, wval, Nat.mod_one]
  | succ s ih =>
    rw [toWord, wval_append, ih, List.length_singleton, pow_one]
    have h1 : wval [b % 2 == 1] = b % 2 := by
      rcases Nat.mod_two_eq_zero_or_one b with h | h <;> simp [wval, h]
    rw [h1, pow_succ', Nat.mod_mul]
    ring

theorem length_replicate_flatten (v : List Bool) (h : ℕ) :
    (List.replicate h v).flatten.length = h * v.length := by
  induction h with
  | zero => simp
  | succ h ih =>
    rw [List.replicate_succ, List.flatten_cons, List.length_append, ih]
    ring

theorem wval_replicate_flatten (v : List Bool) (h : ℕ) :
    wval (List.replicate h v).flatten = wval v * ∑ q ∈ Finset.range h, 2 ^ (q * v.length) := by
  induction h with
  | zero => simp [wval]
  | succ h ih =>
    rw [List.replicate_succ, List.flatten_cons, wval_append, ih, Finset.sum_range_succ,
      length_replicate_flatten]
    ring

theorem geom_sum_two_pow_mul (a h : ℕ) :
    (∑ q ∈ Finset.range h, (2 ^ a) ^ q) * (2 ^ a - 1) = (2 ^ a) ^ h - 1 := by
  induction h with
  | zero => simp
  | succ h ih =>
    rw [Finset.sum_range_succ, add_mul, ih, pow_succ]
    have h1 : 1 ≤ 2 ^ a := Nat.one_le_two_pow
    have h2 : 1 ≤ (2 ^ a) ^ h := Nat.one_le_pow _ _ (by omega)
    rw [Nat.mul_sub, mul_one]
    have h3 : (2 ^ a) ^ h ≤ (2 ^ a) ^ h * 2 ^ a := Nat.le_mul_of_pos_right _ (by omega)
    omega

/-- The 3-adic size of the block multiplier: for `h` even and `3 ∤ a`,
`3^(v_3(h/2)+2)` does not divide `∑_(q<h) 2^(qa)`. -/
theorem not_dvd_geom_sum {a h : ℕ} (ha : ¬ 3 ∣ a) (ha0 : a ≠ 0) (hh : 2 ∣ h) (hh0 : h ≠ 0) :
    ¬ 3 ^ (padicValNat 3 (h / 2) + 2) ∣ ∑ q ∈ Finset.range h, 2 ^ (q * a) := by
  have : Fact (Nat.Prime 3) := ⟨Nat.prime_three⟩
  intro hd
  have hd' : 3 ^ (padicValNat 3 (h / 2) + 1 + 1) ∣ 4 ^ (a * (h / 2)) - 1 := by
    have e1 : ∑ q ∈ Finset.range h, 2 ^ (q * a) = ∑ q ∈ Finset.range h, (2 ^ a) ^ q := by
      refine Finset.sum_congr rfl fun q _ => ?_
      rw [← pow_mul, mul_comm]
    have e2 : 4 ^ (a * (h / 2)) = (2 ^ a) ^ h := by
      rw [← pow_mul, show (4 : ℕ) = 2 ^ 2 by norm_num, ← pow_mul]
      congr 1
      obtain ⟨m, rfl⟩ := hh
      rw [Nat.mul_div_cancel_left _ (by norm_num)]
      ring
    rw [e2, ← geom_sum_two_pow_mul, ← e1]
    exact Dvd.dvd.mul_right hd _
  have hm0 : a * (h / 2) ≠ 0 := by
    have : h / 2 ≠ 0 := by omega
    positivity
  have h3 := (three_pow_dvd_four_pow_sub_one_iff hm0 _).mp hd'
  have hcop : Nat.Coprime (3 ^ (padicValNat 3 (h / 2) + 1)) a :=
    Nat.Coprime.pow_left _ ((Nat.Prime.coprime_iff_not_dvd Nat.prime_three).mpr ha)
  have h4 := hcop.dvd_of_dvd_mul_left h3
  exact pow_succ_padicValNat_not_dvd (by omega) h4

/-- The residue step of the heavy-family contradiction (arithmetic.md
Section 3, with one free digit block in place of the covering lemma):
for `Y` prime to 3 and `δ = 3^t δ'` there are `e < 2·3^t` and
`b < 3^M` with `3^M ∣ 2^e (Y + b δ) + 5`, once `t < M`. -/
theorem exists_block_residue {Y δ M : ℕ} (hY : ¬ 3 ∣ Y) (hδ : δ ≠ 0)
    (hM : padicValNat 3 δ < M) :
    ∃ e < 2 * 3 ^ padicValNat 3 δ, ∃ b < 3 ^ M, 3 ^ M ∣ 2 ^ e * (Y + b * δ) + 5 := by
  have : Fact (Nat.Prime 3) := ⟨Nat.prime_three⟩
  set t := padicValNat 3 δ
  obtain ⟨δ', hδ'⟩ : 3 ^ t ∣ δ := pow_padicValNat_dvd
  have hδ'3 : ¬ 3 ∣ δ' := by
    intro h3
    obtain ⟨r, rfl⟩ := h3
    have : 3 ^ (t + 1) ∣ δ := ⟨r, by rw [hδ', pow_succ]; ring⟩
    exact pow_succ_padicValNat_not_dvd hδ this
  obtain ⟨e, he, hdv⟩ := exists_two_pow_mul_add_five_dvd t hY
  obtain ⟨A, hA⟩ : 3 ^ t ∣ 2 ^ e * Y + 5 :=
    dvd_trans (pow_dvd_pow 3 (Nat.le_succ t)) hdv
  set K := 3 ^ (M - t)
  have hK : K ≠ 0 := by positivity
  have hcop : Nat.Coprime (2 ^ e * δ') K := by
    apply Nat.Coprime.pow_right
    refine Nat.coprime_mul_iff_left.mpr ⟨Nat.Coprime.pow_left _ (by norm_num), ?_⟩
    exact Nat.coprime_comm.mp ((Nat.Prime.coprime_iff_not_dvd Nat.prime_three).mpr hδ'3)
  obtain ⟨b, hbK, hb⟩ := Nat.exists_mul_mod_eq_of_coprime (K * A - A) hcop hK
  refine ⟨e, he, b, lt_of_lt_of_le hbK (Nat.pow_le_pow_right (by norm_num) (by omega)), ?_⟩
  have hsplit : 2 ^ e * (Y + b * δ) + 5 = 3 ^ t * (A + 2 ^ e * δ' * b) := by
    rw [hδ']
    have : 2 ^ e * (Y + b * (3 ^ t * δ')) + 5 = (2 ^ e * Y + 5) + 3 ^ t * (2 ^ e * δ' * b) := by
      ring
    rw [this, hA]
    ring
  have hKA : K ∣ A + 2 ^ e * δ' * b := by
    have hb' : 2 ^ e * δ' * b ≡ K * A - A [MOD K] := hb
    have h1 : A + 2 ^ e * δ' * b ≡ A + (K * A - A) [MOD K] := hb'.add_left A
    have hAle : A ≤ K * A := Nat.le_mul_of_pos_left A (by positivity)
    rw [show A + (K * A - A) = K * A by omega] at h1
    exact (Nat.modEq_zero_iff_dvd).mp (h1.trans (Nat.modEq_zero_iff_dvd.mpr (dvd_mul_right K A)))
  rw [hsplit, show M = t + (M - t) by omega, pow_add]
  exact Nat.mul_dvd_mul_left _ hKA

end ThreeAdic

/-! ## The heavy-family contradiction (arithmetic.md Section 3, one free block) -/

section HeavyFamily

/-- The numeral of the heavy-family word `w_in (w β)^h w w_out` is
affine in the value of the free block `β`. -/
theorem numOf_family (win w wout β : List Bool) (h : ℕ) :
    numOf (win ++ ((List.replicate h (w ++ β)).flatten ++ (w ++ wout))) =
      (numOf win * 2 ^ (h * (w.length + β.length) + (w ++ wout).length) +
        wval w * 2 ^ β.length * (∑ q ∈ Finset.range h, 2 ^ (q * (w.length + β.length))) *
          2 ^ (w ++ wout).length + wval (w ++ wout)) +
      wval β * ((∑ q ∈ Finset.range h, 2 ^ (q * (w.length + β.length))) *
        2 ^ (w ++ wout).length) := by
  rw [numOf_append, wval_append, wval_replicate_flatten, wval_append, List.length_append,
    length_replicate_flatten, List.length_append]
  ring

theorem log_numOf_family (win w wout β : List Bool) (h : ℕ) :
    Nat.log 2 (numOf (win ++ ((List.replicate h (w ++ β)).flatten ++ (w ++ wout)))) =
      win.length + h * (w.length + β.length) + w.length + wout.length := by
  rw [log_numOf]
  simp only [List.length_append, length_replicate_flatten]
  ring

/-- One instance of the contradiction: for `N ≥ max(3, H, T0)` the
heavy lower bound, weak descent along the guarded chain and the upper
bound give `c G^N ≤ C (D N)^k G^(A0+E)`. -/
theorem heavy_family_instance {V : ℕ → ℕ} {H : ℕ} (hV : Descends V H)
    (hzero : ∀ n, 1 ≤ n → 3 ∣ n → V n = 0) {G : ℝ} (hG : 1 < G) {C : ℝ} {kk : ℕ}
    (hup : ∀ n, 1 ≤ n → (V n : ℝ) ≤ C * ((Nat.log 2 n : ℝ) + 1) ^ kk * G ^ (Nat.log 2 n))
    {c : ℝ} (hc : 0 < c) (win w wout : List Bool) {h : ℕ} (hh : 2 ∣ h) (hh0 : h ≠ 0)
    (hheavy : ∀ β : List Bool, c * G ^ (h * (w.length + β.length) + w.length) ≤
      (V (numOf (win ++ ((List.replicate h (w ++ β)).flatten ++ (w ++ wout)))) : ℝ))
    {N : ℕ} (hN3 : 3 ≤ N) (hNH : H ≤ N) (hNT : padicValNat 3 (h / 2) + 1 ≤ N) :
    ∃ e P : ℕ, e < 2 * 3 ^ (padicValNat 3 (h / 2) + 1) ∧
      P ≤ h * (w.length + 24 * N + 3) + w.length ∧
      c * G ^ P * G ^ N ≤
        C * ((P + win.length + wout.length + e + 1 : ℕ) + 1 : ℝ) ^ kk *
          G ^ (P + win.length + wout.length + e + 1) := by
  have : Fact (Nat.Prime 3) := ⟨Nat.prime_three⟩
  set T0 := padicValNat 3 (h / 2) + 1
  obtain ⟨j, hj⟩ : ∃ j, j = 6 * N := ⟨_, rfl⟩
  -- the block length: `4j+2` or `4j+3`, prime to 3 after adding `|w|`
  obtain ⟨s, hs1, hs2, hs3⟩ : ∃ s, 24 * N + 2 ≤ s ∧ s ≤ 24 * N + 3 ∧ ¬ 3 ∣ (w.length + s) := by
    by_cases h3 : 3 ∣ (w.length + (24 * N + 2))
    · exact ⟨24 * N + 3, by omega, le_rfl, by omega⟩
    · exact ⟨24 * N + 2, le_rfl, by omega, h3⟩
  have hpow : 3 ^ (2 * j + 1) ≤ 2 ^ s := by
    calc 3 ^ (2 * j + 1) = 3 * 9 ^ j := by rw [pow_succ, pow_mul]; norm_num; ring
      _ ≤ 4 * 16 ^ j := by
          have : 9 ^ j ≤ 16 ^ j := Nat.pow_le_pow_left (by norm_num) j
          omega
      _ = 2 ^ (4 * j + 2) := by
          rw [show (16 : ℕ) = 2 ^ 4 by norm_num, ← pow_mul, pow_add]; ring
      _ ≤ 2 ^ s := Nat.pow_le_pow_right (by norm_num) (by omega)
  set geo := ∑ q ∈ Finset.range h, 2 ^ (q * (w.length + s))
  set δ := geo * 2 ^ (w ++ wout).length
  have hgeo0 : geo ≠ 0 := by
    have : 0 < geo := Finset.sum_pos (fun q _ => by positivity)
      ⟨0, Finset.mem_range.mpr (Nat.pos_of_ne_zero hh0)⟩
    omega
  have hδ0 : δ ≠ 0 := by positivity
  have ht : padicValNat 3 δ ≤ T0 := by
    by_contra hlt
    have h1 : 3 ^ (T0 + 1) ∣ δ :=
      dvd_trans (pow_dvd_pow 3 (by omega)) pow_padicValNat_dvd
    have hcop : Nat.Coprime (3 ^ (T0 + 1)) (2 ^ (w ++ wout).length) :=
      Nat.Coprime.pow _ _ (by norm_num)
    have h2 : 3 ^ (T0 + 1) ∣ geo := hcop.dvd_of_dvd_mul_right h1
    exact not_dvd_geom_sum hs3 (by omega) hh hh0 h2
  -- the base point `Y` (free block zero) is prime to 3
  set Y := numOf win * 2 ^ (h * (w.length + s) + (w ++ wout).length) +
    wval w * 2 ^ s * geo * 2 ^ (w ++ wout).length + wval (w ++ wout)
  have hfam : ∀ b : ℕ, b < 2 ^ s →
      numOf (win ++ ((List.replicate h (w ++ toWord s b)).flatten ++ (w ++ wout))) =
        Y + b * δ := by
    intro b hb
    rw [numOf_family, length_toWord, wval_toWord, Nat.mod_eq_of_lt hb]
  have hpos : ∀ b : ℕ, b < 2 ^ s → ¬ 3 ∣ (Y + b * δ) := by
    intro b hb h3
    have hl := hheavy (toWord s b)
    rw [hfam b hb, hzero _ (by rw [← hfam b hb]; exact numOf_pos _) h3] at hl
    have : 0 < c * G ^ (h * (w.length + (toWord s b).length) + w.length) := by positivity
    simp at hl
    linarith
  have hY3 : ¬ 3 ∣ Y := by
    have := hpos 0 (by positivity)
    simpa using this
  obtain ⟨e, he, b, hb, hdvd⟩ := exists_block_residue (M := 2 * j + 1) hY3 hδ0 (by omega)
  have hbs : b < 2 ^ s := lt_of_lt_of_le hb hpow
  set y := Y + b * δ with hy_def
  have hy3 : ¬ 3 ∣ y := hpos b hbs
  have hlogy : Nat.log 2 y = win.length + h * (w.length + s) + w.length + wout.length := by
    rw [hy_def, ← hfam b hbs, log_numOf_family, length_toWord]
  have hy1 : 1 ≤ y := by rw [hy_def, ← hfam b hbs]; exact numOf_pos _
  have hyN : 2 ^ N ≤ y := by
    calc 2 ^ N ≤ 2 ^ Nat.log 2 y := Nat.pow_le_pow_right (by norm_num) (by
          rw [hlogy]
          have : s ≤ h * (w.length + s) :=
            le_trans (Nat.le_add_left s _) (Nat.le_mul_of_pos_left _ (Nat.pos_of_ne_zero hh0))
          omega)
      _ ≤ y := Nat.pow_log_le_self 2 (by omega)
  have hNlt : N < 2 ^ N := Nat.lt_two_pow_self
  -- the guarded chain: `n = 8^j z - 5 → 9^j z - 5 = 2^e y → y`
  obtain ⟨r, hr⟩ := hdvd
  set z := 3 * r
  have hz : 9 ^ j * z = 2 ^ e * y + 5 := by
    rw [hr, pow_succ, pow_mul, show (3 : ℕ) ^ 2 = 9 by norm_num]; ring
  have hz1 : 1 ≤ z := by
    by_contra h0
    have : z = 0 := by omega
    rw [this, mul_zero] at hz
    omega
  have hzc : 3 ∣ z := dvd_mul_right 3 r
  have h8 : 8 ≤ 8 ^ j := by
    calc 8 = 8 ^ 1 := by norm_num
      _ ≤ 8 ^ j := Nat.pow_le_pow_right (by norm_num) (by omega)
  have hjN : N ≤ 8 ^ j := by
    calc N ≤ 2 ^ N := hNlt.le
      _ ≤ 2 ^ (3 * j) := Nat.pow_le_pow_right (by norm_num) (by omega)
      _ = 8 ^ j := by rw [pow_mul]; norm_num
  have h3z : 3 * 8 ^ j ≤ 8 ^ j * z := by
    rw [mul_comm]
    exact Nat.mul_le_mul_left _ (by
      obtain ⟨r', hr'⟩ := hzc
      omega)
  have hnH : H ≤ 8 ^ j * z - 5 := by omega
  have hyH : H ≤ y := le_trans hNH (le_trans hNlt.le hyN)
  have hy5 : 5 ≤ y := by
    have : 2 ^ 3 ≤ 2 ^ N := Nat.pow_le_pow_right (by norm_num) hN3
    omega
  have hchain : V y ≤ V (8 ^ j * z - 5) := by
    have h1 := hV.le_two_pow_mul hyH hy3 e
    have h2 := hV.chain110 hz1 hzc j hnH
    rw [show 9 ^ j * z - 5 = 2 ^ e * y by omega] at h2
    exact le_trans h1 h2
  rw [hj] at hz
  have hgain := log_gain (m := N) hz1 hy5 hz
  rw [← hj] at hgain hz
  set n := 8 ^ j * z - 5
  have hn1 : 1 ≤ n := by omega
  have he' : e < 2 * 3 ^ T0 :=
    lt_of_lt_of_le he (Nat.mul_le_mul_left 2 (Nat.pow_le_pow_right (by norm_num) ht))
  refine ⟨e, h * (w.length + s) + w.length, he', by
    have : h * (w.length + s) ≤ h * (w.length + 24 * N + 3) := Nat.mul_le_mul_left _ (by omega)
    omega, ?_⟩
  set P := h * (w.length + s) + w.length
  have hlow : c * G ^ P ≤ (V y : ℝ) := by
    have := hheavy (toWord s b)
    rw [length_toWord, hfam b hbs] at this
    exact this
  have hlogn : Nat.log 2 n + N ≤ P + win.length + wout.length + e + 1 := by
    rw [hlogy] at hgain
    omega
  have hupn := hup n hn1
  have hG0 : 0 < G := by linarith
  have hC : 0 ≤ C := by
    have h1 := hup 1 le_rfl
    have hv : (0 : ℝ) ≤ V 1 := Nat.cast_nonneg _
    have : 0 < ((Nat.log 2 1 : ℝ) + 1) ^ kk * G ^ (Nat.log 2 1) := by positivity
    by_contra hneg
    push Not at hneg
    nlinarith
  calc c * G ^ P * G ^ N ≤ (V n : ℝ) * G ^ N := by
        gcongr
        exact le_trans hlow (by exact_mod_cast hchain)
    _ ≤ C * ((Nat.log 2 n : ℝ) + 1) ^ kk * G ^ (Nat.log 2 n) * G ^ N := by gcongr
    _ = C * ((Nat.log 2 n : ℝ) + 1) ^ kk * G ^ (Nat.log 2 n + N) := by rw [pow_add]; ring
    _ ≤ C * ((P + win.length + wout.length + e + 1 : ℕ) + 1 : ℝ) ^ kk *
          G ^ (P + win.length + wout.length + e + 1) := by
        gcongr
        · have : Nat.log 2 n ≤ P + win.length + wout.length + e + 1 := by omega
          exact_mod_cast this
        · exact hG.le

/-- The heavy-family contradiction (arithmetic.md Section 3): weak
descent, zero values on multiples of 3, the polynomial-times-`G^l`
upper bound with `G > 1`, and a heavy family `w_in (w β)^h w w_out`
of exact rate `G` with one free block `β` cannot coexist. The free
block replaces the card's covering lemma modulo powers of 3: its
length is chosen prime to 3 after adding `|w|`, which bounds the
3-adic valuation of the block multiplier uniformly. -/
theorem heavy_family_false {V : ℕ → ℕ} {H : ℕ} (hV : Descends V H)
    (hzero : ∀ n, 1 ≤ n → 3 ∣ n → V n = 0) {G : ℝ} (hG : 1 < G) {C : ℝ} {kk : ℕ}
    (hup : ∀ n, 1 ≤ n → (V n : ℝ) ≤ C * ((Nat.log 2 n : ℝ) + 1) ^ kk * G ^ (Nat.log 2 n))
    {c : ℝ} (hc : 0 < c) (win w wout : List Bool) {h : ℕ} (hh : 2 ∣ h) (hh0 : h ≠ 0)
    (hheavy : ∀ β : List Bool, c * G ^ (h * (w.length + β.length) + w.length) ≤
      (V (numOf (win ++ ((List.replicate h (w ++ β)).flatten ++ (w ++ wout)))) : ℝ)) :
    False := by
  set T0 := padicValNat 3 (h / 2) + 1
  set A0 := win.length + wout.length
  set E := 2 * 3 ^ T0
  set D : ℕ := h * w.length + 27 * h + w.length + A0 + E + 2
  set K : ℝ := C * (D : ℝ) ^ kk * G ^ (A0 + E)
  have hG0 : 0 < G := by linarith
  have hC : 0 ≤ C := by
    have h1 := hup 1 le_rfl
    have hv : (0 : ℝ) ≤ V 1 := Nat.cast_nonneg _
    have : 0 < ((Nat.log 2 1 : ℝ) + 1) ^ kk * G ^ (Nat.log 2 1) := by positivity
    by_contra hneg
    push Not at hneg
    nlinarith
  have hev : ∀ᶠ N : ℕ in Filter.atTop, K * ((N : ℝ) ^ kk / G ^ N) < c := by
    have hlim := (tendsto_pow_const_div_const_pow_of_one_lt kk hG).const_mul K
    rw [mul_zero] at hlim
    exact hlim.eventually (gt_mem_nhds hc)
  obtain ⟨N, hN, hNbig⟩ := (hev.and (Filter.eventually_ge_atTop (max 3 (max H T0)))).exists
  obtain ⟨e, P, he, hP, hineq⟩ := heavy_family_instance hV hzero hG hup hc win w wout hh hh0
    hheavy (N := N) (by omega) (by omega) (by omega)
  have hN1 : 1 ≤ N := by omega
  have hQn : P + win.length + wout.length + e + 1 + 1 ≤ D * N := by
    have h1 : P ≤ h * w.length + 24 * h * N + 3 * h + w.length := by
      have : h * (w.length + 24 * N + 3) = h * w.length + 24 * h * N + 3 * h := by ring
      omega
    have h2 : e + 1 ≤ E := he
    have hD : D * N = h * w.length * N + 27 * h * N + w.length * N + A0 * N + E * N + 2 * N := by
      simp only [D]; ring
    have i1 : h * w.length ≤ h * w.length * N := Nat.le_mul_of_pos_right _ hN1
    have i2 : 24 * h * N + 3 * h ≤ 27 * h * N := by
      have : 3 * h ≤ 3 * h * N := Nat.le_mul_of_pos_right _ hN1
      have e1 : 27 * h * N = 24 * h * N + 3 * h * N := by ring
      omega
    have i3 : w.length ≤ w.length * N := Nat.le_mul_of_pos_right _ hN1
    have i4 : A0 ≤ A0 * N := Nat.le_mul_of_pos_right _ hN1
    have i5 : E ≤ E * N := Nat.le_mul_of_pos_right _ hN1
    omega
  have hQ : ((P + win.length + wout.length + e + 1 : ℕ) + 1 : ℝ) ≤ (D : ℝ) * N := by
    exact_mod_cast hQn
  have hpowle : G ^ (P + win.length + wout.length + e + 1) ≤ G ^ P * G ^ (A0 + E) := by
    rw [← pow_add]
    exact pow_le_pow_right₀ hG.le (by have : e + 1 ≤ E := he; omega)
  have hGP : 0 < G ^ P := by positivity
  have h1 : c * G ^ N ≤ K * (N : ℝ) ^ kk := by
    have hmain : G ^ P * (c * G ^ N) ≤ G ^ P * (K * (N : ℝ) ^ kk) := by
      calc G ^ P * (c * G ^ N) = c * G ^ P * G ^ N := by ring
        _ ≤ C * ((P + win.length + wout.length + e + 1 : ℕ) + 1 : ℝ) ^ kk *
              G ^ (P + win.length + wout.length + e + 1) := hineq
        _ ≤ C * ((D : ℝ) * N) ^ kk * (G ^ P * G ^ (A0 + E)) := by gcongr
        _ = G ^ P * (K * (N : ℝ) ^ kk) := by rw [mul_pow]; ring
    exact le_of_mul_le_mul_left hmain hGP
  have h2 : c ≤ K * ((N : ℝ) ^ kk / G ^ N) := by
    rw [mul_div_assoc', le_div_iff₀ (by positivity)]
    exact h1
  linarith

end HeavyFamily

/-! ## Rational digit frequencies (proof Section 2) -/

section DigitFrequency

/-- `3^α ∣ 4^(Qj) - 1` exactly when `3^(α - 1 - v_3(Q)) ∣ j`, for
`α ≥ 1 + v_3(Q)` and `j ≥ 1`. -/
theorem three_pow_dvd_four_pow_mul_sub_one_iff {Q α j : ℕ} (hQ : Q ≠ 0) (hj : j ≠ 0)
    (hα : 1 + padicValNat 3 Q ≤ α) :
    3 ^ α ∣ 4 ^ (Q * j) - 1 ↔ 3 ^ (α - (1 + padicValNat 3 Q)) ∣ j := by
  have : Fact (Nat.Prime 3) := ⟨Nat.prime_three⟩
  obtain ⟨α', rfl⟩ : ∃ α', α = α' + 1 := ⟨α - 1, by omega⟩
  rw [three_pow_dvd_four_pow_sub_one_iff (by positivity) α']
  set v := padicValNat 3 Q
  obtain ⟨Q', hQ'⟩ : 3 ^ v ∣ Q := pow_padicValNat_dvd
  have hQ'3 : ¬ 3 ∣ Q' := by
    intro h3
    obtain ⟨r, rfl⟩ := h3
    have : 3 ^ (v + 1) ∣ Q := ⟨r, by rw [hQ', pow_succ]; ring⟩
    exact pow_succ_padicValNat_not_dvd hQ this
  have hcop : Nat.Coprime (3 ^ (α' + 1 - (1 + v))) Q' :=
    Nat.Coprime.pow_left _ ((Nat.Prime.coprime_iff_not_dvd Nat.prime_three).mpr hQ'3)
  rw [hQ', show α' = v + (α' + 1 - (1 + v)) by omega, pow_add, mul_assoc]
  constructor
  · intro h
    have h1 := Nat.dvd_of_mul_dvd_mul_left (by positivity) h
    rw [show v + (α' + 1 - (1 + v)) + 1 - (1 + v) = α' + 1 - (1 + v) by omega]
    exact hcop.dvd_of_dvd_mul_left h1
  · intro h
    rw [show v + (α' + 1 - (1 + v)) + 1 - (1 + v) = α' + 1 - (1 + v) by omega] at h
    exact Nat.mul_dvd_mul_left _ (Dvd.dvd.mul_left h _)

/-- In a residue class modulo `m`, the values in an interval of length
`b / 2^q`, with `b = J m`, number at most `J / 2^q + 1`: stated as
`t 2^q < J + 2^q` for any `t` such values. -/
theorem card_class_in_window {m J q b β : ℕ} (hm : 0 < m) (hb : b = J * m)
    (S : Finset ℕ) (hS : ∀ x ∈ S, ∀ y ∈ S, x ≡ y [MOD m])
    (hwin : ∀ x ∈ S, β * b ≤ 2 ^ q * x ∧ 2 ^ q * x < (β + 1) * b) :
    S.card * 2 ^ q < J + 2 ^ q := by
  rcases S.eq_empty_or_nonempty with h | ⟨x0, hx0⟩
  · rw [h, Finset.card_empty, zero_mul]; positivity
  set lo := S.min' ⟨x0, hx0⟩
  set hi := S.max' ⟨x0, hx0⟩
  have hlo := S.min'_mem ⟨x0, hx0⟩
  have hhi := S.max'_mem ⟨x0, hx0⟩
  -- every element is `lo + m t` with `t ≤ (hi - lo) / m`
  have hsub : S ⊆ (Finset.range ((hi - lo) / m + 1)).image fun t => lo + m * t := by
    intro x hx
    have hlx : lo ≤ x := S.min'_le x hx
    have hxh : x ≤ hi := S.le_max' x hx
    have hmod : lo ≡ x [MOD m] := hS lo hlo x hx
    obtain ⟨t, ht⟩ : m ∣ x - lo := (Nat.modEq_iff_dvd' hlx).mp hmod
    refine Finset.mem_image.mpr ⟨t, Finset.mem_range.mpr ?_, by omega⟩
    have : m * t ≤ hi - lo := by omega
    have : t ≤ (hi - lo) / m := (Nat.le_div_iff_mul_le hm).mpr (by linarith)
    omega
  have hcard : S.card ≤ (hi - lo) / m + 1 :=
    le_trans (Finset.card_le_card hsub) (le_trans Finset.card_image_le (by simp))
  have hspread : 2 ^ q * (hi - lo) < b := by
    have h1 := (hwin hi hhi).2
    have h2 := (hwin lo hlo).1
    have e1 : 2 ^ q * (hi - lo) = 2 ^ q * hi - 2 ^ q * lo := Nat.mul_sub _ _ _
    rw [e1]
    have e2 : (β + 1) * b = β * b + b := by ring
    have hle : 2 ^ q * lo ≤ 2 ^ q * hi :=
      Nat.mul_le_mul_left _ (S.min'_le hi hhi)
    apply Nat.sub_lt_left_of_lt_add hle
    linarith
  have hdiv : (hi - lo) / m * m ≤ hi - lo := Nat.div_mul_le_self _ _
  have h3 : 2 ^ q * ((hi - lo) / m) * m < J * m := by
    calc 2 ^ q * ((hi - lo) / m) * m = 2 ^ q * ((hi - lo) / m * m) := by ring
      _ ≤ 2 ^ q * (hi - lo) := Nat.mul_le_mul_left _ hdiv
      _ < b := hspread
      _ = J * m := hb
  have h4 : 2 ^ q * ((hi - lo) / m) < J := Nat.lt_of_mul_lt_mul_right h3
  calc S.card * 2 ^ q ≤ ((hi - lo) / m + 1) * 2 ^ q := Nat.mul_le_mul_right _ hcard
    _ = 2 ^ q * ((hi - lo) / m) + 2 ^ q := by ring
    _ < J + 2 ^ q := by omega

/-- The digit-frequency estimate of proof Section 2: for
`b = 3^α b''` with `3 ∤ b''`, `b'' ∣ 2^L - 1`, `3 ∤ a'`,
`c3 = 1 + v_3(qL) ≤ α` and `J = 3^(α - c3)`, the aligned `q`-digit
blocks `⌊2^q (2^(qi) a' mod b) / b⌋`, `i < n`, take any one value at
most `(n/J + 2L)(J/2^q + 1)` times: `count · 2^q · J ≤ (n + 2LJ)(J + 2^q)`. -/
theorem block_frequency {α b'' L q a' : ℕ} (hL : 1 ≤ L) (hq : 1 ≤ q) (hb3 : ¬ 3 ∣ b'')
    (hb'' : b'' ∣ 2 ^ L - 1) (ha3 : ¬ 3 ∣ a') (hα : 1 + padicValNat 3 (q * L) ≤ α)
    (β n : ℕ) :
    ((Finset.range n).filter fun i =>
        2 ^ q * (2 ^ (q * i) * a' % (3 ^ α * b'')) / (3 ^ α * b'') = β).card *
          2 ^ q * 3 ^ (α - (1 + padicValNat 3 (q * L))) ≤
      (n + 2 * L * 3 ^ (α - (1 + padicValNat 3 (q * L)))) *
        (3 ^ (α - (1 + padicValNat 3 (q * L))) + 2 ^ q) := by
  classical
  set c3 := 1 + padicValNat 3 (q * L)
  set J := 3 ^ (α - c3)
  set m := 3 ^ c3 * b''
  set b := 3 ^ α * b''
  set μ := 4 ^ (q * L)
  have hb''0 : b'' ≠ 0 := by rintro rfl; exact hb3 (dvd_zero 3)
  have hm0 : 0 < m := by positivity
  have hbJm : b = J * m := by
    simp only [b, J, m]
    rw [← mul_assoc, ← pow_add, show α - c3 + c3 = α by omega]
  have hb0 : 0 < b := by positivity
  have hJ0 : 0 < J := by positivity
  have hqL : q * L ≠ 0 := by positivity
  -- `μ^d ≡ 1 (mod m)` for every `d`
  have hμm : ∀ d, μ ^ d ≡ 1 [MOD m] := by
    intro d
    rcases Nat.eq_zero_or_pos d with rfl | hd
    · simp [Nat.ModEq]
    have h1 : 3 ^ c3 ∣ μ ^ d - 1 := by
      rw [← pow_mul]
      exact (three_pow_dvd_four_pow_mul_sub_one_iff hqL (by omega) le_rfl).mpr (by simp)
    have h2 : b'' ∣ μ ^ d - 1 := by
      have : 2 ^ L ≡ 1 [MOD b''] := by
        have hle : 1 ≤ 2 ^ L := Nat.one_le_two_pow
        exact ((Nat.modEq_iff_dvd' hle).mpr hb'').symm
      have : μ ^ d ≡ 1 [MOD b''] := by
        have e : μ ^ d = (2 ^ L) ^ (2 * q * d) := by
          simp only [μ]; rw [← pow_mul, ← pow_mul, show (4 : ℕ) = 2 ^ 2 by norm_num,
            ← pow_mul]; ring_nf
        rw [e]
        simpa using this.pow (2 * q * d)
      exact (Nat.modEq_iff_dvd' (Nat.one_le_pow _ _ (by positivity))).mp this.symm
    have hcop : Nat.Coprime (3 ^ c3) b'' :=
      Nat.Coprime.pow_left _ ((Nat.Prime.coprime_iff_not_dvd Nat.prime_three).mpr hb3)
    exact ((Nat.modEq_iff_dvd' (Nat.one_le_pow _ _ (by positivity))).mpr
      (hcop.mul_dvd_of_dvd_of_dvd h1 h2)).symm
  set r : ℕ → ℕ := fun i => 2 ^ (q * i) * a' % b
  have hshift : ∀ i d, 2 ^ (q * (i + 2 * L * d)) * a' = 2 ^ (q * i) * a' * μ ^ d := by
    intro i d
    simp only [μ]
    rw [← pow_mul, show (4 : ℕ) = 2 ^ 2 by norm_num, ← pow_mul, mul_add, pow_add]
    ring_nf
  have hmb : m ∣ b := ⟨J, by rw [hbJm]; ring⟩
  -- residues along a run are congruent modulo `m`
  have hcong : ∀ i d, r (i + 2 * L * d) ≡ r i [MOD m] := by
    intro i d
    have h1 : r (i + 2 * L * d) ≡ 2 ^ (q * (i + 2 * L * d)) * a' [MOD m] :=
      (Nat.mod_modEq _ b).of_dvd hmb
    have h2 : r i ≡ 2 ^ (q * i) * a' [MOD m] := (Nat.mod_modEq _ b).of_dvd hmb
    rw [hshift] at h1
    refine h1.trans (Nat.ModEq.trans ?_ h2.symm)
    simpa using (hμm d).mul_left (2 ^ (q * i) * a')
  -- and distinct for shifts `0 < d < J`
  have hdist : ∀ i d, 0 < d → d < J → r (i + 2 * L * d) ≠ r i := by
    intro i d hd hdJ heq
    have h1 : 2 ^ (q * i) * a' * μ ^ d ≡ 2 ^ (q * i) * a' * 1 [MOD b] := by
      rw [mul_one, ← hshift]; exact heq
    have hle : 2 ^ (q * i) * a' * 1 ≤ 2 ^ (q * i) * a' * μ ^ d :=
      Nat.mul_le_mul_left _ (Nat.one_le_pow _ _ (by positivity))
    have h2 : b ∣ 2 ^ (q * i) * a' * (μ ^ d - 1) := by
      rw [Nat.mul_sub, mul_one]
      rw [mul_one] at hle
      exact (Nat.modEq_iff_dvd' hle).mp (by simpa using h1.symm)
    have h3 : 3 ^ α ∣ 2 ^ (q * i) * a' * (μ ^ d - 1) := dvd_trans (dvd_mul_right _ _) h2
    have hcop : Nat.Coprime (3 ^ α) (2 ^ (q * i) * a') := by
      apply Nat.Coprime.pow_left
      refine Nat.coprime_mul_iff_right.mpr ⟨Nat.Coprime.pow_right _ (by norm_num), ?_⟩
      exact (Nat.Prime.coprime_iff_not_dvd Nat.prime_three).mpr ha3
    have h4 := hcop.dvd_of_dvd_mul_left h3
    rw [← pow_mul] at h4
    have h5 := (three_pow_dvd_four_pow_mul_sub_one_iff hqL (by omega) hα).mp h4
    exact absurd (Nat.le_of_dvd hd h5) (not_le.mpr hdJ)
  -- runs: indices with one residue modulo `2L` and one quotient by `2LJ`
  set A := 2 * L
  have hA : 0 < A := by omega
  set key : ℕ → ℕ × ℕ := fun i => (i % A, i / (A * J))
  have hpair : ∀ i i', key i = key i' → i ≤ i' → ∃ d < J, i' = i + A * d := by
    intro i i' hk hii
    simp only [key, Prod.mk.injEq] at hk
    obtain ⟨hρ, hy⟩ := hk
    have e1 := Nat.div_add_mod i A
    have e2 := Nat.div_add_mod i' A
    have e3 := Nat.div_add_mod (i / A) J
    have e4 := Nat.div_add_mod (i' / A) J
    rw [Nat.div_div_eq_div_mul] at e3 e4
    rw [hy] at e3
    have hxx : i / A ≤ i' / A := Nat.div_le_div_right hii
    have hσ := Nat.mod_lt (i / A) hJ0
    have hσ' := Nat.mod_lt (i' / A) hJ0
    have hx' : i' / A = i / A + ((i' / A) % J - (i / A) % J) := by omega
    refine ⟨(i' / A) % J - (i / A) % J, by omega, ?_⟩
    calc i' = A * (i' / A) + i' % A := e2.symm
      _ = A * (i / A + ((i' / A) % J - (i / A) % J)) + i % A := by rw [← hx', hρ]
      _ = (A * (i / A) + i % A) + A * ((i' / A) % J - (i / A) % J) := by ring
      _ = i + A * ((i' / A) % J - (i / A) % J) := by rw [e1]
  set I := (Finset.range n).filter fun i => 2 ^ q * r i / b = β
  set keys := Finset.range A ×ˢ Finset.range (n / (A * J) + 1)
  have hkey : ∀ i ∈ I, key i ∈ keys := by
    intro i hi
    have hin : i < n := Finset.mem_range.mp (Finset.mem_filter.mp hi).1
    simp only [keys, key, Finset.mem_product, Finset.mem_range]
    exact ⟨Nat.mod_lt _ hA, Nat.lt_succ_of_le (Nat.div_le_div_right hin.le)⟩
  have hfib : ∀ p ∈ keys, (I.filter fun i => key i = p).card * 2 ^ q < J + 2 ^ q := by
    intro p _
    set F := I.filter fun i => key i = p
    have hinj : Set.InjOn r F := by
      intro i hi i' hi' heq
      simp only [F, Finset.coe_filter, Set.mem_ofPred_eq] at hi hi'
      by_contra hne
      rcases Nat.lt_or_gt_of_ne hne with h | h
      · obtain ⟨d, hdJ, rfl⟩ := hpair i i' (hi.2.trans hi'.2.symm) h.le
        have hd : 0 < d := by
          rcases Nat.eq_zero_or_pos d with h0 | h0
          · subst h0; simp at h
          · exact h0
        exact hdist i d hd hdJ heq.symm
      · obtain ⟨d, hdJ, rfl⟩ := hpair i' i (hi'.2.trans hi.2.symm) h.le
        have hd : 0 < d := by
          rcases Nat.eq_zero_or_pos d with h0 | h0
          · subst h0; simp at h
          · exact h0
        exact hdist i' d hd hdJ heq
    rw [← Finset.card_image_of_injOn hinj]
    refine card_class_in_window (β := β) hm0 hbJm _ ?_ ?_
    · intro x hx y hy
      obtain ⟨i, hi, rfl⟩ := Finset.mem_image.mp hx
      obtain ⟨i', hi', rfl⟩ := Finset.mem_image.mp hy
      simp only [F, Finset.mem_filter] at hi hi'
      rcases le_total i i' with h | h
      · obtain ⟨d, -, rfl⟩ := hpair i i' (hi.2.trans hi'.2.symm) h
        exact (hcong i d).symm
      · obtain ⟨d, -, rfl⟩ := hpair i' i (hi'.2.trans hi.2.symm) h
        exact hcong i' d
    · intro x hx
      obtain ⟨i, hi, rfl⟩ := Finset.mem_image.mp hx
      simp only [F, I, Finset.mem_filter] at hi
      have hβ := hi.1.2
      constructor
      · rw [← hβ]; exact Nat.div_mul_le_self _ _ |>.trans' (by rw [mul_comm])
      · rw [← hβ, mul_comm (2 ^ q * r i / b + 1)]
        exact Nat.lt_mul_div_succ _ hb0
  have hsum : I.card = ∑ p ∈ keys, (I.filter fun i => key i = p).card :=
    Finset.card_eq_sum_card_fiberwise hkey
  have hI : I.card * 2 ^ q ≤ keys.card * (J + 2 ^ q) := by
    rw [hsum, Finset.sum_mul]
    calc ∑ p ∈ keys, (I.filter fun i => key i = p).card * 2 ^ q
        ≤ ∑ _p ∈ keys, (J + 2 ^ q) := Finset.sum_le_sum fun p hp => (hfib p hp).le
      _ = keys.card * (J + 2 ^ q) := by rw [Finset.sum_const, smul_eq_mul]
  have hkeysJ : keys.card * J ≤ n + A * J := by
    simp only [keys, Finset.card_product, Finset.card_range]
    have := Nat.div_mul_le_self n (A * J)
    nlinarith
  change I.card * 2 ^ q * J ≤ (n + A * J) * (J + 2 ^ q)
  calc I.card * 2 ^ q * J ≤ keys.card * (J + 2 ^ q) * J := Nat.mul_le_mul_right _ hI
    _ = keys.card * J * (J + 2 ^ q) := by ring
    _ ≤ (n + A * J) * (J + 2 ^ q) := Nat.mul_le_mul_right _ hkeysJ

/-- The middle band is a block of rational digits (proof Section 2):
with `R = 2^L - 1`, `R W + a = 2^(Lm) a` (`W = val(w^m)`, `a = val(w) ≤ R`)
and `ν = a + R ρ` not divisible by `3^t`,
`⌊(W + 2^(Lm) ρ)/3^t⌋ = ⌊2^(Lm) ν / (3^t R)⌋`. The congruence
`2^(Lm) ν ≡ a (mod R)` and `3^t ∤ 2^(Lm) ν` put the remainder modulo
`3^t R` at least `a`. -/
theorem middle_band_floor {L t a ρ W m : ℕ} (hL : 1 ≤ L) (ha : a ≤ 2 ^ L - 1)
    (hW : (2 ^ L - 1) * W + a = 2 ^ (L * m) * a)
    (hν : ¬ 3 ^ t ∣ a + (2 ^ L - 1) * ρ) :
    (W + 2 ^ (L * m) * ρ) / 3 ^ t =
      2 ^ (L * m) * (a + (2 ^ L - 1) * ρ) / (3 ^ t * (2 ^ L - 1)) := by
  set R := 2 ^ L - 1
  have hR : 1 ≤ R := by
    have : 2 ≤ 2 ^ L := by
      calc 2 = 2 ^ 1 := by norm_num
        _ ≤ 2 ^ L := Nat.pow_le_pow_right (by norm_num) hL
    omega
  set Q := 3 ^ t * R
  have hQ : 0 < Q := by positivity
  set X := W + 2 ^ (L * m) * ρ
  set Z := 2 ^ (L * m) * (a + R * ρ)
  have hZ : R * X + a = Z := by
    simp only [X, Z]
    rw [mul_add, add_assoc, add_comm (R * (2 ^ (L * m) * ρ)), ← add_assoc, hW]
    ring
  -- the remainder of `Z` modulo `Q` is at least `a`
  have hr0 : Z % Q ≠ 0 := by
    intro h0
    have h1 : 3 ^ t ∣ Z := dvd_trans (dvd_mul_right _ _) (Nat.dvd_of_mod_eq_zero h0)
    have hcop : Nat.Coprime (3 ^ t) (2 ^ (L * m)) := Nat.Coprime.pow _ _ (by norm_num)
    exact hν (hcop.dvd_of_dvd_mul_left h1)
  have hrR : Z % Q % R = a % R := by
    rw [Nat.mod_mod_of_dvd _ (dvd_mul_left R _), ← hZ, Nat.mul_add_mod]
  have hra : a ≤ Z % Q := by
    by_contra hlt
    push Not at hlt
    have h1 : Z % Q < R ∨ R ≤ Z % Q := lt_or_ge _ _
    rcases h1 with h1 | h1
    · rw [Nat.mod_eq_of_lt h1] at hrR
      rcases Nat.lt_or_ge a R with h2 | h2
      · rw [Nat.mod_eq_of_lt h2] at hrR; omega
      · have : a = R := le_antisymm ha h2
        rw [this, Nat.mod_self] at hrR
        omega
    · omega
  have hZd := Nat.div_add_mod Z Q
  have hRX : R * X = Q * (Z / Q) + (Z % Q - a) := by omega
  have hlt : Z % Q - a < Q := lt_of_le_of_lt (Nat.sub_le _ _) (Nat.mod_lt _ hQ)
  have h1 : R * X / Q = Z / Q := by
    rw [hRX, Nat.mul_add_div hQ, Nat.div_eq_of_lt hlt, add_zero]
  rw [← h1]
  simp only [Q]
  rw [mul_comm (3 ^ t) R, Nat.mul_div_mul_left _ _ (by omega)]

/-- The aligned `q`-digit block `i` of the binary expansion of `a'/b`
is `⌊2^q (2^(qi) a' mod b) / b⌋`. -/
theorem digit_block {a' b q i : ℕ} (hb : 0 < b) :
    2 ^ (q * (i + 1)) * a' / b % 2 ^ q = 2 ^ q * (2 ^ (q * i) * a' % b) / b := by
  have hdm := Nat.div_add_mod (2 ^ (q * i) * a') b
  set K := 2 ^ (q * i) * a' / b
  set r := 2 ^ (q * i) * a' % b
  have hr : r < b := Nat.mod_lt _ hb
  have e1 : 2 ^ (q * (i + 1)) * a' = b * (2 ^ q * K) + 2 ^ q * r := by
    rw [mul_add, mul_one, pow_add, mul_comm (2 ^ (q * i)) (2 ^ q), mul_assoc, ← hdm]
    ring
  have hlt : 2 ^ q * r / b < 2 ^ q := by
    apply Nat.div_lt_of_lt_mul
    rw [mul_comm b]
    exact Nat.mul_lt_mul_of_pos_left hr (by positivity)
  rw [e1, Nat.mul_add_div hb, Nat.mul_add_mod, Nat.mod_eq_of_lt hlt]

theorem toWord_add (s q X : ℕ) : toWord (s + q) X = toWord s (X / 2 ^ q) ++ toWord q X := by
  induction q generalizing X with
  | zero => simp [toWord]
  | succ q ih =>
    rw [← add_assoc, toWord, ih, toWord, List.append_assoc, Nat.div_div_eq_div_mul, pow_succ,
      mul_comm (2 ^ q) 2]

/-- The digit word of `⌊2^(qn) a'/b⌋` on `qn` digits is the concatenation
of its aligned `q`-digit blocks `⌊2^q (2^(qi) a' mod b)/b⌋`, `i < n`. -/
theorem toWord_rational_blocks {a' b q : ℕ} (hb : 0 < b) (n : ℕ) :
    toWord (q * n) (2 ^ (q * n) * a' / b) =
      ((List.range n).map fun i => toWord q (2 ^ q * (2 ^ (q * i) * a' % b) / b)).flatten := by
  induction n with
  | zero => simp [toWord]
  | succ n ih =>
    rw [List.range_succ, List.map_append, List.flatten_append, List.map_singleton,
      List.flatten_singleton, ← ih, mul_add, mul_one, toWord_add]
    congr 1
    · congr 1
      rw [Nat.div_div_eq_div_mul, pow_add,
        show 2 ^ (q * n) * 2 ^ q * a' = 2 ^ (q * n) * a' * 2 ^ q by ring,
        Nat.mul_div_mul_right _ _ (by positivity)]
    · rw [toWord_mod, show q * n + q = q * (n + 1) by ring, digit_block hb]

theorem wordMat_flatten {k : ℕ} (N0 N1 : Matrix (Fin k) (Fin k) ℕ) (L : List (List Bool)) :
    wordMat N0 N1 L.flatten = (L.map (wordMat N0 N1)).prod := by
  induction L with
  | nil => simp [wordMat_nil]
  | cons v L ih => rw [List.flatten_cons, wordMat_append, ih, List.map_cons, List.prod_cons]

/-- The frequency estimate summed against a nonnegative block weight
(proof Section 2): the sum of `f` over the first `n` aligned `q`-blocks
of `a'/b` is at most `(n + 2LJ)(J + 2^q)/(2^q J)` times the sum of `f`
over all `q`-bit blocks. -/
theorem sum_blocks_le {α b'' L q a' : ℕ} (hL : 1 ≤ L) (hq : 1 ≤ q) (hb3 : ¬ 3 ∣ b'')
    (hb'' : b'' ∣ 2 ^ L - 1) (ha3 : ¬ 3 ∣ a') (hα : 1 + padicValNat 3 (q * L) ≤ α)
    (f : ℕ → ℝ) (hf : ∀ β, 0 ≤ f β) (n : ℕ) :
    ∑ i ∈ Finset.range n, f (2 ^ q * (2 ^ (q * i) * a' % (3 ^ α * b'')) / (3 ^ α * b'')) ≤
      ((n + 2 * L * 3 ^ (α - (1 + padicValNat 3 (q * L))) : ℕ) *
          (3 ^ (α - (1 + padicValNat 3 (q * L))) + 2 ^ q : ℕ) /
        ((2 ^ q * 3 ^ (α - (1 + padicValNat 3 (q * L))) : ℕ) : ℝ)) *
        ∑ β ∈ Finset.range (2 ^ q), f β := by
  classical
  set J := 3 ^ (α - (1 + padicValNat 3 (q * L)))
  set b := 3 ^ α * b''
  have hb''0 : b'' ≠ 0 := by rintro rfl; exact hb3 (dvd_zero 3)
  have hb0 : 0 < b := by positivity
  set blk : ℕ → ℕ := fun i => 2 ^ q * (2 ^ (q * i) * a' % b) / b
  have hmaps : ∀ i ∈ Finset.range n, blk i ∈ Finset.range (2 ^ q) := by
    intro i _
    refine Finset.mem_range.mpr (Nat.div_lt_of_lt_mul ?_)
    rw [mul_comm b]
    exact Nat.mul_lt_mul_of_pos_left (Nat.mod_lt _ hb0) (by positivity)
  rw [← Finset.sum_fiberwise_of_maps_to hmaps, Finset.mul_sum]
  refine Finset.sum_le_sum fun β _ => ?_
  rw [Finset.sum_congr rfl (fun i hi => show f (blk i) = f β by
      rw [(Finset.mem_filter.mp hi).2]),
    Finset.sum_const, nsmul_eq_mul]
  have hcount := block_frequency hL hq hb3 hb'' ha3 hα β n
  have hpos : (0 : ℝ) < ((2 ^ q * J : ℕ) : ℝ) := by positivity
  have hc : ((((Finset.range n).filter fun i => blk i = β).card : ℕ) : ℝ) ≤
      ((n + 2 * L * J : ℕ) : ℝ) * ((J + 2 ^ q : ℕ) : ℝ) / ((2 ^ q * J : ℕ) : ℝ) := by
    rw [le_div_iff₀ hpos]
    have : (((Finset.range n).filter fun i => blk i = β).card * (2 ^ q * J) : ℕ) ≤
        (n + 2 * L * J) * (J + 2 ^ q) := by
      rw [← mul_assoc]; exact hcount
    exact_mod_cast this
  exact mul_le_mul_of_nonneg_right hc (hf β)

/-- The pumped value identity of proof Section 2:
`R val(w^m) + val(w) = 2^(Lm) val(w)` with `R = 2^L - 1`, `L = |w|`. -/
theorem wval_pow_identity (w : List Bool) (m : ℕ) :
    (2 ^ w.length - 1) * wval (List.replicate m w).flatten + wval w =
      2 ^ (w.length * m) * wval w := by
  rw [wval_replicate_flatten]
  have hg := geom_sum_two_pow_mul w.length m
  have e1 : ∑ q ∈ Finset.range m, 2 ^ (q * w.length) =
      ∑ q ∈ Finset.range m, (2 ^ w.length) ^ q := by
    refine Finset.sum_congr rfl fun q _ => ?_
    rw [← pow_mul, mul_comm]
  rw [e1]
  have h1 : 1 ≤ (2 ^ w.length) ^ m := Nat.one_le_pow _ _ (by positivity)
  calc (2 ^ w.length - 1) * (wval w * ∑ q ∈ Finset.range m, (2 ^ w.length) ^ q) + wval w
      = wval w * ((∑ q ∈ Finset.range m, (2 ^ w.length) ^ q) * (2 ^ w.length - 1)) + wval w := by
        ring
    _ = wval w * ((2 ^ w.length) ^ m - 1) + wval w := by rw [hg]
    _ = wval w * (2 ^ w.length) ^ m := by
        rw [Nat.mul_sub, mul_one]
        have : wval w ≤ wval w * (2 ^ w.length) ^ m := Nat.le_mul_of_pos_right _ (by positivity)
        omega
    _ = 2 ^ (w.length * m) * wval w := by rw [pow_mul]; ring

end DigitFrequency

/-! ## Components and their products (proof Section 3) -/

section Components

variable (N0 N1 : Matrix (Fin k) (Fin k) ℕ) (u c : Fin k → ℕ)

/-- The entry sum of a natural matrix. -/
def nsum (A : Matrix (Fin k) (Fin k) ℕ) : ℕ :=
  ∑ i, ∑ j, A i j

theorem le_nsum (A : Matrix (Fin k) (Fin k) ℕ) (i j : Fin k) : A i j ≤ nsum A := by
  unfold nsum
  calc A i j ≤ ∑ j', A i j' :=
        Finset.single_le_sum (f := fun j' => A i j') (fun _ _ => Nat.zero_le _) (Finset.mem_univ j)
    _ ≤ ∑ i', ∑ j', A i' j' :=
        Finset.single_le_sum (f := fun i' => ∑ j', A i' j') (fun _ _ => Nat.zero_le _)
          (Finset.mem_univ i)

theorem nsum_mul_le (A B : Matrix (Fin k) (Fin k) ℕ) : nsum (A * B) ≤ nsum A * nsum B := by
  unfold nsum
  have hrow : ∀ l, ∑ j, B l j ≤ ∑ l', ∑ j, B l' j := fun l =>
    Finset.single_le_sum (f := fun l' => ∑ j, B l' j) (fun _ _ => Nat.zero_le _)
      (Finset.mem_univ l)
  calc ∑ i, ∑ j, (A * B) i j = ∑ i, ∑ l, A i l * ∑ j, B l j := by
        refine Finset.sum_congr rfl fun i _ => ?_
        simp only [Matrix.mul_apply]
        rw [Finset.sum_comm]
        simp [Finset.mul_sum]
    _ ≤ ∑ i, ∑ l, A i l * ∑ l', ∑ j, B l' j :=
        Finset.sum_le_sum fun i _ => Finset.sum_le_sum fun l _ => Nat.mul_le_mul_left _ (hrow l)
    _ = (∑ i, ∑ l, A i l) * ∑ l', ∑ j, B l' j := by simp [Finset.sum_mul]

theorem inComp_of_inComp {i0 i j : Fin k} (hi : InComp N0 N1 i0 i) (hj : InComp N0 N1 i0 j) :
    InComp N0 N1 i j :=
  ⟨reach_trans N0 N1 hi.2 hj.1, reach_trans N0 N1 hj.2 hi.1⟩

/-- The products restricted to the component of `i0`. -/
noncomputable def compMat (i0 : Fin k) (x : List Bool) : Matrix (Fin k) (Fin k) ℕ :=
  fun i j => by
    classical
    exact if InComp N0 N1 i0 i ∧ InComp N0 N1 i0 j then wordMat N0 N1 x i j else 0

theorem compMat_apply_of {i0 i j : Fin k} (hi : InComp N0 N1 i0 i) (hj : InComp N0 N1 i0 j)
    (x : List Bool) : compMat N0 N1 i0 x i j = wordMat N0 N1 x i j := by
  simp [compMat, hi, hj]

/-- Inside a component the restricted products are multiplicative: a
path between two indices of the component stays in it. -/
theorem compMat_append (i0 : Fin k) (x y : List Bool) :
    compMat N0 N1 i0 (x ++ y) = compMat N0 N1 i0 x * compMat N0 N1 i0 y := by
  classical
  ext i j
  simp only [compMat, Matrix.mul_apply, wordMat_append]
  by_cases hi : InComp N0 N1 i0 i
  · by_cases hj : InComp N0 N1 i0 j
    · simp only [hi, hj, true_and, and_true, and_self, ↓reduceIte]
      refine Finset.sum_congr rfl fun l _ => ?_
      by_cases hl : InComp N0 N1 i0 l
      · simp only [hl, ↓reduceIte]
      · simp only [hl, ↓reduceIte, mul_zero]
        by_contra hne
        obtain ⟨h1, h2⟩ := Nat.mul_ne_zero_iff.mp hne
        exact hl ⟨reach_trans N0 N1 hi.1 ⟨x, Nat.pos_of_ne_zero h1⟩,
          reach_trans N0 N1 ⟨y, Nat.pos_of_ne_zero h2⟩ hj.2⟩
    · simp [hj]
  · simp [hi]

theorem one_le_nsum_compMat_nil (i0 : Fin k) : 1 ≤ nsum (compMat N0 N1 i0 []) := by
  have h : compMat N0 N1 i0 [] i0 i0 = 1 := by
    rw [compMat_apply_of N0 N1 ⟨reach_refl N0 N1 i0, reach_refl N0 N1 i0⟩
      ⟨reach_refl N0 N1 i0, reach_refl N0 N1 i0⟩, wordMat_nil, Matrix.one_apply_eq]
  exact h ▸ le_nsum _ i0 i0

/-- The return-word bound summed over a component: `‖N_x^S‖ ≤ C G^|x|`. -/
theorem compMat_le_rate {G : ℝ} (hG : IsDiagRate N0 N1 u c G) :
    ∃ C : ℝ, 1 ≤ C ∧ ∀ i0 : Fin k, Relevant N0 N1 u c i0 → ∀ x : List Bool,
      (nsum (compMat N0 N1 i0 x) : ℝ) ≤ C * G ^ x.length := by
  classical
  obtain ⟨C1, hC1, hcomp⟩ := inComp_le_rate N0 N1 u c hG
  refine ⟨max 1 (k * k * C1), le_max_left _ _, fun i0 hi0 x => ?_⟩
  have hG0 : 0 ≤ G ^ x.length := pow_nonneg (by linarith [hG.1]) _
  have hentry : ∀ i j, (compMat N0 N1 i0 x i j : ℝ) ≤ C1 * G ^ x.length := by
    intro i j
    by_cases h : InComp N0 N1 i0 i ∧ InComp N0 N1 i0 j
    · rw [compMat_apply_of N0 N1 h.1 h.2]
      exact hcomp i j (relevant_of_reach N0 N1 u c hi0 hi0 h.1.1 h.1.2)
        (inComp_of_inComp N0 N1 h.1 h.2) x
    · have : compMat N0 N1 i0 x i j = 0 := by simp [compMat, h]
      rw [this, Nat.cast_zero]
      positivity
  calc (nsum (compMat N0 N1 i0 x) : ℝ) = ∑ i, ∑ j, (compMat N0 N1 i0 x i j : ℝ) := by
        simp [nsum]
    _ ≤ ∑ _i : Fin k, ∑ _j : Fin k, C1 * G ^ x.length :=
        Finset.sum_le_sum fun i _ => Finset.sum_le_sum fun j _ => hentry i j
    _ = k * k * C1 * G ^ x.length := by simp [Finset.sum_const, Finset.card_univ]; ring
    _ ≤ max 1 (k * k * C1) * G ^ x.length := mul_le_mul_of_nonneg_right (le_max_right _ _) hG0

/-- Proof Section 3: if no component has a uniform lower bound, one
word `z` contracts every component by `1/(4C)` relative to `G^|z|`,
with `G^|z| ≥ 2`. -/
theorem exists_contracting_word {G C : ℝ} (hG : 1 < G) (hC : 1 ≤ C) {z1 : Fin k}
    (hz1 : Relevant N0 N1 u c z1)
    (hup : ∀ i0 : Fin k, Relevant N0 N1 u c i0 → ∀ x : List Bool,
      (nsum (compMat N0 N1 i0 x) : ℝ) ≤ C * G ^ x.length)
    (hno : ∀ i0 : Fin k, Relevant N0 N1 u c i0 → ∀ c0 : ℝ, 0 < c0 →
      ∃ x : List Bool, (nsum (compMat N0 N1 i0 x) : ℝ) < c0 * G ^ x.length) :
    ∃ z : List Bool, 1 ≤ z.length ∧ 2 ≤ G ^ z.length ∧
      ∀ i0 : Fin k, Relevant N0 N1 u c i0 →
        (nsum (compMat N0 N1 i0 z) : ℝ) ≤ G ^ z.length / (4 * C) := by
  classical
  have hG0 : 0 < G := by linarith
  set c0 : ℝ := 1 / (4 * C ^ 3)
  have hc0 : 0 < c0 := by positivity
  have hyf : ∀ i0 : Fin k, ∃ y : List Bool, Relevant N0 N1 u c i0 →
      (nsum (compMat N0 N1 i0 y) : ℝ) < c0 * G ^ y.length := by
    intro i0
    by_cases h : Relevant N0 N1 u c i0
    · obtain ⟨y, hy⟩ := hno i0 h c0 hc0
      exact ⟨y, fun _ => hy⟩
    · exact ⟨[], fun h' => absurd h' h⟩
  choose yf hyf using hyf
  set z1' := ((List.finRange k).map yf).flatten
  have hsplit : ∀ i0, ∃ p s, z1' = p ++ yf i0 ++ s := by
    intro i0
    obtain ⟨s, t, hst⟩ := List.append_of_mem (List.mem_finRange i0)
    refine ⟨(s.map yf).flatten, (t.map yf).flatten, ?_⟩
    simp [z1', hst, List.map_append, List.flatten_append]
  have hsmall : ∀ i0, Relevant N0 N1 u c i0 →
      (nsum (compMat N0 N1 i0 z1') : ℝ) ≤ G ^ z1'.length / (4 * C) := by
    intro i0 hi0
    obtain ⟨p, s, hps⟩ := hsplit i0
    have h1 := hup i0 hi0 p
    have h2 := (hyf i0 hi0).le
    have h3 := hup i0 hi0 s
    have hm : nsum (compMat N0 N1 i0 z1') ≤ nsum (compMat N0 N1 i0 p) *
        nsum (compMat N0 N1 i0 (yf i0)) * nsum (compMat N0 N1 i0 s) := by
      rw [hps, compMat_append, compMat_append]
      exact (nsum_mul_le _ _).trans (Nat.mul_le_mul_right _ (nsum_mul_le _ _))
    have hm' : (nsum (compMat N0 N1 i0 z1') : ℝ) ≤ (nsum (compMat N0 N1 i0 p) : ℝ) *
        nsum (compMat N0 N1 i0 (yf i0)) * nsum (compMat N0 N1 i0 s) := by exact_mod_cast hm
    have hlen : z1'.length = p.length + (yf i0).length + s.length := by
      rw [hps, List.length_append, List.length_append]
    calc (nsum (compMat N0 N1 i0 z1') : ℝ)
        ≤ (C * G ^ p.length) * (c0 * G ^ (yf i0).length) * (C * G ^ s.length) := by
          refine hm'.trans (mul_le_mul (mul_le_mul h1 h2 (Nat.cast_nonneg _) (by positivity)) h3
            (Nat.cast_nonneg _) (by positivity))
      _ = G ^ z1'.length / (4 * C) := by
          rw [hlen, pow_add, pow_add]
          simp only [c0]
          field_simp
  have hlen1 : 1 ≤ z1'.length := by
    obtain ⟨p, s, hps⟩ := hsplit z1
    have hy1 : 1 ≤ (yf z1).length := by
      by_contra h0
      have hnil : yf z1 = [] := List.eq_nil_of_length_eq_zero (by omega)
      have h1 := hyf z1 hz1
      rw [hnil] at h1
      have h2 : (1 : ℝ) ≤ nsum (compMat N0 N1 z1 []) := by
        exact_mod_cast one_le_nsum_compMat_nil N0 N1 z1
      have h3 : c0 ≤ 1 := by
        simp only [c0]
        rw [div_le_one (by positivity)]
        have : 1 ≤ C ^ 3 := one_le_pow₀ hC
        linarith
      simp only [List.length_nil, pow_zero, mul_one] at h1
      linarith
    rw [hps, List.length_append, List.length_append]
    omega
  have hgt : 1 < G ^ z1'.length := one_lt_pow₀ hG (by omega)
  obtain ⟨p, hp⟩ := pow_unbounded_of_one_lt 2 hgt
  have hp1 : 1 ≤ p := by
    by_contra h
    have : p = 0 := by omega
    rw [this, pow_zero] at hp
    norm_num at hp
  set a : ℝ := G ^ z1'.length / (4 * C)
  have ha : 0 ≤ a := by positivity
  have key : ∀ i0, Relevant N0 N1 u c i0 → ∀ n, 1 ≤ n →
      (nsum (compMat N0 N1 i0 (List.replicate n z1').flatten) : ℝ) ≤ a ^ n := by
    intro i0 hi0 n hn
    induction n with
    | zero => omega
    | succ n ih =>
      rcases Nat.eq_zero_or_pos n with h | h
      · rw [h]; simpa using hsmall i0 hi0
      · rw [List.replicate_succ, List.flatten_cons, compMat_append, pow_succ']
        have hm : (nsum (compMat N0 N1 i0 z1' *
            compMat N0 N1 i0 (List.replicate n z1').flatten) : ℝ) ≤
              (nsum (compMat N0 N1 i0 z1') : ℝ) *
                nsum (compMat N0 N1 i0 (List.replicate n z1').flatten) := by
          exact_mod_cast nsum_mul_le _ _
        exact hm.trans (mul_le_mul (hsmall i0 hi0) (ih h) (Nat.cast_nonneg _) ha)
  refine ⟨(List.replicate p z1').flatten, ?_, ?_, fun i0 hi0 => ?_⟩
  · rw [length_replicate_flatten]; nlinarith
  · rw [length_replicate_flatten, mul_comm, pow_mul]; exact hp.le
  · refine (key i0 hi0 p hp1).trans ?_
    rw [length_replicate_flatten, mul_comm p, pow_mul]
    simp only [a]
    rw [div_pow]
    have h4 : 4 * C ≤ (4 * C) ^ p := by
      calc 4 * C = (4 * C) ^ 1 := (pow_one _).symm
        _ ≤ (4 * C) ^ p := pow_le_pow_right₀ (by linarith) hp1
    exact div_le_div_of_nonneg_left (by positivity) (by positivity) h4

/-- `flat q x`: the digit word of a block word, each block written on
`q` digits. -/
def flat (q : ℕ) (x : List ℕ) : List Bool :=
  (x.map (toWord q)).flatten

theorem flat_nil (q : ℕ) : flat q [] = [] := rfl

theorem flat_cons (q a : ℕ) (x : List ℕ) : flat q (a :: x) = toWord q a ++ flat q x := rfl

theorem length_flat (q : ℕ) (x : List ℕ) : (flat q x).length = q * x.length := by
  induction x with
  | nil => rfl
  | cons a x ih => rw [flat_cons, List.length_append, ih, length_toWord, List.length_cons]; ring

theorem toWord_wval (z : List Bool) : toWord z.length (wval z) = z := by
  induction z using List.reverseRecOn with
  | nil => rfl
  | append_singleton z b ih =>
    rw [List.length_append, List.length_singleton, toWord, wval_append, List.length_singleton,
      pow_one]
    have h1 : wval [b] = cond b 1 0 := by cases b <;> rfl
    rw [h1]
    have h2 : (wval z * 2 + cond b 1 0) / 2 = wval z := by cases b <;> simp; omega
    have h3 : ((wval z * 2 + cond b 1 0) % 2 == 1) = b := by cases b <;> simp
    rw [h2, h3, ih]

/-- The in-component bound along a block word: every block equal to `z`
contracts by `1/2` (proof Section 3, factoring at the occurrences). -/
theorem compMat_blocks_le {G C : ℝ} (hG : 1 ≤ G) (hC : 1 ≤ C) {i0 : Fin k}
    (hup : ∀ x : List Bool, (nsum (compMat N0 N1 i0 x) : ℝ) ≤ C * G ^ x.length)
    {z : List Bool} (hz : (nsum (compMat N0 N1 i0 z) : ℝ) ≤ G ^ z.length / (4 * C))
    (x : List ℕ) (y : List Bool) :
    (nsum (compMat N0 N1 i0 (y ++ flat z.length x)) : ℝ) ≤
      C * G ^ (y.length + z.length * x.length) * (1 / 2) ^ x.count (wval z) := by
  have hG0 : 0 < G := by linarith
  induction x generalizing y with
  | nil => simpa [flat_nil] using hup y
  | cons a x ih =>
    rw [flat_cons]
    by_cases ha : a = wval z
    · subst ha
      rw [toWord_wval, ← List.append_assoc, compMat_append, compMat_append]
      have h1 := ih []
      simp only [List.nil_append, List.length_nil, zero_add] at h1
      have hm : (nsum (compMat N0 N1 i0 y * compMat N0 N1 i0 z * compMat N0 N1 i0 (flat z.length x))
          : ℝ) ≤ (nsum (compMat N0 N1 i0 y) : ℝ) * nsum (compMat N0 N1 i0 z) *
            nsum (compMat N0 N1 i0 (flat z.length x)) := by
        exact_mod_cast (nsum_mul_le _ _).trans (Nat.mul_le_mul_right _ (nsum_mul_le _ _))
      have hc : (List.count (wval z) (wval z :: x)) = List.count (wval z) x + 1 := by simp
      rw [hc]
      calc _ ≤ _ := hm
        _ ≤ (C * G ^ y.length) * (G ^ z.length / (4 * C)) *
              (C * G ^ (z.length * x.length) * (1 / 2) ^ x.count (wval z)) :=
            mul_le_mul (mul_le_mul (hup y) hz (Nat.cast_nonneg _) (by positivity)) h1
              (Nat.cast_nonneg _) (by positivity)
        _ = C / 2 * (G ^ y.length * G ^ z.length * G ^ (z.length * x.length)) *
              (1 / 2) ^ (x.count (wval z) + 1) := by
            field_simp
            ring
        _ ≤ C * (G ^ y.length * G ^ z.length * G ^ (z.length * x.length)) *
              (1 / 2) ^ (x.count (wval z) + 1) := by
            gcongr
            linarith
        _ = C * G ^ (y.length + z.length * (x.length + 1)) * (1 / 2) ^ (x.count (wval z) + 1) := by
            rw [← pow_add, ← pow_add]; ring_nf
    · rw [← List.append_assoc]
      have h1 := ih (y ++ toWord z.length a)
      rw [List.length_append, length_toWord] at h1
      have hc : List.count (wval z) (a :: x) = List.count (wval z) x := by
        simp [ha]
      rw [hc, List.length_cons]
      calc _ ≤ _ := h1
        _ = _ := by ring_nf

end Components

/-! ## First exit along block words (proof Section 3: crossing components) -/

section BlockExit

variable (M : ℕ → Matrix (Fin k) (Fin k) ℕ)

/-- The product of the block matrices along a block word. -/
def gw (x : List ℕ) : Matrix (Fin k) (Fin k) ℕ :=
  (x.map M).prod

theorem gw_nil : gw M [] = 1 := by simp [gw]

theorem gw_cons (a : ℕ) (x : List ℕ) : gw M (a :: x) = M a * gw M x := by simp [gw]

theorem gw_append (x y : List ℕ) : gw M (x ++ y) = gw M x * gw M y := by
  simp [gw, List.prod_append]

theorem gw_snoc_apply (x : List ℕ) (a : ℕ) (i j : Fin k) :
    gw M (x ++ [a]) i j = ∑ m, gw M x i m * M a m j := by
  rw [gw_append, Matrix.mul_apply]
  simp [gw]

/-- The paths of the block word `x` from `i` to `j` that leave `C` at
the block `p`. -/
def gExit (C : Fin k → Prop) [DecidablePred C] (i : Fin k) (x : List ℕ) (p : ℕ) (j : Fin k) :
    ℕ :=
  ∑ l, ∑ l', if C l ∧ ¬ C l' then
    gw M (x.take p) i l * M (x.getD p 0) l l' * gw M (x.drop (p + 1)) l' j else 0

theorem gExit_snoc (C : Fin k → Prop) [DecidablePred C] (i : Fin k) (x : List ℕ) (a : ℕ)
    {p : ℕ} (hp : p < x.length) (j : Fin k) :
    gExit M C i (x ++ [a]) p j = ∑ m, gExit M C i x p m * M a m j := by
  have h1 : (x ++ [a]).take p = x.take p := List.take_append_of_le_length hp.le
  have h2 : (x ++ [a]).getD p 0 = x.getD p 0 := by
    simp [List.getD_eq_getElem?_getD, List.getElem?_append_left hp]
  have h3 : (x ++ [a]).drop (p + 1) = x.drop (p + 1) ++ [a] := List.drop_append_of_le_length hp
  simp only [gExit, h1, h2, h3, gw_snoc_apply, Finset.sum_mul]
  conv_rhs => rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun l _ => ?_
  conv_rhs => rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun l' _ => ?_
  split_ifs
  · rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun m _ => ?_
    ring
  · simp

theorem gExit_last (C : Fin k → Prop) [DecidablePred C] (i : Fin k) (x : List ℕ) (a : ℕ)
    (j : Fin k) (hj : ¬ C j) :
    gExit M C i (x ++ [a]) x.length j =
      ∑ m, if C m then gw M x i m * M a m j else 0 := by
  have h1 : (x ++ [a]).take x.length = x := List.take_left' rfl
  have h2 : (x ++ [a]).getD x.length 0 = a := by simp [List.getD_eq_getElem?_getD]
  have h3 : (x ++ [a]).drop (x.length + 1) = [] := by simp
  simp only [gExit, h1, h2, h3, gw_nil]
  refine Finset.sum_congr rfl fun m _ => ?_
  rw [Finset.sum_eq_single j]
  · by_cases hm : C m <;> simp [hm, hj]
  · intro l' _ hl'
    split_ifs <;> simp [Matrix.one_apply_ne hl']
  · simp

/-- The first-exit inequality along block words. -/
theorem gw_le_exit (C : Fin k → Prop) [DecidablePred C] {i : Fin k} (hi : C i)
    (x : List ℕ) (j : Fin k) :
    gw M x i j ≤ (if C j then gw M x i j else 0) +
      ∑ p ∈ Finset.range x.length, gExit M C i x p j := by
  induction x using List.reverseRecOn generalizing j with
  | nil =>
    by_cases hij : i = j
    · subst hij; simp [hi]
    · simp [gw_nil, Matrix.one_apply_ne hij]
  | append_singleton x a ih =>
    by_cases hj : C j
    · simp only [hj, ite_true]
      exact Nat.le_add_right _ _
    · simp only [hj, ite_false, zero_add]
      rw [List.length_append, List.length_singleton, Finset.sum_range_succ,
        gExit_last M C i x a j hj, gw_snoc_apply]
      rw [Finset.sum_congr rfl (fun p hp => gExit_snoc M C i x a
        (Finset.mem_range.mp hp) j)]
      rw [Finset.sum_comm]
      rw [← Finset.sum_add_distrib]
      refine Finset.sum_le_sum fun m _ => ?_
      by_cases hm : C m
      · simp only [hm, ite_true]
        exact Nat.le_add_left _ _
      · simp only [hm, ite_false, add_zero]
        rw [← Finset.sum_mul]
        have := ih m
        simp only [hm, ite_false, zero_add] at this
        exact Nat.mul_le_mul_right _ this

/-- `l` is reachable from `i` by some block word. -/
def GReach (i l : Fin k) : Prop :=
  ∃ x : List ℕ, 0 < gw M x i l

theorem greach_refl (i : Fin k) : GReach M i i :=
  ⟨[], by simp [gw_nil]⟩

theorem greach_trans {i l j : Fin k} (h1 : GReach M i l) (h2 : GReach M l j) : GReach M i j := by
  obtain ⟨x, hx⟩ := h1
  obtain ⟨y, hy⟩ := h2
  refine ⟨x ++ y, ?_⟩
  rw [gw_append, Matrix.mul_apply]
  exact lt_of_lt_of_le (Nat.mul_pos hx hy)
    (Finset.single_le_sum (f := fun m => gw M x i m * gw M y m j)
      (fun _ _ => Nat.zero_le _) (Finset.mem_univ l))

/-- Mutual reachability by block words. -/
def GInComp (i l : Fin k) : Prop :=
  GReach M i l ∧ GReach M l i

/-- The number of `Rel` indices reachable from `i` by block words. -/
noncomputable def gheight (Rel : Fin k → Prop) (i : Fin k) : ℕ := by
  classical
  exact (Finset.univ.filter fun l => Rel l ∧ GReach M i l).card

theorem gheight_lt (Rel : Fin k → Prop) {i l : Fin k} (hi : Rel i) (hil : GReach M i l)
    (hli : ¬ GReach M l i) : gheight M Rel l < gheight M Rel i := by
  classical
  unfold gheight
  apply Finset.card_lt_card
  refine ⟨fun x hx => ?_, fun hsub => ?_⟩
  · simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hx ⊢
    exact ⟨hx.1, greach_trans M hil hx.2⟩
  · have : i ∈ Finset.univ.filter fun x => Rel x ∧ GReach M l x :=
      hsub (by simp [hi, greach_refl])
    simp only [Finset.mem_filter, Finset.mem_univ, true_and] at this
    exact hli this.2

theorem gheight_le (Rel : Fin k → Prop) (i : Fin k) : gheight M Rel i ≤ k := by
  classical
  unfold gheight
  exact le_trans (Finset.card_filter_le _ _) (by simp)

/-- The level constants `B_0 = 0`, `B_(m+1) = C1 + k^2 β C1 B_m`. -/
noncomputable def gConst (β : ℕ) (C1 : ℝ) : ℕ → ℝ
  | 0 => 0
  | m + 1 => C1 + k * k * β * C1 * gConst β C1 m

theorem gConst_nonneg (β : ℕ) {C1 : ℝ} (hC1 : 0 ≤ C1) (m : ℕ) :
    0 ≤ gConst (k := k) β C1 m := by
  induction m with
  | zero => simp [gConst]
  | succ m ih => rw [gConst]; positivity

theorem eq_take_getD_drop (x : List ℕ) {p : ℕ} (hp : p < x.length) :
    x = x.take p ++ x.getD p 0 :: x.drop (p + 1) := by
  rw [List.getD_eq_getElem _ _ hp, ← List.drop_eq_getElem_cons hp, List.take_append_drop]

/-- Counting component crossings along block words with a weight `φ`
that is supermultiplicative across one block: if every product inside
a component is at most `C1 φ(x)`, every product between `Rel` indices
is at most `B (|x|+1)^m φ(x)`. -/
theorem gweighted_bound (Rel : Fin k → Prop)
    (hRel : ∀ i j m, Rel i → Rel j → GReach M i m → GReach M m j → Rel m)
    {β : ℕ} (hβ : ∀ a i j, M a i j ≤ β) (φ : List ℕ → ℝ) (hφ0 : ∀ x, 0 ≤ φ x)
    (hφ : ∀ x a y, φ x * φ y ≤ φ (x ++ a :: y)) {C1 : ℝ} (hC1 : 0 ≤ C1)
    (hcomp : ∀ i l, Rel i → GInComp M i l → ∀ x, (gw M x i l : ℝ) ≤ C1 * φ x) (m : ℕ) :
    ∀ i, Rel i → gheight M Rel i ≤ m → ∀ j, Rel j → ∀ x : List ℕ,
      (gw M x i j : ℝ) ≤ gConst (k := k) β C1 m * ((x.length : ℝ) + 1) ^ m * φ x := by
  classical
  induction m with
  | zero =>
    intro i hi hh
    exfalso
    have : 0 < gheight M Rel i := by
      unfold gheight
      exact Finset.card_pos.mpr ⟨i, by simp [hi, greach_refl]⟩
    omega
  | succ m ih =>
    intro i hi hh j hj x
    set n := x.length
    set Bm := gConst (k := k) β C1 m
    have hBm : 0 ≤ Bm := gConst_nonneg β hC1 m
    have hφx := hφ0 x
    have hex := gw_le_exit M (GInComp M i) ⟨greach_refl M i, greach_refl M i⟩ x j
    have hexR : (gw M x i j : ℝ) ≤
        ((if GInComp M i j then gw M x i j else 0 : ℕ) : ℝ) +
          ∑ p ∈ Finset.range n, (gExit M (GInComp M i) i x p j : ℝ) := by
      exact_mod_cast hex
    have hfirst : ((if GInComp M i j then gw M x i j else 0 : ℕ) : ℝ) ≤ C1 * φ x := by
      split_ifs with hij
      · exact hcomp i j hi hij x
      · simp only [Nat.cast_zero]; positivity
    have hterm : ∀ p ∈ Finset.range n, (gExit M (GInComp M i) i x p j : ℝ) ≤
        k * k * (C1 * β * (Bm * ((n : ℝ) + 1) ^ m * φ x)) := by
      intro p hp
      have hp' : p < n := Finset.mem_range.mp hp
      have hφs : φ (x.take p) * φ (x.drop (p + 1)) ≤ φ x := by
        have := hφ (x.take p) (x.getD p 0) (x.drop (p + 1))
        rwa [← eq_take_getD_drop x hp'] at this
      unfold gExit
      push_cast
      have hk : ∑ _l : Fin k, ∑ _l' : Fin k, C1 * β * (Bm * ((n : ℝ) + 1) ^ m * φ x) =
          k * k * (C1 * β * (Bm * ((n : ℝ) + 1) ^ m * φ x)) := by
        simp [Finset.sum_const, Finset.card_univ, Fintype.card_fin]; ring
      rw [← hk]
      refine Finset.sum_le_sum fun l _ => Finset.sum_le_sum fun l' _ => ?_
      split_ifs with hll
      · set A := gw M (x.take p) i l
        set L := M (x.getD p 0) l l'
        set D := gw M (x.drop (p + 1)) l' j
        by_cases hz : A * L * D = 0
        · have : ((A : ℝ) * L * D) = 0 := by exact_mod_cast hz
          rw [this]; positivity
        have hL : 0 < L := Nat.pos_of_ne_zero fun h => hz (by rw [h]; simp)
        have hD : 0 < D := Nat.pos_of_ne_zero fun h => hz (by rw [h]; simp)
        have hA1 : (A : ℝ) ≤ C1 * φ (x.take p) := hcomp i l hi hll.1 (x.take p)
        have hL1 : (L : ℝ) ≤ β := by exact_mod_cast hβ _ _ _
        have hreach : GReach M i l' :=
          greach_trans M hll.1.1 ⟨[x.getD p 0], by
            rw [gw_cons, gw_nil, Matrix.mul_one]; exact hL⟩
        have hnot : ¬ GReach M l' i := fun h => hll.2 ⟨hreach, h⟩
        have hl'r : Rel l' := hRel i j l' hi hj hreach ⟨_, hD⟩
        have hlt := gheight_lt M Rel hi hreach hnot
        have hD1 := ih l' hl'r (by omega) j hj (x.drop (p + 1))
        rw [List.length_drop] at hD1
        have hlen : ((x.length - (p + 1) : ℕ) : ℝ) + 1 ≤ (n : ℝ) + 1 := by
          have : ((x.length - (p + 1) : ℕ) : ℝ) ≤ n := by exact_mod_cast Nat.sub_le _ (p + 1)
          linarith
        have hD2 : (D : ℝ) ≤ Bm * ((n : ℝ) + 1) ^ m * φ (x.drop (p + 1)) :=
          hD1.trans (mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left
            (pow_le_pow_left₀ (by positivity) hlen m) hBm) (hφ0 _))
        have hφt := hφ0 (x.take p)
        calc (A : ℝ) * L * D
            ≤ (C1 * φ (x.take p)) * β * (Bm * ((n : ℝ) + 1) ^ m * φ (x.drop (p + 1))) :=
              mul_le_mul (mul_le_mul hA1 hL1 (Nat.cast_nonneg _) (by positivity)) hD2
                (Nat.cast_nonneg _) (by positivity)
          _ = C1 * β * (Bm * ((n : ℝ) + 1) ^ m * (φ (x.take p) * φ (x.drop (p + 1)))) := by ring
          _ ≤ C1 * β * (Bm * ((n : ℝ) + 1) ^ m * φ x) := by gcongr
      · positivity
    have hsum := Finset.sum_le_sum hterm
    rw [Finset.sum_const, Finset.card_range, nsmul_eq_mul] at hsum
    have hn1 : (1 : ℝ) ≤ ((n : ℝ) + 1) ^ (m + 1) :=
      one_le_pow₀ (by linarith [n.cast_nonneg (α := ℝ)])
    have hn2 : (n : ℝ) * ((n : ℝ) + 1) ^ m ≤ ((n : ℝ) + 1) ^ (m + 1) := by
      rw [pow_succ]
      have : (0 : ℝ) ≤ ((n : ℝ) + 1) ^ m := by positivity
      nlinarith
    calc (gw M x i j : ℝ)
        ≤ C1 * φ x + n * (k * k * (C1 * β * (Bm * ((n : ℝ) + 1) ^ m * φ x))) :=
          le_trans hexR (add_le_add hfirst hsum)
      _ = (C1 + k * k * β * C1 * Bm * ((n : ℝ) * ((n : ℝ) + 1) ^ m)) * φ x := by ring
      _ ≤ (C1 * ((n : ℝ) + 1) ^ (m + 1) + k * k * β * C1 * Bm * ((n : ℝ) + 1) ^ (m + 1)) *
            φ x := by
          refine mul_le_mul_of_nonneg_right (add_le_add (by nlinarith) ?_) hφx
          exact mul_le_mul_of_nonneg_left hn2 (by positivity)
      _ = gConst (k := k) β C1 (m + 1) * ((n : ℝ) + 1) ^ (m + 1) * φ x := by
          rw [gConst]; ring

end BlockExit

/-! ## Products along block words with contracting blocks -/

section Blocks

variable (N0 N1 : Matrix (Fin k) (Fin k) ℕ) (u c : Fin k → ℕ)

theorem gw_toWord (q : ℕ) (x : List ℕ) :
    gw (fun a => wordMat N0 N1 (toWord q a)) x = wordMat N0 N1 (flat q x) := by
  rw [flat, wordMat_flatten, List.map_map]
  rfl

/-- Proof Section 3: with a contracting word `z`, every product along a
block word of `|x|` blocks is at most `B (|x|+1)^k G^(q|x|) 2^(-K_z(x))`,
`K_z(x)` the number of blocks equal to `z`. -/
theorem blocks_le {G C : ℝ} (hG1 : 1 ≤ G) (hC : 1 ≤ C)
    (hup : ∀ i0 : Fin k, Relevant N0 N1 u c i0 → ∀ x : List Bool,
      (nsum (compMat N0 N1 i0 x) : ℝ) ≤ C * G ^ x.length)
    {z : List Bool} (hz2 : 2 ≤ G ^ z.length)
    (hz : ∀ i0 : Fin k, Relevant N0 N1 u c i0 →
      (nsum (compMat N0 N1 i0 z) : ℝ) ≤ G ^ z.length / (4 * C)) :
    ∃ B : ℝ, 0 ≤ B ∧ ∀ i j : Fin k, Relevant N0 N1 u c i → Relevant N0 N1 u c j →
      ∀ x : List ℕ, (wordMat N0 N1 (flat z.length x) i j : ℝ) ≤
        B * ((x.length : ℝ) + 1) ^ k *
          (G ^ (z.length * x.length) * (1 / 2) ^ x.count (wval z)) := by
  classical
  set q := z.length
  set M : ℕ → Matrix (Fin k) (Fin k) ℕ := fun a => wordMat N0 N1 (toWord q a)
  have hG0 : 0 < G := by linarith
  set φ : List ℕ → ℝ := fun x => G ^ (q * x.length) * (1 / 2) ^ x.count (wval z)
  have hφ0 : ∀ x, 0 ≤ φ x := fun x => by positivity
  have hφ : ∀ x a y, φ x * φ y ≤ φ (x ++ a :: y) := by
    intro x a y
    simp only [φ]
    have hc : (x ++ a :: y).count (wval z) ≤ x.count (wval z) + y.count (wval z) + 1 := by
      rw [List.count_append, List.count_cons]
      split_ifs <;> omega
    have hl : q * (x ++ a :: y).length = q * x.length + q * y.length + q := by
      rw [List.length_append, List.length_cons]; ring
    rw [hl, pow_add, pow_add]
    have h2 : (1 / 2 : ℝ) ^ (x.count (wval z) + y.count (wval z) + 1) ≤
        (1 / 2) ^ (x ++ a :: y).count (wval z) :=
      pow_le_pow_of_le_one (by norm_num) (by norm_num) hc
    rw [pow_add, pow_add, pow_one] at h2
    have h3 : 0 ≤ G ^ (q * x.length) * G ^ (q * y.length) := by positivity
    calc G ^ (q * x.length) * (1 / 2) ^ x.count (wval z) *
          (G ^ (q * y.length) * (1 / 2) ^ y.count (wval z))
        = G ^ (q * x.length) * G ^ (q * y.length) * 1 *
            ((1 / 2) ^ x.count (wval z) * (1 / 2) ^ y.count (wval z)) := by ring
      _ ≤ G ^ (q * x.length) * G ^ (q * y.length) * (G ^ q * (1 / 2)) *
            ((1 / 2) ^ x.count (wval z) * (1 / 2) ^ y.count (wval z)) := by
          gcongr
          linarith
      _ = G ^ (q * x.length) * G ^ (q * y.length) * G ^ q *
            ((1 / 2) ^ x.count (wval z) * (1 / 2) ^ y.count (wval z) * (1 / 2)) := by ring
      _ ≤ G ^ (q * x.length) * G ^ (q * y.length) * G ^ q *
            (1 / 2) ^ (x ++ a :: y).count (wval z) := by gcongr
  have hgw : ∀ x, gw M x = wordMat N0 N1 (flat q x) := gw_toWord N0 N1 q
  have hreach : ∀ i l, GReach M i l → Reach N0 N1 i l := by
    rintro i l ⟨x, hx⟩
    rw [hgw] at hx
    exact ⟨_, hx⟩
  have hRel : ∀ i j m, Relevant N0 N1 u c i → Relevant N0 N1 u c j → GReach M i m →
      GReach M m j → Relevant N0 N1 u c m := fun i j m hi hj h1 h2 =>
    relevant_of_reach N0 N1 u c hi hj (hreach _ _ h1) (hreach _ _ h2)
  have hβ : ∀ a i j, M a i j ≤ (k * entryBound N0 N1 + 1) ^ q := by
    intro a i j
    have := wordMat_le_pow N0 N1 (toWord q a) i j
    rwa [length_toWord] at this
  have hcomp : ∀ i l, Relevant N0 N1 u c i → GInComp M i l → ∀ x,
      (gw M x i l : ℝ) ≤ C * φ x := by
    intro i l hi hil x
    have hil' : InComp N0 N1 i l := ⟨hreach _ _ hil.1, hreach _ _ hil.2⟩
    have hii : InComp N0 N1 i i := ⟨reach_refl N0 N1 i, reach_refl N0 N1 i⟩
    rw [hgw, ← compMat_apply_of N0 N1 hii hil']
    have h1 := compMat_blocks_le N0 N1 hG1 hC (hup i hi) (hz i hi) x []
    simp only [List.nil_append, List.length_nil, zero_add] at h1
    calc (compMat N0 N1 i (flat q x) i l : ℝ) ≤ nsum (compMat N0 N1 i (flat q x)) := by
          exact_mod_cast le_nsum _ i l
      _ ≤ C * φ x := h1.trans (le_of_eq (by simp only [φ]; ring))
  refine ⟨gConst (k := k) ((k * entryBound N0 N1 + 1) ^ q) C k,
    gConst_nonneg _ (by linarith) k, fun i j hi hj x => ?_⟩
  have := gweighted_bound M (Relevant N0 N1 u c) hRel hβ φ hφ0 hφ (by linarith) hcomp k i hi
    (gheight_le M _ i) j hj x
  rw [hgw] at this
  exact this

end Blocks

/-! ## Guarded backward chains force the maximal rate (proof Section 2) -/

section Bands

variable (N0 N1 : Matrix (Fin k) (Fin k) ℕ) (u c : Fin k → ℕ)

theorem not_isDiagRate_of_lt {G' : ℝ} (h : G' < diagRate N0 N1 u c) :
    ¬ IsDiagRate N0 N1 u c G' := by
  intro hG'
  have : diagRate N0 N1 u c ≤ G' := csInf_le ⟨1, fun G hG => hG.1⟩ hG'
  linarith

/-- A relevant loop `x` at `z` whose weight is close to the rate:
`G^(|x| N) < ((N_x)_zz)^N 2^|x|`. -/
theorem exists_good_loop (hG : 1 < diagRate N0 N1 u c) {N : ℕ} (hN : 1 ≤ N) :
    ∃ (z : Fin k) (x : List Bool), Relevant N0 N1 u c z ∧ 1 ≤ x.length ∧
      diagRate N0 N1 u c ^ (x.length * N) < (wordMat N0 N1 x z z : ℝ) ^ N * 2 ^ x.length := by
  set G := diagRate N0 N1 u c
  have hG0 : 0 < G := by linarith
  have hNr : (0 : ℝ) < N := by exact_mod_cast hN
  set r : ℝ := (2 : ℝ) ^ (-(1 / (N : ℝ)))
  have hr1 : r < 1 := Real.rpow_lt_one_of_one_lt_of_neg (by norm_num) (by
    have : 0 < 1 / (N : ℝ) := by positivity
    linarith)
  have hr0 : 0 < r := Real.rpow_pos_of_pos (by norm_num) _
  set G'' := max 1 (G * r)
  have hlt : G'' < G := max_lt hG (by nlinarith)
  have hnot := not_isDiagRate_of_lt N0 N1 u c hlt
  obtain ⟨z, x, hz, hx⟩ : ∃ (z : Fin k) (x : List Bool), Relevant N0 N1 u c z ∧
      G'' ^ x.length < (wordMat N0 N1 x z z : ℝ) := by
    by_contra hcon
    push Not at hcon
    exact hnot ⟨le_max_left _ _, fun z x hz => hcon z x hz⟩
  have hx1 : 1 ≤ x.length := by
    by_contra h0
    have : x = [] := List.eq_nil_of_length_eq_zero (by omega)
    subst this
    simp [wordMat_nil] at hx
  have h1 : (G * r) ^ x.length < wordMat N0 N1 x z z :=
    lt_of_le_of_lt (pow_le_pow_left₀ (by positivity) (le_max_right _ _) _) hx
  have h2 : ((G * r) ^ x.length) ^ N < (wordMat N0 N1 x z z : ℝ) ^ N :=
    pow_lt_pow_left₀ h1 (by positivity) (by omega)
  have hrN : r ^ (x.length * N) * 2 ^ x.length = 1 := by
    simp only [r]
    rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]
    have : -(1 / (N : ℝ)) * ((x.length * N : ℕ) : ℝ) = -(x.length : ℝ) := by
      push_cast; field_simp
    rw [this, Real.rpow_neg (by norm_num), Real.rpow_natCast, inv_mul_cancel₀ (by positivity)]
  refine ⟨z, x, hz, hx1, ?_⟩
  calc G ^ (x.length * N) = G ^ (x.length * N) * (r ^ (x.length * N) * 2 ^ x.length) := by
        rw [hrN, mul_one]
    _ = ((G * r) ^ x.length) ^ N * 2 ^ x.length := by
        rw [← pow_mul, mul_pow]; ring
    _ < (wordMat N0 N1 x z z : ℝ) ^ N * 2 ^ x.length := by gcongr

theorem wordMat_pow_diag (x : List Bool) (z : Fin k) (n : ℕ) :
    wordMat N0 N1 x z z ^ n ≤ wordMat N0 N1 (List.replicate n x).flatten z z := by
  induction n with
  | zero => simp [wordMat_nil]
  | succ n ih =>
    rw [List.replicate_succ, List.flatten_cons, wordMat_append, Matrix.mul_apply, pow_succ']
    calc wordMat N0 N1 x z z * wordMat N0 N1 x z z ^ n
        ≤ wordMat N0 N1 x z z * wordMat N0 N1 (List.replicate n x).flatten z z :=
          Nat.mul_le_mul_left _ ih
      _ ≤ _ := Finset.single_le_sum
          (f := fun m => wordMat N0 N1 x z m * wordMat N0 N1 (List.replicate n x).flatten m z)
          (fun _ _ => Nat.zero_le _) (Finset.mem_univ z)

/-- Entrance and exit words transfer an entry of a product to `V`. -/
theorem valueW_ge_entry (win x wout : List Bool) {z1 z2 : Fin k}
    (hin : 1 ≤ (u ᵥ* wordMat N0 N1 win) z1) (hout : 1 ≤ (wordMat N0 N1 wout *ᵥ c) z2) :
    wordMat N0 N1 x z1 z2 ≤ valueW N0 N1 u c (win ++ x ++ wout) := by
  rw [valueW, wordMat_append, wordMat_append, ← Matrix.mulVec_mulVec, ← Matrix.mulVec_mulVec,
    Matrix.dotProduct_mulVec]
  set p := u ᵥ* wordMat N0 N1 win
  set r := wordMat N0 N1 wout *ᵥ c
  have h1 : wordMat N0 N1 x z1 z2 * r z2 ≤ (wordMat N0 N1 x *ᵥ r) z1 := by
    simp only [Matrix.mulVec, dotProduct]
    exact Finset.single_le_sum (f := fun j => wordMat N0 N1 x z1 j * r j)
      (fun _ _ => Nat.zero_le _) (Finset.mem_univ z2)
  have h2 : p z1 * (wordMat N0 N1 x *ᵥ r) z1 ≤ p ⬝ᵥ (wordMat N0 N1 x *ᵥ r) := by
    simp only [dotProduct]
    exact Finset.single_le_sum (f := fun i => p i * (wordMat N0 N1 x *ᵥ r) i)
      (fun _ _ => Nat.zero_le _) (Finset.mem_univ z1)
  calc wordMat N0 N1 x z1 z2 ≤ wordMat N0 N1 x z1 z2 * r z2 := Nat.le_mul_of_pos_right _ hout
    _ ≤ (wordMat N0 N1 x *ᵥ r) z1 := h1
    _ ≤ p z1 * (wordMat N0 N1 x *ᵥ r) z1 := Nat.le_mul_of_pos_left _ hin
    _ ≤ _ := h2

/-- The upper bound on `V` of a word in three bands: fixed outer bands
and a middle band bounded between relevant indices. -/
theorem valueW_le_three (x1 x2 x3 : List Bool) {Bd : ℝ} (hBd : 0 ≤ Bd)
    (hmid : ∀ a b : Fin k, Relevant N0 N1 u c a → Relevant N0 N1 u c b →
      (wordMat N0 N1 x2 a b : ℝ) ≤ Bd) :
    (valueW N0 N1 u c (x1 ++ x2 ++ x3) : ℝ) ≤
      (∑ i, (u i : ℝ)) * (∑ j, (c j : ℝ)) * (k * k) *
        ((k * entryBound N0 N1 + 1 : ℕ) : ℝ) ^ (x1.length + x3.length) * Bd := by
  classical
  set E : ℝ := ((k * entryBound N0 N1 + 1 : ℕ) : ℝ)
  set T : ℝ := k * k * (E ^ x1.length * Bd * E ^ x3.length)
  have hT : 0 ≤ T := by positivity
  have hentry : ∀ i j, 0 < u i → 0 < c j →
      (wordMat N0 N1 (x1 ++ x2 ++ x3) i j : ℝ) ≤ T := by
    intro i j hu hc
    have hiF : ReachedFrom N0 N1 u i := ⟨[], by simpa [wordMat_nil] using hu⟩
    have hjT : ReachesTo N0 N1 c j := ⟨[], by simpa [wordMat_nil] using hc⟩
    rw [wordMat_append, wordMat_append]
    simp only [Matrix.mul_apply]
    push_cast
    have hT' : T = ∑ _b : Fin k, ∑ _a : Fin k, E ^ x1.length * Bd * E ^ x3.length := by
      simp [T, Finset.sum_const, Finset.card_univ]; ring
    rw [hT']
    refine Finset.sum_le_sum fun b _ => ?_
    rw [Finset.sum_mul]
    refine Finset.sum_le_sum fun a _ => ?_
    by_cases hz : wordMat N0 N1 x1 i a * wordMat N0 N1 x2 a b * wordMat N0 N1 x3 b j = 0
    · have : ((wordMat N0 N1 x1 i a : ℝ) * wordMat N0 N1 x2 a b * wordMat N0 N1 x3 b j) = 0 := by
        exact_mod_cast hz
      rw [this]; positivity
    obtain ⟨h12, h3⟩ := Nat.mul_ne_zero_iff.mp hz
    obtain ⟨h1, h2⟩ := Nat.mul_ne_zero_iff.mp h12
    have haF := reachedFrom_step N0 N1 u hiF (Nat.pos_of_ne_zero h1)
    have hbT := reachesTo_step N0 N1 c hjT (Nat.pos_of_ne_zero h3)
    have ha : Relevant N0 N1 u c a := ⟨haF, reachesTo_step N0 N1 c hbT (Nat.pos_of_ne_zero h2)⟩
    have hb : Relevant N0 N1 u c b := ⟨reachedFrom_step N0 N1 u haF (Nat.pos_of_ne_zero h2), hbT⟩
    have e1 : (wordMat N0 N1 x1 i a : ℝ) ≤ E ^ x1.length := by
      simp only [E]; exact_mod_cast wordMat_le_pow N0 N1 x1 i a
    have e3 : (wordMat N0 N1 x3 b j : ℝ) ≤ E ^ x3.length := by
      simp only [E]; exact_mod_cast wordMat_le_pow N0 N1 x3 b j
    exact mul_le_mul (mul_le_mul e1 (hmid a b ha hb) (Nat.cast_nonneg _) (by positivity)) e3
      (Nat.cast_nonneg _) (by positivity)
  calc (valueW N0 N1 u c (x1 ++ x2 ++ x3) : ℝ)
      = ∑ i, ∑ j, (u i : ℝ) * wordMat N0 N1 (x1 ++ x2 ++ x3) i j * c j := by
        simp only [valueW, dotProduct, Matrix.mulVec, Finset.mul_sum]
        push_cast
        refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
        ring
    _ ≤ ∑ i, ∑ j, (u i : ℝ) * T * c j := by
        refine Finset.sum_le_sum fun i _ => Finset.sum_le_sum fun j _ => ?_
        by_cases hu : u i = 0
        · simp [hu]
        by_cases hc : c j = 0
        · simp [hc]
        exact mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left
          (hentry i j (Nat.pos_of_ne_zero hu) (Nat.pos_of_ne_zero hc)) (Nat.cast_nonneg _))
          (Nat.cast_nonneg _)
    _ = (∑ i, (u i : ℝ)) * (∑ j, (c j : ℝ)) * T := by
        rw [Finset.sum_mul_sum]
        simp only [Finset.sum_mul]
        refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
        ring
    _ = _ := by simp only [T]; rw [pow_add]; ring

/-- Proof Section 2, the band construction: pumping a relevant loop `w`
and pulling back `t` selected guarded inverse steps gives numerals whose
middle `|w| m` digits are those of a fixed rational `a'/(3^α b'')`, with
a fixed high band, a low band of length at most `|w_out| + 6t`, and value
at least `((N_w)_zz)^(2t+m)`. -/
theorem band_word {H : ℕ} (hV : Descends (value N0 N1 u c) H)
    (hzero : ∀ n, 1 ≤ n → 3 ∣ n → value N0 N1 u c n = 0)
    {win w wout : List Bool} {z1 : Fin k} (hL : 1 ≤ w.length)
    (hin : 1 ≤ (u ᵥ* wordMat N0 N1 win) z1) (hout : 1 ≤ (wordMat N0 N1 wout *ᵥ c) z1)
    (hD : 1 ≤ wordMat N0 N1 w z1 z1) (t : ℕ)
    (ht : (2 ^ w.length - 1) * numOf win + wval w < 3 ^ t) :
    ∃ (hi : List Bool) (a' b'' α : ℕ), ¬ 3 ∣ a' ∧ ¬ 3 ∣ b'' ∧ b'' ∣ 2 ^ w.length - 1 ∧
      t ≤ α + ((2 ^ w.length - 1) * numOf win + wval w) ∧
      ∀ m : ℕ, H ≤ 2 ^ (w.length * m) → ∃ lo : List Bool, lo.length ≤ wout.length + 6 * t ∧
        wordMat N0 N1 w z1 z1 ^ (2 * t + m) ≤ valueW N0 N1 u c
          (hi ++ toWord (w.length * m) (2 ^ (w.length * m) * a' / (3 ^ α * b'')) ++ lo) := by
  have : Fact (Nat.Prime 3) := ⟨Nat.prime_three⟩
  set L := w.length
  set R := 2 ^ L - 1
  set a := wval w
  set X := R * numOf win + a
  have hR : 1 ≤ R := by
    have : 2 ≤ 2 ^ L := by
      calc 2 = 2 ^ 1 := by norm_num
        _ ≤ 2 ^ L := Nat.pow_le_pow_right (by norm_num) hL
    omega
  have ha : a ≤ R := by
    have h1 : a < 2 ^ L := wval_lt w
    have h2 : R = 2 ^ L - 1 := rfl
    omega
  have hX0 : 0 < X := Nat.add_pos_left (Nat.mul_pos (by omega) (numOf_pos _)) _
  set rep2 := (List.replicate (2 * t) w).flatten
  set Yhi := numOf (win ++ rep2)
  have hYid : R * Yhi + a = 2 ^ (L * (2 * t)) * X := by
    have hp := wval_pow_identity w (2 * t)
    have hl2 : rep2.length = 2 * t * L := length_replicate_flatten w (2 * t)
    simp only [Yhi, numOf_append]
    rw [hl2]
    calc R * (numOf win * 2 ^ (2 * t * L) + wval rep2) + a
        = R * numOf win * 2 ^ (2 * t * L) + (R * wval rep2 + a) := by ring
      _ = _ := by rw [hp]; simp only [X]; ring
  obtain ⟨ν, hν⟩ : ∃ ν, ν = a + R * (Yhi % 3 ^ t) := ⟨_, rfl⟩
  have hkey : 2 ^ (L * (2 * t)) * X = ν + 3 ^ t * (R * (Yhi / 3 ^ t)) := by
    rw [← hYid, hν]
    conv_lhs => rw [← Nat.mod_add_div Yhi (3 ^ t)]
    ring
  have hcop : ∀ s, Nat.Coprime (3 ^ s) (2 ^ (L * (2 * t))) := fun s =>
    Nat.Coprime.pow _ _ (by norm_num)
  have hν3 : ¬ 3 ^ t ∣ ν := by
    intro hd
    have h1 : 3 ^ t ∣ 2 ^ (L * (2 * t)) * X := by
      rw [hkey]; exact dvd_add hd (dvd_mul_right _ _)
    have h2 : 3 ^ t ∣ X := (hcop t).dvd_of_dvd_mul_left h1
    exact absurd (Nat.le_of_dvd hX0 h2) (not_le.mpr ht)
  have hν0 : ν ≠ 0 := by rintro h; exact hν3 (h ▸ dvd_zero _)
  -- strip the powers of 3 from `ν` and `R`
  set s := padicValNat 3 ν
  obtain ⟨ν0, hν0eq⟩ : 3 ^ s ∣ ν := pow_padicValNat_dvd
  have hν03 : ¬ 3 ∣ ν0 := by
    intro h3
    obtain ⟨r, rfl⟩ := h3
    have : 3 ^ (s + 1) ∣ ν := ⟨r, by rw [hν0eq, pow_succ]; ring⟩
    exact pow_succ_padicValNat_not_dvd hν0 this
  have hst : s < t := by
    by_contra h
    exact hν3 (dvd_trans (pow_dvd_pow 3 (by omega)) ⟨ν0, hν0eq⟩)
  have hsX : s ≤ X := by
    have h1 : 3 ^ s ∣ 2 ^ (L * (2 * t)) * X := by
      rw [hkey]
      exact dvd_add ⟨ν0, hν0eq⟩ (dvd_mul_of_dvd_left (pow_dvd_pow 3 hst.le) _)
    have h2 : 3 ^ s ∣ X := (hcop s).dvd_of_dvd_mul_left h1
    exact le_trans (Nat.lt_pow_self (by norm_num)).le (Nat.le_of_dvd hX0 h2)
  set v := padicValNat 3 R
  obtain ⟨R0, hR0⟩ : 3 ^ v ∣ R := pow_padicValNat_dvd
  have hR03 : ¬ 3 ∣ R0 := by
    intro h3
    obtain ⟨r, rfl⟩ := h3
    have : 3 ^ (v + 1) ∣ R := ⟨r, by rw [hR0, pow_succ]; ring⟩
    exact pow_succ_padicValNat_not_dvd (by omega) this
  set α := t - s + v
  -- the high band
  have hYhi : 3 ^ t ≤ Yhi := by
    have h1 : 2 ^ (win ++ rep2).length ≤ Yhi := by
      simp only [Yhi]; rw [numOf_eq]; omega
    have h2 : 2 * t ≤ (win ++ rep2).length := by
      rw [List.length_append, length_replicate_flatten]; nlinarith
    calc 3 ^ t ≤ 4 ^ t := Nat.pow_le_pow_left (by norm_num) t
      _ = 2 ^ (2 * t) := by rw [pow_mul]; norm_num
      _ ≤ 2 ^ (win ++ rep2).length := Nat.pow_le_pow_right (by norm_num) h2
      _ ≤ Yhi := h1
  have hhi1 : 1 ≤ Yhi / 3 ^ t := (Nat.one_le_div_iff (by positivity)).mpr hYhi
  refine ⟨digitsBelowLead (Yhi / 3 ^ t), ν0, R0, α, hν03, hR03, ⟨3 ^ v, by rw [hR0]; ring⟩,
    by omega, fun m hHm => ?_⟩
  set rep := (List.replicate m w).flatten
  have hlenrep : rep.length = L * m := by
    simp only [rep]; rw [length_replicate_flatten]; ring
  set Θ := wval rep
  have hΘ : Θ < 2 ^ (L * m) := by rw [← hlenrep]; exact wval_lt rep
  set Y := wval wout
  have hY : Y < 2 ^ wout.length := wval_lt wout
  -- the pumped numeral and its value
  have hword :
      win ++ (List.replicate (2 * t + m) w).flatten ++ wout = win ++ rep2 ++ rep ++ wout := by
    simp only [rep2, rep, List.replicate_add, List.flatten_append, List.append_assoc]
  have hVy := (wordMat_pow_diag N0 N1 w z1 (2 * t + m)).trans
    (valueW_ge_entry N0 N1 u c win _ wout hin hout)
  rw [hword] at hVy
  have hy : numOf (win ++ rep2 ++ rep ++ wout) =
      Yhi * 2 ^ (wout.length + L * m) + Θ * 2 ^ wout.length + Y := by
    rw [numOf_append, numOf_append, hlenrep]
    simp only [Yhi, Θ, Y]
    ring
  have hy1 : 2 ^ (L * m) ≤ Yhi * 2 ^ (wout.length + L * m) + Θ * 2 ^ wout.length + Y := by
    have : 2 ^ (L * m) ≤ 2 ^ (wout.length + L * m) :=
      Nat.pow_le_pow_right (by norm_num) (Nat.le_add_left _ _)
    nlinarith
  have hDpos : 1 ≤ wordMat N0 N1 w z1 z1 ^ (2 * t + m) := Nat.one_le_pow _ _ hD
  have hy3 : ¬ 3 ∣ Yhi * 2 ^ (wout.length + L * m) + Θ * 2 ^ wout.length + Y := by
    intro h3
    have := hzero _ (le_trans Nat.one_le_two_pow hy1) h3
    rw [← hy, value_numOf] at this
    omega
  obtain ⟨p, n, Y', hp, hn, hY', -, -, hVn⟩ :=
    hV.inverse_bands hΘ hY (le_trans hHm hy1) hy3 t
  -- the middle band is a block of digits of `ν0 / (3^α R0)`
  have hmid : (Θ + 2 ^ (L * m) * (Yhi % 3 ^ t)) / 3 ^ t = 2 ^ (L * m) * ν0 / (3 ^ α * R0) := by
    have h1 := middle_band_floor (L := L) (t := t) (a := a) (ρ := Yhi % 3 ^ t) (W := Θ) (m := m)
      hL ha (wval_pow_identity w m) (by rw [← hν]; exact hν3)
    rw [h1, show 2 ^ L - 1 = R from rfl, ← hν, hν0eq, hR0,
      show 2 ^ (L * m) * (3 ^ s * ν0) = 3 ^ s * (2 ^ (L * m) * ν0) by ring,
      show 3 ^ t * (3 ^ v * R0) = 3 ^ s * (3 ^ α * R0) by
        rw [← mul_assoc, ← mul_assoc, ← pow_add, ← pow_add]
        congr 2
        omega]
    exact Nat.mul_div_mul_left _ _ (by positivity)
  have hΘm : (Θ + 2 ^ (L * m) * (Yhi % 3 ^ t)) / 3 ^ t < 2 ^ (L * m) := by
    apply Nat.div_lt_of_lt_mul
    have : Yhi % 3 ^ t < 3 ^ t := Nat.mod_lt _ (by positivity)
    have : 2 ^ (L * m) * (Yhi % 3 ^ t) + 2 ^ (L * m) ≤ 2 ^ (L * m) * 3 ^ t := by
      rw [← Nat.mul_succ]; exact Nat.mul_le_mul_left _ this
    rw [mul_comm (3 ^ t)]
    omega
  rw [hmid] at hΘm hn
  refine ⟨toWord (wout.length + p) Y', by rw [length_toWord]; omega, ?_⟩
  have hnum : numOf (digitsBelowLead (Yhi / 3 ^ t) ++
      toWord (L * m) (2 ^ (L * m) * ν0 / (3 ^ α * R0)) ++ toWord (wout.length + p) Y') = n := by
    rw [numOf_append, numOf_append, numOf_digitsBelowLead hhi1, length_toWord, length_toWord,
      wval_toWord, wval_toWord, Nat.mod_eq_of_lt hΘm, Nat.mod_eq_of_lt hY', hn]
    ring
  calc wordMat N0 N1 w z1 z1 ^ (2 * t + m) ≤ valueW N0 N1 u c (win ++ rep2 ++ rep ++ wout) := hVy
    _ = value N0 N1 u c (Yhi * 2 ^ (wout.length + L * m) + Θ * 2 ^ wout.length + Y) := by
        rw [← hy, value_numOf]
    _ ≤ value N0 N1 u c n := hVn
    _ = _ := by rw [← hnum, value_numOf]

theorem count_add_sum (blk : ℕ → ℕ) (z0 n : ℕ) :
    ((((List.range n).map blk).count z0 : ℕ) : ℝ) +
      ∑ i ∈ Finset.range n, (if blk i = z0 then 0 else 1 : ℝ) = n := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [List.range_succ, List.map_append, List.count_append, Finset.sum_range_succ]
    push_cast
    by_cases h : blk n = z0
    · simp [h]; linarith
    · simp [h]; linarith

/-- The frequency estimate of proof Section 2 for one block value `z0`:
among the first `n` aligned `q`-blocks of `a'/(3^α b'')`, at least
`n/2^(q+1) - 4 L J` equal `z0`, once `J = 3^(α - c3) ≥ 2·4^q`. -/
theorem count_blocks_ge {α b'' L q a' z0 : ℕ} (hL : 1 ≤ L) (hq : 1 ≤ q) (hb3 : ¬ 3 ∣ b'')
    (hb'' : b'' ∣ 2 ^ L - 1) (ha3 : ¬ 3 ∣ a') (hα : 1 + padicValNat 3 (q * L) ≤ α)
    (hJ : 2 * 4 ^ q ≤ 3 ^ (α - (1 + padicValNat 3 (q * L)))) (hz0 : z0 < 2 ^ q) (n : ℕ) :
    (n : ℝ) / 2 ^ (q + 1) - 4 * L * 3 ^ (α - (1 + padicValNat 3 (q * L))) ≤
      ((((List.range n).map fun i =>
        2 ^ q * (2 ^ (q * i) * a' % (3 ^ α * b'')) / (3 ^ α * b'')).count z0 : ℕ) : ℝ) := by
  set J := 3 ^ (α - (1 + padicValNat 3 (q * L)))
  set blk : ℕ → ℕ := fun i => 2 ^ q * (2 ^ (q * i) * a' % (3 ^ α * b'')) / (3 ^ α * b'')
  have hs : ∑ i ∈ Finset.range n, (if blk i = z0 then (0 : ℝ) else 1) ≤
      ((n + 2 * L * J : ℕ) : ℝ) * ((J + 2 ^ q : ℕ) : ℝ) / ((2 ^ q * J : ℕ) : ℝ) *
        ∑ β ∈ Finset.range (2 ^ q), (if β = z0 then (0 : ℝ) else 1) :=
    sum_blocks_le hL hq hb3 hb'' ha3 hα (fun β => if β = z0 then (0 : ℝ) else 1)
      (fun β => by split_ifs <;> norm_num) n
  have hJcast : ((J : ℕ) : ℝ) = (3 : ℝ) ^ (α - (1 + padicValNat 3 (q * L))) := by
    simp only [J]; push_cast; rfl
  rw [← hJcast]
  have hall : ∑ β ∈ Finset.range (2 ^ q), (if β = z0 then (0 : ℝ) else 1) = 2 ^ q - 1 := by
    have h1 : ∀ β ∈ Finset.range (2 ^ q), (if β = z0 then (0 : ℝ) else 1) =
        1 - if β = z0 then 1 else 0 := fun β _ => by split_ifs <;> norm_num
    rw [Finset.sum_congr rfl h1, Finset.sum_sub_distrib, Finset.sum_ite_eq']
    simp [Finset.mem_range.mpr hz0]
  rw [hall] at hs
  have hc := count_add_sum blk z0 n
  set cnt := (((List.range n).map blk).count z0 : ℕ)
  change ((cnt : ℕ) : ℝ) + ∑ i ∈ Finset.range n, (if blk i = z0 then 0 else 1 : ℝ) = n at hc
  set Q : ℝ := 2 ^ q
  have hQ : 1 ≤ Q := one_le_pow₀ (by norm_num)
  have hJr : 2 * Q ^ 2 ≤ (J : ℝ) := by
    have : ((2 * 4 ^ q : ℕ) : ℝ) ≤ (J : ℝ) := by exact_mod_cast hJ
    rw [show ((2 * 4 ^ q : ℕ) : ℝ) = 2 * Q ^ 2 by
      simp only [Q]; push_cast; rw [← pow_mul, mul_comm q 2, pow_mul]; norm_num] at this
    exact this
  have hJpos : (0 : ℝ) < J := by positivity
  have hcoef : ((n + 2 * L * J : ℕ) : ℝ) * ((J + 2 ^ q : ℕ) : ℝ) / ((2 ^ q * J : ℕ) : ℝ) *
      (Q - 1) ≤ n - n / (2 * Q) + 4 * L * J := by
    push_cast
    rw [div_mul_eq_mul_div, div_le_iff₀ (by positivity)]
    have hn0 : (0 : ℝ) ≤ n := Nat.cast_nonneg _
    have hL0 : (0 : ℝ) ≤ L := Nat.cast_nonneg _
    have e1 : (n - n / (2 * Q) + 4 * L * J) * (Q * J) =
        n * Q * J - n * J / 2 + 4 * L * J * Q * J := by
      field_simp
    rw [e1]
    have h1 : (n : ℝ) * ((J + Q) * (Q - 1)) ≤ n * (Q * J - J / 2) :=
      mul_le_mul_of_nonneg_left (by nlinarith) hn0
    have h2 : 2 * L * J * ((J + Q) * (Q - 1)) ≤ 2 * L * J * (2 * Q * J) :=
      mul_le_mul_of_nonneg_left (by nlinarith) (by positivity)
    nlinarith
  have hQ2 : (n : ℝ) / 2 ^ (q + 1) = n / (2 * Q) := by rw [pow_succ]; ring
  rw [hQ2]
  linarith

theorem exists_large_pow {θ K : ℝ} (hθ : 1 < θ) (e H0 : ℕ) :
    ∃ m : ℕ, H0 ≤ m ∧ 1 ≤ m ∧ K * (m : ℝ) ^ e < θ ^ m := by
  have hlim := (tendsto_pow_const_div_const_pow_of_one_lt e hθ).const_mul K
  rw [mul_zero] at hlim
  have hev : ∀ᶠ m : ℕ in Filter.atTop, K * ((m : ℝ) ^ e / θ ^ m) < 1 :=
    hlim.eventually (gt_mem_nhds one_pos)
  obtain ⟨m, hm, hmH⟩ := (hev.and (Filter.eventually_ge_atTop (max H0 1))).exists
  refine ⟨m, le_trans (le_max_left _ _) hmH, le_trans (le_max_right _ _) hmH, ?_⟩
  have hθm : 0 < θ ^ m := by positivity
  rwa [mul_div_assoc', div_lt_one hθm] at hm

end Bands

/-! ## A component with a uniform lower bound (proof Sections 2-3) -/

section HeavyComponent

variable (N0 N1 : Matrix (Fin k) (Fin k) ℕ) (u c : Fin k → ℕ)

/-- Proof Sections 2-3: under the hypotheses with `G > 1`, some
component carries products of norm at least `c0 G^|x|` for every word.
Otherwise a contracting word `z` occurs in the rational digit bands of
Section 2 with frequency about `2^(-|z|)`, which caps their values below
the rate of a loop chosen close enough to `G`. -/
theorem exists_heavy_component (hyp : Hypotheses N0 N1 u c) (hG : 1 < diagRate N0 N1 u c) :
    ∃ i0 : Fin k, Relevant N0 N1 u c i0 ∧ ∃ c0 : ℝ, 0 < c0 ∧ ∀ x : List Bool,
      c0 * diagRate N0 N1 u c ^ x.length ≤ (nsum (compMat N0 N1 i0 x) : ℝ) := by
  classical
  by_contra hno
  push Not at hno
  set G := diagRate N0 N1 u c
  have hGr := isDiagRate_diagRate N0 N1 u c
  have hG0 : 0 < G := by linarith
  obtain ⟨C, hC, hup⟩ := compMat_le_rate N0 N1 u c hGr
  obtain ⟨z1', -, hz1', -, -⟩ := exists_good_loop N0 N1 u c hG (N := 1) le_rfl
  obtain ⟨z, hzlen, hz2, hz⟩ := exists_contracting_word N0 N1 u c hG hC hz1' hup hno
  obtain ⟨B, hB, hblk⟩ := blocks_le N0 N1 u c hGr.1 hC hup hz2 hz
  set q := z.length
  have hz0 : wval z < 2 ^ q := wval_lt z
  set N := q * 2 ^ (q + 1)
  have hN : 1 ≤ N := Nat.mul_pos hzlen (by positivity)
  obtain ⟨z1, w, hz1, hL, hloop⟩ := exists_good_loop N0 N1 u c hG hN
  set L := w.length
  set D := wordMat N0 N1 w z1 z1
  obtain ⟨win, hwin⟩ := hz1.1
  obtain ⟨wout, hwout⟩ := hz1.2
  have hD : 1 ≤ D := by
    by_contra h0
    have hD0 : (D : ℝ) = 0 := by exact_mod_cast (show D = 0 by omega)
    rw [hD0, zero_pow (by omega), zero_mul] at hloop
    have : (0 : ℝ) < G ^ (L * N) := by positivity
    linarith
  obtain ⟨H, hdesc⟩ := hyp.2
  set X := (2 ^ L - 1) * numOf win + wval w
  set c3 := 1 + padicValNat 3 (q * L)
  set t := X + c3 + 2 * q + 1
  have ht : X < 3 ^ t := lt_of_lt_of_le (Nat.lt_pow_self (by norm_num))
    (Nat.pow_le_pow_right (by norm_num) (by omega))
  obtain ⟨hi, a', b'', α, ha'3, hb''3, hb'', hαt, hband⟩ :=
    band_word N0 N1 u c hdesc hyp.1 hL hwin hwout hD t ht
  have hαt' : t ≤ α + X := hαt
  have htdef : t = X + c3 + 2 * q + 1 := rfl
  have hα : c3 ≤ α := by omega
  set J := 3 ^ (α - c3)
  have hJ : 2 * 4 ^ q ≤ J := by
    calc 2 * 4 ^ q ≤ 3 * 9 ^ q := Nat.mul_le_mul (by norm_num) (Nat.pow_le_pow_left (by norm_num) q)
      _ = 3 ^ (2 * q + 1) := by rw [pow_succ, pow_mul]; norm_num; ring
      _ ≤ J := Nat.pow_le_pow_right (by norm_num) (by omega)
  set E : ℝ := ((k * entryBound N0 N1 + 1 : ℕ) : ℝ)
  have hE : 1 ≤ E := by simp only [E]; exact_mod_cast Nat.le_add_left 1 _
  set U : ℝ := (∑ i, (u i : ℝ)) * (∑ j, (c j : ℝ))
  set K : ℝ := U * (k * k) * E ^ (hi.length + (wout.length + 6 * t)) * B * 2 ^ (4 * L * J)
  set A : ℝ := ((L * 2 ^ (q + 1) : ℕ) : ℝ) + 1
  set θ : ℝ := (D : ℝ) ^ N * 2 ^ L / G ^ (L * N)
  have hGLN : 0 < G ^ (L * N) := by positivity
  have hθ : 1 < θ := by
    rw [one_lt_div hGLN]
    have := hloop
    rwa [show w.length * N = L * N from rfl] at this
  obtain ⟨m', hm'H, hm'1, hm'⟩ := exists_large_pow hθ k H (K := K * A ^ k)
  set m := N * m'
  set nb := L * 2 ^ (q + 1) * m'
  have hLm : L * m = q * nb := by simp only [m, nb, N]; ring
  have hHm : H ≤ 2 ^ (L * m) := by
    have h1 : m' ≤ m := Nat.le_mul_of_pos_left _ hN
    have h2 : m ≤ L * m := Nat.le_mul_of_pos_left _ hL
    have h3 : L * m < 2 ^ (L * m) := Nat.lt_two_pow_self
    omega
  obtain ⟨lo, hlo, hlow⟩ := hband m hHm
  set b := 3 ^ α * b''
  have hb0 : 0 < b := by
    have : b'' ≠ 0 := by rintro rfl; exact hb''3 (dvd_zero 3)
    positivity
  set xs := (List.range nb).map fun i => 2 ^ q * (2 ^ (q * i) * a' % b) / b
  have hmid : toWord (L * m) (2 ^ (L * m) * a' / b) = flat q xs := by
    rw [hLm, toWord_rational_blocks hb0 nb, flat, List.map_map]
    rfl
  rw [hmid] at hlow
  set cnt := xs.count (wval z)
  have hcount : (nb : ℝ) / 2 ^ (q + 1) - 4 * L * 3 ^ (α - c3) ≤ (cnt : ℝ) :=
    count_blocks_ge hL hzlen hb''3 hb'' ha'3 hα hJ hz0 nb
  have hcnt : L * m' ≤ cnt + 4 * L * J := by
    have h1 : (nb : ℝ) / 2 ^ (q + 1) = L * m' := by
      simp only [nb]; push_cast; field_simp
    have h2 : ((L * m' : ℕ) : ℝ) ≤ ((cnt + 4 * L * J : ℕ) : ℝ) := by
      push_cast
      have : ((J : ℕ) : ℝ) = (3 : ℝ) ^ (α - c3) := by simp only [J]; push_cast; rfl
      rw [this]
      linarith
    exact_mod_cast h2
  have hlen : xs.length = nb := by simp [xs]
  have hup3 := valueW_le_three N0 N1 u c hi (flat q xs) lo
    (Bd := B * ((xs.length : ℝ) + 1) ^ k * (G ^ (q * xs.length) * (1 / 2) ^ cnt))
    (by positivity) (fun a b ha hb => hblk a b ha hb xs)
  rw [hlen] at hup3
  -- the three estimates of the middle band
  have hnbk : ((nb : ℝ) + 1) ^ k ≤ A ^ k * (m' : ℝ) ^ k := by
    rw [← mul_pow]
    refine pow_le_pow_left₀ (by positivity) ?_ k
    have : (1 : ℝ) ≤ m' := by exact_mod_cast hm'1
    simp only [A, nb]
    push_cast
    nlinarith
  have hhalf : (1 / 2 : ℝ) ^ cnt ≤ 2 ^ (4 * L * J) * (1 / 2) ^ (L * m') := by
    have e : (1 / 2 : ℝ) ^ cnt = 2 ^ (4 * L * J) * (1 / 2) ^ (cnt + 4 * L * J) := by
      rw [pow_add, ← mul_assoc, mul_comm ((2 : ℝ) ^ (4 * L * J)), mul_assoc, ← mul_pow]
      norm_num
    rw [e]
    exact mul_le_mul_of_nonneg_left (pow_le_pow_of_le_one (by norm_num) (by norm_num) hcnt)
      (by positivity)
  have hEle : E ^ (hi.length + lo.length) ≤ E ^ (hi.length + (wout.length + 6 * t)) :=
    pow_le_pow_right₀ hE (by omega)
  have hGq : G ^ (q * nb) = (G ^ (L * N)) ^ m' := by
    rw [← pow_mul]; congr 1; simp only [nb, N]; ring
  have hchain : ((D : ℝ) ^ N) ^ m' ≤
      K * A ^ k * (m' : ℝ) ^ k * ((G ^ (L * N)) ^ m' * (1 / 2) ^ (L * m')) := by
    calc ((D : ℝ) ^ N) ^ m' = (D : ℝ) ^ m := by rw [← pow_mul]
      _ ≤ (D : ℝ) ^ (2 * t + m) := pow_le_pow_right₀ (by exact_mod_cast hD) (by omega)
      _ ≤ (valueW N0 N1 u c (hi ++ flat q xs ++ lo) : ℝ) := by exact_mod_cast hlow
      _ ≤ U * (k * k) * E ^ (hi.length + lo.length) *
            (B * ((nb : ℝ) + 1) ^ k * (G ^ (q * nb) * (1 / 2) ^ cnt)) := hup3
      _ ≤ U * (k * k) * E ^ (hi.length + (wout.length + 6 * t)) *
            (B * (A ^ k * (m' : ℝ) ^ k) *
              (G ^ (q * nb) * (2 ^ (4 * L * J) * (1 / 2) ^ (L * m')))) := by
          gcongr
      _ = K * A ^ k * (m' : ℝ) ^ k * ((G ^ (L * N)) ^ m' * (1 / 2) ^ (L * m')) := by
          rw [hGq]; simp only [K]; ring
  have hθm : θ ^ m' ≤ K * A ^ k * (m' : ℝ) ^ k := by
    have e1 : θ ^ m' = ((D : ℝ) ^ N) ^ m' * 2 ^ (L * m') / (G ^ (L * N)) ^ m' := by
      simp only [θ]; rw [div_pow, mul_pow]; ring
    rw [e1, div_le_iff₀ (by positivity)]
    have e2 : (1 / 2 : ℝ) ^ (L * m') * 2 ^ (L * m') = 1 := by rw [← mul_pow]; norm_num
    calc ((D : ℝ) ^ N) ^ m' * 2 ^ (L * m')
        ≤ K * A ^ k * (m' : ℝ) ^ k * ((G ^ (L * N)) ^ m' * (1 / 2) ^ (L * m')) * 2 ^ (L * m') :=
          mul_le_mul_of_nonneg_right hchain (by positivity)
      _ = K * A ^ k * (m' : ℝ) ^ k * (G ^ (L * N)) ^ m' * ((1 / 2) ^ (L * m') * 2 ^ (L * m')) := by
          ring
      _ = K * A ^ k * (m' : ℝ) ^ k * (G ^ (L * N)) ^ m' := by rw [e2, mul_one]
  linarith

end HeavyComponent

/-! ## Reduction to a heavy diagonal loop -/

section Reduction

variable (N0 N1 : Matrix (Fin k) (Fin k) ℕ) (u c : Fin k → ℕ)

/-- An entry of at least 2 between two indices of one component gives
a loop at a relevant index with diagonal weight at least 2 (append a
return word of positive weight). -/
theorem heavy_loop_of_entry {i j : Fin k} (hsc : SameComp N0 N1 u c i j) {w : List Bool}
    (hw : 2 ≤ relWordMat N0 N1 u c w i j) :
    ∃ x : List Bool, Relevant N0 N1 u c i ∧ 2 ≤ wordMat N0 N1 x i i := by
  obtain ⟨hi, hj, -, ⟨v, hv⟩⟩ := hsc
  rw [relWordMat_eq N0 N1 u c hj hi] at hv
  rw [relWordMat_eq N0 N1 u c hi hj] at hw
  refine ⟨w ++ v, hi, ?_⟩
  rw [wordMat_append, Matrix.mul_apply]
  calc 2 ≤ wordMat N0 N1 w i j * wordMat N0 N1 v j i := le_trans hw (Nat.le_mul_of_pos_right _ hv)
    _ ≤ _ := Finset.single_le_sum (f := fun m => wordMat N0 N1 w i m * wordMat N0 N1 v m i)
        (fun _ _ => Nat.zero_le _) (Finset.mem_univ j)

/-- The heavy family of proof Sections 4-6: the normalized products of
the heavy component, `D_x = G^(-|x|) N_x^S`, have bounded entries and
entry sums bounded below, so `exists_family` gives `w`, an even `h` and
an entry `(i, j)` heavy uniformly over the free block; entrance and exit
words transfer it to `V`. -/
theorem exists_heavy_family (hyp : Hypotheses N0 N1 u c) (hG : 1 < diagRate N0 N1 u c) :
    ∃ cst : ℝ, 0 < cst ∧ ∃ (win w wout : List Bool) (h : ℕ), 2 ∣ h ∧ h ≠ 0 ∧
      ∀ β : List Bool, cst * diagRate N0 N1 u c ^ (h * (w.length + β.length) + w.length) ≤
        (value N0 N1 u c (numOf (win ++ ((List.replicate h (w ++ β)).flatten ++
          (w ++ wout)))) : ℝ) := by
  classical
  set G := diagRate N0 N1 u c
  have hGr := isDiagRate_diagRate N0 N1 u c
  have hG0 : 0 < G := by linarith
  obtain ⟨i0, hi0, c0, hc0, hlow⟩ := exists_heavy_component N0 N1 u c hyp hG
  obtain ⟨C, hC, hup⟩ := compMat_le_rate N0 N1 u c hGr
  set D : List Bool → Matrix (Fin k) (Fin k) ℝ :=
    fun x => fun i j => (G ^ x.length)⁻¹ * (compMat N0 N1 i0 x i j : ℝ)
  have hmul : ∀ x y, D (x ++ y) = D x * D y := by
    intro x y
    ext i j
    simp only [D, Matrix.mul_apply, compMat_append, List.length_append, pow_add, mul_inv,
      Nat.cast_sum, Nat.cast_mul, Finset.mul_sum]
    refine Finset.sum_congr rfl fun l _ => ?_
    ring
  have hbd : ∀ x i j, 0 ≤ D x i j ∧ D x i j ≤ C := by
    intro x i j
    have hGx : 0 < G ^ x.length := by positivity
    refine ⟨by positivity, ?_⟩
    simp only [D]
    rw [inv_mul_le_iff₀ hGx]
    calc (compMat N0 N1 i0 x i j : ℝ) ≤ nsum (compMat N0 N1 i0 x) := by
          exact_mod_cast le_nsum _ i j
      _ ≤ C * G ^ x.length := hup i0 hi0 x
      _ = G ^ x.length * C := by ring
  have hlowD : ∀ x, c0 ≤ ∑ i, ∑ j, D x i j := by
    intro x
    have hGx : 0 < G ^ x.length := by positivity
    have e : ∑ i, ∑ j, D x i j = (G ^ x.length)⁻¹ * (nsum (compMat N0 N1 i0 x) : ℝ) := by
      simp only [D, nsum, Nat.cast_sum, Finset.mul_sum]
    rw [e, le_inv_mul_iff₀ hGx]
    linarith [hlow x]
  obtain ⟨w, h, i, j, cst, hcst, h2, hh0, hfam⟩ := exists_family D hmul hbd hc0 hlowD
  -- the heavy entry lies in the component of `i0`
  have hpos : ∀ β, cst * G ^ ((List.replicate h (w ++ β)).flatten ++ w).length ≤
      wordMat N0 N1 ((List.replicate h (w ++ β)).flatten ++ w) i j ∧
      InComp N0 N1 i0 i ∧ InComp N0 N1 i0 j := by
    intro β
    set x := (List.replicate h (w ++ β)).flatten ++ w
    have hGx : 0 < G ^ x.length := by positivity
    have h1 := hfam β
    simp only [D] at h1
    rw [le_inv_mul_iff₀ hGx] at h1
    have hcomp : InComp N0 N1 i0 i ∧ InComp N0 N1 i0 j := by
      by_contra hn
      have : compMat N0 N1 i0 x i j = 0 := by simp [compMat, hn]
      rw [this, Nat.cast_zero] at h1
      have : 0 < G ^ x.length * cst := by positivity
      linarith
    rw [compMat_apply_of N0 N1 hcomp.1 hcomp.2] at h1
    exact ⟨by linarith, hcomp⟩
  obtain ⟨-, hi, hj⟩ := hpos []
  have hir : Relevant N0 N1 u c i := relevant_of_reach N0 N1 u c hi0 hi0 hi.1 hi.2
  have hjr : Relevant N0 N1 u c j := relevant_of_reach N0 N1 u c hi0 hi0 hj.1 hj.2
  obtain ⟨win, hwin⟩ := hir.1
  obtain ⟨wout, hwout⟩ := hjr.2
  refine ⟨cst, hcst, win, w, wout, h, h2, hh0, fun β => ?_⟩
  have hlen : ((List.replicate h (w ++ β)).flatten ++ w).length =
      h * (w.length + β.length) + w.length := by
    rw [List.length_append, length_replicate_flatten, List.length_append]
  have hw : win ++ ((List.replicate h (w ++ β)).flatten ++ (w ++ wout)) =
      win ++ ((List.replicate h (w ++ β)).flatten ++ w) ++ wout := by
    simp only [List.append_assoc]
  rw [hw, value_numOf, ← hlen]
  calc cst * G ^ ((List.replicate h (w ++ β)).flatten ++ w).length
      ≤ wordMat N0 N1 ((List.replicate h (w ++ β)).flatten ++ w) i j := (hpos β).1
    _ ≤ _ := by exact_mod_cast valueW_ge_entry N0 N1 u c win _ wout hwin hwout

theorem no_heavy_loop (hyp : Hypotheses N0 N1 u c) {z : Fin k} (hz : Relevant N0 N1 u c z)
    (x : List Bool) : wordMat N0 N1 x z z ≤ 1 := by
  by_contra hne
  have hG := one_lt_diagRate N0 N1 u c hz (show 2 ≤ wordMat N0 N1 x z z by omega)
  obtain ⟨C, hup⟩ := value_le_rate N0 N1 u c (isDiagRate_diagRate N0 N1 u c)
  obtain ⟨cst, hcst, win, w, wout, h, hh, hh0, hheavy⟩ := exists_heavy_family N0 N1 u c hyp hG
  obtain ⟨H, hdesc⟩ := hyp.2
  exact heavy_family_false (V := value N0 N1 u c) (H := H) hdesc hyp.1 hG hup hcst win w wout
    hh hh0 hheavy

theorem zeroOne_of_hypotheses (hyp : Hypotheses N0 N1 u c) : zeroOneEntries N0 N1 u c := by
  intro i j hsc w
  by_contra hne
  have h2 : 2 ≤ relWordMat N0 N1 u c w i j := by omega
  obtain ⟨x, hi, hx⟩ := heavy_loop_of_entry N0 N1 u c hsc h2
  have := no_heavy_loop N0 N1 u c hyp hi x
  omega

end Reduction

theorem claim : statement := by
  intro k N0 N1 u c hyp
  have h01 := zeroOne_of_hypotheses N0 N1 u c hyp
  exact ⟨h01, polynomialGrowth_of_zeroOne N0 N1 u c h01⟩

end Collatz.L1202
