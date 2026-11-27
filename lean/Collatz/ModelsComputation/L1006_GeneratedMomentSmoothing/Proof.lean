/-
Collatz/ModelsComputation/L1006_GeneratedMomentSmoothing/Proof.lean -- proof of
claim L1006.

Wiki claim: wiki/theory/models_computation/L1006_generated_moment_smoothing (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* The paired law: `p(b)` sums to one (`hasSum_pairLaw`), and its residue
  classes modulo three carry the masses `17/49, 12/49, 20/49`
  (`hasSum_class0/1/2`), whose squares sum to `17/49`
  (`classMass_sq_sum`). Jensen for countable weights (`jensen_tsum`) and
  unit-dilation invariance (`sum_opW`) give the weighted moment bound
  `sum_s (sum_b w_b g(s 2^(-b)))^p ≤ P^p sum_s g^p` (`sum_opW_pow_le`).
* The nine lifts: the units modulo `3^(m+2)` are the lifts `s + l 3^m`,
  `l < 9`, of the units modulo `3^m` (`liftEquiv`, `sum_lifts`). At a lift,
  `phi` of the phase is `7/8 + Re(eps_b zeta^(t_b l))/8` with `zeta` a
  primitive ninth root of unity and `t_b ∈ {1, 5, 7}` fixed by `b mod 3`
  (`phi_lift`, via `2^(-b) mod 9` in `invPowVal_mod9`), so
  `K_(m+2)[phi f] = (7/8) A + (1/8) B_l` with
  `B_l = Re sum_h zeta^(t_h l) Y_h` (`opK_lift`, `branchC_eq`).
* The exact nine-lift identities (FM13): `sum_l B_l = 0` and
  `sum_l B_l^2 = (9/2) sum_h |Y_h|^2` (`nine_lift_sum`, `nine_lift_sq`),
  with `|Y_h| ≤ beta_h`, the class average (`norm_classAmp_le`).
* (FM11): the binomial expansion with `|B| ≤ A` bounds every branch count
  `k ≥ 2` by the quadratic one (`branch_bound`, `branchW_eq`), the linear
  term vanishes, and the all-zero term is paid by Jensen.
* (PQ4)-(PQ5): Hölder with exponents `p/(p-2)`, `p/2` (`holder_sum`) and the
  class Jensen bound give
  `sum_s A^(p-2) beta_h^2 ≤ sigma^(1-2/p) P_h^2 R` (`class_holder`); summing
  the classes gives the constant `(9/2)(17/49) = 153/98`
  (`operatorInequality_holds`).
* The conditional consequence: the field is positive and at most one
  (`field_pos`, `field_le_one`); with `sigma ≤ 3/5` the rational
  comparison `rate_bound` gives `R_(m+2) ≤ (31/32) R_m` (`moment_step`),
  hence `moment_decay` and the pointwise decay `field_decay`.
* (H) through L1171, proved here: the joint law is the size transform of
  the reached coefficients `c_j` of the prefix recursion
  (`hasSum_words`, `jointLaw_eq`); the paired Cauchy-Schwarz comparison
  merges the two height-three words and charges the phase at every output
  height (`coef_two_step`, `pair_step`, the unmarked comparison (8.8)), and
  a potential argument along the field's own recursion (`Gf_rec`,
  `phase_eq`, `potential`) bounds the terminal energy by `4/3` times the
  field at `2 xi` (`energy_bound`). A height cutoff at `5n + 1` with
  Cauchy-Schwarz on the head and the Chernoff tail
  `P(A_n > H) ≤ 2^n (3/4)^H` (`tail_bound`) give (H)
  (`jointMixingH_of_fieldDecay`), as in L1168's criterion.
-/
import Collatz.ModelsComputation.L1006_GeneratedMomentSmoothing.Statement

namespace Collatz.L1006

open Real Finset

/-! ### The paired height law -/

theorem pairLaw_nonneg (b : ℕ) : 0 ≤ pairLaw b := by
  unfold pairLaw
  split_ifs with h
  · have : (2 : ℝ) ≤ b := by exact_mod_cast h
    exact div_nonneg (by linarith) (by positivity)
  · exact le_refl _

theorem pairLaw_le_one (b : ℕ) : pairLaw b ≤ 1 := by
  unfold pairLaw
  split_ifs with h
  · rw [div_le_one (by positivity)]
    have h1 : (b : ℝ) < 2 ^ b := by exact_mod_cast Nat.lt_two_pow_self
    linarith
  · norm_num

theorem pairLaw_add_two (j : ℕ) :
    pairLaw (j + 2) = (1 / 4) * ((j : ℝ) * (1 / 2) ^ j + (1 / 2) ^ j) := by
  unfold pairLaw
  rw [if_pos (by omega)]
  push_cast
  rw [pow_add]
  simp only [one_div, inv_pow]
  field_simp
  ring

