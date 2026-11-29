/-
Collatz/ModelsComputation/L11184_PositiveIntegerProfileControl/Proof.lean
-- proof of claim L11184.

Wiki claim: wiki/theory/models_computation/L11184_positive_integer_profile_control
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Residue selection (`core`): for odd `P`, a power `3^c` and `D ≥ 1` there
  is a positive `n` prime to 6 with `n < 4 * 2^D` and
  `P - n * 3^c = 2^D * (odd)`.
* Tail invariant: `Inv ε k T` says `T = 2^a_k * p / 3^c` with `p` odd;
  one lift (`step`) produces the deposit and the next invariant.
* The deposits are chosen by recursion along the tails `Tseq` with `Tseq 0 =
  S*`; the tails telescope, give the 2-adic sum and the tail valuations.
* Profile formula `profile = 2^(38k+E) n / 3^(30k+E+15)` gives the two
  valuations and the exponential bound; the real series is dominated by
  `C ρ^k q^binom(k,2)` and summed by the ratio test.
-/
import Collatz.ModelsComputation.L11184_PositiveIntegerProfileControl.Statement

namespace Collatz.L11184

theorem core (D c : ℕ) (hD : 1 ≤ D) (P : ℤ) (hP : Odd P) :
    ∃ n : ℕ, 0 < n ∧ Odd n ∧ ¬ (3 ∣ n) ∧ n < 4 * 2 ^ D ∧
      ∃ p' : ℤ, Odd p' ∧ P - n * 3 ^ c = 2 ^ D * p' := by
  have hcop : IsCoprime ((3 : ℤ) ^ c) ((2 : ℤ) ^ D) :=
    IsCoprime.pow (by rw [Int.isCoprime_iff_gcd_eq_one]; rfl)
  obtain ⟨u, v, huv⟩ := hcop
  obtain ⟨m, hm⟩ : ∃ m : ℤ, m = 2 ^ D := ⟨_, rfl⟩
  rw [← hm] at huv
  have hmpos : 0 < m := by rw [hm]; positivity
  have hmeven : Even m := by
    rw [hm]; exact Int.even_pow.mpr ⟨even_two, by omega⟩
  obtain ⟨R, hR⟩ : ∃ R : ℤ, R = (P * u) % m := ⟨_, rfl⟩
  have hR0 : 0 ≤ R := by rw [hR]; exact Int.emod_nonneg _ hmpos.ne'
  have hRm : R < m := by rw [hR]; exact Int.emod_lt_of_pos _ hmpos
  have hdiv : m ∣ P - R * 3 ^ c := by
    have h1 : m ∣ P * u - R := ⟨P * u / m, by rw [hR, Int.emod_def]; ring⟩
    have : P - R * 3 ^ c = (P * u - R) * 3 ^ c + P * v * m := by
      have : P = P * (u * 3 ^ c + v * m) := by rw [huv]; ring
      nlinarith [this]
    rw [this]
    exact dvd_add (dvd_mul_of_dvd_left h1 _) (dvd_mul_left _ _)
  obtain ⟨w, hw⟩ := hdiv
  have h3odd : Odd ((3 : ℤ) ^ c) := Odd.pow (by decide)
  have key : ∀ s : ℤ, P - (R + s * m) * 3 ^ c = m * (w - s * 3 ^ c) := by
    intro s; linarith [hw]
  -- choose s0 ∈ {0, 1} with odd w - s0 * 3^c
  obtain ⟨s0, hs0, hs0o⟩ : ∃ s0 : ℤ, (s0 = 0 ∨ s0 = 1) ∧ Odd (w - s0 * 3 ^ c) := by
    by_cases hwo : Odd w
    · exact ⟨0, Or.inl rfl, by simpa using hwo⟩
    · refine ⟨1, Or.inr rfl, ?_⟩
      rw [one_mul]
      exact (Int.not_odd_iff_even.mp hwo).sub_odd h3odd
  have hs2o : Odd (w - (s0 + 2) * 3 ^ c) := by
    have : w - (s0 + 2) * 3 ^ c = (w - s0 * 3 ^ c) - 2 * 3 ^ c := by ring
    rw [this]
    exact hs0o.sub_even (even_two_mul _)
  -- one of the two candidates is prime to 3
  obtain ⟨s, hs, hs3, hso, h3⟩ : ∃ s : ℤ, 0 ≤ s ∧ s ≤ 3 ∧ Odd (w - s * 3 ^ c) ∧
      ¬ ((3 : ℤ) ∣ R + s * m) := by
    by_cases h0 : (3 : ℤ) ∣ R + s0 * m
    · refine ⟨s0 + 2, by omega, by omega, hs2o, ?_⟩
      intro h2
      have h2m : (3 : ℤ) ∣ 2 * m := by
        have := dvd_sub h2 h0
        rwa [show R + (s0 + 2) * m - (R + s0 * m) = 2 * m by ring] at this
      have h3m : (3 : ℤ) ∣ 2 ^ (D + 1) := by
        have e : (2 : ℤ) ^ (D + 1) = 2 * m := by rw [hm]; ring
        rw [e]; exact h2m
      have := Int.prime_three.dvd_of_dvd_pow h3m
      omega
    · exact ⟨s0, by omega, by omega, hs0o, h0⟩
  -- the lift
  have hn0 : 0 ≤ R + s * m := by positivity
  have hnodd : Odd (R + s * m) := by
    have h1 : Even (P - (R + s * m) * 3 ^ c) := by
      rw [key]; exact (hmeven.mul_right _)
    have h2 : Odd ((R + s * m) * 3 ^ c) := by
      have := hP.sub_even h1
      rwa [sub_sub_cancel] at this
    exact (Int.odd_mul.mp h2).1
  obtain ⟨n, hn⟩ : ∃ n : ℕ, (n : ℤ) = R + s * m := ⟨(R + s * m).toNat, Int.toNat_of_nonneg hn0⟩
  refine ⟨n, ?_, ?_, ?_, ?_, w - s * 3 ^ c, hso, ?_⟩
  · obtain ⟨j, hj⟩ := hnodd
    omega
  · obtain ⟨j, hj⟩ := hnodd
    exact ⟨j.toNat, by omega⟩
  · intro h; apply h3; rw [← hn]; exact_mod_cast h
  · have : (n : ℤ) < ((4 * 2 ^ D : ℕ) : ℤ) := by
      push_cast
      rw [← hm, hn]
      nlinarith
    exact_mod_cast this
  · rw [← hm, ← key, hn]

