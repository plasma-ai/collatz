/-
Collatz/G1Tower/L749_RelativeSlabSubspaces/Proof.lean -- proof of claim L749.

Wiki claim: wiki/theory/g1_tower/L749_relative_slab_subspaces (see Statement.lean
for the statement transcription; the card's _proof.md page carries the prose
proof this module renders).

Proof route:

* The weighted norm: `N` is subadditive, `N(cT) = |c| N(T)`, `N(zT) = N(T)/2`
  (`normN_add_le`, `normN_C_mul`, `normN_X_mul`); the weighted reverse
  triangle inequality gives `N(f^h S) >= A^h N(S)` for `f = Dz - x + 1`,
  `A = D/2 - x + 1` (`normN_f_mul`, `normN_fpow_mul`), and `|S(q)| <= N(S)`
  for `0 <= q <= 1/2` (`abs_eval_le_normN`).
* The relative bound: `G(q) = 1` and `A > x = 2^a`, `ah >= 2M+2`, so every
  nonzero `Q = G S` has `|Q(q)|/N(Q) <= A^(-h) < 4^(-M)/4` (`relative_core`);
  `(2q)^K/(1-2q) > 4^(-M)/4` for `K <= M` gives the failure
  (`not_escapes_of_ratio`). `G` is coprime to `z` and to `Dz - x`, so it
  survives both cancellations (`gpoly_dvd_of_dvd`); a nonzero contact pair has
  `Q != 0` (`snd_ne_zero`); `relativeParts` assembles these.
* The integer box count: some coordinate projection of size at most `dim W` is
  injective on `W` (`exists_coord_injective`, via a linearly independent
  subfamily of the coordinate functionals), so the fibers of the box
  `{0..J}^V` under the contact matrix have at most `(J+1)^s` points and
  `(J+1)^V <= (2VBJ+1)^r (J+1)^s` (`box_count`).
* The constructed pairs: `S -> ((G S H_M)_(<=L), G S)` is an injective linear
  map (`pairMap`, `pairMap_injective`); the contact matrix `Amat` has entries
  bounded by `B` (`coeff_fpow_mul_le`, `abs_coeff_GXH_le`), its kernel rows
  are the contact equations (`coeff_GSH`, `coeff_GXH_cast`), and the images
  of the short integer kernel vectors are integer contact pairs with `G | Q`
  and height at most `VJB`. The floor defining `E` gives
  `(2VB+1)^r < (J+1)^(E+1)` (`E_spec`), whence `s >= V - r - E`
  (`dim_of_count`); `spanning_exists` assembles the spanning family.
* The scales: `2^(a+2) < 3^d < 2^(a+3)`, `d <= a <= 2d` and `d <= M`
  (`scale_core`) give the hypotheses (`scale_hyp`), `h d <= 6M`
  (`scale_h`), `2VB+1 <= 3^(15M)` (`scale_VB`), `E <= 120 M/d`
  (`scale_E`), hence `|max(0,V-r-E) - (2L+2-M)| <= 126 M/d` (`scale_dim`)
  and `VJB <= D^(M/4) exp(30 M)` (`scale_VJB`).
* The normalization: `W_j = c_(L+1-j) Q_j` is integral, scaling by
  `c_(L+1) != 0` keeps the span, and `c_(L+1) <= 2^(L+1)` keeps the height
  within `D^(M/4) exp(32 M)` (`scaled_family`, `scale_scaled_bound`).
* `claim` composes the general parts with the eventual scale statements.
-/
import Collatz.G1Tower.L749_RelativeSlabSubspaces.Statement

namespace Collatz.L749

open Polynomial Filter Asymptotics

noncomputable section

/-! ## The weighted norm `N` -/

theorem normN_eq_range (p : ℝ[X]) {n : ℕ} (hn : p.natDegree < n) :
    normN p = ∑ j ∈ Finset.range n, |p.coeff j| / 2 ^ j := by
  unfold normN
  apply Finset.sum_subset
  · intro j hj
    simp only [Finset.mem_range] at *
    omega
  · intro j hj hj'
    simp only [Finset.mem_range, not_lt] at hj hj'
    rw [coeff_eq_zero_of_natDegree_lt (by omega)]
    simp

theorem normN_pos {p : ℝ[X]} (hp : p ≠ 0) : 0 < normN p := by
  unfold normN
  apply Finset.sum_pos' (fun j _ => by positivity)
  refine ⟨p.natDegree, by simp, ?_⟩
  have : p.coeff p.natDegree ≠ 0 := leadingCoeff_ne_zero.mpr hp
  positivity

theorem normN_add_le (p q : ℝ[X]) : normN (p + q) ≤ normN p + normN q := by
  have hp : p.natDegree < max p.natDegree q.natDegree + 1 :=
    Nat.lt_succ_of_le (le_max_left _ _)
  have hq : q.natDegree < max p.natDegree q.natDegree + 1 :=
    Nat.lt_succ_of_le (le_max_right _ _)
  have hpq : (p + q).natDegree < max p.natDegree q.natDegree + 1 :=
    Nat.lt_succ_of_le (natDegree_add_le p q)
  rw [normN_eq_range (p + q) hpq, normN_eq_range p hp, normN_eq_range q hq,
    ← Finset.sum_add_distrib]
  refine Finset.sum_le_sum fun j _ => ?_
  rw [coeff_add, ← add_div]
  exact div_le_div_of_nonneg_right (abs_add_le _ _) (by positivity)

theorem normN_C_mul (c : ℝ) (p : ℝ[X]) : normN (C c * p) = |c| * normN p := by
  have h : (C c * p).natDegree < p.natDegree + 1 :=
    Nat.lt_succ_of_le (natDegree_C_mul_le c p)
  rw [normN_eq_range (C c * p) h, normN, Finset.mul_sum]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [coeff_C_mul, abs_mul, mul_div_assoc]

