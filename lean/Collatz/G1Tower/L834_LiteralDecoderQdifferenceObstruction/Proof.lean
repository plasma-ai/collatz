/-
Collatz/G1Tower/L834_LiteralDecoderQdifferenceObstruction/Proof.lean -- proof of
claim L834.

Wiki claim: wiki/theory/g1_tower/L834_literal_decoder_qdifference_obstruction (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Rescaling calculus: `laurentRescale q` preserves supports
  (`laurentRescale_support`) and products (`laurentRescale_mul`), so it is
  a ring homomorphism (`rescaleHom`); it restricts to power series
  (`laurentRescale_ofPS`), polynomials (`rescale_poly`) and rational
  functions (`rescale_rat`).
* Coefficient-gap lemma: a polynomial equation with a nonzero coefficient
  family has a coefficient recurrence whose leading term is `A(q^n) a_n`
  for a nonzero polynomial `A`, nonvanishing for large `n` because
  `n ↦ q^n` is injective (`pow_injective`, `eventually_eval_ne`); so a
  late zero block of the recurrence width forces the next coefficient to
  vanish (`gap_of_poly`). Rational coefficients are cleared to
  polynomials (`gap_of_rat`), and a late zero block propagates forever
  (`propagate`).
* The zero-event decoder: the coefficient of `X^k` in `Z_w` vanishes
  exactly at the one letters (`coeffZ_eq_zero_iff`); a long one-run
  started past the threshold and a later zero letter contradict the gap
  lemma (`not_hasQDiffEq_Z`).
* The odd-letter decoder: the letter identities (`z_add_three_b`,
  `z_add_b`) give `(X-1) Z_w = (3-X) B_w - 1` (`ZB_identity`), which,
  rescaled at each `q^j` (`ZB_shift`), turns an equation for `B_w` into
  one for `Z_w` (`not_hasQDiffEq_B`).
* Finite systems: the `K(X)`-span of `1, Y_1, ..., Y_d` is stable under
  `laurentRescale q`, so `F, F(qX), ..., F(q^(d+1) X)` are linearly
  dependent over `K(X)`, a prohibited scalar equation
  (`hasQDiffEq_of_component`).
* `claim` composes the two series and the two parts.
-/
import Collatz.G1Tower.L834_LiteralDecoderQdifferenceObstruction.Statement

open scoped RatFunc

namespace Collatz.L834

/-! ### Rescaling calculus -/

section Rescale

variable {K : Type*} [Field K]

theorem laurentRescale_coeff (q : K) (f : LaurentSeries K) (n : ℤ) :
    (laurentRescale q f).coeff n = q ^ n * f.coeff n := rfl

theorem laurentRescale_support {q : K} (hq : q ≠ 0) (f : LaurentSeries K) :
    (laurentRescale q f).support = f.support := by
  ext n
  simp only [HahnSeries.mem_support, laurentRescale_coeff]
  exact ⟨fun h => right_ne_zero_of_mul h, fun h => mul_ne_zero (zpow_ne_zero n hq) h⟩

theorem laurentRescale_mul {q : K} (hq : q ≠ 0) (f g : LaurentSeries K) :
    laurentRescale q (f * g) = laurentRescale q f * laurentRescale q g := by
  ext n
  rw [laurentRescale_coeff, HahnSeries.coeff_mul, HahnSeries.coeff_mul, Finset.mul_sum]
  refine Finset.sum_congr ?_ fun x hx => ?_
  · ext x
    simp only [Finset.mem_antidiagonal, laurentRescale_support hq]
  rw [Finset.mem_antidiagonal] at hx
  rw [laurentRescale_coeff, laurentRescale_coeff, ← hx.2.2, zpow_add₀ hq]
  ring

/-- `f(X) ↦ f(qX)` as a ring homomorphism of formal Laurent series. -/
noncomputable def rescaleHom {q : K} (hq : q ≠ 0) : LaurentSeries K →+* LaurentSeries K where
  toFun := laurentRescale q
  map_one' := by
    ext n
    rw [laurentRescale_coeff, HahnSeries.coeff_one]
    split_ifs with h
    · rw [h, zpow_zero, mul_one]
    · rw [mul_zero]
  map_mul' := laurentRescale_mul hq
  map_zero' := by
    ext n
    rw [laurentRescale_coeff, HahnSeries.coeff_zero, mul_zero]
  map_add' f g := by
    ext n
    simp only [laurentRescale_coeff, HahnSeries.coeff_add]
    ring

theorem rescaleHom_apply {q : K} (hq : q ≠ 0) (f : LaurentSeries K) :
    rescaleHom hq f = laurentRescale q f := rfl

theorem laurentRescale_ofPS (q : K) (f : PowerSeries K) :
    laurentRescale q (HahnSeries.ofPowerSeries ℤ K f) =
      HahnSeries.ofPowerSeries ℤ K (PowerSeries.rescale q f) := by
  ext n
  rw [laurentRescale_coeff]
  rcases lt_or_ge n 0 with hn | hn
  · rw [PowerSeries.coeff_coe, PowerSeries.coeff_coe, ite_eq_left hn, ite_eq_left hn, mul_zero]
  · lift n to ℕ using hn
    rw [HahnSeries.ofPowerSeries_apply_coeff, HahnSeries.ofPowerSeries_apply_coeff,
      PowerSeries.coeff_rescale, zpow_natCast]

theorem algebraMap_poly (p : Polynomial K) :
    algebraMap (RatFunc K) (LaurentSeries K) (algebraMap (Polynomial K) (RatFunc K) p) =
      HahnSeries.ofPowerSeries ℤ K (p : PowerSeries K) :=
  (RatFunc.coe_coe p).symm

theorem rescale_poly (q : K) (p : Polynomial K) :
    ∃ p' : Polynomial K, PowerSeries.rescale q (p : PowerSeries K) = (p' : PowerSeries K) := by
  induction p using Polynomial.induction_on' with
  | add p r hp hr =>
    obtain ⟨a, ha⟩ := hp
    obtain ⟨b, hb⟩ := hr
    exact ⟨a + b, by rw [Polynomial.coe_add, map_add, ha, hb, Polynomial.coe_add]⟩
  | monomial n a =>
    refine ⟨Polynomial.monomial n (q ^ n * a), ?_⟩
    ext k
    rw [PowerSeries.coeff_rescale, Polynomial.coeff_coe, Polynomial.coeff_coe,
      Polynomial.coeff_monomial, Polynomial.coeff_monomial]
    split_ifs with h
    · rw [h]
    · rw [mul_zero]

