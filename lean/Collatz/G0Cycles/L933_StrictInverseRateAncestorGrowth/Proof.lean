/-
Collatz/G0Cycles/L933_StrictInverseRateAncestorGrowth/Proof.lean -- proof
of claim L933.

Wiki claim: wiki/theory/g0_cycles/L933_strict_inverse_rate_ancestor_growth
(see Statement.lean for the statement transcription; the card's
_proof.md page carries the prose proof this module renders).

Proof route:

* Inverse branches: at an odd root the admissible exponents are exactly
  the children, `R_a(n) = y` iff `3y + 1 = 2^a n` (`adm_iff`,
  `child_odd`), and `3y + 1 = 2^a s` with `s` odd pins `U(y) = s` and
  `a = v_2(3y + 1)` (`syracuse_of_eq`, `padicValNat_of_eq`).
* (a) The telescoping step `3/2^a = (s/y)(1 + 1/(3y))^(-1)`
  (`weight_eq`, `G_succ`) and an induction on `m` that swaps the
  `[0, ∞]` sums over exponents and endpoints (`iter_eq`) give the path
  identity (`pathIdentity_eq`). Along a path ending at a nonperiodic
  root the values are distinct (`periodic_of_eq`, `iterate_injOn`), so
  the reciprocal sum is at most the odd harmonic sum
  (`sum_inv_odd_le`), which is at most `1 + ln(2m+1)/2`
  (`odd_harmonic`, `harmonic_le`); `ln(1 + x) <= x` then bounds the
  product (`prod_le_of_distinct`, `pathProd_ge`, `pathProd_le_one`).
* (b) One summand of (1) against the rate, solved for `z` through the
  `u`-th power (`rateToGrowth_holds`); `ofReal_le_omega_iff` reads a
  lower bound on `omega_n(m)` as a bound on every ancestor.
* (c) Each summand is at most `n^u z^(-u)`; the ancestors inject into
  the odd integers from the least one by `z -> (z - omega)/2`, and the Bernoulli-type
  step `(x+2)^(1-u) + 2(u-1)(x+2)^(-u) <= x^(1-u)` (`bernoulli_step`)
  telescopes the odd tail sum (`tail_sum_le`, `growthToRate_holds`).
* (d) A rate above `u/600000` at a periodic root outside `F` is
  impossible: every cycle member is at least `200001` by the finite
  entry (`cycle_large`), so the path identity at the root's own
  repetitions gives `T_u^(jp) 1(n) >= e^(-ujp/600003)`
  (`not_periodic_of_rate`). Then (b) with the polynomial margin
  `exp_poly_lower` gives (ii) (`ancestor_of_rate`), and (c) at
  `u = eta_0/(eta_0 - 1/600000) + 1` gives (i) (`rate_of_ancestor`).
* (e) `1/2 < p_* < 1` and `sigma_* > 1`; `2^(-sigma_*) = 1 - p_*`
  gives `P = Lambda_* T_(sigma_*)` (`geo_weight`, `Pgeo_eq`,
  `Pgeo_iter`), and identity (4) is `beta_sub_alpha`; the two
  directions are `geometric_forward` (through (d)) and
  `geometric_converse` (through (c)).
* (f) The finite entry is kernel evaluation: a fuelled Syracuse step
  equal to `syracuse` (`halveLoop_eq`, `stepFast_eq`), a descent check
  on each odd start in ten chunks (`chunk0`-`chunk9`, `descent_all`),
  and strong induction (`finiteEntry_holds`). Shortcut blocks
  `T^j(y) = 2^(a-j) U(y)` (`T_block`, `T_syracuse`) transfer cycles
  between `T` and `U` (`T_reach_U`, `exists_odd_of_T_periodic`,
  `U_reach_of_T`); L526 makes each root outside `F` nonperiodic, so
  each odd integer is an ancestor at most once (`unbounded_of_L526`),
  and conversely a nontrivial `T`-cycle yields a periodic odd root
  outside `F` whose least ancestor stays at most itself
  (`L526_of_unbounded`); (ii) forces unbounded growth
  (`unbounded_of_ancestor`).
-/
import Collatz.G0Cycles.L933_StrictInverseRateAncestorGrowth.Statement

namespace Collatz.L933

open scoped ENNReal

/-! Syracuse basics -/

theorem oddPart_odd {k : ℕ} (hk : k ≠ 0) : Odd (oddPart k) := by
  have h := two_pow_padicValNat_mul_oddPart k
  rw [Nat.odd_iff]
  by_contra h2
  obtain ⟨j, hj⟩ : 2 ∣ oddPart k := Nat.dvd_of_mod_eq_zero (by omega)
  have hd : 2 ^ (padicValNat 2 k + 1) ∣ k := ⟨j, by rw [pow_succ, mul_assoc, ← hj, h]⟩
  exact pow_succ_padicValNat_not_dvd hk hd

theorem syracuse_odd (n : ℕ) : Odd (syracuse n) :=
  oddPart_odd (by omega)

