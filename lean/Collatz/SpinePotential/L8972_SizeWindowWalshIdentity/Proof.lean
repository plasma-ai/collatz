/-
Collatz/SpinePotential/L8972_SizeWindowWalshIdentity/Proof.lean -- proof of
claim L8972.

Wiki claim: wiki/theory/spine_potential/L8972_size_window_walsh_identity (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* One-step factors: `c0 = phi * (1 + kappa)` and `c1 = phi * (1 - kappa)`
  (`phi_one_add_kappa`, `phi_one_sub_kappa`), so the factor of a state of
  parity `p` is `phi * (1 + kappa * (-1)^p)` (`step_factor`).
* Walsh product: `lam_rpow` writes `lambda_t(x)^(1/4)` as the product of
  the one-step factors over the first `t` parities; `lam_rpow_expand`
  expands the finite product into `phi^t sum kappa^|xi| chi_xi(x)`.
* First identity (`productIdentity_holds`): multiply by `a(x)` and sum;
  each `a * chi_xi` is summable since `|chi_xi| = 1` (`summable_mul_chi`).
* Size window: on `B_H` with `H >= 1`, `ell(x) = H` (`ell_of_mem_band`);
  `chi_xi(T^H x) = chi_(xi+H)(x)` (`chi_iterate`), and the characters of
  disjoint index sets multiply to the character of the union
  (`chi_mul_disjoint`).
* Second identity (`windowRecursion_holds`): the support of `a` lies in a
  finite set of positive integers (`bandSet`), so every sum is finite; the
  fibre sum of `G` collapses to `sum_x r(x) a(x) chi_xi(R(x))`, into which
  the `H`-step expansion is substituted.
-/
import Collatz.SpinePotential.L8972_SizeWindowWalshIdentity.Statement

namespace Collatz.L8972

open Finset

/-! ## One-step factors -/

theorem c0_pos : 0 < c0 := by
  unfold c0; positivity

theorem c1_pos : 0 < c1 := by
  unfold c1; positivity

theorem phi_one_add_kappa : phi * (1 + kappa) = c0 := by
  have h := c0_pos; have h' := c1_pos
  unfold phi kappa
  field_simp
  ring

theorem phi_one_sub_kappa : phi * (1 - kappa) = c1 := by
  have h := c0_pos; have h' := c1_pos
  unfold phi kappa
  field_simp
  ring

theorem half_rpow : (1 / 2 : ℝ) ^ (1 / 4 : ℝ) = c0 := by
  unfold c0
  rw [Real.rpow_neg (by norm_num), one_div, Real.inv_rpow (by norm_num)]

/-- The one-step factor of a state of parity `p < 2`. -/
theorem step_factor (p : ℕ) (hp : p < 2) :
    ((if p = 1 then (3 / 2 : ℝ) else 1 / 2) ^ (1 / 4 : ℝ)) =
      phi * (1 + kappa * (-1) ^ p) := by
  interval_cases p
  · simp only [show (0 : ℕ) ≠ 1 by norm_num, ite_false, pow_zero, mul_one]
    rw [half_rpow, phi_one_add_kappa]
  · simp only [ite_true, pow_one, mul_neg, mul_one, ← sub_eq_add_neg]
    rw [phi_one_sub_kappa]; rfl

/-! ## The Walsh product -/

theorem lam_succ (t x : ℕ) :
    lam (t + 1) x = lam t x * (if collatzT^[t] x % 2 = 1 then (3 / 2 : ℝ) else 1 / 2) := by
  unfold lam
  rw [show oddSteps x (t + 1) = oddSteps x t + collatzT^[t] x % 2 by
    simp [oddSteps, parityVec, Finset.sum_range_succ]]
  rcases Nat.mod_two_eq_zero_or_one (collatzT^[t] x) with h | h <;> rw [h] <;> simp <;>
    field_simp <;> ring

theorem lam_nonneg (t x : ℕ) : 0 ≤ lam t x := by
  unfold lam; positivity

theorem lam_rpow (t x : ℕ) :
    lam t x ^ (1 / 4 : ℝ) =
      ∏ i ∈ range t, phi * (1 + kappa * (-1) ^ (collatzT^[i] x % 2)) := by
  induction t with
  | zero => simp [lam, oddSteps]
  | succ t ih =>
    rw [lam_succ, Real.mul_rpow (lam_nonneg t x) (by split_ifs <;> norm_num), ih,
      prod_range_succ, ← step_factor _ (Nat.mod_lt _ (by norm_num))]

theorem prod_kappa_chi (xi : Finset ℕ) (x : ℕ) :
    ∏ i ∈ xi, kappa * (-1 : ℝ) ^ (collatzT^[i] x % 2) = kappa ^ xi.card * chi xi x := by
  rw [prod_mul_distrib, prod_const, prod_pow_eq_pow_sum]
  rfl

theorem lam_rpow_expand (t x : ℕ) :
    lam t x ^ (1 / 4 : ℝ) =
      phi ^ t * ∑ xi ∈ (range t).powerset, kappa ^ xi.card * chi xi x := by
  rw [lam_rpow, prod_mul_distrib, prod_const, card_range, prod_one_add]
  simp only [prod_kappa_chi]

/-! ## The first identity -/

theorem abs_chi (xi : Finset ℕ) (x : ℕ) : |chi xi x| = 1 := by
  unfold chi; simp

theorem summable_mul_chi (a : ℕ+ → ℝ) (ha : ∀ x, 0 ≤ a x) (hs : Summable a)
    (xi : Finset ℕ) : Summable fun x : ℕ+ => a x * chi xi x := by
  refine Summable.of_norm_bounded hs fun x => ?_
  rw [Real.norm_eq_abs, abs_mul, abs_chi, mul_one, abs_of_nonneg (ha x)]

theorem productIdentity_holds : productIdentity := by
  intro a ha hs t
  have hterm : ∀ x : ℕ+, a x * lam t x ^ (1 / 4 : ℝ) =
      phi ^ t * ∑ xi ∈ (range t).powerset, kappa ^ xi.card * (a x * chi xi x) := by
    intro x
    rw [lam_rpow_expand, mul_sum, mul_sum, mul_sum]
    refine sum_congr rfl fun xi _ => by ring
  simp_rw [hterm]
  rw [tsum_mul_left, Summable.tsum_finsetSum fun xi _ =>
    (summable_mul_chi a ha hs xi).mul_left _]
  congr 1
  refine sum_congr rfl fun xi _ => ?_
  rw [tsum_mul_left]
  rfl

/-! ## The size window -/

theorem collatzT_pos {x : ℕ} (hx : 0 < x) : 0 < collatzT x := by
  unfold collatzT; split_ifs <;> omega

theorem iterate_pos (n : ℕ) {x : ℕ} (hx : 0 < x) : 0 < collatzT^[n] x := by
  induction n generalizing x with
  | zero => exact hx
  | succ n ih => rw [Function.iterate_succ_apply]; exact ih (collatzT_pos hx)

theorem ell_of_mem_band {H x : ℕ} (hH : 1 ≤ H) (hx : x ∈ sizeBand H) : ell x = H := by
  have h : Nat.log 2 x = H := (Nat.log_eq_iff (Or.inl (by omega))).2 hx
  unfold ell; rw [h]; exact max_eq_right hH

theorem chi_iterate (xi : Finset ℕ) (H x : ℕ) :
    chi xi (collatzT^[H] x) = chi (xi.image (· + H)) x := by
  unfold chi
  rw [sum_image fun i _ j _ h => by simpa using h]
  simp_rw [← Function.iterate_add_apply]

theorem chi_mul_disjoint {eta zeta : Finset ℕ} (h : Disjoint eta zeta) (x : ℕ) :
    chi eta x * chi zeta x = chi (eta ∪ zeta) x := by
  unfold chi; rw [sum_union h, pow_add]

theorem disjoint_shift {H : ℕ} {eta : Finset ℕ} (heta : eta ⊆ range H) (xi : Finset ℕ) :
    Disjoint eta (xi.image (· + H)) := by
  rw [Finset.disjoint_left]
  intro i hi hi'
  have := mem_range.1 (heta hi)
  obtain ⟨j, _, rfl⟩ := mem_image.1 hi'
  omega

/-- The finite set of positive integers in `B_H`. -/
def bandSet (H : ℕ) : Finset ℕ+ :=
  (Ico (2 ^ H) (2 ^ (H + 1))).subtype fun n => 0 < n

theorem mem_bandSet {H : ℕ} {x : ℕ+} : x ∈ bandSet H ↔ (x : ℕ) ∈ sizeBand H := by
  exact (Finset.mem_subtype (p := fun n => 0 < n)).trans mem_Ico

/-! ## The second identity -/

theorem walsh_eq_sum (a : ℕ+ → ℝ) (H : ℕ)
    (hsupp : ∀ x : ℕ+, (x : ℕ) ∉ sizeBand H → a x = 0) (eta : Finset ℕ) :
    walsh a eta = ∑ x ∈ bandSet H, a x * chi eta x := by
  unfold walsh
  refine tsum_eq_sum fun x hx => ?_
  rw [hsupp x (mt mem_bandSet.2 hx), zero_mul]

theorem opG_eq_sum (a : ℕ+ → ℝ) (H : ℕ)
    (hsupp : ∀ x : ℕ+, (x : ℕ) ∉ sizeBand H → a x = 0) (y : ℕ+) :
    opG a y = ∑ x ∈ bandSet H, if retR x = (y : ℕ) then rWeight x * a x else 0 := by
  unfold opG
  refine tsum_eq_sum fun x hx => ?_
  rw [hsupp x (mt mem_bandSet.2 hx)]
  simp

/-- The fibre sum of `G` collapses: `(Ga)_hat(xi) = sum_x r(x) a(x) chi_xi(R(x))`. -/
theorem walsh_opG (a : ℕ+ → ℝ) (H : ℕ)
    (hsupp : ∀ x : ℕ+, (x : ℕ) ∉ sizeBand H → a x = 0) (xi : Finset ℕ) :
    walsh (opG a) xi = ∑ x ∈ bandSet H, rWeight x * a x * chi xi (retR x) := by
  unfold walsh
  simp_rw [opG_eq_sum a H hsupp, sum_mul]
  refine (hasSum_sum fun x _ => ?_).tsum_eq
  let y₀ : ℕ+ := ⟨retR x, iterate_pos _ x.pos⟩
  have h := hasSum_single (f := fun y : ℕ+ =>
    (if retR x = (y : ℕ) then rWeight x * a x else 0) * chi xi y) y₀ (fun y hy => by
      have hne : retR x ≠ (y : ℕ) := fun h => hy (Subtype.ext h.symm)
      simp [hne])
  have hv : ((y₀ : ℕ+) : ℕ) = retR x := rfl
  rw [hv] at h
  simp only [↓reduceIte] at h
  convert h using 1

theorem windowRecursion_holds : windowRecursion := by
  intro a _ _ H hH hsupp xi
  rw [walsh_opG a H hsupp]
  simp only [walsh_eq_sum a H hsupp, mul_sum]
  rw [sum_comm]
  refine sum_congr rfl fun x hx => ?_
  have hell := ell_of_mem_band hH (mem_bandSet.1 hx)
  rw [rWeight, retR, hell, s, lam_rpow_expand, chi_iterate, mul_sum, sum_mul, sum_mul]
  refine sum_congr rfl fun eta heta => ?_
  rw [← chi_mul_disjoint (disjoint_shift (mem_powerset.1 heta) xi)]
  ring

/-! ## The claim -/

theorem claim : statement :=
  ⟨productIdentity_holds, windowRecursion_holds⟩

end Collatz.L8972