theorem normN_X_mul (p : ℝ[X]) : normN (X * p) = normN p / 2 := by
  have h : (X * p).natDegree < p.natDegree + 1 + 1 := by
    have := natDegree_mul_le (p := (X : ℝ[X])) (q := p)
    rw [natDegree_X] at this
    omega
  rw [normN_eq_range (X * p) h, Finset.sum_range_succ', normN, Finset.sum_div]
  simp only [coeff_X_mul, coeff_X_mul_zero, abs_zero, zero_div, add_zero, pow_succ]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [div_div]

/-- `f = Dz - x + 1` split as `D (z T) + (1 - x) T`. -/
theorem fpoly_mul (D x : ℝ) (T : ℝ[X]) :
    (C D * X - C x + 1) * T = C D * (X * T) + C (1 - x) * T := by
  rw [C_sub, C_1]
  ring

/-- The weighted reverse triangle inequality `N(fT) ≥ (D/2 - x + 1) N(T)`. -/
theorem normN_f_mul (D x : ℝ) (hx : 1 ≤ x) (hD : 0 ≤ D) (T : ℝ[X]) :
    (D / 2 - x + 1) * normN T ≤ normN ((C D * X - C x + 1) * T) := by
  rw [fpoly_mul]
  have heq : C D * (X * T) = (C D * (X * T) + C (1 - x) * T) + C (-1) * (C (1 - x) * T) := by
    rw [C_neg, C_1]
    ring
  have h1 := normN_add_le (C D * (X * T) + C (1 - x) * T) (C (-1) * (C (1 - x) * T))
  rw [← heq, normN_C_mul, normN_C_mul, normN_C_mul, normN_X_mul, abs_of_nonneg hD,
    abs_neg, abs_one, abs_of_nonpos (by linarith : 1 - x ≤ 0)] at h1
  nlinarith

theorem normN_fpow_mul (D x : ℝ) (hx : 1 ≤ x) (hD : 0 ≤ D) (hA : 0 ≤ D / 2 - x + 1)
    (h : ℕ) (T : ℝ[X]) :
    (D / 2 - x + 1) ^ h * normN T ≤ normN ((C D * X - C x + 1) ^ h * T) := by
  induction h with
  | zero => simp
  | succ k ih =>
    rw [pow_succ', mul_assoc, pow_succ', mul_assoc]
    exact (mul_le_mul_of_nonneg_left ih hA).trans (normN_f_mul D x hx hD _)

theorem abs_eval_le_normN (p : ℝ[X]) {q : ℝ} (hq0 : 0 ≤ q) (hq : q ≤ 1 / 2) :
    |p.eval q| ≤ normN p := by
  rw [eval_eq_sum_range, normN]
  refine (Finset.abs_sum_le_sum_abs _ _).trans (Finset.sum_le_sum fun j _ => ?_)
  rw [abs_mul, abs_pow, abs_of_nonneg hq0, div_eq_mul_inv, ← inv_pow]
  exact mul_le_mul_of_nonneg_left (pow_le_pow_left₀ hq0 (by linarith) j) (abs_nonneg _)

/-! ## The relative bound -/

theorem two_mul_add_two_le_mul_hExp {M a : ℕ} (ha : 0 < a) : 2 * M + 2 ≤ a * hExp M a := by
  have h := Nat.le_ceil (((2 * M + 2 : ℕ) : ℚ) / a)
  have haq : (0 : ℚ) < a := by exact_mod_cast ha
  rw [div_le_iff₀ haq] at h
  unfold hExp
  have : ((2 * M + 2 : ℕ) : ℚ) ≤ ((a * ⌈((2 * M + 2 : ℕ) : ℚ) / a⌉₊ : ℕ) : ℚ) := by
    push_cast at h ⊢
    linarith
  exact_mod_cast this

theorem one_le_x {x a : ℕ} (hx : x = 2 ^ a) : (1 : ℝ) ≤ x := by
  rw [hx]
  exact_mod_cast Nat.one_le_two_pow

theorem eval_Gpoly (M D x a : ℕ) (hD : 0 < D) : (Gpoly M D x a).eval (qpt D x) = 1 := by
  have hDr : (D : ℝ) ≠ 0 := by exact_mod_cast hD.ne'
  have : (D : ℝ) * ((x : ℝ) / D) - x + 1 = 1 := by
    field_simp
    ring
  simp [Gpoly, qpt, this]

/-- `|Q(q)|/N(Q) < 4^(-M)/4` for every nonzero `Q` divisible by `G`. -/
theorem relative_core {M D x a : ℕ} (hD : 0 < D) (hx : x = 2 ^ a) (ha : 0 < a)
    (hq4 : qpt D x < 1 / 4) {Q : ℝ[X]} (hQ : Q ≠ 0) (hG : Gpoly M D x a ∣ Q) :
    |Q.eval (qpt D x)| / normN Q < (4 : ℝ) ^ (-(M : ℤ)) / 4 := by
  obtain ⟨S, rfl⟩ := hG
  have hS : S ≠ 0 := by
    rintro rfl
    simp at hQ
  have hDr : (0 : ℝ) < D := by exact_mod_cast hD
  have hx1 := one_le_x hx
  have hq0 : 0 ≤ qpt D x := by unfold qpt; positivity
  have h4x : 4 * (x : ℝ) < D := by
    unfold qpt at hq4
    rw [div_lt_iff₀ hDr] at hq4
    linarith
  have hAx : (x : ℝ) < (D : ℝ) / 2 - x + 1 := by linarith
  have hA0 : (0 : ℝ) < (D : ℝ) / 2 - x + 1 := by linarith
  have hah := two_mul_add_two_le_mul_hExp (M := M) ha
  have hh : hExp M a ≠ 0 := by
    intro h0
    rw [h0] at hah
    omega
  have hnorm : ((D : ℝ) / 2 - x + 1) ^ hExp M a * normN S ≤ normN (Gpoly M D x a * S) :=
    normN_fpow_mul (D : ℝ) x hx1 hDr.le hA0.le (hExp M a) S
  have hNS := normN_pos hS
  have hev : (Gpoly M D x a * S).eval (qpt D x) = S.eval (qpt D x) := by
    rw [eval_mul, eval_Gpoly M D x a hD, one_mul]
  have hAh : (0 : ℝ) < ((D : ℝ) / 2 - x + 1) ^ hExp M a := pow_pos hA0 _
  have hbig : (2 : ℝ) ^ (2 * M + 2) < ((D : ℝ) / 2 - x + 1) ^ hExp M a := by
    calc (2 : ℝ) ^ (2 * M + 2) ≤ (2 : ℝ) ^ (a * hExp M a) :=
          pow_le_pow_right₀ (by norm_num) hah
      _ = (x : ℝ) ^ hExp M a := by rw [pow_mul, hx]; push_cast; ring
      _ < _ := pow_lt_pow_left₀ hAx (by positivity) hh
  have h1 : |(Gpoly M D x a * S).eval (qpt D x)| / normN (Gpoly M D x a * S) ≤
      1 / ((D : ℝ) / 2 - x + 1) ^ hExp M a := by
    rw [hev, div_le_div_iff₀ (lt_of_lt_of_le (mul_pos hAh hNS) hnorm) hAh]
    have := abs_eval_le_normN S hq0 (by linarith)
    nlinarith
  have h2 : (4 : ℝ) ^ (-(M : ℤ)) / 4 = 1 / (2 : ℝ) ^ (2 * M + 2) := by
    rw [zpow_neg, zpow_natCast, pow_add, pow_mul]
    ring
  rw [h2]
  exact lt_of_le_of_lt h1 (one_div_lt_one_div_of_lt (by positivity) hbig)

theorem not_escapes_of_ratio {q : ℝ} (hq8 : 1 / 8 < q) (hq4 : q < 1 / 4) {M K : ℕ}
    (hK : K ≤ M) {Q : ℝ[X]} (hQ : Q ≠ 0)
    (hr : |Q.eval q| / normN Q < (4 : ℝ) ^ (-(M : ℤ)) / 4) : ¬ Escapes q K Q := by
  unfold Escapes
  intro hE
  have hN := normN_pos hQ
  have h1 : (4 : ℝ) ^ (-(M : ℤ)) / 4 ≤ (2 * q) ^ K / (1 - 2 * q) := by
    have e : (4 : ℝ) ^ (-(M : ℤ)) = (1 / 4) ^ M := by
      rw [zpow_neg, zpow_natCast, one_div, inv_pow]
    rw [e]
    calc (1 / 4 : ℝ) ^ M / 4 ≤ (1 / 4) ^ M := div_le_self (by positivity) (by norm_num)
      _ ≤ (1 / 4) ^ K := pow_le_pow_of_le_one (by norm_num) (by norm_num) hK
      _ ≤ (2 * q) ^ K := pow_le_pow_left₀ (by norm_num) (by linarith) K
      _ ≤ (2 * q) ^ K / (1 - 2 * q) :=
          le_div_self (by positivity) (by linarith) (by linarith)
  rw [div_lt_iff₀ hN] at hr
  have : normN Q * ((4 : ℝ) ^ (-(M : ℤ)) / 4) ≤ normN Q * (2 * q) ^ K / (1 - 2 * q) := by
    rw [mul_div_assoc]
    exact mul_le_mul_of_nonneg_left h1 hN.le
  linarith

theorem gpoly_dvd_of_dvd {M D x a : ℕ} (hx : x = 2 ^ a) (ha : 0 < a) (v w : ℕ) (Q' : ℝ[X])
    (h : Gpoly M D x a ∣ X ^ v * (C (D : ℝ) * X - C (x : ℝ)) ^ w * Q') :
    Gpoly M D x a ∣ Q' := by
  have hx1 : (x : ℝ) ≠ 1 := by
    rw [hx]
    have : 2 ≤ 2 ^ a := by
      calc 2 = 2 ^ 1 := by norm_num
        _ ≤ 2 ^ a := Nat.pow_le_pow_right (by norm_num) ha
    have : (2 : ℝ) ≤ ((2 ^ a : ℕ) : ℝ) := by exact_mod_cast this
    intro h1
    linarith
  have hcop : IsCoprime (Gpoly M D x a) (X ^ v * (C (D : ℝ) * X - C (x : ℝ)) ^ w) := by
    unfold Gpoly
    apply IsCoprime.pow_left
    apply IsCoprime.mul_right
    · apply IsCoprime.pow_right
      refine ⟨C (1 - (x : ℝ))⁻¹, C (-((1 - (x : ℝ))⁻¹ * D)), ?_⟩
      have hu : (1 - (x : ℝ))⁻¹ * (1 - x) = 1 := inv_mul_cancel₀ (sub_ne_zero.mpr hx1.symm)
      calc C (1 - (x : ℝ))⁻¹ * (C (D : ℝ) * X - C (x : ℝ) + 1) +
            C (-((1 - (x : ℝ))⁻¹ * D)) * X = C ((1 - (x : ℝ))⁻¹ * (1 - x)) := by
            simp only [C_mul, C_neg, C_sub, C_1]
            ring
        _ = 1 := by rw [hu, C_1]
    · apply IsCoprime.pow_right
      exact ⟨1, -1, by ring⟩
  exact hcop.dvd_of_dvd_mul_left h

theorem snd_ne_zero {M L : ℕ} {c : ℕ → ℕ} (hLM : L < M) {R : ℝ[X] × ℝ[X]}
    (hR : IsContactPair M L c R) (h0 : R ≠ 0) : R.2 ≠ 0 := by
  intro hQ
  apply h0
  obtain ⟨h1, -, h3⟩ := hR
  rw [hQ, zero_mul, zero_sub, dvd_neg] at h3
  have hP : R.1 = 0 := by
    by_contra hP
    have := natDegree_le_of_dvd h3 hP
    rw [natDegree_X_pow] at this
    omega
  exact Prod.ext hP hQ

theorem relativeParts {M L D x a : ℕ} (hyp : Hyp M L D x a) (c : ℕ → ℕ) :
    RelativeParts M L D x a c := by
  obtain ⟨-, hLM, hD, -, ha, hx, hq8, hq4, -⟩ := hyp
  intro R hR hG h0
  have hQ := snd_ne_zero hLM hR h0
  have hr := relative_core hD hx ha hq4 hQ hG
  refine ⟨hr, not_escapes_of_ratio hq8 hq4 le_rfl hQ hr, ?_⟩
  intro v w P' Q' _ hQ'
  have hQ'0 : Q' ≠ 0 := by
    rintro rfl
    rw [mul_zero] at hQ'
    exact hQ hQ'
  have hG' : Gpoly M D x a ∣ Q' := gpoly_dvd_of_dvd hx ha v w Q' (hQ' ▸ hG)
  exact not_escapes_of_ratio hq8 hq4 (Nat.sub_le M v) hQ'0
    (relative_core hD hx ha hq4 hQ'0 hG')

/-! ## The integer box count -/

/-- The real casts of the integer kernel vectors in `[-J, J]^V`. -/
def kerSet {r V : ℕ} (A : Fin r → Fin V → ℤ) (J : ℕ) : Set (Fin V → ℝ) :=
  {w | ∃ v : Fin V → ℤ, (∀ j, |v j| ≤ J) ∧ (∀ n, ∑ j, A n j * v j = 0) ∧
    w = fun j => (v j : ℝ)}

/-- A projection onto at most `dim W` coordinate positions is injective on `W`. -/
theorem exists_coord_injective {V : ℕ} (W : Submodule ℝ (Fin V → ℝ)) :
    ∃ T : Finset (Fin V), T.card ≤ Module.finrank ℝ W ∧
      ∀ w ∈ W, (∀ i ∈ T, w i = 0) → w = 0 := by
  classical
  let ev : Fin V → Module.Dual ℝ W := fun i => (LinearMap.proj i).comp W.subtype
  obtain ⟨κ, a, ha, hspan, hli⟩ := exists_linearIndependent' ℝ ev
  have : Finite κ := hli.finite
  have := Fintype.ofFinite κ
  refine ⟨Finset.univ.image a, ?_, ?_⟩
  · rw [Finset.card_image_of_injective _ ha, Finset.card_univ, ← Subspace.dual_finrank_eq]
    exact hli.fintype_card_le_finrank
  · intro w hw h0
    have hle : Submodule.span ℝ (Set.range (ev ∘ a)) ≤
        LinearMap.ker (Module.Dual.eval ℝ W ⟨w, hw⟩) := by
      rw [Submodule.span_le]
      rintro _ ⟨k, rfl⟩
      simp only [SetLike.mem_coe, LinearMap.mem_ker, Module.Dual.eval_apply]
      simpa [ev] using h0 (a k) (Finset.mem_image_of_mem a (Finset.mem_univ k))
    funext i
    have hi : ev i ∈ Submodule.span ℝ (Set.range (ev ∘ a)) := by
      rw [hspan]
      exact Submodule.subset_span ⟨i, rfl⟩
    have := hle hi
    simpa [ev] using this

/-- The pigeonhole count `(J+1)^V ≤ (2VBJ+1)^r (J+1)^s`, `s` the dimension of the
span of the short integer kernel vectors. -/
theorem box_count {r V : ℕ} (A : Fin r → Fin V → ℤ) (B J : ℕ) (hA : ∀ n j, |A n j| ≤ B) :
    (J + 1) ^ V ≤ (2 * V * B * J + 1) ^ r *
      (J + 1) ^ Module.finrank ℝ (Submodule.span ℝ (kerSet A J)) := by
  classical
  set W := Submodule.span ℝ (kerSet A J)
  obtain ⟨T, hT, hTinj⟩ := exists_coord_injective W
  let box : Finset (Fin V → ℤ) := Fintype.piFinset fun _ => Finset.Icc 0 (J : ℤ)
  let img : (Fin V → ℤ) → (Fin r → ℤ) := fun v n => ∑ j, A n j * v j
  let tgt : Finset (Fin r → ℤ) :=
    Fintype.piFinset fun _ => Finset.Icc (-((V : ℤ) * B * J)) ((V : ℤ) * B * J)
  have hbox : box.card = (J + 1) ^ V := by
    simp [box, Fintype.card_piFinset, Int.card_Icc]
  have htgt : tgt.card = (2 * V * B * J + 1) ^ r := by
    simp only [tgt, Fintype.card_piFinset, Int.card_Icc, Finset.prod_const, Finset.card_univ,
      Fintype.card_fin]
    congr 1
    have e : ((V : ℤ) * B * J + 1 - -((V : ℤ) * B * J)) = ((2 * V * B * J + 1 : ℕ) : ℤ) := by
      push_cast
      ring
    rw [e, Int.toNat_natCast]
  have hmem : ∀ v ∈ box, ∀ j, 0 ≤ v j ∧ v j ≤ J := by
    intro v hv j
    have := Fintype.mem_piFinset.mp hv j
    rwa [Finset.mem_Icc] at this
  have himg : box.image img ⊆ tgt := by
    intro b hb
    obtain ⟨v, hv, rfl⟩ := Finset.mem_image.mp hb
    simp only [tgt, Fintype.mem_piFinset, Finset.mem_Icc]
    intro n
    have hv' : ∀ j, |v j| ≤ J := fun j => by
      rw [abs_le]
      constructor <;> linarith [(hmem v hv j).1, (hmem v hv j).2]
    have : |∑ j, A n j * v j| ≤ V * B * J := by
      calc |∑ j, A n j * v j| ≤ ∑ j, |A n j * v j| := Finset.abs_sum_le_sum_abs _ _
        _ ≤ ∑ _j : Fin V, ((B : ℤ) * J) := Finset.sum_le_sum fun j _ => by
            rw [abs_mul]
            exact mul_le_mul (hA n j) (hv' j) (abs_nonneg _) (by positivity)
        _ = V * B * J := by simp; ring
    exact abs_le.mp this
  have hfib : ∀ b ∈ box.image img,
      (box.filter fun v => img v = b).card ≤ (J + 1) ^ Module.finrank ℝ W := by
    intro b _
    let proj : (Fin V → ℤ) → (T → ℤ) := fun v i => v i
    calc (box.filter fun v => img v = b).card ≤
          (Fintype.piFinset fun _ : T => Finset.Icc 0 (J : ℤ)).card := by
          apply Finset.card_le_card_of_injOn proj
          · intro v hv
            rw [Finset.coe_filter] at hv
            simp only [Fintype.coe_piFinset, Set.mem_pi, Set.mem_univ, Finset.coe_Icc,
              Set.mem_Icc, forall_const, proj]
            intro i
            exact hmem v hv.1 i
          · intro v hv v' hv' heq
            rw [Finset.coe_filter, Set.mem_ofPred_eq] at hv hv'
            have hk : (fun j => ((v j - v' j : ℤ) : ℝ)) ∈ W := by
              apply Submodule.subset_span
              refine ⟨fun j => v j - v' j, fun j => ?_, fun n => ?_, rfl⟩
              · rw [abs_le]
                constructor <;> linarith [(hmem v hv.1 j).1, (hmem v hv.1 j).2,
                  (hmem v' hv'.1 j).1, (hmem v' hv'.1 j).2]
              · have h1 := congrFun hv.2 n
                have h2 := congrFun hv'.2 n
                simp only [img] at h1 h2
                simp only [mul_sub, Finset.sum_sub_distrib, h1, h2, sub_self]
            have h0 := hTinj _ hk (fun i hi => by
              have := congrFun heq ⟨i, hi⟩
              simp only [proj] at this
              simp [this])
            funext j
            have := congrFun h0 j
            simp only [Pi.zero_apply, Int.cast_sub] at this
            have : (v j : ℝ) = v' j := by linarith
            exact_mod_cast this
      _ = (J + 1) ^ T.card := by simp [Int.card_Icc]
      _ ≤ (J + 1) ^ Module.finrank ℝ W := Nat.pow_le_pow_right (by omega) hT
  calc (J + 1) ^ V = box.card := hbox.symm
    _ ≤ (J + 1) ^ Module.finrank ℝ W * (box.image img).card :=
        Finset.card_le_mul_card_image box _ hfib
    _ ≤ (J + 1) ^ Module.finrank ℝ W * tgt.card :=
        Nat.mul_le_mul_left _ (Finset.card_le_card himg)
    _ = _ := by rw [htgt, mul_comm]

/-! ## Coefficient bounds -/

theorem word_le {M : ℕ} {c : ℕ → ℕ} (hc : IsWord M c) :
    ∀ i, i < M → c i ≤ 2 ^ i ∧ 1 ≤ c i := by
  intro i
  induction i with
  | zero =>
    intro _
    simp [hc.1]
  | succ k ih =>
    intro hk
    obtain ⟨h1, h2⟩ := ih (by omega)
    rcases hc.2 k (by omega) with h | h
    · rw [h, pow_succ]
      exact ⟨by nlinarith, h2⟩
    · rw [h, pow_succ]
      exact ⟨by nlinarith, by omega⟩

theorem word_le_pow {M : ℕ} {c : ℕ → ℕ} (hc : IsWord M c) {i : ℕ} (hi : i < M) :
    c i ≤ 2 ^ (M - 1) :=
  (word_le hc i hi).1.trans (Nat.pow_le_pow_right (by norm_num) (by omega))

theorem coeff_Hpoly (M : ℕ) (c : ℕ → ℕ) (k : ℕ) :
    (Hpoly M c).coeff k = if k < M then (c k : ℝ) else 0 := by
  simp only [Hpoly, finsetSum_coeff, coeff_C_mul_X_pow]
  rw [Finset.sum_ite_eq]
  simp [Finset.mem_range]

theorem coeff_f_mul_le (D x : ℝ) (hx : 1 ≤ x) (hD : 0 ≤ D) {T : ℝ[X]} {β : ℝ}
    (hT : ∀ k, |T.coeff k| ≤ β) (k : ℕ) :
    |((C D * X - C x + 1) * T).coeff k| ≤ (D + x - 1) * β := by
  have hβ : 0 ≤ β := (abs_nonneg _).trans (hT 0)
  rw [fpoly_mul, coeff_add, coeff_C_mul, coeff_C_mul]
  have h1 : |(X * T).coeff k| ≤ β := by
    cases k with
    | zero => simp [hβ]
    | succ k =>
      rw [coeff_X_mul]
      exact hT k
  calc |D * (X * T).coeff k + (1 - x) * T.coeff k| ≤
        |D * (X * T).coeff k| + |(1 - x) * T.coeff k| := abs_add_le _ _
    _ = D * |(X * T).coeff k| + (x - 1) * |T.coeff k| := by
        rw [abs_mul, abs_mul, abs_of_nonneg hD, abs_of_nonpos (by linarith : 1 - x ≤ 0)]
        ring
    _ ≤ D * β + (x - 1) * β :=
        add_le_add (mul_le_mul_of_nonneg_left h1 hD)
          (mul_le_mul_of_nonneg_left (hT k) (by linarith))
    _ = (D + x - 1) * β := by ring

theorem coeff_fpow_mul_le (D x : ℝ) (hx : 1 ≤ x) (hD : 0 ≤ D) (h : ℕ) {T : ℝ[X]} {β : ℝ}
    (hT : ∀ k, |T.coeff k| ≤ β) (k : ℕ) :
    |((C D * X - C x + 1) ^ h * T).coeff k| ≤ (D + x - 1) ^ h * β := by
  induction h generalizing k with
  | zero => simpa using hT k
  | succ m ih =>
    rw [pow_succ', mul_assoc, pow_succ', mul_assoc]
    exact coeff_f_mul_le D x hx hD ih k

theorem Bnd_cast {M D x a : ℕ} (hx : 1 ≤ x) :
    (Bnd M D x a : ℝ) = (2 : ℝ) ^ (M - 1) * ((D : ℝ) + x - 1) ^ hExp M a := by
  unfold Bnd
  push_cast [Nat.cast_sub (by omega : 1 ≤ D + x)]
  ring

theorem abs_coeff_GXH_le {M D x a : ℕ} {c : ℕ → ℕ} (hc : IsWord M c) (hx : 1 ≤ x)
    (j m : ℕ) : |(Gpoly M D x a * X ^ j * Hpoly M c).coeff m| ≤ (Bnd M D x a : ℝ) := by
  have hH : ∀ k, |(X ^ j * Hpoly M c).coeff k| ≤ (2 : ℝ) ^ (M - 1) := by
    intro k
    rw [coeff_X_pow_mul']
    split_ifs
    · rw [coeff_Hpoly]
      split_ifs with hk
      · rw [abs_of_nonneg (by positivity)]
        exact_mod_cast word_le_pow hc hk
      · simp
    · simp
  have := coeff_fpow_mul_le (D : ℝ) (x : ℝ) (by exact_mod_cast hx) (by positivity)
    (hExp M a) hH m
  rw [mul_assoc, Bnd_cast hx]
  unfold Gpoly
  linarith

/-! ## The constructed pairs -/

/-- `G` over the integers. -/
def Gz (M D x a : ℕ) : ℤ[X] := (C (D : ℤ) * X - C (x : ℤ) + 1) ^ hExp M a

/-- `H_M` over the integers. -/
def Hz (M : ℕ) (c : ℕ → ℕ) : ℤ[X] := ∑ i ∈ Finset.range M, C (c i : ℤ) * X ^ i

theorem Gpoly_eq (M D x a : ℕ) : Gpoly M D x a = (Gz M D x a).map (Int.castRingHom ℝ) := by
  simp [Gpoly, Gz, Polynomial.map_pow]

theorem Hpoly_eq (M : ℕ) (c : ℕ → ℕ) : Hpoly M c = (Hz M c).map (Int.castRingHom ℝ) := by
  simp [Hpoly, Hz, Polynomial.map_sum]

/-- The truncation `p_(<=L)`. -/
def truncP {R : Type*} [Semiring R] (L : ℕ) (p : R[X]) : R[X] :=
  ∑ k ∈ Finset.range (L + 1), C (p.coeff k) * X ^ k

theorem coeff_truncP {R : Type*} [Semiring R] (L : ℕ) (p : R[X]) (m : ℕ) :
    (truncP L p).coeff m = if m ≤ L then p.coeff m else 0 := by
  simp only [truncP, finsetSum_coeff, coeff_C_mul_X_pow]
  rw [Finset.sum_ite_eq]
  simp [Finset.mem_range]

theorem natDegree_truncP_le {R : Type*} [Semiring R] (L : ℕ) (p : R[X]) :
    (truncP L p).natDegree ≤ L :=
  natDegree_sum_le_of_forall_le _ _ fun k hk =>
    (natDegree_C_mul_X_pow_le _ _).trans (by simp at hk; omega)

theorem truncP_map (L : ℕ) (p : ℤ[X]) :
    truncP L (p.map (Int.castRingHom ℝ)) = (truncP L p).map (Int.castRingHom ℝ) := by
  simp [truncP, Polynomial.map_sum, coeff_map]

theorem truncP_add (L : ℕ) (p q : ℝ[X]) : truncP L (p + q) = truncP L p + truncP L q := by
  ext m
  simp only [coeff_add, coeff_truncP]
  split_ifs <;> simp

theorem truncP_C_mul (L : ℕ) (k : ℝ) (p : ℝ[X]) :
    truncP L (C k * p) = C k * truncP L p := by
  ext m
  simp only [coeff_C_mul, coeff_truncP]
  split_ifs <;> simp

/-- `S = ∑_(j<V) s_j z^j`. -/
def Sr {V : ℕ} (s : Fin V → ℝ) : ℝ[X] := ∑ j : Fin V, C (s j) * X ^ (j : ℕ)

/-- `S` over the integers. -/
def Sz {V : ℕ} (v : Fin V → ℤ) : ℤ[X] := ∑ j : Fin V, C (v j) * X ^ (j : ℕ)

theorem Sr_cast {V : ℕ} (v : Fin V → ℤ) :
    Sr (fun j => (v j : ℝ)) = (Sz v).map (Int.castRingHom ℝ) := by
  simp [Sr, Sz, Polynomial.map_sum]

theorem coeff_Sr {V : ℕ} (s : Fin V → ℝ) (k : ℕ) :
    (Sr s).coeff k = if h : k < V then s ⟨k, h⟩ else 0 := by
  simp only [Sr, finsetSum_coeff, coeff_C_mul_X_pow]
  split_ifs with h
  · rw [Finset.sum_eq_single ⟨k, h⟩]
    · simp
    · intro j _ hj
      rw [ite_eq_right_iff]
      intro hkj
      exfalso
      apply hj
      ext
      simp [hkj]
    · simp
  · apply Finset.sum_eq_zero
    intro j _
    rw [ite_eq_right_iff]
    intro hkj
    exfalso
    apply h
    rw [hkj]
    exact j.isLt

theorem natDegree_Sr_le {V : ℕ} (s : Fin V → ℝ) : (Sr s).natDegree ≤ V - 1 :=
  natDegree_sum_le_of_forall_le _ _ fun j _ =>
    (natDegree_C_mul_X_pow_le _ _).trans (by have := j.isLt; omega)

theorem Sr_add {V : ℕ} (s t : Fin V → ℝ) : Sr (s + t) = Sr s + Sr t := by
  simp [Sr, add_mul, Finset.sum_add_distrib]

theorem Sr_smul {V : ℕ} (k : ℝ) (s : Fin V → ℝ) : Sr (k • s) = C k * Sr s := by
  simp [Sr, Finset.mul_sum, mul_assoc]

/-- The linear map `S ↦ (P, Q) = ((G S H_M)_(<=L), G S)`. -/
def pairMap (M L D x a : ℕ) (c : ℕ → ℕ) (V : ℕ) : (Fin V → ℝ) →ₗ[ℝ] ℝ[X] × ℝ[X] where
  toFun s := (truncP L (Gpoly M D x a * Sr s * Hpoly M c), Gpoly M D x a * Sr s)
  map_add' s t := by
    refine Prod.ext ?_ ?_
    · simp only [Sr_add, mul_add, add_mul, truncP_add, Prod.fst_add]
    · simp only [Sr_add, mul_add, Prod.snd_add]
  map_smul' k s := by
    refine Prod.ext ?_ ?_
    · simp only [Sr_smul, Prod.smul_fst, smul_eq_C_mul, RingHom.id_apply]
      rw [show Gpoly M D x a * (C k * Sr s) * Hpoly M c =
        C k * (Gpoly M D x a * Sr s * Hpoly M c) by ring, truncP_C_mul]
    · simp only [Sr_smul, Prod.smul_snd, smul_eq_C_mul, RingHom.id_apply]
      ring

theorem coeff_GSH (M D x a : ℕ) (c : ℕ → ℕ) {V : ℕ} (s : Fin V → ℝ) (m : ℕ) :
    (Gpoly M D x a * Sr s * Hpoly M c).coeff m =
      ∑ j : Fin V, s j * (Gpoly M D x a * X ^ (j : ℕ) * Hpoly M c).coeff m := by
  have : Gpoly M D x a * Sr s * Hpoly M c =
      ∑ j : Fin V, C (s j) * (Gpoly M D x a * X ^ (j : ℕ) * Hpoly M c) := by
    simp only [Sr, Finset.mul_sum, Finset.sum_mul]
    exact Finset.sum_congr rfl fun j _ => by ring
  rw [this, finsetSum_coeff]
  simp only [coeff_C_mul]

theorem coeff_GXH_cast (M D x a : ℕ) (c : ℕ → ℕ) (j m : ℕ) :
    (Gpoly M D x a * X ^ j * Hpoly M c).coeff m =
      ((Gz M D x a * X ^ j * Hz M c).coeff m : ℝ) := by
  have : Gpoly M D x a * X ^ j * Hpoly M c =
      (Gz M D x a * X ^ j * Hz M c).map (Int.castRingHom ℝ) := by
    simp [Gpoly_eq, Hpoly_eq, Polynomial.map_mul]
  rw [this, coeff_map]
  simp

/-- `V` as a natural number. -/
def Vnat (M L a : ℕ) : ℕ := L + 1 - hExp M a

/-- The contact matrix `A_(n,j) = [z^(L+1+n)] (G z^j H_M)`. -/
def Amat (M L D x a : ℕ) (c : ℕ → ℕ) : Fin (rows M L) → Fin (Vnat M L a) → ℤ :=
  fun n j => (Gz M D x a * X ^ (j : ℕ) * Hz M c).coeff (L + 1 + n)

theorem Gpoly_ne_zero {M D x a : ℕ} (hD : 0 < D) : Gpoly M D x a ≠ 0 := by
  intro h
  have := eval_Gpoly M D x a hD
  rw [h, eval_zero] at this
  exact zero_ne_one this

theorem pairMap_injective {M L D x a : ℕ} (hD : 0 < D) (c : ℕ → ℕ) (V : ℕ) :
    Function.Injective (pairMap M L D x a c V) := by
  rw [← LinearMap.ker_eq_bot, LinearMap.ker_eq_bot']
  intro s hs
  have h2 : Gpoly M D x a * Sr s = 0 := congrArg Prod.snd hs
  have h3 : Sr s = 0 := (mul_eq_zero.mp h2).resolve_left (Gpoly_ne_zero hD)
  funext j
  have := coeff_Sr s j
  rw [h3, coeff_zero] at this
  simp only [Fin.is_lt, ↓reduceDIte, Fin.eta] at this
  exact this.symm

/-! ## The dimension count -/

theorem Vnat_spec {M L a : ℕ} (hV : 0 < Vdim M L a) :
    (Vnat M L a : ℤ) = Vdim M L a ∧ 1 ≤ Vnat M L a ∧ hExp M a + Vnat M L a = L + 1 := by
  unfold Vdim at hV
  unfold Vnat Vdim
  omega

theorem E_spec {r V B J : ℕ} (hJ : 1 ≤ J) (E : ℤ)
    (hE : E = ⌊(r : ℝ) * Real.log (2 * (V : ℝ) * (B : ℝ) + 1) / Real.log ((J : ℝ) + 1)⌋) :
    0 ≤ E ∧ (2 * V * B + 1) ^ r < (J + 1) ^ (E.toNat + 1) := by
  have hJ1 : (1 : ℝ) < (J : ℝ) + 1 := by
    have : (1 : ℝ) ≤ J := by exact_mod_cast hJ
    linarith
  have hlogJ : 0 < Real.log ((J : ℝ) + 1) := Real.log_pos hJ1
  have hb1 : (1 : ℝ) ≤ 2 * (V : ℝ) * B + 1 := by
    have : (0 : ℝ) ≤ 2 * V * B := by positivity
    linarith
  have hy0 : 0 ≤ (r : ℝ) * Real.log (2 * (V : ℝ) * B + 1) / Real.log ((J : ℝ) + 1) :=
    div_nonneg (mul_nonneg (by positivity) (Real.log_nonneg hb1)) hlogJ.le
  have hE0 : 0 ≤ E := by
    rw [hE]
    exact Int.floor_nonneg.mpr hy0
  refine ⟨hE0, ?_⟩
  have hlt := Int.lt_floor_add_one
    ((r : ℝ) * Real.log (2 * (V : ℝ) * B + 1) / Real.log ((J : ℝ) + 1))
  rw [← hE, div_lt_iff₀ hlogJ] at hlt
  have hEn : ((E.toNat : ℕ) : ℝ) = (E : ℝ) := by exact_mod_cast Int.toNat_of_nonneg hE0
  have hlog : Real.log (((2 * V * B + 1) ^ r : ℕ) : ℝ) <
      Real.log ((((J + 1) ^ (E.toNat + 1)) : ℕ) : ℝ) := by
    rw [Nat.cast_pow, Nat.cast_pow, Real.log_pow, Real.log_pow]
    push_cast
    rw [hEn]
    linarith
  have := (Real.log_lt_log_iff (by positivity) (by positivity)).mp hlog
  exact_mod_cast this

theorem dim_of_count {r V B J s e : ℕ} (hJ : 1 ≤ J)
    (hcount : (J + 1) ^ V ≤ (2 * V * B * J + 1) ^ r * (J + 1) ^ s)
    (hE : (2 * V * B + 1) ^ r < (J + 1) ^ (e + 1)) : V ≤ r + s + e := by
  have h1 : 2 * V * B * J + 1 ≤ (2 * V * B + 1) * (J + 1) := by nlinarith
  have h2 : (J + 1) ^ V < (J + 1) ^ (e + 1 + r + s) := by
    calc (J + 1) ^ V ≤ (2 * V * B * J + 1) ^ r * (J + 1) ^ s := hcount
      _ ≤ ((2 * V * B + 1) * (J + 1)) ^ r * (J + 1) ^ s :=
          Nat.mul_le_mul_right _ (Nat.pow_le_pow_left h1 r)
      _ = (2 * V * B + 1) ^ r * (J + 1) ^ (r + s) := by rw [mul_pow, pow_add]; ring
      _ < (J + 1) ^ (e + 1) * (J + 1) ^ (r + s) :=
          Nat.mul_lt_mul_of_pos_right hE (by positivity)
      _ = (J + 1) ^ (e + 1 + r + s) := by rw [← pow_add, ← add_assoc]
  have := (pow_lt_pow_iff_right₀ (by omega : 1 < J + 1)).mp h2
  omega

theorem Gpoly_natDegree_le (M D x a : ℕ) : (Gpoly M D x a).natDegree ≤ hExp M a := by
  have h1 : (C (D : ℝ) * X - C (x : ℝ) + 1).natDegree ≤ 1 := by compute_degree
  unfold Gpoly
  exact natDegree_pow_le.trans (by nlinarith)

theorem spanning_exists {M L D x a : ℕ} (hyp : Hyp M L D x a) {c : ℕ → ℕ} (hc : IsWord M c) :
    ∃ S : Set (ℝ[X] × ℝ[X]), SpanningFamily M L D x a c S := by
  obtain ⟨-, hLM, hD, hx1, -, -, -, -, hV⟩ := hyp
  obtain ⟨hVn, hVn1, hhV⟩ := Vnat_spec hV
  have hJ : 1 ≤ Jbox M D := Nat.one_le_pow _ _ hD
  have hVr : (Vdim M L a : ℝ) = (Vnat M L a : ℝ) := by
    rw [← hVn]
    push_cast
    ring
  have hA : ∀ n j, |Amat M L D x a c n j| ≤ Bnd M D x a := by
    intro n j
    have h := abs_coeff_GXH_le (D := D) (a := a) hc hx1 (j : ℕ) (L + 1 + n)
    rw [coeff_GXH_cast] at h
    have : ((|Amat M L D x a c n j| : ℤ) : ℝ) ≤ ((Bnd M D x a : ℤ) : ℝ) := by
      push_cast
      simpa [Amat] using h
    exact_mod_cast this
  have hBpos : ((D : ℝ) + x - 1) ^ hExp M a ≤ (Bnd M D x a : ℝ) := by
    rw [Bnd_cast hx1]
    have : (0 : ℝ) ≤ ((D : ℝ) + x - 1) ^ hExp M a := by
      have : (1 : ℝ) ≤ x := by exact_mod_cast hx1
      exact pow_nonneg (by linarith [(Nat.cast_nonneg D : (0 : ℝ) ≤ D)]) _
    exact le_mul_of_one_le_left this (one_le_pow₀ (by norm_num))
  refine ⟨pairMap M L D x a c (Vnat M L a) '' kerSet (Amat M L D x a c) (Jbox M D), ?_, ?_⟩
  · rintro R ⟨w, ⟨v, hvJ, hvker, rfl⟩, rfl⟩
    have hvJr : ∀ j, |(v j : ℝ)| ≤ Jbox M D := fun j => by exact_mod_cast hvJ j
    have hSr : ∀ k, |(Sr (fun j => (v j : ℝ))).coeff k| ≤ Jbox M D := by
      intro k
      rw [coeff_Sr]
      split_ifs
      · exact hvJr _
      · simp
    refine ⟨?_, ⟨?_, ?_, ?_⟩, ?_, ?_⟩
    · refine ⟨truncP L (Gz M D x a * Sz v * Hz M c), Gz M D x a * Sz v, ?_⟩
      show (truncP L (Gpoly M D x a * Sr _ * Hpoly M c), Gpoly M D x a * Sr _) = _
      rw [Sr_cast, Gpoly_eq, Hpoly_eq, ← Polynomial.map_mul, ← Polynomial.map_mul, truncP_map,
        Polynomial.map_mul]
    · exact natDegree_truncP_le _ _
    · show (Gpoly M D x a * Sr _).natDegree ≤ L
      calc _ ≤ (Gpoly M D x a).natDegree + (Sr (fun j => (v j : ℝ))).natDegree :=
            natDegree_mul_le
        _ ≤ hExp M a + (Vnat M L a - 1) :=
            add_le_add (Gpoly_natDegree_le M D x a) (natDegree_Sr_le _)
        _ ≤ L := by omega
    · show X ^ M ∣ Gpoly M D x a * Sr _ * Hpoly M c -
        truncP L (Gpoly M D x a * Sr _ * Hpoly M c)
      rw [X_pow_dvd_iff]
      intro m hm
      rw [coeff_sub, coeff_truncP]
      split_ifs with hmL
      · ring
      · rw [coeff_GSH, sub_zero]
        have hn : m - (L + 1) < rows M L := by
          unfold rows
          omega
        have h0 := hvker ⟨m - (L + 1), hn⟩
        have hcast : ((∑ j, Amat M L D x a c ⟨m - (L + 1), hn⟩ j * v j : ℤ) : ℝ) = 0 := by
          rw [h0]
          simp
        rw [← hcast]
        push_cast
        refine Finset.sum_congr rfl fun j _ => ?_
        rw [coeff_GXH_cast, mul_comm]
        simp only [Amat]
        congr 3
        omega
    · exact ⟨Sr _, rfl⟩
    · intro i
      rw [hVr]
      constructor
      · show |(truncP L (Gpoly M D x a * Sr _ * Hpoly M c)).coeff i| ≤ _
        rw [coeff_truncP]
        split_ifs
        · rw [coeff_GSH]
          calc |∑ j, (v j : ℝ) * (Gpoly M D x a * X ^ (j : ℕ) * Hpoly M c).coeff i| ≤
                ∑ j, |(v j : ℝ) * (Gpoly M D x a * X ^ (j : ℕ) * Hpoly M c).coeff i| :=
                Finset.abs_sum_le_sum_abs _ _
            _ ≤ ∑ _j : Fin (Vnat M L a), (Jbox M D : ℝ) * (Bnd M D x a : ℝ) :=
                Finset.sum_le_sum fun j _ => by
                  rw [abs_mul]
                  exact mul_le_mul (hvJr j) (abs_coeff_GXH_le hc hx1 _ _) (abs_nonneg _)
                    (by positivity)
            _ = _ := by simp; ring
        · simp
          positivity
      · show |(Gpoly M D x a * Sr _).coeff i| ≤ _
        have := coeff_fpow_mul_le (D : ℝ) (x : ℝ) (by exact_mod_cast hx1) (by positivity)
          (hExp M a) hSr i
        have hV1 : (1 : ℝ) ≤ Vnat M L a := by exact_mod_cast hVn1
        have hJ0 : (0 : ℝ) ≤ Jbox M D := by positivity
        unfold Gpoly
        calc _ ≤ ((D : ℝ) + x - 1) ^ hExp M a * Jbox M D := this
          _ ≤ (Bnd M D x a : ℝ) * Jbox M D := mul_le_mul_of_nonneg_right hBpos hJ0
          _ ≤ _ := by
            nlinarith [mul_nonneg (sub_nonneg.mpr hV1)
              (mul_nonneg hJ0 (by positivity : (0 : ℝ) ≤ Bnd M D x a))]
  · rw [Submodule.span_image, ← LinearEquiv.finrank_eq
      (Submodule.equivMapOfInjective _ (pairMap_injective hD c (Vnat M L a)) _)]
    have hcount := box_count (Amat M L D x a c) (Bnd M D x a) (Jbox M D) hA
    have hE := E_spec (r := rows M L) (V := Vnat M L a) (B := Bnd M D x a) hJ
      (Eexp M L D x a) (by unfold Eexp; rw [hVr])
    have hdim := dim_of_count hJ hcount hE.2
    unfold dimBound
    have := Int.toNat_of_nonneg hE.1
    apply max_le (by positivity)
    omega

/-! ## The scales `k = 2^n` -/

theorem two_pow_add_two_le (d : ℕ) (hd : 4 ≤ d) : 2 ^ (d + 2) ≤ 3 ^ d := by
  induction d, hd using Nat.le_induction with
  | base => norm_num
  | succ m _ ih =>
    calc 2 ^ (m + 1 + 2) = 2 * 2 ^ (m + 2) := by ring
      _ ≤ 2 * 3 ^ m := by omega
      _ ≤ 3 ^ (m + 1) := by rw [pow_succ]; omega

theorem sq_le_two_pow (n : ℕ) (hn : 2 ≤ n) : (n + 6) ^ 2 ≤ 16 * 2 ^ n := by
  induction n, hn using Nat.le_induction with
  | base => norm_num
  | succ m _ ih =>
    rw [show 2 ^ (m + 1) = 2 * 2 ^ m by ring]
    nlinarith

theorem hExp_mul_lt {M a : ℕ} (ha : 0 < a) : hExp M a * a < 2 * M + 2 + a := by
  have haq : (0 : ℚ) < a := by exact_mod_cast ha
  have h := Nat.ceil_lt_add_one (by positivity : (0 : ℚ) ≤ ((2 * M + 2 : ℕ) : ℚ) / a)
  have h2 : ((hExp M a : ℕ) : ℚ) - 1 < ((2 * M + 2 : ℕ) : ℚ) / a := by
    unfold hExp
    linarith
  rw [lt_div_iff₀ haq] at h2
  have : ((hExp M a * a : ℕ) : ℚ) < ((2 * M + 2 + a : ℕ) : ℚ) := by
    push_cast at h2 ⊢
    linarith
  exact_mod_cast this

theorem scale_core {n : ℕ} (hn : 2 ≤ n) :
    n + 6 ≤ Mfam n ∧ n + 6 ≤ afam n ∧ afam n ≤ 2 * (n + 6) ∧
      4 * xfam n < Dfam n ∧ Dfam n < 8 * xfam n := by
  have hℓlo : 2 ^ Nat.log 2 (Dfam n) ≤ Dfam n :=
    Nat.pow_log_le_self 2 (by unfold Dfam; positivity)
  have hℓhi : Dfam n < 2 ^ (Nat.log 2 (Dfam n) + 1) := Nat.lt_pow_succ_log_self (by norm_num) _
  have hdℓ : n + 6 + 2 ≤ Nat.log 2 (Dfam n) :=
    Nat.le_log_of_pow_le (by norm_num) (two_pow_add_two_le (n + 6) (by omega))
  have hℓ2d : Nat.log 2 (Dfam n) < 2 * (n + 6) := by
    by_contra hcon
    have h1 : 2 ^ (2 * (n + 6)) ≤ 2 ^ Nat.log 2 (Dfam n) :=
      Nat.pow_le_pow_right (by norm_num) (by omega)
    have h2 : Dfam n < 4 ^ (n + 6) := Nat.pow_lt_pow_left (by norm_num) (by omega)
    have h3 : (4 : ℕ) ^ (n + 6) = 2 ^ (2 * (n + 6)) := by
      rw [pow_mul]
      norm_num
    omega
  have hx4 : 4 * xfam n = 2 ^ Nat.log 2 (Dfam n) := by
    unfold xfam afam
    rw [show (4 : ℕ) = 2 ^ 2 by norm_num, ← pow_add]
    congr 1
    omega
  have hne : 2 ^ Nat.log 2 (Dfam n) ≠ Dfam n := by
    intro h
    have h2 : 2 ∣ Dfam n := h ▸ dvd_pow_self 2 (by omega)
    unfold Dfam at h2
    have := Nat.Prime.dvd_of_dvd_pow Nat.prime_two h2
    omega
  refine ⟨?_, by unfold afam; omega, by unfold afam; omega, by omega, ?_⟩
  · have hsq := sq_le_two_pow n hn
    have h1 := Nat.le_ceil ((16 * 2 ^ n : ℚ) / (n + 6))
    have h2 : ((n + 6 : ℕ) : ℚ) ≤ (16 * 2 ^ n : ℚ) / (n + 6) := by
      rw [le_div_iff₀ (by positivity)]
      have : (((n + 6) ^ 2 : ℕ) : ℚ) ≤ ((16 * 2 ^ n : ℕ) : ℚ) := by exact_mod_cast hsq
      push_cast at this ⊢
      nlinarith
    have : ((n + 6 : ℕ) : ℚ) ≤ (Mfam n : ℚ) := h2.trans h1
    exact_mod_cast this
  · have : 8 * xfam n = 2 ^ (Nat.log 2 (Dfam n) + 1) := by
      rw [pow_succ, ← hx4]
      ring
    omega

theorem scale_hyp {n : ℕ} (hn : 2 ≤ n) : Hyp (Mfam n) (Lfam n) (Dfam n) (xfam n) (afam n) := by
  obtain ⟨hM, ha, -, h4, h8⟩ := scale_core hn
  have hlo := two_mul_add_two_le_mul_hExp (M := Mfam n) (a := afam n) (by omega)
  have hup := hExp_mul_lt (M := Mfam n) (a := afam n) (by omega)
  have hD : 0 < Dfam n := by
    unfold Dfam
    positivity
  have hDr : (0 : ℝ) < Dfam n := by exact_mod_cast hD
  have h1 : 1 ≤ hExp (Mfam n) (afam n) := Nat.pos_of_ne_zero fun h0 => by
    rw [h0, mul_zero] at hlo
    omega
  have h6 : 6 * hExp (Mfam n) (afam n) < 2 * Mfam n + 8 := by
    have e1 : ((hExp (Mfam n) (afam n) * afam n : ℕ) : ℤ) <
        ((2 * Mfam n + 2 + afam n : ℕ) : ℤ) := by exact_mod_cast hup
    have e2 : (6 : ℤ) ≤ afam n := by exact_mod_cast (by omega : 6 ≤ afam n)
    have e3 : (1 : ℤ) ≤ hExp (Mfam n) (afam n) := by exact_mod_cast h1
    push_cast at e1
    have : ((6 * hExp (Mfam n) (afam n) : ℕ) : ℤ) < ((2 * Mfam n + 8 : ℕ) : ℤ) := by
      push_cast
      nlinarith [mul_nonneg (sub_nonneg.mpr e2) (sub_nonneg.mpr e3)]
    exact_mod_cast this
  refine ⟨by omega, by unfold Lfam; omega, hD, by unfold xfam; positivity, by omega, rfl,
    ?_, ?_, ?_⟩
  · unfold qpt
    rw [lt_div_iff₀ hDr]
    have : ((Dfam n : ℕ) : ℝ) < ((8 * xfam n : ℕ) : ℝ) := by exact_mod_cast h8
    push_cast at this
    linarith
  · unfold qpt
    rw [div_lt_iff₀ hDr]
    have : ((4 * xfam n : ℕ) : ℝ) < ((Dfam n : ℕ) : ℝ) := by exact_mod_cast h4
    push_cast at this
    linarith
  · unfold Vdim Lfam
    omega

theorem scale_h {n : ℕ} (hn : 2 ≤ n) : hExp (Mfam n) (afam n) * (n + 6) ≤ 6 * Mfam n := by
  obtain ⟨hM, ha, ha2, -, -⟩ := scale_core hn
  have hup := hExp_mul_lt (M := Mfam n) (a := afam n) (by omega)
  have := Nat.mul_le_mul_left (hExp (Mfam n) (afam n)) ha
  omega

theorem scale_VB {n : ℕ} (hn : 2 ≤ n) :
    2 * Vnat (Mfam n) (Lfam n) (afam n) * Bnd (Mfam n) (Dfam n) (xfam n) (afam n) + 1 ≤
      3 ^ (15 * Mfam n) := by
  obtain ⟨hM, -, -, h4, -⟩ := scale_core hn
  have hhd := scale_h hn
  have hV : Vnat (Mfam n) (Lfam n) (afam n) ≤ Mfam n := by
    unfold Vnat Lfam
    omega
  have hDx : Dfam n + xfam n - 1 ≤ 3 ^ (n + 6 + 1) := by
    have : Dfam n = 3 ^ (n + 6) := rfl
    rw [pow_succ]
    omega
  have hB : Bnd (Mfam n) (Dfam n) (xfam n) (afam n) ≤
      2 ^ (Mfam n - 1) * 3 ^ ((n + 6 + 1) * hExp (Mfam n) (afam n)) := by
    unfold Bnd
    rw [pow_mul]
    exact Nat.mul_le_mul_left _ (Nat.pow_le_pow_left hDx _)
  have h2 : 2 * 2 ^ (Mfam n - 1) = 2 ^ Mfam n := by
    rw [← pow_succ']
    congr 1
    omega
  have h23 : 2 ^ Mfam n ≤ 3 ^ Mfam n := Nat.pow_le_pow_left (by norm_num) _
  have hM3 : Mfam n + 1 ≤ 3 ^ Mfam n := Nat.lt_pow_self (by norm_num)
  have hY : 1 ≤ 3 ^ Mfam n * 3 ^ ((n + 6 + 1) * hExp (Mfam n) (afam n)) :=
    Nat.one_le_iff_ne_zero.mpr (by positivity)
  have hexp : 2 * Mfam n + (n + 6 + 1) * hExp (Mfam n) (afam n) ≤ 15 * Mfam n := by
    have e : (n + 6 + 1) * hExp (Mfam n) (afam n) =
        hExp (Mfam n) (afam n) * (n + 6) + hExp (Mfam n) (afam n) := by ring
    have : hExp (Mfam n) (afam n) ≤ hExp (Mfam n) (afam n) * (n + 6) :=
      Nat.le_mul_of_pos_right _ (by omega)
    omega
  calc 2 * Vnat (Mfam n) (Lfam n) (afam n) * Bnd (Mfam n) (Dfam n) (xfam n) (afam n) + 1 ≤
        2 * Mfam n * (2 ^ (Mfam n - 1) * 3 ^ ((n + 6 + 1) * hExp (Mfam n) (afam n))) + 1 := by
        gcongr
    _ = Mfam n * 2 ^ Mfam n * 3 ^ ((n + 6 + 1) * hExp (Mfam n) (afam n)) + 1 := by
        rw [← h2]
        ring
    _ ≤ Mfam n * 3 ^ Mfam n * 3 ^ ((n + 6 + 1) * hExp (Mfam n) (afam n)) +
          3 ^ Mfam n * 3 ^ ((n + 6 + 1) * hExp (Mfam n) (afam n)) :=
        add_le_add (Nat.mul_le_mul_right _ (Nat.mul_le_mul_left _ h23)) hY
    _ = (Mfam n + 1) * 3 ^ Mfam n * 3 ^ ((n + 6 + 1) * hExp (Mfam n) (afam n)) := by ring
    _ ≤ 3 ^ Mfam n * 3 ^ Mfam n * 3 ^ ((n + 6 + 1) * hExp (Mfam n) (afam n)) :=
        Nat.mul_le_mul_right _ (Nat.mul_le_mul_right _ hM3)
    _ = 3 ^ (2 * Mfam n + (n + 6 + 1) * hExp (Mfam n) (afam n)) := by
        rw [pow_add, two_mul, pow_add]
    _ ≤ 3 ^ (15 * Mfam n) := Nat.pow_le_pow_right (by norm_num) hexp

theorem scale_Vr {n : ℕ} (hn : 2 ≤ n) :
    (Vdim (Mfam n) (Lfam n) (afam n) : ℝ) = (Vnat (Mfam n) (Lfam n) (afam n) : ℝ) := by
  obtain ⟨hVn, -, -⟩ := Vnat_spec (scale_hyp hn).2.2.2.2.2.2.2.2
  rw [← hVn]
  push_cast
  ring

theorem scale_E {n : ℕ} (hn : 2 ≤ n) :
    (Eexp (Mfam n) (Lfam n) (Dfam n) (xfam n) (afam n) : ℝ) ≤ 120 * Mfam n / ((n : ℝ) + 6) := by
  obtain ⟨hM, -, -, -, -⟩ := scale_core hn
  have hVB := scale_VB hn
  have hVr := scale_Vr hn
  have hJ : (Jbox (Mfam n) (Dfam n) : ℝ) = (3 : ℝ) ^ ((n + 6) * (Mfam n / 4)) := by
    unfold Jbox Dfam
    push_cast
    rw [pow_mul]
  have hlog3 : 0 < Real.log 3 := Real.log_pos (by norm_num)
  have hq4 : (Mfam n : ℝ) ≤ 8 * ((Mfam n / 4 : ℕ) : ℝ) := by
    have : Mfam n ≤ 8 * (Mfam n / 4) := by omega
    exact_mod_cast this
  have hq0 : (0 : ℝ) < ((Mfam n / 4 : ℕ) : ℝ) := by
    have : 0 < Mfam n / 4 := by omega
    exact_mod_cast this
  have hden : ((n : ℝ) + 6) * ((Mfam n / 4 : ℕ) : ℝ) * Real.log 3 ≤
      Real.log ((Jbox (Mfam n) (Dfam n) : ℝ) + 1) := by
    calc _ = Real.log ((Jbox (Mfam n) (Dfam n) : ℝ)) := by
          rw [hJ, Real.log_pow]
          push_cast
          ring
      _ ≤ _ := Real.log_le_log (by rw [hJ]; positivity) (by linarith)
  have hden0 : 0 < ((n : ℝ) + 6) * ((Mfam n / 4 : ℕ) : ℝ) * Real.log 3 := by positivity
  have hnum : (rows (Mfam n) (Lfam n) : ℝ) *
      Real.log (2 * (Vnat (Mfam n) (Lfam n) (afam n) : ℝ) *
        (Bnd (Mfam n) (Dfam n) (xfam n) (afam n) : ℝ) + 1) ≤
      (Mfam n : ℝ) * (15 * Mfam n * Real.log 3) := by
    have hr : (rows (Mfam n) (Lfam n) : ℝ) ≤ Mfam n := by
      have : rows (Mfam n) (Lfam n) ≤ Mfam n := by
        unfold rows
        omega
      exact_mod_cast this
    have hl : Real.log (2 * (Vnat (Mfam n) (Lfam n) (afam n) : ℝ) *
        (Bnd (Mfam n) (Dfam n) (xfam n) (afam n) : ℝ) + 1) ≤ 15 * Mfam n * Real.log 3 := by
      have : ((2 * Vnat (Mfam n) (Lfam n) (afam n) * Bnd (Mfam n) (Dfam n) (xfam n) (afam n) + 1 :
          ℕ) : ℝ) ≤ ((3 ^ (15 * Mfam n) : ℕ) : ℝ) := by exact_mod_cast hVB
      push_cast at this
      calc _ ≤ Real.log ((3 : ℝ) ^ (15 * Mfam n)) := Real.log_le_log (by positivity) this
        _ = _ := by
          rw [Real.log_pow]
          push_cast
          ring
    have hl0 : 0 ≤ Real.log (2 * (Vnat (Mfam n) (Lfam n) (afam n) : ℝ) *
        (Bnd (Mfam n) (Dfam n) (xfam n) (afam n) : ℝ) + 1) := by
      apply Real.log_nonneg
      have : (0 : ℝ) ≤ 2 * (Vnat (Mfam n) (Lfam n) (afam n) : ℝ) *
          (Bnd (Mfam n) (Dfam n) (xfam n) (afam n) : ℝ) := by positivity
      linarith
    exact mul_le_mul hr hl hl0 (by positivity)
  calc (Eexp (Mfam n) (Lfam n) (Dfam n) (xfam n) (afam n) : ℝ) ≤
        (rows (Mfam n) (Lfam n) : ℝ) * Real.log (2 * (Vdim (Mfam n) (Lfam n) (afam n) : ℝ) *
          (Bnd (Mfam n) (Dfam n) (xfam n) (afam n) : ℝ) + 1) /
          Real.log ((Jbox (Mfam n) (Dfam n) : ℝ) + 1) := Int.floor_le _
    _ ≤ (Mfam n : ℝ) * (15 * Mfam n * Real.log 3) /
          (((n : ℝ) + 6) * ((Mfam n / 4 : ℕ) : ℝ) * Real.log 3) := by
        rw [hVr]
        exact div_le_div₀ (by positivity) hnum hden0 hden
    _ ≤ 120 * Mfam n / ((n : ℝ) + 6) := by
        rw [div_le_div_iff₀ hden0 (by positivity)]
        nlinarith [mul_nonneg (mul_nonneg (mul_nonneg (Nat.cast_nonneg (Mfam n) : (0 : ℝ) ≤ Mfam n)
          (by positivity : (0 : ℝ) ≤ (n : ℝ) + 6)) hlog3.le) (sub_nonneg.mpr hq4)]

theorem scale_dim {n : ℕ} (hn : 2 ≤ n) :
    |(dimBound (Mfam n) (Lfam n) (Dfam n) (xfam n) (afam n) : ℝ) -
        (2 * (Lfam n : ℝ) + 2 - Mfam n)| ≤ 126 * ((Mfam n : ℝ) / ((n : ℝ) + 6)) := by
  have hyp := scale_hyp hn
  have hE := scale_E hn
  have hhd := scale_h hn
  have hVr := scale_Vr hn
  have hJ : 1 ≤ Jbox (Mfam n) (Dfam n) := Nat.one_le_pow _ _ hyp.2.2.1
  have hE0 := (E_spec (r := rows (Mfam n) (Lfam n)) (V := Vnat (Mfam n) (Lfam n) (afam n))
    (B := Bnd (Mfam n) (Dfam n) (xfam n) (afam n)) hJ
    (Eexp (Mfam n) (Lfam n) (Dfam n) (xfam n) (afam n)) (by unfold Eexp; rw [hVr])).1
  have hLM := hyp.2.1
  have hint : |dimBound (Mfam n) (Lfam n) (Dfam n) (xfam n) (afam n) -
      (2 * (Lfam n : ℤ) + 2 - Mfam n)| ≤
      (hExp (Mfam n) (afam n) : ℤ) + Eexp (Mfam n) (Lfam n) (Dfam n) (xfam n) (afam n) := by
    unfold dimBound
    have hrows : (rows (Mfam n) (Lfam n) : ℤ) = Mfam n - Lfam n - 1 := by
      unfold rows
      omega
    have hY : (0 : ℤ) ≤ 2 * (Lfam n : ℤ) + 2 - Mfam n := by
      unfold Lfam
      omega
    have hVd : Vdim (Mfam n) (Lfam n) (afam n) =
        (Lfam n : ℤ) - hExp (Mfam n) (afam n) + 1 := rfl
    rw [abs_le]
    constructor
    · have := le_max_right 0 (Vdim (Mfam n) (Lfam n) (afam n) - rows (Mfam n) (Lfam n) -
        Eexp (Mfam n) (Lfam n) (Dfam n) (xfam n) (afam n))
      omega
    · have : max 0 (Vdim (Mfam n) (Lfam n) (afam n) - rows (Mfam n) (Lfam n) -
          Eexp (Mfam n) (Lfam n) (Dfam n) (xfam n) (afam n)) ≤ 2 * (Lfam n : ℤ) + 2 - Mfam n :=
        max_le hY (by omega)
      omega
  have hreal : |(dimBound (Mfam n) (Lfam n) (Dfam n) (xfam n) (afam n) : ℝ) -
      (2 * (Lfam n : ℝ) + 2 - Mfam n)| ≤
      (hExp (Mfam n) (afam n) : ℝ) + (Eexp (Mfam n) (Lfam n) (Dfam n) (xfam n) (afam n) : ℝ) := by
    exact_mod_cast hint
  have hh : (hExp (Mfam n) (afam n) : ℝ) ≤ 6 * Mfam n / ((n : ℝ) + 6) := by
    rw [le_div_iff₀ (by positivity)]
    exact_mod_cast hhd
  calc _ ≤ _ := hreal
    _ ≤ 6 * Mfam n / ((n : ℝ) + 6) + 120 * Mfam n / ((n : ℝ) + 6) := add_le_add hh hE
    _ = 126 * ((Mfam n : ℝ) / ((n : ℝ) + 6)) := by ring

theorem three_pow_le_exp (k : ℕ) : (3 : ℝ) ^ k ≤ Real.exp (2 * k) := by
  rw [show (2 : ℝ) * k = k * 2 by ring, Real.exp_nat_mul]
  exact pow_le_pow_left₀ (by norm_num) (by linarith [Real.add_one_le_exp 2]) k

theorem scale_J (n : ℕ) : (Jbox (Mfam n) (Dfam n) : ℝ) ≤ (Dfam n : ℝ) ^ ((Mfam n : ℝ) / 4) := by
  unfold Jbox
  push_cast
  rw [← Real.rpow_natCast]
  apply Real.rpow_le_rpow_of_exponent_le
  · unfold Dfam
    push_cast
    exact one_le_pow₀ (by norm_num)
  · exact Nat.cast_div_le.trans_eq (by norm_num)

theorem scale_VJB {n : ℕ} (hn : 2 ≤ n) :
    (Vdim (Mfam n) (Lfam n) (afam n) : ℝ) * (Jbox (Mfam n) (Dfam n) : ℝ) *
        (Bnd (Mfam n) (Dfam n) (xfam n) (afam n) : ℝ) ≤
      (Dfam n : ℝ) ^ ((Mfam n : ℝ) / 4) * Real.exp (30 * Mfam n) := by
  have hVB := scale_VB hn
  have hVr := scale_Vr hn
  have hVB' : (Vnat (Mfam n) (Lfam n) (afam n) : ℝ) * (Bnd (Mfam n) (Dfam n) (xfam n) (afam n) : ℝ) ≤
      (3 : ℝ) ^ (15 * Mfam n) := by
    have : Vnat (Mfam n) (Lfam n) (afam n) * Bnd (Mfam n) (Dfam n) (xfam n) (afam n) ≤
        3 ^ (15 * Mfam n) := le_trans (by rw [mul_assoc]; omega) hVB
    exact_mod_cast this
  have h3 : (3 : ℝ) ^ (15 * Mfam n) ≤ Real.exp (30 * Mfam n) :=
    (three_pow_le_exp _).trans_eq (by push_cast; ring_nf)
  calc (Vdim (Mfam n) (Lfam n) (afam n) : ℝ) * (Jbox (Mfam n) (Dfam n) : ℝ) *
        (Bnd (Mfam n) (Dfam n) (xfam n) (afam n) : ℝ) =
        (Jbox (Mfam n) (Dfam n) : ℝ) * ((Vnat (Mfam n) (Lfam n) (afam n) : ℝ) *
          (Bnd (Mfam n) (Dfam n) (xfam n) (afam n) : ℝ)) := by rw [hVr]; ring
    _ ≤ (Dfam n : ℝ) ^ ((Mfam n : ℝ) / 4) * Real.exp (30 * Mfam n) :=
        mul_le_mul (scale_J n) (hVB'.trans h3) (by positivity) (by positivity)

/-! ## The normalization by `c_(L+1)` -/

theorem scaled_family {M L D x a : ℕ} {c : ℕ → ℕ} (hc : IsWord M c) (hL : L + 2 ≤ M)
    {S : Set (ℝ[X] × ℝ[X])} (hS : SpanningFamily M L D x a c S) {T : ℝ}
    (hT : (2 : ℝ) ^ (L + 1) *
      ((Vdim M L a : ℝ) * (Jbox M D : ℝ) * (Bnd M D x a : ℝ)) ≤ T) :
    ScaledFamily L c S T := by
  have hk1 : (1 : ℝ) ≤ c (L + 1) := by exact_mod_cast (word_le hc (L + 1) (by omega)).2
  have hk2 : (c (L + 1) : ℝ) ≤ 2 ^ (L + 1) := by exact_mod_cast (word_le hc (L + 1) (by omega)).1
  have hk0 : (c (L + 1) : ℝ) ≠ 0 := by positivity
  refine ⟨?_, ?_, ?_⟩
  · rintro _ ⟨R, hR, rfl⟩ j hj
    obtain ⟨⟨A, Bz, hAB⟩, -⟩ := hS.1 R hR
    refine ⟨(c (L + 1 - j) : ℤ) * Bz.coeff j, ?_⟩
    have hc' : (c (L + 1 - j) : ℝ) ≠ 0 := by
      have := (word_le hc (L + 1 - j) (by omega)).2
      have : (1 : ℝ) ≤ c (L + 1 - j) := by exact_mod_cast this
      positivity
    rw [hAB]
    simp only [Prod.smul_snd, smul_eq_C_mul, coeff_C_mul, coeff_map, betaCoef, eq_intCast]
    push_cast
    field_simp
  · apply le_antisymm
    · rw [Submodule.span_le]
      rintro _ ⟨R, hR, rfl⟩
      exact Submodule.smul_mem _ _ (Submodule.subset_span hR)
    · rw [Submodule.span_le]
      intro R hR
      have : R = (c (L + 1) : ℝ)⁻¹ • ((c (L + 1) : ℝ) • R) := by
        rw [smul_smul, inv_mul_cancel₀ hk0, one_smul]
      rw [this]
      exact Submodule.smul_mem _ _ (Submodule.subset_span ⟨R, hR, rfl⟩)
  · rintro _ ⟨R, hR, rfl⟩ i
    obtain ⟨-, -, -, hH⟩ := hS.1 R hR
    obtain ⟨h1, h2⟩ := hH i
    have hk : (0 : ℝ) ≤ c (L + 1) := by positivity
    simp only [Prod.smul_fst, Prod.smul_snd, smul_eq_C_mul, coeff_C_mul, abs_mul,
      abs_of_nonneg hk]
    exact ⟨(mul_le_mul hk2 h1 (abs_nonneg _) (by positivity)).trans hT,
      (mul_le_mul hk2 h2 (abs_nonneg _) (by positivity)).trans hT⟩

theorem scale_scaled_bound {n : ℕ} (hn : 2 ≤ n) :
    (2 : ℝ) ^ (Lfam n + 1) * ((Vdim (Mfam n) (Lfam n) (afam n) : ℝ) *
      (Jbox (Mfam n) (Dfam n) : ℝ) * (Bnd (Mfam n) (Dfam n) (xfam n) (afam n) : ℝ)) ≤
      (Dfam n : ℝ) ^ ((Mfam n : ℝ) / 4) * Real.exp (32 * Mfam n) := by
  have hyp := scale_hyp hn
  have hLM := hyp.2.1
  have h0 : (0 : ℝ) ≤ (Vdim (Mfam n) (Lfam n) (afam n) : ℝ) := by
    have := hyp.2.2.2.2.2.2.2.2
    exact_mod_cast this.le
  have h2 : (2 : ℝ) ^ (Lfam n + 1) ≤ Real.exp (2 * Mfam n) :=
    calc (2 : ℝ) ^ (Lfam n + 1) ≤ 3 ^ (Lfam n + 1) := pow_le_pow_left₀ (by norm_num) (by norm_num) _
      _ ≤ 3 ^ Mfam n := pow_le_pow_right₀ (by norm_num) (by omega)
      _ ≤ Real.exp (2 * Mfam n) := three_pow_le_exp _
  calc _ ≤ Real.exp (2 * Mfam n) *
        ((Dfam n : ℝ) ^ ((Mfam n : ℝ) / 4) * Real.exp (30 * Mfam n)) :=
        mul_le_mul h2 (scale_VJB hn) (by positivity) (by positivity)
    _ = (Dfam n : ℝ) ^ ((Mfam n : ℝ) / 4) * Real.exp (32 * Mfam n) := by
        rw [mul_left_comm, ← Real.exp_add]
        ring_nf

/-! ## The claim -/

theorem claim : statement := by
  refine ⟨fun M L D x a hyp c hc => ⟨spanning_exists hyp hc, relativeParts hyp c⟩,
    (eventually_ge_atTop 2).mono fun n hn => scale_hyp hn, ?_,
    ⟨30, (eventually_ge_atTop 2).mono fun n hn => scale_VJB hn⟩,
    ⟨32, (eventually_ge_atTop 2).mono fun n hn c hc => ?_⟩⟩
  · refine IsBigO.of_bound 126 ((eventually_ge_atTop 2).mono fun n hn => ?_)
    rw [Real.norm_eq_abs, Real.norm_eq_abs,
      abs_of_nonneg (show (0 : ℝ) ≤ (Mfam n : ℝ) / ((n : ℝ) + 6) by positivity)]
    exact scale_dim hn
  · obtain ⟨S, hS⟩ := spanning_exists (scale_hyp hn) hc
    have hL : Lfam n + 2 ≤ Mfam n := by
      have := (scale_core hn).1
      unfold Lfam
      omega
    exact ⟨S, hS, scaled_family hc hL hS (scale_scaled_bound hn)⟩

end

end Collatz.L749