theorem iterate_odd {z : ℕ} (hz : Odd z) : ∀ i : ℕ, Odd (syracuse^[i] z)
  | 0 => hz
  | i + 1 => by rw [Function.iterate_succ_apply']; exact syracuse_odd _

theorem three_mul_add_one_eq (y : ℕ) :
    3 * y + 1 = 2 ^ padicValNat 2 (3 * y + 1) * syracuse y :=
  (two_pow_padicValNat_mul_oddPart _).symm

theorem padicValNat_of_eq {y a s : ℕ} (hs : Odd s) (h : 3 * y + 1 = 2 ^ a * s) :
    padicValNat 2 (3 * y + 1) = a := by
  have hs0 : s ≠ 0 := by rcases hs with ⟨j, hj⟩; omega
  have hnd : ¬ 2 ∣ s := by have := Nat.odd_iff.mp hs; omega
  rw [h, padicValNat.mul (pow_ne_zero _ (by norm_num)) hs0, padicValNat.prime_pow,
    padicValNat.eq_zero_of_not_dvd hnd, add_zero]

theorem syracuse_of_eq {y a s : ℕ} (hs : Odd s) (h : 3 * y + 1 = 2 ^ a * s) :
    syracuse y = s := by
  unfold syracuse
  rw [h]
  exact oddPart_two_pow_mul hs

theorem syracuse_one : syracuse 1 = 1 :=
  syracuse_of_eq (a := 2) odd_one (by norm_num)

theorem syracuse_iterate_one (k : ℕ) : syracuse^[k] 1 = 1 :=
  Function.iterate_fixed syracuse_one k

/-- The admissible exponents at an odd root are exactly the inverse
branches: `R_a(n) = y` iff `3y + 1 = 2^a n`. -/
theorem adm_iff {n y a : ℕ} (hn : Odd n) (hy : Odd y) :
    (1 ≤ a ∧ 3 ∣ 2 ^ a * n - 1 ∧ (2 ^ a * n - 1) / 3 = y) ↔ 3 * y + 1 = 2 ^ a * n := by
  have hpos : 0 < 2 ^ a * n := Nat.mul_pos (Nat.two_pow_pos a) hn.pos
  constructor
  · rintro ⟨_, h3, hq⟩
    generalize 2 ^ a * n = P at *
    omega
  · intro h
    refine ⟨?_, ?_, ?_⟩
    · rcases Nat.eq_zero_or_pos a with rfl | ha
      · obtain ⟨j, hj⟩ := hn
        obtain ⟨k, hk⟩ := hy
        simp at h
        omega
      · exact ha
    · generalize 2 ^ a * n = P at *
      omega
    · generalize 2 ^ a * n = P at *
      omega

theorem child_odd {n a : ℕ} (hn : Odd n) (ha : 1 ≤ a) (h3 : 3 ∣ 2 ^ a * n - 1) :
    Odd ((2 ^ a * n - 1) / 3) := by
  have hpos : 0 < 2 ^ (a - 1) * n := Nat.mul_pos (Nat.two_pow_pos _) hn.pos
  have he : 2 ^ a * n = 2 * (2 ^ (a - 1) * n) := by
    rw [← mul_assoc, ← pow_succ']
    congr 2
    omega
  rw [he] at h3 ⊢
  rw [Nat.odd_iff]
  generalize 2 ^ (a - 1) * n = Q at *
  omega

/-! (a) The path identity -/

/-- The path weight `(U^m(z)/z)^u prod_{i<m} (1 + 1/(3 U^i(z)))^(-u)`. -/
noncomputable def G (u : ℝ) (m z : ℕ) : ℝ :=
  ((syracuse^[m] z : ℝ) / z) ^ u * pathProd u m z

theorem pathProd_nonneg (u : ℝ) (m z : ℕ) : 0 ≤ pathProd u m z :=
  Finset.prod_nonneg fun _ _ => Real.rpow_nonneg (by positivity) _

theorem pathProd_pos (u : ℝ) (m z : ℕ) : 0 < pathProd u m z :=
  Finset.prod_pos fun _ _ => Real.rpow_pos_of_pos (by positivity) _

theorem G_nonneg (u : ℝ) (m z : ℕ) : 0 ≤ G u m z :=
  mul_nonneg (Real.rpow_nonneg (by positivity) _) (pathProd_nonneg u m z)

/-- The telescoping step: `3/2^a = (s/y) (1 + 1/(3y))^(-1)` when
`3y + 1 = 2^a s`. -/
theorem weight_eq (u : ℝ) {y a s : ℕ} (hy : 0 < y) (hs : 0 < s)
    (h : 3 * y + 1 = 2 ^ a * s) :
    ((3 : ℝ) / 2 ^ a) ^ u = ((s : ℝ) / y) ^ u * (1 + 1 / (3 * (y : ℝ))) ^ (-u) := by
  have hy' : (0 : ℝ) < y := by exact_mod_cast hy
  have hs' : (0 : ℝ) < s := by exact_mod_cast hs
  have h' : (3 * y + 1 : ℝ) = 2 ^ a * s := by exact_mod_cast h
  have hr : (3 : ℝ) / 2 ^ a = ((s : ℝ) / y) * (1 + 1 / (3 * (y : ℝ)))⁻¹ := by
    have h2 : (0 : ℝ) < 2 ^ a := by positivity
    rw [div_eq_iff h2.ne']
    field_simp
    linear_combination h'
  rw [hr, Real.mul_rpow (by positivity) (by positivity), Real.inv_rpow (by positivity),
    Real.rpow_neg (by positivity)]

theorem G_succ (u : ℝ) {z : ℕ} (hz : Odd z) (m : ℕ) :
    G u (m + 1) z =
      G u m z * ((3 : ℝ) / 2 ^ padicValNat 2 (3 * syracuse^[m] z + 1)) ^ u := by
  have hy : 0 < syracuse^[m] z := (iterate_odd hz m).pos
  have hs : 0 < syracuse (syracuse^[m] z) := (syracuse_odd _).pos
  have hz0 : (0 : ℝ) < z := by exact_mod_cast hz.pos
  have hy' : (0 : ℝ) < syracuse^[m] z := by exact_mod_cast hy
  rw [weight_eq u hy hs (three_mul_add_one_eq _)]
  unfold G pathProd
  rw [Finset.prod_range_succ, Function.iterate_succ_apply']
  have hc : ((syracuse (syracuse^[m] z) : ℝ) / z) ^ u =
      ((syracuse^[m] z : ℝ) / z) ^ u * ((syracuse (syracuse^[m] z) : ℝ) / (syracuse^[m] z)) ^ u := by
    rw [← Real.mul_rpow (by positivity) (by positivity)]
    congr 1
    field_simp
  rw [hc]
  ring

theorem iter_eq (u : ℝ) : ∀ (m n : ℕ), Odd n →
    (Tu u)^[m] (fun _ => 1) n =
      ∑' z : ℕ, if Odd z ∧ syracuse^[m] z = n then ENNReal.ofReal (G u m z) else 0
  | 0, n, hn => by
    rw [tsum_eq_single n]
    · have hn0 : (n : ℝ) ≠ 0 := by exact_mod_cast hn.pos.ne'
      simp [hn, G, pathProd, hn0]
    · intro z hz
      simp [hz]
  | m + 1, n, hn => by
    rw [Function.iterate_succ_apply']
    conv_lhs => rw [Tu]
    calc (∑' a : ℕ, if 1 ≤ a ∧ 3 ∣ 2 ^ a * n - 1 then
            ENNReal.ofReal (((3 : ℝ) / 2 ^ a) ^ u) *
              (Tu u)^[m] (fun _ => 1) ((2 ^ a * n - 1) / 3) else 0)
        = ∑' a : ℕ, ∑' z : ℕ, if 1 ≤ a ∧ 3 ∣ 2 ^ a * n - 1 then
            ENNReal.ofReal (((3 : ℝ) / 2 ^ a) ^ u) *
              (if Odd z ∧ syracuse^[m] z = (2 ^ a * n - 1) / 3 then
                ENNReal.ofReal (G u m z) else 0) else 0 := by
          congr 1
          funext a
          split_ifs with h
          · rw [iter_eq u m _ (child_odd hn h.1 h.2), ENNReal.tsum_mul_left]
          · simp
      _ = ∑' z : ℕ, ∑' a : ℕ, if 1 ≤ a ∧ 3 ∣ 2 ^ a * n - 1 then
            ENNReal.ofReal (((3 : ℝ) / 2 ^ a) ^ u) *
              (if Odd z ∧ syracuse^[m] z = (2 ^ a * n - 1) / 3 then
                ENNReal.ofReal (G u m z) else 0) else 0 := ENNReal.tsum_comm
      _ = _ := by
          congr 1
          funext z
          rw [Function.iterate_succ_apply']
          by_cases hc : Odd z ∧ syracuse (syracuse^[m] z) = n
          · have hy := iterate_odd hc.1 m
            have h3 : 3 * syracuse^[m] z + 1 =
                2 ^ padicValNat 2 (3 * syracuse^[m] z + 1) * n := by
              rw [← hc.2]
              exact three_mul_add_one_eq _
            obtain ⟨ha1, ha3, haq⟩ := (adm_iff hn hy).mpr h3
            rw [ite_eq_left hc, tsum_eq_single (padicValNat 2 (3 * syracuse^[m] z + 1))]
            · rw [ite_eq_left ⟨ha1, ha3⟩, ite_eq_left ⟨hc.1, haq.symm⟩, G_succ u hc.1 m,
                ENNReal.ofReal_mul (G_nonneg u m z), mul_comm]
            · intro a ha
              split_ifs with h1 h2
              · exfalso
                have h4 := (adm_iff hn hy).mp ⟨h1.1, h1.2, h2.2.symm⟩
                exact ha (padicValNat_of_eq hn h4).symm
              · simp
              · rfl
          · rw [ite_eq_right hc]
            refine ENNReal.tsum_eq_zero.mpr fun a => ?_
            split_ifs with h1 h2
            · exfalso
              have h4 := (adm_iff hn (iterate_odd h2.1 m)).mp ⟨h1.1, h1.2, h2.2.symm⟩
              exact hc ⟨h2.1, syracuse_of_eq hn h4⟩
            · simp
            · rfl

theorem pathIdentity_eq (u : ℝ) (n : ℕ) (hn : Odd n) (m : ℕ) :
    (Tu u)^[m] (fun _ => 1) n =
      ∑' z : Pred m n, ENNReal.ofReal (((n : ℝ) / z) ^ u * pathProd u m z) := by
  rw [iter_eq u m n hn,
    tsum_subtype (Pred m n) (fun z => ENNReal.ofReal (((n : ℝ) / z) ^ u * pathProd u m z))]
  congr 1
  funext z
  simp only [Set.indicator, Pred, Set.mem_setOf_eq]
  split_ifs with h
  · rw [G, h.2]
  · rfl


/-! (a) The positivity product along distinct values -/

theorem pathProd_le_one {u : ℝ} (hu : 0 < u) (m z : ℕ) : pathProd u m z ≤ 1 :=
  Finset.prod_le_one₀ (fun _ _ => Real.rpow_nonneg (by positivity) _) fun i _ =>
    Real.rpow_le_one_of_one_le_of_nonpos
      (by
        have : (0 : ℝ) ≤ 1 / (3 * (syracuse^[i] z : ℝ)) := by positivity
        linarith)
      (by linarith)

theorem odd_harmonic (k : ℕ) :
    ∑ j ∈ Finset.range (k + 1), (1 : ℝ) / (2 * j + 1) ≤ 1 + Real.log (2 * k + 1) / 2 := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [Finset.sum_range_succ]
    have hk : (0 : ℝ) < 2 * k + 1 := by positivity
    have hl := Real.one_sub_inv_le_log_of_pos
      (x := (2 * (k : ℝ) + 3) / (2 * k + 1)) (by positivity)
    rw [Real.log_div (by positivity) hk.ne', inv_div] at hl
    have he : 1 - (2 * (k : ℝ) + 1) / (2 * k + 3) = 2 * (1 / (2 * k + 3)) := by
      field_simp
      ring
    rw [he] at hl
    push_cast
    rw [show (2 * ((k : ℝ) + 1) + 1) = 2 * k + 3 by ring]
    linarith

theorem harmonic_le (m : ℕ) :
    ∑ j ∈ Finset.range m, (1 : ℝ) / (2 * j + 1) ≤ 1 + Real.log (2 * m + 1) / 2 := by
  rcases m with _ | k
  · simp
  · have h := odd_harmonic k
    have hl : Real.log (2 * k + 1) ≤ Real.log (2 * ((k + 1 : ℕ) : ℝ) + 1) :=
      Real.log_le_log (by positivity) (by push_cast; linarith)
    linarith

/-- The reciprocals of distinct positive odd integers sum to at most
those of the least ones. -/
theorem sum_inv_odd_le (S : Finset ℕ) (hS : ∀ x ∈ S, Odd x) :
    ∑ x ∈ S, (1 : ℝ) / x ≤ ∑ j ∈ Finset.range S.card, (1 : ℝ) / (2 * j + 1) := by
  induction S using Finset.induction_on_max with
  | empty => simp
  | insert a s ha ih =>
    have has : a ∉ s := fun h => lt_irrefl a (ha a h)
    rw [Finset.sum_insert has, Finset.card_insert_of_notMem has, Finset.sum_range_succ]
    have ih' := ih fun x hx => hS x (Finset.mem_insert_of_mem hx)
    have hao : Odd a := hS a (Finset.mem_insert_self a s)
    have hcard : s.card ≤ a / 2 := by
      have h := Finset.card_le_card_of_injOn (fun x => x / 2) (t := Finset.range (a / 2))
        (fun x hx => by
          have hx0 : x ∈ s := Finset.mem_coe.mp hx
          have h1 := ha x hx0
          obtain ⟨i, hi⟩ := hS x (Finset.mem_insert_of_mem hx0)
          obtain ⟨j, hj⟩ := hao
          simp only [Finset.coe_range, Set.mem_Iio]
          omega)
        (fun x hx y hy hxy => by
          obtain ⟨i, hi⟩ := hS x (Finset.mem_insert_of_mem (Finset.mem_coe.mp hx))
          obtain ⟨j, hj⟩ := hS y (Finset.mem_insert_of_mem (Finset.mem_coe.mp hy))
          simp only at hxy
          omega)
      simpa using h
    have h2 : 2 * s.card + 1 ≤ a := by obtain ⟨j, hj⟩ := hao; omega
    have h3 : (1 : ℝ) / a ≤ 1 / (2 * s.card + 1) :=
      one_div_le_one_div_of_le (by positivity) (by exact_mod_cast h2)
    linarith

theorem periodic_of_eq {z m i j : ℕ} (hij : i < j) (hjm : j ≤ m)
    (h : syracuse^[i] z = syracuse^[j] z) : IsUPeriodic (syracuse^[m] z) := by
  refine ⟨j - i, by omega, ?_⟩
  rw [← Function.iterate_add_apply, show j - i + m = (m - i) + j by omega,
    Function.iterate_add_apply, ← h, ← Function.iterate_add_apply,
    show m - i + i = m by omega]

theorem iterate_injOn {z m : ℕ} (hnp : ¬ IsUPeriodic (syracuse^[m] z)) :
    Set.InjOn (fun i => syracuse^[i] z) (Finset.range m) := by
  intro i hi j hj hij
  simp only [Finset.coe_range, Set.mem_Iio] at hi hj
  by_contra hne
  rcases Nat.lt_or_gt_of_ne hne with h | h
  · exact hnp (periodic_of_eq h hj.le hij)
  · exact hnp (periodic_of_eq h hi.le hij.symm)

theorem prod_le_of_distinct {z m : ℕ} (hz : Odd z) (hnp : ¬ IsUPeriodic (syracuse^[m] z)) :
    ∏ i ∈ Finset.range m, (1 + 1 / (3 * (syracuse^[i] z : ℝ))) ≤
      Real.exp (1 / 3) * (2 * m + 1 : ℝ) ^ (1 / 6 : ℝ) := by
  have hinj := iterate_injOn hnp
  have hcard : ((Finset.range m).image (fun i => syracuse^[i] z)).card = m := by
    rw [Finset.card_image_of_injOn hinj, Finset.card_range]
  have hsum : ∑ i ∈ Finset.range m, (1 : ℝ) / (syracuse^[i] z : ℝ) =
      ∑ x ∈ (Finset.range m).image (fun i => syracuse^[i] z), (1 : ℝ) / x := by
    rw [Finset.sum_image hinj]
  have hodd : ∀ x ∈ (Finset.range m).image (fun i => syracuse^[i] z), Odd x := by
    intro x hx
    obtain ⟨i, _, rfl⟩ := Finset.mem_image.mp hx
    exact iterate_odd hz i
  have hb := sum_inv_odd_le _ hodd
  rw [hcard, ← hsum] at hb
  have hh := harmonic_le m
  calc ∏ i ∈ Finset.range m, (1 + 1 / (3 * (syracuse^[i] z : ℝ)))
      ≤ ∏ i ∈ Finset.range m, Real.exp (1 / (3 * (syracuse^[i] z : ℝ))) :=
        Finset.prod_le_prod₀ (fun _ _ => by positivity) fun i _ => by
          have := Real.add_one_le_exp (1 / (3 * (syracuse^[i] z : ℝ)))
          linarith
    _ = Real.exp ((∑ i ∈ Finset.range m, (1 : ℝ) / (syracuse^[i] z : ℝ)) / 3) := by
        rw [Finset.sum_div, Real.exp_sum]
        refine Finset.prod_congr rfl fun i _ => ?_
        congr 1
        ring
    _ ≤ Real.exp (1 / 3 + Real.log (2 * m + 1) * (1 / 6)) := by
        apply Real.exp_le_exp.mpr
        linarith
    _ = _ := by rw [Real.exp_add, Real.rpow_def_of_pos (by positivity)]

theorem pathProd_ge {u : ℝ} (hu : 0 < u) {z m : ℕ} (hz : Odd z)
    (hnp : ¬ IsUPeriodic (syracuse^[m] z)) :
    Real.exp (-u / 3) * (2 * m + 1 : ℝ) ^ (-u / 6) ≤ pathProd u m z := by
  have hP := prod_le_of_distinct hz hnp
  have hpos : 0 < ∏ i ∈ Finset.range m, (1 + 1 / (3 * (syracuse^[i] z : ℝ))) :=
    Finset.prod_pos fun _ _ => by positivity
  unfold pathProd
  rw [Real.finsetProd_rpow _ _ (fun _ _ => by positivity)]
  calc Real.exp (-u / 3) * (2 * m + 1 : ℝ) ^ (-u / 6)
      = (Real.exp (1 / 3) * (2 * m + 1 : ℝ) ^ (1 / 6 : ℝ)) ^ (-u) := by
        rw [Real.mul_rpow (by positivity) (by positivity), ← Real.exp_mul,
          ← Real.rpow_mul (by positivity)]
        congr 1
        · congr 1
          ring
        · congr 1
          ring
    _ ≤ _ := Real.rpow_le_rpow_of_nonpos hpos hP (by linarith)

theorem pathIdentity_holds : pathIdentity := by
  intro u hu n hn m
  refine ⟨pathIdentity_eq u n hn m, fun hnp z hz => ⟨?_, pathProd_le_one hu m z⟩⟩
  have hnp' : ¬ IsUPeriodic (syracuse^[m] z) := by rw [hz.2]; exact hnp
  exact pathProd_ge hu hz.1 hnp'

/-! (b) A strict rate forces growth of the least ancestor -/

theorem ofReal_le_omega_iff (n m : ℕ) (B : ℝ) :
    ENNReal.ofReal B ≤ (omega n m : ℝ≥0∞) ↔ ∀ z ∈ Pred m n, B ≤ z := by
  unfold omega
  split_ifs with h
  · rw [ENat.toENNReal_coe, ← ENNReal.ofReal_natCast,
      ENNReal.ofReal_le_ofReal_iff (by positivity)]
    constructor
    · intro hB z hz
      exact hB.trans (by exact_mod_cast Nat.sInf_le hz)
    · intro hB
      exact hB _ (Nat.sInf_mem h)
  · simp only [ENat.toENNReal_top, le_top, true_iff]
    intro z hz
    exact absurd ⟨z, hz⟩ h

theorem rateToGrowth_holds : rateToGrowth := by
  intro u hu n hn hnp C d hC hT m
  rw [ofReal_le_omega_iff]
  intro z hz
  have hzpos : (0 : ℝ) < z := by exact_mod_cast hz.1.pos
  have hnpos : (0 : ℝ) < n := by exact_mod_cast hn.pos
  have hsum := hT m
  rw [pathIdentity_eq u n hn m] at hsum
  have hle := (ENNReal.le_tsum (⟨z, hz⟩ : Pred m n)).trans hsum
  have hle' : ((n : ℝ) / z) ^ u * pathProd u m z ≤ C * Real.exp (-d * m) :=
    (ENNReal.ofReal_le_ofReal_iff (by positivity)).mp hle
  have hnp' : ¬ IsUPeriodic (syracuse^[m] z) := by rw [hz.2]; exact hnp
  have hL := pathProd_ge hu hz.1 hnp'
  have hA : 0 < ((n : ℝ) / z) ^ u := by positivity
  have h1 : ((n : ℝ) / z) ^ u * (Real.exp (-u / 3) * (2 * m + 1 : ℝ) ^ (-u / 6)) ≤
      C * Real.exp (-d * m) :=
    le_trans (mul_le_mul_of_nonneg_left hL hA.le) hle'
  have hKpos : 0 < C ^ (-1 / u) * Real.exp (-1 / 3) * (2 * m + 1 : ℝ) ^ (-1 / 6 : ℝ) *
      Real.exp (d * m / u) := by positivity
  have hKu : (C ^ (-1 / u) * Real.exp (-1 / 3) * (2 * m + 1 : ℝ) ^ (-1 / 6 : ℝ) *
      Real.exp (d * m / u)) ^ u =
        C⁻¹ * (Real.exp (-u / 3) * (2 * m + 1 : ℝ) ^ (-u / 6)) * Real.exp (d * m) := by
    rw [Real.mul_rpow (by positivity) (by positivity),
      Real.mul_rpow (by positivity) (by positivity),
      Real.mul_rpow (by positivity) (by positivity), ← Real.rpow_mul hC.le, ← Real.exp_mul,
      ← Real.rpow_mul (by positivity), ← Real.exp_mul]
    have e0 : -1 / u * u = -1 := by field_simp
    have e1 : -1 / 3 * u = -u / 3 := by ring
    have e2 : (-1 / 6 : ℝ) * u = -u / 6 := by ring
    have e3 : d * m / u * u = d * m := by field_simp
    rw [e0, Real.rpow_neg_one, e1, e2, e3]
    ring
  have hprod : C⁻¹ * (Real.exp (-u / 3) * (2 * m + 1 : ℝ) ^ (-u / 6)) * Real.exp (d * m) *
      ((n : ℝ) / z) ^ u ≤ 1 := by
    have hexp : Real.exp (d * m) * Real.exp (-d * m) = 1 := by
      rw [← Real.exp_add]
      simp
    calc C⁻¹ * (Real.exp (-u / 3) * (2 * m + 1 : ℝ) ^ (-u / 6)) * Real.exp (d * m) *
          ((n : ℝ) / z) ^ u
        = C⁻¹ * Real.exp (d * m) *
            (((n : ℝ) / z) ^ u * (Real.exp (-u / 3) * (2 * m + 1 : ℝ) ^ (-u / 6))) := by ring
      _ ≤ C⁻¹ * Real.exp (d * m) * (C * Real.exp (-d * m)) :=
          mul_le_mul_of_nonneg_left h1 (by positivity)
      _ = 1 := by
          rw [show C⁻¹ * Real.exp (d * m) * (C * Real.exp (-d * m)) =
            (C⁻¹ * C) * (Real.exp (d * m) * Real.exp (-d * m)) by ring,
            inv_mul_cancel₀ hC.ne', hexp, one_mul]
  have hinv : ((z : ℝ) / n) ^ u = 1 / ((n : ℝ) / z) ^ u := by
    rw [Real.div_rpow hzpos.le hnpos.le, Real.div_rpow hnpos.le hzpos.le]
    field_simp
  have hzn : (C ^ (-1 / u) * Real.exp (-1 / 3) * (2 * m + 1 : ℝ) ^ (-1 / 6 : ℝ) *
      Real.exp (d * m / u)) ^ u ≤ ((z : ℝ) / n) ^ u := by
    rw [hKu, hinv, le_div_iff₀ hA]
    exact hprod
  have hK := (Real.rpow_le_rpow_iff hKpos.le (by positivity) hu).mp hzn
  rw [le_div_iff₀ hnpos] at hK
  calc (n : ℝ) * C ^ (-1 / u) * Real.exp (-1 / 3) * (2 * m + 1 : ℝ) ^ (-1 / 6 : ℝ) *
        Real.exp (d * m / u)
      = (C ^ (-1 / u) * Real.exp (-1 / 3) * (2 * m + 1 : ℝ) ^ (-1 / 6 : ℝ) *
          Real.exp (d * m / u)) * n := by ring
    _ ≤ z := hK

/-! (c) Growth of the least ancestor gives a rate -/

theorem bernoulli_step {u x : ℝ} (hu : 1 < u) (hx : 0 < x) :
    2 * (u - 1) * (x + 2) ^ (-u) ≤ x ^ (1 - u) - (x + 2) ^ (1 - u) := by
  have hX : 0 < x + 2 := by linarith
  have hr : 0 < x / (x + 2) := by positivity
  have hlog : Real.log (x / (x + 2)) ≤ x / (x + 2) - 1 := Real.log_le_sub_one_of_pos hr
  have hexp : 1 + Real.log (x / (x + 2)) * (1 - u) ≤ (x / (x + 2)) ^ (1 - u) := by
    rw [Real.rpow_def_of_pos hr]
    have := Real.add_one_le_exp (Real.log (x / (x + 2)) * (1 - u))
    linarith
  have hfrac : x / (x + 2) - 1 = -2 / (x + 2) := by
    field_simp
    ring
  have hm : (1 - u) * (x / (x + 2) - 1) ≤ (1 - u) * Real.log (x / (x + 2)) :=
    mul_le_mul_of_nonpos_left hlog (by linarith)
  rw [hfrac] at hm
  have h1 : 1 + 2 * (u - 1) / (x + 2) ≤ (x / (x + 2)) ^ (1 - u) := by
    have e : (1 - u) * (-2 / (x + 2)) = 2 * (u - 1) / (x + 2) := by ring
    linarith
  rw [Real.div_rpow hx.le hX.le] at h1
  have hXu : 0 < (x + 2) ^ (1 - u) := Real.rpow_pos_of_pos hX _
  rw [le_div_iff₀ hXu] at h1
  have hsub : (x + 2) ^ (1 - u) / (x + 2) = (x + 2) ^ (-u) := by
    rw [← Real.rpow_sub_one hX.ne']
    congr 1
    ring
  have e : (1 + 2 * (u - 1) / (x + 2)) * (x + 2) ^ (1 - u) =
      (x + 2) ^ (1 - u) + 2 * (u - 1) * ((x + 2) ^ (1 - u) / (x + 2)) := by ring
  rw [e, hsub] at h1
  linarith

theorem tail_sum_le {u w : ℝ} (hu : 1 < u) (hw : 1 ≤ w) (K : ℕ) :
    ∑ k ∈ Finset.range K, (w + 2 * k) ^ (-u) ≤ (1 + 1 / (2 * (u - 1))) * w ^ (1 - u) := by
  have hu1 : 0 < 2 * (u - 1) := by linarith
  have key : ∀ K : ℕ, ∑ k ∈ Finset.range (K + 1), (w + 2 * k) ^ (-u) +
      (w + 2 * K) ^ (1 - u) / (2 * (u - 1)) ≤ w ^ (-u) + w ^ (1 - u) / (2 * (u - 1)) := by
    intro K
    induction K with
    | zero => simp
    | succ K ih =>
      rw [Finset.sum_range_succ]
      have hb := bernoulli_step hu (x := w + 2 * K) (by positivity)
      have e : (w + 2 * ((K + 1 : ℕ) : ℝ)) = w + 2 * K + 2 := by push_cast; ring
      rw [e]
      have h2 : (w + 2 * K + 2) ^ (-u) ≤
          ((w + 2 * K) ^ (1 - u) - (w + 2 * K + 2) ^ (1 - u)) / (2 * (u - 1)) := by
        rw [le_div_iff₀ hu1]
        linarith
      rw [sub_div] at h2
      linarith
  have hc : 0 < 1 + 1 / (2 * (u - 1)) := add_pos one_pos (div_pos one_pos hu1)
  rcases K with _ | K
  · simp only [Finset.range_zero, Finset.sum_empty]
    exact (mul_pos hc (Real.rpow_pos_of_pos (by linarith) _)).le
  · have h := key K
    have h0 : 0 ≤ (w + 2 * K) ^ (1 - u) / (2 * (u - 1)) :=
      div_nonneg (Real.rpow_nonneg (by positivity) _) hu1.le
    have hwu : w ^ (-u) ≤ w ^ (1 - u) := Real.rpow_le_rpow_of_exponent_le hw (by linarith)
    have e : (1 + 1 / (2 * (u - 1))) * w ^ (1 - u) =
        w ^ (1 - u) + w ^ (1 - u) / (2 * (u - 1)) := by ring
    linarith

theorem growthToRate_holds : growthToRate := by
  intro u hu n hn c η hc hω m
  have hu0 : 0 < u := by linarith
  rw [pathIdentity_eq u n hn m]
  by_cases hne : (Pred m n).Nonempty
  · have hw0mem : sInf (Pred m n) ∈ Pred m n := Nat.sInf_mem hne
    have hw0odd : Odd (sInf (Pred m n)) := hw0mem.1
    have hw1 : (1 : ℝ) ≤ (sInf (Pred m n) : ℕ) := by exact_mod_cast hw0odd.pos
    have hterm : ∀ z : Pred m n, ENNReal.ofReal (((n : ℝ) / z) ^ u * pathProd u m z) ≤
        (fun k : ℕ => ENNReal.ofReal ((n : ℝ) ^ u *
          (((sInf (Pred m n) : ℕ) : ℝ) + 2 * k) ^ (-u))) (((z : ℕ) - sInf (Pred m n)) / 2) := by
      rintro ⟨z, hz⟩
      have hzw : sInf (Pred m n) ≤ z := Nat.sInf_le hz
      have hze : (((sInf (Pred m n) : ℕ) : ℝ) +
          2 * (((z - sInf (Pred m n)) / 2 : ℕ) : ℝ)) = z := by
        have : sInf (Pred m n) + 2 * ((z - sInf (Pred m n)) / 2) = z := by
          obtain ⟨i, hi⟩ := hz.1
          obtain ⟨j, hj⟩ := hw0odd
          omega
        exact_mod_cast this
      simp only
      rw [hze]
      apply ENNReal.ofReal_le_ofReal
      have hzpos : (0 : ℝ) < z := by exact_mod_cast hz.1.pos
      calc ((n : ℝ) / z) ^ u * pathProd u m z ≤ ((n : ℝ) / z) ^ u * 1 :=
            mul_le_mul_of_nonneg_left (pathProd_le_one hu0 m z) (by positivity)
        _ = (n : ℝ) ^ u * (z : ℝ) ^ (-u) := by
            rw [mul_one, Real.div_rpow (by positivity) hzpos.le, Real.rpow_neg hzpos.le,
              div_eq_mul_inv]
    have hinj : Function.Injective (fun z : Pred m n => ((z : ℕ) - sInf (Pred m n)) / 2) := by
      rintro ⟨x, hx⟩ ⟨y, hy⟩ hxy
      simp only at hxy
      have h1 := Nat.sInf_le hx
      have h2 := Nat.sInf_le hy
      obtain ⟨i, hi⟩ := hx.1
      obtain ⟨j, hj⟩ := hy.1
      obtain ⟨k, hk⟩ := hw0odd
      exact Subtype.ext (by simp only; omega)
    have hlow : c * Real.exp (η * m) ≤ (sInf (Pred m n) : ℕ) :=
      (ofReal_le_omega_iff n m _).mp (hω m) _ hw0mem
    have hcpos : 0 < c * Real.exp (η * m) := by positivity
    have hpow : (((sInf (Pred m n) : ℕ) : ℝ)) ^ (1 - u) ≤
        c ^ (1 - u) * Real.exp (-(u - 1) * η * m) := by
      have h1 := Real.rpow_le_rpow_of_nonpos hcpos hlow (by linarith : 1 - u ≤ 0)
      rw [Real.mul_rpow hc.le (Real.exp_pos _).le, ← Real.exp_mul] at h1
      have e : η * m * (1 - u) = -(u - 1) * η * m := by ring
      rw [e] at h1
      exact h1
    have hcK : 0 < 1 + 1 / (2 * (u - 1)) :=
      add_pos one_pos (div_pos one_pos (by linarith))
    calc ∑' z : Pred m n, ENNReal.ofReal (((n : ℝ) / z) ^ u * pathProd u m z)
        ≤ ∑' z : Pred m n, (fun k : ℕ => ENNReal.ofReal ((n : ℝ) ^ u *
            (((sInf (Pred m n) : ℕ) : ℝ) + 2 * k) ^ (-u)))
              (((z : ℕ) - sInf (Pred m n)) / 2) :=
          ENNReal.tsum_le_tsum hterm
      _ ≤ ∑' k : ℕ, ENNReal.ofReal ((n : ℝ) ^ u *
            (((sInf (Pred m n) : ℕ) : ℝ) + 2 * k) ^ (-u)) :=
          ENNReal.tsum_comp_le_tsum_of_injective hinj (fun k : ℕ => ENNReal.ofReal ((n : ℝ) ^ u *
            (((sInf (Pred m n) : ℕ) : ℝ) + 2 * k) ^ (-u)))
      _ ≤ ENNReal.ofReal ((n : ℝ) ^ u *
            ((1 + 1 / (2 * (u - 1))) * (((sInf (Pred m n) : ℕ) : ℝ)) ^ (1 - u))) := by
          refine ENNReal.tsum_le_of_sum_range_le fun K => ?_
          rw [← ENNReal.ofReal_sum_of_nonneg (fun k _ => by positivity), ← Finset.mul_sum]
          exact ENNReal.ofReal_le_ofReal
            (mul_le_mul_of_nonneg_left (tail_sum_le hu hw1 K) (by positivity))
      _ ≤ _ := by
          apply ENNReal.ofReal_le_ofReal
          calc (n : ℝ) ^ u * ((1 + 1 / (2 * (u - 1))) * (((sInf (Pred m n) : ℕ) : ℝ)) ^ (1 - u))
              ≤ (n : ℝ) ^ u * ((1 + 1 / (2 * (u - 1))) *
                  (c ^ (1 - u) * Real.exp (-(u - 1) * η * m))) :=
                mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left hpow hcK.le)
                  (by positivity)
            _ = _ := by ring
  · have : IsEmpty (Pred m n) := ⟨fun ⟨z, hz⟩ => hne ⟨z, hz⟩⟩
    rw [tsum_empty]
    exact zero_le


/-! (f) The finite entry: kernel-checked descent below every odd start -/

/-- Halving with fuel: strips factors of two while the value is even
and nonzero. -/
def halveLoop : ℕ → ℕ → ℕ
  | 0, k => k
  | f + 1, k => if k % 2 = 0 ∧ k ≠ 0 then halveLoop f (k / 2) else k

/-- The computable Syracuse step, fuelled by the value itself. -/
def stepFast (x : ℕ) : ℕ :=
  halveLoop (3 * x + 1) (3 * x + 1)

/-- `descends f n x`: within `f` steps the Syracuse orbit of `x` drops
below `n`. -/
def descends : ℕ → ℕ → ℕ → Bool
  | 0, _, _ => false
  | f + 1, n, x => if x < n then true else descends f n (stepFast x)

/-- `allDescend c s`: each of the `c` odd starts `s, s + 2, ...` drops
below itself after at least one step. -/
def allDescend : ℕ → ℕ → Bool
  | 0, _ => true
  | c + 1, s => descends 1000 s (stepFast s) && allDescend c (s + 2)

theorem oddPart_of_odd {k : ℕ} (hk : Odd k) : oddPart k = k := by
  have h := oddPart_two_pow_mul (k := 0) hk
  rwa [pow_zero, one_mul] at h

theorem oddPart_two_mul {j : ℕ} (hj : j ≠ 0) : oddPart (2 * j) = oddPart j := by
  have h := two_pow_padicValNat_mul_oddPart j
  have ho := oddPart_odd hj
  conv_lhs => rw [← h, ← mul_assoc, ← pow_succ']
  exact oddPart_two_pow_mul ho

theorem halveLoop_eq : ∀ f k : ℕ, k ≤ f → halveLoop f k = oddPart k
  | 0, k, hk => by
    have : k = 0 := by omega
    subst this
    simp [halveLoop, oddPart]
  | f + 1, k, hk => by
    unfold halveLoop
    split_ifs with h
    · rw [halveLoop_eq f (k / 2) (by omega)]
      obtain ⟨j, rfl⟩ : ∃ j, k = 2 * j := ⟨k / 2, by omega⟩
      rw [oddPart_two_mul (by omega), Nat.mul_div_cancel_left j (by norm_num : 0 < 2)]
    · rcases Nat.eq_zero_or_pos k with rfl | hk0
      · simp [oddPart]
      · rw [oddPart_of_odd (Nat.odd_iff.mpr (by omega))]

theorem stepFast_eq (x : ℕ) : stepFast x = syracuse x :=
  halveLoop_eq _ _ le_rfl

theorem descends_spec : ∀ f n x : ℕ, descends f n x = true → ∃ k, syracuse^[k] x < n
  | 0, _, _, h => by simp [descends] at h
  | f + 1, n, x, h => by
    unfold descends at h
    split_ifs at h with hx
    · exact ⟨0, hx⟩
    · obtain ⟨k, hk⟩ := descends_spec f n (stepFast x) h
      rw [stepFast_eq] at hk
      exact ⟨k + 1, by rw [Function.iterate_succ_apply]; exact hk⟩

theorem allDescend_spec : ∀ c s : ℕ, allDescend c s = true →
    ∀ j, j < c → ∃ k, syracuse^[k + 1] (s + 2 * j) < s + 2 * j
  | 0, _, _, j, hj => absurd hj (by omega)
  | c + 1, s, h, j, hj => by
    unfold allDescend at h
    rw [Bool.and_eq_true] at h
    rcases j with _ | j
    · obtain ⟨k, hk⟩ := descends_spec 1000 s _ h.1
      rw [stepFast_eq] at hk
      exact ⟨k, by rw [Function.iterate_succ_apply]; simpa using hk⟩
    · obtain ⟨k, hk⟩ := allDescend_spec c (s + 2) h.2 j (by omega)
      exact ⟨k, by rw [show s + 2 * (j + 1) = s + 2 + 2 * j by ring]; exact hk⟩

theorem chunk0 : allDescend 10000 3 = true := by
  decide +kernel

theorem chunk1 : allDescend 10000 20003 = true := by
  decide +kernel

theorem chunk2 : allDescend 10000 40003 = true := by
  decide +kernel

theorem chunk3 : allDescend 10000 60003 = true := by
  decide +kernel

theorem chunk4 : allDescend 10000 80003 = true := by
  decide +kernel

theorem chunk5 : allDescend 10000 100003 = true := by
  decide +kernel

theorem chunk6 : allDescend 10000 120003 = true := by
  decide +kernel

theorem chunk7 : allDescend 10000 140003 = true := by
  decide +kernel

theorem chunk8 : allDescend 10000 160003 = true := by
  decide +kernel

theorem chunk9 : allDescend 9999 180003 = true := by
  decide +kernel

theorem descent_all {n : ℕ} (hn : Odd n) (h3 : 3 ≤ n) (h : n ≤ 199999) :
    ∃ k, syracuse^[k + 1] n < n := by
  obtain ⟨t, rfl⟩ := hn
  have key : ∀ c s : ℕ, allDescend c s = true → s ≤ 2 * t + 1 → 2 * t + 1 < s + 2 * c →
      s % 2 = 1 → ∃ k, syracuse^[k + 1] (2 * t + 1) < 2 * t + 1 := by
    intro c s hc h1 h2 h3'
    obtain ⟨k, hk⟩ := allDescend_spec c s hc ((2 * t + 1 - s) / 2) (by omega)
    rw [show s + 2 * ((2 * t + 1 - s) / 2) = 2 * t + 1 by omega] at hk
    exact ⟨k, hk⟩
  by_cases h0 : 2 * t + 1 < 20003
  · exact key _ _ chunk0 (by omega) (by omega) (by norm_num)
  by_cases h1 : 2 * t + 1 < 40003
  · exact key _ _ chunk1 (by omega) (by omega) (by norm_num)
  by_cases h2 : 2 * t + 1 < 60003
  · exact key _ _ chunk2 (by omega) (by omega) (by norm_num)
  by_cases h3 : 2 * t + 1 < 80003
  · exact key _ _ chunk3 (by omega) (by omega) (by norm_num)
  by_cases h4 : 2 * t + 1 < 100003
  · exact key _ _ chunk4 (by omega) (by omega) (by norm_num)
  by_cases h5 : 2 * t + 1 < 120003
  · exact key _ _ chunk5 (by omega) (by omega) (by norm_num)
  by_cases h6 : 2 * t + 1 < 140003
  · exact key _ _ chunk6 (by omega) (by omega) (by norm_num)
  by_cases h7 : 2 * t + 1 < 160003
  · exact key _ _ chunk7 (by omega) (by omega) (by norm_num)
  by_cases h8 : 2 * t + 1 < 180003
  · exact key _ _ chunk8 (by omega) (by omega) (by norm_num)
  exact key _ _ chunk9 (by omega) (by omega) (by norm_num)

theorem finiteEntry_holds : finiteEntry := by
  intro n
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    intro hn hle
    rcases Nat.lt_or_ge n 3 with h | h
    · have : n = 1 := by obtain ⟨t, ht⟩ := hn; omega
      exact ⟨0, by simp [this]⟩
    · have hle' : n ≤ 199999 := by obtain ⟨t, ht⟩ := hn; omega
      obtain ⟨k, hk⟩ := descent_all hn h hle'
      obtain ⟨r, hr⟩ := ih _ hk (iterate_odd hn (k + 1)) (by omega)
      exact ⟨r + (k + 1), by rw [Function.iterate_add_apply, hr]⟩

theorem notF_gt {n : ℕ} (hn : Odd n) (hF : n ∉ F) : 199999 < n := by
  by_contra h
  exact hF ⟨hn, by omega⟩

/-! (d) The full-cycle link is an ancestor law -/

theorem iterate_periodic {n p : ℕ} (h : syracuse^[p] n = n) (j : ℕ) :
    syracuse^[p * j] n = n :=
  Function.IsPeriodicPt.mul_const h j

/-- Every member of a cycle through a root outside `F` is at least
`200001`, since the members of `F` reach one. -/
theorem cycle_large {n p : ℕ} (hn : Odd n) (hF : n ∉ F) (hp1 : 1 ≤ p)
    (hp : syracuse^[p] n = n) (i : ℕ) : 200001 ≤ syracuse^[i] n := by
  by_contra hlt
  have hodd := iterate_odd hn i
  obtain ⟨r, hr⟩ := finiteEntry_holds _ hodd (by omega)
  have h1 : syracuse^[p * (i + r)] n = n := iterate_periodic hp _
  obtain ⟨q, hq⟩ : ∃ q, p * (i + r) = q + (r + i) :=
    ⟨p * (i + r) - (r + i), by have := Nat.le_mul_of_pos_left (i + r) hp1; omega⟩
  rw [hq, Function.iterate_add_apply, Function.iterate_add_apply, hr,
    syracuse_iterate_one] at h1
  have := notF_gt hn hF
  omega

theorem one_le_of_rate {u d : ℝ} {C : ℝ} {n : ℕ}
    (hT : ∀ m : ℕ, (Tu u)^[m] (fun _ => 1) n ≤ ENNReal.ofReal (C * Real.exp (-d * m))) :
    1 ≤ C := by
  have h := hT 0
  simp only [Function.iterate_zero, id, Nat.cast_zero, mul_zero, Real.exp_zero, mul_one] at h
  exact ENNReal.one_le_ofReal.mp h

/-- A rate above the cycle threshold excludes a cycle through the
root: along the cycle every factor of the positivity product is at
least `e^(-u/600003)`. -/
theorem not_periodic_of_rate {u d C : ℝ} (hu : 0 < u) (hd : u / 600000 < d) {n : ℕ}
    (hn : Odd n) (hF : n ∉ F)
    (hT : ∀ m : ℕ, (Tu u)^[m] (fun _ => 1) n ≤ ENNReal.ofReal (C * Real.exp (-d * m))) :
    ¬ IsUPeriodic n := by
  rintro ⟨p, hp1, hp⟩
  have hδ : 0 < d - u / 600003 := by
    have : u / 600003 < u / 600000 := div_lt_div_of_pos_left hu (by norm_num) (by norm_num)
    linarith
  have hbound : ∀ j : ℕ, Real.exp (-u / 600003) ^ (p * j) ≤
      C * Real.exp (-d * ((p * j : ℕ) : ℝ)) := by
    intro j
    have hmem : n ∈ Pred (p * j) n := ⟨hn, iterate_periodic hp j⟩
    have h1 := hT (p * j)
    rw [pathIdentity_eq u n hn] at h1
    have h2 := (ENNReal.le_tsum (⟨n, hmem⟩ : Pred (p * j) n)).trans h1
    have hn0 : (n : ℝ) ≠ 0 := by exact_mod_cast hn.pos.ne'
    simp only [div_self hn0, Real.one_rpow, one_mul] at h2
    have hpp := pathProd_pos u (p * j) n
    have h4 : pathProd u (p * j) n ≤ C * Real.exp (-d * ((p * j : ℕ) : ℝ)) := by
      rcases (ENNReal.ofReal_le_ofReal_iff').mp h2 with h | h
      · exact h
      · linarith
    refine le_trans ?_ h4
    unfold pathProd
    rw [← Finset.card_range (p * j), ← Finset.prod_const, Finset.card_range]
    apply Finset.prod_le_prod₀ (fun _ _ => (Real.exp_pos _).le)
    intro i _
    have hx := cycle_large hn hF hp1 hp i
    have hxr : (200001 : ℝ) ≤ syracuse^[i] n := by exact_mod_cast hx
    have hb : 1 + 1 / (3 * (syracuse^[i] n : ℝ)) ≤ 1 + 1 / 600003 := by
      have : 1 / (3 * (syracuse^[i] n : ℝ)) ≤ 1 / 600003 :=
        one_div_le_one_div_of_le (by norm_num) (by linarith)
      linarith
    calc Real.exp (-u / 600003) ≤ (1 + 1 / 600003 : ℝ) ^ (-u) := by
          rw [Real.rpow_def_of_pos (by norm_num)]
          apply Real.exp_le_exp.mpr
          have hl : Real.log (1 + 1 / 600003) ≤ 1 / 600003 := by
            have := Real.log_le_sub_one_of_pos (x := 1 + 1 / 600003) (by norm_num)
            linarith
          have hl0 : 0 ≤ Real.log (1 + 1 / 600003) := Real.log_nonneg (by norm_num)
          nlinarith
      _ ≤ _ := Real.rpow_le_rpow_of_nonpos (by positivity) hb (by linarith)
  obtain ⟨j, hj⟩ := exists_nat_gt (C / (d - u / 600003))
  have h := hbound j
  have e1 : Real.exp (-u / 600003) ^ (p * j) * Real.exp (d * ((p * j : ℕ) : ℝ)) =
      Real.exp ((d - u / 600003) * ((p * j : ℕ) : ℝ)) := by
    rw [← Real.exp_nat_mul, ← Real.exp_add]
    congr 1
    ring
  have e2 : C * Real.exp (-d * ((p * j : ℕ) : ℝ)) * Real.exp (d * ((p * j : ℕ) : ℝ)) = C := by
    rw [mul_assoc, ← Real.exp_add]
    simp
  have h5 : Real.exp ((d - u / 600003) * ((p * j : ℕ) : ℝ)) ≤ C := by
    rw [← e1, ← e2]
    exact mul_le_mul_of_nonneg_right h (Real.exp_pos _).le
  have h6 := Real.add_one_le_exp ((d - u / 600003) * ((p * j : ℕ) : ℝ))
  have hjp : (j : ℝ) ≤ ((p * j : ℕ) : ℝ) := by exact_mod_cast Nat.le_mul_of_pos_left j hp1
  rw [div_lt_iff₀ hδ] at hj
  have h7 : (j : ℝ) * (d - u / 600003) ≤ (d - u / 600003) * ((p * j : ℕ) : ℝ) := by
    rw [mul_comm]
    exact mul_le_mul_of_nonneg_left hjp hδ.le
  linarith

theorem exp_poly_lower {δ : ℝ} (hδ : 0 < δ) (m : ℕ) :
    min 1 δ / 2 * (2 * m + 1 : ℝ) ^ (1 / 6 : ℝ) ≤ Real.exp (δ * m) := by
  have hm : (0 : ℝ) ≤ m := m.cast_nonneg
  have h1 : (2 * m + 1 : ℝ) ^ (1 / 6 : ℝ) ≤ 2 * m + 1 := by
    calc (2 * m + 1 : ℝ) ^ (1 / 6 : ℝ) ≤ (2 * m + 1 : ℝ) ^ (1 : ℝ) :=
          Real.rpow_le_rpow_of_exponent_le (by linarith) (by norm_num)
      _ = _ := Real.rpow_one _
  have h2 := Real.add_one_le_exp (δ * m)
  have hmin1 : min 1 δ ≤ 1 := min_le_left _ _
  have hmin2 : min 1 δ ≤ δ := min_le_right _ _
  have hmin0 : 0 < min 1 δ := lt_min one_pos hδ
  calc min 1 δ / 2 * (2 * m + 1 : ℝ) ^ (1 / 6 : ℝ) ≤ min 1 δ / 2 * (2 * m + 1) :=
        mul_le_mul_of_nonneg_left h1 (by positivity)
    _ ≤ δ * m + 1 := by nlinarith
    _ ≤ _ := h2

theorem ancestor_of_rate : rateLaw → ancestorLaw := by
  rintro ⟨u, hu, d, hd, C, hC⟩
  have hdu : 1 / 600000 < d / u := by
    rw [lt_div_iff₀ hu]
    linarith
  obtain ⟨η₀, hη⟩ : ∃ η₀ : ℝ, η₀ = (1 / 600000 + d / u) / 2 := ⟨_, rfl⟩
  obtain ⟨δ, hδdef⟩ : ∃ δ : ℝ, δ = d / u - η₀ := ⟨_, rfl⟩
  have hδ : 0 < δ := by rw [hδdef, hη]; linarith
  refine ⟨η₀, by rw [hη]; linarith,
    fun n => (n : ℝ) * C n ^ (-1 / u) * Real.exp (-1 / 3) * (min 1 δ / 2), ?_⟩
  intro n hn hF
  have hT := hC n hn hF
  have hC1 := one_le_of_rate hT
  have hCpos : 0 < C n := by linarith
  have hnp := not_periodic_of_rate hu hd hn hF hT
  have hnpos : (0 : ℝ) < n := by exact_mod_cast hn.pos
  have hmin0 : 0 < min 1 δ := lt_min one_pos hδ
  refine ⟨by positivity, fun m => ?_⟩
  refine le_trans (ENNReal.ofReal_le_ofReal ?_) (rateToGrowth_holds u hu n hn hnp (C n) d hCpos hT m)
  have hE := exp_poly_lower hδ m
  have hsplit : Real.exp (d * m / u) = Real.exp (η₀ * m) * Real.exp (δ * m) := by
    rw [← Real.exp_add, hδdef]
    congr 1
    field_simp
    ring
  have hpow : (2 * m + 1 : ℝ) ^ (-1 / 6 : ℝ) * (2 * m + 1 : ℝ) ^ (1 / 6 : ℝ) = 1 := by
    rw [← Real.rpow_add (by positivity)]
    norm_num
  have hA : 0 < (n : ℝ) * C n ^ (-1 / u) * Real.exp (-1 / 3) := by positivity
  show (n : ℝ) * C n ^ (-1 / u) * Real.exp (-1 / 3) * (min 1 δ / 2) * Real.exp (η₀ * m) ≤ _
  calc (n : ℝ) * C n ^ (-1 / u) * Real.exp (-1 / 3) * (min 1 δ / 2) * Real.exp (η₀ * m)
      = (n : ℝ) * C n ^ (-1 / u) * Real.exp (-1 / 3) * Real.exp (η₀ * m) *
          ((2 * m + 1 : ℝ) ^ (-1 / 6 : ℝ) * (min 1 δ / 2 * (2 * m + 1 : ℝ) ^ (1 / 6 : ℝ))) := by
        linear_combination (-((n : ℝ) * C n ^ (-1 / u) * Real.exp (-1 / 3) * (min 1 δ / 2) *
          Real.exp (η₀ * m))) * hpow
    _ ≤ (n : ℝ) * C n ^ (-1 / u) * Real.exp (-1 / 3) * Real.exp (η₀ * m) *
          ((2 * m + 1 : ℝ) ^ (-1 / 6 : ℝ) * Real.exp (δ * m)) :=
        mul_le_mul_of_nonneg_left
          (mul_le_mul_of_nonneg_left hE (Real.rpow_nonneg (by positivity) _)) (by positivity)
    _ = _ := by
        rw [hsplit]
        ring

theorem rate_of_ancestor : ancestorLaw → rateLaw := by
  rintro ⟨η₀, hη, c, hc⟩
  have hgap : 0 < η₀ - 1 / 600000 := by linarith
  obtain ⟨u, hu⟩ : ∃ u : ℝ, u = η₀ / (η₀ - 1 / 600000) + 1 := ⟨_, rfl⟩
  have hu1 : 1 < u := by
    have : 0 < η₀ / (η₀ - 1 / 600000) := div_pos (by linarith) hgap
    linarith
  have hkey : (u - 1) * (η₀ - 1 / 600000) = η₀ := by
    rw [hu, add_sub_cancel_right, div_mul_cancel₀ _ hgap.ne']
  refine ⟨u, by linarith, (u - 1) * η₀, by nlinarith,
    fun n => (1 + 1 / (2 * (u - 1))) * (n : ℝ) ^ u * c n ^ (1 - u), ?_⟩
  intro n hn hF m
  obtain ⟨hcpos, hω⟩ := hc n hn hF
  have h := growthToRate_holds u hu1 n hn (c n) η₀ hcpos hω m
  beta_reduce
  rw [show -((u - 1) * η₀) * (m : ℝ) = -(u - 1) * η₀ * m by ring]
  exact h


/-! (e) The fixed-geometric normalization -/

/-- `Lambda_* = 3 p_* (2/3)^(sigma_*)`, the normalization with
`P = Lambda_* T_(sigma_*)`. -/
noncomputable def lamStar : ℝ :=
  3 * pStar * (2 / 3 : ℝ) ^ sigmaStar

theorem log_two_lt_log_three : Real.log 2 < Real.log 3 :=
  Real.log_lt_log (by norm_num) (by norm_num)

theorem pStar_pos : 0 < pStar :=
  div_pos (Real.log_pos (by norm_num)) (by have := Real.log_pos (by norm_num : (1 : ℝ) < 3); positivity)

theorem pStar_lt_one : pStar < 1 := by
  have h3 : 0 < Real.log 3 + 1 / 600000 := by
    have := Real.log_pos (by norm_num : (1 : ℝ) < 3)
    positivity
  rw [pStar, div_lt_one h3]
  linarith [log_two_lt_log_three]

theorem half_lt_pStar : 1 / 2 < pStar := by
  have h3 : 0 < Real.log 3 + 1 / 600000 := by
    have := Real.log_pos (by norm_num : (1 : ℝ) < 3)
    positivity
  rw [pStar, lt_div_iff₀ h3]
  have hl := Real.one_sub_inv_le_log_of_pos (x := 4 / 3) (by norm_num)
  rw [Real.log_div (by norm_num) (by norm_num),
    show (4 : ℝ) = 2 ^ 2 by norm_num, Real.log_pow] at hl
  norm_num at hl
  linarith

theorem one_sub_pStar_pos : 0 < 1 - pStar := by
  linarith [pStar_lt_one]

theorem sigmaStar_gt_one : 1 < sigmaStar := by
  have hb : 1 - pStar < 1 / 2 := by linarith [half_lt_pStar]
  have hl : Real.log (1 - pStar) < Real.log (1 / 2) := Real.log_lt_log one_sub_pStar_pos hb
  rw [Real.log_div one_ne_zero two_ne_zero, Real.log_one, zero_sub] at hl
  have h2 : 0 < Real.log 2 := Real.log_pos (by norm_num)
  unfold sigmaStar Real.logb
  rw [show -(Real.log (1 - pStar) / Real.log 2) = (-Real.log (1 - pStar)) / Real.log 2 by ring,
    lt_div_iff₀ h2]
  linarith

theorem two_rpow_neg_sigmaStar : (2 : ℝ) ^ (-sigmaStar) = 1 - pStar := by
  unfold sigmaStar
  rw [neg_neg, Real.rpow_logb (by norm_num) (by norm_num) one_sub_pStar_pos]

theorem log_one_sub_pStar : Real.log (1 - pStar) = -sigmaStar * Real.log 2 := by
  have h2 : Real.log 2 ≠ 0 := (Real.log_pos (by norm_num)).ne'
  unfold sigmaStar Real.logb
  field_simp

theorem lamStar_pos : 0 < lamStar := by
  unfold lamStar
  have := pStar_pos
  positivity

/-- `3p_*(1-p_*)^(a-1) = Lambda_* (3/2^a)^(sigma_*)` for every exponent. -/
theorem geo_weight {a : ℕ} (ha : 1 ≤ a) :
    3 * pStar * (1 - pStar) ^ (a - 1) = lamStar * ((3 : ℝ) / 2 ^ a) ^ sigmaStar := by
  unfold lamStar
  have h1 : (1 - pStar) ^ (a - 1) = (2 : ℝ) ^ (-sigmaStar * ((a : ℝ) - 1)) := by
    rw [← two_rpow_neg_sigmaStar, ← Real.rpow_natCast, ← Real.rpow_mul (by norm_num),
      Nat.cast_sub ha, Nat.cast_one]
  have h2 : (2 / 3 : ℝ) ^ sigmaStar * ((3 : ℝ) / 2 ^ a) ^ sigmaStar =
      (2 : ℝ) ^ (-sigmaStar * ((a : ℝ) - 1)) := by
    rw [← Real.mul_rpow (by norm_num) (by positivity)]
    have e : (2 / 3 : ℝ) * (3 / 2 ^ a) = (2 : ℝ) ^ (1 - (a : ℝ)) := by
      rw [Real.rpow_sub (by norm_num), Real.rpow_one, Real.rpow_natCast]
      field_simp
    rw [e, ← Real.rpow_mul (by norm_num)]
    congr 1
    ring
  rw [h1, mul_assoc (3 * pStar), h2]

theorem Tu_mul_left (u : ℝ) (k : ℝ≥0∞) (f : ℕ → ℝ≥0∞) (n : ℕ) :
    Tu u (fun x => k * f x) n = k * Tu u f n := by
  unfold Tu
  rw [← ENNReal.tsum_mul_left]
  congr 1
  funext a
  split_ifs
  · ring
  · simp

theorem Pgeo_eq (f : ℕ → ℝ≥0∞) (n : ℕ) :
    Pgeo f n = ENNReal.ofReal lamStar * Tu sigmaStar f n := by
  unfold Pgeo Tu
  rw [← ENNReal.tsum_mul_left]
  congr 1
  funext a
  split_ifs with h
  · rw [geo_weight h.1, ENNReal.ofReal_mul lamStar_pos.le, mul_assoc]
  · simp

theorem Pgeo_iter : ∀ m n : ℕ, Pgeo^[m] (fun _ => 1) n =
    ENNReal.ofReal lamStar ^ m * (Tu sigmaStar)^[m] (fun _ => 1) n
  | 0, n => by simp
  | m + 1, n => by
    rw [Function.iterate_succ_apply', Function.iterate_succ_apply', Pgeo_eq]
    have h : Pgeo^[m] (fun _ => 1) =
        fun x => ENNReal.ofReal lamStar ^ m * (Tu sigmaStar)^[m] (fun _ => 1) x :=
      funext (Pgeo_iter m)
    rw [h, Tu_mul_left, pow_succ]
    ring

/-- (4): `beta_* - alpha_* = sigma_*/(600000 ln 3)`, with
`beta_* = log_3 Lambda_*`. -/
theorem beta_sub_alpha :
    Real.log lamStar / Real.log 3 - alphaStar = sigmaStar / (600000 * Real.log 3) := by
  have hp := pStar_pos
  have h3 : 0 < Real.log 3 := Real.log_pos (by norm_num)
  have hlam : Real.log lamStar =
      Real.log 3 + Real.log pStar + sigmaStar * (Real.log 2 - Real.log 3) := by
    unfold lamStar
    rw [Real.log_mul (by positivity) (by positivity), Real.log_mul (by norm_num) hp.ne',
      Real.log_rpow (by norm_num), Real.log_div (by norm_num) (by norm_num)]
  have hpdef : pStar * (Real.log 3 + 1 / 600000) = Real.log 2 := by
    have h3' : Real.log 3 + 1 / 600000 ≠ 0 := by positivity
    unfold pStar
    field_simp
  unfold alphaStar
  rw [hlam, log_one_sub_pStar]
  field_simp
  linear_combination (-600000 * sigmaStar) * hpdef

theorem geometric_forward :
    (∃ ε : ℝ, ε < alphaStar ∧ ∃ C : ℕ → ℝ, geometricBound ε C) → ancestorLaw := by
  rintro ⟨ε, hε, C, hC⟩
  apply ancestor_of_rate
  have hσ := sigmaStar_gt_one
  have hlam := lamStar_pos
  have h3 : 0 < Real.log 3 := Real.log_pos (by norm_num)
  have hba := beta_sub_alpha
  refine ⟨sigmaStar, by linarith, (Real.log lamStar / Real.log 3 - ε) * Real.log 3, ?_, C, ?_⟩
  · have h : sigmaStar / 600000 = sigmaStar / (600000 * Real.log 3) * Real.log 3 := by
      field_simp
    rw [h]
    exact mul_lt_mul_of_pos_right (by linarith) h3
  · intro n hn hF m
    have hf := hC n hn hF m
    rw [Pgeo_iter, ← ENNReal.ofReal_pow hlam.le] at hf
    have hΛm : 0 < lamStar ^ m := pow_pos hlam m
    calc (Tu sigmaStar)^[m] (fun _ => 1) n
        = ENNReal.ofReal ((lamStar ^ m)⁻¹) *
            (ENNReal.ofReal (lamStar ^ m) * (Tu sigmaStar)^[m] (fun _ => 1) n) := by
          rw [← mul_assoc, ← ENNReal.ofReal_mul (inv_nonneg.mpr hΛm.le),
            inv_mul_cancel₀ hΛm.ne', ENNReal.ofReal_one, one_mul]
      _ ≤ ENNReal.ofReal ((lamStar ^ m)⁻¹) * ENNReal.ofReal (C n * (3 : ℝ) ^ (ε * m)) :=
          by gcongr
      _ = ENNReal.ofReal (C n *
            Real.exp (-((Real.log lamStar / Real.log 3 - ε) * Real.log 3) * m)) := by
          rw [← ENNReal.ofReal_mul (inv_nonneg.mpr hΛm.le)]
          congr 1
          rw [show lamStar ^ m = Real.exp (m * Real.log lamStar) by
              rw [Real.exp_nat_mul, Real.exp_log hlam],
            Real.rpow_def_of_pos (by norm_num : (0 : ℝ) < 3), ← Real.exp_neg,
            show Real.exp (-(m * Real.log lamStar)) * (C n * Real.exp (Real.log 3 * (ε * m))) =
              C n * (Real.exp (-(m * Real.log lamStar)) * Real.exp (Real.log 3 * (ε * m))) by ring,
            ← Real.exp_add]
          congr 2
          field_simp
          ring

theorem geometric_converse : ∀ η₀ : ℝ, sigmaStar / ((sigmaStar - 1) * 600000) < η₀ →
    ancestorLawAt η₀ → ∃ ε : ℝ, ε < alphaStar ∧ ∃ C : ℕ → ℝ, geometricBound ε C := by
  rintro η₀ hη ⟨c, hc⟩
  have hσ := sigmaStar_gt_one
  have hlam := lamStar_pos
  have h3 : 0 < Real.log 3 := Real.log_pos (by norm_num)
  have hba := beta_sub_alpha
  have hs1 : 0 < (sigmaStar - 1) * 600000 := by nlinarith
  rw [div_lt_iff₀ hs1] at hη
  have hd : sigmaStar / 600000 < (sigmaStar - 1) * η₀ := by nlinarith
  refine ⟨Real.log lamStar / Real.log 3 - (sigmaStar - 1) * η₀ / Real.log 3, ?_,
    fun n => (1 + 1 / (2 * (sigmaStar - 1))) * (n : ℝ) ^ sigmaStar * c n ^ (1 - sigmaStar), ?_⟩
  · have h : sigmaStar / (600000 * Real.log 3) < (sigmaStar - 1) * η₀ / Real.log 3 := by
      rw [show sigmaStar / (600000 * Real.log 3) = sigmaStar / 600000 / Real.log 3 by
        field_simp]
      exact div_lt_div_of_pos_right hd h3
    linarith
  · intro n hn hF m
    obtain ⟨hcpos, hω⟩ := hc n hn hF
    have h := growthToRate_holds sigmaStar hσ n hn (c n) η₀ hcpos hω m
    rw [Pgeo_iter, ← ENNReal.ofReal_pow hlam.le]
    calc ENNReal.ofReal (lamStar ^ m) * (Tu sigmaStar)^[m] (fun _ => 1) n
        ≤ ENNReal.ofReal (lamStar ^ m) * ENNReal.ofReal
            ((1 + 1 / (2 * (sigmaStar - 1))) * (n : ℝ) ^ sigmaStar * c n ^ (1 - sigmaStar) *
              Real.exp (-(sigmaStar - 1) * η₀ * m)) :=
          by gcongr
      _ = _ := by
          rw [← ENNReal.ofReal_mul (pow_nonneg hlam.le m)]
          beta_reduce
          congr 1
          rw [show lamStar ^ m = Real.exp (m * Real.log lamStar) by
              rw [Real.exp_nat_mul, Real.exp_log hlam],
            Real.rpow_def_of_pos (by norm_num : (0 : ℝ) < 3),
            show Real.exp (m * Real.log lamStar) *
                ((1 + 1 / (2 * (sigmaStar - 1))) * (n : ℝ) ^ sigmaStar * c n ^ (1 - sigmaStar) *
                  Real.exp (-(sigmaStar - 1) * η₀ * m)) =
              (1 + 1 / (2 * (sigmaStar - 1))) * (n : ℝ) ^ sigmaStar * c n ^ (1 - sigmaStar) *
                (Real.exp (m * Real.log lamStar) * Real.exp (-(sigmaStar - 1) * η₀ * m)) by ring,
            ← Real.exp_add]
          congr 2
          field_simp
          ring

/-! (f) The rate-free form is L526 -/

theorem T_two_mul (x : ℕ) : collatzT (2 * x) = x := by
  rw [collatzT_of_even (by omega)]
  omega

/-- From an odd `y` with `3y + 1 = 2^a s`, the shortcut map takes the
halving block `T^j(y) = 2^(a-j) s` for `1 <= j <= a`. -/
theorem T_block {y a s : ℕ} (hy : Odd y) (h : 3 * y + 1 = 2 ^ a * s) :
    ∀ j, 1 ≤ j → j ≤ a → collatzT^[j] y = 2 ^ (a - j) * s := by
  intro j hj1
  induction j, hj1 using Nat.le_induction with
  | base =>
    intro hja
    have h' : 3 * y + 1 = 2 * (2 ^ (a - 1) * s) := by
      rw [h, ← mul_assoc, ← pow_succ']
      congr 2
      omega
    rw [Function.iterate_one, collatzT_of_odd (Nat.odd_iff.mp hy)]
    generalize 2 ^ (a - 1) * s = Q at h' ⊢
    omega
  | succ j hj ih =>
    intro hja
    rw [Function.iterate_succ_apply', ih (by omega),
      show 2 ^ (a - j) * s = 2 * (2 ^ (a - (j + 1)) * s) by
        rw [← mul_assoc, ← pow_succ']
        congr 2
        omega]
    exact T_two_mul _

theorem a_pos {y : ℕ} (hy : Odd y) : 1 ≤ padicValNat 2 (3 * y + 1) := by
  by_contra h
  have h0 : padicValNat 2 (3 * y + 1) = 0 := by omega
  have h1 := three_mul_add_one_eq y
  rw [h0, pow_zero, one_mul] at h1
  obtain ⟨k, hk⟩ := syracuse_odd y
  obtain ⟨j, hj⟩ := hy
  omega

theorem T_syracuse {y : ℕ} (hy : Odd y) :
    collatzT^[padicValNat 2 (3 * y + 1)] y = syracuse y := by
  rw [T_block hy (three_mul_add_one_eq y) _ (a_pos hy) le_rfl, Nat.sub_self, pow_zero, one_mul]

theorem T_reach_U {y : ℕ} (hy : Odd y) : ∀ k : ℕ, ∃ K, k ≤ K ∧ collatzT^[K] y = syracuse^[k] y
  | 0 => ⟨0, le_rfl, rfl⟩
  | k + 1 => by
    obtain ⟨K, hK, hKe⟩ := T_reach_U hy k
    have hv := iterate_odd hy k
    have ha := a_pos hv
    refine ⟨padicValNat 2 (3 * syracuse^[k] y + 1) + K, by omega, ?_⟩
    rw [Function.iterate_add_apply, hKe, Function.iterate_succ_apply', T_syracuse hv]

theorem exists_odd_of_T_periodic {n p : ℕ} (hn : 1 ≤ n) (hp1 : 1 ≤ p)
    (hp : collatzT^[p] n = n) : ∃ i, i < p ∧ Odd (collatzT^[i] n) := by
  by_contra hall
  push Not at hall
  have key : ∀ i, i ≤ p → 1 ≤ collatzT^[i] n ∧ collatzT^[i] n + i ≤ n := by
    intro i hi
    induction i with
    | zero => simpa using hn
    | succ i ih =>
      obtain ⟨h1, h2⟩ := ih (by omega)
      have hev : collatzT^[i] n % 2 = 0 := by
        have := hall i (by omega)
        rw [Nat.not_odd_iff_even] at this
        exact Nat.even_iff.mp this
      rw [Function.iterate_succ_apply', collatzT_of_even hev]
      omega
  have := key p le_rfl
  omega

theorem U_reach_of_T : ∀ q y w : ℕ, Odd y → Odd w → 1 ≤ q → collatzT^[q] y = w →
    ∃ k, 1 ≤ k ∧ syracuse^[k] y = w := by
  intro q
  induction q using Nat.strong_induction_on with
  | _ q ih =>
    intro y w hy hw hq h
    have ha := a_pos hy
    have hblk := T_block hy (three_mul_add_one_eq y)
    by_cases hqa : q < padicValNat 2 (3 * y + 1)
    · exfalso
      rw [hblk q hq hqa.le,
        show 2 ^ (padicValNat 2 (3 * y + 1) - q) * syracuse y =
          2 * (2 ^ (padicValNat 2 (3 * y + 1) - q - 1) * syracuse y) by
            rw [← mul_assoc, ← pow_succ']
            congr 2
            omega] at h
      obtain ⟨t, ht⟩ := hw
      omega
    · rw [show q = (q - padicValNat 2 (3 * y + 1)) + padicValNat 2 (3 * y + 1) by omega,
        Function.iterate_add_apply, T_syracuse hy] at h
      rcases Nat.eq_zero_or_pos (q - padicValNat 2 (3 * y + 1)) with h0 | h0
      · rw [h0, Function.iterate_zero_apply] at h
        exact ⟨1, le_rfl, by rw [Function.iterate_one]; exact h⟩
      · obtain ⟨k, hk1, hk⟩ := ih _ (by omega) _ w (syracuse_odd y) hw h0 h
        exact ⟨k + 1, by omega, by rw [Function.iterate_succ_apply]; exact hk⟩

theorem T_iterate_one : ∀ j : ℕ, collatzT^[j] 1 = 1 ∨ collatzT^[j] 1 = 2
  | 0 => Or.inl rfl
  | j + 1 => by
    rw [Function.iterate_succ_apply']
    rcases T_iterate_one j with h | h <;> rw [h] <;> decide

theorem L526_not_periodic (h526 : L526.statement) {n : ℕ} (hn : Odd n) (hF : n ∉ F) :
    ¬ IsUPeriodic n := by
  rintro ⟨p, hp1, hp⟩
  obtain ⟨K, hK, hKe⟩ := T_reach_U hn p
  rw [hp] at hKe
  have h1 := h526 n hn.pos ⟨K, by omega, hKe⟩
  have h2 := notF_gt hn hF
  omega

theorem unbounded_of_L526 (h526 : L526.statement) : ancestorsUnbounded := by
  classical
  intro n hn hF
  have hnp := L526_not_periodic h526 hn hF
  rw [ENat.tendsto_nhds_top_iff_natCast_lt]
  intro X
  let g : ℕ → ℕ := fun z => if h : ∃ m, syracuse^[m] z = n then Nat.find h else 0
  refine Filter.eventually_atTop.mpr ⟨(Finset.range (X + 1)).sup g + 1, fun m hm => ?_⟩
  unfold omega
  split_ifs with hne
  · have hmem := Nat.sInf_mem hne
    by_contra hle
    push Not at hle
    have hle' : sInf (Pred m n) ≤ X := by exact_mod_cast hle
    have hex : ∃ m', syracuse^[m'] (sInf (Pred m n)) = n := ⟨m, hmem.2⟩
    have hgw : g (sInf (Pred m n)) = Nat.find hex := dite_eq_left hex
    have hfind : Nat.find hex ≤ m := Nat.find_min' hex hmem.2
    have hsup : g (sInf (Pred m n)) ≤ (Finset.range (X + 1)).sup g :=
      Finset.le_sup (Finset.mem_range.mpr (by omega))
    obtain ⟨k, hk1, hk2⟩ : ∃ k, k < m ∧ syracuse^[k] (sInf (Pred m n)) = n :=
      ⟨Nat.find hex, by omega, Nat.find_spec hex⟩
    apply hnp
    refine ⟨m - k, by omega, ?_⟩
    calc syracuse^[m - k] n = syracuse^[m - k] (syracuse^[k] (sInf (Pred m n))) := by rw [hk2]
      _ = n := by
          rw [← Function.iterate_add_apply, show m - k + k = m by omega]
          exact hmem.2
  · exact ENat.natCast_lt_top X

theorem L526_of_unbounded (hU : ancestorsUnbounded) : L526.statement := by
  rintro n hn ⟨p, hp1, hp⟩
  obtain ⟨i, hip, hodd⟩ := exists_odd_of_T_periodic hn hp1 hp
  have hxp : collatzT^[p] (collatzT^[i] n) = collatzT^[i] n := by
    rw [← Function.iterate_add_apply, add_comm, Function.iterate_add_apply, hp]
  have hnx : collatzT^[p - i] (collatzT^[i] n) = n := by
    rw [← Function.iterate_add_apply, show p - i + i = p by omega, hp]
  obtain ⟨K, hK1, hK⟩ := U_reach_of_T p _ _ hodd hodd hp1 hxp
  generalize collatzT^[i] n = x at hodd hK hnx
  by_cases hxF : x ∈ F
  · obtain ⟨r, hr⟩ := finiteEntry_holds x hodd (by have := hxF.2; omega)
    have hx1 : x = 1 := by
      obtain ⟨q, hq⟩ : ∃ q, K * r = q + r :=
        ⟨K * r - r, by have := Nat.le_mul_of_pos_left r hK1; omega⟩
      rw [← iterate_periodic hK r, hq, Function.iterate_add_apply, hr, syracuse_iterate_one]
    rw [← hnx, hx1]
    exact T_iterate_one _
  · exfalso
    have hT := hU x hodd hxF
    rw [ENat.tendsto_nhds_top_iff_natCast_lt] at hT
    obtain ⟨M, hM⟩ := Filter.eventually_atTop.mp (hT x)
    have h1 := hM (K * M) (Nat.le_mul_of_pos_left M hK1)
    have hmem : x ∈ Pred (K * M) x := ⟨hodd, iterate_periodic hK M⟩
    unfold omega at h1
    rw [ite_eq_left ⟨x, hmem⟩] at h1
    have h2 : ((sInf (Pred (K * M) x) : ℕ) : ℕ∞) ≤ x := by exact_mod_cast Nat.sInf_le hmem
    exact absurd h1 (not_lt.mpr h2)

theorem unbounded_of_ancestor : ancestorLaw → ancestorsUnbounded := by
  rintro ⟨η₀, hη, c, hc⟩ n hn hF
  obtain ⟨hcpos, hω⟩ := hc n hn hF
  have hη0 : 0 < η₀ := by linarith
  rw [ENat.tendsto_nhds_top_iff_natCast_lt]
  intro X
  obtain ⟨M, hM⟩ := exists_nat_gt ((X : ℝ) / (c n * η₀))
  refine Filter.eventually_atTop.mpr ⟨M, fun m hm => ?_⟩
  have hlt : (X : ℝ) < c n * Real.exp (η₀ * m) := by
    have h1 := mul_le_mul_of_nonneg_left (Real.add_one_le_exp (η₀ * m)) hcpos.le
    have hmM : (M : ℝ) ≤ m := by exact_mod_cast hm
    rw [div_lt_iff₀ (by positivity)] at hM
    have h2 : (M : ℝ) * (c n * η₀) ≤ m * (c n * η₀) :=
      mul_le_mul_of_nonneg_right hmM (by positivity)
    nlinarith
  have h2 : ((X : ℕ∞) : ℝ≥0∞) < (omega n m : ℝ≥0∞) := by
    rw [ENat.toENNReal_coe]
    calc (X : ℝ≥0∞) = ENNReal.ofReal X := (ENNReal.ofReal_natCast X).symm
      _ < ENNReal.ofReal (c n * Real.exp (η₀ * m)) :=
          (ENNReal.ofReal_lt_ofReal_iff (by positivity)).mpr hlt
      _ ≤ _ := hω m
  exact ENat.toENNReal_lt.mp h2

theorem rateFreeForm_holds : rateFreeForm :=
  ⟨finiteEntry_holds, ⟨unbounded_of_L526, L526_of_unbounded⟩,
    fun h => L526_of_unbounded (unbounded_of_ancestor h)⟩

theorem claim : statement :=
  ⟨pathIdentity_holds, rateToGrowth_holds, growthToRate_holds,
    ⟨ancestor_of_rate, rate_of_ancestor⟩, ⟨geometric_forward, geometric_converse⟩,
    rateFreeForm_holds⟩

end Collatz.L933
