/-
Collatz/G1Tower/L12290_NativeImageJetCokernel/Proof.lean -- proof of claim L12290.

Wiki claim: wiki/theory/g1_tower/L12290_native_image_jet_cokernel (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Evaluation kernel: Gauss's lemma identifies the evaluation kernel with
  `(3 X - 2) U_(n-1)`, and evaluation maps onto `B`, giving the quotient
  isomorphism (`lin_prim`, `lin_dvd`, `eval_image`, `eval_kernel`,
  `kernel_result`, `iso_result`).
* Jets: on jets, multiplication by `3 X - 2` has determinant `(-2)^N`;
  injectivity gives the zero-image kernel and index multiplicativity the
  covolume formula (`jet_lin`, `detJet`, `injJet`, `range_index`,
  `det_result`).
* Rank criterion: equal successive ranks give a finite relative index, so
  repeated shifts put nonzero multiples of every coordinate vector in the
  smaller jet lattice (`shift_mem`, `rank_stable`, `rank_result`,
  `general`).
* The orbit example: integer matrix certificates in both directions give a
  basis of the complete image, relative index 75 and value gcd 786432
  (`imageBasis`, `cert_lifts`, `cert_coords`, `actual_image`,
  `actual_index`, `value_image`, `index_value`, `example_result`).
-/
import Collatz.G1Tower.L12290_NativeImageJetCokernel.Statement

open Polynomial Module Matrix
open Collatz.L12290
noncomputable section
namespace Collatz.L12290

private abbrev Tup := Fin 5 → ℤ[X]
private abbrev Vec (N : ℕ) := Fin N → ℤ
private def width (m : ℕ) (j : Fin 5) := if j = 0 then m else m - 1
private theorem memU {m : ℕ} {q : Tup} :
    q ∈ U m ↔ ∀ j, q j ∈ degreeLT ℤ (width m j) := by
  simp [U, width, Submodule.mem_pi]

private theorem width_le (m : ℕ) (j : Fin 5) : width m j ≤ m := by
  unfold width
  split <;> omega

private theorem width_pos {n : ℕ} (hn : 2 ≤ n) (j : Fin 5) : 0 < width n j := by
  unfold width
  split <;> omega

private theorem width_step {n : ℕ} (hn : 3 ≤ n) (j : Fin 5) :
    width n j = width (n-1) j + 1 := by
  unfold width
  split <;> omega

private theorem u_le {n : ℕ} (hn : 3 ≤ n) : U (n-1) ≤ U n := by
  intro q hq
  exact memU.mpr fun j => degreeLT_mono (by rw [width_step hn]; omega) (memU.mp hq j)

private theorem memLT {m : ℕ} (hm : 0 < m) (p : ℤ[X]) :
    p ∈ degreeLT ℤ m ↔ p.natDegree < m := by
  by_cases h : p = 0
  · simp [h, hm]
  · rw [mem_degreeLT, natDegree_lt_iff_degree_lt h]

private def ev (n : ℕ) (p : ℤ[X]) : ℤ :=
  ∑ k ∈ Finset.range n, (2^k * 3^(n-1-k)) * p.coeff k

private theorem ev_apply (n : ℕ) (q : Tup) (j : Fin 5) :
    evalMap n q j = ev n (q j) := by
  simp [evalMap, ev, LinearMap.sum_apply]

private theorem ev_rat {n : ℕ} (hn : 0 < n) {p : ℤ[X]} (hp : p ∈ degreeLT ℤ n) :
    (ev n p : ℚ) = 3^(n-1) * aeval (2/3 : ℚ) p := by
  rw [aeval_eq_sum_range' ((memLT hn p).mp hp)]
  simp only [ev, Int.cast_sum, Int.cast_mul, Int.cast_pow, Int.cast_ofNat,
    Finset.mul_sum, div_pow]
  apply Finset.sum_congr rfl
  intro i hi
  have he : n-1 = (n-1-i) + i := by have := Finset.mem_range.mp hi; omega
  conv_rhs => rw [he, pow_add]
  simp only [zsmul_eq_mul]
  change _ = _ * ((p.coeff i : ℚ) * (2^i / 3^i))
  field_simp

private abbrev lin : ℤ[X] := 3*X-2

private theorem lin_deg : lin.natDegree = 1 := by unfold lin; compute_degree!
private theorem lin_ne : lin ≠ 0 := by intro h; simpa [h] using lin_deg

private theorem lin_prim : lin.IsPrimitive := by
  apply isPrimitive_iff_isUnit_of_C_dvd.mpr
  rintro a ⟨p, hp⟩
  apply isUnit_of_dvd_one
  use p.eval 1
  simpa [lin] using congrArg (eval (1 : ℤ)) hp

private theorem lin_dvd {p : ℤ[X]} (hp : aeval (2/3 : ℚ) p = 0) : lin ∣ p := by
  apply (lin_prim.dvd_iff_fraction_map_dvd_fraction_map ℚ).mpr
  have hd : X - C (2/3 : ℚ) ∣ p.map (algebraMap ℤ ℚ) :=
    dvd_iff_isRoot.mpr (by change (p.map (algebraMap ℤ ℚ)).eval _ = 0; rw [eval_map_algebraMap]; exact hp)
  obtain ⟨q, hq⟩ := hd
  refine ⟨C (1/3 : ℚ) * q, ?_⟩
  rw [hq]
  simp only [lin, Polynomial.map_sub, Polynomial.map_mul, map_X, Polynomial.map_ofNat]
  have hc : C (2/3 : ℚ) = (2 : ℚ[X]) * C (1/3 : ℚ) := by
    rw [show (2 : ℚ[X]) = C (2 : ℚ) by rw [C_ofNat], ← C_mul]; norm_num
  have hc' : (3 : ℚ[X]) * C (1/3 : ℚ) = 1 := by
    rw [show (3 : ℚ[X]) = C (3 : ℚ) by rw [C_ofNat], ← C_mul]; norm_num
  rw [hc]
  linear_combination (-(X*q)) * hc'

private theorem lin_mem {m : ℕ} (hm : 0 < m) (p : ℤ[X]) :
    lin * p ∈ degreeLT ℤ (m+1) ↔ p ∈ degreeLT ℤ m := by
  by_cases h : p = 0
  · simp [h]
  · rw [memLT (by omega) _, memLT hm _, natDegree_mul lin_ne h, lin_deg]
    omega

private theorem basePoly_mem (d : ℕ) (c : ℤ) :
    C c * (1-X)^d ∈ degreeLT ℤ (d+1) := by
  rw [memLT (by omega) _]
  have hd : ((1 : ℤ[X])-X).natDegree = 1 := by compute_degree!
  have := natDegree_mul_le (p := C c) (q := ((1 : ℤ[X])-X)^d)
  simp only [natDegree_pow, natDegree_C, hd, mul_one, zero_add] at this
  omega

private theorem ev_base {d n : ℕ} (hd : d < n) (c : ℤ) :
    ev n (C c * (1-X)^d) = 3^(n-1-d)*c := by
  have h := ev_rat (by omega : 0 < n) (degreeLT_mono (by omega) (basePoly_mem d c))
  have he : n-1 = n-1-d+d := by omega
  rw [he, pow_add] at h
  apply (Int.cast_injective (α := ℚ))
  push_cast
  rw [h]
  simp only [map_mul, aeval_C, map_pow, map_sub, map_one, aeval_X]
  norm_num
  rw [one_div, inv_pow]
  field_simp

private theorem ev_triple {n : ℕ} (hn : 2 ≤ n) {p : ℤ[X]} (hp : p ∈ degreeLT ℤ (n-1)) :
    ev n p = 3 * ev (n-1) p := by
  apply (Int.cast_injective (α := ℚ))
  push_cast
  rw [ev_rat (by omega) (degreeLT_mono (by omega) hp), ev_rat (by omega) hp]
  conv_lhs => rw [show n-1 = (n-1-1)+1 by omega, pow_succ]
  ring

private theorem memB (v : Vec 5) :
    v ∈ bTarget ↔ ∀ j : Fin 5, j ≠ 0 → (3 : ℤ) ∣ v j := by
  simp only [bTarget, Submodule.mem_pi, Set.mem_univ, forall_const]
  constructor
  · intro h j hj
    simpa [hj, Ideal.mem_span_singleton] using h j
  · intro h j
    split_ifs with hj
    · trivial
    · exact Ideal.mem_span_singleton.mpr (h j hj)

private theorem eval_image {n : ℕ} (hn : 3 ≤ n) :
    (U n).map (evalMap n) = bTarget := by
  ext v
  constructor
  · rintro ⟨q, hq, rfl⟩
    apply (memB _).mpr
    intro j hj
    rw [ev_apply, ev_triple (by omega) (by simpa [width, hj] using memU.mp hq j)]
    exact dvd_mul_right _ _
  · intro hv
    have hj (j : Fin 5) : ∃ p : ℤ[X], p ∈ degreeLT ℤ (width n j) ∧ ev n p = v j := by
      by_cases hz : j = 0
      · refine ⟨C (v j)*(1-X)^(n-1), ?_, ?_⟩
        · simpa [width, hz, Nat.sub_add_cancel (by omega : 1 ≤ n)] using basePoly_mem (n-1) (v j)
        · rw [ev_base (by omega)]; simp
      · obtain ⟨c, hc⟩ := (memB _).mp hv j hz
        refine ⟨C c*(1-X)^(n-2), ?_, ?_⟩
        · simpa [width, hz, show n-2+1=n-1 by omega] using basePoly_mem (n-2) c
        · rw [ev_base (by omega), show n-1-(n-2)=1 by omega, pow_one, ← hc]
    choose q hq he using hj
    exact ⟨q, memU.mpr hq, funext fun j => (ev_apply ..).trans (he j)⟩

private theorem mulC_apply (q : Tup) (j : Fin 5) : mulC q j = lin * q j := rfl

private theorem eval_kernel {n : ℕ} (hn : 3 ≤ n) :
    U n ⊓ LinearMap.ker (evalMap n) = (U (n-1)).map mulC := by
  ext q
  constructor
  · rintro ⟨hu, hk⟩
    have hj (j : Fin 5) : ∃ p, p ∈ degreeLT ℤ (width (n-1) j) ∧ lin*p = q j := by
      have huj := memU.mp hu j
      have he := ev_rat (by omega : 0 < n) (degreeLT_mono (width_le n j) huj)
      have hz : ev n (q j) = 0 := (ev_apply n q j).symm.trans (congrFun (LinearMap.mem_ker.mp hk) j)
      rw [hz, Int.cast_zero] at he
      have ha : aeval (2/3 : ℚ) (q j) = 0 :=
        (mul_eq_zero.mp he.symm).resolve_left (by positivity)
      obtain ⟨p, hp⟩ := lin_dvd ha
      rw [width_step hn j, hp] at huj
      exact ⟨p, (lin_mem (width_pos (by omega) j) p).mp huj, hp.symm⟩
    choose p hm he using hj
    exact ⟨p, memU.mpr hm, funext (fun j => (mulC_apply ..).trans (he j))⟩
  · rintro ⟨p, hp, rfl⟩
    have hu : mulC p ∈ U n := by
      refine memU.mpr fun j => ?_
      rw [width_step hn j, mulC_apply, lin_mem (width_pos (by omega) j)]
      exact memU.mp hp j
    refine ⟨hu, LinearMap.mem_ker.mpr (funext fun j => ?_)⟩
    rw [ev_apply]
    change ev n _ = 0
    apply (Int.cast_injective (α := ℚ))
    rw [ev_rat (by omega) (degreeLT_mono (width_le n j) (memU.mp hu j)), mulC_apply]
    have hlin : aeval (2/3 : ℚ) lin = 0 := by
      unfold lin
      rw [← C_ofNat 3, ← C_ofNat 2, map_sub, map_mul, aeval_C, aeval_C, aeval_X]
      norm_num
    simp [map_mul, hlin]

private theorem jet_apply (F : PowerSeries ℤ) (N : ℕ) (q : Tup) (i : Fin N) :
    jet F N q i = ∑ j : Fin 5, PowerSeries.coeff i ((q j : PowerSeries ℤ) * F^(j : ℕ)) := by
  simp [jet, LinearMap.sum_apply, LinearMap.mulRight_apply]

private def shift (N : ℕ) : Vec N →ₗ[ℤ] Vec N :=
  LinearMap.pi fun i : Fin N => if h : 1 ≤ i.val then
    LinearMap.proj (⟨i.val-1, by omega⟩ : Fin N) else 0

private theorem shift_apply {N : ℕ} (v : Vec N) (i : Fin N) :
    shift N v i = if h : 1 ≤ i.val then v ⟨i.val-1, by omega⟩ else 0 := by
  simp only [shift, LinearMap.pi_apply]
  split <;> rfl

private theorem jet_X (F : PowerSeries ℤ) (N : ℕ) (q : Tup) :
    jet F N (fun j => X * q j) = shift N (jet F N q) := by
  funext ⟨i, hi⟩
  rw [shift_apply, jet_apply]
  cases i with
  | zero => simp [mul_assoc, PowerSeries.coeff_zero_X_mul]
  | succ i => simp [jet_apply, mul_assoc, PowerSeries.coeff_succ_X_mul]

private theorem mulJet_apply {N : ℕ} (v : Vec N) (i : Fin N) :
    mulJet N v i = 3 * shift N v i - 2 * v i := by
  simp only [mulJet, shift_apply, LinearMap.pi_apply, LinearMap.sub_apply,
    LinearMap.smul_apply, LinearMap.proj_apply, smul_eq_mul]
  split <;> simp

private theorem jet_lin (F : PowerSeries ℤ) (N : ℕ) (q : Tup) :
    jet F N (mulC q) = mulJet N (jet F N q) := by
  have he : mulC q = (3 : ℤ) • (fun j => X*q j) - (2 : ℤ) • q := by
    funext j
    simp only [mulC_apply, lin, Pi.sub_apply, Pi.smul_apply, smul_eq_C_mul, C_ofNat]
    ring
  rw [he, map_sub, map_smul, map_smul, jet_X]
  funext i
  simp [mulJet_apply]

private theorem detJet (N : ℕ) : (mulJet N).det = (-2)^N := by
  let A := LinearMap.toMatrix' (mulJet N)
  have off (i j : Fin N) (hij : i < j) : A i j = 0 := by
    change mulJet N (Pi.single j 1) i = 0
    rw [mulJet_apply, shift_apply]
    split_ifs with hi
    · have hne : (⟨i.val-1, by omega⟩ : Fin N) ≠ j := by
        intro h; have hh : i.val-1 = j.val := congrArg Fin.val h
        have := Fin.lt_def.mp hij; omega
      simp [Pi.single_eq_of_ne hne, Pi.single_eq_of_ne hij.ne]
    · simp [Pi.single_eq_of_ne hij.ne]
  have diag (i : Fin N) : A i i = -2 := by
    change mulJet N (Pi.single i 1) i = -2
    rw [mulJet_apply, shift_apply]
    split_ifs with hi
    · have hne : (⟨i.val-1, by omega⟩ : Fin N) ≠ i := by
        intro h; have hh : i.val-1 = i.val := congrArg Fin.val h; omega
      simp [Pi.single_eq_of_ne hne]
    · simp
  rw [← LinearMap.det_toMatrix']
  change A.det = _
  rw [Matrix.det_of_isLowerTriangular _ (fun {i j} h => off i j h)]
  simp [diag]

private theorem injJet (N : ℕ) : Function.Injective (mulJet N) := by
  apply LinearMap.ker_eq_bot.mp
  by_contra h
  have := LinearMap.det_eq_zero_iff_ker_ne_bot.mpr h
  rw [detJet] at this
  exact (pow_ne_zero _ (by norm_num : (-2 : ℤ) ≠ 0)) this

private theorem ek_le (F : PowerSeries ℤ) (N : ℕ) {n : ℕ} (hn : 3 ≤ n) :
    EK F N n ≤ bTarget := by
  rw [← eval_image hn]
  exact Submodule.map_mono inf_le_left

private abbrev D (F : PowerSeries ℤ) (N n : ℕ) :=
  (TU F N (n-1)).map (mulJet N)

private theorem mult_mem {n : ℕ} (hn : 3 ≤ n) {p : Tup} (hp : p ∈ U (n-1)) :
    mulC p ∈ U n ⊓ LinearMap.ker (evalMap n) := by
  rw [eval_kernel hn]
  exact ⟨p, hp, rfl⟩

private theorem d_le (F : PowerSeries ℤ) (N : ℕ) {n : ℕ} (hn : 3 ≤ n) :
    D F N n ≤ TU F N n := by
  rintro x ⟨y, ⟨p, hp, rfl⟩, rfl⟩
  exact ⟨mulC p, (mult_mem hn hp).1, jet_lin ..⟩

private theorem kernel_result (F : PowerSeries ℤ) (N : ℕ) {n : ℕ} (hn : 3 ≤ n) :
    nativeKernel F N n := by
  ext q
  constructor
  · rintro ⟨⟨hu, hj⟩, he⟩
    obtain ⟨p, hp, rfl⟩ := (eval_kernel hn ▸ (show q ∈ U n ⊓ LinearMap.ker (evalMap n) from ⟨hu, he⟩) :
        q ∈ (U (n-1)).map mulC)
    refine ⟨p, ⟨hp, LinearMap.mem_ker.mpr ((injJet N) ?_)⟩, rfl⟩
    rw [← jet_lin, map_zero]
    exact hj
  · rintro ⟨p, ⟨hp, hj⟩, rfl⟩
    exact ⟨⟨(mult_mem hn hp).1, LinearMap.mem_ker.mpr (by rw [jet_lin, LinearMap.mem_ker.mp hj, map_zero])⟩,
      (mult_mem hn hp).2⟩

private theorem iso_result (F : PowerSeries ℤ) (N : ℕ) {n : ℕ} (hn : 3 ≤ n) :
    nativeIso F N n := by
  let e := (LinearEquiv.ofEq _ _ (eval_image hn)).toLinearMap ∘ₗ (evalMap n).submoduleMap (U n)
  let t : U n →ₗ[ℤ] TU F N n := (jet F N).submoduleMap (U n)
  let A := (EK F N n).submoduleOf bTarget
  let B := (D F N n).submoduleOf (TU F N n)
  let f := A.mkQ ∘ₗ e
  let g := B.mkQ ∘ₗ t
  have hf : Function.Surjective f := A.mkQ_surjective.comp <|
    (LinearEquiv.ofEq _ _ (eval_image hn)).surjective.comp ((evalMap n).submoduleMap_surjective _)
  have hg : Function.Surjective g := B.mkQ_surjective.comp ((jet F N).submoduleMap_surjective _)
  have hk : f.ker = g.ker := by
    ext q
    change A.mkQ (e q) = 0 ↔ B.mkQ (t q) = 0
    rw [Submodule.mkQ_apply, Submodule.mkQ_apply, Submodule.Quotient.mk_eq_zero,
      Submodule.Quotient.mk_eq_zero]
    change evalMap n q.val ∈ EK F N n ↔ jet F N q.val ∈ D F N n
    constructor
    · rintro ⟨k, ⟨hku, hkj⟩, hke⟩
      have he : q.val-k ∈ U n ⊓ LinearMap.ker (evalMap n) := by
        exact ⟨(U n).sub_mem q.2 hku, by simp [LinearMap.mem_ker, hke]⟩
      rw [eval_kernel hn] at he
      obtain ⟨p, hp, he⟩ := he
      refine ⟨jet F N p, ⟨p, hp, rfl⟩, ?_⟩
      rw [← jet_lin, he, map_sub, LinearMap.mem_ker.mp hkj, sub_zero]
    · rintro ⟨_, ⟨p, hp, rfl⟩, hj⟩
      have hm := mult_mem hn hp
      refine ⟨q.val-mulC p, ⟨(U n).sub_mem q.2 hm.1, ?_⟩, ?_⟩
      · simp [LinearMap.mem_ker, jet_lin, hj]
      · rw [map_sub, LinearMap.mem_ker.mp hm.2, sub_zero]
  exact ⟨((f.quotKerEquivOfSurjective hf).symm.trans
    ((Submodule.quotEquivOfEq _ _ hk).trans (g.quotKerEquivOfSurjective hg))).toAddEquiv⟩

private theorem indexB : bTarget.toAddSubgroup.index = 81 := by
  change (AddSubgroup.pi Set.univ (fun j : Fin 5 =>
    (if j = 0 then (⊤ : Submodule ℤ ℤ) else Submodule.span ℤ {(3 : ℤ)}).toAddSubgroup)).index = 81
  rw [AddSubgroup.index_pi]
  norm_num [Fin.prod_univ_succ, Submodule.span_singleton_toAddSubgroup_eq_zmultiples,
    Int.index_zmultiples]

private theorem rankB : finrank ℤ bTarget = 5 := by
  have hf : Finite ((Vec 5) ⧸ bTarget) := Nat.finite_of_card_ne_zero
    (show bTarget.toAddSubgroup.index ≠ 0 by rw [indexB]; decide)
  simpa using bTarget.finiteQuotient_iff.mp hf

private theorem tu_le (F : PowerSeries ℤ) (N : ℕ) {n : ℕ} (hn : 3 ≤ n) :
    TU F N (n-1) ≤ TU F N n := Submodule.map_mono (u_le hn)

private def mon (N k : ℕ) : Vec N := fun i => if i.val=k then 1 else 0

private theorem shift_mon (N k : ℕ) : shift N (mon N k) = mon N (k+1) := by
  funext i
  rw [shift_apply]
  simp only [mon]
  split_ifs <;> simp_all
  all_goals omega

private theorem shift_mem (F : PowerSeries ℤ) (N : ℕ) {n : ℕ} (hn : 3 ≤ n)
    {x : Vec N} (hx : x ∈ TU F N (n-1)) : shift N x ∈ TU F N n := by
  obtain ⟨q, hq, rfl⟩ := hx
  refine ⟨fun j => X*q j, memU.mpr fun j => ?_, jet_X ..⟩
  rw [width_step hn j, memLT (by omega) _]
  have hh := (memLT (width_pos (by omega) j) _).mp (memU.mp hq j)
  have hmul := natDegree_mul_le (p := (X : ℤ[X])) (q := q j)
  rw [natDegree_X] at hmul
  omega

private theorem mon_zero_mem (F : PowerSeries ℤ) (N m : ℕ) (hm : 0 < m) :
    mon N 0 ∈ TU F N m := by
  let q : Tup := fun j => if j=0 then 1 else 0
  refine ⟨q, memU.mpr (fun j => ?_), ?_⟩
  · by_cases hj : j=0
    · simpa [q, width, hj, memLT hm] using hm
    · simp [q, hj]
  · funext i
    simp [jet_apply, q, apply_ite, ite_mul, mon, PowerSeries.coeff_one]

private theorem rank_stable (F : PowerSeries ℤ) {N n : ℕ} (hn : 3 ≤ n)
    (heq : finrank ℤ (TU F N (n-1)) = finrank ℤ (TU F N n)) :
    finrank ℤ (TU F N (n-1)) = N := by
  let S := TU F N (n-1)
  let T := TU F N n
  let S' := S.submoduleOf T
  have hr : finrank ℤ S' = finrank ℤ T := (Submodule.submoduleOfEquivOfLe (tu_le F N hn)).finrank_eq.trans heq
  let : Finite (T ⧸ S') := S'.finiteQuotientOfFreeOfRankEq hr
  let c : ℕ := Nat.card (T ⧸ S')
  have hc : (c : ℤ) ≠ 0 := by exact_mod_cast (Nat.card_pos (α := T ⧸ S')).ne'
  have mul_in {x : Vec N} (hx : x ∈ T) : (c : ℤ) • x ∈ S := by
    have h := S'.toAddSubgroup.nsmul_index_mem (⟨x, hx⟩ : T)
    change c • x ∈ S at h
    simpa using h
  have key (k : ℕ) : (c : ℤ)^k • mon N k ∈ S := by
    induction k with
    | zero => simpa using mon_zero_mem F N (n-1) (by omega)
    | succ k ih =>
      have ht := shift_mem F N hn ih
      rw [map_smul, shift_mon] at ht
      rw [pow_succ', mul_smul]
      exact mul_in ht
  let f := Fintype.linearCombination ℤ (fun i : Fin N =>
    (⟨(c : ℤ)^(i : ℕ) • mon N i, key i⟩ : S))
  have val (v : Vec N) (j : Fin N) : (f v : Vec N) j = v j * (c : ℤ)^(j : ℕ) := by
    simp [f, Fintype.linearCombination_apply, Finset.sum_apply,
      mon, ← Fin.ext_iff, mul_ite]
  have hi : Function.Injective f := by
    intro x y h
    funext j
    have h' := congrArg (fun z : S => (z : Vec N) j) h
    change (f x : Vec N) j = (f y : Vec N) j at h'
    rw [val, val] at h'
    exact mul_right_cancel₀ (pow_ne_zero _ hc) h'
  apply le_antisymm
  · simpa using S.finrank_le
  · simpa using LinearMap.finrank_le_finrank_of_injective hi

private theorem rank_result (F : PowerSeries ℤ) (N : ℕ) {n : ℕ} (hn : 3 ≤ n)
    (hi : nativeIso F N n) : nativeRank F N n := by
  obtain ⟨e⟩ := hi
  have he := e.toIntLinearEquiv.finrank_eq
  have hA := ((EK F N n).submoduleOf bTarget).finrank_quotient_add_finrank
  have hB := ((D F N n).submoduleOf (TU F N n)).finrank_quotient_add_finrank
  rw [(Submodule.submoduleOfEquivOfLe (ek_le F N hn)).finrank_eq, rankB] at hA
  rw [(Submodule.submoduleOfEquivOfLe (d_le F N hn)).finrank_eq,
    ← (Submodule.equivMapOfInjective (mulJet N) (injJet N) (TU F N (n-1))).finrank_eq] at hB
  rw [← he] at hB
  have hr : finrank ℤ (EK F N n) + finrank ℤ (TU F N n) =
      5 + finrank ℤ (TU F N (n-1)) := by omega
  refine ⟨by omega, ⟨fun h => rank_stable F hn (by omega), fun h => ?_⟩⟩
  have hl := Submodule.finrank_mono (tu_le F N hn)
  have hu : finrank ℤ (TU F N n) ≤ N := by simpa using (TU F N n).finrank_le
  omega

private theorem range_index {N : ℕ} (f : Vec N →ₗ[ℤ] Vec N) (hf : Function.Injective f) :
    f.range.toAddSubgroup.index = f.det.natAbs := by
  let e := LinearEquiv.ofInjective f hf
  exact (Submodule.natAbs_det_equiv f.range e).symm

private theorem det_result (F : PowerSeries ℤ) (N : ℕ) {n : ℕ} (hn : 3 ≤ n)
    (hi : nativeIso F N n) : nativeDet F N n := by
  intro hr
  let S := TU F N (n-1)
  let T := TU F N n
  have hl := Submodule.finrank_mono (tu_le F N hn)
  have hu : finrank ℤ (TU F N n) ≤ N := by simpa using T.finrank_le
  have hrt : finrank ℤ T = finrank ℤ (Vec N) := by
    simp only [Module.finrank_fin_fun]; change finrank ℤ (TU F N n) = N; omega
  let : Finite (Vec N ⧸ T) := T.finiteQuotientOfFreeOfRankEq hrt
  have hpos : bIdx F N n ≠ 0 := (Nat.card_pos (α := Vec N ⧸ T)).ne'
  obtain ⟨e⟩ := hi
  have hrel : (EK F N n).toAddSubgroup.relIndex bTarget.toAddSubgroup =
      (D F N n).toAddSubgroup.relIndex T.toAddSubgroup := Nat.card_congr e.toEquiv
  have h1 := AddSubgroup.relIndex_mul_index (show (EK F N n).toAddSubgroup ≤ bTarget.toAddSubgroup from ek_le F N hn)
  have h2 := AddSubgroup.relIndex_mul_index (show (D F N n).toAddSubgroup ≤ T.toAddSubgroup from d_le F N hn)
  have h3 := S.toAddSubgroup.index_map_of_injective (f := (mulJet N).toAddMonoidHom) (injJet N)
  change (D F N n).toAddSubgroup.index = bIdx F N (n-1) * (mulJet N).range.toAddSubgroup.index at h3
  rw [range_index _ (injJet N), detJet, Int.natAbs_pow] at h3
  rw [h3] at h2
  change _ * bIdx F N n = bIdx F N (n-1) * 2^N at h2
  rw [indexB, hrel] at h1
  apply (eq_div_iff (by exact_mod_cast hpos)).mpr
  rw [← h1, Nat.cast_mul]
  have h2q := congrArg (fun u : ℕ => (u : ℚ)) h2
  push_cast at h2q ⊢
  linear_combination 81 * h2q

private theorem general (F : PowerSeries ℤ) (n N : ℕ) (hn : 3 ≤ n) :
    nativeIso F N n ∧ nativeRank F N n ∧ nativeDet F N n ∧ nativeKernel F N n :=
  let hi := iso_result F N hn
  ⟨hi, rank_result F N hn hi, det_result F N hn hi, kernel_result F N hn⟩

private abbrev src := orbitSeries 109630790

private def stateData (i : ℕ) : ℕ × ℕ :=
  (#[(109630790, 0),
    (82223093, 1),
    (123334640, 1),
    (11562623, 5),
    (17343935, 5),
    (26015903, 5),
    (39023855, 5),
    (58535783, 5),
    (87803675, 5),
    (131705513, 5),
    (197558270, 5),
    (148168703, 6),
    (222253055, 6),
    (333379583, 6)] : Array (ℕ × ℕ)).getD i (0,0)

private def coeffData (j k : ℕ) : ℤ :=
  ((#[#[1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    #[1, 0, 30, 0, 0, 0, 0, 0, 0, 0, 32, 0, 0, 0],
    #[1, 0, 60, 0, 900, 0, 0, 0, 0, 0, 64, 0, 1920, 0],
    #[1, 0, 90, 0, 2700, 0, 27000, 0, 0, 0, 96, 0, 5760, 0],
    #[1, 0, 120, 0, 5400, 0, 108000, 0, 810000, 0, 128, 0, 11520, 0]] : Array (Array ℤ)).getD j #[]).getD k 0

private theorem states14 (i : ℕ) (hi : i < 14) : orbitState 109630790 i = stateData i := by
  have h : ∀ k : Fin 13, stateData (k.val+1) =
      ((3 * ((stateData k).1 / 2 ^ padicValNat 2 (stateData k).1) + 1) / 2,
        (stateData k).2 + padicValNat 2 (stateData k).1) := by decide +kernel
  induction i with
  | zero => rfl
  | succ i ih =>
    rw [orbitState, ih (by omega)]
    exact (h ⟨i, by omega⟩).symm

private theorem coeff_src (k : ℕ) (hk : k < 14) : PowerSeries.coeff k src = coeffData 1 k := by
  unfold src orbitSeries
  rw [PowerSeries.coeff_mk, states14 k hk]
  have h : ∀ i : Fin 14,
      (2 : ℤ)^(stateData i).2 * (2 ^ padicValNat 2 (stateData i).1 - 1) = coeffData 1 i := by
    decide +kernel
  exact h ⟨k,hk⟩

private theorem pow_coeff (j k : ℕ) (hj : j < 5) (hk : k < 14) :
    PowerSeries.coeff k (src^j) = coeffData j k := by
  induction j generalizing k with
  | zero =>
    rw [pow_zero, PowerSeries.coeff_one]
    have h : ∀ i : Fin 14, (if i.val=0 then (1 : ℤ) else 0) = coeffData 0 i := by decide +kernel
    exact h ⟨k,hk⟩
  | succ j ih =>
    rw [pow_succ, PowerSeries.coeff_mul, Finset.Nat.sum_antidiagonal_eq_sum_range_succ
      (fun a b => PowerSeries.coeff a (src^j) * PowerSeries.coeff b src)]
    have h : ∀ r : Fin 4, ∀ i : Fin 14,
      ∑ t ∈ Finset.range (i.val+1), coeffData r t * coeffData 1 (i.val-t) = coeffData (r.val+1) i := by
      decide +kernel
    refine (Finset.sum_congr rfl fun t ht => ?_).trans (h ⟨j, by omega⟩ ⟨k,hk⟩)
    rw [ih t (by omega) (by have := Finset.mem_range.mp ht; omega), coeff_src _ (by omega)]

private def flat : Fin 5 × Fin 8 ≃ Fin 40 := finProdFinEquiv
private def termPoly (j : Fin 5) (k : Fin 8) : ℤ[X] :=
  if k.val < width 8 j then X^k.val else 0
private def basisTuple (l : Fin 40) : Tup :=
  Pi.single (flat.symm l).1 (termPoly (flat.symm l).1 (flat.symm l).2)
private def buildTuple : Vec 40 →ₗ[ℤ] Tup := Fintype.linearCombination ℤ basisTuple

private theorem build_apply (x : Vec 40) (j : Fin 5) :
    buildTuple x j = ∑ k : Fin 8, x (flat (j,k)) • termPoly j k := by
  rw [buildTuple, Fintype.linearCombination_apply, ← flat.sum_comp]
  simp [Fintype.sum_prod_type, Finset.sum_apply, basisTuple, Pi.single_apply,
    Finset.sum_ite_irrel]

private theorem build_mem (x : Vec 40) : buildTuple x ∈ U 8 := by
  apply memU.mpr
  intro j
  rw [build_apply]
  refine Submodule.sum_mem _ fun k _ => Submodule.smul_mem _ _ ?_
  unfold termPoly
  split_ifs with h
  · exact mem_degreeLT.mpr ((degree_X_pow_le _).trans_lt (WithBot.coe_lt_coe.mpr h))
  · exact Submodule.zero_mem _

private theorem build_onto {q : Tup} (hq : q ∈ U 8) : ∃ x : Vec 40, buildTuple x = q := by
  refine ⟨fun l => (q (flat.symm l).1).coeff (flat.symm l).2, funext fun j => ?_⟩
  rw [build_apply]
  simp only [Equiv.symm_apply_apply]
  have hj := memU.mp hq j
  let p : degreeLT ℤ 8 := ⟨q j, degreeLT_mono (width_le 8 j) hj⟩
  have h := congrArg (fun u : degreeLT ℤ 8 => (u : ℤ[X])) ((degreeLT.basis ℤ 8).sum_repr p)
  simp only [Submodule.coe_sum, Submodule.coe_smul, degreeLT.basis_repr, degreeLT.basis_val] at h
  refine (Finset.sum_congr rfl fun k _ => ?_).trans h
  unfold termPoly
  split_ifs with hk
  · rfl
  · have hz : (q j).coeff k = 0 := coeff_eq_zero_of_degree_lt ((mem_degreeLT.mp hj).trans_le
        (WithBot.coe_le_coe.mpr (Nat.le_of_not_gt hk)))
    change (q j).coeff k • 0 = (q j).coeff k • X^(k:ℕ)
    rw [hz, zero_smul, zero_smul]

private def jetMat : Matrix (Fin 14) (Fin 40) ℤ := fun i l =>
  let (j,k) := flat.symm l
  if k.val < width 8 j then
    if k.val ≤ i.val then coeffData j (i.val-k.val) else 0
  else 0

private def evalMat : Matrix (Fin 5) (Fin 40) ℤ := fun i l =>
  let (j,k) := flat.symm l
  if i=j ∧ k.val < width 8 j then 2^k.val * 3^(7-k.val) else 0

private theorem jet_single (F : PowerSeries ℤ) (N : ℕ) (j : Fin 5) (p : ℤ[X]) (i : Fin N) :
    jet F N (Pi.single j p) i = PowerSeries.coeff i ((p : PowerSeries ℤ)*F^(j:ℕ)) := by
  rw [jet_apply, Finset.sum_eq_single j]
  · simp
  · intro b _ hb
    simp [Pi.single_eq_of_ne hb]
  · simp

private theorem jet_matrix : LinearMap.toMatrix' (jet src 14 ∘ₗ buildTuple) = jetMat := by
  ext i l
  obtain ⟨⟨j,k⟩,rfl⟩ := flat.surjective l
  simp only [LinearMap.toMatrix'_apply, LinearMap.comp_apply, buildTuple,
    Fintype.linearCombination_apply_single, one_smul, basisTuple, Equiv.symm_apply_apply,
    jet_single, jetMat]
  unfold termPoly
  split_ifs with hk hki
  · rw [Polynomial.coe_pow, Polynomial.coe_X, PowerSeries.coeff_X_pow_mul', ite_eq_left hki]
    exact pow_coeff j _ j.isLt (by have := i.isLt; omega)
  · simp [PowerSeries.coeff_X_pow_mul', hki]
  · simp

private theorem eval_matrix : LinearMap.toMatrix' (evalMap 8 ∘ₗ buildTuple) = evalMat := by
  ext i l
  obtain ⟨⟨j,k⟩,rfl⟩ := flat.surjective l
  simp only [LinearMap.toMatrix'_apply, LinearMap.comp_apply, buildTuple,
    Fintype.linearCombination_apply_single, one_smul, basisTuple, Equiv.symm_apply_apply,
    ev_apply, evalMat]
  by_cases hij : i = j
  · subst i
    by_cases hk : k.val < width 8 j
    · simp [ev, termPoly, hk, coeff_X_pow, mul_ite, k.isLt]
    · simp [ev, termPoly, hk]
  · simp [ev, hij]

private theorem jet_build (x : Vec 40) : jet src 14 (buildTuple x) = jetMat *ᵥ x := by
  rw [← jet_matrix, LinearMap.toMatrix'_mulVec, LinearMap.comp_apply]

private theorem eval_build (x : Vec 40) : evalMap 8 (buildTuple x) = evalMat *ᵥ x := by
  rw [← eval_matrix, LinearMap.toMatrix'_mulVec, LinearMap.comp_apply]

private def tabulate {m n : ℕ} (rows : Array (Array ℤ)) : Matrix (Fin m) (Fin n) ℤ :=
  fun i j => (rows.getD i.val #[]).getD j.val 0

-- An upper triangular column basis for the image, and polynomial preimages
-- for its five columns. The 40 rows use eight coefficient slots per polynomial.
private def imageBasis : Matrix (Fin 5) (Fin 5) ℤ := tabulate #[
  #[19660800, 12287871, 14471874, 15191877, 662151],
  #[0, 9, 3, 0, 6],
  #[0, 0, 3, 0, 0],
  #[0, 0, 0, 3, 0],
  #[0, 0, 0, 0, 3]]

private def preimages : Matrix (Fin 40) (Fin 5) ℤ := tabulate #[
  #[644, 1197, -296, 227, 157],
  #[48, -1314, 569, 1052, 16],
  #[19263, 35991, -8384, 6251, 4504],
  #[1414, -39338, 17375, 31133, 351],
  #[-1763, 2469, 15116, -17008, -6241],
  #[-817, 2484, 9305, -12975, -3910],
  #[-1659, 1143, 7120, -7219, -1740],
  #[-1110, 720, 4710, -4830, -1200],
  #[-138, -333, -179, 58, -336],
  #[-139, 246, -452, -789, -17],
  #[14693, 25659, -14155, 8545, -4930],
  #[-3061, -32217, 3580, 7882, 266],
  #[-16550, -5529, 17780, -16930, 7231],
  #[-10673, -2870, 11101, -12873, 5050],
  #[-8178, -2496, 8392, -7128, 4172],
  #[0, 0, 0, 0, 0],
  #[170, -142, 45, 310, -322],
  #[69, 377, -310, -619, -3],
  #[19928, 21474, -12716, 17945, -14589],
  #[-895, -20852, -5672, -10609, 177],
  #[-27013, -11044, 23313, -14007, 20424],
  #[-17760, -6522, 14778, -10944, 13920],
  #[-12906, -4950, 10738, -5940, 10116],
  #[0, 0, 0, 0, 0],
  #[198, -130, 56, 323, -326],
  #[87, 389, -300, -603, -7],
  #[25838, 17571, -11022, 27606, -24328],
  #[1717, -9183, -14641, -28650, -36],
  #[-38459, -16719, 29250, -12047, 34874],
  #[-24750, -10188, 19268, -7304, 22740],
  #[-15858, -6534, 12138, -4100, 14472],
  #[0, 0, 0, 0, 0],
  #[-874, -592, 374, -918, 827],
  #[-65, 302, 493, 959, 11],
  #[1278, 555, -973, 403, -1157],
  #[825, 340, -642, 244, -758],
  #[535, 223, -409, 142, -488],
  #[0, -4, -2, -4, 0],
  #[-9, -3, 12, -3, 10],
  #[0, 0, 0, 0, 0]]

-- These two matrices express every evaluation in the basis when its jet vanishes.
private def imageCoords : Matrix (Fin 5) (Fin 40) ℤ := tabulate #[
  #[0, 0, 0, 0, 0, 0, 0, 0, -155, -102, -68, -46, -30, -20, -14, 0, -421, -318, -172, -116, -96, -51, -123, 0, -663, -558, -852, -180, -2808, -708, -737, 0, -17918, -480, -81380, -18946, -23268, -27809, -2193, 0],
  #[0, 0, 0, 0, 0, 0, 0, 0, 243, 162, 108, 72, 48, 32, 21, 0, -243, -162, -108, -72, -58, -32, -22, 0, 0, 0, -300, 0, -30, 0, -1, 0, -9486, -324, -1416, -144, -156, -64, -44, 0],
  #[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 729, 486, 324, 216, 144, 96, 64, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  #[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 729, 486, 324, 216, 144, 96, 64, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  #[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 729, 486, 324, 216, 144, 96, 64, 0]]

private def jetCorrection : Matrix (Fin 5) (Fin 14) ℤ := tabulate #[
  #[7873200, 5248800, 3499200, 2332800, 1555200, 1036800, 691200, 460800, 2064686040, 26419200, 6912000000, 1658880000, 1105920000, 2211840000],
  #[0, 0, 0, 0, 0, 0, 0, 0, 360, 0, 0, 0, 0, 0],
  #[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  #[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  #[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]]

set_option maxRecDepth 8192 in
private theorem cert_lifts : jetMat * preimages = 0 ∧ evalMat * preimages = imageBasis := by
  constructor
  · exact Matrix.ext (by decide +kernel : ∀ i j, (jetMat * preimages) i j = 0)
  · ext i j
    fin_cases i <;> fin_cases j <;> decide +kernel

set_option maxRecDepth 8192 in
private theorem cert_coords :
    (3600 : ℤ) • evalMat = (3600 : ℤ) • (imageBasis * imageCoords) + jetCorrection * jetMat := by
  exact Matrix.ext (by decide +kernel : ∀ i j, (3600 : ℤ) * evalMat i j =
    3600 * (imageBasis * imageCoords) i j + (jetCorrection * jetMat) i j)

private theorem actual_image : EK src 14 8 = imageBasis.toLin'.range := by
  ext v
  constructor
  · rintro ⟨q, ⟨hq, hj⟩, rfl⟩
    obtain ⟨x, rfl⟩ := build_onto hq
    have hz : jetMat *ᵥ x = 0 := (jet_build x).symm.trans (LinearMap.mem_ker.mp hj)
    refine ⟨imageCoords *ᵥ x, ?_⟩
    rw [Matrix.toLin'_apply, eval_build]
    have h := congrArg (fun A : Matrix (Fin 5) (Fin 40) ℤ => A *ᵥ x) cert_coords
    simp only [Matrix.smul_mulVec, Matrix.add_mulVec, ← Matrix.mulVec_mulVec, hz,
      Matrix.mulVec_zero, add_zero] at h
    funext i
    have hh := congrFun h i
    change (3600 : ℤ) * _ = 3600 * _ at hh
    omega
  · rintro ⟨x, rfl⟩
    refine ⟨buildTuple (preimages *ᵥ x), ⟨build_mem _, LinearMap.mem_ker.mpr ?_⟩, ?_⟩
    · rw [jet_build, Matrix.mulVec_mulVec, cert_lifts.1, Matrix.zero_mulVec]
    · rw [eval_build, Matrix.mulVec_mulVec, cert_lifts.2, Matrix.toLin'_apply]

private theorem det_basis : imageBasis.det = 4777574400 := by
  rw [Matrix.det_of_isUpperTriangular]
  · decide +kernel
  · intro i j hji
    change j < i at hji
    revert hji
    fin_cases i <;> fin_cases j <;> decide +kernel

private theorem actual_index : (EK src 14 8).toAddSubgroup.index = 4777574400 := by
  have hi := Matrix.mulVec_injective_of_det_ne_zero (M := imageBasis) (by rw [det_basis]; decide)
  rw [actual_image, range_index _ hi, LinearMap.det_toLin', det_basis]
  rfl

private def weights : Vec 5 := fun j => (-109630791)^(j:ℕ)
private abbrev J := valueForm 109630791
private abbrev Mval := valueLattice 109630791 786432

private theorem value_eq (v : Vec 5) : J v = weights ⬝ᵥ v := by
  simp [J, valueForm, weights, dotProduct, LinearMap.sum_apply]

private theorem value_divides {v : Vec 5} (hv : v ∈ EK src 14 8) : (786432 : ℤ) ∣ J v := by
  rw [actual_image] at hv
  obtain ⟨x, rfl⟩ := hv
  rw [value_eq, Matrix.toLin'_apply, Matrix.dotProduct_mulVec]
  have h : ∀ i : Fin 5, (786432 : ℤ) ∣ (weights ᵥ* imageBasis) i := by decide +kernel
  exact Finset.dvd_sum fun i _ => dvd_mul_of_dvd_left (h i) _

private theorem value_image : Submodule.map J (EK src 14 8) = Submodule.span ℤ {786432} := by
  apply le_antisymm
  · rintro _ ⟨v, hv, rfl⟩
    exact Ideal.mem_span_singleton.mpr (value_divides hv)
  · apply (Submodule.span_singleton_le_iff_mem ..).mpr
    let x : Vec 5 := ![-446, -9, 0, 0, 0]
    refine ⟨imageBasis *ᵥ x, ?_, ?_⟩
    · rw [actual_image]
      exact ⟨x, rfl⟩
    · rw [value_eq]
      decide +kernel

private theorem index_value : Mval.toAddSubgroup.index = 786432*81 := by
  let f := J.domRestrict bTarget
  have hf : Function.Surjective f := by
    intro a
    have hb : Pi.single (0 : Fin 5) a ∈ bTarget := by
      apply (memB _).mpr
      intro j hj
      simp [Pi.single_eq_of_ne hj]
    refine ⟨⟨Pi.single 0 a,hb⟩, ?_⟩
    change J (Pi.single 0 a) = a
    simp [value_eq, dotProduct, Pi.single_apply, mul_ite, weights]
  let I : Submodule ℤ ℤ := Submodule.span ℤ {(786432 : ℤ)}
  have he : Mval.toAddSubgroup.addSubgroupOf bTarget.toAddSubgroup =
      I.toAddSubgroup.comap f.toAddMonoidHom := by
    ext x
    change (x.val ∈ bTarget ∧ J x.val ∈ I) ↔ J x.val ∈ I
    exact and_iff_right x.property
  have hrel : Mval.toAddSubgroup.relIndex bTarget.toAddSubgroup = 786432 := by
    rw [AddSubgroup.relIndex, he, AddSubgroup.index_comap_of_surjective _ hf]
    simp [I, Submodule.span_singleton_toAddSubgroup_eq_zmultiples, Int.index_zmultiples]
  have h := AddSubgroup.relIndex_mul_index (show Mval.toAddSubgroup ≤ bTarget.toAddSubgroup
    from fun _ hx => hx.1)
  rw [hrel, indexB] at h
  exact h.symm

private theorem example_result : literalExample := by
  have hle : EK src 14 8 ≤ Mval := fun _ hv =>
    ⟨ek_le src 14 (by decide : 3 ≤ 8) hv, Ideal.mem_span_singleton.mpr (value_divides hv)⟩
  have hr := AddSubgroup.relIndex_mul_index (show (EK src 14 8).toAddSubgroup ≤ Mval.toAddSubgroup from hle)
  rw [index_value, actual_index] at hr
  have cancel (r : ℕ) (h : r*(786432*81)=4777574400) : r=75 := by omega
  have h75 : (EK src 14 8).toAddSubgroup.relIndex Mval.toAddSubgroup = 75 := cancel _ hr
  refine ⟨hle, h75, value_image, fun h => ?_⟩
  rw [h, AddSubgroup.relIndex_self] at h75
  exact (by decide : (1 : ℕ) ≠ 75) h75

/-- Claim L12290. -/
theorem claim : statement :=
  ⟨fun F n N hn _ => general F n N hn, example_result⟩

end Collatz.L12290
