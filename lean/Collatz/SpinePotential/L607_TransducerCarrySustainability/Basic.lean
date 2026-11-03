/-
Collatz/SpinePotential/L607_TransducerCarrySustainability/Basic.lean --
foundational lemmas for claim L607's proof (and L608's, L609's): the AFS
recursion and length classes (N1), the boundary sequence and its
constant `M`, the doubling run (C1(G)), the append-1 law, the offset
criterion (N2), and the even-pass enumeration of a positive orbit.
-/
import Collatz.SpinePotential.L607_TransducerCarrySustainability.Statement

namespace Collatz.L607

open Filter

/-! ### The AFS recursion and length classes -/

/-- The digit word of `0` is empty. -/
theorem afsDigits_zero : afsDigits 0 = [] := rfl

/-- The digit recursion: the low digit of `n ≥ 1` is `2n mod 3`, followed by the digits of `⌊2n/3⌋`.
-/
theorem afsDigits_of_pos {n : ℕ} (hn : 1 ≤ n) :
    afsDigits n = (2 * n % 3) :: afsDigits (2 * n / 3) := by
  rw [afsDigits_eq]
  simp only [show n ≠ 0 by omega, ite_false]

/-- `ell(0) = 0`. -/
theorem afsLen_zero : afsLen 0 = 0 := rfl

/-- The length recursion `ell(n) = ell(⌊2n/3⌋) + 1` for `n ≥ 1`. -/
theorem afsLen_of_pos {n : ℕ} (hn : 1 ≤ n) : afsLen n = afsLen (2 * n / 3) + 1 := by
  simp only [afsLen, afsDigits_of_pos hn, List.length_cons]

private theorem afsClassStart_add_two (k : ℕ) :
    afsClassStart (k + 1 + 1) = (3 * afsClassStart (k + 1) + 1) / 2 := rfl

private theorem afsClassStart_lt_succ (k : ℕ) : afsClassStart k < afsClassStart (k + 1) := by
  induction k with
  | zero => decide
  | succ k ih => rw [afsClassStart_add_two]; omega

/-- One AFS digit step moves the class boundary one index: for `n ≥ 1`,
`n_{j+1} ≤ n` iff `n_j ≤ ⌊2n/3⌋`. -/
private theorem afsClassStart_succ_le_iff (j : ℕ) {n : ℕ} (hn : 1 ≤ n) :
    afsClassStart (j + 1) ≤ n ↔ afsClassStart j ≤ 2 * n / 3 := by
  rcases j with _ | j
  · show 1 ≤ n ↔ 0 ≤ 2 * n / 3
    omega
  · rw [afsClassStart_add_two]; omega

/-- N1, proved ahead of its public statement (`afsLen_eq_iff`). -/
private theorem afsLen_eq_iff_aux (n k : ℕ) :
    afsLen n = k ↔ afsClassStart k ≤ n ∧ n < afsClassStart (k + 1) := by
  induction n using Nat.strong_induction_on generalizing k with
  | _ n ih =>
    rcases Nat.eq_zero_or_pos n with rfl | hn
    · rcases k with _ | k
      · decide
      · have := afsClassStart_lt_succ k
        rw [afsLen_zero]; omega
    · rw [afsLen_of_pos hn]
      rcases k with _ | k
      · have h0 : afsClassStart 0 = 0 := rfl
        have h1 : afsClassStart (0 + 1) = 1 := rfl
        omega
      · have h1 := afsClassStart_succ_le_iff k hn
        have h2 := afsClassStart_succ_le_iff (k + 1) hn
        rw [Nat.add_right_cancel_iff, ih _ (by omega) k]
        omega

/-- The length is monotone. -/
theorem afsLen_mono : Monotone afsLen := by
  intro a b hab
  by_contra h
  have h1 := ((afsLen_eq_iff_aux a _).1 rfl).1
  have h2 := ((afsLen_eq_iff_aux b _).1 rfl).2
  have h3 := (strictMono_nat_of_lt_succ afsClassStart_lt_succ).monotone
    (show afsLen b + 1 ≤ afsLen a by omega)
  omega

