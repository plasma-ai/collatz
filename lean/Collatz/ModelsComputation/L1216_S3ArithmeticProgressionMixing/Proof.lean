/-
Collatz/ModelsComputation/L1216_S3ArithmeticProgressionMixing/Proof.lean
-- proof of claim L1216.

Wiki claim: wiki/theory/models_computation/guarded_mod8/L1216_s3_arithmetic_progression_mixing
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Halving recursion (`sum_split`, `step`, `unroll`): a phase-weighted sum of
  `omega(n)` over `[a, b)`, with `omega(2m + d) = omega(m) * s_d` for
  `m >= 1`, equals the sum of the shifted family over the halved interval
  times the two-digit factor `s_0 + e^{i phi} s_1`, up to a bounded error
  (two boundary points and the defect at `m = 0`); iterating `k` times
  gives the ordered product of factors at phases `phi, 2 phi, ...`.
* Contraction (`prodF_bound`, `generic_bound`): if consecutive factor
  pairs have norm at most `rho ^ 2` with `rho = 2 ^ alpha`
  (`rho ^ 4 = 12`), the product of `k` factors is `O(rho ^ k)`, the
  error terms sum geometrically, and an interval of length `L` needs
  `k = clog_2 L`, so the sum is `O(L ^ alpha)` (`rep_bound`), uniformly
  in the padding width because the defect at `m = 0` absorbs the
  leading-zero bookkeeping (`padBin_double`, `gWord_padBin_double`).
* The two nontrivial representations of S3: the sign (`pair_sign`:
  `|z - 1| |z' - 1|` with `z = z'^2` has squared modulus `8 (1 - c)^2 (1 + c) <= 12`, `c = Re z'`)
  and the standard plane, realised as the reduced permutation matrices
  `P_sigma - J/3` (`Dm`, a multiplicative family) whose consecutive
  factor pairs have Frobenius norm squared `8 - 4 Re z Re z' <= 12`
  (`pair_Dm`, an exact matrix computation).
* Fourier inversion on S3 and on Z/M: the indicator `[g = h] - 1/6` is
  `(1/6)(sgn h sgn g + 2 tr(D_{h^-1} D_g))` (`indicator_identity`); the
  residue indicator is the average of `M` additive characters
  (`ortho`, `fourier_avg`), so the discrepancy is bounded by the uniform
  bounds of the two representations (`disc_core`).
* Prefix and suffix products only move `h` (`disc_pq`); the canonical
  numeral is the padding width `0` (`padBin_zero`); `claim` assembles
  the statement.
-/
import Collatz.ModelsComputation.L1216_S3ArithmeticProgressionMixing.Statement

namespace Collatz.L1216

/-- The unit phase `exp(i x)`. -/
noncomputable def ph (x : ℝ) : ℂ := Complex.exp ((x : ℂ) * Complex.I)

lemma norm_ph (x : ℝ) : ‖ph x‖ = 1 := Complex.norm_exp_ofReal_mul_I x

lemma ph_add (x y : ℝ) : ph (x + y) = ph x * ph y := by
  unfold ph
  rw [← Complex.exp_add]
  congr 1
  push_cast
  ring

lemma ph_zero : ph 0 = 1 := by simp [ph]

section Generic

variable {A : Type} [NormedRing A] [NormedAlgebra ℂ A]

/-- The phase-weighted sum of `ω` over `Ico a b`. -/
noncomputable def wsum (ω : ℕ → A) (φ : ℝ) (a b : ℕ) : A :=
  ∑ n ∈ Finset.Ico a b, ph (φ * n) • ω n

/-- The two-digit factor `s0 + e^{iφ} s1`. -/
noncomputable def fac (s0 s1 : A) (φ : ℝ) : A := s0 + ph φ • s1

/-- The ordered product of the factors at phases `2^{k-1} φ, ..., 2 φ, φ`. -/
noncomputable def prodF (s0 s1 : A) : ℕ → ℝ → A
  | 0, _ => 1
  | k + 1, φ => prodF s0 s1 k (2 * φ) * fac s0 s1 φ

/-- Summing pairs `(2m, 2m+1)` over `Ico p q` is summing over `Ico (2p) (2q)`. -/
lemma sum_pairs {G : Type} [AddCommGroup G] (T : ℕ → G) (p q : ℕ) (hpq : p ≤ q) :
    ∑ m ∈ Finset.Ico p q, (T (2 * m) + T (2 * m + 1)) = ∑ n ∈ Finset.Ico (2 * p) (2 * q), T n := by
  induction q, hpq using Nat.le_induction with
  | base => simp
  | succ q hpq ih =>
    rw [Finset.sum_Ico_succ_top hpq, ih, show 2 * (q + 1) = 2 * q + 1 + 1 by ring,
      Finset.sum_Ico_succ_top (by omega), Finset.sum_Ico_succ_top (by omega)]
    abel

/-- The interval sum splits into pair sums over the halved interval minus the two
possible boundary points. -/
lemma sum_split {G : Type} [AddCommGroup G] (T : ℕ → G) (a b : ℕ) (hab : a ≤ b) :
    ∑ n ∈ Finset.Ico a b, T n
      = ∑ m ∈ Finset.Ico (a / 2) ((b + 1) / 2), (T (2 * m) + T (2 * m + 1))
        - (if a % 2 = 1 then T (a - 1) else 0) - (if b % 2 = 1 then T b else 0) := by
  rw [sum_pairs T _ _ (by omega)]
  have h1 : ∑ n ∈ Finset.Ico (2 * (a / 2)) a, T n = if a % 2 = 1 then T (a - 1) else 0 := by
    by_cases ha : a % 2 = 1
    · simp only [ha, ↓reduceIte]
      rw [show 2 * (a / 2) = a - 1 by omega]
      obtain ⟨k, rfl⟩ : ∃ k, a = k + 1 := ⟨a - 1, by omega⟩
      simp
    · simp only [ha, ↓reduceIte]
      rw [show 2 * (a / 2) = a by omega]
      simp
  have h2 : ∑ n ∈ Finset.Ico b (2 * ((b + 1) / 2)), T n = if b % 2 = 1 then T b else 0 := by
    by_cases hb : b % 2 = 1
    · simp only [hb, ↓reduceIte]
      rw [show 2 * ((b + 1) / 2) = b + 1 by omega]
      simp
    · simp only [hb, ↓reduceIte]
      rw [show 2 * ((b + 1) / 2) = b by omega]
      simp
  have c1 : ∑ n ∈ Finset.Ico (2 * (a / 2)) (2 * ((b + 1) / 2)), T n
      = ∑ n ∈ Finset.Ico (2 * (a / 2)) a, T n + ∑ n ∈ Finset.Ico a b, T n
        + ∑ n ∈ Finset.Ico b (2 * ((b + 1) / 2)), T n := by
    rw [Finset.sum_Ico_consecutive T (show 2 * (a / 2) ≤ a by omega) hab,
      Finset.sum_Ico_consecutive T (show 2 * (a / 2) ≤ b by omega)
        (show b ≤ 2 * ((b + 1) / 2) by omega)]
  rw [c1, h1, h2]
  abel

lemma norm_ph_smul (x : ℝ) (v : A) : ‖ph x • v‖ = ‖v‖ := by
  rw [norm_smul, norm_ph, one_mul]

