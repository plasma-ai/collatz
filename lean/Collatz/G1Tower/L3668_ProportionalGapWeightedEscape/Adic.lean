/-
Collatz/G1Tower/L3668_ProportionalGapWeightedEscape/Adic.lean -- the `3`-adic ring `ℤ_(3)[t]`, the leading `3`-adic term of the constant coefficient `c_0`, and the
existence of a member of `S_h` with `c_0` a unit at three.
-/
import Mathlib
import Collatz.G1Tower.L3667_ProportionalGapWeightedDescent.Proof
import Collatz.G1Tower.L3668_ProportionalGapWeightedEscape.Statement

section
open Collatz.L3663 Polynomial
namespace Collatz.L3668

def Z3 (c : ℚ) : Prop := padicNorm 3 c ≤ 1

theorem Z3_zero : Z3 0 := by unfold Z3; simp
theorem Z3_one : Z3 1 := by unfold Z3; simp
theorem Z3_neg {c : ℚ} (h : Z3 c) : Z3 (-c) := by unfold Z3 at *; simpa using h
theorem Z3_add {c c' : ℚ} (h : Z3 c) (h' : Z3 c') : Z3 (c + c') := by
  unfold Z3 at *
  exact (padicNorm.nonarchimedean).trans (max_le h h')
theorem Z3_mul {c c' : ℚ} (h : Z3 c) (h' : Z3 c') : Z3 (c * c') := by
  unfold Z3 at *
  rw [padicNorm.mul]
  calc padicNorm 3 c * padicNorm 3 c' ≤ 1 * 1 := mul_le_mul h h' (padicNorm.nonneg _) zero_le_one
    _ = 1 := one_mul 1
theorem padicNorm_three_two : padicNorm 3 (2 : ℚ) = 1 := by
  have := padicNorm.padicNorm_of_prime_of_ne (p := 3) (q := 2) (by norm_num)
  simpa using this
theorem Z3_two_zpow (q : ℤ) : Z3 ((2 : ℚ) ^ q) := by
  have key : ∀ n : ℕ, padicNorm 3 ((2 : ℚ) ^ n) = 1 := by
    intro n
    induction n with
    | zero => simp
    | succ n ih => rw [pow_succ, padicNorm.mul, ih, padicNorm_three_two, one_mul]
  unfold Z3
  rcases Int.eq_nat_or_neg q with ⟨n, rfl | rfl⟩
  · rw [zpow_natCast, key]
  · rw [zpow_neg, zpow_natCast, ← one_div, padicNorm.div, padicNorm.one, key]; simp

theorem Z3_int (z : ℤ) : Z3 (z : ℚ) := by
  unfold Z3; exact padicNorm.of_int z

theorem Z3_of_DyQ {c : ℚ} (h : DyQ c) : Z3 c := by
  obtain ⟨z, k, rfl⟩ := h
  have : (z : ℚ) / 2 ^ k = z * (2 : ℚ) ^ (-(k : ℤ)) := by
    rw [zpow_neg, zpow_natCast]; ring
  rw [this]
  exact Z3_mul (Z3_int z) (Z3_two_zpow _)

def GenR (x : Fld) : Prop := ∃ (c : ℚ) (m : ℤ), x = mono c m ∧ Z3 c

/-- The ring `ℤ_(3)[t, t⁻¹]`. -/
noncomputable def R3sub : AddSubgroup Fld := AddSubgroup.closure {x | GenR x}

theorem mono_mem_R3 {c : ℚ} (h : Z3 c) (m : ℤ) : mono c m ∈ R3sub :=
  AddSubgroup.subset_closure ⟨c, m, rfl, h⟩

theorem R3_mul {x y : Fld} (hx : x ∈ R3sub) (hy : y ∈ R3sub) : x * y ∈ R3sub := by
  induction hx using AddSubgroup.closure_induction with
  | mem x hx =>
    obtain ⟨c, m, rfl, hc⟩ := hx
    induction hy using AddSubgroup.closure_induction with
    | mem y hy =>
      obtain ⟨c', m', rfl, hc'⟩ := hy
      rw [mono_mul]
      exact mono_mem_R3 (Z3_mul hc hc') _
    | zero => simp
    | add y z _ _ ih1 ih2 => rw [mul_add]; exact add_mem ih1 ih2
    | neg y _ ih => rw [mul_neg]; exact neg_mem ih
  | zero => simp
  | add x z _ _ ih1 ih2 => rw [add_mul]; exact add_mem ih1 ih2
  | neg x _ ih => rw [neg_mul]; exact neg_mem ih

theorem R3_one : (1 : Fld) ∈ R3sub := by
  rw [← mono_one]; exact mono_mem_R3 Z3_one 0

theorem R3_coord {x : Fld} (hx : x ∈ R3sub) (i : ℕ) : Z3 (coord x i) := by
  induction hx using AddSubgroup.closure_induction with
  | mem x hx =>
    obtain ⟨c, m, rfl, hc⟩ := hx
    rw [coord_mono]
    split_ifs
    · exact Z3_mul hc (Z3_two_zpow _)
    · exact Z3_zero
  | zero => rw [coord_zero]; exact Z3_zero
  | add x y _ _ ih1 ih2 => rw [coord_add]; exact Z3_add ih1 ih2
  | neg x _ ih => rw [coord_neg]; exact Z3_neg ih

theorem R3_of_coord {x : Fld} (hx : ∀ i < 20, Z3 (coord x i)) : x ∈ R3sub := by
  rw [sum_coord x]
  refine sum_mem fun i hi => ?_
  have : algebraMap ℚ Fld (coord x i) * tt ^ i = mono (coord x i) i := by simp [mono]
  rw [this]
  exact mono_mem_R3 (hx i (Finset.mem_range.1 hi)) _

theorem R3_of_Ssub {x : Fld} (hx : x ∈ Ssub) : x ∈ R3sub :=
  R3_of_coord fun i _ => Z3_of_DyQ (Ssub_coord hx i)

theorem R3_alg {c : ℚ} (h : Z3 c) : algebraMap ℚ Fld c ∈ R3sub := by
  rw [← mono_zero_exp]; exact mono_mem_R3 h 0

theorem R3_zpow_tt (n : ℤ) : tt ^ n ∈ R3sub := by
  rw [tt_zpow_eq_mono]; exact mono_mem_R3 Z3_one n

theorem R3_proj {x : Fld} (hx : x ∈ R3sub) : Z3 (proj x) := by
  unfold proj
  have : ∀ s : Finset ℕ, Z3 (∑ i ∈ s, projWeight i * coord x i) := by
    intro s
    induction s using Finset.induction_on with
    | empty => simpa using Z3_zero
    | insert i s hi ih =>
      rw [Finset.sum_insert hi]
      exact Z3_add (Z3_mul (Z3_of_DyQ (DyQ_projWeight i)) (R3_coord hx i)) ih
  exact this _

/-- `x ∈ 3 R`. -/
def In3 (x : Fld) : Prop := ∃ s ∈ R3sub, x = algebraMap ℚ Fld 3 * s

theorem In3_proj {x : Fld} (hx : In3 x) : padicNorm 3 (proj x) ≤ 1 / 3 := by
  obtain ⟨s, hs, rfl⟩ := hx
  rw [proj_smul, padicNorm.mul]
  have h3 : padicNorm 3 (3 : ℚ) = 1 / 3 := by
    have := padicNorm.padicNorm_p_of_prime (p := 3)
    simpa using this
  rw [h3]
  have := R3_proj hs
  unfold Z3 at this
  calc (1 / 3 : ℚ) * padicNorm 3 (proj s) ≤ 1 / 3 * 1 := by gcongr
    _ = 1 / 3 := by ring


theorem In3_zero : In3 0 := ⟨0, zero_mem _, by simp⟩

theorem In3_add {x y : Fld} (hx : In3 x) (hy : In3 y) : In3 (x + y) := by
  obtain ⟨s, hs, rfl⟩ := hx
  obtain ⟨s', hs', rfl⟩ := hy
  exact ⟨s + s', add_mem hs hs', by ring⟩

theorem In3_mul {x y : Fld} (hx : In3 x) (hy : y ∈ R3sub) : In3 (x * y) := by
  obtain ⟨s, hs, rfl⟩ := hx
  exact ⟨s * y, R3_mul hs hy, by ring⟩

theorem In3_neg {x : Fld} (hx : In3 x) : In3 (-x) := by
  obtain ⟨s, hs, rfl⟩ := hx
  exact ⟨-s, neg_mem hs, by ring⟩

theorem In3_three_mul {s : Fld} (hs : s ∈ R3sub) : In3 (algebraMap ℚ Fld 3 * s) := ⟨s, hs, rfl⟩

theorem R3_three : algebraMap ℚ Fld 3 ∈ R3sub := R3_alg (Z3_int 3)

theorem R3_of_In3 {x : Fld} (hx : In3 x) : x ∈ R3sub := by
  obtain ⟨s, hs, rfl⟩ := hx
  exact R3_mul R3_three hs

theorem padicNorm_three_pow (n : ℕ) : padicNorm 3 ((3 : ℚ) ^ n) = ((3 : ℚ) ^ n)⁻¹ := by
  induction n with
  | zero => simp
  | succ n ih =>
    have h := padicNorm.padicNorm_p_of_prime (p := 3)
    simp only [Nat.cast_ofNat] at h
    rw [pow_succ, padicNorm.mul, ih, h, mul_inv]

theorem exists_L (q : ℚ) : ∃ L : ℕ, Z3 ((3 : ℚ) ^ L * q) := by
  by_cases hq : q = 0
  · exact ⟨0, by simp [hq, Z3_zero]⟩
  refine ⟨(-padicValRat 3 q).toNat, ?_⟩
  unfold Z3
  rw [padicNorm.mul, padicNorm_three_pow, padicNorm.eq_zpow_of_nonzero hq]
  have h1 : (3 : ℚ) ^ (-padicValRat 3 q) ≤ (3 : ℚ) ^ (((-padicValRat 3 q).toNat : ℕ) : ℤ) :=
    zpow_le_zpow_right₀ (by norm_num) (Int.self_le_toNat _)
  rw [zpow_natCast] at h1
  have h2 : (0 : ℚ) < ((3 : ℚ) ^ (-padicValRat 3 q).toNat)⁻¹ := by positivity
  calc ((3 : ℚ) ^ (-padicValRat 3 q).toNat)⁻¹ * (3 : ℚ) ^ (-padicValRat 3 q)
      ≤ ((3 : ℚ) ^ (-padicValRat 3 q).toNat)⁻¹ * (3 : ℚ) ^ (-padicValRat 3 q).toNat :=
        mul_le_mul_of_nonneg_left h1 h2.le
    _ = 1 := inv_mul_cancel₀ (by positivity)

theorem R3_clear {x : Fld} (n : ℕ) (hx : ∀ i < 20, Z3 ((3 : ℚ) ^ n * coord x i)) :
    algebraMap ℚ Fld ((3 : ℚ) ^ n) * x ∈ R3sub :=
  R3_of_coord fun i hi => by rw [coord_smul]; exact hx i hi

theorem exists_L_coord (x : Fld) : ∃ n : ℕ, ∀ i < 20, Z3 ((3 : ℚ) ^ n * coord x i) := by
  have : ∀ i ∈ Finset.range 20, ∃ L : ℕ, Z3 ((3 : ℚ) ^ L * coord x i) := fun i _ => exists_L _
  choose! L hL using this
  refine ⟨∑ i ∈ Finset.range 20, L i, fun i hi => ?_⟩
  have hle : L i ≤ ∑ j ∈ Finset.range 20, L j :=
    Finset.single_le_sum (f := L) (fun _ _ => Nat.zero_le _) (Finset.mem_range.2 hi)
  obtain ⟨k, hk⟩ := Nat.exists_eq_add_of_le hle
  rw [hk, pow_add, mul_comm ((3 : ℚ) ^ L i), mul_assoc]
  have h3k : Z3 ((3 : ℚ) ^ k) := by
    have := Z3_int ((3 : ℤ) ^ k)
    simpa using this
  exact Z3_mul h3k (hL i (Finset.mem_range.2 hi))

theorem R3_pow {x : Fld} (hx : x ∈ R3sub) (k : ℕ) : x ^ k ∈ R3sub := by
  induction k with
  | zero => simpa using R3_one
  | succ k ih => rw [pow_succ]; exact R3_mul ih hx

theorem In3_sum {ι : Type*} (t : Finset ι) (f : ι → Fld) (h : ∀ i ∈ t, In3 (f i)) :
    In3 (∑ i ∈ t, f i) := by
  classical
  induction t using Finset.induction_on with
  | empty => simpa using In3_zero
  | insert i t hi ih =>
    rw [Finset.sum_insert hi]
    exact In3_add (h i (Finset.mem_insert_self _ _)) (ih fun j hj => h j (Finset.mem_insert_of_mem hj))

/-- Inverse of `1 + 3 s` stays in `1 + 3 R`. -/
theorem inv_one_add {s : Fld} (hs : s ∈ R3sub) (hne : (1 : Fld) + algebraMap ℚ Fld 3 * s ≠ 0) :
    ∃ s2 ∈ R3sub, ((1 : Fld) + algebraMap ℚ Fld 3 * s)⁻¹ = 1 + algebraMap ℚ Fld 3 * s2 := by
  set y : Fld := 1 + algebraMap ℚ Fld 3 * s with hy
  set z : Fld := -(algebraMap ℚ Fld 3 * s) with hz
  have hy1 : y = 1 - z := by rw [hy, hz]; ring
  obtain ⟨n, hn⟩ := exists_L_coord y⁻¹
  have hw : algebraMap ℚ Fld ((3 : ℚ) ^ n) * y⁻¹ ∈ R3sub := R3_clear n hn
  have hgeo : y⁻¹ = (∑ k ∈ Finset.range (n + 1), z ^ k) + z ^ (n + 1) * y⁻¹ := by
    have := mul_neg_geom_sum z (n + 1)
    rw [← hy1] at this
    field_simp
    linear_combination (-1 : Fld) * this
  have hzR : z ∈ R3sub := neg_mem (R3_mul R3_three hs)
  have hz3 : ∀ k : ℕ, In3 (z ^ (k + 1)) := by
    intro k
    rw [pow_succ', hz]
    have : -(algebraMap ℚ Fld 3 * s) * z ^ k = algebraMap ℚ Fld 3 * (-(s * z ^ k)) := by ring
    rw [this]
    exact In3_three_mul (neg_mem (R3_mul hs (R3_pow hzR k)))
  have hlast : In3 (z ^ (n + 1) * y⁻¹) := by
    have e : z ^ (n + 1) * y⁻¹ =
        algebraMap ℚ Fld 3 * (-(s * (-s) ^ n * (algebraMap ℚ Fld ((3 : ℚ) ^ n) * y⁻¹))) := by
      rw [map_pow, hz, pow_succ', neg_pow, mul_pow]
      ring
    rw [e]
    exact In3_three_mul (neg_mem (R3_mul (R3_mul hs (R3_pow (neg_mem hs) n)) hw))
  have hsum : In3 (∑ k ∈ Finset.range n, z ^ (k + 1)) :=
    In3_sum _ _ fun k _ => hz3 k
  obtain ⟨s2, hs2, he⟩ := In3_add hsum hlast
  refine ⟨s2, hs2, ?_⟩
  rw [hgeo, Finset.sum_range_succ' _ n, pow_zero]
  calc _ = 1 + ((∑ k ∈ Finset.range n, z ^ (k + 1)) + z ^ (n + 1) * y⁻¹) := by ring
    _ = _ := by rw [he]


theorem not_dvd_den {q : ℚ} (h : Z3 q) : ¬ 3 ∣ q.den := by
  intro hd
  obtain ⟨d', hd'⟩ := hd
  have hcop : Nat.Coprime q.num.natAbs q.den := q.reduced
  have hn3 : ¬ (3 : ℤ) ∣ q.num := by
    intro h3
    have h3' : 3 ∣ q.num.natAbs := by
      have := Int.natAbs_dvd_natAbs.2 h3
      simpa using this
    have := Nat.Coprime.coprime_dvd_right (⟨d', hd'⟩ : 3 ∣ q.den) hcop
    have h33 : 3 ∣ Nat.gcd q.num.natAbs q.den := Nat.dvd_gcd h3' ⟨d', hd'⟩
    rw [hcop] at h33
    omega
  have h1 : padicNorm 3 (q.num : ℚ) = 1 := padicNorm.int_eq_one_iff _ |>.2 hn3
  have h2 : padicNorm 3 (q.den : ℚ) ≤ 1 / 3 := by
    rw [hd']
    push_cast
    rw [padicNorm.mul]
    have h3 : padicNorm 3 (3 : ℚ) = 1 / 3 := by
      have := padicNorm.padicNorm_p_of_prime (p := 3)
      simpa using this
    rw [h3]
    have : padicNorm 3 (d' : ℚ) ≤ 1 := padicNorm.of_nat d'
    calc (1 / 3 : ℚ) * padicNorm 3 (d' : ℚ) ≤ 1 / 3 * 1 := by gcongr
      _ = 1 / 3 := by ring
  have hden0 : (q.den : ℚ) ≠ 0 := by exact_mod_cast q.den_nz
  have hnorm : padicNorm 3 q = 1 / padicNorm 3 (q.den : ℚ) := by
    have := congrArg (padicNorm 3) (Rat.num_div_den q).symm
    rw [this, padicNorm.div, h1]
  unfold Z3 at h
  rw [hnorm] at h
  have hpos : 0 < padicNorm 3 (q.den : ℚ) :=
    lt_of_le_of_ne (padicNorm.nonneg _) (Ne.symm (padicNorm.nonzero hden0))
  rw [div_le_one hpos] at h
  linarith

theorem R3_clear_int {u : Fld} (hu : u ∈ R3sub) :
    ∃ (N : ℕ) (z : Fin 20 → ℤ), 0 < N ∧ ¬ 3 ∣ N ∧
      ∑ i : Fin 20, (z i : Fld) * tt ^ (i : ℕ) = (N : Fld) * u := by
  obtain ⟨N, hN⟩ : ∃ N : ℕ, N = ∏ i ∈ Finset.range 20, (coord u i).den := ⟨_, rfl⟩
  have hex : ∀ i ∈ Finset.range 20, ∃ z : ℤ, (z : ℚ) = N * coord u i := by
    intro i hi
    obtain ⟨c, hc⟩ : (coord u i).den ∣ N := by
      rw [hN]; exact Finset.dvd_prod_of_mem (fun i => (coord u i).den) hi
    refine ⟨c * (coord u i).num, ?_⟩
    have h1 := Rat.mul_den_eq_num (coord u i)
    have hc' : (N : ℚ) = (coord u i).den * c := by exact_mod_cast hc
    rw [hc']; push_cast; rw [← h1]; ring
  choose! z hz using hex
  refine ⟨N, fun i => z i, ?_, ?_, ?_⟩
  · rw [hN]; exact Finset.prod_pos fun i _ => (coord u i).den_pos
  · rw [hN]
    intro hd
    obtain ⟨i, hi, hdi⟩ := (Nat.prime_three.prime.dvd_finsetProd_iff _).1 hd
    exact not_dvd_den (R3_coord hu i) hdi
  · conv_rhs => rw [sum_coord u, Finset.mul_sum]
    rw [Fin.sum_univ_eq_sum_range (fun i => (z i : Fld) * tt ^ i) 20]
    refine Finset.sum_congr rfl fun i hi => ?_
    rw [← mul_assoc, ← map_natCast (algebraMap ℚ Fld), ← map_mul, ← hz i hi]
    simp

end Collatz.L3668
end

section
open Polynomial Collatz.L3663 Collatz.L3667

namespace Collatz.L3668

theorem CU_uPoly (a : ℕ) (η : ℤ) (h : ℕ) (x : Vec) :
    CU a η h (mm h) (uPoly x) = ∑ p : Fin 3 × Fin 20,
      algebraMap ℚ Fld (x p : ℚ) * (tt ^ (p.2 : ℕ) * Cm a η h (mm h) (X ^ (p.1 : ℕ))) := by
  rw [CU_eq_Cm a η h (mm h) _ (natDegree_HuPoly a h x), uPoly_eq, Cm_sum]
  refine Finset.sum_congr rfl fun p _ => ?_
  rw [Cm_Cmul, CmRow, ← map_intCast (algebraMap ℚ Fld)]

/-- the input supported on `v^0` with `u_0 = ∑ z_i t^i`. -/
def zvec (z : Fin 20 → ℤ) : Vec := fun p => if p.1 = 0 then z p.2 else 0

theorem AU_zvec (a h : ℕ) (z : Fin 20 → ℤ) :
    AU a h (mm h) (uPoly (zvec z)) =
      (∑ i : Fin 20, (z i : Fld) * tt ^ (i : ℕ)) * Aj a h (mm h) 0 := by
  rw [AU_uPoly, Fintype.sum_prod_type, Fin.sum_univ_three, Finset.sum_mul]
  simp only [zvec, Fin.isValue, ite_true]
  have h1 : ∀ i : Fin 20, (if ((1 : Fin 3)) = 0 then z i else 0) = 0 := fun i => by simp
  have h2 : ∀ i : Fin 20, (if ((2 : Fin 3)) = 0 then z i else 0) = 0 := fun i => by simp
  simp only [h1, h2, Int.cast_zero, map_zero, zero_mul, Finset.sum_const_zero, add_zero]
  refine Finset.sum_congr rfl fun i _ => ?_
  simp [map_intCast]
  ring

theorem CU_zvec (a : ℕ) (η : ℤ) (h : ℕ) (z : Fin 20 → ℤ) :
    CU a η h (mm h) (uPoly (zvec z)) =
      (∑ i : Fin 20, (z i : Fld) * tt ^ (i : ℕ)) * Cm a η h (mm h) (X ^ 0) := by
  rw [CU_uPoly, Fintype.sum_prod_type, Fin.sum_univ_three, Finset.sum_mul]
  simp only [zvec, Fin.isValue, ite_true]
  have h1 : ∀ i : Fin 20, (if ((1 : Fin 3)) = 0 then z i else 0) = 0 := fun i => by simp
  have h2 : ∀ i : Fin 20, (if ((2 : Fin 3)) = 0 then z i else 0) = 0 := fun i => by simp
  simp only [h1, h2, Int.cast_zero, map_zero, zero_mul, Finset.sum_const_zero, add_zero]
  refine Finset.sum_congr rfl fun i _ => ?_
  simp [map_intCast]
  ring

theorem c1_eq {η : ℤ} {h : ℕ} {x : Vec} {c : ℤ × ℤ} (hc : IsForm 3 η h x c) : c1 h x = c.1 := by
  unfold c1
  rw [← hc.1]
  simp

theorem c0_eq {η : ℤ} {h : ℕ} {x : Vec} {c : ℤ × ℤ} (hc : IsForm 3 η h x c) : c0 η h x = c.2 := by
  unfold c0
  rw [← hc.2]
  simp

theorem Emin_eq (h : ℕ) : Emin h (mm h) 0 = -(28 * (h : ℤ) + 50) := by
  unfold Emin mm
  have e1 : ((4 * h + 4) * (4 * h + 4 + 21) / 2 : ℕ) = 8 * h ^ 2 + 58 * h + 50 := by
    apply Nat.div_eq_of_eq_mul_left (by norm_num); ring
  rw [e1]
  push_cast
  ring

theorem gam_eq (h : ℕ) :
    gam h (mm h) 0 + 26 * (T1 (2 * h + 0) : ℤ) = 52 * (h : ℤ) ^ 2 + 772 * h + 1336 := by
  unfold gam mm
  have e : 4 * h + 4 - (2 * h + 0) = 2 * h + 4 := by omega
  rw [e]
  have h0 := two_T0_int (2 * h + 4)
  push_cast at h0 ⊢
  nlinarith

theorem gam_mod (h : ℕ) :
    (52 * (h : ℤ) ^ 2 + 772 * h + 1336) % 20 = 0 ∨ (52 * (h : ℤ) ^ 2 + 772 * h + 1336) % 20 = 8 ∨
      (52 * (h : ℤ) ^ 2 + 772 * h + 1336) % 20 = 16 := by
  have key : ∀ x : ZMod 20, 52 * x ^ 2 + 772 * x + 1336 = 0 ∨ 52 * x ^ 2 + 772 * x + 1336 = 8 ∨
      52 * x ^ 2 + 772 * x + 1336 = 16 := by decide
  have := key (h : ZMod 20)
  have hc : ∀ r : ℤ, ((52 * (h : ℤ) ^ 2 + 772 * h + 1336 : ℤ) : ZMod 20) = (r : ZMod 20) →
      (52 * (h : ℤ) ^ 2 + 772 * h + 1336) % 20 = r % 20 := by
    intro r hr
    exact (ZMod.intCast_eq_intCast_iff' _ _ _).1 hr
  push_cast at hc
  rcases this with h0 | h0 | h0
  · left; have := hc 0 (by push_cast; exact h0); simpa using this
  · right; left; have := hc 8 (by push_cast; exact h0); simpa using this
  · right; right; have := hc 16 (by push_cast; exact h0); simpa using this

end Collatz.L3668
end

section
open Polynomial Collatz.L3663 Collatz.L3667

namespace Collatz.L3668

theorem padicNorm_two_pow (n : ℕ) : padicNorm 3 ((2 : ℚ) ^ n) = 1 := by
  induction n with
  | zero => simp
  | succ n ih => rw [pow_succ, padicNorm.mul, ih, padicNorm_three_two, one_mul]

theorem padicNorm_two_zpow3 (q : ℤ) : padicNorm 3 ((2 : ℚ) ^ q) = 1 := by
  rcases Int.eq_nat_or_neg q with ⟨n, rfl | rfl⟩
  · rw [zpow_natCast, padicNorm_two_pow]
  · rw [zpow_neg, zpow_natCast, ← one_div, padicNorm.div, padicNorm.one, padicNorm_two_pow]; simp

theorem proj_lead_form (h : ℕ) :
    ∃ (w : ℚ) (q : ℤ), (w = 1 ∨ w = 2) ∧
      proj (mono 1 (52 * (h : ℤ) ^ 2 + 772 * h + 1336) -
        mono 1 (52 * (h : ℤ) ^ 2 + 772 * h + 1336 - 6)) = w * 2 ^ q := by
  rw [proj_sub, proj_mono, proj_mono]
  rcases gam_mod h with h0 | h0 | h0
  · have n1 : ((52 * (h : ℤ) ^ 2 + 772 * h + 1336) % 20).toNat = 0 := by omega
    have n2 : (52 * (h : ℤ) ^ 2 + 772 * h + 1336 - 6) % 20 = 14 := by omega
    rw [n1, n2]
    have w0 : projWeight 0 = 1 := by simp [projWeight]
    have w14 : projWeight (Int.toNat 14) = 0 := by simp [projWeight]
    rw [w0, w14]
    exact ⟨1, _, Or.inl rfl, by ring⟩
  · have n1 : ((52 * (h : ℤ) ^ 2 + 772 * h + 1336) % 20).toNat = 8 := by omega
    have n2 : (52 * (h : ℤ) ^ 2 + 772 * h + 1336 - 6) % 20 = 2 := by omega
    rw [n1, n2]
    have w0 : projWeight 8 = 2 := by simp [projWeight]
    have w14 : projWeight (Int.toNat 2) = 0 := by simp [projWeight]
    rw [w0, w14]
    exact ⟨2, _, Or.inr rfl, by ring⟩
  · have n1 : ((52 * (h : ℤ) ^ 2 + 772 * h + 1336) % 20).toNat = 16 := by omega
    have n2 : (52 * (h : ℤ) ^ 2 + 772 * h + 1336 - 6) % 20 = 10 := by omega
    rw [n1, n2]
    have w0 : projWeight 16 = 2 := by simp [projWeight]
    have w14 : projWeight (Int.toNat 10) = 0 := by simp [projWeight]
    rw [w0, w14]
    exact ⟨2, _, Or.inr rfl, by ring⟩

theorem padicNorm_proj_lead (η : ℤ) (hη : η = 1 ∨ η = -1) (h : ℕ) :
    padicNorm 3 (η * proj (mono 1 (52 * (h : ℤ) ^ 2 + 772 * h + 1336) -
      mono 1 (52 * (h : ℤ) ^ 2 + 772 * h + 1336 - 6))) = 1 := by
  obtain ⟨w, q, hw, he⟩ := proj_lead_form h
  rw [he, padicNorm.mul, padicNorm.mul, padicNorm_two_zpow3]
  have h1 : padicNorm 3 (η : ℚ) = 1 := by
    rcases hη with rfl | rfl <;> simp
  have h2 : padicNorm 3 w = 1 := by
    rcases hw with rfl | rfl
    · simp
    · exact padicNorm_three_two
  rw [h1, h2]; simp


theorem mono_zero_alg3 : mono (((3 : ℕ) : ℚ)) 0 = algebraMap ℚ Fld 3 := by
  rw [mono_zero_exp]; norm_num

theorem mono_pow_alg (α : ℕ) :
    mono ((((3 : ℕ) : ℚ)) ^ (α : ℤ)) 0 = algebraMap ℚ Fld ((3 : ℚ) ^ α) := by
  rw [mono_zero_exp, zpow_natCast]; norm_num

theorem exists_unit_member (η : ℤ) (hη : η = 1 ∨ η = -1) {h : ℕ} (hh : 1 ≤ h) :
    ∃ x ∈ Sh 3 h, ¬ (3 : ℤ) ∣ c0 η h x := by
  have ha : Odd (3 : ℕ) := by decide
  have hL : 2 * h + 0 ≤ mm h := by unfold mm; omega
  obtain ⟨sA, hsA, hA0⟩ := Aj_lead ha hh (mm h) 0 hL
  obtain ⟨sC, hsC, hC0⟩ := Cm_lead ha (η := η) hh (mm h) 0 hL
  have hne : Aj 3 h (mm h) 0 ≠ 0 := Aj_ne ha le_rfl hh (mm h) 0 hL
  obtain ⟨n, hn⟩ : ∃ n : ℤ, n = -(26 * (T1 (2 * h + 0) : ℤ)) := ⟨_, rfl⟩
  rw [← hn] at hA0
  have hcc : tt ^ n * tt ^ (-n) = (1 : Fld) := by rw [← zpow_add₀ tt_ne_zero]; simp
  rw [mono_pow_alg, mono_zero_alg3] at hA0
  rw [Emin_eq, mono_zero_alg3] at hC0
  have hβ : (((3 : ℕ) : ℚ)) ^ (-(28 * (h : ℤ) + 50) - 10) = ((3 : ℚ) ^ (28 * h + 60))⁻¹ := by
    rw [show -(28 * (h : ℤ) + 50) - 10 = -((28 * h + 60 : ℕ) : ℤ) by push_cast; ring, zpow_neg,
      zpow_natCast]
    norm_num
  rw [hβ, mono_zero_exp] at hC0
  obtain ⟨P, hP⟩ : ∃ P : Fld, P = algebraMap ℚ Fld ((3 : ℚ) ^ T1 (2 * h + 0)) := ⟨_, rfl⟩
  rw [← hP] at hA0
  obtain ⟨A3, hA3⟩ : ∃ A3 : Fld, A3 = algebraMap ℚ Fld 3 := ⟨_, rfl⟩
  rw [← hA3] at hA0 hC0
  have hs1 : tt ^ (-n) * sA ∈ R3sub := R3_of_Ssub (Ssub_mul (tt_zpow_mem_Ssub _) hsA)
  have hAeq : Aj 3 h (mm h) 0 = P * tt ^ n * (1 + A3 * (tt ^ (-n) * sA)) := by
    rw [hA0]
    linear_combination (-(P * A3 * sA)) * hcc
  have hy : (1 : Fld) + A3 * (tt ^ (-n) * sA) ≠ 0 := by
    intro h0; apply hne; rw [hAeq, h0, mul_zero]
  obtain ⟨s2, hs2, hw0⟩ := inv_one_add hs1 (by rw [← hA3]; exact hy)
  have hw : (1 + A3 * (tt ^ (-n) * sA))⁻¹ = 1 + A3 * s2 := by rw [hA3]; exact hw0
  generalize hy_def : (1 : Fld) + A3 * (tt ^ (-n) * sA) = y at hAeq hy hw
  have hu : tt ^ (-n) * y⁻¹ ∈ R3sub := by
    refine R3_mul (R3_zpow_tt _) ?_
    rw [hw, hA3]
    exact add_mem R3_one (R3_mul R3_three hs2)
  obtain ⟨N, z, hNpos, hN3, hz⟩ := R3_clear_int hu
  have hyy : y⁻¹ * y = 1 := inv_mul_cancel₀ hy
  have hAU : AU 3 h (mm h) (uPoly (zvec z)) =
      algebraMap ℚ Fld ((N : ℚ) * (3 : ℚ) ^ T1 (2 * h + 0)) := by
    rw [AU_zvec, hz, hAeq, map_mul, map_natCast, ← hP]
    calc (N : Fld) * (tt ^ (-n) * y⁻¹) * (P * tt ^ n * y)
        = (N : Fld) * P * ((tt ^ n * tt ^ (-n)) * (y⁻¹ * y)) := by ring
      _ = _ := by rw [hcc, hyy]; ring
  refine ⟨zvec z, ?_, ?_⟩
  · intro e _
    unfold descentEq
    rw [hAU, proj_smul, proj_alg]
    ring
  -- the constant coefficient
  obtain ⟨E, hE⟩ : ∃ E : ℤ, E = 52 * (h : ℤ) ^ 2 + 772 * h + 1336 := ⟨_, rfl⟩
  have hcl : tt ^ (-n) * ccLead h (mm h) 0 = mono 1 E - mono 1 (E - 6) := by
    unfold ccLead
    have hg := gam_eq h
    have e1 : -n + gam h (mm h) 0 = E := by omega
    have e2 : -n + (gam h (mm h) 0 - 6) = E - 6 := by omega
    rw [tt_zpow_eq_mono, mul_sub, mono_mul, mono_mul, e1, e2]
    simp
  obtain ⟨W, hW, hCU0⟩ : ∃ W : Fld, W ∈ R3sub ∧ CU 3 η h (mm h) (uPoly (zvec z)) =
      algebraMap ℚ Fld ((N : ℚ) * ((3 : ℚ) ^ (28 * h + 60))⁻¹) *
        (algebraMap ℚ Fld (η : ℚ) * (mono 1 E - mono 1 (E - 6)) + A3 * W) := by
    refine ⟨tt ^ (-n) * s2 * (algebraMap ℚ Fld (η : ℚ) * ccLead h (mm h) 0) +
      tt ^ (-n) * (1 + A3 * s2) * sC, ?_, ?_⟩
    · have hcc' : ccLead h (mm h) 0 ∈ Ssub := ccLead_mem _ _ _
      have hη' : algebraMap ℚ Fld (η : ℚ) ∈ R3sub := R3_alg (Z3_int η)
      refine add_mem (R3_mul (R3_mul (R3_zpow_tt _) hs2) (R3_mul hη' (R3_of_Ssub hcc')))
        (R3_mul (R3_mul (R3_zpow_tt _) ?_) (R3_of_Ssub hsC))
      refine add_mem R3_one (R3_mul ?_ hs2)
      rw [hA3]; exact R3_three
    · rw [CU_zvec, hz, hC0, map_mul, map_natCast, hw, ← hcl]
      ring
  obtain ⟨c, hc⟩ := form_exists ha hη hh (zvec z)
  have hc2 := hc.2
  have hDD : (DD 3 h : ℚ) = (2 : ℚ) ^ dd h * (3 : ℚ) ^ (28 * h + 60) := by
    unfold DD; push_cast; ring
  have hT : padicNorm 3 (proj (A3 * W)) ≤ 1 / 3 :=
    In3_proj ⟨W, hW, by rw [hA3]⟩
  have h3k : ((3 : ℚ) ^ (28 * h + 60)) ≠ 0 := by positivity
  have hc2' : (c.2 : ℚ) = -((2 : ℚ) ^ dd h * N *
      ((η : ℚ) * proj (mono 1 E - mono 1 (E - 6)) + proj (A3 * W))) := by
    rw [hc2, hCU0, proj_smul, proj_add, proj_smul, hDD]
    field_simp
  have hnorm : padicNorm 3 (c.2 : ℚ) = 1 := by
    rw [hc2', padicNorm.neg, padicNorm.mul, padicNorm.mul, padicNorm_two_pow]
    have hN : padicNorm 3 (N : ℚ) = 1 := padicNorm.nat_eq_one_iff N |>.2 hN3
    have hL1 : padicNorm 3 ((η : ℚ) * proj (mono 1 E - mono 1 (E - 6))) = 1 := by
      rw [hE]; exact padicNorm_proj_lead η hη h
    have hne' : padicNorm 3 ((η : ℚ) * proj (mono 1 E - mono 1 (E - 6))) ≠
        padicNorm 3 (proj (A3 * W)) := by
      rw [hL1]; intro h1; rw [← h1] at hT; norm_num at hT
    rw [padicNorm.add_eq_max_of_ne hne', hL1, hN]
    have : max (1 : ℚ) (padicNorm 3 (proj (A3 * W))) = 1 := max_eq_left (hT.trans (by norm_num))
    rw [this]; simp
  rw [c0_eq hc]
  exact (padicNorm.int_eq_one_iff _).1 hnorm

end Collatz.L3668
end