/-- The class-start recursion `n_{k+1} = ⌈3 n_k / 2⌉` for `k ≥ 1`. -/
theorem afsClassStart_succ {k : ℕ} (hk : 1 ≤ k) :
    afsClassStart (k + 1) = (3 * afsClassStart k + 1) / 2 := by
  obtain ⟨j, rfl⟩ : ∃ j, k = j + 1 := ⟨k - 1, by omega⟩
  rfl

/-- The class starts are strictly increasing. -/
theorem afsClassStart_strictMono : StrictMono afsClassStart :=
  strictMono_nat_of_lt_succ afsClassStart_lt_succ

/-- `n_k ≥ 1` for `k ≥ 1`. -/
theorem one_le_afsClassStart {k : ℕ} (hk : 1 ≤ k) : 1 ≤ afsClassStart k := by
  have h := afsClassStart_strictMono (show 0 < k by omega)
  have h0 : afsClassStart 0 = 0 := rfl
  omega

/-- N1 for every `n` and `k` (index 0 is the junk class `{0}`). -/
theorem afsLen_eq_iff (n k : ℕ) :
    afsLen n = k ↔ afsClassStart k ≤ n ∧ n < afsClassStart (k + 1) :=
  afsLen_eq_iff_aux n k

/-- `n_k` has length `k`. -/
theorem afsLen_afsClassStart (k : ℕ) : afsLen (afsClassStart k) = k :=
  (afsLen_eq_iff _ _).2 ⟨le_rfl, afsClassStart_strictMono (Nat.lt_succ_self k)⟩

/-- Every `n` lies at or above the start of its class. -/
theorem afsClassStart_afsLen_le (n : ℕ) : afsClassStart (afsLen n) ≤ n :=
  ((afsLen_eq_iff n _).1 rfl).1

/-- Every `n` lies below the start of the next class. -/
theorem lt_afsClassStart_afsLen_succ (n : ℕ) : n < afsClassStart (afsLen n + 1) :=
  ((afsLen_eq_iff n _).1 rfl).2

/-- Positive values have positive length. -/
theorem one_le_afsLen {n : ℕ} (hn : 1 ≤ n) : 1 ≤ afsLen n := by
  rw [afsLen_of_pos hn]; omega

/-- `r^(k-1) ≤ n_k ≤ 2 r^(k-1) - 1` for `k ≥ 1`. -/
theorem afsClassStart_bounds {k : ℕ} (hk : 1 ≤ k) :
    ((3 : ℝ) / 2) ^ (k - 1) ≤ afsClassStart k ∧
      (afsClassStart k : ℝ) ≤ 2 * ((3 : ℝ) / 2) ^ (k - 1) - 1 := by
  obtain ⟨j, rfl⟩ : ∃ j, k = j + 1 := ⟨k - 1, by omega⟩
  rw [Nat.add_sub_cancel]
  clear hk
  induction j with
  | zero => norm_num [afsClassStart]
  | succ j ih =>
    have h := afsClassStart_add_two j
    have h1 : (2 * afsClassStart (j + 1 + 1) : ℝ) ≤ 3 * afsClassStart (j + 1) + 1 := by
      exact_mod_cast (show 2 * afsClassStart (j + 1 + 1) ≤ 3 * afsClassStart (j + 1) + 1 by
        omega)
    have h2 : (3 * afsClassStart (j + 1) : ℝ) ≤ 2 * afsClassStart (j + 1 + 1) := by
      exact_mod_cast (show 3 * afsClassStart (j + 1) ≤ 2 * afsClassStart (j + 1 + 1) by
        omega)
    rw [pow_succ]
    constructor <;> linarith [ih.1, ih.2]

/-- `s_k = ⌈n_k/2⌉` for `k ≥ 1`. -/
theorem afsClassSize_eq {k : ℕ} (hk : 1 ≤ k) :
    afsClassSize k = (afsClassStart k + 1) / 2 := by
  unfold afsClassSize
  rw [afsClassStart_succ hk]
  omega

/-! ### The constant `M` and the jitter `theta_k` -/