/-- One halving step: the weighted sum over `[a, b)` is the weighted sum of the shifted
family over the halved interval times the two-digit factor, up to a bounded error
(two boundary points and the defect at `m = 0`). -/
lemma step (s0 s1 : A) (ω ω' : ℕ → A) (c : ℝ) (hω : ∀ n, ‖ω n‖ ≤ c)
    (hω' : ∀ n, ‖ω' n‖ ≤ c) (h0 : ‖s0‖ ≤ c) (h1 : ‖s1‖ ≤ c)
    (hrel : ∀ m, 1 ≤ m → ω (2 * m) = ω' m * s0 ∧ ω (2 * m + 1) = ω' m * s1)
    (φ : ℝ) (a b : ℕ) (hab : a ≤ b) :
    ∃ E : A, ‖E‖ ≤ 4 * c + 2 * c ^ 2 ∧
      wsum ω φ a b = wsum ω' (2 * φ) (a / 2) ((b + 1) / 2) * fac s0 s1 φ + E := by
  have hc : 0 ≤ c := (norm_nonneg _).trans (hω 0)
  set T : ℕ → A := fun n => ph (φ * n) • ω n with hT
  set D : ℕ → A := fun m => (T (2 * m) + T (2 * m + 1))
    - (ph (2 * φ * m) • ω' m) * fac s0 s1 φ with hD
  have hD0 : ∀ m, m ≠ 0 → D m = 0 := by
    intro m hm
    obtain ⟨e0, e1⟩ := hrel m (Nat.one_le_iff_ne_zero.mpr hm)
    simp only [hD, hT, e0, e1, fac, Nat.cast_mul, Nat.cast_add, Nat.cast_one, Nat.cast_ofNat]
    have : ph (φ * (2 * m + 1)) = ph (2 * φ * m) * ph φ := by
      rw [← ph_add]; congr 1; ring
    rw [this, show φ * (2 * (m : ℝ)) = 2 * φ * m by ring, mul_add, smul_mul_assoc,
      smul_mul_assoc, mul_smul_comm]
    rw [mul_smul]
    exact sub_self _
  have hTb : ∀ n, ‖T n‖ ≤ c := fun n => by
    simp only [hT, norm_ph_smul]; exact hω n
  have hDb : ‖D 0‖ ≤ 2 * c + 2 * c ^ 2 := by
    have hfac : ‖fac s0 s1 φ‖ ≤ 2 * c := by
      refine (norm_add_le _ _).trans ?_
      rw [norm_ph_smul]; linarith
    have hω'' : ‖ph (2 * φ * ((0 : ℕ) : ℝ)) • ω' 0‖ ≤ c := by
      rw [norm_ph_smul]; exact hω' 0
    calc ‖D 0‖ = ‖(T (2 * 0) + T (2 * 0 + 1))
          - (ph (2 * φ * ((0 : ℕ) : ℝ)) • ω' 0) * fac s0 s1 φ‖ := rfl
      _ ≤ ‖T (2 * 0) + T (2 * 0 + 1)‖
          + ‖(ph (2 * φ * ((0 : ℕ) : ℝ)) • ω' 0) * fac s0 s1 φ‖ := norm_sub_le _ _
      _ ≤ (c + c) + c * (2 * c) := by
          gcongr
          · exact (norm_add_le _ _).trans (add_le_add (hTb _) (hTb _))
          · exact (norm_mul_le _ _).trans (mul_le_mul hω'' hfac (norm_nonneg _) hc)
      _ = _ := by ring
  have hsum : ∑ m ∈ Finset.Ico (a / 2) ((b + 1) / 2), (T (2 * m) + T (2 * m + 1))
      = wsum ω' (2 * φ) (a / 2) ((b + 1) / 2) * fac s0 s1 φ
        + ∑ m ∈ Finset.Ico (a / 2) ((b + 1) / 2), D m := by
    unfold wsum
    rw [Finset.sum_mul, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun m _ => ?_
    simp only [hD]
    abel
  have hDsum : ‖∑ m ∈ Finset.Ico (a / 2) ((b + 1) / 2), D m‖ ≤ 2 * c + 2 * c ^ 2 := by
    have : ∑ m ∈ Finset.Ico (a / 2) ((b + 1) / 2), D m
        = ∑ m ∈ Finset.Ico (a / 2) ((b + 1) / 2), (if m = 0 then D 0 else 0) := by
      refine Finset.sum_congr rfl fun m _ => ?_
      by_cases hm : m = 0
      · simp [hm]
      · simp [hm, hD0 m hm]
    rw [this, Finset.sum_ite_eq']
    split_ifs
    · exact hDb
    · simp only [norm_zero]; positivity
  refine ⟨(∑ m ∈ Finset.Ico (a / 2) ((b + 1) / 2), D m)
    - (if a % 2 = 1 then T (a - 1) else 0) - (if b % 2 = 1 then T b else 0), ?_, ?_⟩
  · calc _ ≤ ‖∑ m ∈ Finset.Ico (a / 2) ((b + 1) / 2), D m‖
          + ‖(if a % 2 = 1 then T (a - 1) else 0)‖ + ‖(if b % 2 = 1 then T b else 0)‖ := by
          refine (norm_sub_le _ _).trans ?_
          gcongr
          exact norm_sub_le _ _
      _ ≤ _ := by
          have h1 : ‖(if a % 2 = 1 then T (a - 1) else 0)‖ ≤ c := by
            split_ifs
            · exact hTb _
            · simpa using hc
          have h2 : ‖(if b % 2 = 1 then T b else 0)‖ ≤ c := by
            split_ifs
            · exact hTb _
            · simpa using hc
          linarith
  · have := sum_split T a b hab
    have e : wsum ω φ a b = ∑ n ∈ Finset.Ico a b, T n := rfl
    rw [e, this, hsum]
    abel


/-- The halved interval of `[a, b)`. -/
def nxt (p : ℕ × ℕ) : ℕ × ℕ := (p.1 / 2, (p.2 + 1) / 2)

lemma nxt_le {p : ℕ × ℕ} (h : p.1 ≤ p.2) : (nxt p).1 ≤ (nxt p).2 := by
  simp only [nxt]; omega

lemma nxt_iter_le {p : ℕ × ℕ} (h : p.1 ≤ p.2) (k : ℕ) : (nxt^[k] p).1 ≤ (nxt^[k] p).2 := by
  induction k generalizing p with
  | zero => exact h
  | succ k ih => rw [Function.iterate_succ_apply]; exact ih (nxt_le h)

/-- Unrolling `k` halving steps: the sum is the sum over the `k`-fold halved interval times
the ordered product of factors, plus bounded errors each carrying a partial product. -/
lemma unroll (s0 s1 : A) (c : ℝ) (h0 : ‖s0‖ ≤ c) (h1 : ‖s1‖ ≤ c) :
    ∀ (k : ℕ) (ω : ℕ → ℕ → A), (∀ j n, ‖ω j n‖ ≤ c) →
      (∀ j m, 1 ≤ m → ω j (2 * m) = ω (j + 1) m * s0 ∧ ω j (2 * m + 1) = ω (j + 1) m * s1) →
      ∀ (φ : ℝ) (a b : ℕ), a ≤ b →
      ∃ errs : ℕ → A, (∀ j, ‖errs j‖ ≤ 4 * c + 2 * c ^ 2) ∧
        wsum (ω 0) φ a b
          = wsum (ω k) (2 ^ k * φ) (nxt^[k] (a, b)).1 (nxt^[k] (a, b)).2 * prodF s0 s1 k φ
            + ∑ j ∈ Finset.range k, errs j * prodF s0 s1 j φ := by
  intro k
  induction k with
  | zero =>
    intro ω _ _ φ a b _
    exact ⟨fun _ => 0, fun j => by
      have hc : 0 ≤ c := (norm_nonneg _).trans h0
      have : 0 ≤ 4 * c + 2 * c ^ 2 := by positivity
      simpa using this, by simp [prodF]⟩
  | succ k ih =>
    intro ω hω hrel φ a b hab
    obtain ⟨E0, hE0, hstep⟩ := step s0 s1 (ω 0) (ω 1) c (hω 0) (hω 1) h0 h1
      (hrel 0) φ a b hab
    obtain ⟨errs', herrs', hih⟩ := ih (fun j => ω (j + 1)) (fun j n => hω (j + 1) n)
      (fun j m hm => hrel (j + 1) m hm) (2 * φ) (a / 2) ((b + 1) / 2) (by omega)
    refine ⟨fun j => if j = 0 then E0 else errs' (j - 1), fun j => ?_, ?_⟩
    · dsimp only
      split_ifs
      · exact hE0
      · exact herrs' _
    · rw [hstep, Finset.sum_range_succ']
      simp only [prodF, ite_true, Nat.add_one_ne_zero, ite_false, Nat.add_sub_cancel]
      have hih' : wsum (ω 1) (2 * φ) (a / 2) ((b + 1) / 2)
          = wsum (ω (k + 1)) (2 ^ k * (2 * φ)) (nxt^[k] (a / 2, (b + 1) / 2)).1
              (nxt^[k] (a / 2, (b + 1) / 2)).2 * prodF s0 s1 k (2 * φ)
            + ∑ j ∈ Finset.range k, errs' j * prodF s0 s1 j (2 * φ) := hih
      rw [hih', Function.iterate_succ_apply, show 2 ^ (k + 1) * φ = 2 ^ k * (2 * φ) by ring]
      simp only [nxt, add_mul, Finset.sum_mul, mul_assoc, mul_one]
      abel

lemma nxt_iter_size : ∀ (k a b : ℕ), a ≤ b → b - a ≤ 2 ^ k + 1 →
    (nxt^[k] (a, b)).2 - (nxt^[k] (a, b)).1 ≤ 2 := by
  intro k
  induction k with
  | zero => intro a b _ h; simpa using h
  | succ k ih =>
    intro a b hab h
    rw [Function.iterate_succ_apply]
    refine ih (nxt (a, b)).1 (nxt (a, b)).2 (nxt_le (p := (a, b)) hab) ?_
    simp only [nxt]
    rw [pow_succ] at h
    omega

lemma wsum_norm_le (ω : ℕ → A) (c : ℝ) (hω : ∀ n, ‖ω n‖ ≤ c) (φ : ℝ) (a b : ℕ) :
    ‖wsum ω φ a b‖ ≤ ((b - a : ℕ) : ℝ) * c := by
  unfold wsum
  refine (norm_sum_le _ _).trans ?_
  calc ∑ n ∈ Finset.Ico a b, ‖ph (φ * n) • ω n‖ ≤ ∑ n ∈ Finset.Ico a b, c :=
        Finset.sum_le_sum fun n _ => by rw [norm_ph_smul]; exact hω n
    _ = ((b - a : ℕ) : ℝ) * c := by simp

lemma prodF_bound (s0 s1 : A) (cB ρ : ℝ) (hρ : 1 ≤ ρ) (h1 : ‖(1 : A)‖ ≤ cB)
    (hf : ∀ φ, ‖fac s0 s1 φ‖ ≤ cB)
    (hpair : ∀ φ, ‖fac s0 s1 (2 * φ) * fac s0 s1 φ‖ ≤ ρ ^ 2) :
    ∀ k φ, ‖prodF s0 s1 k φ‖ ≤ cB * ρ ^ k := by
  have hcB : 0 ≤ cB := (norm_nonneg _).trans h1
  have key : ∀ k, (∀ φ, ‖prodF s0 s1 k φ‖ ≤ cB * ρ ^ k) ∧
      (∀ φ, ‖prodF s0 s1 (k + 1) φ‖ ≤ cB * ρ ^ (k + 1)) := by
    intro k
    induction k with
    | zero =>
      refine ⟨fun φ => by simpa [prodF] using h1, fun φ => ?_⟩
      simp only [prodF, one_mul, zero_add, pow_one]
      exact (hf φ).trans (le_mul_of_one_le_right hcB hρ)
    | succ k ih =>
      refine ⟨ih.2, fun φ => ?_⟩
      show ‖prodF s0 s1 (k + 1) (2 * φ) * fac s0 s1 φ‖ ≤ _
      show ‖(prodF s0 s1 k (2 * (2 * φ)) * fac s0 s1 (2 * φ)) * fac s0 s1 φ‖ ≤ _
      rw [mul_assoc]
      refine (norm_mul_le _ _).trans ?_
      calc ‖prodF s0 s1 k (2 * (2 * φ))‖ * ‖fac s0 s1 (2 * φ) * fac s0 s1 φ‖
          ≤ (cB * ρ ^ k) * ρ ^ 2 :=
            mul_le_mul (ih.1 _) (hpair φ) (norm_nonneg _) (by positivity)
        _ = cB * ρ ^ (k + 1 + 1) := by ring
  exact fun k φ => (key k).1 φ

/-- The generic contraction bound: with a pair contraction `ρ ^ 2` for consecutive factors,
the weighted sum over an interval with `b - a ≤ 2 ^ k + 1` is `O(ρ ^ k)`. -/
theorem generic_bound (s0 s1 : A) (c cB ρ : ℝ) (hρ : 1 < ρ) (h0 : ‖s0‖ ≤ c) (h1 : ‖s1‖ ≤ c)
    (hone : ‖(1 : A)‖ ≤ cB) (hf : ∀ φ, ‖fac s0 s1 φ‖ ≤ cB)
    (hpair : ∀ φ, ‖fac s0 s1 (2 * φ) * fac s0 s1 φ‖ ≤ ρ ^ 2)
    (ω : ℕ → ℕ → A) (hω : ∀ j n, ‖ω j n‖ ≤ c)
    (hrel : ∀ j m, 1 ≤ m → ω j (2 * m) = ω (j + 1) m * s0 ∧ ω j (2 * m + 1) = ω (j + 1) m * s1)
    (φ : ℝ) (a b k : ℕ) (hab : a ≤ b) (hk : b - a ≤ 2 ^ k + 1) :
    ‖wsum (ω 0) φ a b‖ ≤ (2 * c * cB + (4 * c + 2 * c ^ 2) * cB / (ρ - 1)) * ρ ^ k := by
  have hc : 0 ≤ c := (norm_nonneg _).trans h0
  have hcB : 0 ≤ cB := (norm_nonneg _).trans hone
  have hρ0 : 0 < ρ := by linarith
  obtain ⟨errs, herrs, heq⟩ := unroll s0 s1 c h0 h1 k ω hω hrel φ a b hab
  have hP := prodF_bound s0 s1 cB ρ hρ.le hone hf hpair
  have hF : ‖wsum (ω k) (2 ^ k * φ) (nxt^[k] (a, b)).1 (nxt^[k] (a, b)).2‖ ≤ 2 * c := by
    refine (wsum_norm_le _ c (hω k) _ _ _).trans ?_
    have := nxt_iter_size k a b hab hk
    have h2 : (((nxt^[k] (a, b)).2 - (nxt^[k] (a, b)).1 : ℕ) : ℝ) ≤ 2 := by exact_mod_cast this
    nlinarith
  rw [heq]
  refine (norm_add_le _ _).trans ?_
  have h1' : ‖wsum (ω k) (2 ^ k * φ) (nxt^[k] (a, b)).1 (nxt^[k] (a, b)).2 * prodF s0 s1 k φ‖
      ≤ 2 * c * (cB * ρ ^ k) :=
    (norm_mul_le _ _).trans (mul_le_mul hF (hP k φ) (norm_nonneg _) (by positivity))
  have h2' : ‖∑ j ∈ Finset.range k, errs j * prodF s0 s1 j φ‖
      ≤ (4 * c + 2 * c ^ 2) * cB * (ρ ^ k / (ρ - 1)) := by
    refine (norm_sum_le _ _).trans ?_
    calc ∑ j ∈ Finset.range k, ‖errs j * prodF s0 s1 j φ‖
        ≤ ∑ j ∈ Finset.range k, (4 * c + 2 * c ^ 2) * (cB * ρ ^ j) :=
          Finset.sum_le_sum fun j _ => (norm_mul_le _ _).trans
            (mul_le_mul (herrs j) (hP j φ) (norm_nonneg _) (by positivity))
      _ = (4 * c + 2 * c ^ 2) * cB * ∑ j ∈ Finset.range k, ρ ^ j := by
          rw [← Finset.mul_sum, ← Finset.mul_sum]
          ring
      _ ≤ (4 * c + 2 * c ^ 2) * cB * (ρ ^ k / (ρ - 1)) := by
          gcongr
          rw [geom_sum_eq hρ.ne']
          gcongr
          linarith
  calc _ ≤ 2 * c * (cB * ρ ^ k) + (4 * c + 2 * c ^ 2) * cB * (ρ ^ k / (ρ - 1)) :=
        add_le_add h1' h2'
    _ = _ := by ring

end Generic

section Rep

open scoped Matrix.Norms.Frobenius

/-- The reduced permutation matrix `P_σ - J/3` on the sum-zero plane of `ℂ^3`. -/
noncomputable def Dm (σ : Equiv.Perm (Fin 3)) : Matrix (Fin 3) (Fin 3) ℂ :=
  Matrix.of fun i j => (if σ j = i then (1 : ℂ) else 0) - 1 / 3

lemma sum_ite_perm (σ : Equiv.Perm (Fin 3)) (i : Fin 3) :
    ∑ j, (if σ j = i then (1 : ℂ) else 0) = 1 := by
  rw [Equiv.sum_comp σ (fun x => if x = i then (1 : ℂ) else 0)]
  simp

lemma Dm_mul (σ τ : Equiv.Perm (Fin 3)) : Dm σ * Dm τ = Dm (σ * τ) := by
  ext i k
  simp only [Matrix.mul_apply, Dm, Matrix.of_apply]
  have e1 : ∑ j, ((if σ j = i then (1 : ℂ) else 0) - 1 / 3) * ((if τ k = j then (1 : ℂ) else 0) - 1 / 3)
      = ∑ j, (if σ j = i then (1 : ℂ) else 0) * (if τ k = j then (1 : ℂ) else 0)
        - (1 / 3) * ∑ j, (if σ j = i then (1 : ℂ) else 0)
        - (1 / 3) * ∑ j, (if τ k = j then (1 : ℂ) else 0) + ∑ j : Fin 3, (1 / 9 : ℂ) := by
    simp only [Finset.mul_sum, ← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun j _ => ?_
    ring
  rw [e1, sum_ite_perm σ i]
  have e2 : ∑ j, (if σ j = i then (1 : ℂ) else 0) * (if τ k = j then (1 : ℂ) else 0)
      = if σ (τ k) = i then 1 else 0 := by
    rw [Finset.sum_eq_single (τ k)]
    · simp only [ite_true, mul_one]
    · intro j _ hj; simp [Ne.symm hj]
    · simp
  rw [e2]
  have e3 : ∑ j, (if τ k = j then (1 : ℂ) else 0) = 1 := by simp
  have e4 : ∑ j : Fin 3, (1 / 9 : ℂ) = 1 / 3 := by simp; norm_num
  rw [e3, e4]
  show _ = (if σ (τ k) = i then (1 : ℂ) else 0) - 1 / 3
  ring

lemma fro_sq (A : Matrix (Fin 3) (Fin 3) ℂ) : ‖A‖ ^ 2 = ∑ i, ∑ j, ‖A i j‖ ^ 2 := by
  rw [Matrix.frobenius_norm_def]
  have h : 0 ≤ ∑ i, ∑ j, ‖A i j‖ ^ (2 : ℝ) := by positivity
  rw [← Real.rpow_natCast, ← Real.rpow_mul h]
  norm_num

lemma fro_le (A : Matrix (Fin 3) (Fin 3) ℂ) (t : ℝ) (ht : 0 ≤ t) (h : ∀ i j, ‖A i j‖ ≤ t) :
    ‖A‖ ≤ 3 * t := by
  have h2 : ‖A‖ ^ 2 ≤ (3 * t) ^ 2 := by
    rw [fro_sq]
    calc ∑ i, ∑ j, ‖A i j‖ ^ 2 ≤ ∑ _i : Fin 3, ∑ _j : Fin 3, t ^ 2 :=
          Finset.sum_le_sum fun i _ => Finset.sum_le_sum fun j _ =>
            pow_le_pow_left₀ (norm_nonneg _) (h i j) 2
      _ = (3 * t) ^ 2 := by simp; ring
  exact le_of_sq_le_sq h2 (by positivity)

lemma norm_Dm (σ : Equiv.Perm (Fin 3)) : ‖Dm σ‖ ≤ 3 := by
  have := fro_le (Dm σ) 1 zero_le_one (fun i j => by
    simp only [Dm, Matrix.of_apply]
    split_ifs <;> norm_num)
  linarith

lemma norm_one_mat : ‖(1 : Matrix (Fin 3) (Fin 3) ℂ)‖ ≤ 3 := by
  have := fro_le 1 1 zero_le_one (fun i j => by
    rw [Matrix.one_apply]
    split_ifs <;> norm_num)
  linarith

lemma S_zero : S 0 = 1 := by decide
lemma S_one : S 1 = 0 := by decide
lemma S_two : S 2 = 2 := by decide
lemma R_zero : R 0 = 1 := by decide
lemma R_one : R 1 = 2 := by decide
lemma R_two : R 2 = 0 := by decide

lemma pair_Dm (z1 z2 : ℂ) (h1 : ‖z1‖ = 1) (h2 : ‖z2‖ = 1) :
    ‖(Dm S + z1 • Dm R) * (Dm S + z2 • Dm R)‖ ^ 2 ≤ 12 := by
  rw [fro_sq]
  simp only [Fin.sum_univ_three, Matrix.mul_apply, Matrix.add_apply, Matrix.smul_apply, Dm,
    Matrix.of_apply, S_zero, S_one, S_two, R_zero, R_one, R_two, Complex.sq_norm]
  obtain ⟨x1, y1⟩ := z1
  obtain ⟨x2, y2⟩ := z2
  have hz1 : x1 ^ 2 + y1 ^ 2 = 1 := by
    have := congrArg (· ^ 2) h1
    simp only [Complex.sq_norm, Complex.normSq_mk] at this
    nlinarith
  have hz2 : x2 ^ 2 + y2 ^ 2 = 1 := by
    have := congrArg (· ^ 2) h2
    simp only [Complex.sq_norm, Complex.normSq_mk] at this
    nlinarith
  simp [Complex.normSq_apply]
  nlinarith [sq_nonneg (x1 + x2), sq_nonneg y1, sq_nonneg y2]

/-- The contraction rate `2 ^ alpha = 12 ^ (1/4)`. -/
noncomputable def rho : ℝ := (2 : ℝ) ^ alpha

lemma alpha_pos : 0 < alpha := by
  unfold alpha
  have : 0 < Real.logb 2 3 := Real.logb_pos (by norm_num) (by norm_num)
  linarith

lemma one_lt_rho : 1 < rho := Real.one_lt_rpow (by norm_num) alpha_pos

lemma rho_pow_four : rho ^ 4 = 12 := by
  unfold rho
  rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]
  have : alpha * ((4 : ℕ) : ℝ) = 2 + Real.logb 2 3 := by unfold alpha; push_cast; ring
  rw [this, Real.rpow_add (by norm_num), Real.rpow_logb (by norm_num) (by norm_num) (by norm_num)]
  norm_num

lemma le_rho_sq {x : ℝ} (hx : x ^ 2 ≤ 12) : x ≤ rho ^ 2 := by
  have h4 : (rho ^ 2) ^ 2 = 12 := by rw [← pow_mul]; exact rho_pow_four
  exact le_of_sq_le_sq (by rw [h4]; exact hx) (by have := one_lt_rho; positivity)

lemma rho_pow_eq (k : ℕ) : rho ^ k = ((2 ^ k : ℕ) : ℝ) ^ alpha := by
  unfold rho
  rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num), mul_comm, Real.rpow_mul (by norm_num)]
  simp

lemma pair_sign (φ : ℝ) :
    ‖(-1 + ph (2 * φ) • (1 : ℂ)) * (-1 + ph φ • (1 : ℂ))‖ ≤ rho ^ 2 := by
  refine le_rho_sq ?_
  have key : ∀ t : ℝ, ‖(-1 : ℂ) + ph t • (1 : ℂ)‖ ^ 2 = 2 - 2 * Real.cos t := by
    intro t
    rw [Complex.sq_norm, Complex.normSq_apply]
    simp only [ph, smul_eq_mul, mul_one, Complex.add_re, Complex.neg_re, Complex.one_re,
      Complex.add_im, Complex.neg_im, Complex.one_im, Complex.exp_ofReal_mul_I_re,
      Complex.exp_ofReal_mul_I_im]
    nlinarith [Real.sin_sq_add_cos_sq t]
  rw [norm_mul, mul_pow, key, key, show 2 * φ = φ + φ by ring, Real.cos_add]
  have hs : Real.sin φ * Real.sin φ = 1 - Real.cos φ * Real.cos φ := by
    nlinarith [Real.sin_sq_add_cos_sq φ]
  rw [hs]
  have h1 := Real.cos_le_one φ
  nlinarith [mul_nonneg (sub_nonneg.2 h1) (sq_nonneg (Real.cos φ + 1 / 3)),
    sq_nonneg (Real.cos φ + 1 / 3)]


end Rep

section Words

lemma gWord_append_single (l : List ℕ) (d : ℕ) : gWord (l ++ [d]) = gWord l * act d := by
  simp [gWord]

lemma bin_double (m d : ℕ) (hm : 1 ≤ m) (hd : d < 2) : bin (2 * m + d) = bin m ++ [d] := by
  have h0 : 2 * m + d ≠ 0 := by omega
  have hm0 : m ≠ 0 := by omega
  simp only [bin, h0, hm0, ite_false]
  rw [Nat.digits_def' (by norm_num) (by omega)]
  have e1 : (2 * m + d) % 2 = d := by omega
  have e2 : (2 * m + d) / 2 = m := by omega
  rw [e1, e2]
  simp

lemma padBin_double (w m d : ℕ) (hm : 1 ≤ m) (hd : d < 2) :
    padBin (w + 1) (2 * m + d) = padBin w m ++ [d] := by
  unfold padBin
  rw [bin_double m d hm hd]
  simp [List.length_append, Nat.add_sub_add_right]

lemma padBin_zero (n : ℕ) : padBin 0 n = bin n := by simp [padBin]

lemma gWord_padBin_double (w j m d : ℕ) (hm : 1 ≤ m) (hd : d < 2) :
    gWord (padBin (w - j) (2 * m + d)) = gWord (padBin (w - (j + 1)) m) * act d := by
  rw [← gWord_append_single]
  congr 1
  by_cases hj : j < w
  · rw [show w - j = (w - (j + 1)) + 1 by omega]
    exact padBin_double _ m d hm hd
  · rw [show w - j = 0 by omega, show w - (j + 1) = 0 by omega, padBin_zero, padBin_zero]
    exact bin_double m d hm hd

variable {A : Type} [NormedRing A] [NormedAlgebra ℂ A]

/-- The contraction bound for the weighted sums of a multiplicative representation of the
digit words, uniform in the padding width. -/
theorem rep_bound (rep : Equiv.Perm (Fin 3) → A) (hmul : ∀ σ τ, rep (σ * τ) = rep σ * rep τ)
    (c cB : ℝ) (hrep : ∀ σ, ‖rep σ‖ ≤ c) (hone : ‖(1 : A)‖ ≤ cB)
    (hf : ∀ φ, ‖fac (rep S) (rep R) φ‖ ≤ cB)
    (hpair : ∀ φ, ‖fac (rep S) (rep R) (2 * φ) * fac (rep S) (rep R) φ‖ ≤ rho ^ 2)
    (w : ℕ) (φ : ℝ) (a b : ℕ) (hab : a < b) :
    ‖wsum (fun n => rep (gWord (padBin w n))) φ a b‖
      ≤ ((2 * c * cB + (4 * c + 2 * c ^ 2) * cB / (rho - 1)) * rho) * ((b - a : ℕ) : ℝ) ^ alpha := by
  set ω : ℕ → ℕ → A := fun j n => rep (gWord (padBin (w - j) n)) with hω
  have hrel : ∀ j m, 1 ≤ m →
      ω j (2 * m) = ω (j + 1) m * rep S ∧ ω j (2 * m + 1) = ω (j + 1) m * rep R := by
    intro j m hm
    refine ⟨?_, ?_⟩
    · have := gWord_padBin_double w j m 0 hm (by norm_num)
      simp only [hω, add_zero] at this ⊢
      rw [this, hmul]
      rfl
    · have := gWord_padBin_double w j m 1 hm (by norm_num)
      simp only [hω] at this ⊢
      rw [this, hmul]
      rfl
  have hc : 0 ≤ c := (norm_nonneg _).trans (hrep 1)
  have hρ := one_lt_rho
  have hb := generic_bound (rep S) (rep R) c cB rho hρ (hrep S) (hrep R) hone hf hpair ω
    (fun j n => hrep _) hrel φ a b (Nat.clog 2 (b - a)) hab.le
    (by have := Nat.le_pow_clog (show 1 < 2 by norm_num) (b - a); omega)
  have hω0 : ω 0 = fun n => rep (gWord (padBin w n)) := by
    funext n; simp [hω]
  rw [hω0] at hb
  refine hb.trans ?_
  have hK : 0 ≤ 2 * c * cB + (4 * c + 2 * c ^ 2) * cB / (rho - 1) := by
    have : 0 ≤ cB := (norm_nonneg _).trans hone
    have : 0 < rho - 1 := by linarith
    positivity
  have hlt : 2 ^ Nat.clog 2 (b - a) ≤ 2 * (b - a) := by
    by_cases h1 : b - a = 1
    · rw [h1]; simp
    · have h2 : 1 < b - a := by omega
      have := Nat.pow_pred_clog_lt_self (show 1 < 2 by norm_num) h2
      have hk : 0 < Nat.clog 2 (b - a) := Nat.clog_pos (by norm_num) h2
      calc 2 ^ Nat.clog 2 (b - a) = 2 * 2 ^ (Nat.clog 2 (b - a)).pred := by
            rw [← pow_succ']; congr 1; rw [Nat.pred_eq_sub_one]; omega
        _ ≤ 2 * (b - a) := by omega
  have h3 : rho ^ Nat.clog 2 (b - a) ≤ rho * ((b - a : ℕ) : ℝ) ^ alpha := by
    rw [rho_pow_eq]
    calc (((2 ^ Nat.clog 2 (b - a) : ℕ)) : ℝ) ^ alpha ≤ ((2 * (b - a) : ℕ) : ℝ) ^ alpha :=
          Real.rpow_le_rpow (by positivity) (by exact_mod_cast hlt) alpha_pos.le
      _ = rho * ((b - a : ℕ) : ℝ) ^ alpha := by
          rw [Nat.cast_mul, Real.mul_rpow (by positivity) (by positivity)]
          simp [rho]
  calc _ ≤ (2 * c * cB + (4 * c + 2 * c ^ 2) * cB / (rho - 1)) * (rho * ((b - a : ℕ) : ℝ) ^ alpha) :=
        mul_le_mul_of_nonneg_left h3 hK
    _ = _ := by ring

end Words

section Fourier

lemma ph_nat_mul (k : ℕ) (x : ℝ) : ph (k * x) = ph x ^ k := by
  induction k with
  | zero => simp [ph_zero]
  | succ k ih =>
    rw [Nat.cast_succ, add_mul, one_mul, ph_add, ih, pow_succ]

lemma ph_eq_one_iff (M n r : ℕ) (hM : 1 ≤ M) :
    ph (2 * Real.pi / M * ((n : ℝ) - r)) = 1 ↔ n ≡ r [MOD M] := by
  have hM' : (M : ℝ) ≠ 0 := by positivity
  unfold ph
  rw [Complex.exp_eq_one_iff]
  constructor
  · rintro ⟨k, hk⟩
    have h1 : (2 * Real.pi / M * ((n : ℝ) - r)) = k * (2 * Real.pi) := by
      have := congrArg Complex.im hk
      simpa using this
    have h2 : ((n : ℝ) - r) = k * M := by
      field_simp at h1
      nlinarith [Real.pi_pos]
    have h3 : (n : ℤ) - r = k * M := by exact_mod_cast h2
    rw [Nat.modEq_iff_dvd, dvd_sub_comm]
    exact ⟨k, by linarith⟩
  · intro h
    rw [Nat.modEq_iff_dvd, dvd_sub_comm] at h
    obtain ⟨k, hk⟩ := h
    refine ⟨k, ?_⟩
    have h2 : ((n : ℝ) - r) = k * M := by
      have : (n : ℤ) - r = k * M := by rw [hk]; ring
      exact_mod_cast this
    have : (2 * Real.pi / M * ((n : ℝ) - r)) = k * (2 * Real.pi) := by
      rw [h2]; field_simp
    rw [this]
    push_cast
    ring

lemma ortho (M : ℕ) (hM : 1 ≤ M) (n r : ℕ) :
    ∑ t ∈ Finset.range M, ph (t * (2 * Real.pi / M * ((n : ℝ) - r)))
      = if n ≡ r [MOD M] then (M : ℂ) else 0 := by
  set u := ph (2 * Real.pi / M * ((n : ℝ) - r)) with hu
  simp only [ph_nat_mul]
  rw [← hu]
  have hM' : (M : ℝ) ≠ 0 := by positivity
  split_ifs with h
  · have : u = 1 := (ph_eq_one_iff M n r hM).2 h
    rw [this]
    simp
  · have hu1 : u ≠ 1 := fun h' => h ((ph_eq_one_iff M n r hM).1 h')
    rw [geom_sum_eq hu1]
    have : u ^ M = 1 := by
      rw [← ph_nat_mul]
      unfold ph
      have : (M : ℝ) * (2 * Real.pi / M * ((n : ℝ) - r)) = (((n : ℤ) - r : ℤ) : ℝ) * (2 * Real.pi) := by
        push_cast; field_simp
      rw [this]
      have := Complex.exp_int_mul_two_pi_mul_I (((n : ℤ) - r : ℤ))
      rw [← this]
      push_cast
      ring_nf
    rw [this]
    simp

lemma fourier_avg {E : Type} [NormedAddCommGroup E] [NormedSpace ℂ E] (Y : ℕ → E)
    (a b M r : ℕ) (hM : 1 ≤ M) (B : ℝ)
    (hB : ∀ φ : ℝ, ‖∑ n ∈ Finset.Ico a b, ph (φ * n) • Y n‖ ≤ B) :
    ‖∑ n ∈ Finset.Ico a b, (if n ≡ r [MOD M] then (1 : ℂ) else 0) • Y n‖ ≤ B := by
  have hM0 : (M : ℂ) ≠ 0 := by exact_mod_cast (by omega : M ≠ 0)
  have hMr : (0 : ℝ) < M := by exact_mod_cast hM
  have e1 : ∀ n : ℕ, (if n ≡ r [MOD M] then (1 : ℂ) else 0)
      = (1 / (M : ℂ)) * ∑ t ∈ Finset.range M,
        (ph (-(t * (2 * Real.pi / M) * r)) * ph (t * (2 * Real.pi / M) * n)) := by
    intro n
    have := ortho M hM n r
    have e2 : ∀ t : ℕ, ph (-(t * (2 * Real.pi / M) * r)) * ph (t * (2 * Real.pi / M) * n)
        = ph (t * (2 * Real.pi / M * ((n : ℝ) - r))) := by
      intro t
      rw [← ph_add]; congr 1; ring
    simp only [e2, this]
    split_ifs
    · field_simp
    · simp
  have e3 : ∑ n ∈ Finset.Ico a b, (if n ≡ r [MOD M] then (1 : ℂ) else 0) • Y n
      = (1 / (M : ℂ)) • ∑ t ∈ Finset.range M, ph (-(t * (2 * Real.pi / M) * r)) •
        ∑ n ∈ Finset.Ico a b, ph (t * (2 * Real.pi / M) * n) • Y n := by
    simp only [e1, Finset.smul_sum, Finset.sum_smul, mul_smul]
    rw [Finset.sum_comm]
  rw [e3, norm_smul]
  have : ‖∑ t ∈ Finset.range M, ph (-(t * (2 * Real.pi / M) * r)) •
        ∑ n ∈ Finset.Ico a b, ph (t * (2 * Real.pi / M) * n) • Y n‖ ≤ M * B := by
    refine (norm_sum_le _ _).trans ?_
    calc _ ≤ ∑ t ∈ Finset.range M, B := Finset.sum_le_sum fun t _ => by
          rw [norm_smul, norm_ph, one_mul]; exact hB _
      _ = M * B := by simp
  calc ‖(1 / (M : ℂ))‖ * _ ≤ ‖(1 / (M : ℂ))‖ * (M * B) :=
        mul_le_mul_of_nonneg_left this (norm_nonneg _)
    _ = B := by
        rw [norm_div, norm_one, Complex.norm_natCast]
        field_simp

end Fourier

section Reps

open scoped Matrix.Norms.Frobenius

/-- The sign of a permutation as a complex number. -/
noncomputable def sgnC (σ : Equiv.Perm (Fin 3)) : ℂ := (((Equiv.Perm.sign σ : ℤˣ) : ℤ) : ℂ)

lemma sgnC_mul (σ τ : Equiv.Perm (Fin 3)) : sgnC (σ * τ) = sgnC σ * sgnC τ := by
  simp [sgnC, Equiv.Perm.sign_mul]

lemma sgnC_inv (σ : Equiv.Perm (Fin 3)) : sgnC σ⁻¹ = sgnC σ := by
  simp [sgnC, Equiv.Perm.sign_inv]

lemma norm_sgnC (σ : Equiv.Perm (Fin 3)) : ‖sgnC σ‖ = 1 := by
  rcases Int.units_eq_one_or (Equiv.Perm.sign σ) with h | h <;> simp [sgnC, h]

lemma sgnC_S : sgnC S = -1 := by
  simp [sgnC, S, Equiv.Perm.sign_swap (show (0 : Fin 3) ≠ 1 by decide)]

lemma sgnC_R : sgnC R = 1 := by
  simp [sgnC, R, sign_finRotate]

/-- Sign component of the key bound. -/
lemma sign_key : ∃ K : ℝ, ∀ (w : ℕ) (φ : ℝ) (a b : ℕ), a < b →
    ‖wsum (fun n => sgnC (gWord (padBin w n))) φ a b‖ ≤ K * ((b - a : ℕ) : ℝ) ^ alpha := by
  refine ⟨_, fun w φ a b hab => rep_bound sgnC sgnC_mul 1 2 (fun σ => (norm_sgnC σ).le)
    (by simp) ?_ ?_ w φ a b hab⟩
  · intro φ
    simp only [fac, sgnC_S, sgnC_R]
    refine (norm_add_le _ _).trans ?_
    rw [norm_ph_smul]
    simp
    norm_num
  · intro φ
    simp only [fac, sgnC_S, sgnC_R]
    exact pair_sign φ

/-- Standard-plane component of the key bound. -/
lemma dm_key : ∃ K : ℝ, ∀ (w : ℕ) (φ : ℝ) (a b : ℕ), a < b →
    ‖wsum (fun n => Dm (gWord (padBin w n))) φ a b‖ ≤ K * ((b - a : ℕ) : ℝ) ^ alpha := by
  refine ⟨_, fun w φ a b hab => rep_bound Dm (fun σ τ => (Dm_mul σ τ).symm) 3 6 norm_Dm
    (norm_one_mat.trans (by norm_num)) ?_ ?_ w φ a b hab⟩
  · intro φ
    refine (norm_add_le _ _).trans ?_
    rw [norm_ph_smul]
    have := norm_Dm S
    have := norm_Dm R
    linarith
  · intro φ
    exact le_rho_sq (pair_Dm _ _ (norm_ph _) (norm_ph _))

end Reps

section Assembly

open scoped Matrix.Norms.Frobenius

lemma entry_le_fro (A : Matrix (Fin 3) (Fin 3) ℂ) (i j : Fin 3) : ‖A i j‖ ≤ ‖A‖ := by
  refine le_of_sq_le_sq ?_ (norm_nonneg _)
  rw [fro_sq]
  calc ‖A i j‖ ^ 2 ≤ ∑ j', ‖A i j'‖ ^ 2 :=
        Finset.single_le_sum (f := fun j' => ‖A i j'‖ ^ 2) (fun _ _ => sq_nonneg _)
          (Finset.mem_univ j)
    _ ≤ ∑ i', ∑ j', ‖A i' j'‖ ^ 2 :=
        Finset.single_le_sum (f := fun i' => ∑ j', ‖A i' j'‖ ^ 2)
          (fun _ _ => Finset.sum_nonneg fun _ _ => sq_nonneg _) (Finset.mem_univ i)

lemma norm_trace_mul_le (A F : Matrix (Fin 3) (Fin 3) ℂ) (hA : ∀ i j, ‖A i j‖ ≤ 1) :
    ‖Matrix.trace (A * F)‖ ≤ 9 * ‖F‖ := by
  simp only [Matrix.trace, Matrix.diag, Matrix.mul_apply]
  refine (norm_sum_le _ _).trans ?_
  calc ∑ i, ‖∑ j, A i j * F j i‖ ≤ ∑ _i : Fin 3, ∑ _j : Fin 3, ‖F‖ :=
        Finset.sum_le_sum fun i _ => (norm_sum_le _ _).trans (Finset.sum_le_sum fun j _ => by
          rw [norm_mul]
          calc ‖A i j‖ * ‖F j i‖ ≤ 1 * ‖F‖ :=
                mul_le_mul (hA i j) (entry_le_fro F j i) (norm_nonneg _) zero_le_one
            _ = ‖F‖ := one_mul _)
    _ = 9 * ‖F‖ := by simp; ring

lemma norm_Dm_entry (σ : Equiv.Perm (Fin 3)) (i j : Fin 3) : ‖Dm σ i j‖ ≤ 1 := by
  simp only [Dm, Matrix.of_apply]
  split_ifs <;> norm_num

lemma trace_Dm (τ : Equiv.Perm (Fin 3)) :
    Matrix.trace (Dm τ) = (((Finset.univ.filter (fun i => τ i = i)).card : ℕ) : ℂ) - 1 := by
  simp only [Matrix.trace, Matrix.diag, Dm, Matrix.of_apply, Finset.sum_sub_distrib]
  rw [Finset.card_filter]
  push_cast
  simp

lemma fix_identity : ∀ τ : Equiv.Perm (Fin 3), (if τ = 1 then (6 : ℤ) else 0) - 1
    = ((Equiv.Perm.sign τ : ℤˣ) : ℤ)
      + 2 * (((Finset.univ.filter (fun i => τ i = i)).card : ℤ) - 1) := by
  decide +kernel

lemma indicator_identity (σ h : Equiv.Perm (Fin 3)) :
    (if σ = h then (1 : ℂ) else 0) - 1 / 6
      = (1 / 6) * (sgnC h * sgnC σ + 2 * Matrix.trace (Dm h⁻¹ * Dm σ)) := by
  rw [Dm_mul, trace_Dm, ← sgnC_inv h, ← sgnC_mul]
  have key := fix_identity (h⁻¹ * σ)
  have hiff : σ = h ↔ h⁻¹ * σ = 1 := by
    rw [inv_mul_eq_one]; exact eq_comm
  simp only [hiff]
  have key' : ((if h⁻¹ * σ = 1 then (6 : ℤ) else 0) - 1 : ℤ)
      = (((Equiv.Perm.sign (h⁻¹ * σ) : ℤˣ) : ℤ)
        + 2 * (((Finset.univ.filter (fun i => (h⁻¹ * σ) i = i)).card : ℤ) - 1)) := key
  have key'' := congrArg (fun z : ℤ => (z : ℂ)) key'
  simp only [Int.cast_sub, Int.cast_add, Int.cast_mul, Int.cast_natCast, Int.cast_ofNat,
    Int.cast_one] at key''
  unfold sgnC
  split_ifs at key'' ⊢ <;> push_cast at key'' ⊢ <;> linear_combination (1 / 6 : ℂ) * key''

end Assembly

section Core

open scoped Matrix.Norms.Frobenius

/-- The uniform discrepancy bound for the padded words of any width, with no prefix or suffix. -/
lemma disc_core : ∃ K : ℝ, ∀ (w a b M r : ℕ), a ≤ b → 1 ≤ M → ∀ h : Equiv.Perm (Fin 3),
    disc (Finset.Icc a b) M r (fun n => gWord (padBin w n)) h
      ≤ K * ((Finset.Icc a b).card : ℝ) ^ alpha := by
  obtain ⟨K1, hK1⟩ := sign_key
  obtain ⟨K2, hK2⟩ := dm_key
  refine ⟨(K1 + 18 * K2) / 6, ?_⟩
  intro w a b M r hab hM h
  have hab' : a < b + 1 := Nat.lt_succ_of_le hab
  have hIcc : Finset.Icc a b = Finset.Ico a (b + 1) := by ext n; simp only [Finset.mem_Icc, Finset.mem_Ico]; omega
  have hcard : ((Finset.Icc a b).card : ℝ) = ((b + 1 - a : ℕ) : ℝ) := by
    rw [Nat.card_Icc]
  rw [hcard, hIcc]
  set I := Finset.Ico a (b + 1) with hI
  set g : ℕ → Equiv.Perm (Fin 3) := fun n => gWord (padBin w n) with hg
  set δ : ℕ → ℂ := fun n => if n ≡ r [MOD M] then (1 : ℂ) else 0 with hδ
  have hB1 := fourier_avg (E := ℂ) (fun n => sgnC (g n)) a (b + 1) M r hM _
    (fun φ => hK1 w φ a (b + 1) hab')
  have hB2 := fourier_avg (E := Matrix (Fin 3) (Fin 3) ℂ) (fun n => Dm (g n)) a (b + 1) M r hM _
    (fun φ => hK2 w φ a (b + 1) hab')
  -- the discrepancy as a complex sum
  have e1 : ((((I.filter (fun n => n ≡ r [MOD M] ∧ g n = h)).card : ℝ)
      - (1 / 6) * ((I.filter (fun n => n ≡ r [MOD M])).card : ℝ) : ℝ) : ℂ)
      = ∑ n ∈ I, δ n * ((if g n = h then (1 : ℂ) else 0) - 1 / 6) := by
    rw [Finset.card_filter, Finset.card_filter]
    push_cast
    rw [Finset.mul_sum, ← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun n _ => ?_
    by_cases h1 : n ≡ r [MOD M] <;> by_cases h2 : g n = h <;> simp [hδ, h1, h2]
  have e2 : ∑ n ∈ I, δ n * ((if g n = h then (1 : ℂ) else 0) - 1 / 6)
      = (1 / 6) * (sgnC h * ∑ n ∈ I, δ n • sgnC (g n))
        + (1 / 3) * Matrix.trace (Dm h⁻¹ * ∑ n ∈ I, δ n • Dm (g n)) := by
    rw [Matrix.mul_sum, Matrix.trace_sum, Finset.mul_sum, Finset.mul_sum, Finset.mul_sum,
      ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun n _ => ?_
    rw [indicator_identity (g n) h, Matrix.mul_smul, Matrix.trace_smul]
    simp only [smul_eq_mul]
    ring
  have hT := norm_trace_mul_le (Dm h⁻¹) (∑ n ∈ I, δ n • Dm (g n)) (norm_Dm_entry _)
  have hsum1 : ‖∑ n ∈ I, δ n • sgnC (g n)‖ ≤ K1 * ((b + 1 - a : ℕ) : ℝ) ^ alpha := hB1
  have hsum2 : ‖∑ n ∈ I, δ n • Dm (g n)‖ ≤ K2 * ((b + 1 - a : ℕ) : ℝ) ^ alpha := hB2
  unfold disc
  rw [← Real.norm_eq_abs, ← Complex.norm_real, e1, e2]
  refine (norm_add_le _ _).trans ?_
  rw [norm_mul, norm_mul, norm_mul, norm_sgnC]
  have hL : 0 ≤ ((b + 1 - a : ℕ) : ℝ) ^ alpha := by positivity
  have hn1 : ‖(1 / 6 : ℂ)‖ = 1 / 6 := by norm_num
  have hn2 : ‖(1 / 3 : ℂ)‖ = 1 / 3 := by norm_num
  rw [hn1, hn2]
  nlinarith [hsum1, hsum2, hT, norm_nonneg (∑ n ∈ I, δ n • sgnC (g n)),
    norm_nonneg (∑ n ∈ I, δ n • Dm (g n))]

end Core

lemma disc_pq (I : Finset ℕ) (M r : ℕ) (f : ℕ → Equiv.Perm (Fin 3)) (h p q : Equiv.Perm (Fin 3)) :
    disc I M r (fun n => p * f n * q) h = disc I M r f (p⁻¹ * h * q⁻¹) := by
  have hf : ∀ n, p * f n * q = h ↔ f n = p⁻¹ * h * q⁻¹ := by
    intro n
    constructor
    · intro hx; rw [← hx]; group
    · intro hx; rw [hx]; group
  unfold disc
  simp only [hf]

/-- Claim L1216: uniform sublinear discrepancy of the S3 digit action against every integer
congruence. -/
theorem claim : statement := by
  obtain ⟨K, hK⟩ := disc_core
  refine ⟨K, fun a b hab M hM r h p q => ⟨?_, fun w _ => ?_⟩⟩
  · have : (fun n => p * gWord (bin n) * q) = fun n => p * gWord (padBin 0 n) * q := by
      funext n; rw [padBin_zero]
    rw [this, disc_pq]
    exact hK 0 a b M r hab hM _
  · rw [disc_pq]
    exact hK w a b M r hab hM _

end Collatz.L1216