/-- The tail invariant: `T = 2^a_k * p / 3^c` with `p` odd. -/
def Inv (ε : ℕ → Bool) (k : ℕ) (T : ℚ) : Prop :=
  ∃ (p : ℤ) (c : ℕ), Odd p ∧ T = 2 ^ expo2 ε k * p / 3 ^ c

theorem tapeSum_succ (ε : ℕ → Bool) (k : ℕ) :
    tapeSum ε (k + 1) = tapeSum ε k + (ε (k + 1)).toNat := by
  unfold tapeSum
  rw [Finset.sum_range_succ]

theorem choose_two_succ (k : ℕ) : (k + 1).choose 2 = k.choose 2 + k := by
  rw [Nat.choose_succ_succ, Nat.choose_one_right]
  ring

theorem expo2_succ (ε : ℕ → Bool) (k : ℕ) :
    expo2 ε (k + 1) = expo2 ε k + (10 * k + 38 + (ε (k + 1)).toNat) := by
  unfold expo2
  rw [choose_two_succ, tapeSum_succ]
  ring

theorem step (ε : ℕ → Bool) (k : ℕ) (T : ℚ) (hT : Inv ε k T) :
    ∃ n : ℕ, 0 < n ∧ Nat.Coprime n 6 ∧ n < 2 ^ (10 * k + 42) ∧
      Inv ε (k + 1) (T - deposit ε k n) := by
  obtain ⟨p, c, hp, rfl⟩ := hT
  have hD : 1 ≤ 10 * k + 38 + (ε (k + 1)).toNat := by omega
  obtain ⟨n, hn0, hno, hn3, hnlt, p', hp', hid⟩ :=
    core (10 * k + 38 + (ε (k + 1)).toNat) c hD (p * 3 ^ expo3 ε k) (hp.mul (Odd.pow (by decide)))
  refine ⟨n, hn0, ?_, ?_, p', c + expo3 ε k, hp', ?_⟩
  · rw [show (6 : ℕ) = 2 * 3 by norm_num]
    apply Nat.Coprime.mul_right
    · exact Nat.coprime_two_right.mpr hno
    · exact ((Nat.Prime.coprime_iff_not_dvd Nat.prime_three).2 hn3).symm
  · calc n < 4 * 2 ^ (10 * k + 38 + (ε (k + 1)).toNat) := hnlt
      _ = 2 ^ (10 * k + 38 + (ε (k + 1)).toNat + 2) := by ring
      _ ≤ 2 ^ (10 * k + 42) := Nat.pow_le_pow_right (by norm_num) (by cases (ε (k + 1)) <;> simp)
  · rw [expo2_succ, deposit]
    have hid' : (p : ℚ) * 3 ^ expo3 ε k - n * 3 ^ c =
        2 ^ (10 * k + 38 + (ε (k + 1)).toNat) * p' := by exact_mod_cast hid
    rw [pow_add (2 : ℚ) (expo2 ε k)]
    have h3c : (3 : ℚ) ^ c ≠ 0 := by positivity
    have h3b : (3 : ℚ) ^ expo3 ε k ≠ 0 := by positivity
    rw [pow_add (3 : ℚ) c]
    field_simp
    linarith [hid']

theorem pv_gen (ℓ : ℕ) [Fact ℓ.Prime] (A B : ℕ) (hA : A ≠ 0) (hB : B ≠ 0) (x y : ℕ)
    (z : ℤ) (hz : z ≠ 0) :
    padicValRat ℓ ((A : ℚ) ^ x * z / (B : ℚ) ^ y) =
      x * padicValRat ℓ A + padicValInt ℓ z - y * padicValRat ℓ B := by
  have hA' : (A : ℚ) ≠ 0 := by exact_mod_cast hA
  have hB' : (B : ℚ) ≠ 0 := by exact_mod_cast hB
  have h1 : (A : ℚ) ^ x ≠ 0 := pow_ne_zero _ hA'
  have h2 : (B : ℚ) ^ y ≠ 0 := pow_ne_zero _ hB'
  have hz' : (z : ℚ) ≠ 0 := by exact_mod_cast hz
  rw [padicValRat.div (mul_ne_zero h1 hz') h2, padicValRat.mul h1 hz', padicValRat.pow,
    padicValRat.pow, padicValRat.of_int]

theorem val2_two : padicValRat 2 (2 : ℚ) = 1 := by
  rw [show (2 : ℚ) = ((2 : ℕ) : ℚ) by norm_num, padicValRat.of_nat]; simp

theorem val2_three : padicValRat 2 (3 : ℚ) = 0 := by
  rw [show (3 : ℚ) = ((3 : ℕ) : ℚ) by norm_num, padicValRat.of_nat]
  simp [padicValNat.eq_zero_of_not_dvd (by norm_num : ¬ 2 ∣ 3)]

theorem val3_two : padicValRat 3 (2 : ℚ) = 0 := by
  rw [show (2 : ℚ) = ((2 : ℕ) : ℚ) by norm_num, padicValRat.of_nat]
  simp [padicValNat.eq_zero_of_not_dvd (by norm_num : ¬ 3 ∣ 2)]

theorem val3_three : padicValRat 3 (3 : ℚ) = 1 := by
  rw [show (3 : ℚ) = ((3 : ℕ) : ℚ) by norm_num, padicValRat.of_nat]; simp

theorem padicValInt_two_of_odd {p : ℤ} (hp : Odd p) : padicValInt 2 p = 0 :=
  padicValInt.eq_zero_of_not_dvd (by
    rw [Nat.cast_ofNat, ← even_iff_two_dvd]; exact Int.not_even_iff_odd.mpr hp)

theorem Inv_ne_zero_val {ε : ℕ → Bool} {k : ℕ} {T : ℚ} (hT : Inv ε k T) :
    T ≠ 0 ∧ padicValRat 2 T = (expo2 ε k : ℤ) := by
  obtain ⟨p, c, hp, rfl⟩ := hT
  have hp0 : p ≠ 0 := by rintro rfl; simp at hp
  refine ⟨?_, ?_⟩
  · have : (p : ℚ) ≠ 0 := by exact_mod_cast hp0
    positivity
  · have := pv_gen 2 2 3 (by norm_num) (by norm_num) (expo2 ε k) c p hp0
    push_cast at this
    rw [this, val2_two, val2_three, padicValInt_two_of_odd hp]
    simp

theorem Sstar_inv (ε : ℕ → Bool) : Inv ε 0 (Sstar ε) := by
  cases h : ε 0
  · refine ⟨-54675, 0, by decide, ?_⟩
    simp [Sstar, Mstar, expo2, tapeSum, h]
    norm_num
  · refine ⟨-115911, 0, by decide, ?_⟩
    simp [Sstar, Mstar, expo2, tapeSum, h]
    norm_num

open Classical in
/-- The next numerator, by the choice made in `step` (and `0` off the invariant). -/
noncomputable def stepN (ε : ℕ → Bool) (k : ℕ) (T : ℚ) : ℕ :=
  if h : Inv ε k T then (step ε k T h).choose else 0

theorem stepN_spec {ε : ℕ → Bool} {k : ℕ} {T : ℚ} (h : Inv ε k T) :
    0 < stepN ε k T ∧ Nat.Coprime (stepN ε k T) 6 ∧ stepN ε k T < 2 ^ (10 * k + 42) ∧
      Inv ε (k + 1) (T - deposit ε k (stepN ε k T)) := by
  unfold stepN
  simp only [h, ↓reduceDIte]
  exact (step ε k T h).choose_spec

/-- The tails `T_k = S* - ∑_{j<k} f_j*`, built together with the numerators. -/
noncomputable def Tseq (ε : ℕ → Bool) : ℕ → ℚ
  | 0 => Sstar ε
  | k + 1 => Tseq ε k - deposit ε k (stepN ε k (Tseq ε k))

/-- The chosen numerators `N_k`. -/
noncomputable def Nseq (ε : ℕ → Bool) (k : ℕ) : ℕ :=
  stepN ε k (Tseq ε k)

theorem Tseq_inv (ε : ℕ → Bool) (k : ℕ) : Inv ε k (Tseq ε k) := by
  induction k with
  | zero => exact Sstar_inv ε
  | succ k ih => exact (stepN_spec ih).2.2.2

theorem Nseq_spec (ε : ℕ → Bool) (k : ℕ) :
    0 < Nseq ε k ∧ Nat.Coprime (Nseq ε k) 6 ∧ Nseq ε k < 2 ^ (10 * k + 42) :=
  let h := stepN_spec (Tseq_inv ε k)
  ⟨h.1, h.2.1, h.2.2.1⟩

theorem Tseq_succ (ε : ℕ → Bool) (k : ℕ) :
    Tseq ε (k + 1) = Tseq ε k - deposit ε k (Nseq ε k) := rfl

theorem Tseq_eq (ε : ℕ → Bool) (k : ℕ) :
    Tseq ε k = Sstar ε - ∑ j ∈ Finset.range k, deposit ε j (Nseq ε j) := by
  induction k with
  | zero => simp [Tseq]
  | succ k ih => rw [Tseq_succ, ih, Finset.sum_range_succ]; ring

theorem expo2_ge (ε : ℕ → Bool) (n : ℕ) : n ≤ expo2 ε n := by
  unfold expo2; omega

theorem norm_Tseq (ε : ℕ → Bool) (n : ℕ) :
    ‖((Tseq ε n : ℚ) : ℚ_[2])‖ ≤ (1 / 2 : ℝ) ^ n := by
  obtain ⟨h0, hv⟩ := Inv_ne_zero_val (Tseq_inv ε n)
  have h0' : ((Tseq ε n : ℚ) : ℚ_[2]) ≠ 0 := by exact_mod_cast h0
  rw [Padic.norm_eq_zpow_neg_valuation h0', Padic.valuation_ratCast, hv]
  rw [zpow_neg, zpow_natCast, Nat.cast_ofNat, ← inv_pow, one_div]
  exact pow_le_pow_of_le_one (by norm_num) (by norm_num) (expo2_ge ε n)

theorem tendsto_Tseq (ε : ℕ → Bool) :
    Filter.Tendsto (fun n => ((Tseq ε n : ℚ) : ℚ_[2])) Filter.atTop (nhds 0) := by
  rw [tendsto_zero_iff_norm_tendsto_zero]
  exact squeeze_zero (fun _ => norm_nonneg _) (norm_Tseq ε)
    (tendsto_pow_atTop_nhds_zero_of_lt_one (by norm_num) (by norm_num))

theorem padic_sum (ε : ℕ → Bool) :
    Filter.Tendsto
      (fun n => ∑ j ∈ Finset.range n, ((deposit ε j (Nseq ε j) : ℚ) : ℚ_[2]))
      Filter.atTop (nhds ((Sstar ε : ℚ) : ℚ_[2])) := by
  have h : ∀ n, ∑ j ∈ Finset.range n, ((deposit ε j (Nseq ε j) : ℚ) : ℚ_[2]) =
      ((Sstar ε : ℚ) : ℚ_[2]) - ((Tseq ε n : ℚ) : ℚ_[2]) := by
    intro n
    rw [Tseq_eq]
    push_cast
    ring
  simp_rw [h]
  simpa using (tendsto_const_nhds (x := ((Sstar ε : ℚ) : ℚ_[2]))).sub (tendsto_Tseq ε)

theorem padic_tail (ε : ℕ → Bool) (k : ℕ) :
    ∃ t : ℚ_[2],
      Filter.Tendsto
        (fun n => ∑ j ∈ Finset.Ico k n, ((deposit ε j (Nseq ε j) : ℚ) : ℚ_[2]))
        Filter.atTop (nhds t) ∧
      t ≠ 0 ∧ Padic.valuation t = (expo2 ε k : ℤ) := by
  obtain ⟨h0, hv⟩ := Inv_ne_zero_val (Tseq_inv ε k)
  refine ⟨((Tseq ε k : ℚ) : ℚ_[2]), ?_, by exact_mod_cast h0, ?_⟩
  · have h : ∀ n, k ≤ n → ∑ j ∈ Finset.Ico k n, ((deposit ε j (Nseq ε j) : ℚ) : ℚ_[2]) =
        ((Tseq ε k : ℚ) : ℚ_[2]) - ((Tseq ε n : ℚ) : ℚ_[2]) := by
      intro n hn
      rw [Finset.sum_Ico_eq_sub _ hn, Tseq_eq ε k, Tseq_eq ε n]
      push_cast
      ring
    have := (tendsto_const_nhds (x := ((Tseq ε k : ℚ) : ℚ_[2]))).sub (tendsto_Tseq ε)
    rw [sub_zero] at this
    refine this.congr' ?_
    filter_upwards [Filter.eventually_ge_atTop k] with n hn
    exact (h n hn).symm
  · rw [Padic.valuation_ratCast, hv]

theorem profile_eq (ε : ℕ → Bool) (k n : ℕ) :
    profile ε k n = 2 ^ (38 * k + tapeSum ε k) * n / 3 ^ (30 * k + tapeSum ε k + 15) := by
  unfold profile deposit expo2 expo3 qRatio
  have e2 : (2 : ℚ) ^ (10 * k.choose 2 + 38 * k + tapeSum ε k) =
      2 ^ (10 * k.choose 2) * 2 ^ (38 * k + tapeSum ε k) := by
    rw [← pow_add]; ring_nf
  have e3 : (3 : ℚ) ^ (8 * k.choose 2 + 30 * k + tapeSum ε k + 15) =
      3 ^ (8 * k.choose 2) * 3 ^ (30 * k + tapeSum ε k + 15) := by
    rw [← pow_add]; ring_nf
  rw [e2, e3, div_pow, pow_mul, pow_mul]
  field_simp

theorem not_dvd_of_coprime_six {n : ℕ} (h : Nat.Coprime n 6) : ¬ 2 ∣ n ∧ ¬ 3 ∣ n := by
  constructor
  · intro h2
    have : 2 ∣ Nat.gcd n 6 := Nat.dvd_gcd h2 (by norm_num)
    rw [h] at this; omega
  · intro h3
    have : 3 ∣ Nat.gcd n 6 := Nat.dvd_gcd h3 (by norm_num)
    rw [h] at this; omega

theorem profile_vals (ε : ℕ → Bool) (k n : ℕ) (hn0 : 0 < n) (hn : Nat.Coprime n 6) :
    padicValRat 2 (profile ε k n) = ((38 * k + tapeSum ε k : ℕ) : ℤ) ∧
      padicValRat 3 (profile ε k n) = -((30 * k + tapeSum ε k + 15 : ℕ) : ℤ) := by
  obtain ⟨h2, h3⟩ := not_dvd_of_coprime_six hn
  have hz : (n : ℤ) ≠ 0 := by exact_mod_cast hn0.ne'
  have e : profile ε k n = ((2 : ℕ) : ℚ) ^ (38 * k + tapeSum ε k) * ((n : ℤ) : ℚ) /
      ((3 : ℕ) : ℚ) ^ (30 * k + tapeSum ε k + 15) := by
    rw [profile_eq]; push_cast; ring
  rw [e]
  constructor
  · rw [pv_gen 2 2 3 (by norm_num) (by norm_num) _ _ _ hz]
    have : padicValInt 2 (n : ℤ) = 0 := padicValInt.eq_zero_of_not_dvd (by
      rw [Nat.cast_ofNat]; exact_mod_cast h2)
    have a := val2_two
    have b := val2_three
    push_cast at a b ⊢
    rw [a, b, this]; simp
  · rw [pv_gen 3 2 3 (by norm_num) (by norm_num) _ _ _ hz]
    have : padicValInt 3 (n : ℤ) = 0 := padicValInt.eq_zero_of_not_dvd (by
      rw [Nat.cast_ofNat]; exact_mod_cast h3)
    have a := val3_two
    have b := val3_three
    push_cast at a b ⊢
    rw [a, b, this]; simp

theorem tapeSum_le (ε : ℕ → Bool) (k : ℕ) : tapeSum ε k ≤ k + 1 := by
  unfold tapeSum
  calc ∑ i ∈ Finset.range (k + 1), (ε i).toNat ≤ ∑ _i ∈ Finset.range (k + 1), 1 :=
        Finset.sum_le_sum (fun i _ => Bool.toNat_le _)
    _ = k + 1 := by simp

theorem profile_bound (ε : ℕ → Bool) (k n : ℕ) (hn : n < 2 ^ (10 * k + 42)) :
    0 ≤ profile ε k n ∧ profile ε k n ≤ 2 ^ 43 * (2 ^ 49) ^ k := by
  rw [profile_eq]
  refine ⟨div_nonneg (mul_nonneg (pow_nonneg (by norm_num) _) (Nat.cast_nonneg _))
    (pow_nonneg (by norm_num) _), ?_⟩
  have h3 : (1 : ℚ) ≤ 3 ^ (30 * k + tapeSum ε k + 15) := one_le_pow₀ (by norm_num)
  have hE := tapeSum_le ε k
  have h2 : (2 : ℚ) ^ (38 * k + tapeSum ε k) ≤ 2 ^ (39 * k + 1) :=
    pow_le_pow_right₀ (by norm_num) (by omega)
  have hn' : (n : ℚ) ≤ 2 ^ (10 * k + 42) := by exact_mod_cast hn.le
  have hnn : (0 : ℚ) ≤ n := Nat.cast_nonneg n
  calc (2 : ℚ) ^ (38 * k + tapeSum ε k) * n / 3 ^ (30 * k + tapeSum ε k + 15)
      ≤ 2 ^ (38 * k + tapeSum ε k) * n := by
        exact div_le_self (mul_nonneg (pow_nonneg (by norm_num) _) hnn) h3
    _ ≤ 2 ^ (39 * k + 1) * 2 ^ (10 * k + 42) := mul_le_mul h2 hn' hnn (pow_nonneg (by norm_num) _)
    _ = 2 ^ 43 * (2 ^ 49) ^ k := by
        rw [← pow_mul, ← pow_add, ← pow_add]; ring_nf

theorem deposit_eq (ε : ℕ → Bool) (k n : ℕ) :
    deposit ε k n = profile ε k n * qRatio ^ k.choose 2 := by
  unfold profile
  have : qRatio ^ k.choose 2 ≠ 0 := pow_ne_zero _ (by norm_num [qRatio])
  field_simp

theorem real_summable (ε : ℕ → Bool) :
    Summable (fun k => ((deposit ε k (Nseq ε k) : ℚ) : ℝ)) := by
  obtain ⟨qr, hqr⟩ : ∃ qr : ℝ, qr = ((qRatio : ℚ) : ℝ) := ⟨_, rfl⟩
  have hq0 : 0 < qr := by rw [hqr]; norm_num [qRatio]
  have hq1 : qr < 1 := by rw [hqr]; norm_num [qRatio]
  have hu : Summable (fun k : ℕ => (2 : ℝ) ^ 43 * ((2 ^ 49) ^ k * qr ^ k.choose 2)) := by
    apply Summable.mul_left
    apply summable_of_ratio_norm_eventually_le (r := 1 / 2) (by norm_num)
    have h0 := tendsto_pow_atTop_nhds_zero_of_lt_one hq0.le hq1
    have h1 : ∀ᶠ k : ℕ in Filter.atTop, qr ^ k < 1 / (2 * 2 ^ 49) :=
      h0.eventually (gt_mem_nhds (by norm_num))
    filter_upwards [h1] with k hk
    have e : ((2 : ℝ) ^ 49) ^ (k + 1) * qr ^ (k + 1).choose 2 =
        ((2 ^ 49) ^ k * qr ^ k.choose 2) * (2 ^ 49 * qr ^ k) := by
      rw [choose_two_succ, pow_add, pow_succ]; ring
    have hpos : 0 ≤ ((2 : ℝ) ^ 49) ^ k * qr ^ k.choose 2 := by positivity
    rw [e, Real.norm_of_nonneg hpos, Real.norm_of_nonneg (by positivity)]
    have : (2 : ℝ) ^ 49 * qr ^ k ≤ 1 / 2 := by
      have h2 : (0 : ℝ) < 2 ^ 49 := by positivity
      calc (2 : ℝ) ^ 49 * qr ^ k ≤ 2 ^ 49 * (1 / (2 * 2 ^ 49)) :=
            mul_le_mul_of_nonneg_left hk.le h2.le
        _ = 1 / 2 := by field_simp
    linarith [mul_le_mul_of_nonneg_left this hpos]
  refine Summable.of_nonneg_of_le (fun k => ?_) (fun k => ?_) hu
  · rw [deposit_eq]
    push_cast
    exact mul_nonneg (by exact_mod_cast (profile_bound ε k _ (Nseq_spec ε k).2.2).1)
      (pow_nonneg (by norm_num [qRatio]) _)
  · rw [deposit_eq]
    obtain ⟨-, hb⟩ := profile_bound ε k _ (Nseq_spec ε k).2.2
    have hb' : (((profile ε k (Nseq ε k) : ℚ)) : ℝ) ≤ 2 ^ 43 * (2 ^ 49) ^ k := by
      exact_mod_cast hb
    have hqc : 0 ≤ qr ^ k.choose 2 := by positivity
    rw [Rat.cast_mul, Rat.cast_pow, ← hqr]
    calc ((profile ε k (Nseq ε k) : ℚ) : ℝ) * qr ^ k.choose 2
        ≤ (2 ^ 43 * (2 ^ 49) ^ k) * qr ^ k.choose 2 := mul_le_mul_of_nonneg_right hb' hqc
      _ = 2 ^ 43 * ((2 ^ 49) ^ k * qr ^ k.choose 2) := by ring

theorem claim : statement := by
  intro ε
  refine ⟨Nseq ε, Nseq_spec ε, padic_sum ε, padic_tail ε, real_summable ε,
    fun k => profile_vals ε k _ (Nseq_spec ε k).1 (Nseq_spec ε k).2.1, ?_, ?_⟩
  · refine ⟨2 ^ 43, 2 ^ 49, by positivity, by positivity, fun k => ?_⟩
    obtain ⟨h0, hb⟩ := profile_bound ε k _ (Nseq_spec ε k).2.2
    have h0' : (0 : ℝ) ≤ ((profile ε k (Nseq ε k) : ℚ) : ℝ) := by exact_mod_cast h0
    rw [abs_of_nonneg h0']
    exact_mod_cast hb
  · unfold Mstar
    split_ifs <;> norm_num

end Collatz.L11184