/-- The normalized class starts `n_k / r^k` are nondecreasing. -/
theorem afsClassStart_div_monotone :
    Monotone (fun k : ℕ => (afsClassStart k : ℝ) / (3 / 2) ^ k) := by
  refine monotone_nat_of_le_succ fun k => ?_
  have h2 : (3 * afsClassStart k : ℝ) ≤ 2 * afsClassStart (k + 1) := by
    rcases k with _ | k
    · norm_num [afsClassStart]
    · exact_mod_cast (show 3 * afsClassStart (k + 1) ≤ 2 * afsClassStart (k + 1 + 1) by
        rw [afsClassStart_add_two]; omega)
  have hpos : (0 : ℝ) < (3 / 2) ^ k := by positivity
  rw [div_le_div_iff₀ (by positivity) (by positivity), pow_succ]
  nlinarith

/-- The tail sequence `(n_k + 1) / r^k` is nonincreasing from `k = 1`. -/
private theorem afsClassStart_tail_step {k : ℕ} (hk : 1 ≤ k) :
    ((afsClassStart (k + 1) : ℝ) + 1) / (3 / 2) ^ (k + 1) ≤
      ((afsClassStart k : ℝ) + 1) / (3 / 2) ^ k := by
  have h := afsClassStart_succ hk
  have h1 : (2 * afsClassStart (k + 1) : ℝ) ≤ 3 * afsClassStart k + 1 := by
    exact_mod_cast (show 2 * afsClassStart (k + 1) ≤ 3 * afsClassStart k + 1 by omega)
  have hpos : (0 : ℝ) < (3 / 2) ^ k := by positivity
  rw [div_le_div_iff₀ (by positivity) (by positivity), pow_succ]
  nlinarith

/-- Every `n_k / r^k` is at most the tail value `(n_K + 1) / r^K`, `K ≥ 1`. -/
private theorem afsClassStart_div_le_tail {K : ℕ} (hK : 1 ≤ K) (k : ℕ) :
    (afsClassStart k : ℝ) / (3 / 2) ^ k ≤ ((afsClassStart K : ℝ) + 1) / (3 / 2) ^ K := by
  have hanti : ∀ j, ((afsClassStart (K + j) : ℝ) + 1) / (3 / 2) ^ (K + j) ≤
      ((afsClassStart K : ℝ) + 1) / (3 / 2) ^ K := by
    intro j
    induction j with
    | zero => simp
    | succ j ih => exact (afsClassStart_tail_step (k := K + j) (by omega)).trans ih
  rcases le_total k K with h | h
  · exact (afsClassStart_div_monotone h).trans
      (div_le_div_of_nonneg_right (by linarith) (by positivity))
  · obtain ⟨j, rfl⟩ := Nat.exists_eq_add_of_le h
    exact (div_le_div_of_nonneg_right (by linarith) (by positivity)).trans (hanti j)

private theorem afsClassStart_div_bddAbove :
    BddAbove (Set.range (fun k : ℕ => (afsClassStart k : ℝ) / (3 / 2) ^ k)) :=
  ⟨_, by rintro _ ⟨k, rfl⟩; exact afsClassStart_div_le_tail le_rfl k⟩

/-- The normalized class starts `n_k / r^k` converge to `M`. -/
theorem afsClassStart_div_tendsto :
    Tendsto (fun k : ℕ => (afsClassStart k : ℝ) / (3 / 2) ^ k) atTop (nhds afsM) :=
  tendsto_atTop_ciSup afsClassStart_div_monotone afsClassStart_div_bddAbove

/-- `n_k / r^k ≤ M` for every `k`. -/
theorem afsClassStart_div_le_afsM (k : ℕ) :
    (afsClassStart k : ℝ) / (3 / 2) ^ k ≤ afsM :=
  le_ciSup afsClassStart_div_bddAbove k

/-- `M ≤ (n_K + 1) / r^K` for `K ≥ 1`. -/
private theorem afsM_le_tail {K : ℕ} (hK : 1 ≤ K) :
    afsM ≤ ((afsClassStart K : ℝ) + 1) / (3 / 2) ^ K :=
  ciSup_le (afsClassStart_div_le_tail hK)

/-- `1 < M < 11/10` (`M = 1.0815...`). -/
theorem afsM_bounds : 1 < afsM ∧ afsM < 11 / 10 := by
  have h7 : afsClassStart 7 = 18 := by decide
  have h10 : afsClassStart 10 = 62 := by decide
  have hlo := afsClassStart_div_le_afsM 7
  have hhi := afsM_le_tail (K := 10) (by norm_num)
  rw [h7] at hlo
  rw [h10] at hhi
  norm_num at hlo hhi
  constructor <;> linarith