theorem rescale_rat {q : K} (hq : q ≠ 0) (c : RatFunc K) :
    ∃ c' : RatFunc K, laurentRescale q (algebraMap (RatFunc K) (LaurentSeries K) c) =
      algebraMap (RatFunc K) (LaurentSeries K) c' := by
  obtain ⟨a, ha⟩ := rescale_poly q c.num
  obtain ⟨b, hb⟩ := rescale_poly q c.denom
  refine ⟨algebraMap (Polynomial K) (RatFunc K) a / algebraMap (Polynomial K) (RatFunc K) b, ?_⟩
  conv_lhs => rw [← RatFunc.num_div_denom c]
  rw [← rescaleHom_apply hq, map_div₀, map_div₀, map_div₀, rescaleHom_apply, rescaleHom_apply,
    algebraMap_poly, algebraMap_poly, algebraMap_poly, algebraMap_poly,
    laurentRescale_ofPS, laurentRescale_ofPS, ha, hb]

end Rescale

/-! ### The coefficient-gap lemma -/

section Gap

variable {K : Type*} [Field K]

theorem pow_injective {q : K} (hq : q ≠ 0) (hqo : ∀ n : ℕ, 0 < n → q ^ n ≠ 1) :
    Function.Injective (fun n : ℕ => q ^ n) := by
  have key : ∀ a b : ℕ, a < b → q ^ a ≠ q ^ b := by
    intro a b hab heq
    apply hqo (b - a) (by omega)
    have hb : q ^ b = q ^ a * q ^ (b - a) := by rw [← pow_add]; congr 1; omega
    rw [hb] at heq
    exact (mul_left_cancel₀ (pow_ne_zero a hq) (by rw [mul_one]; exact heq.symm))
  intro a b hab
  by_contra hne
  rcases lt_or_gt_of_ne hne with h | h
  · exact key a b h hab
  · exact key b a h hab.symm

