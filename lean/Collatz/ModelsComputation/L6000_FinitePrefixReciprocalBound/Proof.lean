/-
Collatz/ModelsComputation/L6000_FinitePrefixReciprocalBound/Proof.lean -- proof of claim L6000.

Wiki claim: wiki/theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Parity words: `oddSet n j` is the set of odd steps among the first `j`
  shortcut steps of `n`. Two starts with the same parities for `j` steps
  satisfy `2^j (T^j n - T^j n') = 3^a (n - n')` (`two_pow_mul_iterate_sub`),
  so a parity word of length `k` determines its start in `{1, ..., 2^k}`
  (`oddSet_injOn`): the injective half of the residue bijection.
* Compression: `2^j T^j(n) <= 3^a (n + 2^j)` (`two_pow_mul_iterate_le`), so
  a start `n <= 2^k` with `a` odd steps lands at `T^k(n) <= 2 * 3^a`.
* Exponential certificates, with `s = 2^(1/40)` and `2^(39k/40) = s^(39k)`:
  `3^24 <= 2^39` bounds the ordinary landing range (`three_pow_le`), the
  binomial generating function with `5^40 <= 2^55 * 3^24` bounds the
  exceptional words (`card_exceptional_le`), and `3^40 <= 2^79` with
  `k 2^k <= 3^k` bounds the terminal indices (`cast_le_s_pow`).
* Census: the indices `i <= L` with `x_i <= 2^k` split into terminal ones
  (at most `k`), exceptional ones (injecting into exceptional parity
  words) and ordinary ones (injecting into their distinct `k`-step
  endpoints `x_(i+k) <= 2 * 3^(3k/5)`), so the count is at most
  `k + E_k + 2 * 3^(3k/5) <= 4 * 2^(39k/40)` (`census`).
* Shells: grouping the indices by `j = floor(log_2 x_i) >= J`, with
  `J = floor(log_2 floor(M))`, each shell costs at most
  `4 * s^39 * s^(-j)`; the finite geometric sum and `M < 2^(J+1)` give
  `K * M^(-1/40)` (`reciprocal`).
* Carry: `ln(1 + y) <= y` reduces the carry to a third of the reciprocal
  sum (`carry`).
-/
import Collatz.ModelsComputation.L6000_FinitePrefixReciprocalBound.Statement
import Mathlib

namespace Collatz.L6000

open Finset

/-! Parity words -/

/-- The odd steps among the first `j` shortcut steps of `n`. -/
def oddSet (n j : ℕ) : Finset ℕ :=
  (range j).filter (fun t => collatzT^[t] n % 2 = 1)

theorem oddSet_succ (n j : ℕ) :
    oddSet n (j + 1) =
      if collatzT^[j] n % 2 = 1 then insert j (oddSet n j) else oddSet n j := by
  unfold oddSet
  rw [range_add_one, filter_insert]

theorem card_oddSet_succ (n j : ℕ) :
    (oddSet n (j + 1)).card =
      if collatzT^[j] n % 2 = 1 then (oddSet n j).card + 1 else (oddSet n j).card := by
  rw [oddSet_succ]
  split_ifs
  · rw [card_insert_of_notMem]
    simp [oddSet]
  · rfl

