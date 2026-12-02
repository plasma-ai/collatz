/-
Collatz/G1Tower/L3743_PdReturnLocalCost/Proof.lean -- proof of claim
L3743.

Wiki claim: wiki/theory/g1_tower/L3743_pd_return_local_cost (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Orbit scans: kernel-checked scans give the run starts, depths,
  clearances and first visits to 1 at times 268 and 1193, and the
  `1 <-> 2` cycle extends present-domination to every later time (`scan`,
  `scan_sound`, `val_upper`, `cycle_after`, `pair_of_scan`, `scan16`,
  `scan64`).
* Unique pair sums: divisibility shows that a sum of two orbit frequencies
  determines the pair up to order (`Mark`, `UniquePairs`,
  `unique_of_marks`, `marks16`, `marks64`).
* Mass bound: with `X` the squared norm of the Fourier sum, orthogonality
  gives `mean X = N` and `mean X^2 <= 2 N^2`, and a quadratic lower bound
  for `log(1 + X)` gives `M_(D+2) >= log 3` (`mean`, `mean_chi`, `wave`,
  `second_moment`, `fourth_moment`, `log_minorant`, `mass_as_mean`,
  `log_three_le_mass`).
* Increment: since `M_1 = log 2`, the increment is at least `log(3/2)`,
  which exceeds the required bound (`mass_one`, `mass_increment`,
  `third_lt_log`).
-/
import Collatz.G1Tower.L3743_PdReturnLocalCost.Statement

open Collatz Collatz.L3743 MeasureTheory
open scoped BigOperators ComplexConjugate

namespace Collatz.L3743

private noncomputable def mean {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    (f : ℝ × ℝ → E) : E :=
  ∫ φ in (0:ℝ)..1, ∫ θ in (0:ℝ)..1, f (φ, θ)

private theorem inner_cont {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    {f : ℝ × ℝ → E} (hf : Continuous f) :
    Continuous (fun φ => ∫ θ in (0:ℝ)..1, f (φ, θ)) :=
  intervalIntegral.continuous_parametric_intervalIntegral_of_continuous'
    (f := fun φ θ => f (φ, θ)) hf 0 1

private theorem section_cont {E : Type*} [TopologicalSpace E] {f : ℝ × ℝ → E}
    (hf : Continuous f) (φ : ℝ) : Continuous (fun θ => f (φ, θ)) :=
  hf.comp (continuous_const.prodMk continuous_id)

private theorem mean_sum {E ι : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    [Fintype ι] (f : ι → ℝ × ℝ → E) (hf : ∀ i, Continuous (f i)) :
    mean (fun z => ∑ i, f i z) = ∑ i, mean (f i) := by
  unfold mean
  have h φ : (∫ θ in (0:ℝ)..1, ∑ i, f i (φ, θ)) = ∑ i, ∫ θ in (0:ℝ)..1, f i (φ, θ) :=
    intervalIntegral.integral_finsetSum fun i _ => (section_cont (hf i) φ).intervalIntegrable ..
  simp_rw [h]
  exact intervalIntegral.integral_finsetSum fun i _ => (inner_cont (hf i)).intervalIntegrable ..

private theorem mean_mono {f g : ℝ × ℝ → ℝ} (hf : Continuous f) (hg : Continuous g)
    (h : ∀ z, f z ≤ g z) : mean f ≤ mean g := by
  apply intervalIntegral.integral_mono_on (by norm_num) (inner_cont hf |>.intervalIntegrable ..)
    (inner_cont hg |>.intervalIntegrable ..)
  intro φ _
  exact intervalIntegral.integral_mono_on (by norm_num) ((section_cont hf φ).intervalIntegrable ..)
    ((section_cont hg φ).intervalIntegrable ..) (fun θ _ => h (φ, θ))

private theorem mean_sub {f g : ℝ × ℝ → ℝ} (hf : Continuous f) (hg : Continuous g) :
    mean (fun z => f z - g z) = mean f - mean g := by
  unfold mean
  have h φ := intervalIntegral.integral_sub
    ((section_cont hf φ).intervalIntegrable (μ := volume) 0 1)
    ((section_cont hg φ).intervalIntegrable (μ := volume) 0 1)
  simp_rw [h]
  exact intervalIntegral.integral_sub (inner_cont hf |>.intervalIntegrable ..)
    (inner_cont hg |>.intervalIntegrable ..)

private theorem mean_div (f : ℝ × ℝ → ℝ) (c : ℝ) :
    mean (fun z => f z / c) = mean f / c := by
  simp only [mean, intervalIntegral.integral_div]

private theorem mean_const_mul (f : ℝ × ℝ → ℝ) (c : ℝ) :
    mean (fun z => c * f z) = c * mean f := by
  simp only [mean, intervalIntegral.integral_const_mul]

private theorem mean_cast (f : ℝ × ℝ → ℝ) :
    mean (fun z => (f z : ℂ)) = ((mean f : ℝ) : ℂ) := by
  simp only [mean, intervalIntegral.integral_ofReal]

private theorem e_add (r s : ℝ) : e (r + s) = e r * e s := by
  simp [e, mul_add, Complex.exp_add]

private theorem e_conj (r : ℝ) : conj (e r) = e (-r) := by
  simp [e, two_mul, ← Complex.exp_conj]

private theorem norm_e (r : ℝ) : ‖e r‖ = 1 := by
  simp [e, Complex.norm_exp, Complex.mul_re, Complex.mul_im]

private theorem integral_e (k : ℤ) :
    (∫ t in (0:ℝ)..1, e (k * t)) = if k = 0 then 1 else 0 := by
  by_cases hk : k = 0
  · simp [hk, e]
  simp only [hk, ↓reduceIte]
  let c : ℂ := (k : ℂ) * (2 * Real.pi * Complex.I)
  have hc : c ≠ 0 := mul_ne_zero (by exact_mod_cast hk) Complex.two_pi_I_ne_zero
  have he (t : ℝ) : e (k * t) = Complex.exp (c * t) := by
    unfold e c
    push_cast
    ring_nf
  simp_rw [he]
  rw [integral_exp_mul_complex hc]
  simp [c, Complex.exp_int_mul_two_pi_mul_I]

private noncomputable def chi (a b : ℤ) (z : ℝ × ℝ) : ℂ :=
  e (a * z.2 + b * z.1)

private theorem chi_cont (a b : ℤ) : Continuous (chi a b) := by
  unfold chi e
  fun_prop

private theorem chi_mul (a b c d : ℤ) (z : ℝ × ℝ) :
    chi a b z * chi c d z = chi (a+c) (b+d) z := by
  simp only [chi, ← e_add, Int.cast_add]
  congr 1
  ring

private theorem chi_mul_conj (a b c d : ℤ) (z : ℝ × ℝ) :
    chi a b z * conj (chi c d z) = chi (a-c) (b-d) z := by
  simp only [chi, e_conj, ← e_add, Int.cast_sub]
  congr 1
  ring

private theorem mean_chi (a b : ℤ) :
    mean (chi a b) = if a = 0 ∧ b = 0 then 1 else 0 := by
  simp only [mean, chi, e_add, intervalIntegral.integral_mul_const, integral_e,
    intervalIntegral.integral_const_mul]
  split_ifs <;> simp_all

private noncomputable def wave {ι : Type*} [Fintype ι] (a b : ι → ℕ) (z : ℝ × ℝ) : ℂ :=
  ∑ i, chi (a i) (b i) z

private theorem wave_cont {ι : Type*} [Fintype ι] (a b : ι → ℕ) :
    Continuous (wave a b) := by
  unfold wave
  exact continuous_finset_sum _ fun i _ => chi_cont _ _

private theorem moment {ι : Type*} [Fintype ι] (a b : ι → ℕ) :
    mean (fun z => ‖wave a b z‖ ^ 2) =
      ∑ i, ∑ j, if a i = a j ∧ b i = b j then (1:ℝ) else 0 := by
  classical
  let f (i j : ι) := chi ((a i : ℤ) - a j) ((b i : ℤ) - b j)
  have hp (z : ℝ × ℝ) : ((‖wave a b z‖ ^ 2 : ℝ) : ℂ) = ∑ i, ∑ j, f i j z := by
    rw [Complex.ofReal_pow, ← Complex.mul_conj']
    simp only [wave, map_sum, Fintype.sum_mul_sum, chi_mul_conj, f]
  apply Complex.ofReal_injective
  rw [← mean_cast]
  simp_rw [hp]
  rw [mean_sum (fun i z => ∑ j, f i j z) (fun i => by
    dsimp [f]; exact continuous_finset_sum _ fun j _ => chi_cont _ _)]
  have hi (i : ι) := mean_sum (f i) (fun j => chi_cont _ _)
  simp_rw [hi]
  simp [f, mean_chi, sub_eq_zero]

private theorem wave_sq {ι : Type*} [Fintype ι] (a b : ι → ℕ) (z : ℝ × ℝ) :
    wave a b z ^ 2 = wave (fun p : ι × ι => a p.1 + a p.2)
      (fun p => b p.1 + b p.2) z := by
  simp only [sq, wave, Fintype.sum_mul_sum, Fintype.sum_prod_type, chi_mul, Nat.cast_add]

private def UniquePairs {N : ℕ} (b : Fin N → ℕ) : Prop :=
  ∀ p q : Fin N × Fin N, p.1.val + p.2.val = q.1.val + q.2.val →
    b p.1 + b p.2 = b q.1 + b q.2 → p = q ∨ p.swap = q

private theorem second_moment {N : ℕ} (b : Fin N → ℕ) :
    mean (fun z => ‖wave Fin.val b z‖ ^ 2) = N := by
  rw [moment]
  have h (i j : Fin N) : (i.val = j.val ∧ b i = b j) ↔ i = j := by
    constructor
    · exact fun hij => Fin.ext hij.1
    · rintro rfl
      exact ⟨rfl, rfl⟩
  simp [h]

private theorem fourth_moment {N : ℕ} {b : Fin N → ℕ} (h : UniquePairs b) :
    mean (fun z => (‖wave Fin.val b z‖ ^ 2)^2) ≤ 2 * (N:ℝ)^2 := by
  let a' (p : Fin N × Fin N) := p.1.val + p.2.val
  let b' (p : Fin N × Fin N) := b p.1 + b p.2
  have hp z : (‖wave Fin.val b z‖ ^ 2)^2 = ‖wave a' b' z‖^2 := by
    rw [← norm_pow, wave_sq]
  simp_rw [hp]
  rw [moment]
  calc
    _ ≤ ∑ p : Fin N × Fin N, ∑ q : Fin N × Fin N,
        ((if p = q then (1:ℝ) else 0) + (if p.swap = q then 1 else 0)) := by
      gcongr with p _ q _
      by_cases hab : a' p = a' q ∧ b' p = b' q
      · rcases h p q hab.1 hab.2 with h₁ | h₂ <;> simp [*] <;> split <;> norm_num
      · simp [hab]
        split_ifs <;> norm_num
    _ = _ := by simp [Finset.sum_add_distrib]; ring

private theorem log_minorant {L y : ℝ} (hL : 8 ≤ L) (hy : 0 ≤ y) :
    Real.log 9 * (y / L - y^2 / (4*L^2)) ≤ Real.log (1+y) := by
  have hL' : 0 < L := by linarith
  let w := y / L
  have hw : 0 ≤ w := div_nonneg hy hL'.le
  have hwL : w * L = y := div_mul_cancel₀ _ hL'.ne'
  have heq : y / L - y^2 / (4*L^2) = w - w^2/4 := by
    dsimp [w]
    ring
  rw [heq]
  have hlog : 0 ≤ Real.log 9 := Real.log_nonneg (by norm_num)
  by_cases h : w ≤ 1
  · have hh := strictConcaveOn_log_Ioi.concaveOn.2
      (show (1:ℝ) ∈ Set.Ioi 0 by norm_num) (show (9:ℝ) ∈ Set.Ioi 0 by norm_num)
      (sub_nonneg.mpr h) hw (show (1-w)+w = 1 by ring)
    simp only [smul_eq_mul, Real.log_one, mul_zero, zero_add, mul_one] at hh
    calc
      _ ≤ Real.log 9 * w := by gcongr; nlinarith [sq_nonneg w]
      _ ≤ Real.log (1-w+w*9) := by rwa [mul_comm]
      _ ≤ Real.log (1+y) := by
        apply Real.log_le_log
        · linarith
        · nlinarith [mul_nonneg hw (sub_nonneg.mpr hL)]
  · calc
      _ ≤ Real.log 9 * 1 := by gcongr; nlinarith [sq_nonneg (w-2)]
      _ ≤ Real.log (1+y) := by
        rw [mul_one]
        apply Real.log_le_log (by norm_num)
        nlinarith [mul_nonneg (show 0 ≤ w-1 by linarith) hL'.le]

private theorem mass_as_mean (n N : ℕ) :
    mass n N = mean (fun z => Real.log (1 + ‖wave Fin.val (fun i : Fin N => x n i) z‖^2)) := by
  simp [mass, massIntegrand, mean, wave, chi, ← Fin.sum_univ_eq_sum_range]

private theorem log_three_le_mass {n N : ℕ} (hN : 8 ≤ N)
    (hu : UniquePairs (fun i : Fin N => x n i)) : Real.log 3 ≤ mass n N := by
  let b (i : Fin N) := x n i
  let X (z : ℝ × ℝ) := ‖wave Fin.val b z‖^2
  let L := (N : ℝ)
  have hL : 8 ≤ L := by dsimp [L]; exact_mod_cast hN
  have hL' : 0 < L := by linarith
  have h₁ : mean X = L := second_moment b
  have h₂ : mean (fun z => X z ^ 2) ≤ 2 * L^2 := fourth_moment hu
  have hc : Continuous X := by dsimp [X]; exact (wave_cont _ _).norm.pow 2
  have hn z : 0 ≤ X z := sq_nonneg _
  have hm : mean (fun z => Real.log 9 * (X z / L - X z ^ 2 / (4*L^2))) ≤ mass n N := by
    rw [mass_as_mean]
    apply mean_mono
    · fun_prop
    · apply Continuous.log (continuous_const.add hc)
      intro z
      have := hn z
      change 1 + X z ≠ 0
      linarith
    · exact fun z => log_minorant hL (hn z)
  rw [mean_const_mul, mean_sub (by fun_prop) (by fun_prop), mean_div, mean_div, h₁] at hm
  have hq := div_le_div_of_nonneg_right h₂ (show 0 ≤ 4*L^2 by positivity)
  have hv : (2 * L^2) / (4 * L^2) = 1 / 2 := by field_simp; ring
  rw [hv] at hq
  rw [div_self hL'.ne'] at hm
  have hlog : Real.log 9 = 2 * Real.log 3 := by
    rw [show (9:ℝ) = 3^2 by norm_num, Real.log_pow]; norm_num
  have hpos : 0 ≤ Real.log 3 := Real.log_nonneg (by norm_num)
  rw [hlog] at hm
  nlinarith [mul_nonneg hpos (sub_nonneg.mpr hq)]

private theorem mass_one (n : ℕ) : mass n 1 = Real.log 2 := by
  simp [mass, massIntegrand, norm_e]
  norm_num

private theorem mass_increment {n N : ℕ} (hN : 8 ≤ N)
    (hu : UniquePairs (fun i : Fin N => x n i)) :
    Real.log ((15 + √221) / 20) ≤ mass n N - mass n 1 := by
  have hs := Real.sq_sqrt (show (0:ℝ) ≤ 221 by norm_num)
  have h : Real.log ((15 + √221) / 20) ≤ Real.log (3/2) := by
    apply Real.log_le_log (by positivity)
    nlinarith [Real.sqrt_nonneg 221]
  rw [Real.log_div (by norm_num : (3:ℝ) ≠ 0) (by norm_num)] at h
  rw [mass_one]
  linarith [log_three_le_mass hN hu]

private theorem third_lt_log : 1 / 3 < Real.log ((15 + √221) / 20) := by
  have hs := Real.sq_sqrt (show (0:ℝ) ≤ 221 by norm_num)
  have h : (6/5:ℝ)^2 < (15 + √221) / 20 := by nlinarith [Real.sqrt_nonneg 221]
  have hl := Real.log_lt_log (by norm_num : 0 < (6/5:ℝ)^2) h
  have hb := Real.one_sub_inv_le_log_of_pos (by norm_num : 0 < (6/5:ℝ))
  rw [Real.log_pow] at hl
  norm_num at hb hl ⊢
  linarith

private def cap (D t : ℕ) : ℕ :=
  if t < D+1 then 3*D+2*t else D-2+2*t

private def Good (D t v : ℕ) : Prop :=
  v ≠ 1 ∧
  (t < D ∨ t = D+1 → v % 2 = 1) ∧
  (t = D → v % 2 = 0) ∧
  (t = 0 ∨ t = D+1 → (v+1) % 2^D = 0) ∧
  (v+1) % 2^(cap D t / 3 + 1) ≠ 0

private instance (D t v : ℕ) : Decidable (Good D t v) := by
  unfold Good
  infer_instance

private def scan (D : ℕ) : ℕ → ℕ → ℕ → Bool
  | 0, _, v => v == 1
  | k+1, t, v => decide (Good D t v) && scan D k (t+1) (collatzT v)

private theorem scan_sound {D k t v : ℕ} (h : scan D k t v = true) :
    x v k = 1 ∧ ∀ i, i < k → Good D (t+i) (x v i) := by
  induction k generalizing t v with
  | zero =>
    simp [scan] at h
    exact ⟨h, by omega⟩
  | succ k ih =>
    simp only [scan, Bool.and_eq_true, decide_eq_true_eq] at h
    obtain ⟨hv, hi⟩ := ih h.2
    refine ⟨hv, ?_⟩
    intro i hlt
    cases i with
    | zero => exact h.1
    | succ i =>
      change Good D (t + i.succ) (x (collatzT v) i)
      rw [show t + i.succ = (t+1)+i by omega]
      exact hi i (by omega)

private theorem val_upper {p v k : ℕ} (hp : p ≠ 1) (hv : v ≠ 0)
    (h : v % p^(k+1) ≠ 0) : padicValNat p v ≤ k := by
  by_contra! hk
  exact h (Nat.dvd_iff_mod_eq_zero.mp ((Nat.pow_dvd_iff_le_padicValNat hp hv).2 hk))

private theorem cycle_after {n T : ℕ} (h : x n T = 1) (j : ℕ) (hj : T ≤ j) :
    x n j = 1 ∨ x n j = 2 := by
  obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le hj
  clear hj
  induction k with
  | zero => exact Or.inl h
  | succ k ih =>
    change x n (T+k+1) = 1 ∨ x n (T+k+1) = 2
    have hnext : x n (T+k+1) = collatzT (x n (T+k)) :=
      Function.iterate_succ_apply' ..
    rcases ih with h₁ | h₂
    · right; rw [hnext, h₁]; decide
    · left; rw [hnext, h₂]; decide

private theorem pair_of_scan {n D T clr : ℕ} (hn : 0 < n) (hD : 8 ≤ D) (hT : D+1 < T)
    (hc : 3*(D:ℤ)-2 = clr) (hs : scan D T 0 n = true)
    (hu : UniquePairs (fun i : Fin (D+2) => x n i)) :
    PairData D n clr T := by
  obtain ⟨hone, hall⟩ := scan_sound hs
  have good (j : ℕ) (hj : j < T) : Good D j (x n j) := by simpa using hall j hj
  have hbound (j : ℕ) : 3 * depth n j ≤ cap D j := by
    by_cases hj : j < T
    · have hb : depth n j ≤ cap D j / 3 :=
        val_upper (by decide) (Nat.succ_ne_zero _) (good j hj).2.2.2.2
      omega
    · have hb : depth n j ≤ 1 := by
        apply val_upper (by decide) (Nat.succ_ne_zero _)
        rcases cycle_after hone j (by omega) with h | h <;> rw [h] <;> decide
      simp only [cap]
      split <;> omega
  have hdge (j : ℕ) (hj : j = 0 ∨ j = D+1) : D ≤ depth n j := by
    have ht : j < T := by omega
    exact (Nat.pow_dvd_iff_le_padicValNat (by decide : 2 ≠ 1) (Nat.succ_ne_zero _)).1
      (Nat.dvd_iff_mod_eq_zero.mpr ((good j ht).2.2.2.1 hj))
  have hd0 : depth n 0 = D := by
    have := hbound 0
    simp [cap] at this
    have := hdge 0 (Or.inl rfl)
    omega
  have hd₁ : depth n (D+1) = D := by
    have := hbound (D+1)
    simp [cap] at this
    have := hdge (D+1) (Or.inr rfl)
    omega
  have pd₀ : IsPd n 0 := by
    intro j _
    have h := hbound j
    simp only [cap] at h
    simp only [sigma, hd0, Nat.cast_zero, mul_zero, sub_zero]
    split at h <;> omega
  have pd₁ : IsPd n (D+1) := by
    intro j hj
    have h := hbound j
    simp [cap, Nat.not_lt.mpr hj] at h
    simp only [sigma, hd₁, Nat.cast_add, Nat.cast_one]
    omega
  have hodd (j : ℕ) (hj : j < D) : x n j % 2 = 1 := (good j (by omega)).2.1 (Or.inl hj)
  have heven : x n D % 2 = 0 := (good D (by omega)).2.2.1 rfl
  have hgap : evenGap n 0 (D+1) = 1 := by simp [evenGap, hd0]
  refine ⟨hn, ⟨hodd 0 (by omega), Or.inl rfl⟩, pd₀,
    ⟨(good _ hT).2.1 (Or.inr rfl), Or.inr (by simpa using heven)⟩, pd₁, ?_,
    hd0, hd₁, hodd, ?_, hgap, ?_, mass_increment (by omega) hu, third_lt_log,
    hone, fun j hj => (good j hj).1⟩
  · rintro t ht ht' ⟨⟨_, hprev⟩, _⟩
    have := hodd (t-1) (by omega)
    omega
  · intro j hj hj'
    have : j = D := by omega
    simpa [this] using heven
  · simpa [clearance, hgap] using hc

set_option maxRecDepth 10000 in
set_option maxHeartbeats 2000000 in
private theorem scan16 : scan 16 268 0 9785245695 = true := by decide +kernel

set_option maxRecDepth 20000 in
set_option maxHeartbeats 4000000 in
private theorem scan64 : scan 64 1193 0 28421783759099645432693444557934690303 = true := by
  decide +kernel

private def Mark (D w s i v : ℕ) : Prop :=
  (i = D+1 → ¬w ∣ v+1) ∧
  (i < D+1 → w ∣ v+1 ∧ 3^(i+s) ∣ v+1 ∧ ¬3^(i+s+1) ∣ v+1)

private instance (D w s i v : ℕ) : Decidable (Mark D w s i v) := by
  unfold Mark
  infer_instance

private theorem unique_of_marks {D w s : ℕ} {v : Fin (D+2) → ℕ}
    (hm : ∀ i : Fin (D+2), Mark D w s i (v i)) : UniquePairs v := by
  have separate (i j k l : Fin (D+2)) (hik : i.val < k.val) (hkl : k.val ≤ l.val)
      (ht : i.val+j.val = k.val+l.val) (hv : v i+v j = v k+v l) : False := by
    have hj := j.isLt
    have hlj : l.val < j.val := by omega
    have hi := (hm i).2 (by omega)
    have hk := (hm k).2 (by omega)
    have hl := (hm l).2 (by omega)
    have he : (v i+1)+(v j+1) = (v k+1)+(v l+1) := by omega
    by_cases hlast : j.val = D+1
    · apply (hm j).1 hlast
      apply (Nat.dvd_add_right hi.1).mp
      rw [he]
      exact dvd_add hk.1 hl.1
    · have hj' := (hm j).2 (by omega)
      have liftPow (r : ℕ) (hr : i.val < r) :
          3^(i.val+s+1) ∣ (3:ℕ)^(r+s) := Nat.pow_dvd_pow 3 (by omega)
      apply hi.2.2
      apply (Nat.dvd_add_left ((liftPow j.val (by omega)).trans hj'.2.1)).mp
      rw [he]
      exact dvd_add ((liftPow k.val hik).trans hk.2.1) ((liftPow l.val (by omega)).trans hl.2.1)
  have ordered (i j k l : Fin (D+2)) (hij : i.val ≤ j.val) (hkl : k.val ≤ l.val)
      (ht : i.val+j.val = k.val+l.val) (hv : v i+v j = v k+v l) : i=k ∧ j=l := by
    rcases lt_trichotomy i.val k.val with h | h | h
    · exact (separate i j k l h hkl ht hv).elim
    · exact ⟨Fin.ext h, Fin.ext (by omega)⟩
    · exact (separate k l i j h hij ht.symm hv.symm).elim
  rintro ⟨i,j⟩ ⟨k,l⟩ ht hv
  change i.val + j.val = k.val + l.val at ht
  change v i + v j = v k + v l at hv
  rcases le_total i.val j.val with hij | hji <;> rcases le_total k.val l.val with hkl | hlk
  · obtain ⟨rfl,rfl⟩ := ordered i j k l hij hkl ht hv
    exact Or.inl rfl
  · obtain ⟨rfl,rfl⟩ := ordered i j l k hij hlk (by omega) (by omega)
    exact Or.inr rfl
  · obtain ⟨rfl,rfl⟩ := ordered j i k l hji hkl (by omega) (by omega)
    exact Or.inr rfl
  · obtain ⟨rfl,rfl⟩ := ordered j i l k hji hlk (by omega) (by omega)
    exact Or.inl rfl

set_option maxRecDepth 10000 in
set_option maxHeartbeats 2000000 in
private theorem marks16 : ∀ i : Fin (16+2), Mark 16 149311 0 i (x 9785245695 i) := by
  decide +kernel

set_option maxRecDepth 10000 in
set_option maxHeartbeats 2000000 in
private theorem marks64 : ∀ i : Fin (64+2),
    Mark 64 1540747984876453119 1 i (x 28421783759099645432693444557934690303 i) := by
  decide +kernel

/-- Claim L3743. -/
theorem claim : statement := by
  constructor
  · exact pair_of_scan (by decide) (by decide) (by decide) (by decide) scan16 (unique_of_marks marks16)
  · exact pair_of_scan (by decide) (by decide) (by decide) (by decide) scan64 (unique_of_marks marks64)

end Collatz.L3743
