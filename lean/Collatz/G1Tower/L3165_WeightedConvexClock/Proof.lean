/-
Collatz/G1Tower/L3165_WeightedConvexClock/Proof.lean -- proof of claim L3165.

Wiki claim: wiki/theory/g1_tower/L3165_weighted_convex_clock (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Convexity combinatorics for integer clocks strictly convex on a prefix:
  the sums `sum_i W(pi i + i)` are least exactly on the antidiagonal
  (`hankel_min`, by a supporting line).
* Exact valuations of the entries at `rho`: `v2(3^S_j rho + E_j) = T_j`
  (from `Collatz.L3162.norm_rho_add_u`), so the entries of `F_W` at `rho`
  have valuation `W_(i+j)`; the ultrametric Leibniz expansion with a unique
  minimal permutation (`Collatz.L3162.norm_det_eq_of_unique_min`) gives
  `v2(F_W(rho)) = n W_(n-1)` (U1).
* Hasse bound: the Taylor shift `X -> rho + Y` followed by the substitution
  `Y -> 2^T_(2n-2) Z` leaves every entry with coefficients of norm at most
  `2^(-W_(i+j))`, a coefficient-wise ultrametric bound on the determinant
  (`BoundedBy`, `det_boundedBy`) then gives (U2).
* Degree and primitive precision: for `Z = W - T` strictly convex, every
  entry has coefficients of norm at most `2^(-Z_(i+j))` and the leading
  coefficient is the determinant of the `X` coefficients, with exact norms
  (`Polynomial.coeff_det_X_add_C_card`), so `F_W` has degree `n`; a primitive
  integer normalization has content of norm exactly `2^(-n Z_(n-1))`, giving
  `v2(P_W(rho)) = n T_(n-1)` (U4).
* Existence of convex clocks on a prefix: `W_j = R j^2` with `R` larger than
  every second difference of `T` on the prefix.
-/
import Collatz.G1Tower.L3165_WeightedConvexClock.Statement
import Collatz.G1Tower.L3162_ConvexTailNormalization.Proof

namespace Collatz.L3165

open Polynomial Collatz.L3162

/-! ### Convexity combinatorics -/

theorem sc_diff_lt {f : ℕ → ℤ} {m : ℕ} (hf : StrictConvexClock f m) {a b : ℕ} (h : a < b)
    (hb : b + 1 ≤ m) : f (a + 1) - f a < f (b + 1) - f b := by
  induction b, h using Nat.le_induction with
  | base => exact hf a (by omega)
  | succ b hab ih =>
    have h1 := ih (by omega)
    have h2 : f (b + 1) - f b < f (b + 1 + 1) - f (b + 1) := hf b (by omega)
    omega

theorem sc_tangent_right {f : ℕ → ℤ} {m : ℕ} (hf : StrictConvexClock f m) (c d : ℕ)
    (h : c + d ≤ m) : (d : ℤ) * (f (c + 1) - f c) ≤ f (c + d) - f c := by
  induction d with
  | zero => simp
  | succ d ih =>
    have h1 : f (c + 1) - f c ≤ f (c + d + 1) - f (c + d) := by
      rcases Nat.eq_zero_or_pos d with h0 | h0
      · subst h0; simp
      · exact (sc_diff_lt hf (show c < c + d by omega) (by omega)).le
    have h2 := ih (by omega)
    rw [← add_assoc]
    push_cast
    nlinarith

theorem sc_tangent_left {f : ℕ → ℤ} {m : ℕ} (hf : StrictConvexClock f m) (x d : ℕ) (hd : 0 < d)
    (h : x + d + 1 ≤ m) : f (x + d) - f x < (d : ℤ) * (f (x + d + 1) - f (x + d)) := by
  induction d generalizing x with
  | zero => omega
  | succ d ih =>
    rcases Nat.eq_zero_or_pos d with h0 | h0
    · subst h0
      simpa using sc_diff_lt hf (show x < x + 1 by omega) (by omega)
    · have h1 := ih (x + 1) h0 (by omega)
      have h2 := (sc_diff_lt hf (show x < x + d + 1 by omega) (by omega)).le
      have e : x + 1 + d = x + (d + 1) := by omega
      rw [e] at h1
      have e2 : x + (d + 1) + 1 = x + d + 1 + 1 := by omega
      rw [e2] at h1 ⊢
      have e3 : x + (d + 1) = x + d + 1 := by omega
      rw [e3] at h1 ⊢
      push_cast
      nlinarith

/-- Supporting line at `c` of a strictly convex clock, strict to the left of `c`. -/
theorem sc_tangent {f : ℕ → ℤ} {m : ℕ} (hf : StrictConvexClock f m) (x c : ℕ) (hx : x ≤ m)
    (hc : c + 1 ≤ m) :
    f c + ((x : ℤ) - c) * (f (c + 1) - f c) ≤ f x ∧
      (x < c → f c + ((x : ℤ) - c) * (f (c + 1) - f c) < f x) := by
  rcases Nat.lt_or_ge x c with h | h
  · refine ⟨?_, fun _ => ?_⟩ <;>
    · have := sc_tangent_left hf x (c - x) (by omega) (by omega)
      have e : x + (c - x) = c := by omega
      rw [e] at this
      have e2 : ((c - x : ℕ) : ℤ) = (c : ℤ) - x := by omega
      rw [e2] at this
      nlinarith
  · refine ⟨?_, fun h' => absurd h' (by omega)⟩
    obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le h
    have := sc_tangent_right hf c d hx
    push_cast
    nlinarith

/-- A Hankel-indexed sum of a strictly convex clock is least on the antidiagonal. -/
theorem hankel_min {f : ℕ → ℤ} {m : ℕ} (hf : StrictConvexClock f m) (n : ℕ) (hn : 2 ≤ n)
    (hm : 2 * n - 2 ≤ m) (σ : Equiv.Perm (Fin n)) :
    (n : ℤ) * f (n - 1) ≤ ∑ i : Fin n, f ((σ i : ℕ) + i) ∧
      (∑ i : Fin n, f ((σ i : ℕ) + i) = (n : ℤ) * f (n - 1) →
        ∀ i : Fin n, (σ i : ℕ) + i = n - 1) := by
  set c := n - 1 with hc
  have hcn : (c : ℤ) + 1 = n := by omega
  have hsumN : ∑ i : Fin n, (((σ i : ℕ) + i : ℕ) : ℤ) = (n : ℤ) * c := by
    have h1 : ∑ i : Fin n, ((σ i : Fin n) : ℕ) = ∑ i : Fin n, (i : ℕ) :=
      Equiv.sum_comp σ (fun i : Fin n => (i : ℕ))
    have h2 : (∑ i : Fin n, (i : ℕ)) * 2 = n * c := by
      rw [Fin.sum_univ_eq_sum_range (fun i => i) n]
      exact Finset.sum_range_id_mul_two n
    have h3 : ∑ i : Fin n, (((σ i : ℕ) + i : ℕ) : ℕ) = n * c := by
      rw [Finset.sum_add_distrib, h1]; omega
    exact_mod_cast h3
  have hxm : ∀ i : Fin n, (σ i : ℕ) + i ≤ m := fun i => by
    have := (σ i).2; have := i.2; omega
  have hphi : ∀ i : Fin n, 0 ≤ f ((σ i : ℕ) + i) - f c -
      ((((σ i : ℕ) + i : ℕ) : ℤ) - c) * (f (c + 1) - f c) := by
    intro i
    have := (sc_tangent hf ((σ i : ℕ) + i) c (hxm i) (by omega)).1
    linarith
  have hsum : ∑ i : Fin n, (f ((σ i : ℕ) + i) - f c -
      ((((σ i : ℕ) + i : ℕ) : ℤ) - c) * (f (c + 1) - f c)) =
      (∑ i : Fin n, f ((σ i : ℕ) + i)) - n * f c := by
    rw [Finset.sum_sub_distrib, Finset.sum_sub_distrib, ← Finset.sum_mul,
      Finset.sum_sub_distrib, hsumN]
    simp [Finset.sum_const]
  refine ⟨?_, fun heq => ?_⟩
  · have := Finset.sum_nonneg fun i (_ : i ∈ Finset.univ) => hphi i
    rw [hsum] at this
    linarith
  · have hz : ∑ i : Fin n, (f ((σ i : ℕ) + i) - f c -
        ((((σ i : ℕ) + i : ℕ) : ℤ) - c) * (f (c + 1) - f c)) = 0 := by
      rw [hsum, heq]; ring
    have hall := (Finset.sum_eq_zero_iff_of_nonneg fun i (_ : i ∈ Finset.univ) => hphi i).1 hz
    have hge : ∀ i : Fin n, c ≤ (σ i : ℕ) + i := by
      intro i
      by_contra hlt
      push Not at hlt
      have := (sc_tangent hf ((σ i : ℕ) + i) c (hxm i) (by omega)).2 hlt
      have := hall i (Finset.mem_univ i)
      linarith
    have hz2 : ∑ i : Fin n, ((((σ i : ℕ) + i : ℕ) : ℤ) - c) = 0 := by
      rw [Finset.sum_sub_distrib, hsumN]; simp
    have hall2 := (Finset.sum_eq_zero_iff_of_nonneg
      fun i (_ : i ∈ Finset.univ) => sub_nonneg.2 (by exact_mod_cast hge i)).1 hz2
    intro i
    have := hall2 i (Finset.mem_univ i)
    omega

/-! ### Coefficient-wise ultrametric bounds -/

/-- Every coefficient of `p` has norm at most `B`. -/
def BoundedBy (p : ℚ_[2][X]) (B : ℝ) : Prop := ∀ k, ‖p.coeff k‖ ≤ B

theorem boundedBy_add {p q : ℚ_[2][X]} {B : ℝ} (hp : BoundedBy p B) (hq : BoundedBy q B) :
    BoundedBy (p + q) B := fun k => by
  rw [coeff_add]
  exact (IsUltrametricDist.norm_add_le_max _ _).trans (max_le (hp k) (hq k))

theorem boundedBy_sum {ι : Type} (s : Finset ι) (p : ι → ℚ_[2][X]) {B : ℝ} (hB : 0 ≤ B)
    (h : ∀ i ∈ s, BoundedBy (p i) B) : BoundedBy (∑ i ∈ s, p i) B := fun k => by
  rw [finsetSum_coeff]
  exact IsUltrametricDist.norm_sum_le_of_forall_le_of_nonneg hB fun i hi => h i hi k

theorem boundedBy_mul {p q : ℚ_[2][X]} {B1 B2 : ℝ} (hB1 : 0 ≤ B1) (hB2 : 0 ≤ B2)
    (hp : BoundedBy p B1) (hq : BoundedBy q B2) : BoundedBy (p * q) (B1 * B2) := fun k => by
  rw [coeff_mul]
  apply IsUltrametricDist.norm_sum_le_of_forall_le_of_nonneg (mul_nonneg hB1 hB2)
  intro x _
  rw [norm_mul]
  exact mul_le_mul (hp _) (hq _) (norm_nonneg _) hB1

theorem boundedBy_prod {ι : Type} (s : Finset ι) (p : ι → ℚ_[2][X]) (B : ι → ℝ)
    (hB : ∀ i ∈ s, 0 ≤ B i) (h : ∀ i ∈ s, BoundedBy (p i) (B i)) :
    BoundedBy (∏ i ∈ s, p i) (∏ i ∈ s, B i) := by
  classical
  induction s using Finset.induction_on with
  | empty =>
    intro k
    rw [Finset.prod_empty, Finset.prod_empty, coeff_one]
    split_ifs <;> simp
  | insert x s hx ih =>
    rw [Finset.prod_insert hx, Finset.prod_insert hx]
    exact boundedBy_mul (hB x (Finset.mem_insert_self _ _))
      (Finset.prod_nonneg fun i hi => hB i (Finset.mem_insert_of_mem hi))
      (h x (Finset.mem_insert_self _ _))
      (ih (fun i hi => hB i (Finset.mem_insert_of_mem hi))
        (fun i hi => h i (Finset.mem_insert_of_mem hi)))

theorem boundedBy_sign_smul {n : ℕ} (σ : Equiv.Perm (Fin n)) {p : ℚ_[2][X]} {B : ℝ}
    (hp : BoundedBy p B) : BoundedBy (Equiv.Perm.sign σ • p) B := by
  rcases Int.units_eq_one_or (Equiv.Perm.sign σ) with h | h <;> simp [h]
  · exact hp
  · intro k; simpa using hp k

theorem boundedBy_lin (a b : ℚ_[2]) {r : ℝ} (ha : ‖a‖ ≤ r) (hb : ‖b‖ ≤ r) :
    BoundedBy (C b + C a * X) r := by
  intro k
  rw [coeff_add, coeff_C, coeff_C_mul_X]
  rcases k with _ | _ | k
  · simpa using hb
  · simpa using ha
  · have hr : 0 ≤ r := (norm_nonneg _).trans ha
    simpa using hr

/-- A determinant of polynomials with coefficient bounds `2^(-f(a+b))` for a clock `f` convex
on a prefix is bounded by `2^(-n f(n-1))`. -/
theorem det_boundedBy {n m : ℕ} {f : ℕ → ℤ} (hf : StrictConvexClock f m) (hn : 2 ≤ n)
    (hm : 2 * n - 2 ≤ m) (M : Matrix (Fin n) (Fin n) ℚ_[2][X])
    (hM : ∀ a b : Fin n, BoundedBy (M a b) ((2 : ℝ) ^ (-f ((a : ℕ) + b)))) :
    BoundedBy M.det ((2 : ℝ) ^ (-((n : ℤ) * f (n - 1)))) := by
  rw [Matrix.det_apply]
  apply boundedBy_sum _ _ (by positivity)
  intro σ _
  apply boundedBy_sign_smul
  have h1 := boundedBy_prod Finset.univ (fun i : Fin n => M (σ i) i)
    (fun i => (2 : ℝ) ^ (-f ((σ i : ℕ) + i))) (fun i _ => by positivity)
    (fun i _ => hM _ _)
  intro k
  refine (h1 k).trans ?_
  rw [prod_zpow_sum _ (by norm_num), Finset.sum_neg_distrib]
  apply zpow_le_zpow_right₀ (by norm_num)
  have := (hankel_min hf n hn hm σ).1
  omega

/-- Exact norm of a determinant of exact entries with a unique minimal antidiagonal. -/
theorem norm_det_antidiag {n m : ℕ} {f : ℕ → ℤ} (hf : StrictConvexClock f m) (hn : 2 ≤ n)
    (hm : 2 * n - 2 ≤ m) (M : Matrix (Fin n) (Fin n) ℚ_[2])
    (hM : ∀ a b : Fin n, ‖M a b‖ = (2 : ℝ) ^ (-f ((a : ℕ) + b))) :
    ‖M.det‖ = (2 : ℝ) ^ (-((n : ℤ) * f (n - 1))) := by
  have hrev : ∀ i : Fin n, ((Fin.revPerm i : Fin n) : ℕ) + i = n - 1 := fun i => by
    simp only [Fin.revPerm_apply, Fin.val_rev]; have := i.2; omega
  have hs0 : ∑ i : Fin n, f (((Fin.revPerm i : Fin n) : ℕ) + i) = (n : ℤ) * f (n - 1) := by
    rw [Finset.sum_congr rfl fun i _ => by rw [hrev i]]
    simp
  have key := norm_det_eq_of_unique_min (p := 2) M (fun a b => f ((a : ℕ) + b)) (Fin.revPerm)
    (fun a b => by simpa using (hM a b).le)
    (fun i => hM _ _)
    (fun σ hσ => by
      show ∑ i : Fin n, f (((Fin.revPerm i : Fin n) : ℕ) + i) < ∑ i : Fin n, f ((σ i : ℕ) + i)
      rw [hs0]
      obtain ⟨h1, h2⟩ := hankel_min hf n hn hm σ
      refine lt_of_le_of_ne h1 fun h => hσ ?_
      have := h2 h.symm
      ext i
      have h3 := this i
      simp only [Fin.revPerm_apply, Fin.val_rev]
      have := i.2
      omega)
  have key2 : ‖M.det‖ = (2 : ℝ) ^ (-∑ i : Fin n, f (((Fin.revPerm i : Fin n) : ℕ) + i)) := by
    simpa using key
  rw [key2, hs0]

/-! ### Exact norms of the entries -/

theorem norm_two_zpow (z : ℤ) : ‖(2 : ℚ_[2]) ^ z‖ = (2 : ℝ) ^ (-z) := by
  simpa using Padic.norm_p_zpow (p := 2) z

theorem norm_cast_two_zpow (z : ℤ) : ‖(((2 : ℚ) ^ z : ℚ) : ℚ_[2])‖ = (2 : ℝ) ^ (-z) := by
  rw [Rat.cast_zpow]
  simpa using norm_two_zpow z

theorem norm_cast_three_pow (k : ℕ) : ‖(((3 : ℚ) ^ k : ℚ) : ℚ_[2])‖ = 1 := by
  simpa using norm_three_pow_two k

theorem norm_cast_E_le (d g : ℕ → ℕ) (k : ℕ) : ‖(((E d g k : ℤ) : ℚ) : ℚ_[2])‖ ≤ 1 := by
  simpa using Padic.norm_int_le_one (p := 2) (E d g k)

theorem norm_chain (d g : ℕ → ℕ) (hg : ∀ j, 0 < g j) (k : ℕ) :
    ‖(((3 : ℚ) ^ S d k : ℚ) : ℚ_[2]) * rho d g + (((E d g k : ℤ) : ℚ) : ℚ_[2])‖ =
      (2 : ℝ) ^ (-(T d g k : ℤ)) := by
  have h := norm_rho_add_u d g hg k
  have e : (((3 : ℚ) ^ S d k : ℚ) : ℚ_[2]) * rho d g + (((E d g k : ℤ) : ℚ) : ℚ_[2]) =
      (((3 : ℚ) ^ S d k : ℚ) : ℚ_[2]) * (rho d g + ((u d g k : ℚ) : ℚ_[2])) := by
    have h3 : (((3 : ℚ) ^ S d k : ℚ) : ℚ_[2]) * ((u d g k : ℚ) : ℚ_[2]) =
        (((E d g k : ℤ) : ℚ) : ℚ_[2]) := by
      rw [← Rat.cast_mul]
      congr 1
      unfold u
      field_simp
    rw [mul_add, h3]
  rw [e, norm_mul, norm_cast_three_pow, one_mul, h]

/-! ### The weighted matrix -/

/-- The matrix of `X` coefficients of `clockMatrix`. -/
noncomputable def clockA (d g : ℕ → ℕ) (W : ℕ → ℤ) (n : ℕ) : Matrix (Fin n) (Fin n) ℚ :=
  Matrix.of fun i j : Fin n =>
    (2 : ℚ) ^ (W ((i : ℕ) + (j : ℕ)) - (T d g ((i : ℕ) + (j : ℕ)) : ℤ)) *
      (3 : ℚ) ^ S d ((i : ℕ) + (j : ℕ))

/-- The matrix of constant coefficients of `clockMatrix`. -/
noncomputable def clockB (d g : ℕ → ℕ) (W : ℕ → ℤ) (n : ℕ) : Matrix (Fin n) (Fin n) ℚ :=
  Matrix.of fun i j : Fin n =>
    (2 : ℚ) ^ (W ((i : ℕ) + (j : ℕ)) - (T d g ((i : ℕ) + (j : ℕ)) : ℤ)) *
      ((E d g ((i : ℕ) + (j : ℕ)) : ℤ) : ℚ)

theorem clockMatrix_eq (d g : ℕ → ℕ) (W : ℕ → ℤ) (n : ℕ) :
    clockMatrix d g W n = (X : ℚ[X]) • (clockA d g W n).map C + (clockB d g W n).map C := by
  refine Matrix.ext fun i j => ?_
  simp only [clockMatrix, chainL, clockA, clockB, Matrix.of_apply, Matrix.add_apply,
    Matrix.smul_apply, Matrix.map_apply, smul_eq_mul, C_mul]
  ring

theorem aeval_clockDet (d g : ℕ → ℕ) (W : ℕ → ℤ) (n : ℕ) (x : ℚ_[2]) :
    aeval x (clockDet d g W n) =
      (Matrix.of fun i j : Fin n =>
        (((2 : ℚ) ^ (W ((i : ℕ) + (j : ℕ)) - (T d g ((i : ℕ) + (j : ℕ)) : ℤ)) : ℚ) : ℚ_[2]) *
          ((((3 : ℚ) ^ S d ((i : ℕ) + (j : ℕ)) : ℚ) : ℚ_[2]) * x +
            (((E d g ((i : ℕ) + (j : ℕ)) : ℤ) : ℚ) : ℚ_[2]))).det := by
  unfold clockDet
  rw [AlgHom.map_det]
  congr 1
  ext i j
  simp [clockMatrix, chainL]

/-- `F_W(rho) ≠ 0` and `v2(F_W(rho)) = n W_(n-1)`, in norm form (U1). -/
theorem norm_aeval_clockDet (d g : ℕ → ℕ) (hg : ∀ j, 0 < g j) (n : ℕ) (hn : 2 ≤ n)
    (W : ℕ → ℤ) (hW : StrictConvexClock W (2 * n - 2)) :
    ‖aeval (rho d g) (clockDet d g W n)‖ = (2 : ℝ) ^ (-((n : ℤ) * W (n - 1))) := by
  rw [aeval_clockDet]
  apply norm_det_antidiag hW hn le_rfl
  intro a b
  simp only [Matrix.of_apply]
  rw [norm_mul, norm_cast_two_zpow, norm_chain d g hg, ← zpow_add₀ (by norm_num)]
  congr 1
  ring

/-! ### The Hasse bound (U2) -/

/-- Taylor shift `X -> x + Y` followed by `Y -> τ Z`, on the image in `ℚ_[2][X]`. -/
noncomputable def theta (x τ : ℚ_[2]) : ℚ[X] →+* ℚ_[2][X] :=
  (compRingHom (C τ * X)).comp ((compRingHom (X + C x)).comp (mapRingHom (algebraMap ℚ ℚ_[2])))

theorem theta_coeff (x τ : ℚ_[2]) (F : ℚ[X]) (ell : ℕ) :
    (theta x τ F).coeff ell = hasseCoeff F x ell * τ ^ ell := by
  simp [theta, hasseCoeff, taylor_apply]

theorem theta_entry (d g : ℕ → ℕ) (W : ℕ → ℤ) (x τ : ℚ_[2]) (k : ℕ) :
    theta x τ (C ((2 : ℚ) ^ (W k - (T d g k : ℤ))) * chainL d g k) =
      C ((((2 : ℚ) ^ (W k - (T d g k : ℤ)) : ℚ) : ℚ_[2]) *
          ((((3 : ℚ) ^ S d k : ℚ) : ℚ_[2]) * x + (((E d g k : ℤ) : ℚ) : ℚ_[2]))) +
        C ((((2 : ℚ) ^ (W k - (T d g k : ℤ)) : ℚ) : ℚ_[2]) *
          (((3 : ℚ) ^ S d k : ℚ) : ℚ_[2]) * τ) * X := by
  simp only [theta, chainL, RingHom.comp_apply, map_mul, map_add, coe_mapRingHom,
    coe_compRingHom_apply, map_C, X_comp, C_comp, eq_ratCast, map_X, Polynomial.map_X]
  ring

theorem hasse_norm_bound (d g : ℕ → ℕ) (hg : ∀ j, 0 < g j) (n : ℕ) (hn : 2 ≤ n)
    (W : ℕ → ℤ) (hW : StrictConvexClock W (2 * n - 2)) (ell : ℕ) :
    ‖hasseCoeff (clockDet d g W n) (rho d g) ell‖ * (2 : ℝ) ^ (-((ell : ℤ) * T d g (2 * n - 2))) ≤
      (2 : ℝ) ^ (-((n : ℤ) * W (n - 1))) := by
  set τ : ℚ_[2] := (2 : ℚ_[2]) ^ (T d g (2 * n - 2)) with hτ
  have hτn : ‖τ‖ = (2 : ℝ) ^ (-(T d g (2 * n - 2) : ℤ)) := by
    exact norm_two_pow_two _
  have hdet : theta (rho d g) τ (clockDet d g W n) =
      (Matrix.of fun i j : Fin n =>
        theta (rho d g) τ (C ((2 : ℚ) ^ (W ((i : ℕ) + (j : ℕ)) - (T d g ((i : ℕ) + (j : ℕ)) : ℤ))) *
          chainL d g ((i : ℕ) + (j : ℕ)))).det := by
    unfold clockDet
    rw [RingHom.map_det]
    congr 1
  have hb := det_boundedBy hW hn le_rfl
    (Matrix.of fun i j : Fin n =>
        theta (rho d g) τ (C ((2 : ℚ) ^ (W ((i : ℕ) + (j : ℕ)) - (T d g ((i : ℕ) + (j : ℕ)) : ℤ))) *
          chainL d g ((i : ℕ) + (j : ℕ))))
    (by
      intro a b
      simp only [Matrix.of_apply]
      rw [theta_entry]
      have hk : (a : ℕ) + b ≤ 2 * n - 2 := by have := a.2; have := b.2; omega
      have hT : (T d g ((a : ℕ) + b) : ℤ) ≤ T d g (2 * n - 2) := by
        exact_mod_cast (T_strictMono d g hg).monotone hk
      apply boundedBy_lin
      · rw [norm_mul, norm_mul, norm_cast_two_zpow, norm_cast_three_pow, hτn, mul_one,
          ← zpow_add₀ (by norm_num)]
        apply zpow_le_zpow_right₀ (by norm_num)
        omega
      · rw [norm_mul, norm_cast_two_zpow, norm_chain d g hg, ← zpow_add₀ (by norm_num)]
        apply le_of_eq
        congr 1
        ring)
  rw [← hdet] at hb
  have := hb ell
  rw [theta_coeff, norm_mul, norm_pow, hτn, ← zpow_natCast, ← zpow_mul] at this
  rw [show -((ell : ℤ) * T d g (2 * n - 2)) = -(T d g (2 * n - 2) : ℤ) * ell by ring]
  exact this

/-! ### Degree and coefficient valuations when `W - T` is convex (U4) -/

theorem val_ge_of_norm_le (x : ℚ_[2]) (e : ℤ) (h : ‖x‖ ≤ (2 : ℝ) ^ (-e)) :
    x = 0 ∨ e ≤ x.valuation := by
  by_cases hx : x = 0
  · exact Or.inl hx
  · refine Or.inr ?_
    rw [Padic.norm_eq_zpow_neg_valuation hx] at h
    have := (zpow_le_zpow_iff_right₀ (show (1 : ℝ) < 2 by norm_num)).1 h
    omega

theorem clockDet_coeff_n (d g : ℕ → ℕ) (W : ℕ → ℤ) (n : ℕ) :
    (clockDet d g W n).natDegree ≤ n ∧ (clockDet d g W n).coeff n = (clockA d g W n).det := by
  unfold clockDet
  rw [clockMatrix_eq]
  constructor
  · simpa using natDegree_det_X_add_C_le (clockA d g W n) (clockB d g W n)
  · simpa using coeff_det_X_add_C_card (clockA d g W n) (clockB d g W n)

theorem norm_clockA (d g : ℕ → ℕ) (W : ℕ → ℤ) (n : ℕ) (a b : Fin n) :
    ‖(((clockA d g W n a b : ℚ)) : ℚ_[2])‖ =
      (2 : ℝ) ^ (-(W ((a : ℕ) + b) - (T d g ((a : ℕ) + b) : ℤ))) := by
  simp only [clockA, Matrix.of_apply]
  rw [Rat.cast_mul, norm_mul, norm_cast_two_zpow, norm_cast_three_pow, mul_one]

theorem norm_clockB_le (d g : ℕ → ℕ) (W : ℕ → ℤ) (n : ℕ) (a b : Fin n) :
    ‖(((clockB d g W n a b : ℚ)) : ℚ_[2])‖ ≤
      (2 : ℝ) ^ (-(W ((a : ℕ) + b) - (T d g ((a : ℕ) + b) : ℤ))) := by
  simp only [clockB, Matrix.of_apply]
  rw [Rat.cast_mul, norm_mul, norm_cast_two_zpow]
  calc _ ≤ (2 : ℝ) ^ (-(W ((a : ℕ) + b) - (T d g ((a : ℕ) + b) : ℤ))) * 1 :=
        mul_le_mul_of_nonneg_left (norm_cast_E_le d g _) (by positivity)
    _ = _ := mul_one _

theorem norm_leading (d g : ℕ → ℕ) (n : ℕ) (hn : 2 ≤ n) (W : ℕ → ℤ)
    (hZ : StrictConvexClock (fun j => W j - (T d g j : ℤ)) (2 * n - 2)) :
    ‖(((clockDet d g W n).coeff n : ℚ) : ℚ_[2])‖ =
      (2 : ℝ) ^ (-((n : ℤ) * (W (n - 1) - (T d g (n - 1) : ℤ)))) := by
  rw [(clockDet_coeff_n d g W n).2]
  have hc : (((clockA d g W n).det : ℚ) : ℚ_[2]) =
      ((clockA d g W n).map (fun q : ℚ => (q : ℚ_[2]))).det := by
    have := RingHom.map_det (Rat.castHom ℚ_[2]) (clockA d g W n)
    simp only [eq_ratCast] at this
    rw [this]
    congr 1
  rw [hc]
  exact norm_det_antidiag hZ hn le_rfl _ (fun a b => by
    simpa using norm_clockA d g W n a b)

theorem coeff_boundedBy (d g : ℕ → ℕ) (n : ℕ) (hn : 2 ≤ n) (W : ℕ → ℤ)
    (hZ : StrictConvexClock (fun j => W j - (T d g j : ℤ)) (2 * n - 2)) (k : ℕ) :
    ‖(((clockDet d g W n).coeff k : ℚ) : ℚ_[2])‖ ≤
      (2 : ℝ) ^ (-((n : ℤ) * (W (n - 1) - (T d g (n - 1) : ℤ)))) := by
  have hdet : (clockDet d g W n).map (algebraMap ℚ ℚ_[2]) =
      (Matrix.of fun i j : Fin n =>
        (C (((clockB d g W n i j : ℚ)) : ℚ_[2]) +
          C (((clockA d g W n i j : ℚ)) : ℚ_[2]) * X : ℚ_[2][X])).det := by
    have h1 : (clockDet d g W n).map (algebraMap ℚ ℚ_[2]) =
        (mapRingHom (algebraMap ℚ ℚ_[2])) (clockDet d g W n) := rfl
    rw [h1]
    unfold clockDet
    rw [RingHom.map_det]
    congr 1
    refine Matrix.ext fun i j => ?_
    have := congrFun (congrFun (clockMatrix_eq d g W n) i) j
    simp only [Matrix.add_apply, Matrix.smul_apply, Matrix.map_apply, smul_eq_mul] at this
    rw [RingHom.mapMatrix_apply, Matrix.map_apply, this]
    simp only [coe_mapRingHom, Polynomial.map_add, Polynomial.map_mul, Polynomial.map_C,
      Polynomial.map_X, Matrix.of_apply, eq_ratCast]
    ring
  have hb := det_boundedBy hZ hn le_rfl
    (Matrix.of fun i j : Fin n =>
        (C (((clockB d g W n i j : ℚ)) : ℚ_[2]) +
          C (((clockA d g W n i j : ℚ)) : ℚ_[2]) * X : ℚ_[2][X]))
    (fun a b => by
      simp only [Matrix.of_apply]
      exact boundedBy_lin _ _ (by rw [norm_clockA]) (norm_clockB_le d g W n a b))
  rw [← hdet] at hb
  simpa using hb k

/-! ### Primitive normalization -/

theorem exists_primNorm (F : ℚ[X]) (hF : F ≠ 0) : ∃ P : ℤ[X], IsPrimitiveNormalization F P := by
  obtain ⟨b, hb⟩ := IsLocalization.integerNormalization_spec (nonZeroDivisors ℤ) F
  set Q := IsLocalization.integerNormalization (nonZeroDivisors ℤ) F with hQdef
  have hb0 : ((b : ℤ) : ℚ) ≠ 0 := by
    have := nonZeroDivisors.ne_zero hb.1
    exact_mod_cast this
  have hQ : Q.map (Int.castRingHom ℚ) = C ((b : ℤ) : ℚ) * F := by
    have := hb.2
    rw [algebraMap_int_eq] at this
    rw [this, zsmul_eq_mul, ← C_eq_intCast]
  have hQ0 : Q ≠ 0 := by
    intro h
    rw [h, Polynomial.map_zero] at hQ
    have : C ((b : ℤ) : ℚ) * F ≠ 0 := mul_ne_zero (by simpa using hb0) hF
    exact this hQ.symm
  have hcont : Q.content ≠ 0 := by
    rwa [Ne, Polynomial.content_eq_zero_iff]
  have e := congrArg (Polynomial.map (Int.castRingHom ℚ)) (eq_C_content_mul_primPart Q)
  rw [hQ, Polynomial.map_mul, Polynomial.map_C] at e
  refine ⟨Q.primPart, Polynomial.isPrimitive_primPart Q, (Q.content : ℚ) / (b : ℤ), ?_, ?_⟩
  · exact div_ne_zero (by exact_mod_cast hcont) hb0
  · have h2 : F = C (((b : ℤ) : ℚ))⁻¹ * (C ((Int.castRingHom ℚ) Q.content) *
        Q.primPart.map (Int.castRingHom ℚ)) := by
      rw [← e, ← mul_assoc, ← C_mul, inv_mul_cancel₀ hb0, C_1, one_mul]
    rw [h2, ← mul_assoc, ← C_mul]
    simp [div_eq_inv_mul]

theorem primNorm_value (d g : ℕ → ℕ) (hg : ∀ j, 0 < g j) (n : ℕ) (hn : 2 ≤ n) (W : ℕ → ℤ)
    (hW : StrictConvexClock W (2 * n - 2))
    (hZ : StrictConvexClock (fun j => W j - (T d g j : ℤ)) (2 * n - 2))
    (P : ℤ[X]) (hP : IsPrimitiveNormalization (clockDet d g W n) P) :
    aeval (rho d g) P ≠ 0 ∧ (aeval (rho d g) P).valuation = (n : ℤ) * T d g (n - 1) := by
  obtain ⟨hprim, c, hc0, hFc⟩ := hP
  have hcoef : ∀ k, (((clockDet d g W n).coeff k : ℚ) : ℚ_[2]) =
      (c : ℚ_[2]) * ((P.coeff k : ℤ) : ℚ_[2]) := by
    intro k
    rw [hFc, coeff_C_mul, coeff_map]
    simp
  -- the content `c` has norm `2^(-n Z_(n-1))`
  obtain ⟨k0, hk0⟩ : ∃ k, ¬ (2 : ℤ) ∣ P.coeff k := by
    by_contra hall
    push Not at hall
    have : (C (2 : ℤ)) ∣ P := (Polynomial.C_dvd_iff_dvd_coeff _ _).2 hall
    have := hprim 2 this
    exact absurd (Int.isUnit_iff.1 this) (by omega)
  have hkn : ‖(((P.coeff k0 : ℤ)) : ℚ_[2])‖ = 1 := by
    have := norm_int_eq_one_of_not_dvd (p := 2) (P.coeff k0) (by exact_mod_cast hk0)
    exact this
  have h1 : ‖(c : ℚ_[2])‖ ≤ (2 : ℝ) ^ (-((n : ℤ) * (W (n - 1) - (T d g (n - 1) : ℤ)))) := by
    have := coeff_boundedBy d g n hn W hZ k0
    rwa [hcoef, norm_mul, hkn, mul_one] at this
  have h2 : (2 : ℝ) ^ (-((n : ℤ) * (W (n - 1) - (T d g (n - 1) : ℤ)))) ≤ ‖(c : ℚ_[2])‖ := by
    rw [← norm_leading d g n hn W hZ, hcoef, norm_mul]
    calc ‖(c : ℚ_[2])‖ * ‖((P.coeff n : ℤ) : ℚ_[2])‖ ≤ ‖(c : ℚ_[2])‖ * 1 :=
          mul_le_mul_of_nonneg_left (by simpa using Padic.norm_int_le_one (p := 2) (P.coeff n))
            (norm_nonneg _)
      _ = _ := mul_one _
  have hcn : ‖(c : ℚ_[2])‖ = (2 : ℝ) ^ (-((n : ℤ) * (W (n - 1) - (T d g (n - 1) : ℤ)))) :=
    le_antisymm h1 h2
  -- evaluation at `rho`
  have hev : aeval (rho d g) (clockDet d g W n) = (c : ℚ_[2]) * aeval (rho d g) P := by
    rw [hFc, map_mul, aeval_C, ← algebraMap_int_eq, aeval_map_algebraMap]
    simp
  have hnorm := norm_aeval_clockDet d g hg n hn W hW
  rw [hev, norm_mul, hcn] at hnorm
  have hpos : (0 : ℝ) < (2 : ℝ) ^ (-((n : ℤ) * (W (n - 1) - (T d g (n - 1) : ℤ)))) := by positivity
  have hP' : ‖aeval (rho d g) P‖ = (2 : ℝ) ^ (-((n : ℤ) * T d g (n - 1))) := by
    have e : (2 : ℝ) ^ (-((n : ℤ) * W (n - 1))) =
        (2 : ℝ) ^ (-((n : ℤ) * (W (n - 1) - (T d g (n - 1) : ℤ)))) *
          (2 : ℝ) ^ (-((n : ℤ) * T d g (n - 1))) := by
      rw [← zpow_add₀ (by norm_num)]; congr 1; ring
    rw [e] at hnorm
    exact mul_left_cancel₀ hpos.ne' hnorm
  exact val_of_norm _ _ hP'

/-! ### Convex clocks on a finite prefix -/

theorem exists_convex_clock (d g : ℕ → ℕ) (m : ℕ) :
    ∃ W : ℕ → ℤ, StrictConvexClock W m ∧
      StrictConvexClock (fun j => W j - (T d g j : ℤ)) m := by
  set R : ℕ := (∑ l ∈ Finset.range (m + 1), (g (l + 1) + d (l + 2))) + 1 with hR
  have hRpos : 0 < (R : ℤ) := by positivity
  refine ⟨fun j => (R : ℤ) * (j : ℤ) ^ 2, fun l _ => ?_, fun l hl => ?_⟩
  · push_cast
    nlinarith
  · have hle : g (l + 1) + d (l + 2) ≤ ∑ l ∈ Finset.range (m + 1), (g (l + 1) + d (l + 2)) :=
      Finset.single_le_sum (f := fun l => g (l + 1) + d (l + 2)) (fun _ _ => Nat.zero_le _)
        (Finset.mem_range.2 (by omega))
    have h1 : ((g (l + 1) + d (l + 2) : ℕ) : ℤ) + 1 ≤ R := by
      have : g (l + 1) + d (l + 2) + 1 ≤ R := by omega
      exact_mod_cast this
    have hT1 : (T d g (l + 1) : ℤ) = T d g l + g l + d (l + 1) := by rw [T_succ]; push_cast; ring
    have hT2 : (T d g (l + 2) : ℤ) = T d g (l + 1) + g (l + 1) + d (l + 2) := by
      rw [T_succ]; push_cast; ring
    have hg0 : (0 : ℤ) ≤ g l := Int.natCast_nonneg _
    have hd0 : (0 : ℤ) ≤ d (l + 1) := Int.natCast_nonneg _
    push_cast at h1 ⊢
    nlinarith

/-! ### The claim -/

theorem claim : statement := by
  intro d g hd hg
  refine ⟨fun n hn W hW => ?_, fun m => exists_convex_clock d g m⟩
  obtain ⟨hne, hv⟩ := val_of_norm _ _ (norm_aeval_clockDet d g hg n hn W hW)
  refine ⟨hne, hv, fun ell => ?_, fun hZ => ?_⟩
  · have hb := hasse_norm_bound d g hg n hn W hW ell
    have hpos : (0 : ℝ) < (2 : ℝ) ^ (-((ell : ℤ) * T d g (2 * n - 2))) := by positivity
    have h1 := (le_div_iff₀ hpos).2 hb
    rw [← zpow_sub₀ (by norm_num)] at h1
    exact val_ge_of_norm_le _ _ (by
      convert h1 using 2
      ring)
  · obtain ⟨hne1, hv1⟩ := val_of_norm _ _ (norm_leading d g n hn W hZ)
    have hcne : (clockDet d g W n).coeff n ≠ 0 := fun h => hne1 (by rw [h]; simp)
    refine ⟨le_antisymm (clockDet_coeff_n d g W n).1 (le_natDegree_of_ne_zero hcne), hcne, hv1,
      fun k => val_ge_of_norm_le _ _ (coeff_boundedBy d g n hn W hZ k),
      exists_primNorm _ (fun h => hcne (by rw [h]; simp)), fun P hP => ?_⟩
    exact primNorm_value d g hg n hn W hW hZ P hP

end Collatz.L3165