/-- Compression: `2^j T^j(n) <= 3^a (n + 2^j)` with `a` the odd steps. -/
theorem two_pow_mul_iterate_le (n j : ℕ) :
    2 ^ j * collatzT^[j] n ≤ 3 ^ (oddSet n j).card * (n + 2 ^ j) := by
  induction j with
  | zero => simp [oddSet]
  | succ j ih =>
    rw [Function.iterate_succ_apply', card_oddSet_succ]
    set y := collatzT^[j] n
    set a := (oddSet n j).card
    split_ifs with h
    · have hT : 2 * collatzT y = 3 * y + 1 := by
        rw [collatzT_of_odd h]; omega
      calc 2 ^ (j + 1) * collatzT y = 2 ^ j * (2 * collatzT y) := by ring
        _ = 3 * (2 ^ j * y) + 2 ^ j := by rw [hT]; ring
        _ ≤ 3 * (3 ^ a * (n + 2 ^ j)) + 3 ^ (a + 1) * 2 ^ j := by
            gcongr
            exact le_mul_of_one_le_left (Nat.zero_le _) (Nat.one_le_pow _ _ (by norm_num))
        _ = 3 ^ (a + 1) * (n + 2 ^ (j + 1)) := by ring
    · have h0 : y % 2 = 0 := by omega
      have hT : 2 * collatzT y = y := by
        rw [collatzT_of_even h0]; omega
      calc 2 ^ (j + 1) * collatzT y = 2 ^ j * (2 * collatzT y) := by ring
        _ = 2 ^ j * y := by rw [hT]
        _ ≤ 3 ^ a * (n + 2 ^ j) := ih
        _ ≤ 3 ^ a * (n + 2 ^ (j + 1)) := by gcongr; norm_num

/-- The difference law: equal parities for `j` steps give
`2^j (T^j n - T^j n') = 3^a (n - n')`. -/
theorem two_pow_mul_iterate_sub (n n' j : ℕ)
    (h : ∀ t < j, collatzT^[t] n % 2 = collatzT^[t] n' % 2) :
    (2 : ℤ) ^ j * ((collatzT^[j] n : ℤ) - collatzT^[j] n') =
      3 ^ (oddSet n j).card * ((n : ℤ) - n') := by
  induction j with
  | zero => simp [oddSet]
  | succ j ih =>
    rw [Function.iterate_succ_apply', Function.iterate_succ_apply', card_oddSet_succ]
    have hj := h j (by omega)
    have ih := ih (fun t ht => h t (by omega))
    set y := collatzT^[j] n
    set y' := collatzT^[j] n'
    split_ifs with hy
    · have hy' : y' % 2 = 1 := by omega
      have hT : 2 * (collatzT y : ℤ) = 3 * y + 1 := by
        rw [collatzT_of_odd hy]; omega
      have hT' : 2 * (collatzT y' : ℤ) = 3 * y' + 1 := by
        rw [collatzT_of_odd hy']; omega
      calc (2 : ℤ) ^ (j + 1) * ((collatzT y : ℤ) - collatzT y')
          = 2 ^ j * (2 * (collatzT y : ℤ) - 2 * collatzT y') := by ring
        _ = 3 * (2 ^ j * ((y : ℤ) - y')) := by rw [hT, hT']; ring
        _ = 3 ^ ((oddSet n j).card + 1) * ((n : ℤ) - n') := by rw [ih]; ring
    · have h0 : y % 2 = 0 := by omega
      have h0' : y' % 2 = 0 := by omega
      have hT : 2 * (collatzT y : ℤ) = y := by
        rw [collatzT_of_even h0]; omega
      have hT' : 2 * (collatzT y' : ℤ) = y' := by
        rw [collatzT_of_even h0']; omega
      calc (2 : ℤ) ^ (j + 1) * ((collatzT y : ℤ) - collatzT y')
          = 2 ^ j * (2 * (collatzT y : ℤ) - 2 * collatzT y') := by ring
        _ = 2 ^ j * ((y : ℤ) - y') := by rw [hT, hT']
        _ = 3 ^ (oddSet n j).card * ((n : ℤ) - n') := ih

/-- A parity word of length `k` determines its start in `{1, ..., 2^k}`. -/
theorem oddSet_injOn (k : ℕ) {n n' : ℕ} (hn : 1 ≤ n) (hn2 : n ≤ 2 ^ k)
    (hn' : 1 ≤ n') (hn2' : n' ≤ 2 ^ k) (h : oddSet n k = oddSet n' k) : n = n' := by
  have hpar : ∀ t < k, collatzT^[t] n % 2 = collatzT^[t] n' % 2 := by
    intro t ht
    have hmem : t ∈ oddSet n k ↔ t ∈ oddSet n' k := by rw [h]
    simp only [oddSet, mem_filter, mem_range] at hmem
    omega
  have hsub := two_pow_mul_iterate_sub n n' k hpar
  have hdvd : (2 : ℤ) ^ k ∣ (n : ℤ) - n' := by
    have h1 : (2 : ℤ) ^ k ∣ 3 ^ (oddSet n k).card * ((n : ℤ) - n') :=
      ⟨_, hsub.symm⟩
    have hcop : IsCoprime ((2 : ℤ) ^ k) (3 ^ (oddSet n k).card) :=
      IsCoprime.pow (by norm_num)
    exact hcop.dvd_of_dvd_mul_left h1
  have habs : |(n : ℤ) - n'| < 2 ^ k := by
    have h1 : ((n : ℕ) : ℤ) ≤ 2 ^ k := by exact_mod_cast hn2
    have h2 : ((n' : ℕ) : ℤ) ≤ 2 ^ k := by exact_mod_cast hn2'
    have h3 : (1 : ℤ) ≤ n := by exact_mod_cast hn
    have h4 : (1 : ℤ) ≤ n' := by exact_mod_cast hn'
    rw [abs_lt]
    constructor <;> linarith
  have := Int.eq_zero_of_abs_lt_dvd hdvd habs
  omega

/-! Exponential certificates -/

/-- `s = 2^(1/40)`. -/
noncomputable def s40 : ℝ :=
  (2 : ℝ) ^ ((1 : ℝ) / 40)

theorem s40_pos : 0 < s40 :=
  Real.rpow_pos_of_pos (by norm_num) _

theorem s40_pow_forty : s40 ^ 40 = 2 := by
  unfold s40
  rw [one_div]
  exact Real.rpow_inv_natCast_pow (by norm_num) (by norm_num)

theorem rpow_census_eq (k : ℕ) : (2 : ℝ) ^ ((39 : ℝ) * k / 40) = s40 ^ (39 * k) := by
  unfold s40
  rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]
  congr 1
  push_cast
  ring

/-- A nonnegative real whose 40th power is at most `2^(39k)` is at most
`s^(39k) = 2^(39k/40)`. -/
theorem le_s_pow_of_pow_le (k : ℕ) {y : ℝ} (hy : 0 ≤ y) (h : y ^ 40 ≤ 2 ^ (39 * k)) :
    y ≤ s40 ^ (39 * k) := by
  have hs : (s40 ^ (39 * k)) ^ 40 = 2 ^ (39 * k) := by
    rw [← pow_mul, mul_comm, pow_mul, s40_pow_forty]
  rw [← pow_le_pow_iff_left₀ hy (pow_nonneg s40_pos.le _) (by norm_num : (40 : ℕ) ≠ 0), hs]
  exact h

/-- `3^(3k/5) <= 2^(39k/40)`, from `3^24 <= 2^39`. -/
theorem three_pow_le (k : ℕ) : ((3 : ℝ) ^ (3 * k / 5)) ≤ s40 ^ (39 * k) := by
  apply le_s_pow_of_pow_le k (by positivity)
  have h1 : 3 ^ (3 * k / 5 * 40) ≤ 3 ^ (24 * k) :=
    Nat.pow_le_pow_right (by norm_num) (by omega)
  have h2 : 3 ^ (24 * k) ≤ 2 ^ (39 * k) := by
    rw [pow_mul, pow_mul]
    exact Nat.pow_le_pow_left (by norm_num) _
  rw [← pow_mul]
  exact_mod_cast h1.trans h2

theorem mul_two_pow_le_three_pow (k : ℕ) : k * 2 ^ k ≤ 3 ^ k := by
  rcases Nat.lt_or_ge k 2 with hk | hk
  · interval_cases k <;> norm_num
  · induction k, hk using Nat.le_induction with
    | base => norm_num
    | succ k hk ih =>
      calc (k + 1) * 2 ^ (k + 1) = 2 * (k + 1) * 2 ^ k := by ring
        _ ≤ 3 * k * 2 ^ k := Nat.mul_le_mul_right _ (by omega)
        _ = 3 * (k * 2 ^ k) := by ring
        _ ≤ 3 * 3 ^ k := by gcongr
        _ = 3 ^ (k + 1) := by ring

/-- `k <= 2^(39k/40)`, from `k 2^k <= 3^k` and `3^40 <= 2^79`. -/
theorem cast_le_s_pow (k : ℕ) : (k : ℝ) ≤ s40 ^ (39 * k) := by
  apply le_s_pow_of_pow_le k (by positivity)
  have h1 : (k * 2 ^ k) ^ 40 ≤ (3 ^ k) ^ 40 :=
    Nat.pow_le_pow_left (mul_two_pow_le_three_pow k) _
  have h2 : (3 ^ k) ^ 40 ≤ 2 ^ (39 * k) * 2 ^ (40 * k) := by
    calc (3 ^ k) ^ 40 = (3 ^ 40) ^ k := by rw [← pow_mul, ← pow_mul, mul_comm]
      _ ≤ (2 ^ 79) ^ k := Nat.pow_le_pow_left (by norm_num) _
      _ = 2 ^ (39 * k) * 2 ^ (40 * k) := by
          rw [← pow_mul, ← pow_add]
          congr 1
          ring
  have h3 : k ^ 40 * 2 ^ (40 * k) ≤ 2 ^ (39 * k) * 2 ^ (40 * k) := by
    calc k ^ 40 * 2 ^ (40 * k) = (k * 2 ^ k) ^ 40 := by ring
      _ ≤ _ := h1.trans h2
  have h4 : k ^ 40 ≤ 2 ^ (39 * k) := Nat.le_of_mul_le_mul_right h3 (by positivity)
  exact_mod_cast h4

/-- The exceptional parity words of length `k`: more than `3k/5` odd steps. -/
def exceptional (k : ℕ) : Finset (Finset ℕ) :=
  (range k).powerset.filter (fun S => 3 * k < 5 * S.card)

/-- `E_k <= 2^(39k/40)`, by the binomial generating function and
`5^40 <= 2^55 * 3^24`. -/
theorem card_exceptional_le (k : ℕ) : ((exceptional k).card : ℝ) ≤ s40 ^ (39 * k) := by
  apply le_s_pow_of_pow_le k (by positivity)
  set E : ℝ := ((exceptional k).card : ℝ)
  set m := 3 * k / 5 + 1
  have hgen : E * (3 / 2 : ℝ) ^ m ≤ (5 / 2 : ℝ) ^ k := by
    have hsum : ∑ S ∈ (range k).powerset, (3 / 2 : ℝ) ^ S.card = (5 / 2 : ℝ) ^ k := by
      have := sum_pow_mul_eq_add_pow (3 / 2 : ℝ) 1 (range k)
      simp only [one_pow, mul_one, card_range] at this
      rw [this]
      norm_num
    calc E * (3 / 2 : ℝ) ^ m = ∑ S ∈ exceptional k, (3 / 2 : ℝ) ^ m := by
          simp [E]
      _ ≤ ∑ S ∈ exceptional k, (3 / 2 : ℝ) ^ S.card := by
          apply sum_le_sum
          intro S hS
          simp only [exceptional, mem_filter] at hS
          exact pow_le_pow_right₀ (by norm_num) (by omega)
      _ ≤ ∑ S ∈ (range k).powerset, (3 / 2 : ℝ) ^ S.card :=
          sum_le_sum_of_subset_of_nonneg (filter_subset _ _) (fun _ _ _ => by positivity)
      _ = (5 / 2 : ℝ) ^ k := hsum
  have hE : 0 ≤ E := by positivity
  have h40 : E ^ 40 * (3 / 2 : ℝ) ^ (40 * m) ≤ (5 / 2 : ℝ) ^ (40 * k) := by
    calc E ^ 40 * (3 / 2 : ℝ) ^ (40 * m) = (E * (3 / 2 : ℝ) ^ m) ^ 40 := by ring
      _ ≤ ((5 / 2 : ℝ) ^ k) ^ 40 := pow_le_pow_left₀ (by positivity) hgen _
      _ = (5 / 2 : ℝ) ^ (40 * k) := by ring
  have hm : (3 / 2 : ℝ) ^ (24 * k) ≤ (3 / 2 : ℝ) ^ (40 * m) :=
    pow_le_pow_right₀ (by norm_num) (by omega)
  have hcert : (5 / 2 : ℝ) ^ (40 * k) ≤ 2 ^ (39 * k) * (3 / 2 : ℝ) ^ (24 * k) := by
    rw [pow_mul, pow_mul, pow_mul, ← mul_pow]
    exact pow_le_pow_left₀ (by norm_num) (by norm_num) _
  have hpos : 0 < (3 / 2 : ℝ) ^ (24 * k) := by positivity
  have : E ^ 40 * (3 / 2 : ℝ) ^ (24 * k) ≤ 2 ^ (39 * k) * (3 / 2 : ℝ) ^ (24 * k) :=
    calc E ^ 40 * (3 / 2 : ℝ) ^ (24 * k) ≤ E ^ 40 * (3 / 2 : ℝ) ^ (40 * m) := by gcongr
      _ ≤ _ := h40.trans hcert
  exact le_of_mul_le_mul_right this hpos

/-! The census -/

theorem IsDistinctPrefix.eq_iterate {L : ℕ} {x : ℕ → ℕ} (hx : IsDistinctPrefix L x)
    (i t : ℕ) (h : i + t ≤ L) : x (i + t) = collatzT^[t] (x i) := by
  induction t with
  | zero => rfl
  | succ t ih =>
    rw [Function.iterate_succ_apply', ← ih (by omega), ← add_assoc]
    exact hx.2.2 _ (by omega)

/-- `#{i <= L : x_i <= 2^k} <= k + E_k + 2 * 3^(3k/5)`. -/
theorem census_nat {L : ℕ} {x : ℕ → ℕ} (hx : IsDistinctPrefix L x) (k : ℕ) :
    ((range (L + 1)).filter (fun i => x i ≤ 2 ^ k)).card ≤
      k + (exceptional k).card + 2 * 3 ^ (3 * k / 5) := by
  set A := (range (L + 1)).filter (fun i => x i ≤ 2 ^ k)
  set term := A.filter (fun i => L < i + k)
  set exc := A.filter (fun i => i + k ≤ L ∧ 3 * k < 5 * (oddSet (x i) k).card)
  set ord := A.filter (fun i => i + k ≤ L ∧ ¬ 3 * k < 5 * (oddSet (x i) k).card)
  have hcover : A ⊆ term ∪ exc ∪ ord := by
    intro i hi
    simp only [term, exc, ord, mem_union, mem_filter]
    by_cases h1 : L < i + k
    · exact Or.inl (Or.inl ⟨hi, h1⟩)
    · by_cases h2 : 3 * k < 5 * (oddSet (x i) k).card
      · exact Or.inl (Or.inr ⟨hi, by omega, h2⟩)
      · exact Or.inr ⟨hi, by omega, h2⟩
  -- terminal indices: at most `k`
  have hterm : term.card ≤ k := by
    have hsub : term ⊆ Ico (L + 1 - k) (L + 1) := by
      intro i hi
      simp only [term, A, mem_filter, mem_range] at hi
      simp only [mem_Ico]
      omega
    calc term.card ≤ (Ico (L + 1 - k) (L + 1)).card := card_le_card hsub
      _ ≤ k := by simp only [Nat.card_Ico]; omega
  -- exceptional indices: inject into exceptional parity words
  have hexc : exc.card ≤ (exceptional k).card := by
    apply card_le_card_of_injOn (fun i => oddSet (x i) k)
    · intro i hi
      simp only [exc, A, mem_filter, mem_range, coe_filter, Set.mem_ofPred_eq] at hi
      simp only [exceptional, coe_filter, mem_powerset, Set.mem_ofPred_eq]
      exact ⟨filter_subset _ _, hi.2.2⟩
    · intro i hi j hj hij
      simp only [exc, A, mem_filter, mem_range, coe_filter, Set.mem_ofPred_eq] at hi hj
      have := oddSet_injOn k (hx.1 i (by omega)) hi.1.2 (hx.1 j (by omega)) hj.1.2 hij
      exact hx.2.1 i (by omega) j (by omega) this
  -- ordinary indices: inject into their `k`-step endpoints
  have hord : ord.card ≤ 2 * 3 ^ (3 * k / 5) := by
    calc ord.card ≤ (Icc 1 (2 * 3 ^ (3 * k / 5))).card := by
          apply card_le_card_of_injOn (fun i => x (i + k))
          · intro i hi
            simp only [ord, A, mem_filter, mem_range, coe_filter, Set.mem_ofPred_eq] at hi
            simp only [coe_Icc, Set.mem_Icc]
            refine ⟨hx.1 _ hi.2.1, ?_⟩
            rw [hx.eq_iterate i k hi.2.1]
            have hle := two_pow_mul_iterate_le (x i) k
            set a := (oddSet (x i) k).card
            have ha : a ≤ 3 * k / 5 := by omega
            have h3 : 3 ^ a ≤ 3 ^ (3 * k / 5) := Nat.pow_le_pow_right (by norm_num) ha
            have h2 : 2 ^ k * collatzT^[k] (x i) ≤ 2 ^ k * (2 * 3 ^ (3 * k / 5)) :=
              calc 2 ^ k * collatzT^[k] (x i) ≤ 3 ^ a * (x i + 2 ^ k) := hle
                _ ≤ 3 ^ (3 * k / 5) * (2 ^ k + 2 ^ k) := by gcongr; exact hi.1.2
                _ = 2 ^ k * (2 * 3 ^ (3 * k / 5)) := by ring
            exact Nat.le_of_mul_le_mul_left h2 (by positivity)
          · intro i hi j hj hij
            simp only [ord, A, mem_filter, mem_range, coe_filter, Set.mem_ofPred_eq] at hi hj
            have := hx.2.1 (i + k) hi.2.1 (j + k) hj.2.1 hij
            omega
      _ = 2 * 3 ^ (3 * k / 5) := by simp
  calc A.card ≤ (term ∪ exc ∪ ord).card := card_le_card hcover
    _ ≤ term.card + exc.card + ord.card :=
        (card_union_le _ _).trans (by gcongr; exact card_union_le _ _)
    _ ≤ k + (exceptional k).card + 2 * 3 ^ (3 * k / 5) := by gcongr

/-- The census bound `#{i <= L : x_i <= 2^k} <= 4 * s^(39k)`. -/
theorem census {L : ℕ} {x : ℕ → ℕ} (hx : IsDistinctPrefix L x) (k : ℕ) :
    (((range (L + 1)).filter (fun i => x i ≤ 2 ^ k)).card : ℝ) ≤ 4 * s40 ^ (39 * k) := by
  have h := census_nat hx k
  have h' : (((range (L + 1)).filter (fun i => x i ≤ 2 ^ k)).card : ℝ) ≤
      k + (exceptional k).card + 2 * (3 : ℝ) ^ (3 * k / 5) := by
    exact_mod_cast h
  linarith [cast_le_s_pow k, card_exceptional_le k, three_pow_le k]

/-! Shells and the reciprocal sum -/

theorem one_lt_s40 : 1 < s40 := by
  have h : (1 : ℝ) ^ 40 < s40 ^ 40 := by rw [s40_pow_forty]; norm_num
  exact (pow_lt_pow_iff_left₀ (by norm_num) s40_pos.le (by norm_num)).1 h

theorem inv_s40_eq : s40⁻¹ = (2 : ℝ) ^ (-(1 : ℝ) / 40) := by
  unfold s40
  rw [neg_div, Real.rpow_neg (by norm_num)]

/-- One shell: `s^(39(j+1)) * (1/2)^j = s^39 * s^(-j)`. -/
theorem shell_weight (j : ℕ) :
    s40 ^ (39 * (j + 1)) * (1 / 2 : ℝ) ^ j = s40 ^ 39 * s40⁻¹ ^ j := by
  have hsρ : s40 * s40⁻¹ = 1 := mul_inv_cancel₀ s40_pos.ne'
  have hhalf : (1 / 2 : ℝ) = s40⁻¹ ^ 40 := by rw [inv_pow, s40_pow_forty, one_div]
  rw [hhalf]
  calc s40 ^ (39 * (j + 1)) * (s40⁻¹ ^ 40) ^ j
      = s40 ^ 39 * s40⁻¹ ^ j * (s40 * s40⁻¹) ^ (39 * j) := by ring
    _ = s40 ^ 39 * s40⁻¹ ^ j := by rw [hsρ, one_pow, mul_one]

/-- `s^(-J) <= s * M^(-1/40)` for `J = floor(log_2 floor(M))`. -/
theorem inv_s40_pow_le {M : ℝ} (hM : 1 ≤ M) :
    s40⁻¹ ^ Nat.log 2 ⌊M⌋₊ ≤ s40 * M ^ (-(1 : ℝ) / 40) := by
  set J := Nat.log 2 ⌊M⌋₊
  have hM0 : 0 ≤ M := by linarith
  have hlt : M < 2 ^ (J + 1) := by
    have h1 := Nat.lt_floor_add_one M
    have h2 : ⌊M⌋₊ + 1 ≤ 2 ^ (J + 1) := Nat.lt_pow_succ_log_self (by norm_num) _
    have h2' : ((⌊M⌋₊ : ℕ) : ℝ) + 1 ≤ 2 ^ (J + 1) := by exact_mod_cast h2
    linarith
  have hroot : M ^ ((1 : ℝ) / 40) < s40 ^ (J + 1) := by
    have hpow : (M ^ ((1 : ℝ) / 40)) ^ 40 = M := by
      rw [one_div]
      exact Real.rpow_inv_natCast_pow hM0 (by norm_num)
    have hpow' : (s40 ^ (J + 1)) ^ 40 = 2 ^ (J + 1) := by
      rw [← pow_mul, mul_comm, pow_mul, s40_pow_forty]
    rw [← pow_lt_pow_iff_left₀ (Real.rpow_nonneg hM0 _) (pow_nonneg s40_pos.le _)
      (by norm_num : (40 : ℕ) ≠ 0), hpow, hpow']
    exact hlt
  have hMpos : 0 < M ^ ((1 : ℝ) / 40) := Real.rpow_pos_of_pos (by linarith) _
  rw [neg_div, Real.rpow_neg hM0]
  calc s40⁻¹ ^ J = s40 * (s40 ^ (J + 1))⁻¹ := by
        rw [pow_succ, mul_inv, inv_pow, mul_left_comm, mul_inv_cancel₀ s40_pos.ne', mul_one]
    _ ≤ s40 * (M ^ ((1 : ℝ) / 40))⁻¹ :=
        mul_le_mul_of_nonneg_left (inv_anti₀ hMpos hroot.le) s40_pos.le

/-- The reciprocal bound `sum_(i<=L) 1/x_i <= K * M^(-1/40)`. -/
theorem reciprocal {L : ℕ} {x : ℕ → ℕ} (hx : IsDistinctPrefix L x) {M : ℝ} (hM : 1 ≤ M)
    (hxM : ∀ i ≤ L, M ≤ x i) :
    ∑ i ∈ range (L + 1), 1 / (x i : ℝ) ≤ reciprocalConst * M ^ (-(1 : ℝ) / 40) := by
  set ρ := s40⁻¹
  set J := Nat.log 2 ⌊M⌋₊
  set g : ℕ → ℕ := fun i => Nat.log 2 (x i)
  set N := (∑ i ∈ range (L + 1), x i) + 1
  have hρ0 : 0 ≤ ρ := inv_nonneg.2 s40_pos.le
  have hρ1 : ρ < 1 := inv_lt_one_of_one_lt₀ one_lt_s40
  have h4 : 0 ≤ 4 * s40 ^ 39 := by have := s40_pos; positivity
  -- each term is at most `(1/2)^(g i)`
  have hterm : ∀ i ∈ range (L + 1), 1 / (x i : ℝ) ≤ (1 / 2 : ℝ) ^ g i := by
    intro i hi
    have hi' : i ≤ L := by simp only [mem_range] at hi; omega
    have hpos := hx.1 i hi'
    have h2 : 2 ^ g i ≤ x i := Nat.pow_log_le_self 2 hpos.ne'
    have h2' : (2 : ℝ) ^ g i ≤ x i := by exact_mod_cast h2
    rw [one_div_pow]
    exact one_div_le_one_div_of_le (by positivity) h2'
  -- every index lies in a shell `J <= g i < N`
  have hmaps : ∀ i ∈ range (L + 1), g i ∈ Ico J N := by
    intro i hi
    have hi' : i ≤ L := by simp only [mem_range] at hi; omega
    have hpos := hx.1 i hi'
    simp only [mem_Ico]
    constructor
    · exact Nat.log_mono_right (Nat.floor_le_of_le (hxM i hi'))
    · have h1 : g i < 2 ^ g i := Nat.lt_two_pow_self
      have h2 : 2 ^ g i ≤ x i := Nat.pow_log_le_self 2 hpos.ne'
      have h3 : x i ≤ ∑ i ∈ range (L + 1), x i :=
        single_le_sum (fun _ _ => Nat.zero_le _) hi
      omega
  -- one shell costs at most `4 * s^39 * ρ^j`
  have hshell : ∀ j ∈ Ico J N,
      ∑ i ∈ (range (L + 1)).filter (fun i => g i = j), (1 / 2 : ℝ) ^ g i ≤
        4 * s40 ^ 39 * ρ ^ j := by
    intro j _
    have hcongr : ∑ i ∈ (range (L + 1)).filter (fun i => g i = j), (1 / 2 : ℝ) ^ g i =
        ((range (L + 1)).filter (fun i => g i = j)).card * (1 / 2 : ℝ) ^ j := by
      rw [← nsmul_eq_mul, ← sum_const]
      exact sum_congr rfl (fun i hi => by rw [(mem_filter.1 hi).2])
    have hsub : (range (L + 1)).filter (fun i => g i = j) ⊆
        (range (L + 1)).filter (fun i => x i ≤ 2 ^ (j + 1)) := by
      intro i hi
      simp only [mem_filter] at hi ⊢
      refine ⟨hi.1, ?_⟩
      have := Nat.lt_pow_succ_log_self (by norm_num : 1 < 2) (x i)
      rw [show Nat.log 2 (x i) = j from hi.2] at this
      exact this.le
    have hcard : (((range (L + 1)).filter (fun i => g i = j)).card : ℝ) ≤
        4 * s40 ^ (39 * (j + 1)) :=
      (Nat.cast_le.2 (card_le_card hsub)).trans (census hx (j + 1))
    rw [hcongr]
    calc (((range (L + 1)).filter (fun i => g i = j)).card : ℝ) * (1 / 2 : ℝ) ^ j
        ≤ 4 * s40 ^ (39 * (j + 1)) * (1 / 2 : ℝ) ^ j := by gcongr
      _ = 4 * s40 ^ 39 * ρ ^ j := by rw [mul_assoc, shell_weight, ← mul_assoc]
  calc ∑ i ∈ range (L + 1), 1 / (x i : ℝ)
      ≤ ∑ i ∈ range (L + 1), (1 / 2 : ℝ) ^ g i := sum_le_sum hterm
    _ = ∑ j ∈ Ico J N,
          ∑ i ∈ (range (L + 1)).filter (fun i => g i = j), (1 / 2 : ℝ) ^ g i :=
        (sum_fiberwise_of_maps_to hmaps _).symm
    _ ≤ ∑ j ∈ Ico J N, 4 * s40 ^ 39 * ρ ^ j := sum_le_sum hshell
    _ = 4 * s40 ^ 39 * ∑ j ∈ Ico J N, ρ ^ j := by rw [mul_sum]
    _ ≤ 4 * s40 ^ 39 * (ρ ^ J / (1 - ρ)) :=
        mul_le_mul_of_nonneg_left (geom_sum_Ico_le_of_lt_one hρ0 hρ1) h4
    _ ≤ 4 * s40 ^ 39 * (s40 * M ^ (-(1 : ℝ) / 40) / (1 - ρ)) := by
        have : 0 < 1 - ρ := by linarith
        exact mul_le_mul_of_nonneg_left (div_le_div_of_nonneg_right (inv_s40_pow_le hM) this.le) h4
    _ = reciprocalConst * M ^ (-(1 : ℝ) / 40) := by
        rw [reciprocalConst, ← inv_s40_eq]
        have : s40 ^ 39 * s40 = 2 := by rw [← pow_succ, s40_pow_forty]
        calc 4 * s40 ^ 39 * (s40 * M ^ (-(1 : ℝ) / 40) / (1 - ρ))
            = 4 * (s40 ^ 39 * s40) * M ^ (-(1 : ℝ) / 40) / (1 - ρ) := by ring
          _ = 8 / (1 - ρ) * M ^ (-(1 : ℝ) / 40) := by rw [this]; ring

/-! The carry -/

/-- The carry bound `C_L <= (K/3) * M^(-1/40)`, from `ln(1 + y) <= y`. -/
theorem carry {L : ℕ} {x : ℕ → ℕ} (hx : IsDistinctPrefix L x) {M : ℝ} (hM : 1 ≤ M)
    (hxM : ∀ i ≤ L, M ≤ x i) :
    prefixCarry L x ≤ reciprocalConst / 3 * M ^ (-(1 : ℝ) / 40) := by
  have hrec := reciprocal hx hM hxM
  have hnn : ∀ i ∈ range (L + 1), 0 ≤ 1 / (3 * (x i : ℝ)) := fun i _ => by positivity
  calc prefixCarry L x
      ≤ ∑ i ∈ (range L).filter (fun i => x i % 2 = 1), 1 / (3 * (x i : ℝ)) := by
        apply sum_le_sum
        intro i _
        have hpos : 0 < 1 + 1 / (3 * (x i : ℝ)) := by positivity
        linarith [Real.log_le_sub_one_of_pos hpos]
    _ ≤ ∑ i ∈ range (L + 1), 1 / (3 * (x i : ℝ)) := by
        apply sum_le_sum_of_subset_of_nonneg _ (fun i hi _ => hnn i hi)
        intro i hi
        simp only [mem_filter, mem_range] at hi ⊢
        omega
    _ = (∑ i ∈ range (L + 1), 1 / (x i : ℝ)) / 3 := by
        rw [sum_div]
        exact sum_congr rfl (fun i _ => by rw [div_div, mul_comm])
    _ ≤ reciprocalConst * M ^ (-(1 : ℝ) / 40) / 3 := by gcongr
    _ = reciprocalConst / 3 * M ^ (-(1 : ℝ) / 40) := by ring

/-! The claim -/

theorem claim : statement :=
  ⟨fun _ _ hx k => by rw [rpow_census_eq]; exact census hx k,
    fun _ _ hx _ hM hxM => reciprocal hx hM hxM,
    fun _ _ hx _ hM hxM => carry hx hM hxM⟩

end Collatz.L6000