theorem hasSum_pairLaw : HasSum pairLaw 1 := by
  rw [← hasSum_nat_add_iff' 2]
  have h0 : pairLaw 0 = 0 := by simp [pairLaw]
  have h1 : pairLaw 1 = 0 := by simp [pairLaw]
  simp only [Finset.sum_range_succ, Finset.sum_range_zero, h0, h1, add_zero, sub_zero]
  have hg := hasSum_geometric_of_lt_one (r := (1 / 2 : ℝ)) (by norm_num) (by norm_num)
  have hc := hasSum_coe_mul_geometric_of_norm_lt_one (𝕜 := ℝ) (r := 1 / 2) (by norm_num)
  have := ((hc.add hg).mul_left (1 / 4))
  convert this using 1
  · funext j
    rw [pairLaw_add_two]
  · norm_num

theorem summable_pairLaw : Summable pairLaw := hasSum_pairLaw.summable

theorem tsum_pairLaw : ∑' b, pairLaw b = 1 := hasSum_pairLaw.tsum_eq

/-- The mass of the paired height law on the residue class `h` modulo three. -/
noncomputable def classMass (h : ℕ) : ℝ :=
  ∑' b : ℕ, if b % 3 = h then pairLaw b else 0

theorem summable_class (h : ℕ) : Summable fun b : ℕ => if b % 3 = h then pairLaw b else 0 :=
  summable_pairLaw.of_nonneg_of_le
    (fun b => by split_ifs <;> simp [pairLaw_nonneg])
    (fun b => by split_ifs <;> simp [pairLaw_nonneg])

/-- Reindex a residue class `b = 3 j + c`. -/
theorem hasSum_class_of (h c : ℕ) (hc : c % 3 = h)
    (hz : ∀ b, b % 3 = h → b < c → pairLaw b = 0) (v : ℝ)
    (hv : HasSum (fun j : ℕ => pairLaw (3 * j + c)) v) :
    HasSum (fun b : ℕ => if b % 3 = h then pairLaw b else 0) v := by
  have hinj : Function.Injective fun j : ℕ => 3 * j + c := by
    intro x y hxy
    simp only at hxy
    omega
  rw [← hinj.hasSum_iff]
  · convert hv using 1
    funext j
    simp only [Function.comp, if_pos (show (3 * j + c) % 3 = h by omega)]
  · intro b hb
    split_ifs with hbh
    · by_cases hbc : b < c
      · exact hz b hbh hbc
      · exact absurd ⟨(b - c) / 3, by simp only; omega⟩ hb
    · rfl

theorem hasSum_class0 : HasSum (fun b : ℕ => if b % 3 = 0 then pairLaw b else 0) (17 / 49) := by
  apply hasSum_class_of 0 3 (by norm_num)
  · intro b hb hbc
    have : b = 0 := by omega
    subst this
    simp [pairLaw]
  · have hg := hasSum_geometric_of_lt_one (r := (1 / 8 : ℝ)) (by norm_num) (by norm_num)
    have hc := hasSum_coe_mul_geometric_of_norm_lt_one (𝕜 := ℝ) (r := 1 / 8) (by norm_num)
    have := ((hc.mul_left 3).add (hg.mul_left 2)).mul_left (1 / 8)
    convert this using 1
    · funext j
      unfold pairLaw
      rw [if_pos (by omega)]
      push_cast
      rw [pow_add, pow_mul]
      simp only [one_div, inv_pow]
      field_simp
      ring
    · norm_num

theorem hasSum_class1 : HasSum (fun b : ℕ => if b % 3 = 1 then pairLaw b else 0) (12 / 49) := by
  apply hasSum_class_of 1 4 (by norm_num)
  · intro b hb hbc
    have : b = 1 := by omega
    subst this
    simp [pairLaw]
  · have hg := hasSum_geometric_of_lt_one (r := (1 / 8 : ℝ)) (by norm_num) (by norm_num)
    have hc := hasSum_coe_mul_geometric_of_norm_lt_one (𝕜 := ℝ) (r := 1 / 8) (by norm_num)
    have := ((hc.mul_left 3).add (hg.mul_left 3)).mul_left (1 / 16)
    convert this using 1
    · funext j
      unfold pairLaw
      rw [if_pos (by omega)]
      push_cast
      rw [pow_add, pow_mul]
      simp only [one_div, inv_pow]
      field_simp
      ring
    · norm_num

theorem hasSum_class2 : HasSum (fun b : ℕ => if b % 3 = 2 then pairLaw b else 0) (20 / 49) := by
  apply hasSum_class_of 2 2 (by norm_num)
  · intro b hb hbc
    omega
  · have hg := hasSum_geometric_of_lt_one (r := (1 / 8 : ℝ)) (by norm_num) (by norm_num)
    have hc := hasSum_coe_mul_geometric_of_norm_lt_one (𝕜 := ℝ) (r := 1 / 8) (by norm_num)
    have := ((hc.mul_left 3).add (hg.mul_left 1)).mul_left (1 / 4)
    convert this using 1
    · funext j
      unfold pairLaw
      rw [if_pos (by omega)]
      push_cast
      rw [pow_add, pow_mul]
      simp only [one_div, inv_pow]
      field_simp
      ring
    · norm_num

theorem classMass_sq_sum :
    classMass 0 ^ 2 + classMass 1 ^ 2 + classMass 2 ^ 2 = 17 / 49 := by
  rw [classMass, classMass, classMass, hasSum_class0.tsum_eq, hasSum_class1.tsum_eq,
    hasSum_class2.tsum_eq]
  norm_num

theorem classMass_pos (h : ℕ) (hh : h < 3) : 0 < classMass h := by
  interval_cases h
  · rw [classMass, hasSum_class0.tsum_eq]; norm_num
  · rw [classMass, hasSum_class1.tsum_eq]; norm_num
  · rw [classMass, hasSum_class2.tsum_eq]; norm_num

/-! ### Jensen for countable weights -/

/-- The tangent-line inequality for `x ↦ x^p`. -/
theorem pow_tangent (p : ℕ) {x μ : ℝ} (hx : 0 ≤ x) (hμ : 0 ≤ μ) :
    μ ^ p + p * μ ^ (p - 1) * (x - μ) ≤ x ^ p := by
  rcases Nat.eq_zero_or_pos p with rfl | hp
  · simp
  rcases hμ.eq_or_lt with rfl | hμ'
  · rcases Nat.lt_or_ge p 2 with hp1 | hp2
    · obtain rfl : p = 1 := by omega
      simp
    · rw [zero_pow hp.ne', zero_pow (by omega)]
      simp only [mul_zero, zero_mul, zero_add]
      positivity
  · have hb := one_add_mul_le_pow (a := (x - μ) / μ) (by
      have : 0 ≤ x / μ := div_nonneg hx hμ
      rw [sub_div, div_self hμ'.ne']
      linarith) p
    have hx' : x = μ * (1 + (x - μ) / μ) := by field_simp; ring
    have hp' : μ ^ p = μ * μ ^ (p - 1) := by
      rw [← pow_succ', Nat.sub_add_cancel hp]
    calc μ ^ p + p * μ ^ (p - 1) * (x - μ)
        = μ ^ p * (1 + p * ((x - μ) / μ)) := by
          rw [hp']
          field_simp
      _ ≤ μ ^ p * (1 + (x - μ) / μ) ^ p :=
          mul_le_mul_of_nonneg_left hb (by positivity)
      _ = x ^ p := by
          conv_rhs => rw [hx']
          rw [mul_pow]

/-- Jensen's inequality for a countable family of weights of total mass `P`. -/
theorem jensen_tsum (p : ℕ) (hp : 1 ≤ p) {w x : ℕ → ℝ} {P M : ℝ} (hw0 : ∀ b, 0 ≤ w b)
    (hw : HasSum w P) (hPpos : 0 < P) (hx0 : ∀ b, 0 ≤ x b) (hxM : ∀ b, x b ≤ M) :
    (∑' b, w b * x b) ^ p ≤ P ^ (p - 1) * ∑' b, w b * x b ^ p := by
  have hM : 0 ≤ M := (hx0 0).trans (hxM 0)
  have hs1 : Summable fun b => w b * x b :=
    (hw.summable.mul_right M).of_nonneg_of_le (fun b => mul_nonneg (hw0 b) (hx0 b))
      (fun b => mul_le_mul_of_nonneg_left (hxM b) (hw0 b))
  have hsp : Summable fun b => w b * x b ^ p :=
    (hw.summable.mul_right (M ^ p)).of_nonneg_of_le
      (fun b => mul_nonneg (hw0 b) (pow_nonneg (hx0 b) p))
      (fun b => mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (hx0 b) (hxM b) p) (hw0 b))
  set S := ∑' b, w b * x b
  have hS : 0 ≤ S := tsum_nonneg fun b => mul_nonneg (hw0 b) (hx0 b)
  set μ := S / P
  have hμ : 0 ≤ μ := div_nonneg hS hPpos.le
  have key : ∀ b, w b * (μ ^ p + p * μ ^ (p - 1) * (x b - μ)) ≤ w b * x b ^ p :=
    fun b => mul_le_mul_of_nonneg_left (pow_tangent p (hx0 b) hμ) (hw0 b)
  have hfun : (fun b => w b * (μ ^ p + p * μ ^ (p - 1) * (x b - μ))) =
      fun b => w b * (μ ^ p - p * μ ^ (p - 1) * μ) + (p * μ ^ (p - 1)) * (w b * x b) := by
    funext b; ring
  have hsum : ∑' b, w b * (μ ^ p + p * μ ^ (p - 1) * (x b - μ)) = P * μ ^ p := by
    rw [hfun, Summable.tsum_add (hw.summable.mul_right _) (hs1.mul_left _), tsum_mul_right,
      tsum_mul_left, hw.tsum_eq]
    simp only [μ]
    field_simp
    ring
  have hle : P * μ ^ p ≤ ∑' b, w b * x b ^ p := by
    rw [← hsum]
    refine Summable.tsum_le_tsum key ?_ hsp
    rw [hfun]
    exact (hw.summable.mul_right _).add (hs1.mul_left _)
  calc S ^ p = P ^ (p - 1) * (P * μ ^ p) := by
        simp only [μ]
        rw [div_pow, ← mul_assoc, ← pow_succ, Nat.sub_add_cancel hp]
        field_simp
    _ ≤ P ^ (p - 1) * ∑' b, w b * x b ^ p :=
        mul_le_mul_of_nonneg_left hle (by positivity)

/-! ### Units and the weighted dilation operators -/

theorem coe_twoUnit (m : ℕ) : ((twoUnit m : (ZMod (3 ^ m))ˣ) : ZMod (3 ^ m)) = 2 := by
  simp [twoUnit]

theorem coe_lift (m n : ℕ) (h : m ≤ n) (r : (ZMod (3 ^ n))ˣ) :
    ((lift m n h r : (ZMod (3 ^ m))ˣ) : ZMod (3 ^ m)) =
      ZMod.castHom (pow_dvd_pow 3 h) (ZMod (3 ^ m)) (r : ZMod (3 ^ n)) := rfl

theorem lift_twoUnit (m n : ℕ) (h : m ≤ n) : lift m n h (twoUnit n) = twoUnit m := by
  ext
  rw [coe_lift, coe_twoUnit, coe_twoUnit, map_ofNat]

theorem lift_twoUnit_inv_pow (m n : ℕ) (h : m ≤ n) (b : ℕ) :
    lift m n h ((twoUnit n)⁻¹ ^ b) = (twoUnit m)⁻¹ ^ b := by
  rw [map_pow, map_inv, lift_twoUnit]

/-- A dilation average `sum_b w(b) g(s 2^(-b))` with general weights. -/
noncomputable def opW (m : ℕ) (w : ℕ → ℝ) (g : (ZMod (3 ^ m))ˣ → ℝ) (s : (ZMod (3 ^ m))ˣ) : ℝ :=
  ∑' b : ℕ, w b * g (s * (twoUnit m)⁻¹ ^ b)

theorem opK_eq_opW (m : ℕ) (g : (ZMod (3 ^ m))ˣ → ℝ) : opK m g = opW m pairLaw g := rfl

/-- The class weights `[b ≡ h mod 3] p(b)`. -/
noncomputable def classW (h : ℕ) (b : ℕ) : ℝ :=
  if b % 3 = h then pairLaw b else 0

theorem classW_nonneg (h b : ℕ) : 0 ≤ classW h b := by
  unfold classW; split_ifs <;> simp [pairLaw_nonneg]

theorem hasSum_classW (h : ℕ) : HasSum (classW h) (classMass h) :=
  (summable_class h).hasSum

theorem abs_le_sum_abs {α : Type*} [Fintype α] (g : α → ℝ) (x : α) : |g x| ≤ ∑ z, |g z| :=
  Finset.single_le_sum (f := fun y => |g y|) (fun _ _ => abs_nonneg _) (Finset.mem_univ x)

theorem summable_opW_term (m : ℕ) {w : ℕ → ℝ} (hw0 : ∀ b, 0 ≤ w b) (hw : Summable w)
    (g : (ZMod (3 ^ m))ˣ → ℝ) (s : (ZMod (3 ^ m))ˣ) :
    Summable fun b => w b * g (s * (twoUnit m)⁻¹ ^ b) := by
  refine Summable.of_norm_bounded (g := fun b => w b * ∑ y, |g y|) (hw.mul_right _) ?_
  intro b
  rw [Real.norm_eq_abs, abs_mul, abs_of_nonneg (hw0 b)]
  exact mul_le_mul_of_nonneg_left (abs_le_sum_abs g _) (hw0 b)

theorem opW_nonneg (m : ℕ) {w : ℕ → ℝ} (hw0 : ∀ b, 0 ≤ w b) {g : (ZMod (3 ^ m))ˣ → ℝ}
    (hg : ∀ x, 0 ≤ g x) (s : (ZMod (3 ^ m))ˣ) : 0 ≤ opW m w g s :=
  tsum_nonneg fun b => mul_nonneg (hw0 b) (hg _)

theorem sum_opW (m : ℕ) {w : ℕ → ℝ} {P : ℝ} (hw0 : ∀ b, 0 ≤ w b) (hw : HasSum w P)
    (g : (ZMod (3 ^ m))ˣ → ℝ) : ∑ s, opW m w g s = P * ∑ s, g s := by
  unfold opW
  rw [← Summable.tsum_finsetSum (fun s _ => summable_opW_term m hw0 hw.summable g s)]
  have : ∀ b, ∑ s, w b * g (s * (twoUnit m)⁻¹ ^ b) = w b * ∑ s, g s := by
    intro b
    rw [← Finset.mul_sum]
    congr 1
    exact Fintype.sum_equiv (Equiv.mulRight ((twoUnit m)⁻¹ ^ b)) _ _ (fun _ => rfl)
  simp_rw [this]
  rw [tsum_mul_right, hw.tsum_eq]

/-- Jensen for a weighted dilation average, summed over the units. -/
theorem sum_opW_pow_le (m p : ℕ) (hp : 1 ≤ p) {w : ℕ → ℝ} {P : ℝ} (hw0 : ∀ b, 0 ≤ w b)
    (hw : HasSum w P) (hP : 0 < P) {g : (ZMod (3 ^ m))ˣ → ℝ} (hg : ∀ x, 0 ≤ g x) :
    ∑ s, opW m w g s ^ p ≤ P ^ p * ∑ s, g s ^ p := by
  have h1 : ∀ s, opW m w g s ^ p ≤ P ^ (p - 1) * opW m w (fun x => g x ^ p) s := by
    intro s
    exact jensen_tsum p hp hw0 hw hP (fun b => hg _)
      (fun b => (le_abs_self _).trans (abs_le_sum_abs g _))
  calc ∑ s, opW m w g s ^ p ≤ ∑ s, P ^ (p - 1) * opW m w (fun x => g x ^ p) s :=
        Finset.sum_le_sum fun s _ => h1 s
    _ = P ^ (p - 1) * (P * ∑ s, g s ^ p) := by
        rw [← Finset.mul_sum, sum_opW m hw0 hw]
    _ = P ^ p * ∑ s, g s ^ p := by
        rw [← mul_assoc, ← pow_succ, Nat.sub_add_cancel hp]

theorem opK_nonneg (m : ℕ) {g : (ZMod (3 ^ m))ˣ → ℝ} (hg : ∀ x, 0 ≤ g x) (s : (ZMod (3 ^ m))ˣ) :
    0 ≤ opK m g s :=
  opW_nonneg m pairLaw_nonneg hg s

/-! ### The nine lifts of a unit -/

theorem not_three_dvd_val {m : ℕ} (hm : 1 ≤ m) (s : (ZMod (3 ^ m))ˣ) :
    ¬ 3 ∣ (s : ZMod (3 ^ m)).val := by
  intro h
  have hc := ZMod.val_coe_unit_coprime s
  have h3 : 3 ∣ 3 ^ m := dvd_pow_self 3 (by omega)
  have := Nat.dvd_gcd h h3
  rw [Nat.Coprime.gcd_eq_one hc] at this
  norm_num at this

theorem coprime_lift_val {m : ℕ} (hm : 1 ≤ m) (s : (ZMod (3 ^ m))ˣ) (l : ℕ) :
    Nat.Coprime ((s : ZMod (3 ^ m)).val + l * 3 ^ m) (3 ^ (m + 2)) := by
  apply Nat.Coprime.pow_right
  rw [Nat.coprime_comm, Nat.Prime.coprime_iff_not_dvd Nat.prime_three]
  intro h
  apply not_three_dvd_val hm s
  have h3 : 3 ∣ l * 3 ^ m := Dvd.dvd.mul_left (dvd_pow_self 3 (by omega)) l
  exact (Nat.dvd_add_right h3).mp (by rwa [add_comm] at h)

/-- The lift `s + l 3^m` of a unit `s` modulo `3^m`, `l < 9`. -/
def liftUnit {m : ℕ} (hm : 1 ≤ m) (s : (ZMod (3 ^ m))ˣ) (l : Fin 9) : (ZMod (3 ^ (m + 2)))ˣ :=
  ZMod.unitOfCoprime _ (coprime_lift_val hm s l)

theorem liftUnit_val {m : ℕ} (hm : 1 ≤ m) (s : (ZMod (3 ^ m))ˣ) (l : Fin 9) :
    ((liftUnit hm s l : (ZMod (3 ^ (m + 2)))ˣ) : ZMod (3 ^ (m + 2))).val =
      (s : ZMod (3 ^ m)).val + l * 3 ^ m := by
  rw [liftUnit, ZMod.coe_unitOfCoprime, ZMod.val_natCast]
  apply Nat.mod_eq_of_lt
  have h1 := ZMod.val_lt (s : ZMod (3 ^ m))
  have h2 : (l : ℕ) ≤ 8 := by omega
  have : 3 ^ (m + 2) = 9 * 3 ^ m := by ring
  rw [this]
  nlinarith

theorem lift_liftUnit {m : ℕ} (hm : 1 ≤ m) (s : (ZMod (3 ^ m))ˣ) (l : Fin 9) :
    lift m (m + 2) (by omega) (liftUnit hm s l) = s := by
  ext
  rw [coe_lift, liftUnit, ZMod.coe_unitOfCoprime, map_natCast, Nat.cast_add, Nat.cast_mul,
    ZMod.natCast_self, mul_zero, add_zero, ZMod.natCast_zmod_val]

theorem lift_val {m : ℕ} (r : (ZMod (3 ^ (m + 2)))ˣ) :
    ((lift m (m + 2) (by omega) r : (ZMod (3 ^ m))ˣ) : ZMod (3 ^ m)).val =
      (r : ZMod (3 ^ (m + 2))).val % 3 ^ m := by
  rw [coe_lift, ZMod.castHom_apply, ZMod.cast_eq_val, ZMod.val_natCast]

/-- Units modulo `3^(m+2)` are the nine lifts of the units modulo `3^m`. -/
def liftEquiv {m : ℕ} (hm : 1 ≤ m) : (ZMod (3 ^ m))ˣ × Fin 9 ≃ (ZMod (3 ^ (m + 2)))ˣ where
  toFun x := liftUnit hm x.1 x.2
  invFun r := (lift m (m + 2) (by omega) r,
    ⟨(r : ZMod (3 ^ (m + 2))).val / 3 ^ m, by
      rw [Nat.div_lt_iff_lt_mul (by positivity)]
      have := ZMod.val_lt (r : ZMod (3 ^ (m + 2)))
      have h : 3 ^ (m + 2) = 9 * 3 ^ m := by ring
      omega⟩)
  left_inv x := by
    obtain ⟨s, l⟩ := x
    simp only [lift_liftUnit, Prod.mk.injEq, true_and]
    ext
    simp only [liftUnit_val]
    have := ZMod.val_lt (s : ZMod (3 ^ m))
    rw [Nat.add_mul_div_right _ _ (by positivity), Nat.div_eq_of_lt this, zero_add]
  right_inv r := by
    apply Units.ext
    apply ZMod.val_injective
    show ((liftUnit hm _ _ : (ZMod (3 ^ (m + 2)))ˣ) : ZMod (3 ^ (m + 2))).val = _
    rw [liftUnit_val, lift_val]
    exact Nat.mod_add_div' _ _

theorem sum_lifts {m : ℕ} (hm : 1 ≤ m) (F : (ZMod (3 ^ (m + 2)))ˣ → ℝ) :
    ∑ r, F r = ∑ s : (ZMod (3 ^ m))ˣ, ∑ l : Fin 9, F (liftUnit hm s l) := by
  rw [← Fintype.sum_prod_type']
  exact (Fintype.sum_equiv (liftEquiv hm) _ _ (fun _ => rfl)).symm

/-! ### Phases of residues -/

theorem cos_val_natCast (N k : ℕ) [NeZero N] (x : ZMod N) (hx : ((k : ℕ) : ZMod N) = x) :
    Real.cos (2 * π * ((x.val : ℝ) / N)) = Real.cos (2 * π * ((k : ℝ) / N)) := by
  subst hx
  rw [ZMod.val_natCast]
  have hN : (N : ℝ) ≠ 0 := by exact_mod_cast NeZero.ne N
  have hk : (k : ℝ) = (k % N : ℕ) + (k / N : ℕ) * N := by
    exact_mod_cast (Nat.mod_add_div' k N).symm
  rw [hk, add_div, mul_div_assoc, div_self hN, mul_one, mul_add,
    show 2 * π * ((k / N : ℕ) : ℝ) = ((k / N : ℕ) : ℝ) * (2 * π) by ring,
    Real.cos_add_nat_mul_two_pi]

/-- The residues of `2^(-b)` modulo nine. -/
def kappa (j : ℕ) : ℕ :=
  if j = 0 then 1 else if j = 1 then 5 else if j = 2 then 7 else
    if j = 3 then 8 else if j = 4 then 4 else 2

theorem zmod9_inv_two_pow : ∀ y : ZMod 9, ∀ j : Fin 6, y * 2 ^ (j : ℕ) = 1 → y.val = kappa j := by
  decide

theorem two_pow_mod9 (b : ℕ) : (2 : ZMod 9) ^ b = 2 ^ (b % 6) := by
  conv_lhs => rw [← Nat.mod_add_div b 6, pow_add, pow_mul]
  rw [show (2 : ZMod 9) ^ 6 = 1 by decide, one_pow, mul_one]

/-- The representative of `2^(-b)` modulo `3^(m+2)`. -/
def invPowVal (m b : ℕ) : ℕ :=
  ((((twoUnit (m + 2))⁻¹ ^ b : (ZMod (3 ^ (m + 2)))ˣ) : ZMod (3 ^ (m + 2)))).val

theorem invPowVal_mod9 (m b : ℕ) : invPowVal m b % 9 = kappa (b % 6) := by
  have h9 : 9 ∣ 3 ^ (m + 2) := by
    rw [pow_add]; exact Dvd.intro_left _ rfl
  set y : ZMod 9 := ((invPowVal m b : ℕ) : ZMod 9)
  have hy : y * 2 ^ b = 1 := by
    have h1 : (((twoUnit (m + 2))⁻¹ ^ b : (ZMod (3 ^ (m + 2)))ˣ) : ZMod (3 ^ (m + 2))) * 2 ^ b = 1 := by
      rw [← coe_twoUnit (m + 2), ← Units.val_pow_eq_pow_val, ← Units.val_mul, inv_pow,
        inv_mul_cancel, Units.val_one]
    have h2 := congrArg (ZMod.castHom h9 (ZMod 9)) h1
    rw [map_mul, map_pow, map_ofNat, map_one] at h2
    rw [← h2]
    congr 1
    simp only [y, invPowVal, ZMod.natCast_val, ZMod.castHom_apply]
  have := zmod9_inv_two_pow y ⟨b % 6, Nat.mod_lt _ (by norm_num)⟩ (by
    rw [← two_pow_mod9]; exact hy)
  rw [← this, ZMod.val_natCast]

/-! ### Ninth roots of unity -/

/-- `zeta = exp(2 pi i/9)`. -/
noncomputable def zeta : ℂ := Complex.exp (2 * π * Complex.I / 9)

theorem zeta_prim : IsPrimitiveRoot zeta 9 := by
  have := Complex.isPrimitiveRoot_exp 9 (by norm_num)
  simpa [zeta] using this

theorem sum_zeta_pow (k : ℕ) :
    ∑ l ∈ Finset.range 9, zeta ^ (k * l) = if 9 ∣ k then 9 else 0 := by
  split_ifs with hk
  · have : zeta ^ k = 1 := (zeta_prim.pow_eq_one_iff_dvd k).mpr hk
    simp [pow_mul, this]
  · have hne : zeta ^ k ≠ 1 := fun h => hk ((zeta_prim.pow_eq_one_iff_dvd k).mp h)
    simp_rw [pow_mul]
    rw [geom_sum_eq hne, ← pow_mul, mul_comm, pow_mul, zeta_prim.pow_eq_one, one_pow, sub_self,
      zero_div]

theorem norm_zeta : ‖zeta‖ = 1 := by
  rw [zeta, show 2 * π * Complex.I / 9 = ((2 * π / 9 : ℝ) : ℂ) * Complex.I by push_cast; ring]
  exact Complex.norm_exp_ofReal_mul_I _

theorem conj_zeta : (starRingEnd ℂ) zeta = zeta ^ 8 := by
  have hz : zeta ≠ 0 := Complex.exp_ne_zero _
  have h1 : (starRingEnd ℂ) zeta * zeta = 1 := by
    rw [mul_comm, Complex.mul_conj, Complex.normSq_eq_norm_sq, norm_zeta]; simp
  have h2 : zeta ^ 8 * zeta = 1 := by rw [← pow_succ, zeta_prim.pow_eq_one]
  exact mul_right_cancel₀ hz (h1.trans h2.symm)

/-- The three class frequencies `1, 5, 7` modulo nine. -/
def tcls (h : ℕ) : ℕ :=
  if h = 0 then 1 else if h = 1 then 5 else 7

/-- The quadratic nine-lift identity: for complex `Y_0, Y_1, Y_2`, the real parts
of `Z_l = sum_h zeta^(l t_h) Y_h` have zero sum and square sum
`(9/2) sum_h |Y_h|^2`. -/
theorem nine_lift_sum (Y : ℕ → ℂ) :
    ∑ l ∈ Finset.range 9, (∑ h ∈ Finset.range 3, zeta ^ (tcls h * l) * Y h).re = 0 := by
  rw [← Complex.re_sum, Finset.sum_comm]
  simp_rw [← Finset.sum_mul, sum_zeta_pow]
  simp [Finset.sum_range_succ, tcls]

theorem nine_lift_sq (Y : ℕ → ℂ) :
    ∑ l ∈ Finset.range 9, (∑ h ∈ Finset.range 3, zeta ^ (tcls h * l) * Y h).re ^ 2 =
      9 / 2 * ∑ h ∈ Finset.range 3, ‖Y h‖ ^ 2 := by
  apply Complex.ofReal_injective
  push_cast
  have hre : ∀ z : ℂ, ((z.re : ℝ) : ℂ) = (z + (starRingEnd ℂ) z) / 2 := fun z => by
    rw [Complex.re_eq_add_conj]
  set c : Fin 6 → ℂ := ![Y 0, Y 1, Y 2, (starRingEnd ℂ) (Y 0), (starRingEnd ℂ) (Y 1),
    (starRingEnd ℂ) (Y 2)]
  set e : Fin 6 → ℕ := ![1, 5, 7, 8, 40, 56]
  have hX : ∀ l : ℕ, (∑ h ∈ Finset.range 3, zeta ^ (tcls h * l) * Y h) +
      (starRingEnd ℂ) (∑ h ∈ Finset.range 3, zeta ^ (tcls h * l) * Y h) =
      ∑ i, c i * zeta ^ (e i * l) := by
    intro l
    simp [Finset.sum_range_succ, Fin.sum_univ_six, c, e, tcls, conj_zeta]
    ring
  have hsq : ∀ l : ℕ, ((∑ i, c i * zeta ^ (e i * l)) / 2) ^ 2 =
      (1 / 4) * ∑ i, ∑ j, c i * c j * zeta ^ ((e i + e j) * l) := by
    intro l
    rw [div_pow, sq, Finset.sum_mul_sum]
    rw [show ((2 : ℂ) ^ 2) = 4 by norm_num, div_eq_mul_one_div, mul_comm]
    congr 1
    refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
    rw [add_mul, pow_add]
    ring
  simp_rw [hre, hX, hsq]
  rw [← Finset.mul_sum, Finset.sum_comm]
  simp_rw [Finset.sum_comm (s := Finset.range 9) (t := Finset.univ), ← Finset.mul_sum,
    sum_zeta_pow]
  simp [Finset.sum_range_succ, Fin.sum_univ_six, c, e, Complex.mul_conj,
    Complex.normSq_eq_norm_sq, Complex.conj_mul']
  ring

/-! ### The phase of a lift as a ninth-root character -/

/-- The sign of the class frequency of `2^(-b)` modulo nine. -/
noncomputable def sgn (b : ℕ) : ℝ := if b % 6 < 3 then 1 else -1

/-- The unit phase `exp(i sgn(b) 2 pi s 2^(-b)/3^(m+2))`. -/
noncomputable def epsPh (m : ℕ) (s : (ZMod (3 ^ m))ˣ) (b : ℕ) : ℂ :=
  Complex.exp (((sgn b * (2 * π * ((((s : ZMod (3 ^ m)).val * invPowVal m b : ℕ) : ℝ) /
    3 ^ (m + 2)))) : ℝ) * Complex.I)

theorem norm_epsPh (m : ℕ) (s : (ZMod (3 ^ m))ˣ) (b : ℕ) : ‖epsPh m s b‖ = 1 :=
  Complex.norm_exp_ofReal_mul_I _

theorem zeta_pow_re (x : ℝ) (n : ℕ) :
    (Complex.exp (x * Complex.I) * zeta ^ n).re = Real.cos (x + 2 * π * n / 9) := by
  rw [zeta, ← Complex.exp_nat_mul, ← Complex.exp_add,
    show (x : ℂ) * Complex.I + n * (2 * π * Complex.I / 9) = ((x + 2 * π * n / 9 : ℝ) : ℂ) *
      Complex.I by push_cast; ring, Complex.exp_ofReal_mul_I_re]

theorem tcls_lt (h : ℕ) : tcls h < 9 := by
  unfold tcls; split_ifs <;> norm_num

theorem kappa_cases (b : ℕ) :
    (sgn b = 1 ∧ kappa (b % 6) = tcls (b % 3)) ∨
      (sgn b = -1 ∧ kappa (b % 6) + tcls (b % 3) = 9) := by
  unfold sgn kappa tcls
  have h6 : b % 6 < 6 := Nat.mod_lt _ (by norm_num)
  have h3 : b % 3 = b % 6 % 3 := (Nat.mod_mod_of_dvd b (by norm_num)).symm
  rw [h3]
  interval_cases (b % 6) <;> simp

theorem cos_lift_phase (θ : ℝ) (l J κ t : ℕ) (sg : ℝ)
    (h : (sg = 1 ∧ κ = t) ∨ (sg = -1 ∧ κ + t = 9)) :
    Real.cos (θ + 2 * π * ((l : ℝ) * (9 * J + κ) / 9)) =
      Real.cos (sg * θ + 2 * π * (t * l : ℕ) / 9) := by
  have e1 : θ + 2 * π * ((l : ℝ) * (9 * J + κ) / 9) =
      (θ + 2 * π * ((l : ℝ) * κ / 9)) + ((l * J : ℕ) : ℝ) * (2 * π) := by
    push_cast; ring
  rw [e1, Real.cos_add_nat_mul_two_pi]
  rcases h with ⟨rfl, rfl⟩ | ⟨rfl, hk⟩
  · congr 1; push_cast; ring
  · have hk' : (κ : ℝ) = 9 - t := by
      have : ((κ + t : ℕ) : ℝ) = 9 := by exact_mod_cast hk
      push_cast at this; linarith
    rw [hk', show θ + 2 * π * ((l : ℝ) * (9 - t) / 9) =
      -(-1 * θ + 2 * π * ((t * l : ℕ) : ℝ) / 9) + (l : ℕ) * (2 * π) by push_cast; ring,
      Real.cos_add_nat_mul_two_pi, Real.cos_neg]

theorem liftUnit_mul_val {m : ℕ} (hm : 1 ≤ m) (s : (ZMod (3 ^ m))ˣ) (l : Fin 9) (b : ℕ) :
    (((liftUnit hm s l * (twoUnit (m + 2))⁻¹ ^ b : (ZMod (3 ^ (m + 2)))ˣ) :
      ZMod (3 ^ (m + 2)))) =
      ((((s : ZMod (3 ^ m)).val + l * 3 ^ m) * invPowVal m b : ℕ) : ZMod (3 ^ (m + 2))) := by
  rw [Units.val_mul, Nat.cast_mul, ← liftUnit_val hm s l, invPowVal, ZMod.natCast_zmod_val,
    ZMod.natCast_zmod_val]

/-- The phase factor at a lift is `7/8 + Re(eps_b zeta^(t_b l))/8`. -/
theorem phi_lift {m : ℕ} (hm : 1 ≤ m) (s : (ZMod (3 ^ m))ˣ) (l : Fin 9) (b : ℕ) :
    phi ((((liftUnit hm s l * (twoUnit (m + 2))⁻¹ ^ b : (ZMod (3 ^ (m + 2)))ˣ) :
      ZMod (3 ^ (m + 2))).val : ℝ) / 3 ^ (m + 2)) =
      7 / 8 + (epsPh m s b * zeta ^ (tcls (b % 3) * l)).re / 8 := by
  unfold phi
  congr 2
  have hc := cos_val_natCast (3 ^ (m + 2)) _ _ (liftUnit_mul_val hm s l b).symm
  rw [Nat.cast_pow, Nat.cast_ofNat] at hc
  rw [hc, epsPh, zeta_pow_re]
  push_cast
  set u := invPowVal m b
  have hu : (u : ℝ) = 9 * (u / 9 : ℕ) + kappa (b % 6) := by
    have := Nat.div_add_mod u 9
    rw [invPowVal_mod9] at this
    exact_mod_cast this.symm
  have hQ : (3 : ℝ) ^ (m + 2) = 9 * 3 ^ m := by ring
  have e1 : (((s : ZMod (3 ^ m)).val : ℝ) + (l : ℕ) * 3 ^ m) * u / 3 ^ (m + 2) =
      (((s : ZMod (3 ^ m)).val * u : ℕ) : ℝ) / 3 ^ (m + 2) + (l : ℝ) * (u : ℝ) / 9 := by
    push_cast
    rw [hQ]
    field_simp
  have e2 : (l : ℝ) * (u : ℝ) / 9 = (l : ℝ) * (9 * (u / 9 : ℕ) + kappa (b % 6)) / 9 := by
    rw [hu]
  rw [e1, mul_add, e2, cos_lift_phase _ (l : ℕ) (u / 9) (kappa (b % 6)) (tcls (b % 3)) (sgn b)
    (kappa_cases b)]
  push_cast
  ring_nf

/-! ### The nine-lift expansion of `K_(m+2)[phi * f]` -/

/-- The complex nonzero-digit branch `sum_b alpha_b eps_b zeta^(t_b l)` at a unit `s`. -/
noncomputable def branchC (m : ℕ) (f : (ZMod (3 ^ m))ˣ → ℝ) (s : (ZMod (3 ^ m))ˣ) (l : ℕ) : ℂ :=
  ∑' b : ℕ, ((pairLaw b * f (s * (twoUnit m)⁻¹ ^ b) : ℝ) : ℂ) *
    (epsPh m s b * zeta ^ (tcls (b % 3) * l))

/-- The class amplitude `Y_h(s) = sum_(b = h mod 3) alpha_b eps_b`. -/
noncomputable def classAmp (m : ℕ) (f : (ZMod (3 ^ m))ˣ → ℝ) (s : (ZMod (3 ^ m))ˣ) (h : ℕ) : ℂ :=
  ∑' b : ℕ, ((classW h b * f (s * (twoUnit m)⁻¹ ^ b) : ℝ) : ℂ) * epsPh m s b

theorem summable_complex_of_real {w : ℕ → ℝ} (hw0 : ∀ b, 0 ≤ w b) (hw : Summable w) (z : ℕ → ℂ)
    (hz : ∀ b, ‖z b‖ ≤ 1) : Summable fun b => (w b : ℂ) * z b := by
  refine Summable.of_norm_bounded hw fun b => ?_
  rw [norm_mul, Complex.norm_real, Real.norm_eq_abs, abs_of_nonneg (hw0 b)]
  exact mul_le_of_le_one_right (hw0 b) (hz b)

theorem norm_tsum_complex_le {w : ℕ → ℝ} (hw0 : ∀ b, 0 ≤ w b) (hw : Summable w) (z : ℕ → ℂ)
    (hz : ∀ b, ‖z b‖ ≤ 1) : ‖∑' b, (w b : ℂ) * z b‖ ≤ ∑' b, w b := by
  have hn : ∀ b, ‖(w b : ℂ) * z b‖ ≤ w b := fun b => by
    rw [norm_mul, Complex.norm_real, Real.norm_eq_abs, abs_of_nonneg (hw0 b)]
    exact mul_le_of_le_one_right (hw0 b) (hz b)
  refine (norm_tsum_le_tsum_norm ?_).trans ?_
  · exact hw.of_nonneg_of_le (fun b => norm_nonneg _) hn
  · exact Summable.tsum_le_tsum hn (hw.of_nonneg_of_le (fun b => norm_nonneg _) hn) hw

theorem norm_epsPh_zeta_le (m : ℕ) (s : (ZMod (3 ^ m))ˣ) (k : ℕ → ℕ) (b : ℕ) :
    ‖epsPh m s b * zeta ^ k b‖ ≤ 1 := by
  rw [norm_mul, norm_pow, norm_epsPh, norm_zeta, one_pow, one_mul]

section lifts

variable {m : ℕ} (hm : 1 ≤ m) {f : (ZMod (3 ^ m))ˣ → ℝ} (hf : ∀ x, 0 ≤ f x)
include hm hf

omit hm in
theorem alpha_nonneg (s : (ZMod (3 ^ m))ˣ) (b : ℕ) : 0 ≤ pairLaw b * f (s * (twoUnit m)⁻¹ ^ b) :=
  mul_nonneg (pairLaw_nonneg b) (hf _)

/-- `K_(m+2)[phi * f]` at the lift `s + l 3^m` is `(7/8) K_m f(s) + (1/8) Re(branch)`. -/
theorem opK_lift (s : (ZMod (3 ^ m))ˣ) (l : Fin 9) :
    opK (m + 2) (phased (m + 2) fun r => f (lift m (m + 2) (by omega) r)) (liftUnit hm s l) =
      7 / 8 * opK m f s + 1 / 8 * (branchC m f s l).re := by
  have hsum := summable_opW_term m pairLaw_nonneg summable_pairLaw f s
  have hsc := summable_complex_of_real (alpha_nonneg hf s) hsum _
    (fun b => norm_epsPh_zeta_le m s (fun b => tcls (b % 3) * l) b)
  unfold opK phased branchC
  have hterm : ∀ b, pairLaw b * (phi ((((liftUnit hm s l * (twoUnit (m + 2))⁻¹ ^ b :
      (ZMod (3 ^ (m + 2)))ˣ) : ZMod (3 ^ (m + 2))).val : ℝ) / 3 ^ (m + 2)) *
      f (lift m (m + 2) (by omega) (liftUnit hm s l * (twoUnit (m + 2))⁻¹ ^ b))) =
      7 / 8 * (pairLaw b * f (s * (twoUnit m)⁻¹ ^ b)) + 1 / 8 *
        ((((pairLaw b * f (s * (twoUnit m)⁻¹ ^ b) : ℝ) : ℂ) * (epsPh m s b *
          zeta ^ (tcls (b % 3) * l)))).re := by
    intro b
    rw [map_mul, lift_liftUnit, lift_twoUnit_inv_pow, phi_lift hm, Complex.re_ofReal_mul]
    ring
  have hre := (Complex.hasSum_re hsc.hasSum).summable
  simp_rw [hterm]
  rw [Summable.tsum_add (hsum.mul_left _) (hre.mul_left _),
    tsum_mul_left, tsum_mul_left, Complex.re_tsum hsc]

omit hm in
theorem branchC_eq (s : (ZMod (3 ^ m))ˣ) (l : ℕ) :
    branchC m f s l = ∑ h ∈ Finset.range 3, zeta ^ (tcls h * l) * classAmp m f s h := by
  unfold branchC classAmp
  have hterm : ∀ b, ((pairLaw b * f (s * (twoUnit m)⁻¹ ^ b) : ℝ) : ℂ) * (epsPh m s b *
      zeta ^ (tcls (b % 3) * l)) = ∑ h ∈ Finset.range 3, zeta ^ (tcls h * l) *
        (((classW h b * f (s * (twoUnit m)⁻¹ ^ b) : ℝ) : ℂ) * epsPh m s b) := by
    intro b
    rw [Finset.sum_eq_single (b % 3)]
    · simp only [classW, if_pos]
      ring
    · intro h _ hne
      simp only [classW, if_neg (Ne.symm hne), zero_mul, Complex.ofReal_zero, mul_zero]
    · intro hn
      exact absurd (Finset.mem_range.mpr (Nat.mod_lt b (by norm_num))) hn
  simp_rw [hterm]
  rw [Summable.tsum_finsetSum]
  · simp_rw [tsum_mul_left]
  · intro h _
    refine (summable_complex_of_real (fun b => mul_nonneg (classW_nonneg h b) (hf _))
      (summable_opW_term m (classW_nonneg h) (summable_class h) f s) (epsPh m s)
      (fun b => (norm_epsPh m s b).le)).mul_left (zeta ^ (tcls h * l)) |>.congr fun b => by ring

omit hm in
theorem norm_classAmp_le (s : (ZMod (3 ^ m))ˣ) (h : ℕ) :
    ‖classAmp m f s h‖ ≤ opW m (classW h) f s :=
  norm_tsum_complex_le (fun b => mul_nonneg (classW_nonneg h b) (hf _))
    (summable_opW_term m (classW_nonneg h) (summable_class h) f s) _
    (fun b => (norm_epsPh m s b).le)

omit hm in
theorem abs_branchC_re_le (s : (ZMod (3 ^ m))ˣ) (l : ℕ) :
    |(branchC m f s l).re| ≤ opK m f s :=
  (Complex.abs_re_le_norm _).trans (norm_tsum_complex_le (alpha_nonneg hf s)
    (summable_opW_term m pairLaw_nonneg summable_pairLaw f s) _
    (fun b => norm_epsPh_zeta_le m s (fun b => tcls (b % 3) * l) b))

end lifts

/-! ### The binomial branch count -/

theorem binom_peel (n : ℕ) (x y : ℝ) :
    (x + y) ^ (n + 2) = ∑ k ∈ Finset.range (n + 1), x ^ (k + 2) * y ^ (n - k) *
      ((n + 2).choose (k + 2) : ℝ) + (n + 2) * x * y ^ (n + 1) + y ^ (n + 2) := by
  rw [add_pow, Finset.sum_range_succ', Finset.sum_range_succ']
  simp only [pow_zero, one_mul, Nat.choose_zero_right, Nat.cast_one, mul_one, zero_add,
    pow_one, Nat.choose_one_right, Nat.sub_zero]
  have h1 : n + 2 - 1 = n + 1 := by omega
  have h2 : ∀ k ∈ Finset.range (n + 1), x ^ (k + 1 + 1) * y ^ (n + 2 - (k + 1 + 1)) *
      ((n + 2).choose (k + 1 + 1) : ℝ) = x ^ (k + 2) * y ^ (n - k) * ((n + 2).choose (k + 2) : ℝ) := by
    intro k _
    congr 2
    congr 1
    omega
  rw [Finset.sum_congr rfl h2, h1]
  push_cast
  ring

/-- The branch weight `W_p = (a+c)^p - a^p - p a^(p-1) c` as the sum of the
branch counts `k ≥ 2`. -/
theorem branchW_eq (n : ℕ) (a c : ℝ) :
    (a + c) ^ (n + 2) - a ^ (n + 2) - (n + 2) * a ^ (n + 1) * c =
      ∑ k ∈ Finset.range (n + 1), c ^ (k + 2) * a ^ (n - k) * ((n + 2).choose (k + 2) : ℝ) := by
  rw [add_comm a c, binom_peel]
  ring

theorem branch_bound (p : ℕ) (hp : 2 ≤ p) {a c A B : ℝ} (ha : 0 ≤ a) (hc : 0 ≤ c) (hA : 0 ≤ A)
    (hB : |B| ≤ A) :
    (a * A + c * B) ^ p ≤ a ^ p * A ^ p + p * a ^ (p - 1) * c * A ^ (p - 1) * B +
      ((a + c) ^ p - a ^ p - p * a ^ (p - 1) * c) * A ^ (p - 2) * B ^ 2 := by
  obtain ⟨n, rfl⟩ : ∃ n, p = n + 2 := ⟨p - 2, by omega⟩
  simp only [show n + 2 - 1 = n + 1 by omega, show n + 2 - 2 = n by omega]
  push_cast
  rw [branchW_eq, add_comm (a * A) (c * B), binom_peel, Finset.sum_mul, Finset.sum_mul]
  have hk : ∀ k ∈ Finset.range (n + 1), (c * B) ^ (k + 2) * (a * A) ^ (n - k) *
      ((n + 2).choose (k + 2) : ℝ) ≤
      c ^ (k + 2) * a ^ (n - k) * ((n + 2).choose (k + 2) : ℝ) * A ^ n * B ^ 2 := by
    intro k hk
    have hkn : k ≤ n := by simpa [Nat.lt_succ_iff] using hk
    have hBk : B ^ k ≤ A ^ k := by
      calc B ^ k ≤ |B| ^ k := by
            rw [← abs_pow]; exact le_abs_self _
        _ ≤ A ^ k := pow_le_pow_left₀ (abs_nonneg _) hB k
    have hAn : A ^ n = A ^ (n - k) * A ^ k := by
      rw [← pow_add, Nat.sub_add_cancel hkn]
    rw [mul_pow, mul_pow, hAn, pow_add B k 2]
    have hcp : 0 ≤ c ^ (k + 2) * a ^ (n - k) * ((n + 2).choose (k + 2) : ℝ) * A ^ (n - k) * B ^ 2 :=
      by positivity
    calc c ^ (k + 2) * (B ^ k * B ^ 2) * (a ^ (n - k) * A ^ (n - k)) * ((n + 2).choose (k + 2) : ℝ)
        = (c ^ (k + 2) * a ^ (n - k) * ((n + 2).choose (k + 2) : ℝ) * A ^ (n - k) * B ^ 2) *
            B ^ k := by ring
      _ ≤ (c ^ (k + 2) * a ^ (n - k) * ((n + 2).choose (k + 2) : ℝ) * A ^ (n - k) * B ^ 2) *
            A ^ k := mul_le_mul_of_nonneg_left hBk hcp
      _ = _ := by ring
  have := Finset.sum_le_sum hk
  rw [mul_pow a A (n + 1), mul_pow a A (n + 2)]
  linarith [this]

theorem branchW_nonneg (p : ℕ) (hp : 2 ≤ p) :
    0 ≤ 1 - (7 / 8 : ℝ) ^ p - p * (7 / 8 : ℝ) ^ (p - 1) / 8 := by
  obtain ⟨n, rfl⟩ : ∃ n, p = n + 2 := ⟨p - 2, by omega⟩
  have h := branchW_eq n (7 / 8) (1 / 8)
  rw [show (7 / 8 : ℝ) + 1 / 8 = 1 by norm_num, one_pow] at h
  rw [show n + 2 - 1 = n + 1 by omega]
  push_cast
  have : 0 ≤ ∑ k ∈ Finset.range (n + 1), (1 / 8 : ℝ) ^ (k + 2) * (7 / 8) ^ (n - k) *
      ((n + 2).choose (k + 2) : ℝ) := Finset.sum_nonneg fun k _ => by positivity
  linarith

/-! ### Hölder and the assembly of the operator inequality -/

theorem holder_sum {ι : Type*} [Fintype ι] (A β : ι → ℝ) (hA : ∀ i, 0 ≤ A i) (hβ : ∀ i, 0 ≤ β i)
    (p : ℕ) (hp : 2 ≤ p) :
    ∑ i, A i ^ (p - 2) * β i ^ 2 ≤
      (∑ i, A i ^ p) ^ (1 - 2 / (p : ℝ)) * (∑ i, β i ^ p) ^ (2 / (p : ℝ)) := by
  rcases hp.eq_or_lt with rfl | hp2
  · norm_num
  have hpr : (2 : ℝ) < p := by exact_mod_cast hp2
  set P : ℝ := p / (p - 2)
  set Q : ℝ := p / 2
  have hP1 : 1 < P := by
    rw [lt_div_iff₀ (by linarith)]; linarith
  have hne : (p : ℝ) - 2 ≠ 0 := by linarith
  have hPQ : P.HolderConjugate Q := by
    rw [Real.holderConjugate_iff_eq_conjExponent hP1]
    have : P - 1 = 2 / ((p : ℝ) - 2) := by
      simp only [P]; field_simp; ring
    rw [this]
    simp only [P, Q]
    field_simp
  have h := Real.inner_le_Lp_mul_Lq_of_nonneg Finset.univ hPQ (f := fun i => A i ^ (p - 2))
    (g := fun i => β i ^ 2) (fun i _ => pow_nonneg (hA i) _) (fun i _ => pow_nonneg (hβ i) _)
  have e1 : ∀ i, (A i ^ (p - 2)) ^ P = A i ^ p := by
    intro i
    rw [← Real.rpow_natCast, ← Real.rpow_mul (hA i), ← Real.rpow_natCast]
    congr 1
    simp only [P]
    rw [Nat.cast_sub (by omega)]
    push_cast
    field_simp [hne]
  have e2 : ∀ i, (β i ^ 2) ^ Q = β i ^ p := by
    intro i
    rw [← Real.rpow_natCast, ← Real.rpow_mul (hβ i), ← Real.rpow_natCast]
    congr 1
    simp only [Q]
    push_cast
    field_simp
  simp only [e1, e2] at h
  convert h using 3
  · simp only [P]; field_simp
  · simp only [Q]; field_simp

/-- The class bound `sum_s A^(p-2) beta_h^2 <= sigma^(1-2/p) P_h^2 R`. -/
theorem class_holder (m p : ℕ) (hp : 2 ≤ p) {f : (ZMod (3 ^ m))ˣ → ℝ} (hf : ∀ x, 0 ≤ f x)
    (hR : 0 < ∑ s, f s ^ p) (h : ℕ) (hh : h < 3) :
    ∑ s, opK m f s ^ (p - 2) * opW m (classW h) f s ^ 2 ≤
      ((∑ s, opK m f s ^ p) / ∑ s, f s ^ p) ^ (1 - 2 / (p : ℝ)) * classMass h ^ 2 *
        ∑ s, f s ^ p := by
  set R := ∑ s, f s ^ p
  have hA := fun s => opK_nonneg m hf s
  have hβ := fun s => opW_nonneg m (classW_nonneg h) hf s
  have hpr : (0 : ℝ) < p := by exact_mod_cast (show 0 < p by omega)
  have hS0 : 0 ≤ ∑ s, opK m f s ^ p := Finset.sum_nonneg fun s _ => pow_nonneg (hA s) _
  have hβp : ∑ s, opW m (classW h) f s ^ p ≤ classMass h ^ p * R :=
    sum_opW_pow_le m p (by omega) (classW_nonneg h) (hasSum_classW h) (classMass_pos h hh) hf
  have hPh := (classMass_pos h hh).le
  calc ∑ s, opK m f s ^ (p - 2) * opW m (classW h) f s ^ 2
      ≤ (∑ s, opK m f s ^ p) ^ (1 - 2 / (p : ℝ)) * (∑ s, opW m (classW h) f s ^ p) ^ (2 / (p : ℝ)) :=
        holder_sum _ _ hA hβ p hp
    _ ≤ (∑ s, opK m f s ^ p) ^ (1 - 2 / (p : ℝ)) * (classMass h ^ p * R) ^ (2 / (p : ℝ)) := by
        gcongr
        exact Finset.sum_nonneg fun s _ => pow_nonneg (hβ s) _
    _ = ((∑ s, opK m f s ^ p) / R) ^ (1 - 2 / (p : ℝ)) * classMass h ^ 2 * R := by
        have hc : (classMass h ^ p) ^ (2 / (p : ℝ)) = classMass h ^ 2 := by
          rw [← Real.rpow_natCast, ← Real.rpow_mul hPh, mul_div_cancel₀ _ hpr.ne', Real.rpow_two]
        have hRe : 0 < R ^ (1 - 2 / (p : ℝ)) := Real.rpow_pos_of_pos hR _
        have hR2 : R ^ (2 / (p : ℝ)) = R / R ^ (1 - 2 / (p : ℝ)) := by
          rw [eq_div_iff hRe.ne', ← Real.rpow_add hR, add_sub_cancel, Real.rpow_one]
        rw [Real.mul_rpow (by positivity) hR.le, Real.div_rpow hS0 hR.le, hc, hR2]
        ring

theorem sum_nine_split (X Y Z : ℝ) (B : ℕ → ℝ) :
    ∑ l ∈ Finset.range 9, (X + Y * B l + Z * B l ^ 2) =
      9 * X + Y * ∑ l ∈ Finset.range 9, B l + Z * ∑ l ∈ Finset.range 9, B l ^ 2 := by
  rw [Finset.sum_add_distrib, Finset.sum_add_distrib, Finset.mul_sum, Finset.mul_sum]
  simp

/-- **The operator inequality.** -/
theorem operatorInequality_holds : operatorInequality := by
  intro m hm p hp f hf hfz
  set R := ∑ s, f s ^ p
  obtain ⟨s₀, hs₀⟩ := hfz
  have hR : 0 < R := by
    have : 0 < f s₀ ^ p := pow_pos (lt_of_le_of_ne (hf s₀) (Ne.symm hs₀)) p
    exact lt_of_lt_of_le this (Finset.single_le_sum (f := fun s => f s ^ p)
      (fun s _ => pow_nonneg (hf s) p) (Finset.mem_univ s₀))
  set a : ℝ := 7 / 8
  set W : ℝ := 1 - a ^ p - p * a ^ (p - 1) / 8
  have hW : 0 ≤ W := branchW_nonneg p hp
  have hWeq : W = (a + 1 / 8) ^ p - a ^ p - p * a ^ (p - 1) * (1 / 8) := by
    simp only [W, a]; norm_num; ring
  set σ := (∑ s, opK m f s ^ p) / R
  have hA := fun s => opK_nonneg m hf s
  -- the pointwise nine-lift bound
  have hpt : ∀ s, ∑ l : Fin 9, opK (m + 2) (phased (m + 2) fun r => f (lift m (m + 2) (by omega) r))
      (liftUnit hm s l) ^ p ≤ 9 * a ^ p * opK m f s ^ p +
        W * (9 / 2) * (opK m f s ^ (p - 2) * ∑ h ∈ Finset.range 3, opW m (classW h) f s ^ 2) := by
    intro s
    simp_rw [opK_lift hm hf s]
    rw [Fin.sum_univ_eq_sum_range (fun l => (7 / 8 * opK m f s + 1 / 8 * (branchC m f s l).re) ^ p)]
    have hb : ∀ l ∈ Finset.range 9, (7 / 8 * opK m f s + 1 / 8 * (branchC m f s l).re) ^ p ≤
        a ^ p * opK m f s ^ p + p * a ^ (p - 1) * (1 / 8) * opK m f s ^ (p - 1) *
          (branchC m f s l).re + W * opK m f s ^ (p - 2) * (branchC m f s l).re ^ 2 := by
      intro l _
      rw [hWeq]
      exact branch_bound p hp (by norm_num) (by norm_num) (hA s) (abs_branchC_re_le hf s l)
    refine (Finset.sum_le_sum hb).trans ?_
    rw [sum_nine_split]
    simp_rw [branchC_eq hf s]
    rw [nine_lift_sum, nine_lift_sq, mul_zero, add_zero]
    have hY : ∑ h ∈ Finset.range 3, ‖classAmp m f s h‖ ^ 2 ≤
        ∑ h ∈ Finset.range 3, opW m (classW h) f s ^ 2 :=
      Finset.sum_le_sum fun h _ => pow_le_pow_left₀ (norm_nonneg _) (norm_classAmp_le hf s h) 2
    have hc : 0 ≤ W * opK m f s ^ (p - 2) := mul_nonneg hW (pow_nonneg (hA s) _)
    nlinarith [mul_le_mul_of_nonneg_left hY hc]
  have hAp : ∑ s, opK m f s ^ p ≤ R := by
    have := sum_opW_pow_le m p (by omega) pairLaw_nonneg hasSum_pairLaw one_pos hf
    rwa [one_pow, one_mul] at this
  have hσ0 : 0 ≤ σ ^ (1 - 2 / (p : ℝ)) :=
    Real.rpow_nonneg (div_nonneg (Finset.sum_nonneg fun s _ => pow_nonneg (hA s) p) hR.le) _
  have hcls : ∑ s, opK m f s ^ (p - 2) * ∑ h ∈ Finset.range 3, opW m (classW h) f s ^ 2 ≤
      σ ^ (1 - 2 / (p : ℝ)) * (17 / 49) * R := by
    simp_rw [Finset.mul_sum]
    rw [Finset.sum_comm, ← classMass_sq_sum]
    calc ∑ h ∈ Finset.range 3, ∑ s, opK m f s ^ (p - 2) * opW m (classW h) f s ^ 2
        ≤ ∑ h ∈ Finset.range 3, σ ^ (1 - 2 / (p : ℝ)) * classMass h ^ 2 * R :=
          Finset.sum_le_sum fun h hh => class_holder m p hp hf hR h (Finset.mem_range.mp hh)
      _ = _ := by simp [Finset.sum_range_succ]; ring
  calc ∑ r, opK (m + 2) (phased (m + 2) fun r => f (lift m (m + 2) (by omega) r)) r ^ p
      = ∑ s, ∑ l : Fin 9, opK (m + 2) (phased (m + 2) fun r => f (lift m (m + 2) (by omega) r))
          (liftUnit hm s l) ^ p := sum_lifts hm _
    _ ≤ ∑ s, (9 * a ^ p * opK m f s ^ p +
          W * (9 / 2) * (opK m f s ^ (p - 2) * ∑ h ∈ Finset.range 3, opW m (classW h) f s ^ 2)) :=
        Finset.sum_le_sum fun s _ => hpt s
    _ = 9 * a ^ p * ∑ s, opK m f s ^ p + W * (9 / 2) *
          ∑ s, opK m f s ^ (p - 2) * ∑ h ∈ Finset.range 3, opW m (classW h) f s ^ 2 := by
        rw [Finset.sum_add_distrib, Finset.mul_sum, Finset.mul_sum]
    _ ≤ 9 * a ^ p * R + W * (9 / 2) * (σ ^ (1 - 2 / (p : ℝ)) * (17 / 49) * R) := by
        gcongr
    _ = (9 * a ^ p + W * (153 / 98) * σ ^ (1 - 2 / (p : ℝ))) * R := by ring

/-! ### The generated field -/

theorem phi_ge (t : ℝ) : 3 / 4 ≤ phi t := by
  unfold phi; linarith [Real.neg_one_le_cos (2 * π * t)]

theorem phi_le (t : ℝ) : phi t ≤ 1 := by
  unfold phi; linarith [Real.cos_le_one (2 * π * t)]

/-- The recursion `F_N(r) = sum_h p(h) phi(r 2^(-h)/3^N) F_(N-2)(r 2^(-h))` for `N ≥ 2`. -/
theorem field_rec (N : ℕ) (hN : 2 ≤ N) (r : (ZMod (3 ^ N))ˣ) :
    field N r = ∑' h : ℕ, pairLaw h *
      (phi ((((r * (twoUnit N)⁻¹ ^ h : (ZMod (3 ^ N))ˣ) : ZMod (3 ^ N)).val : ℝ) / 3 ^ N) *
        field (N - 2) (lift (N - 2) N (by omega) (r * (twoUnit N)⁻¹ ^ h))) := by
  obtain ⟨k, rfl⟩ : ∃ k, N = k + 2 := ⟨N - 2, by omega⟩
  rcases k with _ | k
  · rfl
  · rfl

theorem field_nonneg : ∀ (N : ℕ) (r : (ZMod (3 ^ N))ˣ), 0 ≤ field N r
  | 0, _ => zero_le_one
  | 1, r => opK_nonneg 1 (fun x => mul_nonneg ((by norm_num : (0 : ℝ) ≤ 3 / 4).trans (phi_ge _))
      zero_le_one) r
  | N + 2, r => by
    rw [field_rec (N + 2) (by omega)]
    exact tsum_nonneg fun h => mul_nonneg (pairLaw_nonneg h)
      (mul_nonneg ((by norm_num : (0 : ℝ) ≤ 3 / 4).trans (phi_ge _)) (field_nonneg N _))

theorem summable_pairLaw_mul {x : ℕ → ℝ} (h0 : ∀ h, 0 ≤ x h) (h1 : ∀ h, x h ≤ 1) :
    Summable fun h => pairLaw h * x h :=
  summable_pairLaw.of_nonneg_of_le (fun h => mul_nonneg (pairLaw_nonneg h) (h0 h))
    (fun h => mul_le_of_le_one_right (pairLaw_nonneg h) (h1 h))

theorem tsum_pairLaw_mul_le_one {x : ℕ → ℝ} (h0 : ∀ h, 0 ≤ x h) (h1 : ∀ h, x h ≤ 1) :
    ∑' h, pairLaw h * x h ≤ 1 :=
  (Summable.tsum_le_tsum (fun h => mul_le_of_le_one_right (pairLaw_nonneg h) (h1 h))
    (summable_pairLaw_mul h0 h1) summable_pairLaw).trans_eq tsum_pairLaw

theorem mul_le_one_of {a b : ℝ} (ha : a ≤ 1) (hb0 : 0 ≤ b) (hb1 : b ≤ 1) : a * b ≤ 1 :=
  (mul_le_mul_of_nonneg_right ha hb0).trans (by rw [one_mul]; exact hb1)

theorem phi_nonneg (t : ℝ) : 0 ≤ phi t := (by norm_num : (0 : ℝ) ≤ 3 / 4).trans (phi_ge t)

theorem field_le_one : ∀ (N : ℕ) (r : (ZMod (3 ^ N))ˣ), field N r ≤ 1
  | 0, _ => le_refl _
  | 1, r => tsum_pairLaw_mul_le_one (fun h => mul_nonneg (phi_nonneg _) zero_le_one)
      (fun h => mul_le_one_of (phi_le _) zero_le_one le_rfl)
  | N + 2, r => by
    rw [field_rec (N + 2) (by omega)]
    exact tsum_pairLaw_mul_le_one (fun h => mul_nonneg (phi_nonneg _) (field_nonneg N _))
      (fun h => mul_le_one_of (phi_le _) (field_nonneg N _) (field_le_one N _))

/-- A positive lower bound on a dilation average of a function bounded below. -/
theorem opK_ge (m : ℕ) {g : (ZMod (3 ^ m))ˣ → ℝ} {c : ℝ} (hg : ∀ x, c ≤ g x) (hc : 0 ≤ c)
    (s : (ZMod (3 ^ m))ˣ) : c ≤ opK m g s := by
  have hg0 : ∀ x, 0 ≤ g x := fun x => hc.trans (hg x)
  calc c = ∑' b, pairLaw b * c := by rw [tsum_mul_right, tsum_pairLaw, one_mul]
    _ ≤ opK m g s := Summable.tsum_le_tsum (fun b => mul_le_mul_of_nonneg_left (hg _)
        (pairLaw_nonneg b)) (summable_pairLaw.mul_right c)
        (summable_opW_term m pairLaw_nonneg summable_pairLaw g s)

theorem tsum_pairLaw_mul_pos {x : ℕ → ℝ} (h0 : ∀ h, 0 ≤ x h) (h1 : ∀ h, x h ≤ 1) (h2 : 0 < x 2) :
    0 < ∑' h, pairLaw h * x h := by
  refine lt_of_lt_of_le ?_ ((summable_pairLaw_mul h0 h1).le_tsum 2 fun h _ =>
    mul_nonneg (pairLaw_nonneg h) (h0 h))
  have : pairLaw 2 = 1 / 4 := by norm_num [pairLaw]
  rw [this]
  positivity

theorem field_pos : ∀ (N : ℕ) (r : (ZMod (3 ^ N))ˣ), 0 < field N r
  | 0, _ => zero_lt_one
  | 1, r => lt_of_lt_of_le (by norm_num : (0 : ℝ) < 3 / 4)
      (opK_ge 1 (fun x => by rw [phased, mul_one]; exact phi_ge _) (by norm_num) r)
  | N + 2, r => by
    rw [field_rec (N + 2) (by omega)]
    exact tsum_pairLaw_mul_pos (fun h => mul_nonneg (phi_nonneg _) (field_nonneg N _))
      (fun h => mul_le_one_of (phi_le _) (field_nonneg N _) (field_le_one N _))
      (mul_pos (lt_of_lt_of_le (by norm_num) (phi_ge _)) (field_pos N _))

/-! ### The conditional moment decay -/

theorem rate_bound : 9 * (7 / 8 : ℝ) ^ 64 + (1 - (7 / 8 : ℝ) ^ 64 - 64 * (7 / 8 : ℝ) ^ 63 / 8) *
    (153 / 98) * (3 / 5 : ℝ) ^ (1 - 2 / (64 : ℝ)) ≤ 31 / 32 := by
  have hx : (153 / 98 : ℝ) * (3 / 5 : ℝ) ^ (1 - 2 / (64 : ℝ)) ≤ 24 / 25 := by
    set x := (3 / 5 : ℝ) ^ (1 - 2 / (64 : ℝ))
    have hx0 : 0 ≤ x := Real.rpow_nonneg (by norm_num) _
    have hx32 : x ^ 32 = (3 / 5 : ℝ) ^ 31 := by
      rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]
      norm_num
    by_contra hlt
    rw [not_le] at hlt
    have := pow_lt_pow_left₀ hlt (by norm_num) (show (32 : ℕ) ≠ 0 by norm_num)
    rw [mul_pow, hx32] at this
    norm_num at this
  have hW : 0 ≤ 1 - (7 / 8 : ℝ) ^ 64 - 64 * (7 / 8 : ℝ) ^ 63 / 8 := by norm_num
  calc 9 * (7 / 8 : ℝ) ^ 64 + (1 - (7 / 8 : ℝ) ^ 64 - 64 * (7 / 8 : ℝ) ^ 63 / 8) *
        (153 / 98) * (3 / 5 : ℝ) ^ (1 - 2 / (64 : ℝ))
      = 9 * (7 / 8 : ℝ) ^ 64 + (1 - (7 / 8 : ℝ) ^ 64 - 64 * (7 / 8 : ℝ) ^ 63 / 8) *
        ((153 / 98) * (3 / 5 : ℝ) ^ (1 - 2 / (64 : ℝ))) := by ring
    _ ≤ 9 * (7 / 8 : ℝ) ^ 64 + (1 - (7 / 8 : ℝ) ^ 64 - 64 * (7 / 8 : ℝ) ^ 63 / 8) * (24 / 25) := by
        gcongr
    _ ≤ 31 / 32 := by norm_num

theorem moment_pos (n : ℕ) : 0 < moment n 64 := by
  unfold moment
  exact lt_of_lt_of_le (pow_pos (field_pos n 1) 64)
    (Finset.single_le_sum (f := fun r => field n r ^ 64) (fun r _ => pow_nonneg (field_nonneg n r) _)
      (Finset.mem_univ 1))

/-- One smoothing step: `R_(m+2) ≤ (31/32) R_m` when `sigma_m ≤ 3/5`. -/
theorem moment_step (m : ℕ) (hm : 1 ≤ m) (hσ : smoothing m 64 ≤ 3 / 5) :
    moment (m + 2) 64 ≤ 31 / 32 * moment m 64 := by
  have h := operatorInequality_holds m hm 64 (by norm_num) (field m) (field_nonneg m)
    ⟨1, (field_pos m 1).ne'⟩
  have hfield : ∀ r, field (m + 2) r = opK (m + 2) (phased (m + 2) fun r =>
      field m (lift m (m + 2) (by omega) r)) r := by
    intro r
    obtain ⟨k, rfl⟩ : ∃ k, m = k + 1 := ⟨m - 1, by omega⟩
    rfl
  have hR : moment (m + 2) 64 = ∑ r, opK (m + 2) (phased (m + 2) fun r =>
      field m (lift m (m + 2) (by omega) r)) r ^ 64 := by
    unfold moment; simp_rw [hfield]
  rw [hR]
  refine h.trans ?_
  have hσ0 : 0 ≤ smoothing m 64 := div_nonneg (Finset.sum_nonneg fun s _ => pow_nonneg
    (opK_nonneg m (field_nonneg m) s) _) (moment_pos m).le
  have hrp : smoothing m 64 ^ (1 - 2 / ((64 : ℕ) : ℝ)) ≤ (3 / 5 : ℝ) ^ (1 - 2 / (64 : ℝ)) := by
    push_cast
    exact Real.rpow_le_rpow hσ0 hσ (by norm_num)
  have hW : 0 ≤ 1 - (7 / 8 : ℝ) ^ 64 - ((64 : ℕ) : ℝ) * (7 / 8 : ℝ) ^ (64 - 1) / 8 := by norm_num
  have := moment_pos m
  calc (9 * (7 / 8 : ℝ) ^ 64 + (1 - (7 / 8 : ℝ) ^ 64 - ((64 : ℕ) : ℝ) * (7 / 8 : ℝ) ^ (64 - 1) / 8) *
        (153 / 98) * ((∑ s, opK m (field m) s ^ 64) / ∑ s, field m s ^ 64) ^
          (1 - 2 / ((64 : ℕ) : ℝ))) * ∑ s, field m s ^ 64
      = (9 * (7 / 8 : ℝ) ^ 64 + (1 - (7 / 8 : ℝ) ^ 64 - ((64 : ℕ) : ℝ) * (7 / 8 : ℝ) ^ (64 - 1) / 8) *
        (153 / 98) * smoothing m 64 ^ (1 - 2 / ((64 : ℕ) : ℝ))) * moment m 64 := rfl
    _ ≤ (9 * (7 / 8 : ℝ) ^ 64 + (1 - (7 / 8 : ℝ) ^ 64 - 64 * (7 / 8 : ℝ) ^ 63 / 8) *
        (153 / 98) * (3 / 5 : ℝ) ^ (1 - 2 / (64 : ℝ))) * moment m 64 := by
        gcongr
        norm_num
    _ ≤ 31 / 32 * moment m 64 := by gcongr; exact rate_bound

/-- Eventual smoothing gives `R_(n,64) ≤ C (31/32)^(n/2)` for all `n`. -/
theorem moment_decay (hM : ∃ M : ℕ, ∀ m : ℕ, M ≤ m → smoothing m 64 ≤ 3 / 5) :
    ∃ C : ℝ, ∀ n : ℕ, moment n 64 ≤ C * (31 / 32 : ℝ) ^ ((n : ℝ) / 2) := by
  obtain ⟨M, hM⟩ := hM
  set ρ : ℝ := 31 / 32
  have hρ : 0 < ρ := by norm_num
  set C := ∑ j ∈ Finset.range (M + 3), moment j 64 / ρ ^ ((j : ℝ) / 2)
  refine ⟨C, fun n => ?_⟩
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    by_cases hn : n < M + 3
    · have hpos : 0 < ρ ^ ((n : ℝ) / 2) := Real.rpow_pos_of_pos hρ _
      have hle : moment n 64 / ρ ^ ((n : ℝ) / 2) ≤ C :=
        Finset.single_le_sum (f := fun j => moment j 64 / ρ ^ ((j : ℝ) / 2))
          (fun j _ => div_nonneg (moment_pos j).le (Real.rpow_pos_of_pos hρ _).le)
          (Finset.mem_range.mpr hn)
      calc moment n 64 = moment n 64 / ρ ^ ((n : ℝ) / 2) * ρ ^ ((n : ℝ) / 2) := by
            field_simp
        _ ≤ C * ρ ^ ((n : ℝ) / 2) := mul_le_mul_of_nonneg_right hle hpos.le
    · obtain ⟨m, rfl⟩ : ∃ m, n = m + 2 := ⟨n - 2, by omega⟩
      have hstep := moment_step m (by omega) (hM m (by omega))
      have hih := ih m (by omega)
      have e : ρ ^ (((m + 2 : ℕ) : ℝ) / 2) = ρ * ρ ^ ((m : ℝ) / 2) := by
        rw [show ((m + 2 : ℕ) : ℝ) / 2 = 1 + (m : ℝ) / 2 by push_cast; ring,
          Real.rpow_add hρ, Real.rpow_one]
      rw [e]
      calc moment (m + 2) 64 ≤ ρ * moment m 64 := hstep
        _ ≤ ρ * (C * ρ ^ ((m : ℝ) / 2)) := mul_le_mul_of_nonneg_left hih hρ.le
        _ = C * (ρ * ρ ^ ((m : ℝ) / 2)) := by ring

/-- Eventual smoothing gives uniform exponential decay of the field on units. -/
theorem field_decay (hM : ∃ M : ℕ, ∀ m : ℕ, M ≤ m → smoothing m 64 ≤ 3 / 5) :
    ∃ C δ : ℝ, 0 < δ ∧ ∀ n : ℕ, ∀ r : (ZMod (3 ^ n))ˣ, field n r ≤ C * Real.exp (-δ * n) := by
  obtain ⟨C, hC⟩ := moment_decay hM
  set δ : ℝ := -Real.log (31 / 32) / 128
  have hlog : Real.log (31 / 32) < 0 := Real.log_neg (by norm_num) (by norm_num)
  have hδ : 0 < δ := by simp only [δ]; linarith
  set C' := max C 1
  refine ⟨C', δ, hδ, fun n r => ?_⟩
  have h1 : field n r ^ 64 ≤ moment n 64 :=
    Finset.single_le_sum (f := fun r => field n r ^ 64)
      (fun r _ => pow_nonneg (field_nonneg n r) _) (Finset.mem_univ r)
  have h2 : (31 / 32 : ℝ) ^ ((n : ℝ) / 2) = Real.exp (-δ * n) ^ 64 := by
    rw [Real.rpow_def_of_pos (by norm_num), ← Real.exp_nat_mul]
    congr 1
    simp only [δ]
    push_cast
    ring
  have hC'1 : 1 ≤ C' := le_max_right _ _
  have h3 : C ≤ C' ^ 64 := (le_max_left _ _).trans (le_self_pow₀ hC'1 (by norm_num))
  have h4 : field n r ^ 64 ≤ (C' * Real.exp (-δ * n)) ^ 64 := by
    rw [mul_pow]
    calc field n r ^ 64 ≤ C * (31 / 32 : ℝ) ^ ((n : ℝ) / 2) := h1.trans (hC n)
      _ ≤ C' ^ 64 * Real.exp (-δ * n) ^ 64 := by
          rw [h2]; exact mul_le_mul_of_nonneg_right h3 (by positivity)
  exact (pow_le_pow_iff_left₀ (field_nonneg n r) (by positivity) (by norm_num)).mp h4

/-! ### The joint law: characters, letter weights and reached coefficients -/

/-- The residue `2^(-1)` modulo `3^n`. -/
noncomputable def uN (n : ℕ) : ZMod (3 ^ n) := (((twoUnit n)⁻¹ : (ZMod (3 ^ n))ˣ) : ZMod (3 ^ n))

theorem two_mul_uN (n : ℕ) : (2 : ZMod (3 ^ n)) * uN n = 1 := by
  rw [uN, ← coe_twoUnit n, ← Units.val_mul, mul_inv_cancel, Units.val_one]

/-- The character `chi(x) = exp(-2 pi i xi x/3^n)` on `ZMod (3^n)`. -/
noncomputable def chi (n : ℕ) (ξ : ℤ) (x : ZMod (3 ^ n)) : ℂ :=
  Complex.exp (-2 * π * Complex.I * ξ * (x.val : ℝ) / 3 ^ n)

theorem chi_natCast (n : ℕ) (ξ : ℤ) (k : ℕ) :
    chi n ξ (k : ZMod (3 ^ n)) = Complex.exp (-2 * π * Complex.I * ξ * (k : ℂ) / 3 ^ n) := by
  rw [chi, ZMod.val_natCast]
  have hk : (k : ℂ) = ((k % 3 ^ n : ℕ) : ℂ) + 3 ^ n * ((k / 3 ^ n : ℕ) : ℂ) := by
    exact_mod_cast (Nat.mod_add_div k (3 ^ n)).symm
  have h3 : (3 : ℂ) ^ n ≠ 0 := pow_ne_zero _ (by norm_num)
  rw [hk, mul_add, add_div, Complex.exp_add]
  have : -2 * π * Complex.I * ξ * (3 ^ n * ((k / 3 ^ n : ℕ) : ℂ)) / 3 ^ n =
      ((-(ξ * ((k / 3 ^ n : ℕ) : ℤ)) : ℤ) : ℂ) * (2 * π * Complex.I) := by
    rw [Int.cast_neg, Int.cast_mul, Int.cast_natCast]
    field_simp
  rw [this, Complex.exp_int_mul_two_pi_mul_I, mul_one]
  push_cast
  ring_nf

theorem chi_add (n : ℕ) (ξ : ℤ) (x y : ZMod (3 ^ n)) : chi n ξ (x + y) = chi n ξ x * chi n ξ y := by
  have hx : x = ((x.val : ℕ) : ZMod (3 ^ n)) := (ZMod.natCast_zmod_val x).symm
  have hy : y = ((y.val : ℕ) : ZMod (3 ^ n)) := (ZMod.natCast_zmod_val y).symm
  rw [hx, hy, ← Nat.cast_add, chi_natCast, chi_natCast, chi_natCast, ← Complex.exp_add]
  congr 1
  push_cast
  ring

theorem norm_chi (n : ℕ) (ξ : ℤ) (x : ZMod (3 ^ n)) : ‖chi n ξ x‖ = 1 := by
  rw [chi, show -2 * π * Complex.I * ξ * ((x.val : ℝ) : ℂ) / 3 ^ n =
    ((-2 * π * ξ * x.val / 3 ^ n : ℝ) : ℂ) * Complex.I by push_cast; ring]
  exact Complex.norm_exp_ofReal_mul_I _

theorem chi_mul_conj (n : ℕ) (ξ : ℤ) (x y : ZMod (3 ^ n)) :
    chi n ξ x * (starRingEnd ℂ) (chi n ξ y) = chi n ξ (x - y) := by
  have h : chi n ξ (x - y) * chi n ξ y = chi n ξ x := by rw [← chi_add, sub_add_cancel]
  rw [← h, mul_assoc, Complex.mul_conj, Complex.normSq_eq_norm_sq, norm_chi]
  simp

theorem chi_re (n : ℕ) (ξ : ℤ) (x : ZMod (3 ^ n)) :
    (chi n ξ x).re = Real.cos (2 * π * ξ * x.val / 3 ^ n) := by
  rw [chi, show -2 * π * Complex.I * ξ * ((x.val : ℝ) : ℂ) / 3 ^ n =
    ((-(2 * π * ξ * x.val / 3 ^ n) : ℝ) : ℂ) * Complex.I by push_cast; ring,
    Complex.exp_ofReal_mul_I_re, Real.cos_neg]

/-- The letter law `P(a = y) = 2^(-y)`, `y ≥ 1`, extended by zero at `y = 0`. -/
noncomputable def lw (y : ℕ) : ℝ := if y = 0 then 0 else (1 / 2) ^ y

theorem lw_nonneg (y : ℕ) : 0 ≤ lw y := by
  unfold lw; split_ifs <;> positivity

theorem lw_succ (x : ℕ) : lw (x + 1) = (1 / 2) ^ (x + 1) := by simp [lw]

theorem hasSum_lw_mul (t : ℝ) (ht0 : 0 ≤ t) (ht : t < 2) :
    HasSum (fun y => lw y * t ^ y) (t / (2 - t)) := by
  rw [← hasSum_nat_add_iff' 1]
  simp only [Finset.sum_range_one, lw, if_pos, pow_zero, zero_mul, sub_zero]
  have hg := hasSum_geometric_of_lt_one (r := t / 2) (by positivity) (by linarith)
  have := hg.mul_left (t / 2)
  convert this using 1
  · funext y
    simp only [Nat.add_eq_zero_iff, one_ne_zero, and_false, if_false]
    rw [← mul_pow, pow_succ]
    ring
  · field_simp

theorem hasSum_lw : HasSum lw 1 := by
  have := hasSum_lw_mul 1 zero_le_one (by norm_num)
  simp only [one_pow, mul_one] at this
  norm_num at this
  exact this

/-- The reached coefficients `c_j(A) = E[chi(Y_j) 1_(A_j = A)]` by the prefix recursion
`c_(j+1)(B) = chi(3^j 2^(-B)) sum_(A + y = B) c_j(A) 2^(-y)`. -/
noncomputable def coef (n : ℕ) (ξ : ℤ) : ℕ → ℕ → ℂ
  | 0, A => if A = 0 then 1 else 0
  | j + 1, B => chi n ξ (3 ^ j * uN n ^ B) *
      ∑ kl ∈ antidiagonal B, coef n ξ j kl.1 * (lw kl.2 : ℂ)

/-- The height law `P(A_j = A)`. -/
noncomputable def prob : ℕ → ℕ → ℝ
  | 0, A => if A = 0 then 1 else 0
  | j + 1, B => ∑ kl ∈ antidiagonal B, prob j kl.1 * lw kl.2

theorem prob_nonneg : ∀ (j A : ℕ), 0 ≤ prob j A
  | 0, A => by unfold prob; split_ifs <;> norm_num
  | j + 1, B => Finset.sum_nonneg fun kl _ => mul_nonneg (prob_nonneg j _) (lw_nonneg _)

theorem norm_coef_le (n : ℕ) (ξ : ℤ) : ∀ (j A : ℕ), ‖coef n ξ j A‖ ≤ prob j A
  | 0, A => by unfold coef prob; split_ifs <;> simp
  | j + 1, B => by
    rw [coef, prob, norm_mul, norm_chi, one_mul]
    refine (norm_sum_le _ _).trans (Finset.sum_le_sum fun kl _ => ?_)
    rw [norm_mul, Complex.norm_real, Real.norm_eq_abs, abs_of_nonneg (lw_nonneg _)]
    exact mul_le_mul_of_nonneg_right (norm_coef_le n ξ j _) (lw_nonneg _)

theorem hasSum_prob_mul (t : ℝ) (ht0 : 0 ≤ t) (ht : t < 2) :
    ∀ j : ℕ, HasSum (fun A => prob j A * t ^ A) ((t / (2 - t)) ^ j)
  | 0 => by
    simp only [prob, pow_zero]
    convert hasSum_ite_eq 0 (1 : ℝ) using 1
    funext A
    split_ifs <;> simp_all
  | j + 1 => by
    have ih := hasSum_prob_mul t ht0 ht j
    have hl := hasSum_lw_mul t ht0 ht
    have hf : Summable fun A => ‖prob j A * t ^ A‖ :=
      ih.summable.congr fun A => by
        rw [Real.norm_eq_abs, abs_of_nonneg (mul_nonneg (prob_nonneg j A) (pow_nonneg ht0 A))]
    have hg : Summable fun y => ‖lw y * t ^ y‖ :=
      hl.summable.congr fun y => by
        rw [Real.norm_eq_abs, abs_of_nonneg (mul_nonneg (lw_nonneg y) (pow_nonneg ht0 y))]
    have e := tsum_mul_tsum_eq_tsum_sum_antidiagonal_of_summable_norm hf hg
    rw [ih.tsum_eq, hl.tsum_eq] at e
    have hs := summable_sum_mul_antidiagonal_of_summable_norm' hf ih.summable hg hl.summable
    rw [pow_succ, e]
    convert hs.hasSum using 1
    funext B
    rw [prob, Finset.sum_mul]
    refine Finset.sum_congr rfl fun kl hkl => ?_
    rw [HasAntidiagonal.mem_antidiagonal] at hkl
    rw [← hkl, pow_add]
    ring

theorem hasSum_prob (j : ℕ) : HasSum (prob j) 1 := by
  have := hasSum_prob_mul 1 zero_le_one (by norm_num) j
  simp only [one_pow, mul_one] at this
  norm_num at this
  exact this

theorem prob_le_one (j A : ℕ) : prob j A ≤ 1 :=
  (hasSum_prob j).summable.le_tsum A (fun B _ => prob_nonneg j B) |>.trans_eq (hasSum_prob j).tsum_eq

/-- Reindex a summable family on `ℕ × ℕ` along the antidiagonals. -/
theorem tsum_prod_eq_antidiag {E : Type*} [NormedAddCommGroup E] [CompleteSpace E]
    (F : ℕ × ℕ → E) (h : Summable F) :
    ∑' p, F p = ∑' n, ∑ kl ∈ antidiagonal n, F kl := by
  conv_rhs => congr; ext; rw [← Finset.sum_finset_coe, ← tsum_fintype (L := .unconditional _)]
  rw [← Finset.HasAntidiagonal.sigmaAntidiagonalEquivProd.tsum_eq F]
  exact (Finset.HasAntidiagonal.sigmaAntidiagonalEquivProd.summable_iff.mpr h).tsum_sigma'
    (fun n => (hasSum_fintype _).summable)

/-! ### Words and the reached coefficients -/

/-- The weight `prod_i 2^(-(a_i + 1))` of a word. -/
noncomputable def wt {j : ℕ} (a : Fin j → ℕ) : ℝ := ∏ i, (1 / 2 : ℝ) ^ (a i + 1)

/-- The offset `sum_k 3^k 2^(-A_(k+1))` of a word of length `j` in `ZMod (3^n)`. -/
noncomputable def offW (n : ℕ) {j : ℕ} (a : Fin j → ℕ) : ZMod (3 ^ n) :=
  ∑ k : Fin j, 3 ^ (k : ℕ) * uN n ^ prefixHeight a (k + 1)

theorem prefixHeight_snoc {j : ℕ} (a : Fin j → ℕ) (x k : ℕ) :
    prefixHeight (Fin.snoc (α := fun _ => ℕ) a x) k =
      prefixHeight a k + if j < k then x + 1 else 0 := by
  unfold prefixHeight
  rw [Fin.sum_univ_castSucc]
  simp [Fin.snoc_castSucc, Fin.snoc_last]

theorem prefixHeight_of_le {j : ℕ} (a : Fin j → ℕ) {k : ℕ} (hk : j ≤ k) :
    prefixHeight a k = prefixHeight a j := by
  unfold prefixHeight
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [if_pos (by omega), if_pos i.isLt]

theorem wt_snoc {j : ℕ} (a : Fin j → ℕ) (x : ℕ) :
    wt (Fin.snoc (α := fun _ => ℕ) a x) = wt a * (1 / 2 : ℝ) ^ (x + 1) := by
  unfold wt
  rw [Fin.prod_univ_castSucc]
  simp [Fin.snoc_castSucc, Fin.snoc_last]

theorem offW_snoc (n : ℕ) {j : ℕ} (a : Fin j → ℕ) (x : ℕ) :
    offW n (Fin.snoc (α := fun _ => ℕ) a x) =
      offW n a + 3 ^ j * uN n ^ (prefixHeight a j + (x + 1)) := by
  unfold offW
  rw [Fin.sum_univ_castSucc]
  congr 1
  · refine Finset.sum_congr rfl fun k _ => ?_
    rw [prefixHeight_snoc, if_neg (by simp), add_zero, Fin.val_castSucc]
  · rw [prefixHeight_snoc, if_pos (by simp), Fin.val_last, prefixHeight_of_le a (by omega)]

theorem norm_half_pow (x : ℕ) : ‖(1 / 2 : ℂ) ^ (x + 1)‖ = (1 / 2 : ℝ) ^ (x + 1) := by
  rw [norm_pow, norm_div, norm_one, Complex.norm_two]

/-- Words of length `j + 1` are words of length `j` with a last letter. -/
def snocE (j : ℕ) : (Fin j → ℕ) × ℕ ≃ (Fin (j + 1) → ℕ) :=
  (Equiv.prodComm _ _).trans (Fin.snocEquiv fun _ => ℕ)

theorem snocE_apply (j : ℕ) (a : Fin j → ℕ) (x : ℕ) :
    snocE j (a, x) = (Fin.snoc (α := fun _ => ℕ) a x) := rfl

theorem hasSum_half_succ : HasSum (fun x : ℕ => (1 / 2 : ℝ) ^ (x + 1)) 1 := by
  have := (hasSum_geometric_of_lt_one (r := (1 / 2 : ℝ)) (by norm_num) (by norm_num)).mul_left
    (1 / 2)
  convert this using 1
  · funext x; ring
  · norm_num

theorem wt_nonneg {j : ℕ} (a : Fin j → ℕ) : 0 ≤ wt a :=
  Finset.prod_nonneg fun i _ => by positivity

theorem hasSum_wt (j : ℕ) : HasSum (fun a : Fin j → ℕ => wt a) 1 := by
  induction j with
  | zero =>
    have h0 : ∀ a : Fin 0 → ℕ, a = Fin.elim0 := fun a => funext fun i => i.elim0
    have := hasSum_single (f := fun a : Fin 0 → ℕ => wt a) (Fin.elim0 : Fin 0 → ℕ)
      (fun b hb => absurd (h0 b) hb)
    have hw : wt (Fin.elim0 : Fin 0 → ℕ) = 1 := by simp [wt]
    rwa [hw] at this
  | succ j ih =>
    rw [← (snocE j).hasSum_iff]
    have hsm : Summable fun p : (Fin j → ℕ) × ℕ => wt p.1 * (1 / 2 : ℝ) ^ (p.2 + 1) :=
      Summable.mul_of_nonneg (f := fun a : Fin j → ℕ => wt a)
        (g := fun x : ℕ => (1 / 2 : ℝ) ^ (x + 1)) ih.summable hasSum_half_succ.summable
        (fun a => wt_nonneg a) (fun x => pow_nonneg (by norm_num) _)
    have h := ih.mul hasSum_half_succ hsm
    rw [mul_one] at h
    have hfun : ((fun a : Fin (j + 1) → ℕ => wt a) ∘ snocE j) =
        fun p : (Fin j → ℕ) × ℕ => wt p.1 * (1 / 2 : ℝ) ^ (p.2 + 1) := by
      funext p
      obtain ⟨a, x⟩ := p
      exact wt_snoc a x
    rw [hfun]
    exact h

/-- The convolution step behind the prefix recursion. -/
theorem tsum_coef_conv (n : ℕ) (ξ : ℤ) (j : ℕ) (G : ℕ → ℂ) (M : ℝ) (hG : ∀ B, ‖G B‖ ≤ M) :
    ∑' A, coef n ξ j A * ∑' x : ℕ, (1 / 2 : ℂ) ^ (x + 1) * G (A + (x + 1)) =
      ∑' B, (∑ kl ∈ antidiagonal B, coef n ξ j kl.1 * (lw kl.2 : ℂ)) * G B := by
  have hM : 0 ≤ M := (norm_nonneg _).trans (hG 0)
  have hlw : ∀ A, ∑' x : ℕ, (1 / 2 : ℂ) ^ (x + 1) * G (A + (x + 1)) =
      ∑' y : ℕ, (lw y : ℂ) * G (A + y) := by
    intro A
    have hs : Summable fun y : ℕ => (lw y : ℂ) * G (A + y) :=
      Summable.of_norm_bounded (hasSum_lw.summable.mul_right M) fun y => by
        rw [norm_mul, Complex.norm_real, Real.norm_eq_abs, abs_of_nonneg (lw_nonneg y)]
        exact mul_le_mul_of_nonneg_left (hG _) (lw_nonneg y)
    rw [hs.tsum_eq_zero_add]
    have : (lw 0 : ℂ) = 0 := by simp [lw]
    rw [this, zero_mul, zero_add]
    refine tsum_congr fun x => ?_
    rw [lw_succ]
    push_cast
    ring
  simp_rw [hlw]
  have hsum : Summable fun p : ℕ × ℕ => coef n ξ j p.1 * ((lw p.2 : ℂ) * G (p.1 + p.2)) := by
    refine Summable.of_norm_bounded (Summable.mul_of_nonneg (hasSum_prob j).summable
      (hasSum_lw.summable.mul_right M) (fun A => prob_nonneg j A)
      (fun y => mul_nonneg (lw_nonneg y) hM)) fun p => ?_
    rw [norm_mul, norm_mul, Complex.norm_real, Real.norm_eq_abs, abs_of_nonneg (lw_nonneg _)]
    exact mul_le_mul (norm_coef_le n ξ j _) (mul_le_mul_of_nonneg_left (hG _) (lw_nonneg _))
      (mul_nonneg (lw_nonneg _) (norm_nonneg _)) (prob_nonneg j _)
  have hrow : ∀ A, Summable fun y => coef n ξ j A * ((lw y : ℂ) * G (A + y)) := fun A =>
    (Summable.of_norm_bounded (hasSum_lw.summable.mul_right M) fun y => by
      rw [norm_mul, Complex.norm_real, Real.norm_eq_abs, abs_of_nonneg (lw_nonneg y)]
      exact mul_le_mul_of_nonneg_left (hG _) (lw_nonneg y)).mul_left (coef n ξ j A)
  simp_rw [← tsum_mul_left]
  rw [← hsum.tsum_prod' hrow, tsum_prod_eq_antidiag _ hsum]
  refine tsum_congr fun B => ?_
  rw [Finset.sum_mul]
  refine Finset.sum_congr rfl fun kl hkl => ?_
  rw [HasAntidiagonal.mem_antidiagonal] at hkl
  rw [hkl]
  ring

/-- The word expansion: summing a bounded function of the height against the
weighted character of the offset gives the reached coefficients. -/
theorem hasSum_words (n : ℕ) (ξ : ℤ) : ∀ (j : ℕ) (Ψ : ℕ → ℂ) (M : ℝ), (∀ A, ‖Ψ A‖ ≤ M) →
    HasSum (fun a : Fin j → ℕ => (wt a : ℂ) * chi n ξ (offW n a) * Ψ (prefixHeight a j))
      (∑' A, coef n ξ j A * Ψ A)
  | 0, Ψ, M, hΨ => by
    have h0 : ∑' A, coef n ξ 0 A * Ψ A = Ψ 0 := by
      rw [tsum_eq_single 0]
      · simp [coef]
      · intro A hA; simp [coef, hA]
    rw [h0]
    convert hasSum_fintype (fun a : Fin 0 → ℕ => (wt a : ℂ) * chi n ξ (offW n a) *
      Ψ (prefixHeight a 0)) using 1
    simp [wt, offW, prefixHeight, chi]
  | j + 1, Ψ, M, hΨ => by
    have hM : 0 ≤ M := (norm_nonneg _).trans (hΨ 0)
    set Ψ' : ℕ → ℂ := fun A => ∑' x : ℕ, (1 / 2 : ℂ) ^ (x + 1) *
      (chi n ξ (3 ^ j * uN n ^ (A + (x + 1))) * Ψ (A + (x + 1)))
    have hrowS : ∀ A, Summable fun x : ℕ => (1 / 2 : ℂ) ^ (x + 1) *
        (chi n ξ (3 ^ j * uN n ^ (A + (x + 1))) * Ψ (A + (x + 1))) := fun A =>
      Summable.of_norm_bounded (hasSum_half_succ.summable.mul_right M) fun x => by
        rw [norm_mul, norm_mul, norm_chi, one_mul, norm_half_pow]
        exact mul_le_mul_of_nonneg_left (hΨ _) (by positivity)
    have hΨ' : ∀ A, ‖Ψ' A‖ ≤ M := by
      intro A
      refine (norm_tsum_le_tsum_norm ?_).trans ?_
      · exact (hasSum_half_succ.summable.mul_right M).of_nonneg_of_le (fun _ => norm_nonneg _)
          fun x => by
            rw [norm_mul, norm_mul, norm_chi, one_mul, norm_half_pow]
            exact mul_le_mul_of_nonneg_left (hΨ _) (by positivity)
      · calc ∑' x : ℕ, ‖(1 / 2 : ℂ) ^ (x + 1) *
              (chi n ξ (3 ^ j * uN n ^ (A + (x + 1))) * Ψ (A + (x + 1)))‖
            ≤ ∑' x : ℕ, (1 / 2 : ℝ) ^ (x + 1) * M := by
              refine Summable.tsum_le_tsum (fun x => ?_) ?_ (hasSum_half_succ.summable.mul_right M)
              · rw [norm_mul, norm_mul, norm_chi, one_mul, norm_half_pow]
                exact mul_le_mul_of_nonneg_left (hΨ _) (by positivity)
              · exact (hasSum_half_succ.summable.mul_right M).of_nonneg_of_le
                  (fun _ => norm_nonneg _) fun x => by
                    rw [norm_mul, norm_mul, norm_chi, one_mul, norm_half_pow]
                    exact mul_le_mul_of_nonneg_left (hΨ _) (by positivity)
          _ = M := by rw [tsum_mul_right, hasSum_half_succ.tsum_eq, one_mul]
    have ih := hasSum_words n ξ j Ψ' M hΨ'
    rw [← (snocE j).hasSum_iff]
    set F : (Fin j → ℕ) × ℕ → ℂ := fun p => (wt p.1 : ℂ) * chi n ξ (offW n p.1) *
      ((1 / 2 : ℂ) ^ (p.2 + 1) * (chi n ξ (3 ^ j * uN n ^ (prefixHeight p.1 j + (p.2 + 1))) *
        Ψ (prefixHeight p.1 j + (p.2 + 1))))
    have hF : (fun a : Fin (j + 1) → ℕ => (wt a : ℂ) * chi n ξ (offW n a) *
        Ψ (prefixHeight a (j + 1))) ∘ snocE j = F := by
      funext p
      obtain ⟨a, x⟩ := p
      simp only [Function.comp, snocE_apply, wt_snoc, offW_snoc, chi_add, prefixHeight_snoc,
        if_pos (Nat.lt_succ_self j), prefixHeight_of_le a (Nat.le_succ j), F]
      push_cast
      ring
    rw [hF]
    have hs : Summable F := by
      refine Summable.of_norm_bounded (Summable.mul_of_nonneg (f := fun a : Fin j → ℕ => wt a)
        (g := fun x : ℕ => (1 / 2 : ℝ) ^ (x + 1) * M) (hasSum_wt j).summable
        (hasSum_half_succ.summable.mul_right M) (fun a => wt_nonneg a)
        (fun x => mul_nonneg (pow_nonneg (by norm_num) _) hM)) fun p => ?_
      simp only [F]
      rw [norm_mul, norm_mul, norm_chi, mul_one, Complex.norm_real, Real.norm_eq_abs,
        abs_of_nonneg (wt_nonneg _), norm_mul, norm_mul, norm_chi, one_mul, norm_half_pow]
      exact mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left (hΨ _) (by positivity))
        (wt_nonneg _)
    convert hs.hasSum using 1
    rw [hs.tsum_prod' (fun a => (hrowS (prefixHeight a j)).mul_left
      ((wt a : ℂ) * chi n ξ (offW n a)))]
    simp only [F]
    simp_rw [tsum_mul_left]
    rw [ih.tsum_eq, tsum_coef_conv n ξ j (fun B => chi n ξ (3 ^ j * uN n ^ B) * Ψ B) M
      (fun B => by rw [norm_mul, norm_chi, one_mul]; exact hΨ B)]
    refine tsum_congr fun B => ?_
    rw [coef]
    ring

theorem offset_eq_offW (n : ℕ) (a : Fin n → ℕ) : offset n a = offW n a := rfl

/-- The joint law as the size transform of the terminal reached coefficients. -/
theorem jointLaw_eq (n : ℕ) (ξ : ℤ) (τ : ℝ) :
    jointLaw n ξ τ = ∑' A, coef n ξ n A * Complex.exp (Complex.I * τ * (A : ℝ)) := by
  have h := hasSum_words n ξ n (fun A => Complex.exp (Complex.I * τ * (A : ℝ))) 1 (fun A => by
    rw [show Complex.I * τ * ((A : ℝ) : ℂ) = ((τ * A : ℝ) : ℂ) * Complex.I by push_cast; ring,
      Complex.norm_exp_ofReal_mul_I])
  rw [← h.tsum_eq]
  unfold jointLaw
  refine tsum_congr fun a => ?_
  rw [offset_eq_offW, Complex.exp_add, chi, wt]
  ring

/-! ### The paired quadratic comparison -/

/-- The two-letter block kernel: `coef (j+2) B = sum_(A ≤ B) pairT j B A * coef j A`. -/
noncomputable def pairT (n : ℕ) (ξ : ℤ) (j B A : ℕ) : ℂ :=
  chi n ξ (3 ^ (j + 1) * uN n ^ B) *
    ∑ A1 ∈ Finset.Ico A (B + 1), (lw (B - A1) : ℂ) * chi n ξ (3 ^ j * uN n ^ A1) * (lw (A1 - A) : ℂ)

theorem coef_two_step (n : ℕ) (ξ : ℤ) (j B : ℕ) :
    coef n ξ (j + 2) B = ∑ A ∈ range (B + 1), pairT n ξ j B A * coef n ξ j A := by
  rw [coef, Finset.Nat.sum_antidiagonal_eq_sum_range_succ
    (fun A1 y => coef n ξ (j + 1) A1 * (lw y : ℂ))]
  simp only [pairT]
  have h1 : ∀ A1, coef n ξ (j + 1) A1 * (lw (B - A1) : ℂ) =
      ∑ A ∈ Finset.Ico 0 (A1 + 1), (lw (B - A1) : ℂ) * chi n ξ (3 ^ j * uN n ^ A1) *
        (lw (A1 - A) : ℂ) * coef n ξ j A := by
    intro A1
    rw [coef, Finset.Nat.sum_antidiagonal_eq_sum_range_succ
      (fun A y => coef n ξ j A * (lw y : ℂ)), Finset.range_eq_Ico, Finset.mul_sum,
      Finset.sum_mul]
    refine Finset.sum_congr rfl fun A _ => ?_
    ring
  simp_rw [h1]
  rw [Finset.range_eq_Ico, ← Finset.sum_Ico_Ico_comm, Finset.mul_sum]
  refine Finset.sum_congr rfl fun A _ => ?_
  rw [mul_assoc, Finset.sum_mul]

/-- The convolution of two letter laws is the paired law. -/
theorem sum_lw_conv (h : ℕ) : ∑ k ∈ range (h + 1), lw (h - k) * lw k = pairLaw h := by
  have hterm : ∀ k ∈ range (h + 1), lw (h - k) * lw k =
      if 0 < k ∧ k < h then (1 / 2 : ℝ) ^ h else 0 := by
    intro k hk
    rw [Finset.mem_range] at hk
    unfold lw
    split_ifs <;> first | omega | (rw [← pow_add, Nat.sub_add_cancel (by omega)]) | simp
  rw [Finset.sum_congr rfl hterm, Finset.sum_ite, Finset.sum_const_zero, add_zero,
    Finset.sum_const, nsmul_eq_mul]
  have hcard : ((range (h + 1)).filter fun k => 0 < k ∧ k < h).card = h - 1 := by
    have : (range (h + 1)).filter (fun k => 0 < k ∧ k < h) = Finset.Ioo 0 h := by
      ext k; simp only [Finset.mem_filter, Finset.mem_range, Finset.mem_Ioo]; omega
    rw [this, Nat.card_Ioo]
    omega
  rw [hcard, pairLaw]
  split_ifs with h2
  · rw [Nat.cast_sub (by omega), Nat.cast_one, one_div_pow]
    field_simp
  · have : h - 1 = 0 ∨ h = 0 := by omega
    rcases this with h0 | h0 <;> simp [h0]

theorem sum_Ico_lw (A B : ℕ) (hAB : A ≤ B) :
    ∑ A1 ∈ Finset.Ico A (B + 1), lw (B - A1) * lw (A1 - A) = pairLaw (B - A) := by
  rw [Finset.sum_Ico_eq_sum_range, show B + 1 - A = (B - A) + 1 by omega, ← sum_lw_conv]
  refine Finset.sum_congr rfl fun k hk => ?_
  rw [Finset.mem_range] at hk
  congr 2 <;> omega

theorem norm_pairT_le (n : ℕ) (ξ : ℤ) (j B A : ℕ) (hAB : A ≤ B) :
    ‖pairT n ξ j B A‖ ≤ pairLaw (B - A) := by
  rw [pairT, norm_mul, norm_chi, one_mul, ← sum_Ico_lw A B hAB]
  refine (norm_sum_le _ _).trans (Finset.sum_le_sum fun A1 _ => ?_)
  rw [norm_mul, norm_mul, norm_chi, mul_one, Complex.norm_real, Complex.norm_real, Real.norm_eq_abs,
    Real.norm_eq_abs, abs_of_nonneg (lw_nonneg _), abs_of_nonneg (lw_nonneg _)]

theorem norm_pairT_three (n : ℕ) (ξ : ℤ) (j C : ℕ) :
    ‖pairT n ξ j (C + 3) C‖ ^ 2 = (1 + (chi n ξ (3 ^ j * 2 * uN n ^ (C + 3))).re) / 32 := by
  have hsum : ∑ A1 ∈ Finset.Ico C (C + 3 + 1), (lw (C + 3 - A1) : ℂ) *
      chi n ξ (3 ^ j * uN n ^ A1) * (lw (A1 - C) : ℂ) =
      (1 / 8) * (chi n ξ (3 ^ j * uN n ^ (C + 1)) + chi n ξ (3 ^ j * uN n ^ (C + 2))) := by
    rw [Finset.sum_Ico_eq_sum_range, show C + 3 + 1 - C = 4 by omega]
    simp only [Finset.sum_range_succ, Finset.sum_range_zero, zero_add,
      show C + 3 - (C + 0) = 3 by omega, show C + 3 - (C + 1) = 2 by omega,
      show C + 3 - (C + 2) = 1 by omega, show C + 3 - (C + 3) = 0 by omega,
      show C + 0 - C = 0 by omega, show C + 1 - C = 1 by omega, show C + 2 - C = 2 by omega,
      show C + 3 - C = 3 by omega, lw]
    norm_num
    ring
  have hdiff : 3 ^ j * uN n ^ (C + 1) - 3 ^ j * uN n ^ (C + 2) =
      (3 ^ j * 2 * uN n ^ (C + 3) : ZMod (3 ^ n)) := by
    have h := two_mul_uN n
    linear_combination (-(3 ^ j * uN n ^ (C + 1) * (1 + uN n))) * h
  have hz : ‖chi n ξ (3 ^ j * uN n ^ (C + 1)) + chi n ξ (3 ^ j * uN n ^ (C + 2))‖ ^ 2 =
      2 + 2 * (chi n ξ (3 ^ j * 2 * uN n ^ (C + 3))).re := by
    rw [← Complex.normSq_eq_norm_sq, Complex.normSq_add, Complex.normSq_eq_norm_sq,
      Complex.normSq_eq_norm_sq, norm_chi, norm_chi, chi_mul_conj, hdiff]
    ring
  have h8 : ‖(1 / 8 : ℂ)‖ = 1 / 8 := by norm_num
  rw [pairT, hsum, norm_mul, norm_chi, one_mul, norm_mul, h8, mul_pow, hz]
  ring

theorem chi_re_ge (n : ℕ) (ξ : ℤ) (x : ZMod (3 ^ n)) : -1 ≤ (chi n ξ x).re := by
  have := Complex.abs_re_le_norm (chi n ξ x)
  rw [norm_chi] at this
  linarith [neg_abs_le (chi n ξ x).re]

theorem chi_re_le (n : ℕ) (ξ : ℤ) (x : ZMod (3 ^ n)) : (chi n ξ x).re ≤ 1 := by
  have := Complex.abs_re_le_norm (chi n ξ x)
  rw [norm_chi] at this
  linarith [le_abs_self (chi n ξ x).re]

theorem sum_range_reflect' (f : ℕ → ℝ) (B : ℕ) :
    ∑ A ∈ range (B + 1), f (B - A) = ∑ A ∈ range (B + 1), f A := by
  have := Finset.sum_range_reflect f (B + 1)
  simp only [Nat.add_sub_cancel] at this
  exact this

theorem sum_pairLaw_range_le (B : ℕ) : ∑ A ∈ range (B + 1), pairLaw (B - A) ≤ 1 := by
  rw [sum_range_reflect' pairLaw B]
  exact (summable_pairLaw.sum_le_tsum _ fun h _ => pairLaw_nonneg h).trans_eq tsum_pairLaw

/-- The paired comparison `|c_(j+2)(B)|^2 ≤ phi_j(B) (P_2 |c_j|^2)(B)`. -/
theorem pair_step (n : ℕ) (ξ : ℤ) (j B : ℕ) :
    ‖coef n ξ (j + 2) B‖ ^ 2 ≤ (7 / 8 + (chi n ξ (3 ^ j * 2 * uN n ^ B)).re / 8) *
      ∑ A ∈ range (B + 1), pairLaw (B - A) * ‖coef n ξ j A‖ ^ 2 := by
  set R := (chi n ξ (3 ^ j * 2 * uN n ^ B)).re
  have hR := chi_re_ge n ξ (3 ^ j * 2 * uN n ^ B)
  set ρ : ℕ → ℝ := fun A => if A + 3 = B then (1 + R) / 2 else 1
  have hρ0 : ∀ A, 0 ≤ ρ A := fun A => by simp only [ρ]; split_ifs <;> linarith
  have hT : ∀ A ∈ range (B + 1), ‖pairT n ξ j B A‖ ^ 2 ≤ pairLaw (B - A) ^ 2 * ρ A := by
    intro A hA
    rw [Finset.mem_range] at hA
    simp only [ρ]
    split_ifs with h3
    · subst h3
      rw [norm_pairT_three, show A + 3 - A = 3 by omega]
      norm_num [pairLaw]
      linarith
    · rw [mul_one]
      exact pow_le_pow_left₀ (norm_nonneg _) (norm_pairT_le n ξ j B A (by omega)) 2
  have hcs : (∑ A ∈ range (B + 1), ‖pairT n ξ j B A‖ * ‖coef n ξ j A‖) ^ 2 ≤
      (∑ A ∈ range (B + 1), pairLaw (B - A) * ρ A) *
        ∑ A ∈ range (B + 1), pairLaw (B - A) * ‖coef n ξ j A‖ ^ 2 := by
    refine Finset.sum_sq_le_sum_mul_sum_of_sq_le_mul _
      (fun A _ => mul_nonneg (pairLaw_nonneg _) (hρ0 A))
      (fun A _ => mul_nonneg (pairLaw_nonneg _) (sq_nonneg _)) fun A hA => ?_
    rw [mul_pow]
    calc ‖pairT n ξ j B A‖ ^ 2 * ‖coef n ξ j A‖ ^ 2
        ≤ pairLaw (B - A) ^ 2 * ρ A * ‖coef n ξ j A‖ ^ 2 :=
          mul_le_mul_of_nonneg_right (hT A hA) (sq_nonneg _)
      _ = pairLaw (B - A) * ρ A * (pairLaw (B - A) * ‖coef n ξ j A‖ ^ 2) := by ring
  have hρsum : ∑ A ∈ range (B + 1), pairLaw (B - A) * ρ A ≤ 7 / 8 + R / 8 := by
    have hsplit : ∑ A ∈ range (B + 1), pairLaw (B - A) * ρ A =
        ∑ A ∈ range (B + 1), pairLaw (B - A) +
          ∑ A ∈ range (B + 1), (if A + 3 = B then pairLaw (B - A) * ((1 + R) / 2 - 1) else 0) := by
      rw [← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun A _ => ?_
      simp only [ρ]
      split_ifs <;> ring
    rw [hsplit]
    by_cases hB : 3 ≤ B
    · have : ∑ A ∈ range (B + 1), (if A + 3 = B then pairLaw (B - A) * ((1 + R) / 2 - 1) else 0) =
          pairLaw 3 * ((1 + R) / 2 - 1) := by
        rw [Finset.sum_eq_single (B - 3)]
        · rw [if_pos (by omega), show B - (B - 3) = 3 by omega]
        · intro A _ hA
          rw [if_neg (by omega)]
        · intro h
          exact absurd (Finset.mem_range.mpr (by omega)) h
      rw [this]
      have h3 : pairLaw 3 = 1 / 4 := by norm_num [pairLaw]
      rw [h3]
      linarith [sum_pairLaw_range_le B]
    · have h0 : ∑ A ∈ range (B + 1), (if A + 3 = B then pairLaw (B - A) * ((1 + R) / 2 - 1)
          else 0) = 0 :=
        Finset.sum_eq_zero fun A _ => by rw [if_neg (by omega)]
      rw [h0, add_zero]
      have hle : ∑ A ∈ range (B + 1), pairLaw (B - A) ≤ 1 / 4 := by
        interval_cases B <;> norm_num [Finset.sum_range_succ, pairLaw]
      linarith
  have hnorm : ‖coef n ξ (j + 2) B‖ ≤ ∑ A ∈ range (B + 1), ‖pairT n ξ j B A‖ * ‖coef n ξ j A‖ := by
    rw [coef_two_step]
    exact (norm_sum_le _ _).trans (Finset.sum_le_sum fun A _ => (norm_mul _ _).le)
  have hg0 : 0 ≤ ∑ A ∈ range (B + 1), pairLaw (B - A) * ‖coef n ξ j A‖ ^ 2 :=
    Finset.sum_nonneg fun A _ => mul_nonneg (pairLaw_nonneg _) (sq_nonneg _)
  calc ‖coef n ξ (j + 2) B‖ ^ 2
      ≤ (∑ A ∈ range (B + 1), ‖pairT n ξ j B A‖ * ‖coef n ξ j A‖) ^ 2 :=
        pow_le_pow_left₀ (norm_nonneg _) hnorm 2
    _ ≤ _ := hcs
    _ ≤ (7 / 8 + R / 8) * ∑ A ∈ range (B + 1), pairLaw (B - A) * ‖coef n ξ j A‖ ^ 2 :=
        mul_le_mul_of_nonneg_right hρsum hg0

/-- The single-letter comparison `|c_(j+1)(B)|^2 ≤ (K |c_j|^2)(B)`. -/
theorem single_step (n : ℕ) (ξ : ℤ) (j B : ℕ) :
    ‖coef n ξ (j + 1) B‖ ^ 2 ≤ ∑ kl ∈ antidiagonal B, ‖coef n ξ j kl.1‖ ^ 2 * lw kl.2 := by
  have hnorm : ‖coef n ξ (j + 1) B‖ ≤ ∑ kl ∈ antidiagonal B, lw kl.2 * ‖coef n ξ j kl.1‖ := by
    rw [coef, norm_mul, norm_chi, one_mul]
    refine (norm_sum_le _ _).trans (Finset.sum_le_sum fun kl _ => ?_)
    rw [norm_mul, Complex.norm_real, Real.norm_eq_abs, abs_of_nonneg (lw_nonneg _), mul_comm]
  have hlw : ∑ kl ∈ antidiagonal B, lw kl.2 ≤ 1 := by
    rw [Finset.Nat.sum_antidiagonal_eq_sum_range_succ (fun _ y => lw y), Nat.succ_eq_add_one,
      sum_range_reflect' lw B]
    exact (hasSum_lw.summable.sum_le_tsum _ fun y _ => lw_nonneg y).trans_eq hasSum_lw.tsum_eq
  have hcs := Finset.sum_sq_le_sum_mul_sum_of_sq_le_mul (antidiagonal B)
    (r := fun kl => lw kl.2 * ‖coef n ξ j kl.1‖) (f := fun kl => lw kl.2)
    (g := fun kl => ‖coef n ξ j kl.1‖ ^ 2 * lw kl.2) (fun kl _ => lw_nonneg _)
    (fun kl _ => mul_nonneg (sq_nonneg _) (lw_nonneg _)) (fun kl _ => by
      have := lw_nonneg kl.2
      rw [mul_pow, sq]
      nlinarith [sq_nonneg ‖coef n ξ j kl.1‖])
  have hg0 : 0 ≤ ∑ kl ∈ antidiagonal B, ‖coef n ξ j kl.1‖ ^ 2 * lw kl.2 :=
    Finset.sum_nonneg fun kl _ => mul_nonneg (sq_nonneg _) (lw_nonneg _)
  calc ‖coef n ξ (j + 1) B‖ ^ 2
      ≤ (∑ kl ∈ antidiagonal B, lw kl.2 * ‖coef n ξ j kl.1‖) ^ 2 :=
        pow_le_pow_left₀ (norm_nonneg _) hnorm 2
    _ ≤ _ := hcs
    _ ≤ 1 * ∑ kl ∈ antidiagonal B, ‖coef n ξ j kl.1‖ ^ 2 * lw kl.2 :=
        mul_le_mul_of_nonneg_right hlw hg0
    _ = _ := one_mul _

theorem sq_norm_coef_le (n : ℕ) (ξ : ℤ) (j A : ℕ) : ‖coef n ξ j A‖ ^ 2 ≤ prob j A := by
  have h1 := norm_coef_le n ξ j A
  have h2 := prob_le_one j A
  nlinarith [norm_nonneg (coef n ξ j A)]

theorem summable_sq_coef (n : ℕ) (ξ : ℤ) (j : ℕ) : Summable fun A => ‖coef n ξ j A‖ ^ 2 :=
  (hasSum_prob j).summable.of_nonneg_of_le (fun _ => sq_nonneg _) (sq_norm_coef_le n ξ j)

theorem energy_single (n : ℕ) (ξ : ℤ) (j : ℕ) :
    ∑' B, ‖coef n ξ (j + 1) B‖ ^ 2 ≤ ∑' A, ‖coef n ξ j A‖ ^ 2 := by
  have hf : Summable fun A => ‖‖coef n ξ j A‖ ^ 2‖ :=
    (summable_sq_coef n ξ j).congr fun A => by rw [Real.norm_eq_abs, abs_of_nonneg (sq_nonneg _)]
  have hg : Summable fun y => ‖lw y‖ :=
    hasSum_lw.summable.congr fun y => by rw [Real.norm_eq_abs, abs_of_nonneg (lw_nonneg y)]
  have e := tsum_mul_tsum_eq_tsum_sum_antidiagonal_of_summable_norm hf hg
  rw [hasSum_lw.tsum_eq, mul_one] at e
  have hs := summable_sum_mul_antidiagonal_of_summable_norm' hf (summable_sq_coef n ξ j) hg
    hasSum_lw.summable
  rw [e]
  exact Summable.tsum_le_tsum (single_step n ξ j) ((hasSum_prob (j + 1)).summable.of_nonneg_of_le
    (fun B => sq_nonneg _) (sq_norm_coef_le n ξ (j + 1))) hs

/-! ### Comparison with the generated field -/

theorem summable_antidiag {E : Type*} [NormedAddCommGroup E] [CompleteSpace E]
    (F : ℕ × ℕ → E) (h : Summable F) : Summable fun n => ∑ kl ∈ antidiagonal n, F kl := by
  have h' := Finset.HasAntidiagonal.sigmaAntidiagonalEquivProd.summable_iff.mpr h
  conv => congr; ext; rw [← Finset.sum_finset_coe, ← tsum_fintype (L := .unconditional _)]
  exact h'.sigma' fun n => (hasSum_fintype _).summable

theorem cos_int_val (M : ℕ) [NeZero M] (x : ZMod M) (m : ℤ) (hm : (m : ZMod M) = x) (c : ℤ) :
    Real.cos (2 * π * c * x.val / M) = Real.cos (2 * π * c * m / M) := by
  have hx : (((x.val : ℕ) : ℤ) : ZMod M) = x := by
    rw [Int.cast_natCast, ZMod.natCast_zmod_val]
  obtain ⟨d, hd⟩ := (ZMod.intCast_eq_intCast_iff_dvd_sub m (x.val : ℤ) M).mp (hm.trans hx.symm)
  have hv : (x.val : ℝ) = m + M * d := by
    have : ((x.val : ℤ) : ℝ) = ((m + M * d : ℤ) : ℝ) := by rw [← hd]; ring_nf
    push_cast at this
    exact this
  have hM : (M : ℝ) ≠ 0 := by exact_mod_cast NeZero.ne M
  rw [hv, show 2 * π * c * ((m : ℝ) + M * d) / M = 2 * π * c * m / M + ((c * d : ℤ) : ℝ) * (2 * π) by
    push_cast; field_simp, Real.cos_add_int_mul_two_pi]

theorem coprime_xi {ξ : ℤ} (hξ : ¬ (3 : ℤ) ∣ ξ) (K : ℕ) : Nat.Coprime ξ.natAbs (3 ^ K) := by
  apply Nat.Coprime.pow_right
  rw [Nat.coprime_comm, Nat.Prime.coprime_iff_not_dvd Nat.prime_three]
  intro h
  exact hξ (Int.natCast_dvd.mpr h)

/-- The unit `2 xi` modulo `3^K`. -/
def vU {ξ : ℤ} (hξ : ¬ (3 : ℤ) ∣ ξ) (K : ℕ) : (ZMod (3 ^ K))ˣ :=
  (if 0 ≤ ξ then ZMod.unitOfCoprime _ (coprime_xi hξ K)
    else -ZMod.unitOfCoprime _ (coprime_xi hξ K)) * twoUnit K

theorem coe_vU {ξ : ℤ} (hξ : ¬ (3 : ℤ) ∣ ξ) (K : ℕ) :
    ((vU hξ K : (ZMod (3 ^ K))ˣ) : ZMod (3 ^ K)) = (ξ : ZMod (3 ^ K)) * 2 := by
  unfold vU
  rw [Units.val_mul, coe_twoUnit]
  congr 1
  split_ifs with h
  · rw [ZMod.coe_unitOfCoprime]
    conv_rhs => rw [← Int.natAbs_of_nonneg h]
    rw [Int.cast_natCast]
  · rw [Units.val_neg, ZMod.coe_unitOfCoprime, ← Int.cast_natCast,
      Int.ofNat_natAbs_of_nonpos (by omega), Int.cast_neg, neg_neg]

theorem lift_vU {ξ : ℤ} (hξ : ¬ (3 : ℤ) ∣ ξ) (N : ℕ) (hN : 2 ≤ N) :
    lift (N - 2) N (by omega) (vU hξ N) = vU hξ (N - 2) := by
  ext
  rw [coe_lift, coe_vU, coe_vU, map_mul, map_intCast, map_ofNat]

theorem castHom_uN (K n : ℕ) (h : K ≤ n) :
    ZMod.castHom (pow_dvd_pow 3 h) (ZMod (3 ^ K)) (uN n) = uN K := by
  rw [uN, uN, ← coe_lift K n h, map_inv, lift_twoUnit]

/-- The field along the frequency `2 xi 2^(-B)` at conductor `3^K`. -/
noncomputable def Gf {ξ : ℤ} (hξ : ¬ (3 : ℤ) ∣ ξ) (K B : ℕ) : ℝ :=
  field K (vU hξ K * (twoUnit K)⁻¹ ^ B)

theorem Gf_rec {ξ : ℤ} (hξ : ¬ (3 : ℤ) ∣ ξ) (K A : ℕ) :
    Gf hξ (K + 2) A = ∑' h : ℕ, pairLaw h *
      (phi ((((vU hξ (K + 2) * (twoUnit (K + 2))⁻¹ ^ (A + h) : (ZMod (3 ^ (K + 2)))ˣ) :
        ZMod (3 ^ (K + 2))).val : ℝ) / 3 ^ (K + 2)) * Gf hξ K (A + h)) := by
  unfold Gf
  rw [field_rec (K + 2) (by omega)]
  refine tsum_congr fun h => ?_
  rw [mul_assoc, ← pow_add, map_mul, lift_vU hξ (K + 2) (by omega), lift_twoUnit_inv_pow]
  rfl

theorem phase_eq {ξ : ℤ} (hξ : ¬ (3 : ℤ) ∣ ξ) (n j K B : ℕ) (hjK : j + K = n) :
    phi ((((vU hξ K * (twoUnit K)⁻¹ ^ B : (ZMod (3 ^ K))ˣ) : ZMod (3 ^ K)).val : ℝ) / 3 ^ K) =
      7 / 8 + (chi n ξ (3 ^ j * 2 * uN n ^ B)).re / 8 := by
  have hKn : K ≤ n := by omega
  set k := ((2 * uN n ^ B : ZMod (3 ^ n))).val
  have hx : ((((3 ^ j * k : ℕ) : ℤ)) : ZMod (3 ^ n)) = 3 ^ j * 2 * uN n ^ B := by
    rw [Int.cast_natCast, Nat.cast_mul, Nat.cast_pow, ZMod.natCast_zmod_val]
    push_cast
    ring
  have hy : ((ξ * k : ℤ) : ZMod (3 ^ K)) =
      ((vU hξ K * (twoUnit K)⁻¹ ^ B : (ZMod (3 ^ K))ˣ) : ZMod (3 ^ K)) := by
    have hk : ((k : ℕ) : ZMod (3 ^ K)) = 2 * uN K ^ B := by
      have := congrArg (ZMod.castHom (pow_dvd_pow 3 hKn) (ZMod (3 ^ K)))
        (ZMod.natCast_zmod_val (2 * uN n ^ B))
      rw [map_natCast, map_mul, map_pow, castHom_uN K n hKn, map_ofNat] at this
      exact this
    rw [Units.val_mul, coe_vU, Units.val_pow_eq_pow_val, Int.cast_mul, Int.cast_natCast, hk, uN]
    ring
  rw [chi_re]
  unfold phi
  congr 2
  have h1 := cos_int_val (3 ^ K) _ _ hy 1
  have h2 := cos_int_val (3 ^ n) _ _ hx ξ
  simp only [Int.cast_one, Nat.cast_pow, Nat.cast_ofNat, Int.cast_mul, Int.cast_natCast,
    Nat.cast_mul] at h1 h2
  rw [show 2 * π * (((((vU hξ K * (twoUnit K)⁻¹ ^ B : (ZMod (3 ^ K))ˣ) : ZMod (3 ^ K)).val : ℝ) /
      3 ^ K)) = 2 * π * 1 * (((vU hξ K * (twoUnit K)⁻¹ ^ B : (ZMod (3 ^ K))ˣ) :
        ZMod (3 ^ K)).val : ℝ) / 3 ^ K by ring, h1, h2, ← hjK, pow_add]
  congr 1
  field_simp
  push_cast
  ring

theorem Gf_nonneg {ξ : ℤ} (hξ : ¬ (3 : ℤ) ∣ ξ) (K B : ℕ) : 0 ≤ Gf hξ K B := field_nonneg _ _

theorem Gf_le_one {ξ : ℤ} (hξ : ¬ (3 : ℤ) ∣ ξ) (K B : ℕ) : Gf hξ K B ≤ 1 := field_le_one _ _

theorem field_ge_of_lt_two (K : ℕ) (hK : K < 2) (r : (ZMod (3 ^ K))ˣ) : 3 / 4 ≤ field K r := by
  interval_cases K
  · show (3 / 4 : ℝ) ≤ 1; norm_num
  · exact opK_ge 1 (fun x => by rw [phased, mul_one]; exact phi_ge _) (by norm_num) r

/-- The potential argument: `sum_B |c_(2i)(B)|^2 G_(n-2i)(B) ≤ F_n(2 xi)`. -/
theorem potential (n : ℕ) {ξ : ℤ} (hξ : ¬ (3 : ℤ) ∣ ξ) (i : ℕ) (hi : 2 * i ≤ n) :
    ∑' B, ‖coef n ξ (2 * i) B‖ ^ 2 * Gf hξ (n - 2 * i) B ≤ Gf hξ n 0 := by
  induction i with
  | zero =>
    rw [tsum_eq_single 0]
    · simp [coef]
    · intro B hB; simp [coef, hB]
  | succ i ih =>
    set K := n - 2 * (i + 1)
    have hK : n - 2 * i = K + 2 := by omega
    set j := 2 * i
    have hj2 : 2 * (i + 1) = j + 2 := by ring
    set Ψ : ℕ → ℝ := fun B => 7 / 8 + (chi n ξ (3 ^ j * 2 * uN n ^ B)).re / 8
    have hΨ0 : ∀ B, 0 ≤ Ψ B := fun B => by
      simp only [Ψ]; linarith [chi_re_ge n ξ (3 ^ j * 2 * uN n ^ B)]
    have hΨ1 : ∀ B, Ψ B ≤ 1 := fun B => by
      simp only [Ψ]; linarith [chi_re_le n ξ (3 ^ j * 2 * uN n ^ B)]
    set F : ℕ × ℕ → ℝ := fun p => ‖coef n ξ j p.1‖ ^ 2 * (pairLaw p.2 * (Ψ (p.1 + p.2) *
      Gf hξ K (p.1 + p.2)))
    have hF0 : ∀ p, 0 ≤ F p := fun p => mul_nonneg (sq_nonneg _) (mul_nonneg (pairLaw_nonneg _)
      (mul_nonneg (hΨ0 _) (Gf_nonneg hξ _ _)))
    have hFle : ∀ p, F p ≤ prob j p.1 * pairLaw p.2 := fun p => by
      simp only [F]
      have h1 : Ψ (p.1 + p.2) * Gf hξ K (p.1 + p.2) ≤ 1 :=
        mul_le_one_of (hΨ1 _) (Gf_nonneg hξ _ _) (Gf_le_one hξ _ _)
      have h2 : pairLaw p.2 * (Ψ (p.1 + p.2) * Gf hξ K (p.1 + p.2)) ≤ pairLaw p.2 :=
        mul_le_of_le_one_right (pairLaw_nonneg _) h1
      exact mul_le_mul (sq_norm_coef_le n ξ j _) h2 (mul_nonneg (pairLaw_nonneg _)
        (mul_nonneg (hΨ0 _) (Gf_nonneg hξ _ _))) (prob_nonneg _ _)
    have hFs : Summable F := (Summable.mul_of_nonneg (f := prob j) (g := pairLaw)
      (hasSum_prob j).summable summable_pairLaw (fun A => prob_nonneg j A)
      (fun h => pairLaw_nonneg h)).of_nonneg_of_le hF0 hFle
    have hrow : ∀ A, Summable fun h => F (A, h) := fun A =>
      (summable_pairLaw.mul_left (prob j A)).of_nonneg_of_le (fun h => hF0 (A, h))
        (fun h => hFle (A, h))
    have hdiag : ∀ B, ∑ kl ∈ antidiagonal B, F kl =
        Ψ B * (∑ A ∈ range (B + 1), pairLaw (B - A) * ‖coef n ξ j A‖ ^ 2) * Gf hξ K B := by
      intro B
      rw [Finset.Nat.sum_antidiagonal_eq_sum_range_succ (fun A h => F (A, h)), Nat.succ_eq_add_one,
        Finset.mul_sum, Finset.sum_mul]
      refine Finset.sum_congr rfl fun A hA => ?_
      rw [Finset.mem_range] at hA
      simp only [F, show A + (B - A) = B by omega]
      ring
    have hrhs : ∑' B, Ψ B * (∑ A ∈ range (B + 1), pairLaw (B - A) * ‖coef n ξ j A‖ ^ 2) *
        Gf hξ K B = ∑' A, ‖coef n ξ j A‖ ^ 2 * Gf hξ (K + 2) A := by
      simp_rw [← hdiag]
      rw [← tsum_prod_eq_antidiag F hFs, hFs.tsum_prod' hrow]
      refine tsum_congr fun A => ?_
      simp only [F]
      rw [tsum_mul_left, Gf_rec]
      congr 1
      refine tsum_congr fun h => ?_
      rw [phase_eq hξ n j (K + 2) (A + h) (by omega)]
    have hsumR : Summable fun B => Ψ B * (∑ A ∈ range (B + 1), pairLaw (B - A) *
        ‖coef n ξ j A‖ ^ 2) * Gf hξ K B :=
      (summable_antidiag F hFs).congr hdiag
    have hsumL : Summable fun B => ‖coef n ξ (j + 2) B‖ ^ 2 * Gf hξ K B :=
      (hasSum_prob (j + 2)).summable.of_nonneg_of_le
        (fun B => mul_nonneg (sq_nonneg _) (Gf_nonneg hξ _ _))
        (fun B => (mul_le_of_le_one_right (sq_nonneg _) (Gf_le_one hξ _ _)).trans
          (sq_norm_coef_le n ξ (j + 2) B))
    rw [hj2]
    calc ∑' B, ‖coef n ξ (j + 2) B‖ ^ 2 * Gf hξ K B
        ≤ ∑' B, Ψ B * (∑ A ∈ range (B + 1), pairLaw (B - A) * ‖coef n ξ j A‖ ^ 2) * Gf hξ K B :=
          Summable.tsum_le_tsum (fun B => mul_le_mul_of_nonneg_right (pair_step n ξ j B)
            (Gf_nonneg hξ _ _)) hsumL hsumR
      _ = ∑' A, ‖coef n ξ j A‖ ^ 2 * Gf hξ (K + 2) A := hrhs
      _ ≤ Gf hξ n 0 := by rw [← hK]; exact ih (by omega)

/-- The reached energy at the terminal column is bounded by the field at `2 xi`. -/
theorem energy_bound (n : ℕ) {ξ : ℤ} (hξ : ¬ (3 : ℤ) ∣ ξ) :
    ∑' B, ‖coef n ξ n B‖ ^ 2 ≤ 4 / 3 * field n (vU hξ n) := by
  set J := n / 2
  have hp := potential n hξ J (by omega)
  have hG0 : Gf hξ n 0 = field n (vU hξ n) := by simp [Gf]
  rw [hG0] at hp
  have hlow : ∀ B, 3 / 4 * ‖coef n ξ (2 * J) B‖ ^ 2 ≤
      ‖coef n ξ (2 * J) B‖ ^ 2 * Gf hξ (n - 2 * J) B := fun B => by
    rw [mul_comm]
    exact mul_le_mul_of_nonneg_left (field_ge_of_lt_two _ (by omega) _) (sq_nonneg _)
  have hsum1 := summable_sq_coef n ξ (2 * J)
  have hsum2 : Summable fun B => ‖coef n ξ (2 * J) B‖ ^ 2 * Gf hξ (n - 2 * J) B :=
    hsum1.of_nonneg_of_le (fun B => mul_nonneg (sq_nonneg _) (Gf_nonneg hξ _ _))
      (fun B => mul_le_of_le_one_right (sq_nonneg _) (Gf_le_one hξ _ _))
  have h2J : ∑' B, ‖coef n ξ (2 * J) B‖ ^ 2 ≤ 4 / 3 * field n (vU hξ n) := by
    have := (Summable.tsum_le_tsum hlow (hsum1.mul_left _) hsum2).trans hp
    rw [tsum_mul_left] at this
    linarith
  rcases Nat.even_or_odd n with ⟨k, hk⟩ | ⟨k, hk⟩
  · rw [show 2 * J = n by omega] at h2J
    exact h2J
  · have h' : n = 2 * J + 1 := by omega
    calc ∑' B, ‖coef n ξ n B‖ ^ 2 = ∑' B, ‖coef n ξ (2 * J + 1) B‖ ^ 2 := by rw [← h']
      _ ≤ _ := (energy_single n ξ (2 * J)).trans h2J

/-! ### Joint mixing from the decay of the field -/

theorem tail_bound (n H : ℕ) : ∑' A, prob n (A + H) ≤ 2 ^ n * (3 / 4 : ℝ) ^ H := by
  have hm := hasSum_prob_mul (4 / 3) (by norm_num) (by norm_num) n
  rw [show (4 / 3 : ℝ) / (2 - 4 / 3) = 2 by norm_num] at hm
  have hs : Summable fun A => prob n (A + H) * (4 / 3 : ℝ) ^ (A + H) :=
    (summable_nat_add_iff H).mpr hm.summable
  have hs0 : Summable fun A => prob n (A + H) :=
    (summable_nat_add_iff H).mpr (hasSum_prob n).summable
  have hpt : ∀ A, prob n (A + H) ≤ (3 / 4 : ℝ) ^ H * (prob n (A + H) * (4 / 3 : ℝ) ^ (A + H)) := by
    intro A
    have h1 : (3 / 4 : ℝ) ^ H * (4 / 3 : ℝ) ^ (A + H) = (4 / 3 : ℝ) ^ A := by
      rw [pow_add, mul_comm ((4 / 3 : ℝ) ^ A), ← mul_assoc, ← mul_pow]
      norm_num
    have h2 : (1 : ℝ) ≤ (4 / 3 : ℝ) ^ A := one_le_pow₀ (by norm_num)
    have h3 := prob_nonneg n (A + H)
    calc prob n (A + H) = prob n (A + H) * 1 := (mul_one _).symm
      _ ≤ prob n (A + H) * (4 / 3 : ℝ) ^ A := mul_le_mul_of_nonneg_left h2 h3
      _ = _ := by rw [← h1]; ring
  have htail : ∑' A, prob n (A + H) * (4 / 3 : ℝ) ^ (A + H) ≤ 2 ^ n := by
    have := hm.summable.sum_add_tsum_nat_add H
    rw [hm.tsum_eq] at this
    have h0 : 0 ≤ ∑ i ∈ range H, prob n i * (4 / 3 : ℝ) ^ i :=
      Finset.sum_nonneg fun i _ => mul_nonneg (prob_nonneg n i) (by positivity)
    linarith
  calc ∑' A, prob n (A + H) ≤ ∑' A, (3 / 4 : ℝ) ^ H * (prob n (A + H) * (4 / 3 : ℝ) ^ (A + H)) :=
        Summable.tsum_le_tsum hpt hs0 (hs.mul_left _)
    _ = (3 / 4 : ℝ) ^ H * ∑' A, prob n (A + H) * (4 / 3 : ℝ) ^ (A + H) := tsum_mul_left
    _ ≤ (3 / 4 : ℝ) ^ H * 2 ^ n := mul_le_mul_of_nonneg_left htail (by positivity)
    _ = 2 ^ n * (3 / 4 : ℝ) ^ H := mul_comm _ _

theorem norm_exp_I_mul (τ : ℝ) (A : ℕ) : ‖Complex.exp (Complex.I * τ * (A : ℝ))‖ = 1 := by
  rw [show Complex.I * τ * ((A : ℝ) : ℂ) = ((τ * A : ℝ) : ℂ) * Complex.I by push_cast; ring,
    Complex.norm_exp_ofReal_mul_I]

/-- **(H) from the decay of the field**: a uniform exponential bound for the field on
units gives the size-twisted exponential Fourier hypothesis. -/
theorem jointMixingH_of_fieldDecay
    (h : ∃ C δ : ℝ, 0 < δ ∧ ∀ n : ℕ, ∀ r : (ZMod (3 ^ n))ˣ, field n r ≤ C * Real.exp (-δ * n)) :
    jointMixingH := by
  obtain ⟨C, δ, hδ, hC⟩ := h
  have hC1 : 1 ≤ C := by
    have := hC 0 1
    simp only [Nat.cast_zero, mul_zero, Real.exp_zero, mul_one] at this
    exact this
  set γ := min (δ / 4) (1 / 2)
  have hγ : 0 < γ := lt_min (by positivity) (by norm_num)
  set K' := Real.sqrt (4 / 3 * C * (10 / δ + 1))
  refine ⟨K' + 1, γ, hγ, fun n hn ξ hξ τ => ?_⟩
  rw [jointLaw_eq]
  set f : ℕ → ℂ := fun A => coef n ξ n A * Complex.exp (Complex.I * τ * (A : ℝ))
  have hfn : ∀ A, ‖f A‖ = ‖coef n ξ n A‖ := fun A => by
    simp only [f]; rw [norm_mul, norm_exp_I_mul, mul_one]
  have hfs : Summable f := Summable.of_norm_bounded (hasSum_prob n).summable fun A => by
    rw [hfn]; exact norm_coef_le n ξ n A
  set H := 5 * n + 1
  rw [← hfs.sum_add_tsum_nat_add H]
  set S := ∑ A ∈ range H, ‖coef n ξ n A‖
  have hS : ‖∑ A ∈ range H, f A‖ ≤ S :=
    (norm_sum_le _ _).trans (Finset.sum_le_sum fun A _ => (hfn A).le)
  have hT : ‖∑' A, f (A + H)‖ ≤ 2 ^ n * (3 / 4 : ℝ) ^ H := by
    refine (norm_tsum_le_tsum_norm ?_).trans ?_
    · exact ((summable_nat_add_iff H).mpr (hasSum_prob n).summable).of_nonneg_of_le
        (fun A => norm_nonneg _) fun A => by rw [hfn]; exact norm_coef_le n ξ n _
    · refine (Summable.tsum_le_tsum (fun A => ?_) ?_ ((summable_nat_add_iff H).mpr
        (hasSum_prob n).summable)).trans (tail_bound n H)
      · rw [hfn]; exact norm_coef_le n ξ n _
      · exact ((summable_nat_add_iff H).mpr (hasSum_prob n).summable).of_nonneg_of_le
          (fun A => norm_nonneg _) fun A => by rw [hfn]; exact norm_coef_le n ξ n _
  -- the head: Cauchy-Schwarz and the energy bound
  have hE : ∑ A ∈ range H, ‖coef n ξ n A‖ ^ 2 ≤ 4 / 3 * C * Real.exp (-δ * n) := by
    calc ∑ A ∈ range H, ‖coef n ξ n A‖ ^ 2 ≤ ∑' A, ‖coef n ξ n A‖ ^ 2 :=
          (summable_sq_coef n ξ n).sum_le_tsum _ fun A _ => sq_nonneg _
      _ ≤ 4 / 3 * field n (vU hξ n) := energy_bound n hξ
      _ ≤ 4 / 3 * (C * Real.exp (-δ * n)) := mul_le_mul_of_nonneg_left (hC n _) (by norm_num)
      _ = 4 / 3 * C * Real.exp (-δ * n) := by ring
  have hS2 : S ^ 2 ≤ H * (4 / 3 * C * Real.exp (-δ * n)) := by
    have hcs := Finset.sum_mul_sq_le_sq_mul_sq (range H) (fun _ => (1 : ℝ))
      (fun A => ‖coef n ξ n A‖)
    simp only [one_mul, one_pow, Finset.sum_const, Finset.card_range, nsmul_eq_mul,
      mul_one] at hcs
    exact hcs.trans (mul_le_mul_of_nonneg_left hE (by positivity))
  have hHle : (H : ℝ) ≤ (10 / δ + 1) * Real.exp (δ * n / 2) := by
    have he := Real.add_one_le_exp (δ * n / 2)
    have hn0 : (0 : ℝ) ≤ n := Nat.cast_nonneg n
    simp only [H]
    push_cast
    have : (10 / δ + 1) * (δ * n / 2 + 1) = 5 * n + 10 / δ + δ * n / 2 + 1 := by
      field_simp; ring
    nlinarith [mul_le_mul_of_nonneg_left he (show (0 : ℝ) ≤ 10 / δ + 1 by positivity),
      div_pos (show (0 : ℝ) < 10 by norm_num) hδ, mul_nonneg hδ.le hn0]
  have hK'sq : K' ^ 2 = 4 / 3 * C * (10 / δ + 1) := Real.sq_sqrt (by positivity)
  have hS' : S ≤ K' * Real.exp (-γ * n) := by
    have hS0 : 0 ≤ S := Finset.sum_nonneg fun A _ => norm_nonneg _
    have h1 : S ^ 2 ≤ (K' * Real.exp (-(δ / 4) * n)) ^ 2 := by
      rw [mul_pow, hK'sq, ← Real.exp_nat_mul]
      calc S ^ 2 ≤ H * (4 / 3 * C * Real.exp (-δ * n)) := hS2
        _ ≤ (10 / δ + 1) * Real.exp (δ * n / 2) * (4 / 3 * C * Real.exp (-δ * n)) :=
            mul_le_mul_of_nonneg_right hHle (by positivity)
        _ = 4 / 3 * C * (10 / δ + 1) * Real.exp (↑2 * (-(δ / 4) * n)) := by
            have he : Real.exp (δ * n / 2) * Real.exp (-δ * n) =
                Real.exp (↑2 * (-(δ / 4) * n)) := by
              rw [← Real.exp_add]; congr 1; ring
            rw [show (10 / δ + 1) * Real.exp (δ * n / 2) * (4 / 3 * C * Real.exp (-δ * n)) =
              4 / 3 * C * (10 / δ + 1) * (Real.exp (δ * n / 2) * Real.exp (-δ * n)) by ring, he]
    have h2 := (pow_le_pow_iff_left₀ hS0 (by positivity) (by norm_num : (2 : ℕ) ≠ 0)).mp h1
    refine h2.trans (mul_le_mul_of_nonneg_left (Real.exp_le_exp.mpr ?_) (Real.sqrt_nonneg _))
    have : γ ≤ δ / 4 := min_le_left _ _
    nlinarith [Nat.cast_nonneg (α := ℝ) n]
  have hT' : 2 ^ n * (3 / 4 : ℝ) ^ H ≤ Real.exp (-γ * n) := by
    have h1 : 2 ^ n * (3 / 4 : ℝ) ^ H ≤ (243 / 512 : ℝ) ^ n := by
      simp only [H]
      rw [pow_succ, pow_mul, ← mul_assoc, ← mul_pow]
      have : (2 : ℝ) * (3 / 4) ^ 5 = 243 / 512 := by norm_num
      rw [this]
      exact mul_le_of_le_one_right (by positivity) (by norm_num)
    have h2 : (243 / 512 : ℝ) ≤ Real.exp (-(1 / 2)) := by
      have := Real.add_one_le_exp (-(1 / 2))
      linarith
    have h3 : (243 / 512 : ℝ) ^ n ≤ Real.exp (-(1 / 2)) ^ n :=
      pow_le_pow_left₀ (by norm_num) h2 n
    rw [← Real.exp_nat_mul] at h3
    refine h1.trans (h3.trans (Real.exp_le_exp.mpr ?_))
    have : γ ≤ 1 / 2 := min_le_right _ _
    nlinarith [Nat.cast_nonneg (α := ℝ) n]
  calc ‖∑ A ∈ range H, f A + ∑' A, f (A + H)‖
      ≤ ‖∑ A ∈ range H, f A‖ + ‖∑' A, f (A + H)‖ := norm_add_le _ _
    _ ≤ K' * Real.exp (-γ * n) + Real.exp (-γ * n) := add_le_add (hS.trans hS') (hT.trans hT')
    _ = (K' + 1) * Real.exp (-γ * n) := by ring

/-- **Claim L1006.** -/
theorem claim : statement :=
  ⟨operatorInequality_holds, fun hM => ⟨moment_decay hM, field_decay hM,
    jointMixingH_of_fieldDecay (field_decay hM)⟩⟩

end Collatz.L1006
