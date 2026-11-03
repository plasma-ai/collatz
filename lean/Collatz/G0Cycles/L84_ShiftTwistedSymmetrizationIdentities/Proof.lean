/-
Collatz/G0Cycles/L84_ShiftTwistedSymmetrizationIdentities/Proof.lean -- proof of
claim L84.

Wiki claim: wiki/theory/g0_cycles/L84_shift_twisted_symmetrization_identities (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Group-ring basics: `[x][y] = [x+y]` and its product form
  (`basisElt_mul`, `prod_basisElt`), `P(c)` and `P_L(c; s)` as range
  sums, products of orbit sums as sums over the box `[0, n)^k`
  (`prod_orbitSum`), and box sums in coordinates (`sum_pi_two`,
  `sum_pi_three`).
* (ii) at k = 2: the unrestricted double sum split into `q_1 < q_2`,
  `q_1 > q_2` and the diagonal, which merges to `P(a+b)` (`sym_two`); the
  collision shapes, diagonal merge and distinct-pair sum
  (`collision_diag`, `collision_offdiag`).
* (ii) at k = 3: a permuted ordered sum is the box sum over the
  permuted ordering (`orderedSum_comp_perm`); the six orderings
  (`sum_perm_three`) and the coincidence-pattern box sums of the
  collision products (`triple_all`, `triple_01`, `triple_02`,
  `triple_12`, `triple_012`) reduce the partition-lattice
  inclusion-exclusion to a pointwise indicator identity (`ind_three`,
  `sym_three`).
* (iii): ordered pairs re-indexed by gap and left anchor
  (`sum_lt_pairs`) give the left-anchored direction (`mirror_left`); the
  right anchor and `2^{-g} 2^g = 1` give the reversed direction
  (`mirror_right`), and the defect is their difference (`mirror_defect`).
* (i): the anchored positions `G_j` (`anchoredPos_succ`,
  `anchoredPos_strictMono`, `anchoredPos_gaps`) put admissible position
  vectors in bijection with (gap vector, left anchor) pairs, the
  substitution `q_j = q_1 + G_j` of the prose proof
  (`gap_decomposition`).
* (iv): the `[0]`-coefficient of `E_k` counts zero-sum tuples
  (`coeff_orderedSum_zero`); a window contributes its length iff its
  coefficient vanishes, since `2` is a unit (`coeff_windowSum_zero`),
  giving the count formula (`spike_count`); at k = 2 with staircase
  weights the vanishing reads `2^g = -3` (`stair_closed`), and the
  criterion follows through `2^g = 2^m ↔ g ≡ m [MOD orderOf 2]`
  (`pow_two_eq_iff`, `avoider_crit`).
* Witnesses: `2^8 = 1` mod 17 and the eight residues exclude `-3`
  (`order_obstruction_17`); mod 13, `2^10 = -3` and no `g ≤ 9` hits
  (`avoid_13`), while `g = 10` hits at `n = 11` (`hit_13`).
-/
import Collatz.G0Cycles.L84_ShiftTwistedSymmetrizationIdentities.Statement
import Mathlib

namespace Collatz.L84

open Finset

/-! Group-ring basics -/

theorem basisElt_mul {p : ℕ} (x y : ZMod p) :
    basisElt p x * basisElt p y = basisElt p (x + y) := by
  simp [basisElt, AddMonoidAlgebra.single_mul_single]

theorem prod_basisElt {p : ℕ} {ι : Type*} (s : Finset ι) (f : ι → ZMod p) :
    ∏ i ∈ s, basisElt p (f i) = basisElt p (∑ i ∈ s, f i) := by
  simp [basisElt, AddMonoidAlgebra.prod_single]

theorem orbitSum_eq {p : ℕ} (n : ℕ) (c : ZMod p) :
    orbitSum p n c = ∑ q ∈ range n, basisElt p (c * 2 ^ q) := by
  simp [orbitSum, windowSum]

theorem windowSum_eq {p : ℕ} (L : ℕ) (c : ZMod p) (s : ℕ) :
    windowSum p L c s = ∑ q ∈ range L, basisElt p (c * 2 ^ (s + q)) := by
  rw [windowSum, sum_Ico_eq_sum_range]
  simp

open Classical in
theorem orderedSum_eq_ite {p : ℕ} (n : ℕ) {k : ℕ} (a : Fin k → ZMod p) :
    orderedSum p n a = ∑ q ∈ Fintype.piFinset (fun _ : Fin k => range n),
      if AdmissiblePositions n k q then basisElt p (∑ i, a i * 2 ^ q i) else 0 := by
  rw [orderedSum, sum_filter]

theorem prod_orbitSum {p : ℕ} (n : ℕ) {k : ℕ} (w : Fin k → ZMod p) :
    ∏ i, orbitSum p n (w i) = ∑ q ∈ Fintype.piFinset (fun _ : Fin k => range n),
      basisElt p (∑ i, w i * 2 ^ q i) := by
  simp only [orbitSum_eq]
  rw [prod_univ_sum]
  simp [prod_basisElt]

/-! Box sums in coordinates -/

theorem sum_pi_two {M : Type*} [AddCommMonoid M] (n : ℕ) (f : (Fin 2 → ℕ) → M) :
    ∑ u ∈ Fintype.piFinset (fun _ : Fin 2 => range n), f u =
      ∑ x ∈ range n, ∑ y ∈ range n, f ![x, y] := by
  rw [← sum_product']
  refine sum_nbij' (fun u => (u 0, u 1)) (fun v => ![v.1, v.2]) ?_ ?_ ?_ ?_ ?_
  · intro u hu
    simp only [Fintype.mem_piFinset] at hu
    simp [hu 0, hu 1]
  · intro v hv
    simp only [mem_product] at hv
    simp only [Fintype.mem_piFinset]
    intro i
    fin_cases i <;> simp [hv.1, hv.2]
  · intro u _
    funext i
    fin_cases i <;> rfl
  · intro v _
    rfl
  · intro u _
    congr 1
    funext i
    fin_cases i <;> rfl

theorem sum_pi_three {M : Type*} [AddCommMonoid M] (n : ℕ) (f : (Fin 3 → ℕ) → M) :
    ∑ u ∈ Fintype.piFinset (fun _ : Fin 3 => range n), f u =
      ∑ x ∈ range n, ∑ y ∈ range n, ∑ z ∈ range n, f ![x, y, z] := by
  simp_rw [← sum_product']
  refine sum_nbij' (fun u => (u 0, u 1, u 2)) (fun v => ![v.1, v.2.1, v.2.2])
    ?_ ?_ ?_ ?_ ?_
  · intro u hu
    simp only [Fintype.mem_piFinset] at hu
    simp [hu 0, hu 1, hu 2]
  · intro v hv
    simp only [mem_product] at hv
    simp only [Fintype.mem_piFinset]
    intro i
    fin_cases i <;> simp [hv.1, hv.2.1, hv.2.2]
  · intro u _
    funext i
    fin_cases i <;> rfl
  · intro v _
    rfl
  · intro u _
    congr 1
    funext i
    fin_cases i <;> rfl

theorem adm_two_iff (n : ℕ) (x y : ℕ) (hx : x < n) (hy : y < n) :
    AdmissiblePositions n 2 ![x, y] ↔ x < y := by
  simp only [AdmissiblePositions, Fin.strictMono_iff_lt_succ, Fin.forall_fin_one,
    Fin.forall_fin_two]
  simp [hx, hy]

theorem adm_three_iff (n : ℕ) (x y z : ℕ) (hx : x < n) (hy : y < n) (hz : z < n) :
    AdmissiblePositions n 3 ![x, y, z] ↔ x < y ∧ y < z := by
  simp only [AdmissiblePositions, Fin.strictMono_iff_lt_succ, Fin.forall_fin_succ]
  simp [hx, hy, hz]

/-! (ii) at k = 2 and the collision terms -/

theorem orderedSum_two_eq {p : ℕ} (n : ℕ) (a b : ZMod p) :
    orderedSum p n ![a, b] = ∑ x ∈ range n, ∑ y ∈ range n,
      if x < y then basisElt p (a * 2 ^ x + b * 2 ^ y) else 0 := by
  rw [orderedSum_eq_ite, sum_pi_two]
  refine sum_congr rfl fun x hx => sum_congr rfl fun y hy => ?_
  rw [mem_range] at hx hy
  by_cases h : x < y <;> simp [adm_two_iff n x y hx hy, h]

theorem sym_two {p : ℕ} (n : ℕ) (a b : ZMod p) :
    orderedSum p n ![a, b] + orderedSum p n ![b, a] + orbitSum p n (a + b) =
      orbitSum p n a * orbitSum p n b := by
  rw [orderedSum_two_eq, orderedSum_two_eq, orbitSum_eq, orbitSum_eq, orbitSum_eq,
    sum_mul_sum]
  conv_lhs => enter [1, 2]; rw [sum_comm]
  rw [← sum_add_distrib, ← sum_add_distrib]
  refine sum_congr rfl fun x hx => ?_
  rw [← sum_add_distrib]
  have hd : basisElt p ((a + b) * 2 ^ x) = ∑ y ∈ range n,
      if x = y then basisElt p (a * 2 ^ x + b * 2 ^ y) else 0 := by
    rw [sum_ite_eq]
    simp [hx, add_mul]
  rw [hd, ← sum_add_distrib]
  refine sum_congr rfl fun y _ => ?_
  rw [basisElt_mul]
  rcases lt_trichotomy x y with h | rfl | h
  · simp [h, h.ne, h.not_gt]
  · simp
  · simp [h, h.ne', h.not_gt, add_comm]

theorem collision_diag {p : ℕ} (n : ℕ) (x y : ZMod p) :
    ∑ q ∈ range n, basisElt p (x * 2 ^ q) * basisElt p (y * 2 ^ q) = orbitSum p n (x + y) := by
  simp [basisElt_mul, orbitSum_eq, add_mul]

theorem collision_offdiag {p : ℕ} (n : ℕ) (x y : ZMod p) :
    ∑ q ∈ range n, ∑ r ∈ range n,
        (if q ≠ r then basisElt p (x * 2 ^ q + y * 2 ^ r) else 0) =
      orbitSum p n x * orbitSum p n y - orbitSum p n (x + y) := by
  rw [orbitSum_eq, orbitSum_eq, orbitSum_eq, sum_mul_sum, eq_sub_iff_add_eq,
    ← sum_add_distrib]
  refine sum_congr rfl fun q hq => ?_
  have hd : basisElt p ((x + y) * 2 ^ q) = ∑ r ∈ range n,
      if q = r then basisElt p (x * 2 ^ q + y * 2 ^ r) else 0 := by
    rw [sum_ite_eq]
    simp [hq, add_mul]
  rw [hd, ← sum_add_distrib]
  refine sum_congr rfl fun r _ => ?_
  rw [basisElt_mul]
  by_cases h : q = r <;> simp [h]

/-! (iii) the mirror form -/

theorem sum_lt_pairs {M : Type*} [AddCommMonoid M] (n : ℕ) (f : ℕ → ℕ → M) :
    ∑ x ∈ range n, ∑ y ∈ range n, (if x < y then f x y else 0) =
      ∑ g ∈ Icc 1 (n - 1), ∑ q ∈ range (n - g), f q (q + g) := by
  rw [← sum_product' (f := fun x y => if x < y then f x y else 0), ← sum_filter,
    sum_sigma']
  refine sum_nbij' (fun v => ⟨v.2 - v.1, v.1⟩) (fun s => (s.2, s.2 + s.1)) ?_ ?_ ?_ ?_ ?_
  · rintro ⟨x, y⟩ h
    simp only [mem_filter, mem_product, mem_range] at h
    simp only [mem_sigma, mem_Icc, mem_range]
    omega
  · rintro ⟨g, q⟩ h
    simp only [mem_sigma, mem_Icc, mem_range] at h
    simp only [mem_filter, mem_product, mem_range]
    omega
  · rintro ⟨x, y⟩ h
    simp only [mem_filter, mem_product, mem_range] at h
    simp only [Prod.mk.injEq, true_and]
    omega
  · rintro ⟨g, q⟩ _
    simp
  · rintro ⟨x, y⟩ h
    simp only [mem_filter, mem_product, mem_range] at h
    simp only
    congr 1
    omega

theorem twoZPow_natCast {p : ℕ} (g : ℕ) : twoZPow p (g : ℤ) = 2 ^ g := rfl

theorem twoZPow_neg_succ {p : ℕ} (g : ℕ) :
    twoZPow p (-((g + 1 : ℕ) : ℤ)) = 2⁻¹ ^ (g + 1) := rfl

theorem mirror_left {p : ℕ} (n : ℕ) (a b : ZMod p) :
    orderedSum p n ![a, b] =
      ∑ g ∈ Icc 1 (n - 1), windowSum p (n - g) (rayCoeff a b g) 0 := by
  rw [orderedSum_two_eq, sum_lt_pairs]
  refine sum_congr rfl fun g _ => ?_
  rw [windowSum_eq]
  refine sum_congr rfl fun q _ => ?_
  rw [rayCoeff, twoZPow_natCast]
  congr 1
  ring

theorem mirror_right {p : ℕ} (hp2 : IsUnit (2 : ZMod p)) (n : ℕ) (a b : ZMod p) :
    orderedSum p n ![b, a] =
      ∑ g ∈ Icc 1 (n - 1), windowSum p (n - g) (rayCoeff a b (-(g : ℤ))) g := by
  rw [orderedSum_two_eq, sum_lt_pairs]
  refine sum_congr rfl fun g hg => ?_
  rw [mem_Icc] at hg
  obtain ⟨g, rfl⟩ : ∃ g', g = g' + 1 := ⟨g - 1, by omega⟩
  rw [windowSum_eq]
  refine sum_congr rfl fun q _ => ?_
  rw [rayCoeff, twoZPow_neg_succ]
  have h : (2 : ZMod p)⁻¹ ^ (g + 1) * 2 ^ (g + 1) = 1 := by
    rw [← mul_pow, ZMod.inv_mul_of_unit _ hp2, one_pow]
  congr 1
  linear_combination (-(b * 2 ^ q)) * h

theorem mirror_defect {p : ℕ} (hp2 : IsUnit (2 : ZMod p)) (n : ℕ) (a b : ZMod p) :
    orderedSum p n ![a, b] - orderedSum p n ![b, a] =
      ∑ g ∈ Icc 1 (n - 1),
        (windowSum p (n - g) (rayCoeff a b g) 0 -
          windowSum p (n - g) (rayCoeff a b (-(g : ℤ))) g) := by
  rw [mirror_left, mirror_right hp2, ← sum_sub_distrib]

/-! (ii) at k = 3: the S_3 sum on the box `[0, n)^3` -/

open Classical in
theorem orderedSum_comp_perm {p : ℕ} (n : ℕ) {k : ℕ} (w : Fin k → ZMod p)
    (σ : Equiv.Perm (Fin k)) :
    orderedSum p n (w ∘ σ) = ∑ u ∈ Fintype.piFinset (fun _ : Fin k => range n),
      if AdmissiblePositions n k (u ∘ σ) then basisElt p (∑ j, w j * 2 ^ u j) else 0 := by
  rw [orderedSum_eq_ite]
  refine sum_nbij' (fun q => q ∘ σ.symm) (fun u => u ∘ σ) ?_ ?_ ?_ ?_ ?_
  · intro q hq
    simp only [Fintype.mem_piFinset] at hq ⊢
    exact fun i => hq _
  · intro u hu
    simp only [Fintype.mem_piFinset] at hu ⊢
    exact fun i => hu _
  · intro q _
    funext i
    simp
  · intro u _
    funext i
    simp
  · intro q _
    have h1 : (q ∘ σ.symm) ∘ σ = q := by
      funext i
      simp
    have h2 : ∑ i, (w ∘ σ) i * 2 ^ q i = ∑ j, w j * 2 ^ (q ∘ σ.symm) j :=
      Fintype.sum_equiv σ _ _ fun i => by simp
    rw [h1, h2]

theorem sum_perm_three {M : Type*} [AddCommMonoid M] (f : Equiv.Perm (Fin 3) → M) :
    ∑ σ, f σ = f 1 + f (Equiv.swap 0 1) + f (Equiv.swap 0 2) + f (Equiv.swap 1 2) +
      f (Equiv.swap 0 1 * Equiv.swap 1 2) + f (Equiv.swap 1 2 * Equiv.swap 0 1) := by
  rw [show (univ : Finset (Equiv.Perm (Fin 3))) =
      {1, Equiv.swap 0 1, Equiv.swap 0 2, Equiv.swap 1 2,
        Equiv.swap 0 1 * Equiv.swap 1 2, Equiv.swap 1 2 * Equiv.swap 0 1} by decide]
  rw [sum_insert (by decide), sum_insert (by decide), sum_insert (by decide),
    sum_insert (by decide), sum_insert (by decide), sum_singleton]
  abel

theorem sum3_ite_eq01 {M : Type*} [AddCommMonoid M] (n : ℕ) (G : ℕ → ℕ → ℕ → M) :
    ∑ x ∈ range n, ∑ y ∈ range n, ∑ z ∈ range n, (if x = y then G x y z else 0) =
      ∑ x ∈ range n, ∑ z ∈ range n, G x x z := by
  refine sum_congr rfl fun x hx => ?_
  have h : ∀ y, (∑ z ∈ range n, if x = y then G x y z else 0) =
      if x = y then ∑ z ∈ range n, G x y z else 0 := fun y => by
    split_ifs <;> simp
  simp_rw [h]
  rw [sum_ite_eq]
  simp [hx]

theorem sum3_ite_eq02 {M : Type*} [AddCommMonoid M] (n : ℕ) (G : ℕ → ℕ → ℕ → M) :
    ∑ x ∈ range n, ∑ y ∈ range n, ∑ z ∈ range n, (if x = z then G x y z else 0) =
      ∑ x ∈ range n, ∑ y ∈ range n, G x y x := by
  refine sum_congr rfl fun x hx => sum_congr rfl fun y _ => ?_
  rw [sum_ite_eq]
  simp [hx]

theorem sum3_ite_eq12 {M : Type*} [AddCommMonoid M] (n : ℕ) (G : ℕ → ℕ → ℕ → M) :
    ∑ x ∈ range n, ∑ y ∈ range n, ∑ z ∈ range n, (if y = z then G x y z else 0) =
      ∑ x ∈ range n, ∑ y ∈ range n, G x y y := by
  refine sum_congr rfl fun x _ => sum_congr rfl fun y hy => ?_
  rw [sum_ite_eq]
  simp [hy]

theorem sum3_ite_eq012 {M : Type*} [AddCommMonoid M] (n : ℕ) (G : ℕ → ℕ → ℕ → M) :
    ∑ x ∈ range n, ∑ y ∈ range n, ∑ z ∈ range n,
        (if x = y ∧ y = z then G x y z else 0) =
      ∑ x ∈ range n, G x x x := by
  simp_rw [ite_and]
  rw [sum3_ite_eq01]
  refine sum_congr rfl fun x hx => ?_
  rw [sum_ite_eq]
  simp [hx]

theorem triple_all {p : ℕ} (n : ℕ) (a b c : ZMod p) :
    orbitSum p n a * orbitSum p n b * orbitSum p n c = ∑ x ∈ range n, ∑ y ∈ range n,
      ∑ z ∈ range n, basisElt p (a * 2 ^ x + b * 2 ^ y + c * 2 ^ z) := by
  simp only [orbitSum_eq]
  rw [sum_mul_sum, sum_mul]
  refine sum_congr rfl fun x _ => ?_
  rw [sum_mul]
  refine sum_congr rfl fun y _ => ?_
  rw [mul_sum]
  simp only [basisElt_mul]

theorem triple_01 {p : ℕ} (n : ℕ) (a b c : ZMod p) :
    orbitSum p n (a + b) * orbitSum p n c = ∑ x ∈ range n, ∑ y ∈ range n,
      ∑ z ∈ range n,
        (if x = y then basisElt p (a * 2 ^ x + b * 2 ^ y + c * 2 ^ z) else 0) := by
  rw [sum3_ite_eq01]
  simp only [orbitSum_eq]
  rw [sum_mul_sum]
  refine sum_congr rfl fun x _ => sum_congr rfl fun z _ => ?_
  rw [basisElt_mul]
  congr 1
  ring

theorem triple_02 {p : ℕ} (n : ℕ) (a b c : ZMod p) :
    orbitSum p n (a + c) * orbitSum p n b = ∑ x ∈ range n, ∑ y ∈ range n,
      ∑ z ∈ range n,
        (if x = z then basisElt p (a * 2 ^ x + b * 2 ^ y + c * 2 ^ z) else 0) := by
  rw [sum3_ite_eq02]
  simp only [orbitSum_eq]
  rw [sum_mul_sum]
  refine sum_congr rfl fun x _ => sum_congr rfl fun y _ => ?_
  rw [basisElt_mul]
  congr 1
  ring

theorem triple_12 {p : ℕ} (n : ℕ) (a b c : ZMod p) :
    orbitSum p n (b + c) * orbitSum p n a = ∑ x ∈ range n, ∑ y ∈ range n,
      ∑ z ∈ range n,
        (if y = z then basisElt p (a * 2 ^ x + b * 2 ^ y + c * 2 ^ z) else 0) := by
  rw [sum3_ite_eq12, mul_comm]
  simp only [orbitSum_eq]
  rw [sum_mul_sum]
  refine sum_congr rfl fun x _ => sum_congr rfl fun y _ => ?_
  rw [basisElt_mul]
  congr 1
  ring

theorem triple_012 {p : ℕ} (n : ℕ) (a b c : ZMod p) :
    orbitSum p n (a + b + c) = ∑ x ∈ range n, ∑ y ∈ range n, ∑ z ∈ range n,
      (if x = y ∧ y = z then basisElt p (a * 2 ^ x + b * 2 ^ y + c * 2 ^ z) else 0) := by
  rw [sum3_ite_eq012, orbitSum_eq]
  refine sum_congr rfl fun x _ => ?_
  congr 1
  ring

theorem ind_three {R : Type*} [CommRing R] (X : R) (x y z : ℕ) :
    ((((((if x < y ∧ y < z then X else 0) + if y < x ∧ x < z then X else 0) +
            if z < y ∧ y < x then X else 0) + if x < z ∧ z < y then X else 0) +
        if y < z ∧ z < x then X else 0) + if z < x ∧ x < y then X else 0) =
      (((X - if x = y then X else 0) - if x = z then X else 0) - if y = z then X else 0) +
        2 * if x = y ∧ y = z then X else 0 := by
  split_ifs <;> first | omega | ring

theorem sym_three {p : ℕ} (n : ℕ) (a b c : ZMod p) :
    ∑ σ : Equiv.Perm (Fin 3), orderedSum p n (![a, b, c] ∘ σ) =
      orbitSum p n a * orbitSum p n b * orbitSum p n c
        - orbitSum p n (a + b) * orbitSum p n c
        - orbitSum p n (a + c) * orbitSum p n b
        - orbitSum p n (b + c) * orbitSum p n a
        + 2 * orbitSum p n (a + b + c) := by
  rw [triple_all, triple_01, triple_02, triple_12, triple_012]
  simp only [orderedSum_comp_perm]
  rw [sum_comm, sum_pi_three]
  simp only [← sum_sub_distrib, ← sum_add_distrib, mul_sum]
  refine sum_congr rfl fun x hx => sum_congr rfl fun y hy => sum_congr rfl fun z hz => ?_
  rw [mem_range] at hx hy hz
  rw [sum_perm_three]
  have e0 : (![x, y, z] ∘ ⇑(1 : Equiv.Perm (Fin 3))) = ![x, y, z] := by
    funext i; fin_cases i <;> rfl
  have e1 : (![x, y, z] ∘ ⇑(Equiv.swap (0 : Fin 3) 1)) = ![y, x, z] := by
    funext i; fin_cases i <;> rfl
  have e2 : (![x, y, z] ∘ ⇑(Equiv.swap (0 : Fin 3) 2)) = ![z, y, x] := by
    funext i; fin_cases i <;> rfl
  have e3 : (![x, y, z] ∘ ⇑(Equiv.swap (1 : Fin 3) 2)) = ![x, z, y] := by
    funext i; fin_cases i <;> rfl
  have e4 : (![x, y, z] ∘ ⇑(Equiv.swap 0 1 * Equiv.swap 1 2 : Equiv.Perm (Fin 3))) = ![y, z, x] := by
    funext i; fin_cases i <;> rfl
  have e5 : (![x, y, z] ∘ ⇑(Equiv.swap 1 2 * Equiv.swap 0 1 : Equiv.Perm (Fin 3))) = ![z, x, y] := by
    funext i; fin_cases i <;> rfl
  rw [e0, e1, e2, e3, e4, e5, adm_three_iff n x y z hx hy hz, adm_three_iff n y x z hy hx hz,
    adm_three_iff n z y x hz hy hx, adm_three_iff n x z y hx hz hy,
    adm_three_iff n y z x hy hz hx, adm_three_iff n z x y hz hx hy]
  simp only [Fin.sum_univ_three, Matrix.cons_val_zero, Matrix.cons_val_one,
    Matrix.cons_val_two, Matrix.head_cons, Matrix.tail_cons]
  exact ind_three _ x y z

/-! (i) the gap decomposition -/

theorem anchoredPos_zero {m : ℕ} (g : Fin m → ℕ) : anchoredPos g 0 = 0 := by
  simp [anchoredPos]

theorem anchoredPos_succ {m : ℕ} (g : Fin m → ℕ) (j : Fin m) :
    anchoredPos g j.succ = anchoredPos g j.castSucc + g j := by
  unfold anchoredPos
  have h : univ.filter (fun i : Fin m => i.val < j.succ.val) =
      insert j (univ.filter (fun i : Fin m => i.val < j.castSucc.val)) := by
    ext i
    simp only [mem_filter, mem_univ, true_and, mem_insert, Fin.val_succ, Fin.val_castSucc,
      Fin.ext_iff]
    omega
  rw [h, sum_insert (by simp), add_comm]

theorem anchoredPos_last {m : ℕ} (g : Fin m → ℕ) :
    anchoredPos g (Fin.last m) = ∑ j, g j := by
  unfold anchoredPos
  rw [filter_true_of_mem fun i _ => by simp]

theorem anchoredPos_le {m : ℕ} (g : Fin m → ℕ) (j : Fin (m + 1)) :
    anchoredPos g j ≤ ∑ i, g i :=
  sum_le_sum_of_subset (filter_subset _ _)

theorem anchoredPos_strictMono {m : ℕ} (g : Fin m → ℕ) (hg : ∀ j, 1 ≤ g j) :
    StrictMono (anchoredPos g) :=
  Fin.strictMono_iff_lt_succ.mpr fun j => by
    rw [anchoredPos_succ]
    have := hg j
    omega

/-- The gap vector of a position vector: `g_j = q_{j+1} - q_j`. -/
def gaps {m : ℕ} (q : Fin (m + 1) → ℕ) : Fin m → ℕ :=
  fun j => q j.succ - q j.castSucc

theorem anchoredPos_gaps {m : ℕ} (q : Fin (m + 1) → ℕ) (hq : StrictMono q) (j : Fin (m + 1)) :
    anchoredPos (gaps q) j = q j - q 0 := by
  induction j using Fin.induction with
  | zero => simp [anchoredPos_zero]
  | succ j ih =>
    rw [anchoredPos_succ, ih]
    have h1 := hq.monotone (Fin.zero_le j.castSucc)
    have h2 := hq (Fin.castSucc_lt_succ (i := j))
    simp only [gaps]
    omega

theorem gap_decomposition {p m : ℕ} (n : ℕ) (a : Fin (m + 1) → ZMod p) :
    orderedSum p n a =
      ∑ g ∈ gapVectors m n, windowSum p (n - ∑ j, g j) (anchoredCoeff a g) 0 := by
  simp only [windowSum_eq, zero_add]
  rw [sum_sigma', orderedSum]
  refine sum_nbij' (fun q => ⟨gaps q, q 0⟩) (fun x => fun j => x.2 + anchoredPos x.1 j)
    ?_ ?_ ?_ ?_ ?_
  · intro q hq
    simp only [mem_filter, Fintype.mem_piFinset, mem_range, AdmissiblePositions] at hq
    obtain ⟨hb, hmono, -⟩ := hq
    have hsum : ∑ j, gaps q j = q (Fin.last m) - q 0 := by
      rw [← anchoredPos_last, anchoredPos_gaps q hmono]
    have hl := hb (Fin.last m)
    have h0 := hmono.monotone (Fin.zero_le (Fin.last m))
    simp only [mem_sigma, gapVectors, mem_filter, Fintype.mem_piFinset, mem_range]
    refine ⟨⟨fun j => ?_, fun j => ?_, ?_⟩, ?_⟩
    · have := hb j.succ
      simp only [gaps]
      omega
    · have := hmono (Fin.castSucc_lt_succ (i := j))
      simp only [gaps]
      omega
    · rw [hsum]
      omega
    · rw [hsum]
      omega
  · rintro ⟨g, s⟩ h
    simp only [mem_sigma, gapVectors, mem_filter, Fintype.mem_piFinset, mem_range] at h
    obtain ⟨⟨-, hg1, -⟩, hs⟩ := h
    simp only [mem_filter, Fintype.mem_piFinset, mem_range, AdmissiblePositions]
    have hb : ∀ j, s + anchoredPos g j < n := fun j => by
      have := anchoredPos_le g j
      omega
    refine ⟨hb, ?_, hb⟩
    intro i j hij
    have := anchoredPos_strictMono g hg1 hij
    simp only
    omega
  · intro q hq
    simp only [mem_filter, AdmissiblePositions] at hq
    funext j
    simp only
    rw [anchoredPos_gaps q hq.2.1]
    have := hq.2.1.monotone (Fin.zero_le j)
    omega
  · rintro ⟨g, s⟩ _
    simp only [Sigma.mk.injEq]
    refine ⟨?_, ?_⟩
    · funext j
      simp only [gaps]
      rw [anchoredPos_succ]
      omega
    · simp [anchoredPos_zero]
  · intro q hq
    simp only [mem_filter, AdmissiblePositions] at hq
    congr 1
    rw [anchoredCoeff, sum_mul]
    refine sum_congr rfl fun j _ => ?_
    rw [anchoredPos_gaps q hq.2.1, mul_assoc, ← pow_add,
      Nat.sub_add_cancel (hq.2.1.monotone (Fin.zero_le j))]

/-! (iv) the spike corollary -/

theorem coeff_basisElt {p : ℕ} (c d : ZMod p) :
    (basisElt p c).coeff d = if c = d then 1 else 0 := by
  simp [basisElt, AddMonoidAlgebra.coeff_single, Finsupp.single_apply]

theorem coeff_orderedSum_zero {p : ℕ} (n : ℕ) {k : ℕ} (a : Fin k → ZMod p) :
    (orderedSum p n a).coeff 0 = (zeroCount p n a : ℤ) := by
  classical
  rw [orderedSum, AddMonoidAlgebra.coeff_sum, Finsupp.finsetSum_apply]
  simp only [coeff_basisElt]
  rw [sum_boole, zeroCount, filter_filter]

theorem two_ne_zero_of_prime {p : ℕ} (hp : p.Prime) (hp2 : p ≠ 2) : (2 : ZMod p) ≠ 0 := by
  intro h
  have h' : ((2 : ℕ) : ZMod p) = 0 := by exact_mod_cast h
  rw [ZMod.natCast_eq_zero_iff] at h'
  have := Nat.le_of_dvd (by norm_num) h'
  have := hp.two_le
  omega

theorem coeff_windowSum_zero {p : ℕ} [Fact p.Prime] (h2 : (2 : ZMod p) ≠ 0) (L : ℕ)
    (c : ZMod p) (s : ℕ) :
    (windowSum p L c s).coeff 0 = if c = 0 then (L : ℤ) else 0 := by
  rw [windowSum, AddMonoidAlgebra.coeff_sum, Finsupp.finsetSum_apply]
  simp only [coeff_basisElt]
  have h : ∀ q : ℕ, (c * 2 ^ q = 0 ↔ c = 0) := fun q => by simp [h2]
  simp only [h]
  by_cases hc : c = 0 <;> simp [hc]

theorem spike_count {p m : ℕ} [Fact p.Prime] (h2 : (2 : ZMod p) ≠ 0) (n : ℕ)
    (a : Fin (m + 1) → ZMod p) :
    zeroCount p n a =
      ∑ g ∈ (gapVectors m n).filter (fun g => anchoredCoeff a g = 0), (n - ∑ j, g j) := by
  have h := congrArg (fun x => x.coeff 0) (gap_decomposition n a)
  simp only [coeff_orderedSum_zero, AddMonoidAlgebra.coeff_sum, Finsupp.finsetSum_apply,
    coeff_windowSum_zero h2] at h
  rw [sum_filter]
  exact_mod_cast h

/-! (iv) the k = 2 staircase closed form and the avoider criterion -/

theorem staircase_two {p : ℕ} (t : ZMod p) : staircase 2 t = ![t * 3, t] := by
  funext i
  fin_cases i <;> simp [staircase]

theorem stair_closed {p : ℕ} (hp : p.Prime) (hp2 : p ≠ 2) (n : ℕ) (t : ZMod p) (ht : t ≠ 0) :
    zeroCount p n (staircase 2 t) =
      ∑ g ∈ (Icc 1 (n - 1)).filter (fun g => (2 : ZMod p) ^ g = -3), (n - g) := by
  have := Fact.mk hp
  have h2 := two_ne_zero_of_prime hp hp2
  have h := congrArg (fun x => x.coeff 0) (mirror_left n (t * 3) t)
  simp only [← staircase_two, coeff_orderedSum_zero, AddMonoidAlgebra.coeff_sum,
    Finsupp.finsetSum_apply, coeff_windowSum_zero h2] at h
  have hray : ∀ g : ℕ, rayCoeff (t * 3) t g = 0 ↔ (2 : ZMod p) ^ g = -3 := by
    intro g
    rw [rayCoeff, twoZPow_natCast]
    constructor
    · intro hg
      have hm : t * (2 ^ g + 3) = 0 := by linear_combination hg
      rcases mul_eq_zero.mp hm with h0 | h0
      · exact absurd h0 ht
      · linear_combination h0
    · intro hg
      rw [hg]
      ring
  simp only [hray] at h
  rw [sum_filter]
  exact_mod_cast h

theorem pow_two_eq_iff {p : ℕ} (hp : p.Prime) (hp2 : p ≠ 2) (g m : ℕ) :
    (2 : ZMod p) ^ g = 2 ^ m ↔ g ≡ m [MOD orderOf (2 : ZMod p)] := by
  have := Fact.mk hp
  let u : (ZMod p)ˣ := Units.mk0 2 (two_ne_zero_of_prime hp hp2)
  have hu : (u : ZMod p) = 2 := rfl
  rw [← hu, orderOf_units, ← Units.val_pow_eq_pow_val, ← Units.val_pow_eq_pow_val,
    Units.val_inj]
  exact pow_eq_pow_iff_modEq

theorem avoider_crit {p : ℕ} (hp : p.Prime) (hp2 : p ≠ 2) (n : ℕ) (t : ZMod p) (ht : t ≠ 0) :
    zeroCount p n (staircase 2 t) = 0 ↔ orderObstruction p ∨ rangeObstruction p n := by
  rw [stair_closed hp hp2 n t ht, sum_eq_zero_iff]
  have key : (∀ g ∈ (Icc 1 (n - 1)).filter (fun g => (2 : ZMod p) ^ g = -3), n - g = 0) ↔
      ¬ ∃ g : ℕ, 1 ≤ g ∧ g ≤ n - 1 ∧ (2 : ZMod p) ^ g = -3 := by
    constructor
    · rintro h ⟨g, h1, h2, h3⟩
      have := h g (by simp [mem_filter, mem_Icc, h1, h2, h3])
      omega
    · intro h g hg
      simp only [mem_filter, mem_Icc] at hg
      exact absurd ⟨g, hg.1.1, hg.1.2, hg.2⟩ h
  rw [key]
  constructor
  · intro H
    by_cases hm : ∃ m : ℕ, (2 : ZMod p) ^ m = -3
    · obtain ⟨m, hm⟩ := hm
      refine Or.inr ⟨m, hm, fun g h1 h2 hmod => H ⟨g, h1, h2, ?_⟩⟩
      rw [(pow_two_eq_iff hp hp2 g m).mpr hmod, hm]
    · exact Or.inl hm
  · rintro (ho | ⟨m, hm, hr⟩) ⟨g, h1, h2, hg⟩
    · exact ho ⟨g, hg⟩
    · exact hr g h1 h2 ((pow_two_eq_iff hp hp2 g m).mp (hg.trans hm.symm))

/-! (iv) the two inhabited branches -/

theorem order_obstruction_17 : orderObstruction 17 := by
  rintro ⟨m, hm⟩
  have h8 : (2 : ZMod 17) ^ 8 = 1 := by decide
  rw [← Nat.div_add_mod m 8, pow_add, pow_mul, h8, one_pow, one_mul] at hm
  have hr : m % 8 < 8 := Nat.mod_lt _ (by norm_num)
  generalize m % 8 = r at hm hr
  interval_cases r <;> revert hm <;> decide

theorem not_order_obstruction_13 : ¬ orderObstruction 13 :=
  fun h => h ⟨10, by decide⟩

theorem avoid_13 (n : ℕ) (hn : n ≤ 10) (t : ZMod 13) (ht : t ≠ 0) :
    zeroCount 13 n (staircase 2 t) = 0 := by
  rw [stair_closed (by norm_num) (by norm_num) n t ht]
  refine sum_eq_zero fun g hg => ?_
  simp only [mem_filter, mem_Icc] at hg
  obtain ⟨⟨h1, h2⟩, h3⟩ := hg
  exfalso
  have hg9 : g ≤ 9 := by omega
  interval_cases g <;> revert h3 <;> decide

theorem hit_13 (t : ZMod 13) (ht : t ≠ 0) : zeroCount 13 11 (staircase 2 t) ≠ 0 := by
  rw [stair_closed (by norm_num) (by norm_num) 11 t ht]
  intro h
  have hmem : 10 ∈ (Icc 1 (11 - 1)).filter (fun g => (2 : ZMod 13) ^ g = -3) := by
    rw [mem_filter, mem_Icc]
    exact ⟨by norm_num, by decide⟩
  have := single_le_sum (f := fun g => 11 - g) (fun _ _ => Nat.zero_le _) hmem
  omega

theorem branches : branchesInhabited := by
  refine ⟨⟨order_obstruction_17, fun n t ht =>
    (avoider_crit (by norm_num) (by norm_num) n t ht).mpr (Or.inl order_obstruction_17)⟩,
    not_order_obstruction_13, fun n hn => ⟨?_, fun t ht => avoid_13 n hn t ht⟩, hit_13⟩
  exact ((avoider_crit (by norm_num) (by norm_num) n 1 (by decide)).mp
    (avoid_13 n hn 1 (by decide))).resolve_left not_order_obstruction_13

/-! The claim -/

theorem claim : statement := by
  refine ⟨fun p hp hp2 _hp3 => ?_, branches⟩
  have := Fact.mk hp
  have h2 := two_ne_zero_of_prime hp hp2
  have hu : IsUnit (2 : ZMod p) := h2.isUnit
  exact ⟨fun m n a => gap_decomposition n a,
    fun n a b c => ⟨sym_two n a b, sym_three n a b c⟩,
    fun n x y => ⟨collision_diag n x y, collision_offdiag n x y⟩,
    fun n a b => ⟨mirror_left n a b, mirror_right hu n a b, mirror_defect hu n a b⟩,
    fun m n a => ⟨coeff_orderedSum_zero n a, spike_count h2 n a⟩,
    fun n t ht => stair_closed hp hp2 n t ht,
    fun n t ht => avoider_crit hp hp2 n t ht⟩

end Collatz.L84