/-- `0 ≤ theta_k ≤ 1` for `k ≥ 1` (N9's two-sided unit bound). -/
theorem afsTheta_bounds {k : ℕ} (hk : 1 ≤ k) : 0 ≤ afsTheta k ∧ afsTheta k ≤ 1 := by
  have hpos : (0 : ℝ) < (3 / 2) ^ k := by positivity
  have hlo := afsClassStart_div_le_afsM k
  have hhi := afsM_le_tail hk
  rw [div_le_iff₀ hpos] at hlo
  rw [le_div_iff₀ hpos] at hhi
  unfold afsTheta
  constructor <;> linarith

/-! ### The doubling run, the append-1 law, the offset criterion -/

private theorem afsDoubleRun_length (c : ℕ) (w : List ℕ) :
    (afsDoubleRun c w).1.length = w.length := by
  induction w generalizing c with
  | nil => rfl
  | cons a w ih => simp [afsDoubleRun, ih]

/-- C1(G) with an incoming carry `c ≤ 2`: the doubling run from carry
`c` followed by its terminal carry's expansion is `⟨2m + c⟩`, and the
terminal carry stays at most `2`. -/
private theorem afsDigits_two_mul_add (m : ℕ) : ∀ c ≤ 2,
    afsDigits (2 * m + c) =
        (afsDoubleRun c (afsDigits m)).1 ++ afsDigits (afsDoubleRun c (afsDigits m)).2 ∧
      (afsDoubleRun c (afsDigits m)).2 ≤ 2 := by
  induction m using Nat.strong_induction_on with
  | _ m ih =>
    intro c hc
    rcases Nat.eq_zero_or_pos m with rfl | hm
    · simp [afsDigits_zero, afsDoubleRun, hc]
    · obtain ⟨h1, h2⟩ := ih (2 * m / 3) (by omega) ((2 * (2 * m % 3) + 2 * c) / 3) (by omega)
      have e1 : 2 * (2 * m + c) % 3 = (2 * (2 * m % 3) + 2 * c) % 3 := by omega
      have e2 : 2 * (2 * m + c) / 3 = 2 * (2 * m / 3) + (2 * (2 * m % 3) + 2 * c) / 3 := by
        omega
      rw [afsDigits_of_pos hm, afsDigits_of_pos (show 1 ≤ 2 * m + c by omega), e1, e2, h1]
      exact ⟨rfl, h2⟩

/-- C1(G): the doubling run followed by its terminal carry's own
expansion is the canonical doubled tape. -/
theorem afsDigits_two_mul (m : ℕ) :
    afsDigits (2 * m) = (afsDoubleRun 0 (afsDigits m)).1 ++ afsDigits (afsTermCarry m) :=
  (afsDigits_two_mul_add m 0 (Nat.zero_le _)).1

private theorem afsLen_two_mul (m : ℕ) :
    afsLen (2 * m) = afsLen m + afsLen (afsTermCarry m) := by
  unfold afsLen
  rw [afsDigits_two_mul, List.length_append, afsDoubleRun_length]

/-- The terminal carry of the doubling run of a positive `m` is `1` or `2`. -/
theorem afsTermCarry_mem {m : ℕ} (hm : 1 ≤ m) : afsTermCarry m = 1 ∨ afsTermCarry m = 2 := by
  have hle : afsTermCarry m ≤ 2 := (afsDigits_two_mul_add m 0 (Nat.zero_le _)).2
  have hlen := afsLen_two_mul m
  have hgt : afsLen m < afsLen (2 * m) := by
    have hL := one_le_afsLen hm
    have h1 := afsClassStart_afsLen_le m
    have h2 := afsClassStart_succ hL
    have h3 := one_le_afsClassStart hL
    have h4 := afsLen_mono (show afsClassStart (afsLen m + 1) ≤ 2 * m by omega)
    rw [afsLen_afsClassStart] at h4
    omega
  have h0 : afsTermCarry m ≠ 0 := by
    intro h0
    rw [h0, afsLen_zero] at hlen
    omega
  omega

/-- The offset is the length drop of the halving pass. -/
theorem afsOffset_add_afsLen_half {x : ℕ} (hx : x % 2 = 0) :
    afsOffset x + afsLen (x / 2) = afsLen x := by
  obtain ⟨y, rfl⟩ : ∃ y, x = 2 * y := ⟨x / 2, by omega⟩
  unfold afsOffset
  rw [show 2 * y / 2 = y by omega, afsLen_two_mul]
  omega

/-- The offset of an even `x ≥ 2` is `1` or `2`. -/
theorem afsOffset_mem {x : ℕ} (hx : x % 2 = 0) (hx2 : 2 ≤ x) :
    afsOffset x = 1 ∨ afsOffset x = 2 := by
  unfold afsOffset
  rcases afsTermCarry_mem (show 1 ≤ x / 2 by omega) with h | h <;> rw [h] <;> decide

/-- `j ≤ ell(n)` iff `n_j ≤ n`. -/
private theorem le_afsLen_iff (j n : ℕ) : j ≤ afsLen n ↔ afsClassStart j ≤ n := by
  constructor
  · intro h
    exact (afsClassStart_strictMono.monotone h).trans (afsClassStart_afsLen_le n)
  · intro h
    have := afsLen_mono h
    rwa [afsLen_afsClassStart] at this

/-- N2: `delta = 1` iff `x ≥ 2 n_{k-1}`. -/
theorem afsOffset_eq_one_iff {x : ℕ} (hx : x % 2 = 0) (hx2 : 2 ≤ x) :
    afsOffset x = 1 ↔ 2 * afsClassStart (afsLen x - 1) ≤ x := by
  have h1 := afsOffset_add_afsLen_half hx
  have h2 := afsOffset_mem hx hx2
  have h3 := le_afsLen_iff (afsLen x - 1) (x / 2)
  omega

/-- The append-1 law: the odd step prepends the forced digit `1`. -/
theorem afsDigits_collatzT_of_odd {x : ℕ} (hx : x % 2 = 1) :
    afsDigits (collatzT x) = 1 :: afsDigits x := by
  rw [collatzT_of_odd hx, afsDigits_of_pos (by omega)]
  have e1 : 2 * ((3 * x + 1) / 2) % 3 = 1 := by omega
  have e2 : 2 * ((3 * x + 1) / 2) / 3 = x := by omega
  rw [e1, e2]

/-- An odd step lengthens the tape by one letter. -/
theorem afsLen_collatzT_of_odd {x : ℕ} (hx : x % 2 = 1) :
    afsLen (collatzT x) = afsLen x + 1 := by
  unfold afsLen
  rw [afsDigits_collatzT_of_odd hx, List.length_cons]

/-! ### Orbits and the even-pass enumeration -/

/-- A positive orbit stays positive. -/
theorem one_le_iterate {n : ℕ} (hn : 1 ≤ n) (t : ℕ) : 1 ≤ collatzT^[t] n := by
  induction t with
  | zero => exact hn
  | succ t ih =>
    rw [Function.iterate_succ_apply']
    generalize collatzT^[t] n = y at ih ⊢
    unfold collatzT
    split <;> omega

/-- `d` odd steps from `x`: `2^d (T^d(x) + 1) = 3^d (x + 1)`. -/
private theorem two_pow_mul_iterate_of_odd {x d : ℕ}
    (h : ∀ j < d, collatzT^[j] x % 2 = 1) :
    2 ^ d * (collatzT^[d] x + 1) = 3 ^ d * (x + 1) := by
  induction d with
  | zero => simp
  | succ d ih =>
    have hodd := h d (by omega)
    specialize ih (fun j hj => h j (by omega))
    rw [Function.iterate_succ_apply', collatzT_of_odd hodd, pow_succ, pow_succ]
    generalize collatzT^[d] x = y at ih hodd ⊢
    have e : 2 * ((3 * y + 1) / 2 + 1) = 3 * (y + 1) := by omega
    calc 2 ^ d * 2 * ((3 * y + 1) / 2 + 1) = 2 ^ d * (2 * ((3 * y + 1) / 2 + 1)) := by ring
      _ = 3 * (2 ^ d * (y + 1)) := by rw [e]; ring
      _ = 3 ^ d * 3 * (x + 1) := by rw [ih]; ring

/-- A positive orbit has infinitely many even times. -/
theorem evenTimes_infinite {n : ℕ} (_hn : 1 ≤ n) :
    {t : ℕ | collatzT^[t] n % 2 = 0}.Infinite := by
  intro hfin
  obtain ⟨N, hN⟩ := hfin.bddAbove
  have hodd : ∀ j, collatzT^[j] (collatzT^[N + 1] n) % 2 = 1 := by
    intro j
    rw [← Function.iterate_add_apply]
    by_contra h
    have h0 : collatzT^[j + (N + 1)] n % 2 = 0 := by omega
    have := mem_upperBounds.1 hN (j + (N + 1)) h0
    omega
  set x := collatzT^[N + 1] n
  have key := two_pow_mul_iterate_of_odd (x := x) (d := x + 1) (fun j _ => hodd j)
  have hdvd : 2 ^ (x + 1) ∣ x + 1 := by
    have h1 : 2 ^ (x + 1) ∣ 3 ^ (x + 1) * (x + 1) := ⟨_, key.symm⟩
    exact (Nat.Coprime.pow (x + 1) (x + 1) (by decide : Nat.Coprime 2 3)).dvd_of_dvd_mul_left
      h1
  have h1 := Nat.le_of_dvd (by omega) hdvd
  have h2 := Nat.lt_two_pow_self (n := x + 1)
  omega

/-- The pass times are strictly increasing. -/
theorem afsPassTime_strictMono {n : ℕ} (hn : 1 ≤ n) : StrictMono (afsPassTime n) :=
  Nat.nth_strictMono (evenTimes_infinite hn)

/-- Every pass source is even. -/
theorem afsPassSource_even {n : ℕ} (hn : 1 ≤ n) (i : ℕ) : afsPassSource n i % 2 = 0 :=
  Nat.nth_mem_of_infinite (evenTimes_infinite hn) i

/-- Every pass source is at least `2`. -/
theorem two_le_afsPassSource {n : ℕ} (hn : 1 ≤ n) (i : ℕ) : 2 ≤ afsPassSource n i := by
  have h1 := afsPassSource_even hn i
  have h2 : 1 ≤ afsPassSource n i := one_le_iterate hn _
  omega

/-- Every pass half is positive. -/
theorem one_le_afsPassHalf {n : ℕ} (hn : 1 ≤ n) (i : ℕ) : 1 ≤ afsPassHalf n i := by
  have := two_le_afsPassSource hn i
  unfold afsPassHalf
  omega

/-- Every even time is a pass time. -/
theorem exists_afsPassTime_eq {n t : ℕ} (_hn : 1 ≤ n) (ht : collatzT^[t] n % 2 = 0) :
    ∃ i, afsPassTime n i = t :=
  ⟨Nat.count _ t, Nat.nth_count ht⟩

/-- Times strictly between consecutive passes are odd. -/
theorem iterate_odd_of_between {n i t : ℕ} (hn : 1 ≤ n)
    (h1 : afsPassTime n i < t) (h2 : t < afsPassTime n (i + 1)) :
    collatzT^[t] n % 2 = 1 := by
  by_contra h
  obtain ⟨j, rfl⟩ := exists_afsPassTime_eq hn (show collatzT^[t] n % 2 = 0 by omega)
  have hm := afsPassTime_strictMono hn
  have := hm.lt_iff_lt.1 h1
  have := hm.lt_iff_lt.1 h2
  omega

/-- Times before the first pass are odd. -/
theorem iterate_odd_of_lt_first {n t : ℕ} (hn : 1 ≤ n) (ht : t < afsPassTime n 0) :
    collatzT^[t] n % 2 = 1 := by
  by_contra h
  obtain ⟨j, rfl⟩ := exists_afsPassTime_eq hn (show collatzT^[t] n % 2 = 0 by omega)
  have := (afsPassTime_strictMono hn).lt_iff_lt.1 ht
  omega

/-- The next pass comes after the halving step and its odd run. -/
theorem afsPassTime_succ {n : ℕ} (hn : 1 ≤ n) (i : ℕ) :
    afsPassTime n (i + 1) = afsPassTime n i + 1 + afsPassRun n i := by
  have := afsPassTime_strictMono hn (show i < i + 1 by omega)
  unfold afsPassRun
  omega

/-- The half of pass `i` is the orbit value one step after the pass. -/
theorem afsPassHalf_eq {n : ℕ} (hn : 1 ≤ n) (i : ℕ) :
    afsPassHalf n i = collatzT^[afsPassTime n i + 1] n := by
  unfold afsPassHalf afsPassSource
  rw [Function.iterate_succ_apply',
    collatzT_of_even (n := collatzT^[afsPassTime n i] n) (afsPassSource_even hn i)]

/-- The odd run after pass `i`: `h_i` odd values, then `x_{i+1}`. -/
theorem afsPassRun_odd {n : ℕ} (hn : 1 ≤ n) (i j : ℕ) (hj : j < afsPassRun n i) :
    collatzT^[j] (afsPassHalf n i) % 2 = 1 := by
  rw [afsPassHalf_eq hn, ← Function.iterate_add_apply]
  have := afsPassTime_succ hn i
  exact iterate_odd_of_between (i := i) hn (by omega) (by omega)

/-- The next source is the odd run applied to the half. -/
theorem afsPassSource_succ {n : ℕ} (hn : 1 ≤ n) (i : ℕ) :
    afsPassSource n (i + 1) = collatzT^[afsPassRun n i] (afsPassHalf n i) := by
  rw [afsPassHalf_eq hn, ← Function.iterate_add_apply,
    show afsPassRun n i + (afsPassTime n i + 1) = afsPassTime n (i + 1) by
      have := afsPassTime_succ hn i
      omega]
  rfl

/-- `h` odd steps send `y` to `r^h (y + 1) - 1`. -/
private theorem iterate_real_of_odd {y h : ℕ} (hodd : ∀ j < h, collatzT^[j] y % 2 = 1) :
    (collatzT^[h] y : ℝ) = ((3 : ℝ) / 2) ^ h * ((y : ℝ) + 1) - 1 := by
  induction h with
  | zero => simp
  | succ h ih =>
    have ho := hodd h (by omega)
    specialize ih (fun j hj => hodd j (by omega))
    rw [Function.iterate_succ_apply', collatzT_of_odd ho]
    have e : 2 * ((3 * collatzT^[h] y + 1) / 2) = 3 * collatzT^[h] y + 1 := by omega
    have e' : (2 : ℝ) * (((3 * collatzT^[h] y + 1) / 2 : ℕ) : ℝ) =
        3 * (collatzT^[h] y : ℝ) + 1 := by
      exact_mod_cast e
    rw [pow_succ]
    linear_combination (1 / 2 : ℝ) * e' + (3 / 2 : ℝ) * ih

/-- `h` odd steps lengthen the tape by `h` (the append-1 law, iterated). -/
private theorem afsLen_iterate_of_odd {y h : ℕ} (hodd : ∀ j < h, collatzT^[j] y % 2 = 1) :
    afsLen (collatzT^[h] y) = afsLen y + h := by
  induction h with
  | zero => rfl
  | succ h ih =>
    rw [Function.iterate_succ_apply', afsLen_collatzT_of_odd (hodd h (by omega)),
      ih (fun j hj => hodd j (by omega))]
    omega

/-- `h` odd steps send `y` to `r^h (y + 1) - 1`. -/
theorem afsPassSource_succ_real {n : ℕ} (hn : 1 ≤ n) (i : ℕ) :
    (afsPassSource n (i + 1) : ℝ) =
      ((3 : ℝ) / 2) ^ afsPassRun n i * ((afsPassHalf n i : ℝ) + 1) - 1 := by
  rw [afsPassSource_succ hn i]
  exact iterate_real_of_odd (afsPassRun_odd hn i)

/-- The odd run lengthens the tape by its length: `ell(x_{i+1}) = ell(y_i) + h_i`. -/
theorem afsLen_afsPassSource_succ {n : ℕ} (hn : 1 ≤ n) (i : ℕ) :
    afsLen (afsPassSource n (i + 1)) = afsLen (afsPassHalf n i) + afsPassRun n i := by
  rw [afsPassSource_succ hn i]
  exact afsLen_iterate_of_odd (afsPassRun_odd hn i)

/-- The odd and the even times before `t` number `t` together. -/
theorem afsOddCount_add_afsEvenCount (n t : ℕ) :
    afsOddCount n t + afsEvenCount n t = t := by
  have h := Finset.card_filter_add_card_filter_not (s := Finset.range t)
    (fun s => collatzT^[s] n % 2 = 1)
  have e : (Finset.range t).filter (fun s => ¬collatzT^[s] n % 2 = 1) =
      (Finset.range t).filter (fun s => collatzT^[s] n % 2 = 0) :=
    Finset.filter_congr (fun s _ => by omega)
  rw [e, Finset.card_range] at h
  exact h

/-- The offsets spent before time `t` are those of the first `E(t)`
passes. -/
theorem afsOffsetSpend_eq {n : ℕ} (hn : 1 ≤ n) (t : ℕ) :
    afsOffsetSpend n t = ∑ i ∈ Finset.range (afsEvenCount n t), afsPassOffset n i := by
  have hinf := evenTimes_infinite hn
  have hcount : afsEvenCount n t = Nat.count (fun s => collatzT^[s] n % 2 = 0) t := by
    rw [Nat.count_eq_card_filter_range]
    rfl
  rw [hcount]
  unfold afsOffsetSpend
  symm
  refine Finset.sum_bij (fun i _ => afsPassTime n i) ?_ ?_ ?_ ?_
  · intro i hi
    rw [Finset.mem_range] at hi
    exact Finset.mem_filter.2
      ⟨Finset.mem_range.2 (Nat.nth_lt_of_lt_count hi), Nat.nth_mem_of_infinite hinf i⟩
  · intro i _ j _ h
    exact (afsPassTime_strictMono hn).injective h
  · intro s hs
    obtain ⟨hs1, hs2⟩ := Finset.mem_filter.1 hs
    exact ⟨Nat.count _ s,
      Finset.mem_range.2 (Nat.count_strict_mono hs2 (Finset.mem_range.1 hs1)),
      Nat.nth_count hs2⟩
  · intro i _
    rfl

/-- A repeated orbit value makes the orbit eventually periodic: every
iterate equals one of the first `b`. -/
private theorem exists_iterate_eq_of_repeat {n a b : ℕ} (hab : a < b)
    (h : collatzT^[a] n = collatzT^[b] n) (k : ℕ) :
    ∃ j < b, collatzT^[k] n = collatzT^[j] n := by
  induction k using Nat.strong_induction_on with
  | _ k ih =>
    by_cases hk : k < b
    · exact ⟨k, hk, rfl⟩
    · obtain ⟨m, rfl⟩ := Nat.exists_eq_add_of_le' (not_lt.1 hk)
      obtain ⟨j, hj, hj'⟩ := ih (m + a) (by omega)
      refine ⟨j, hj, ?_⟩
      rw [Function.iterate_add_apply, ← h, ← Function.iterate_add_apply, hj']

/-- A divergent orbit repeats no value. -/
theorem iterate_injective_of_divergent {n : ℕ} (h : L529.DivergentOrbit n) :
    Function.Injective (fun t => collatzT^[t] n) := by
  have key : ∀ a b, a < b → collatzT^[a] n ≠ collatzT^[b] n := by
    intro a b hab heq
    have hbd : ∀ k, collatzT^[k] n ≤ ∑ j ∈ Finset.range b, collatzT^[j] n := by
      intro k
      obtain ⟨j, hj, hk⟩ := exists_iterate_eq_of_repeat hab heq k
      rw [hk]
      exact Finset.single_le_sum (f := fun j => collatzT^[j] n) (fun _ _ => Nat.zero_le _)
        (Finset.mem_range.2 hj)
    obtain ⟨k, hk⟩ :=
      (Filter.tendsto_atTop.1 h (∑ j ∈ Finset.range b, collatzT^[j] n + 1)).exists
    have := hbd k
    omega
  intro a b hab
  rcases lt_trichotomy a b with hlt | heq | hgt
  · exact absurd hab (key a b hlt)
  · exact heq
  · exact absurd hab.symm (key b a hgt)

end Collatz.L607