theorem eventually_eval_ne {q : K} (hq : q ≠ 0) (hqo : ∀ n : ℕ, 0 < n → q ^ n ≠ 1)
    {A : Polynomial K} (hA : A ≠ 0) : ∃ M : ℕ, ∀ n, M ≤ n → A.eval (q ^ n) ≠ 0 := by
  classical
  have hfin : {n : ℕ | A.eval (q ^ n) = 0}.Finite := by
    refine Set.Finite.subset
      (Set.Finite.preimage (pow_injective hq hqo).injOn A.roots.toFinset.finite_toSet) ?_
    intro n hn
    have hn' : A.eval (q ^ n) = 0 := hn
    simp [Polynomial.mem_roots hA, Polynomial.IsRoot, hn']
  obtain ⟨M, hM⟩ := hfin.bddAbove
  exact ⟨M + 1, fun n hn h => by have := hM h; omega⟩

/-- A nontrivial polynomial q-difference equation forces a bounded late gap. -/
theorem gap_of_poly {q : K} (hq : q ≠ 0) (hqo : ∀ n : ℕ, 0 < n → q ^ n ≠ 1) {r : ℕ}
    (p : Fin (r + 1) → Polynomial K) (hp : p ≠ 0) (ρ : Polynomial K) (G : PowerSeries K)
    (h : ∑ j : Fin (r + 1), (p j : PowerSeries K) * PowerSeries.rescale (q ^ (j : ℕ)) G =
      (ρ : PowerSeries K)) :
    ∃ N Dw : ℕ, ∀ n, N ≤ n → (∀ i < n, n ≤ i + Dw → PowerSeries.coeff i G = 0) →
      PowerSeries.coeff n G = 0 := by
  classical
  obtain ⟨j0, hj0⟩ := Function.ne_iff.mp hp
  have hex : ∃ h, ∃ j, (p j).coeff h ≠ 0 := by
    by_contra hcon
    simp only [not_exists, not_not] at hcon
    exact hj0 (Polynomial.ext fun h => by simpa using hcon h j0)
  have hmin : ∀ h < Nat.find hex, ∀ j, (p j).coeff h = 0 := by
    intro h hh j
    by_contra hc
    exact Nat.find_min hex hh ⟨j, hc⟩
  obtain ⟨j1, hj1⟩ := Nat.find_spec hex
  set m := Nat.find hex with hm
  set Dmax := ∑ j, (p j).natDegree with hDmax
  have hdeg : ∀ j h, Dmax < h → (p j).coeff h = 0 := fun j h hh =>
    Polynomial.coeff_eq_zero_of_natDegree_lt (lt_of_le_of_lt
      (Finset.single_le_sum (f := fun j => (p j).natDegree) (fun _ _ => Nat.zero_le _)
        (Finset.mem_univ j)) hh)
  set A : Polynomial K :=
    ∑ j : Fin (r + 1), Polynomial.C ((p j).coeff m) * Polynomial.X ^ (j : ℕ) with hA
  have hAcoeff : A.coeff (j1 : ℕ) = (p j1).coeff m := by
    rw [hA, Polynomial.finsetSum_coeff, Finset.sum_eq_single j1]
    · simp
    · intro b _ hb
      rw [Polynomial.coeff_C_mul_X_pow, ite_eq_right]
      exact fun h => hb (Fin.ext h.symm)
    · simp
  have hA0 : A ≠ 0 := fun h => hj1 (by rw [← hAcoeff, h, Polynomial.coeff_zero])
  have hAeval : ∀ n : ℕ,
      A.eval (q ^ n) = ∑ j : Fin (r + 1), (p j).coeff m * (q ^ (j : ℕ)) ^ n := by
    intro n
    rw [hA, Polynomial.eval_finsetSum]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [Polynomial.eval_mul, Polynomial.eval_C, Polynomial.eval_pow, Polynomial.eval_X,
      ← pow_mul, ← pow_mul, mul_comm n]
  obtain ⟨M, hM⟩ := eventually_eval_ne hq hqo hA0
  refine ⟨max M (ρ.natDegree + 1), Dmax - m, fun n hn hz => ?_⟩
  have hcoef := congrArg (PowerSeries.coeff (n + m)) h
  rw [Polynomial.coeff_coe, Polynomial.coeff_eq_zero_of_natDegree_lt (by omega), map_sum]
    at hcoef
  have hterm : ∀ j : Fin (r + 1), PowerSeries.coeff (n + m)
      ((p j : PowerSeries K) * PowerSeries.rescale (q ^ (j : ℕ)) G) =
        (p j).coeff m * (q ^ (j : ℕ)) ^ n * PowerSeries.coeff n G := by
    intro j
    rw [PowerSeries.coeff_mul, Finset.sum_eq_single (m, n)]
    · rw [Polynomial.coeff_coe, PowerSeries.coeff_rescale]
      ring
    · intro x hx hne
      rw [Finset.HasAntidiagonal.mem_antidiagonal] at hx
      rw [Polynomial.coeff_coe, PowerSeries.coeff_rescale]
      rcases lt_trichotomy x.1 m with h1 | h1 | h1
      · rw [hmin _ h1 j, zero_mul]
      · exact absurd (Prod.ext h1 (by simp only; omega)) hne
      · by_cases h2 : Dmax < x.1
        · rw [hdeg j _ h2, zero_mul]
        · rw [hz x.2 (by omega) (by omega), mul_zero, mul_zero]
    · intro hx
      exact absurd (Finset.HasAntidiagonal.mem_antidiagonal.mpr (Nat.add_comm m n)) hx
  rw [Finset.sum_congr rfl (fun j _ => hterm j), ← Finset.sum_mul] at hcoef
  have hne : A.eval (q ^ n) ≠ 0 := hM n (by omega)
  rw [hAeval n] at hne
  exact (mul_eq_zero.mp hcoef).resolve_left hne

/-- A late zero block of the recurrence width propagates forever. -/
theorem propagate (a : ℕ → K) (N Dw : ℕ)
    (hgap : ∀ n, N ≤ n → (∀ i < n, n ≤ i + Dw → a i = 0) → a n = 0)
    (s : ℕ) (hs : N ≤ s) (hblock : ∀ t < Dw, a (s + t) = 0) : ∀ n, s ≤ n → a n = 0 := by
  intro n
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    intro hn
    by_cases h : n < s + Dw
    · have := hblock (n - s) (by omega)
      rwa [Nat.add_sub_cancel' hn] at this
    · exact hgap n (by omega) fun i hi hi' => ih i hi (by omega)

/-- A nontrivial rational q-difference equation forces a bounded late gap. -/
theorem gap_of_rat {q : K} (hq : q ≠ 0) (hqo : ∀ n : ℕ, 0 < n → q ^ n ≠ 1) {r : ℕ}
    (P : Fin (r + 1) → RatFunc K) (hP : P ≠ 0) (R : RatFunc K) (G : PowerSeries K)
    (h : ∑ j : Fin (r + 1), algebraMap (RatFunc K) (LaurentSeries K) (P j) *
      HahnSeries.ofPowerSeries ℤ K (PowerSeries.rescale (q ^ (j : ℕ)) G) =
      algebraMap (RatFunc K) (LaurentSeries K) R) :
    ∃ N Dw : ℕ, ∀ n, N ≤ n → (∀ i < n, n ≤ i + Dw → PowerSeries.coeff i G = 0) →
      PowerSeries.coeff n G = 0 := by
  classical
  obtain ⟨den, hint⟩ := IsLocalization.exist_integer_multiples_of_finite
    (nonZeroDivisors (Polynomial K)) (fun o : Option (Fin (r + 1)) => o.elim R P)
  choose pp hpp using fun o => RingHom.mem_rangeS.mp (hint o)
  have hden0 : algebraMap (Polynomial K) (RatFunc K) (den : Polynomial K) ≠ 0 :=
    IsFractionRing.to_map_ne_zero_of_mem_nonZeroDivisors den.2
  have key : ∀ o, HahnSeries.ofPowerSeries ℤ K (pp o : PowerSeries K) =
      algebraMap (RatFunc K) (LaurentSeries K)
        (algebraMap (Polynomial K) (RatFunc K) (den : Polynomial K)) *
      algebraMap (RatFunc K) (LaurentSeries K) (o.elim R P) := by
    intro o
    rw [← algebraMap_poly, hpp o, Algebra.smul_def, map_mul]
  refine gap_of_poly hq hqo (fun j => pp (some j)) ?_ (pp none) G ?_
  · obtain ⟨j0, hj0⟩ := Function.ne_iff.mp hP
    intro h0
    have h1 := hpp (some j0)
    rw [show pp (some j0) = 0 from congrFun h0 j0, map_zero, Algebra.smul_def] at h1
    exact hj0 ((mul_eq_zero.mp h1.symm).resolve_left hden0)
  · apply HahnSeries.ofPowerSeries_injective (Γ := ℤ)
    rw [map_sum, key none]
    calc ∑ j : Fin (r + 1), HahnSeries.ofPowerSeries ℤ K
          ((pp (some j) : PowerSeries K) * PowerSeries.rescale (q ^ (j : ℕ)) G)
        = ∑ j : Fin (r + 1), algebraMap (RatFunc K) (LaurentSeries K)
            (algebraMap (Polynomial K) (RatFunc K) (den : Polynomial K)) *
          (algebraMap (RatFunc K) (LaurentSeries K) (P j) *
            HahnSeries.ofPowerSeries ℤ K (PowerSeries.rescale (q ^ (j : ℕ)) G)) := by
          refine Finset.sum_congr rfl fun j _ => ?_
          rw [map_mul, key (some j)]
          simp only [Option.elim_some]
          ring
      _ = _ := by rw [← Finset.mul_sum, h]; rfl

end Gap

/-! ### The zero-event decoder -/

theorem coeffZ_eq_zero_iff {K : Type*} [Field K] [CharZero K] (w : ℕ → Bool) (k : ℕ) :
    PowerSeries.coeff k (PowerSeries.map (algebraMap ℚ K) (seriesZ w)) = 0 ↔ w k = true := by
  rw [PowerSeries.coeff_map, seriesZ, PowerSeries.coeff_mk,
    map_eq_zero_iff _ (algebraMap ℚ K).injective]
  unfold letter
  cases w k <;> simp

theorem not_hasQDiffEq_Z (w : ℕ → Bool) (hinf : {k | w k = false}.Infinite)
    (hrun : ∀ L : ℕ, ∃ i : ℕ, ∀ t < L, w (i + t) = true) {K : Type*} [Field K] [CharZero K]
    {q : K} (hq : q ≠ 0) (hqo : ∀ n : ℕ, 0 < n → q ^ n ≠ 1) : ¬ HasQDiffEq q (seriesZ w) := by
  rintro ⟨r, P, R, hP, h⟩
  obtain ⟨N, Dw, hgap⟩ :=
    gap_of_rat hq hqo P hP R (PowerSeries.map (algebraMap ℚ K) (seriesZ w)) h
  obtain ⟨i, hi⟩ := hrun (N + Dw)
  have hall := propagate
    (fun n => PowerSeries.coeff n (PowerSeries.map (algebraMap ℚ K) (seriesZ w))) N Dw hgap
    (i + N) (by omega) (fun t ht => (coeffZ_eq_zero_iff w _).mpr (by
      have := hi (N + t) (by omega)
      rwa [← add_assoc] at this))
  obtain ⟨k, hk, hks⟩ := hinf.exists_gt (i + N)
  have h1 := (coeffZ_eq_zero_iff w k).mp (hall k hks.le)
  have h2 : w k = false := hk
  rw [h2] at h1
  exact Bool.false_ne_true h1

/-! ### The odd-letter decoder -/

theorem oddCount_zero (w : ℕ → Bool) : oddCount w 0 = 0 := by
  simp [oddCount]

theorem oddCount_succ (w : ℕ → Bool) (k : ℕ) :
    oddCount w (k + 1) = oddCount w k + if w k then 1 else 0 := by
  unfold oddCount
  rw [Finset.range_add_one, Finset.filter_insert]
  split_ifs with h
  · rw [Finset.card_insert_of_notMem (by simp)]
  · rfl

theorem z_add_three_b (w : ℕ → Bool) (k : ℕ) :
    (1 - letter w k) * (3 : ℚ) ^ (-(oddCount w k : ℤ)) +
      3 * (letter w k * (3 : ℚ) ^ (-(oddCount w k : ℤ) - 1)) =
      (3 : ℚ) ^ (-(oddCount w k : ℤ)) := by
  unfold letter
  cases w k
  · simp
  · simp only [ite_true]
    rw [zpow_sub_one₀ (by norm_num)]
    ring

theorem z_add_b (w : ℕ → Bool) (k : ℕ) :
    (1 - letter w k) * (3 : ℚ) ^ (-(oddCount w k : ℤ)) +
      letter w k * (3 : ℚ) ^ (-(oddCount w k : ℤ) - 1) =
      (3 : ℚ) ^ (-(oddCount w (k + 1) : ℤ)) := by
  rw [oddCount_succ]
  unfold letter
  cases w k
  · simp
  · simp only [ite_true]
    push_cast
    ring_nf

/-- `(X - 1) Z_w = (3 - X) B_w - 1`. -/
theorem ZB_identity (w : ℕ → Bool) :
    (PowerSeries.X - 1) * seriesZ w = (3 - PowerSeries.X) * seriesB w - 1 := by
  have h3 : (3 : PowerSeries ℚ) = PowerSeries.C 3 := (map_ofNat PowerSeries.C 3).symm
  rw [h3]
  ext n
  rw [sub_mul, one_mul, sub_mul, map_sub, map_sub, map_sub, PowerSeries.coeff_C_mul,
    PowerSeries.coeff_one]
  rcases n with _ | n
  · rw [PowerSeries.coeff_zero_X_mul, PowerSeries.coeff_zero_X_mul]
    have h := z_add_three_b w 0
    rw [oddCount_zero] at h
    simp only [seriesZ, seriesB, PowerSeries.coeff_mk, oddCount_zero]
    simp only [Nat.cast_zero, neg_zero, zpow_zero] at h ⊢
    simp only [ite_true]
    linear_combination (-1 : ℚ) * h
  · rw [PowerSeries.coeff_succ_X_mul, PowerSeries.coeff_succ_X_mul]
    have h1 := z_add_b w n
    have h2 := z_add_three_b w (n + 1)
    simp only [seriesZ, seriesB, PowerSeries.coeff_mk]
    simp only [Nat.add_one_ne_zero, ite_false]
    linear_combination h1 - h2

/-- The identity `(X - 1) Z_w = (3 - X) B_w - 1` read at `q^j X` over `K`. -/
theorem ZB_shift (w : ℕ → Bool) {K : Type*} [Field K] [CharZero K] (q : K) (j : ℕ) :
    algebraMap (RatFunc K) (LaurentSeries K) (algebraMap (Polynomial K) (RatFunc K)
        (Polynomial.C (q ^ j) * Polynomial.X - 1)) * qShift q j (seriesZ w) =
      algebraMap (RatFunc K) (LaurentSeries K) (algebraMap (Polynomial K) (RatFunc K)
        (Polynomial.C 3 - Polynomial.C (q ^ j) * Polynomial.X)) * qShift q j (seriesB w) - 1 := by
  have h := congrArg (fun f => PowerSeries.rescale (q ^ j) (PowerSeries.map (algebraMap ℚ K) f))
    (ZB_identity w)
  simp only [map_mul, map_sub, map_one, map_ofNat, PowerSeries.map_X, PowerSeries.rescale_X] at h
  rw [algebraMap_poly, algebraMap_poly, qShift, qShift, ← map_mul, ← map_mul,
    ← map_one (HahnSeries.ofPowerSeries ℤ K), ← map_sub]
  congr 1
  simp only [Polynomial.coe_sub, Polynomial.coe_mul, Polynomial.coe_C, Polynomial.coe_X,
    Polynomial.coe_one]
  rw [map_ofNat PowerSeries.C 3]
  exact h

theorem not_hasQDiffEq_B (w : ℕ → Bool) {K : Type*} [Field K] [CharZero K] {q : K}
    (hZ : ¬ HasQDiffEq q (seriesZ w)) : ¬ HasQDiffEq q (seriesB w) := by
  rintro ⟨r, P, R, hP, h⟩
  apply hZ
  have hinj := IsFractionRing.injective (Polynomial K) (RatFunc K)
  let u : Fin (r + 1) → RatFunc K := fun j => algebraMap (Polynomial K) (RatFunc K)
    (Polynomial.C (q ^ (j : ℕ)) * Polynomial.X - 1)
  let v : Fin (r + 1) → RatFunc K := fun j => algebraMap (Polynomial K) (RatFunc K)
    (Polynomial.C 3 - Polynomial.C (q ^ (j : ℕ)) * Polynomial.X)
  have hu : ∀ j, u j ≠ 0 := by
    intro j
    refine (map_ne_zero_iff _ hinj).mpr fun h0 => ?_
    have := congrArg (fun f => Polynomial.coeff f 0) h0
    simp at this
  have hv : ∀ j, v j ≠ 0 := by
    intro j
    refine (map_ne_zero_iff _ hinj).mpr fun h0 => ?_
    have := congrArg (fun f => Polynomial.coeff f 0) h0
    simp at this
  refine ⟨r, fun j => P j * u j / v j, R - ∑ j, P j / v j, ?_, ?_⟩
  · obtain ⟨j0, hj0⟩ := Function.ne_iff.mp hP
    exact Function.ne_iff.mpr ⟨j0, div_ne_zero (mul_ne_zero hj0 (hu j0)) (hv j0)⟩
  · rw [map_sub, ← h, map_sum, ← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun j _ => ?_
    have hid := ZB_shift w q j
    have hLv : algebraMap (RatFunc K) (LaurentSeries K) (v j) ≠ 0 :=
      (map_ne_zero _).mpr (hv j)
    simp only [map_div₀, map_mul]
    rw [div_mul_eq_mul_div, eq_sub_iff_add_eq, ← add_div, div_eq_iff hLv]
    linear_combination (algebraMap (RatFunc K) (LaurentSeries K) (P j)) * hid

/-! ### Finite systems -/

theorem hasQDiffEq_of_component {K : Type*} [Field K] [CharZero K] {q : K} (hq : q ≠ 0)
    (F : PowerSeries ℚ) (hF : IsQSystemComponent q F) : HasQDiffEq q F := by
  obtain ⟨d, Y, A, b, hY, i0, hi0⟩ := hF
  classical
  let vec : Option (Fin d) → LaurentSeries K := fun o =>
    match o with
    | none => 1
    | some k => Y k
  let V : Submodule (RatFunc K) (LaurentSeries K) := Submodule.span (RatFunc K) (Set.range vec)
  have hrat : ∀ f : RatFunc K, algebraMap (RatFunc K) (LaurentSeries K) f ∈ V := by
    intro f
    have : algebraMap (RatFunc K) (LaurentSeries K) f = f • (1 : LaurentSeries K) := by
      rw [Algebra.smul_def, mul_one]
    rw [this]
    exact Submodule.smul_mem _ _ (Submodule.subset_span ⟨none, rfl⟩)
  have hmul : ∀ (f : RatFunc K) x, x ∈ V → algebraMap (RatFunc K) (LaurentSeries K) f * x ∈ V := by
    intro f x hx
    rw [← Algebra.smul_def]
    exact Submodule.smul_mem _ _ hx
  have hstep : ∀ x, x ∈ V → laurentRescale q x ∈ V := by
    intro x hx
    induction hx using Submodule.span_induction with
    | mem y hy =>
      obtain ⟨o, rfl⟩ := hy
      cases o with
      | none =>
        show laurentRescale q 1 ∈ V
        rw [← rescaleHom_apply hq, map_one]
        exact Submodule.subset_span ⟨none, rfl⟩
      | some k =>
        show laurentRescale q (Y k) ∈ V
        rw [hY k]
        exact add_mem (sum_mem fun l _ => hmul _ _ (Submodule.subset_span ⟨some l, rfl⟩))
          (hrat _)
    | zero =>
      rw [← rescaleHom_apply hq, map_zero]
      exact zero_mem _
    | add x y _ _ hx hy =>
      rw [← rescaleHom_apply hq, map_add]
      exact add_mem hx hy
    | smul f x _ hx =>
      rw [Algebra.smul_def, ← rescaleHom_apply hq, map_mul, rescaleHom_apply, rescaleHom_apply]
      obtain ⟨g, hg⟩ := rescale_rat hq f
      rw [hg]
      exact hmul _ _ hx
  have hshift : ∀ k : ℕ, qShift q k F ∈ V := by
    intro k
    induction k with
    | zero =>
      have : qShift q 0 F = Y i0 := by
        rw [hi0, qShift, toLaurent, pow_zero, PowerSeries.rescale_one, RingHom.id_apply]
      rw [this]
      exact Submodule.subset_span ⟨some i0, rfl⟩
    | succ k ih =>
      have : qShift q (k + 1) F = laurentRescale q (qShift q k F) := by
        rw [qShift, qShift, laurentRescale_ofPS, PowerSeries.rescale_rescale, pow_succ]
      rw [this]
      exact hstep _ ih
  let wv : Fin (d + 2) → LaurentSeries K := fun a => qShift q a F
  have hnotli : ¬ LinearIndependent (RatFunc K) wv := by
    intro hli
    have h1 := finrank_span_eq_card hli
    have h2 : Submodule.span (RatFunc K) (Set.range wv) ≤ V :=
      Submodule.span_le.mpr (by rintro _ ⟨a, rfl⟩; exact hshift a)
    have : Module.Finite (RatFunc K) V := Module.Finite.span_of_finite _ (Set.finite_range _)
    have h3 := Submodule.finrank_mono h2
    have h4 : Module.finrank (RatFunc K) V ≤ d + 1 :=
      (finrank_range_le_card (R := RatFunc K) vec).trans (by simp)
    simp only [Fintype.card_fin] at h1
    omega
  rw [Fintype.not_linearIndependent_iff] at hnotli
  obtain ⟨g, hg, a1, ha1⟩ := hnotli
  refine ⟨d + 1, g, 0, Function.ne_iff.mpr ⟨a1, ha1⟩, ?_⟩
  rw [map_zero, ← hg]
  refine Finset.sum_congr rfl fun a _ => ?_
  rw [Algebra.smul_def]

/-! ### The claim -/

theorem claim : statement := by
  intro w hinf hrun K _ _ q hq hqo
  have hZ := not_hasQDiffEq_Z w hinf hrun hq hqo
  have hB := not_hasQDiffEq_B w hZ
  exact ⟨⟨hZ, hB⟩, fun h => hZ (hasQDiffEq_of_component hq _ h),
    fun h => hB (hasQDiffEq_of_component hq _ h)⟩

end Collatz.L834
