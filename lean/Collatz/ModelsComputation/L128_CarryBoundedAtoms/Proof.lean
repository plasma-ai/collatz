/-
Collatz/ModelsComputation/L128_CarryBoundedAtoms/Proof.lean -- proof of
claim L128.

Wiki claim: wiki/theory/models_computation/L128_carry_bounded_atoms (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Carry recursion and the affine form of the walk (`rhoFrom_append`,
  `walk_eq`, `rNorm_append_single`); membership in `W^(C)` as liveness of
  the suffix from the prefix state (`mem_W_append`); `J_w` is the liveness
  set (`mem_J_iff`) and Nerode equivalence is equality of liveness sets
  (`nerodeEquiv_iff`).
* A2: reachable values are `0` or odd over `2^n` (`rNorm_cases`), constraint
  endpoints have odd denominators, so no endpoint equals a reachable value
  (`reach_ne_endpoint`, `endpoint_ne_zero`).
* A1: a separating `J_w` has an extreme point strictly between the states
  (`exists_frontier_between`); finitely many effective endpoints give finitely
  many left quotients (`regular_of_finite_effective`).
* B: `rho m (-b) = - rho m b` (`rho_neg`).
* C: the images of two states differ by at most `(m/2)^t` times the distance
  (`abs_walk_sub_le`); the one-sided counterexample is the card's
  `m = 3`, `C = 1`, `r = 2/5`, `r' = 3/10`, word `1`.
* D: certified chains of live words with separating suffixes, checked by
  kernel evaluation of a Boolean membership test (`chainOK`,
  `hasLiveClasses_of_chainOK`); `b = -1` follows from B.
* E: the period map is affine (`walk_eq`); the cycle word is the coding
  word (`walk_codingWord`), giving `r* = n0`; along `v^∞` the carry is
  `T^i(n0) - lam(prefix) n0` (`rNorm_perWord_eq`), and the sign of `rho`
  decides `lam < 1` (`b = +1`, sup the maximum cycle element) or `lam > 1`
  (`b = -1`, exit).
* Non-regularity (`m ∈ {3, 5}`): acceptance thresholds of suffix words
  (`HasThr`), the endpoint orbit with exact `m`-power denominators
  (`orbit_next`, `theta_infinite`), density of reachable live carries by a
  constructive pullback (`dense_aux`), and the Myhill-Nerode assembly
  (`many_classes`, `not_regular_one`).
-/
import Collatz.ModelsComputation.L128_CarryBoundedAtoms.Statement

namespace Collatz.L128

/-! Carry recursion, the affine form of the walk, and `W^(C)` membership -/

theorem rhoFrom_append (m : ℕ) (b : ℤ) (u w : List Bool) (i : ℕ) (c : ℤ) :
    rhoFrom m b i c (u ++ w) = rhoFrom m b (i + u.length) (rhoFrom m b i c u) w := by
  induction u generalizing i c with
  | nil => simp [rhoFrom]
  | cons a u ih =>
    simp only [List.cons_append, rhoFrom, ih, List.length_cons]
    rw [show i + (u.length + 1) = i + 1 + u.length by omega]

theorem rho_append_single (m : ℕ) (b : ℤ) (p : List Bool) (a : Bool) :
    rho m b (p ++ [a]) = if a then (m : ℤ) * rho m b p + b * 2 ^ p.length else rho m b p := by
  simp [rho, rhoFrom_append, rhoFrom]

theorem rNorm_nil (m : ℕ) (b : ℤ) : rNorm m b [] = 0 := by
  simp [rNorm, rho, rhoFrom]

theorem rNorm_append_single (m : ℕ) (b : ℤ) (p : List Bool) (a : Bool) :
    rNorm m b (p ++ [a]) = stepF m b a (rNorm m b p) := by
  cases a
  · simp only [rNorm, rho_append_single, stepF, List.length_append, List.length_singleton,
      Bool.false_eq_true, ite_false, pow_succ]
    field_simp
  · simp only [rNorm, rho_append_single, stepF, List.length_append, List.length_singleton,
      ite_true, pow_succ]
    push_cast
    field_simp

theorem walk_append (m : ℕ) (b : ℤ) (r : ℚ) (u w : List Bool) :
    walk m b r (u ++ w) = walk m b (walk m b r u) w := by
  simp [walk, List.foldl_append]

theorem walk_nil (m : ℕ) (b : ℤ) (r : ℚ) : walk m b r [] = r := rfl

theorem walk_single (m : ℕ) (b : ℤ) (r : ℚ) (a : Bool) : walk m b r [a] = stepF m b a r := rfl

theorem ones_append_single (w : List Bool) (a : Bool) :
    ones (w ++ [a]) = ones w + if a then 1 else 0 := by
  cases a <;> simp [ones, List.count_append]

theorem walk_eq (m : ℕ) (b : ℤ) (r : ℚ) (w : List Bool) :
    walk m b r w = (m : ℚ) ^ ones w / 2 ^ w.length * r + (rho m b w : ℚ) / 2 ^ w.length := by
  induction w using List.reverseRecOn with
  | nil => simp [walk_nil, ones, rho, rhoFrom]
  | append_singleton w a ih =>
    rw [walk_append, ih, walk_single, ones_append_single, rho_append_single]
    cases a
    · simp only [stepF, List.length_append, List.length_singleton, Bool.false_eq_true, ite_false,
        pow_succ, add_zero]
      field_simp
    · simp only [stepF, List.length_append, List.length_singleton, ite_true, pow_succ]
      push_cast
      field_simp
      ring

theorem rNorm_eq_walk (m : ℕ) (b : ℤ) (p : List Bool) : rNorm m b p = walk m b 0 p := by
  rw [walk_eq]; simp [rNorm]

theorem rNorm_append (m : ℕ) (b : ℤ) (p u : List Bool) :
    rNorm m b (p ++ u) = walk m b (rNorm m b p) u := by
  rw [rNorm_eq_walk, rNorm_eq_walk, walk_append]

theorem mem_W_def (m : ℕ) (b : ℤ) (C : ℕ) (p : List Bool) :
    p ∈ W m b C ↔ ∀ i ≤ p.length, |rho m b (p.take i)| ≤ (C : ℤ) * 2 ^ i :=
  Iff.rfl

theorem mem_W_iff (m : ℕ) (b : ℤ) (C : ℕ) (p : List Bool) :
    p ∈ W m b C ↔ ∀ i ≤ p.length, |rNorm m b (p.take i)| ≤ C := by
  rw [mem_W_def]
  refine forall_congr' fun i => imp_congr_right fun hi => ?_
  have hlen : (p.take i).length = i := by simp [List.length_take]; omega
  have hpos : (0 : ℚ) < 2 ^ i := by positivity
  rw [rNorm, hlen, abs_div, abs_of_pos hpos, div_le_iff₀ hpos]
  constructor
  · intro h; exact_mod_cast h
  · intro h; exact_mod_cast h

theorem mem_W_append (m : ℕ) (b : ℤ) (C : ℕ) (p s : List Bool) :
    p ++ s ∈ W m b C ↔ p ∈ W m b C ∧ LiveFrom m b C (rNorm m b p) s := by
  rw [mem_W_iff, mem_W_iff]
  constructor
  · intro h
    refine ⟨fun i hi => ?_, fun t ht => ?_⟩
    · have := h i (by simp; omega)
      rwa [List.take_append_of_le_length hi] at this
    · have := h (p.length + t) (by simp; omega)
      rwa [List.take_length_add_append, rNorm_append] at this
  · rintro ⟨hp, hs⟩ i hi
    by_cases hip : i ≤ p.length
    · rw [List.take_append_of_le_length hip]; exact hp i hip
    · obtain ⟨t, rfl⟩ : ∃ t, i = p.length + t := ⟨i - p.length, by omega⟩
      rw [List.take_length_add_append, rNorm_append]
      exact hs t (by simp at hi; omega)

/-! The sets `J_w` and the Nerode characterization -/

theorem mem_J_def (m : ℕ) (b : ℤ) (C : ℕ) (w : List Bool) (r : ℚ) :
    r ∈ J m b C w ↔
      ∀ t ≤ w.length, lowerEnd m b C (w.take t) ≤ r ∧ r ≤ upperEnd m b C (w.take t) :=
  Iff.rfl

theorem mem_J_iff {m : ℕ} (hm : 0 < m) (b : ℤ) (C : ℕ) (w : List Bool) (r : ℚ) :
    r ∈ J m b C w ↔ LiveFrom m b C r w := by
  rw [mem_J_def]
  unfold LiveFrom
  refine forall_congr' fun t => imp_congr_right fun ht => ?_
  have hlen : (w.take t).length = t := by simp; omega
  have hmh : (0 : ℚ) < (m : ℚ) ^ ones (w.take t) := by positivity
  have h2 : (0 : ℚ) < 2 ^ t := by positivity
  rw [walk_eq, abs_le, lowerEnd, upperEnd, hlen, div_le_iff₀ hmh, le_div_iff₀ hmh]
  have key : (m : ℚ) ^ ones (w.take t) / 2 ^ t * r + (rho m b (w.take t) : ℚ) / 2 ^ t
      = ((m : ℚ) ^ ones (w.take t) * r + rho m b (w.take t)) / 2 ^ t := by ring
  rw [key, le_div_iff₀ h2, div_le_iff₀ h2]
  constructor
  · rintro ⟨h1, h3⟩
    constructor <;> nlinarith
  · rintro ⟨h1, h3⟩
    constructor <;> nlinarith

theorem nerodeEquiv_iff {m : ℕ} (hm : 0 < m) (b : ℤ) (C : ℕ) {p q : List Bool}
    (hp : p ∈ W m b C) (hq : q ∈ W m b C) :
    NerodeEquiv m b C p q ↔
      ∀ w : List Bool, rNorm m b p ∈ J m b C w ↔ rNorm m b q ∈ J m b C w := by
  unfold NerodeEquiv
  refine forall_congr' fun s => ?_
  rw [mem_W_append, mem_W_append, mem_J_iff hm, mem_J_iff hm]
  simp [hp, hq]

/-! Endpoint arithmetic (A2) -/

theorem odd_cast_nat {m : ℕ} (hm : Odd m) : Odd (m : ℤ) := by
  rcases hm with ⟨k, rfl⟩; exact ⟨k, by push_cast; ring⟩

theorem odd_of_isRig {b : ℤ} (h : b = 1 ∨ b = -1) : Odd b := by
  rcases h with rfl | rfl
  · exact odd_one
  · exact ⟨-1, by norm_num⟩

theorem not_int_of_odd (z : ℤ) (n : ℕ) (hz : Odd z) (hn : 1 ≤ n) (q : ℤ) :
    (z : ℚ) / 2 ^ n ≠ q := by
  intro h
  obtain ⟨n', rfl⟩ : ∃ n', n = n' + 1 := ⟨n - 1, by omega⟩
  have h2 : (z : ℚ) = q * 2 ^ (n' + 1) := by
    field_simp at h; linarith
  have h3 : z = q * 2 ^ (n' + 1) := by exact_mod_cast h2
  exact (Int.not_even_iff_odd.mpr hz) ⟨q * 2 ^ n', by rw [h3]; ring⟩

theorem rNorm_cases {m : ℕ} {b : ℤ} (hm : Odd m) (hb : Odd b) (p : List Bool) :
    rNorm m b p = 0 ∨ ∃ (z : ℤ) (n : ℕ), Odd z ∧ 1 ≤ n ∧ rNorm m b p = z / 2 ^ n := by
  induction p using List.reverseRecOn with
  | nil => left; exact rNorm_nil m b
  | append_singleton p a ih =>
    rw [rNorm_append_single]
    rcases ih with h | ⟨z, n, hz, hn, h⟩
    · cases a
      · left; simp [stepF, h]
      · right
        refine ⟨b, 1, hb, le_rfl, ?_⟩
        simp [stepF, h]
    · cases a
      · right
        refine ⟨z, n + 1, hz, by omega, ?_⟩
        simp only [stepF, Bool.false_eq_true, ite_false, h]
        rw [pow_succ]; field_simp
      · right
        have hev : Even (b * 2 ^ n) :=
          (Int.even_pow.mpr ⟨even_two, by omega⟩).mul_left b
        refine ⟨(m : ℤ) * z + b * 2 ^ n, n + 1, ((odd_cast_nat hm).mul hz).add_even hev,
          by omega, ?_⟩
        simp only [stepF, ite_true, h]
        push_cast
        rw [pow_succ]; field_simp

theorem integer_reach_zero {m : ℕ} {b : ℤ} (hm : Odd m) (hb : Odd b) (p : List Bool) (z : ℤ)
    (h : rNorm m b p = z) : rNorm m b p = 0 := by
  rcases rNorm_cases hm hb p with h0 | ⟨z', n, hz', hn, h'⟩
  · exact h0
  · exact absurd (h'.symm.trans h) (not_int_of_odd z' n hz' hn z)

theorem endpoint_form {m : ℕ} {b : ℤ} {C : ℕ} {e : ℚ} (he : IsConstraintEndpoint m b C e) :
    ∃ (z : ℤ) (n : ℕ), e = z / (m : ℚ) ^ n := by
  obtain ⟨w, rfl | rfl⟩ := he
  · exact ⟨-(C : ℤ) * 2 ^ w.length - rho m b w, ones w, by simp [lowerEnd]⟩
  · exact ⟨(C : ℤ) * 2 ^ w.length - rho m b w, ones w, by simp [upperEnd]⟩

theorem endpoint_ne_zero {m : ℕ} {b : ℤ} {C : ℕ} (hm : Odd m) (hb : Odd b) (hC : 1 ≤ C) {e : ℚ}
    (he : IsConstraintEndpoint m b C e) : e ≠ 0 := by
  have hmh : ∀ n : ℕ, (m : ℚ) ^ n ≠ 0 := fun n => by
    have : 0 < m := hm.pos
    positivity
  have h2 : ∀ n : ℕ, (2 : ℚ) ^ n ≠ 0 := fun n => by positivity
  have hC' : (C : ℚ) ≠ 0 := by exact_mod_cast (by omega : C ≠ 0)
  obtain ⟨w, rfl | rfl⟩ := he
  · intro h0
    rw [lowerEnd, div_eq_zero_iff] at h0
    rcases h0 with h0 | h0
    · have : rNorm m b w = ((-(C : ℤ) : ℤ) : ℚ) := by
        rw [rNorm]; push_cast; field_simp; linarith
      have h3 := integer_reach_zero hm hb w _ this
      rw [this] at h3
      push_cast at h3
      exact hC' (by linarith)
    · exact hmh _ h0
  · intro h0
    rw [upperEnd, div_eq_zero_iff] at h0
    rcases h0 with h0 | h0
    · have : rNorm m b w = (((C : ℤ) : ℤ) : ℚ) := by
        rw [rNorm]; push_cast; field_simp; linarith
      have h3 := integer_reach_zero hm hb w _ this
      rw [this] at h3
      push_cast at h3
      exact hC' h3
    · exact hmh _ h0

theorem reach_ne_endpoint {m : ℕ} {b : ℤ} {C : ℕ} (hm : Odd m) (hb : Odd b) (hC : 1 ≤ C)
    (p : List Bool) {e : ℚ} (he : IsConstraintEndpoint m b C e) : rNorm m b p ≠ e := by
  intro h
  obtain ⟨z, n, hz⟩ := endpoint_form he
  rcases rNorm_cases hm hb p with h0 | ⟨z', n', hz', hn', h'⟩
  · exact endpoint_ne_zero hm hb hC he (h ▸ h0)
  · have hmn : (m : ℚ) ^ n ≠ 0 := by
      have : 0 < m := hm.pos
      positivity
    have h2n : (2 : ℚ) ^ n' ≠ 0 := by positivity
    rw [h', hz] at h
    rw [div_eq_div_iff h2n hmn] at h
    have h3 : z' * (m : ℤ) ^ n = z * 2 ^ n' := by exact_mod_cast h
    have hodd : Odd (z' * (m : ℤ) ^ n) := hz'.mul ((odd_cast_nat hm).pow)
    have hev : Even (z * 2 ^ n') := (Int.even_pow.mpr ⟨even_two, by omega⟩).mul_left z
    rw [h3] at hodd
    exact (Int.not_even_iff_odd.mpr hodd) hev

theorem endpointArithmetic_proof {m : ℕ} {b : ℤ} (hrig : IsRig m b) {C : ℕ} (hC : 1 ≤ C) :
    endpointArithmetic m b C := by
  obtain ⟨hm, -, hb⟩ := hrig
  have hb' := odd_of_isRig hb
  refine ⟨fun e he => endpoint_form he, fun p => ⟨rho m b p, p.length, rfl⟩,
    fun p z h => integer_reach_zero hm hb' p z h, fun e he => endpoint_ne_zero hm hb' hC he,
    fun p e he => reach_ne_endpoint hm hb' hC p he⟩

/-! The atom lemma (A1) -/

theorem exists_frontier_between {m : ℕ} {b : ℤ} {C : ℕ} (hm : Odd m) (hb : Odd b) (hC : 1 ≤ C)
    (w : List Bool) {p : List Bool} {r' : ℚ} (hr : rNorm m b p ∈ J m b C w)
    (hr' : r' ∉ J m b C w) :
    ∃ e ∈ frontier (J m b C w), min (rNorm m b p) r' < e ∧ e < max (rNorm m b p) r' := by
  have hne : ∀ t, lowerEnd m b C (w.take t) ≠ rNorm m b p ∧ upperEnd m b C (w.take t) ≠ rNorm m b p :=
    fun t => ⟨(reach_ne_endpoint hm hb hC p ⟨w.take t, Or.inl rfl⟩).symm,
      (reach_ne_endpoint hm hb hC p ⟨w.take t, Or.inr rfl⟩).symm⟩
  have hr0 := (mem_J_def m b C w _).mp hr
  have hne' : rNorm m b p ≠ r' := fun h => hr' (h ▸ hr)
  rcases lt_or_gt_of_ne hne' with hlt | hgt
  · obtain ⟨t0, ht0, hmin⟩ := Finset.exists_min_image (Finset.range (w.length + 1))
      (fun t => upperEnd m b C (w.take t)) ⟨0, by simp⟩
    have ht0' : t0 ≤ w.length := by simpa [Nat.lt_succ_iff] using ht0
    have hBJ : upperEnd m b C (w.take t0) ∈ J m b C w := by
      rw [mem_J_def]
      intro t ht
      exact ⟨le_trans (hr0 t ht).1 (hr0 t0 ht0').2, hmin t (by simp; omega)⟩
    have hsub : J m b C w ⊆ Set.Iic (upperEnd m b C (w.take t0)) := fun x hx =>
      ((mem_J_def m b C w x).mp hx t0 ht0').2
    have hlt' : upperEnd m b C (w.take t0) < r' := by
      by_contra hcon
      apply hr'
      rw [mem_J_def]
      intro t ht
      exact ⟨le_trans (hr0 t ht).1 hlt.le,
        le_trans (not_lt.mp hcon) (hmin t (by simp; omega))⟩
    refine ⟨upperEnd m b C (w.take t0), ⟨subset_closure hBJ, fun h => ?_⟩, ?_, ?_⟩
    · have := interior_mono hsub h
      rw [interior_Iic] at this
      simp at this
    · rw [min_eq_left hlt.le]
      exact lt_of_le_of_ne (hr0 t0 ht0').2 (hne t0).2.symm
    · rw [max_eq_right hlt.le]; exact hlt'
  · obtain ⟨t0, ht0, hmax⟩ := Finset.exists_max_image (Finset.range (w.length + 1))
      (fun t => lowerEnd m b C (w.take t)) ⟨0, by simp⟩
    have ht0' : t0 ≤ w.length := by simpa [Nat.lt_succ_iff] using ht0
    have hAJ : lowerEnd m b C (w.take t0) ∈ J m b C w := by
      rw [mem_J_def]
      intro t ht
      exact ⟨hmax t (by simp; omega), le_trans (hr0 t0 ht0').1 (hr0 t ht).2⟩
    have hsub : J m b C w ⊆ Set.Ici (lowerEnd m b C (w.take t0)) := fun x hx =>
      ((mem_J_def m b C w x).mp hx t0 ht0').1
    have hgt' : r' < lowerEnd m b C (w.take t0) := by
      by_contra hcon
      apply hr'
      rw [mem_J_def]
      intro t ht
      exact ⟨le_trans (hmax t (by simp; omega)) (not_lt.mp hcon),
        le_trans hgt.le (hr0 t ht).2⟩
    refine ⟨lowerEnd m b C (w.take t0), ⟨subset_closure hAJ, fun h => ?_⟩, ?_, ?_⟩
    · have := interior_mono hsub h
      rw [interior_Ici] at this
      simp at this
    · rw [min_eq_right hgt.le]; exact hgt'
    · rw [max_eq_left hgt.le]
      exact lt_of_le_of_ne (hr0 t0 ht0').1 (hne t0).1

theorem exists_frontier_between_live {m : ℕ} {b : ℤ} {C : ℕ} (hm : Odd m) (hb : Odd b)
    (hC : 1 ≤ C) {p q : List Bool} (w : List Bool)
    (hne : ¬ (rNorm m b p ∈ J m b C w ↔ rNorm m b q ∈ J m b C w)) :
    ∃ e ∈ frontier (J m b C w),
      min (rNorm m b p) (rNorm m b q) < e ∧ e < max (rNorm m b p) (rNorm m b q) := by
  by_cases hpJ : rNorm m b p ∈ J m b C w
  · have hqJ : rNorm m b q ∉ J m b C w := fun h => hne ⟨fun _ => h, fun _ => hpJ⟩
    exact exists_frontier_between hm hb hC w hpJ hqJ
  · have hqJ : rNorm m b q ∈ J m b C w := by
      by_contra h
      exact hne ⟨fun h' => absurd h' hpJ, fun h' => absurd h' h⟩
    obtain ⟨e, he, h1, h2⟩ := exists_frontier_between hm hb hC w hqJ hpJ
    exact ⟨e, he, by rwa [min_comm], by rwa [max_comm]⟩

theorem isEffective_of_between {m : ℕ} {b : ℤ} {C : ℕ} {p q : List Bool} (hp : p ∈ W m b C)
    (hq : q ∈ W m b C) {e : ℚ} (he : ∃ w, e ∈ frontier (J m b C w))
    (h1 : min (rNorm m b p) (rNorm m b q) < e) (h2 : e < max (rNorm m b p) (rNorm m b q)) :
    IsEffectiveEndpoint m b C e := by
  rcases le_total (rNorm m b p) (rNorm m b q) with h | h
  · rw [min_eq_left h] at h1
    rw [max_eq_right h] at h2
    exact ⟨he, ⟨p, hp, h1⟩, ⟨q, hq, h2⟩⟩
  · rw [min_eq_right h] at h1
    rw [max_eq_left h] at h2
    exact ⟨he, ⟨q, hq, h1⟩, ⟨p, hp, h2⟩⟩

theorem nerodeEquiv_of_no_endpoint {m : ℕ} {b : ℤ} {C : ℕ} (hm : Odd m) (hb : Odd b)
    (hC : 1 ≤ C) {p q : List Bool} (hp : p ∈ W m b C) (hq : q ∈ W m b C)
    (h : ∀ e, (∃ w, e ∈ frontier (J m b C w)) →
      ¬ (min (rNorm m b p) (rNorm m b q) < e ∧ e < max (rNorm m b p) (rNorm m b q))) :
    NerodeEquiv m b C p q := by
  rw [nerodeEquiv_iff hm.pos b C hp hq]
  intro w
  by_contra hne
  obtain ⟨e, he, h1, h2⟩ := exists_frontier_between_live hm hb hC w hne
  exact h e ⟨w, he⟩ ⟨h1, h2⟩

theorem leftQuotient_eq_zero_of_not_mem {m : ℕ} {b : ℤ} {C : ℕ} {p : List Bool}
    (hp : p ∉ W m b C) : (W m b C).leftQuotient p = 0 := by
  ext y
  rw [Language.mem_leftQuotient]
  constructor
  · intro h; exact absurd ((mem_W_append m b C p y).mp h).1 hp
  · intro h; exact absurd h (Language.notMem_zero y)

theorem leftQuotient_eq_of_nerodeEquiv {m : ℕ} {b : ℤ} {C : ℕ} {p q : List Bool}
    (h : NerodeEquiv m b C p q) : (W m b C).leftQuotient p = (W m b C).leftQuotient q := by
  ext y
  exact h y

theorem regular_of_finite_effective {m : ℕ} {b : ℤ} {C : ℕ} (hm : Odd m) (hb : Odd b)
    (hC : 1 ≤ C) (hfin : {e : ℚ | IsEffectiveEndpoint m b C e}.Finite) :
    (W m b C).IsRegular := by
  classical
  apply Language.IsRegular.of_finite_range_leftQuotient
  let F : Finset ℚ := hfin.toFinset
  let ψ : List Bool → Finset ℚ := fun p => F.filter (· < rNorm m b p)
  have hψ : ∀ {p q : List Bool}, p ∈ W m b C → q ∈ W m b C → ψ p = ψ q →
      NerodeEquiv m b C p q := by
    intro p q hp hq hpq
    apply nerodeEquiv_of_no_endpoint hm hb hC hp hq
    intro e he ⟨h1, h2⟩
    have heff := isEffective_of_between hp hq he h1 h2
    have heF : e ∈ F := hfin.mem_toFinset.mpr heff
    rcases le_total (rNorm m b p) (rNorm m b q) with h | h
    · rw [min_eq_left h] at h1
      rw [max_eq_right h] at h2
      have : e ∈ ψ q := Finset.mem_filter.mpr ⟨heF, h2⟩
      rw [← hpq] at this
      exact absurd (Finset.mem_filter.mp this).2 (not_lt.mpr h1.le)
    · rw [min_eq_right h] at h1
      rw [max_eq_left h] at h2
      have : e ∈ ψ p := Finset.mem_filter.mpr ⟨heF, h2⟩
      rw [hpq] at this
      exact absurd (Finset.mem_filter.mp this).2 (not_lt.mpr h1.le)
  let Φ : Finset ℚ → Language Bool := fun X =>
    if h : ∃ p ∈ W m b C, ψ p = X then (W m b C).leftQuotient (Classical.choose h) else 0
  have hfin' : (insert (0 : Language Bool) (Φ '' ↑F.powerset)).Finite :=
    (F.powerset.finite_toSet.image Φ).insert 0
  refine hfin'.subset ?_
  rintro _ ⟨p, rfl⟩
  by_cases hp : p ∈ W m b C
  · right
    have hex : ∃ p' ∈ W m b C, ψ p' = ψ p := ⟨p, hp, rfl⟩
    refine ⟨ψ p, Finset.mem_coe.mpr (Finset.mem_powerset.mpr (Finset.filter_subset _ _)), ?_⟩
    simp only [Φ, hex, ↓reduceDIte]
    obtain ⟨hp', hψ'⟩ := Classical.choose_spec hex
    exact leftQuotient_eq_of_nerodeEquiv (hψ hp' hp hψ')
  · left
    exact leftQuotient_eq_zero_of_not_mem hp

theorem atomLemma_proof {m : ℕ} {b : ℤ} (hrig : IsRig m b) {C : ℕ} (hC : 1 ≤ C) :
    atomLemma m b C := by
  obtain ⟨hm, -, hb⟩ := hrig
  have hb' := odd_of_isRig hb
  refine ⟨fun p hp q hq => nerodeEquiv_iff hm.pos b C hp hq, ?_, ?_,
    regular_of_finite_effective hm hb' hC⟩
  · intro p _ q _ w hne
    exact exists_frontier_between_live hm hb' hC w hne
  · intro p hp q hq h
    exact nerodeEquiv_of_no_endpoint hm hb' hC hp hq fun e ⟨w, he⟩ => h w e he

/-! Negation invariance (B) -/

theorem rho_neg (m : ℕ) (b : ℤ) (p : List Bool) : rho m (-b) p = - rho m b p := by
  induction p using List.reverseRecOn with
  | nil => simp [rho, rhoFrom]
  | append_singleton p a ih =>
    rw [rho_append_single, rho_append_single, ih]
    cases a
    · simp
    · simp; ring

theorem negationInvariance_proof (m : ℕ) (b : ℤ) (C : ℕ) : negationInvariance m b C := by
  ext p
  rw [mem_W_def, mem_W_def]
  simp only [rho_neg, abs_neg]

/-! The two-sided margin lemma (C) and the refuted one-sided form -/

theorem abs_walk_sub_le (m : ℕ) (b : ℤ) (hm : 1 ≤ m) (r r' : ℚ) (u : List Bool) :
    |walk m b r u - walk m b r' u| ≤ ((m : ℚ) / 2) ^ u.length * |r - r'| := by
  rw [walk_eq, walk_eq]
  have hA : (0 : ℚ) < (m : ℚ) ^ ones u / 2 ^ u.length := by
    have : (0 : ℚ) < m := by exact_mod_cast hm
    positivity
  have e1 : (m : ℚ) ^ ones u / 2 ^ u.length * r + (rho m b u : ℚ) / 2 ^ u.length -
      ((m : ℚ) ^ ones u / 2 ^ u.length * r' + (rho m b u : ℚ) / 2 ^ u.length) =
      (m : ℚ) ^ ones u / 2 ^ u.length * (r - r') := by ring
  rw [e1, abs_mul, abs_of_pos hA]
  refine mul_le_mul_of_nonneg_right ?_ (abs_nonneg _)
  rw [div_pow]
  have h2 : (0 : ℚ) < 2 ^ u.length := by positivity
  refine div_le_div_of_nonneg_right ?_ h2.le
  exact pow_le_pow_right₀ (by exact_mod_cast hm) (by simpa [ones] using List.count_le_length)

theorem marginLemma_proof {m : ℕ} {b : ℤ} (hrig : IsRig m b) (C : ℕ) : marginLemma m b C := by
  have hm1 : 1 ≤ m := by have := hrig.2.1; omega
  intro r r' k hr hr' _ hk hmar w hw
  unfold LiveFrom
  refine forall_congr' fun t => imp_congr_right fun ht => ?_
  rcases Nat.eq_zero_or_pos t with rfl | ht0
  · simp only [List.take_zero, walk_nil]
    exact ⟨fun _ => hr', fun _ => hr⟩
  · have hlen : (w.take t).length = t := by simp; omega
    have hM := hmar (w.take t) (by omega) (by omega)
    have hd := abs_walk_sub_le m b hm1 r r' (w.take t)
    have hxy := abs_abs_sub_abs_le_abs_sub (walk m b r (w.take t)) (walk m b r' (w.take t))
    obtain ⟨hx1, hx2⟩ := abs_le.mp hxy
    have hd0 := abs_nonneg (walk m b r (w.take t) - walk m b r' (w.take t))
    rcases lt_abs.mp hM with h | h
    · constructor
      · intro h1; linarith
      · intro h1; linarith
    · constructor
      · intro h1; linarith
      · intro h1; linarith

theorem oneSidedMarginForm_false : ¬ oneSidedMarginForm := by
  intro h
  have hrig : IsRig 3 1 := ⟨⟨1, by norm_num⟩, le_rfl, Or.inl rfl⟩
  have hmar : ∀ w : List Bool, 1 ≤ w.length → w.length ≤ 1 →
      |walk 3 1 (2 / 5 : ℚ) w| ≤ ((1 : ℕ) : ℚ) →
        (((3 : ℕ) : ℚ) / 2) ^ w.length * |(2 / 5 : ℚ) - 3 / 10| <
          ((1 : ℕ) : ℚ) - |walk 3 1 (2 / 5 : ℚ) w| := by
    intro w h1 h2 h3
    obtain ⟨a, rfl⟩ := List.length_eq_one_iff.mp (le_antisymm h2 h1)
    cases a
    · simp [walk, stepF] at h3 ⊢
      norm_num [abs_of_pos]
    · simp [walk, stepF] at h3
      norm_num [abs_of_pos] at h3
  have key := h 3 1 1 hrig le_rfl (2 / 5) (3 / 10) 1 (by norm_num [abs_of_pos])
    (by norm_num [abs_of_pos]) (by norm_num) le_rfl hmar [true] le_rfl
  have hl : LiveFrom 3 1 1 (3 / 10 : ℚ) [true] := by
    intro t ht
    have ht' : t ≤ 1 := by simpa using ht
    interval_cases t
    · norm_num [walk, abs_of_pos]
    · norm_num [walk, stepF, abs_of_pos]
  have := key.mpr hl 1 le_rfl
  norm_num [walk, stepF, abs_of_pos] at this

/-! Certified Nerode lower bounds (D) -/

/-- Words from `0/1` lists (`0` is the letter 0, anything else the letter 1). -/
def bw (l : List ℕ) : List Bool :=
  l.map (· != 0)

/-- The Boolean test of membership in `W^(C)`. -/
def wBool (m : ℕ) (b : ℤ) (C : ℕ) (p : List Bool) : Bool :=
  (List.range (p.length + 1)).all fun i =>
    decide ((rho m b (p.take i)).natAbs ≤ C * 2 ^ i)

theorem wBool_iff (m : ℕ) (b : ℤ) (C : ℕ) (p : List Bool) :
    wBool m b C p = true ↔ p ∈ W m b C := by
  rw [mem_W_def, wBool, List.all_eq_true]
  refine ⟨fun h i hi => ?_, fun h i hi => ?_⟩
  · have := h i (List.mem_range.mpr (by omega))
    rw [decide_eq_true_iff] at this
    rw [Int.abs_eq_natAbs]
    exact_mod_cast this
  · have := h i (by simpa [Nat.lt_succ_iff] using hi)
    rw [Int.abs_eq_natAbs] at this
    rw [decide_eq_true_iff]
    exact_mod_cast this

/-- The checker of a certified chain: every chain word is live and every pair of
chain words is separated by some word of the list `seps`. -/
def chainOK (m : ℕ) (b : ℤ) (C : ℕ) (words seps : List (List Bool)) : Bool :=
  (words.all fun p => wBool m b C p) &&
    (List.range words.length).all fun i => (List.range words.length).all fun j =>
      !decide (i < j) || seps.any fun s =>
        wBool m b C (words.getD i [] ++ s) != wBool m b C (words.getD j [] ++ s)

theorem hasLiveClasses_of_chainOK (m : ℕ) (b : ℤ) (C K : ℕ) (words seps : List (List Bool))
    (hK : words.length = K) (h : chainOK m b C words seps = true) :
    HasLiveClasses m b C K := by
  simp only [chainOK, Bool.and_eq_true, List.all_eq_true, List.mem_range] at h
  obtain ⟨hlive, hpair⟩ := h
  have hsep : ∀ i j, i < j → j < K → ¬ NerodeEquiv m b C (words.getD i []) (words.getD j []) := by
    intro i j hij hjK hN
    have := hpair i (by omega) j (by omega)
    simp only [hij, decide_true, Bool.not_true, Bool.false_or, List.any_eq_true] at this
    obtain ⟨s, -, hs⟩ := this
    have hiff := hN s
    rw [← wBool_iff, ← wBool_iff] at hiff
    revert hs hiff
    cases wBool m b C (words.getD i [] ++ s) <;> cases wBool m b C (words.getD j [] ++ s) <;>
      simp
  refine ⟨fun i => words.getD i [], fun i => ?_, fun i j hij hN => ?_⟩
  · have hi : (i : ℕ) < words.length := by omega
    have := hlive (words.getD i []) (by rw [List.getD_eq_getElem _ _ hi]; exact List.getElem_mem hi)
    exact (wBool_iff m b C _).mp this
  · rcases lt_or_gt_of_ne (fun h => hij (Fin.ext h) : (i : ℕ) ≠ j) with h | h
    · exact hsep i j h j.2 hN
    · exact hsep j i h i.2 (fun s => (hN s).symm)

def certWords_3_1_1 : List (List ℕ) :=
  [[], [1], [1,0], [1,0,0], [1,0,1], [1,0,0,0], [1,0,1,0], [1,0,0,0,0], [1,0,0,0,1],
    [1,0,0,1,0], [1,0,1,0,0], [1,0,0,0,0,0], [1,0,0,0,1,0], [1,0,1,0,0,0], [1,0,0,0,1,0,1]]

def certSeps_3_1_1 : List (List ℕ) :=
  [[1], [0,1], [1,0,1], [0,1,0,1], [0,0,1,0,1], [0,0,0,1,0,1], [1,0,0,0,1,0,1],
    [0,1,0,0,0,1,0,1], [1,0,1,0,0,0,1,0,1], [0,1,0,1,0,0,0,1,0,1], [0,0,1,0,1,0,0,0,1,0,1],
    [0,0,0,1,0,1,0,0,0,1,0,1], [0,0,0,0,1,0,1,0,0,0,1,0,1], [0,0,0,0,0,1,0,1,0,0,0,1,0,1]]

def certWords_3_1_2 : List (List ℕ) :=
  [[], [1], [1,0], [1,1], [1,0,0], [1,0,1], [1,1,0], [1,0,0,0], [1,0,0,1], [1,0,1,0], [1,0,1,1],
    [1,1,0,0], [1,1,0,1], [1,0,0,0,0], [1,0,0,1,0], [1,0,0,1,1], [1,0,1,0,0], [1,0,1,0,1],
    [1,0,1,1,0], [1,1,0,0,0], [1,1,0,0,1], [1,1,0,1,0], [1,0,0,0,0,0], [1,0,0,0,0,1],
    [1,0,0,1,0,0], [1,0,0,1,0,1], [1,0,0,1,1,0], [1,0,1,0,0,0], [1,0,1,0,0,1], [1,0,1,0,1,0],
    [1,0,1,1,0,0], [1,1,0,1,0,0], [1,0,0,0,0,1,0], [1,0,0,1,1,0,1], [1,0,1,0,0,0,0],
    [1,0,1,0,0,1,0], [1,0,1,0,0,1,1], [1,0,1,1,0,0,0], [1,1,0,0,0,0,0], [1,1,0,1,0,0,1],
    [1,0,1,0,0,1,0,0]]

def certSeps_3_1_2 : List (List ℕ) :=
  [[1], [0,1,1], [0,0,1,1], [0,1,0,1,1], [1,0,0,1,1], [0,0,1,0,1,1], [0,1,0,0,1,1],
    [1,1,0,0,1,1], [0,0,0,1,0,1,1], [0,1,1,0,0,1,1], [1,0,1,0,0,1,1], [0,0,0,0,1,0,1,1],
    [0,0,1,1,0,0,1,1], [0,1,0,1,0,0,1,1], [1,0,0,0,1,0,1,1], [0,0,0,1,1,0,0,1,1],
    [0,0,1,0,1,0,0,1,1], [0,1,0,0,0,1,0,1,1], [1,0,1,0,1,0,0,1,1], [0,0,0,0,1,1,0,0,1,1],
    [0,0,1,0,0,0,1,0,1,1], [0,1,0,1,0,1,0,0,1,1], [1,0,0,1,0,1,0,0,1,1], [1,0,1,0,0,0,1,0,1,1],
    [1,1,0,0,0,0,1,0,1,1], [0,0,0,0,0,1,1,0,0,1,1], [0,0,1,0,1,0,1,0,0,1,1],
    [0,1,0,0,1,0,1,0,0,1,1], [0,1,0,1,0,0,0,1,0,1,1], [0,1,1,0,0,0,0,1,0,1,1],
    [1,0,0,0,0,1,1,0,0,1,1], [1,0,0,1,0,0,0,1,0,1,1], [1,1,0,0,1,0,1,0,0,1,1],
    [0,0,0,1,0,1,0,1,0,0,1,1], [0,0,1,0,1,0,0,0,1,0,1,1], [0,0,1,1,0,0,0,0,1,0,1,1],
    [0,1,0,0,0,0,1,1,0,0,1,1], [0,1,0,0,1,0,0,0,1,0,1,1], [0,1,1,0,0,1,0,1,0,0,1,1],
    [1,1,0,1,0,0,0,0,1,0,1,1]]

def certWords_3_1_4 : List (List ℕ) :=
  [[], [1], [1,0], [1,1], [1,0,0], [1,0,1], [1,1,0], [1,1,1], [1,0,0,0], [1,0,0,1], [1,0,1,0],
    [1,0,1,1], [1,1,0,0], [1,1,0,1], [1,1,1,0], [1,0,0,0,0], [1,0,0,0,1], [1,0,0,1,0],
    [1,0,1,0,1], [1,0,1,1,1], [1,1,0,0,0], [1,1,0,0,1], [1,1,0,1,1], [1,1,1,0,1], [1,0,0,0,1,0],
    [1,0,0,0,1,1], [1,0,0,1,0,1], [1,0,0,1,1,1], [1,0,1,0,1,1], [1,0,1,1,0,0], [1,1,0,0,0,0],
    [1,1,0,0,1,0], [1,1,0,0,1,1], [1,1,1,0,1,1], [1,0,0,0,1,0,1], [1,0,0,0,1,1,1],
    [1,0,0,1,1,0,0], [1,0,1,0,1,1,1], [1,1,0,0,0,0,1], [1,1,0,0,1,0,1], [1,0,0,0,1,0,1,0]]

def certSeps_3_1_4 : List (List ℕ) :=
  [[1,1,1], [0,1,1,1], [0,0,1,1,1], [0,1,0,1,1], [1,0,1,1,1], [1,1,0,1,1], [0,0,0,1,1,1],
    [0,1,0,1,1,1], [0,1,1,0,1,1], [1,0,1,0,1,1], [1,1,1,0,1,1], [0,0,1,0,1,1,1],
    [0,0,1,1,0,1,1], [0,1,0,1,0,1,1], [0,1,1,1,0,1,1], [1,0,0,0,1,1,1], [1,0,1,1,0,1,1],
    [0,0,0,1,0,1,1,1], [0,0,1,0,0,1,1,1], [0,0,1,1,1,0,1,1], [0,1,0,1,1,0,1,1],
    [0,1,1,0,0,1,1,1], [1,0,0,1,0,1,1,1], [1,0,1,0,0,1,1,1], [1,1,0,0,0,1,1,1],
    [0,0,0,1,1,1,0,1,1], [0,0,1,0,1,0,1,1,1], [0,0,1,0,1,1,0,1,1], [0,0,1,1,0,0,1,1,1],
    [0,1,0,0,1,0,1,1,1], [0,1,0,1,0,1,0,1,1], [0,1,1,0,0,0,1,1,1], [0,1,1,1,0,1,0,1,1],
    [1,0,0,0,1,0,1,1,1], [1,0,1,1,0,0,1,1,1], [1,0,1,1,0,1,0,1,1], [1,1,0,0,1,1,0,1,1],
    [1,1,0,1,0,0,1,1,1], [1,1,0,1,0,1,0,1,1], [1,1,1,0,0,0,1,1,1]]

def certWords_5_1_1 : List (List ℕ) :=
  [[], [1], [1,0], [1,0,0], [1,0,0,1], [1,0,0,1,0], [1,0,0,1,0,0], [1,0,0,1,0,0,0],
    [1,0,0,1,0,0,0,1], [1,0,0,1,0,0,0,1,0], [1,0,0,1,0,0,0,1,0,0], [1,0,0,1,0,0,0,1,0,0,1],
    [1,0,0,0,1,0,0,1,0,0,0,1], [1,0,0,0,1,0,0,1,0,0,0,1,0], [1,0,0,0,1,0,0,1,0,0,0,1,0,0]]

def certSeps_5_1_1 : List (List ℕ) :=
  [[1], [0,1], [0,0,1], [1,0,0,1], [0,1,0,0,1], [0,0,1,0,0,1], [0,0,0,1,0,0,1],
    [1,0,0,0,1,0,0,1], [0,1,0,0,0,1,0,0,1], [0,0,1,0,0,0,1,0,0,1], [1,0,0,1,0,0,0,1,0,0,1],
    [0,1,0,0,1,0,0,0,1,0,0,1], [0,0,1,0,0,1,0,0,0,1,0,0,1], [0,0,0,1,0,0,1,0,0,0,1,0,0,1]]

def certWords_5_1_2 : List (List ℕ) :=
  [[], [1], [1,0], [1,1], [1,0,0], [1,0,1], [1,1,0], [1,0,0,0], [1,0,1,0], [1,1,0,0],
    [1,0,0,0,0], [1,0,0,0,1], [1,0,0,1,0], [1,0,1,0,0], [1,0,1,0,1], [1,1,0,0,0], [1,0,0,0,1,0],
    [1,0,0,1,0,0], [1,0,0,1,0,1], [1,0,1,0,0,1], [1,0,1,0,1,0], [1,1,0,0,0,0], [1,1,0,0,0,1],
    [1,0,0,0,1,0,0], [1,0,0,1,0,0,0], [1,0,1,0,0,1,0], [1,0,1,0,1,0,0], [1,1,0,0,0,0,0],
    [1,1,0,0,0,0,1], [1,0,0,0,1,0,0,0], [1,0,1,0,0,1,0,0], [1,0,1,0,1,0,0,0], [1,1,0,0,0,0,0,1],
    [1,1,0,0,0,0,1,0], [1,0,0,0,1,0,0,0,0], [1,0,1,0,0,0,1,0,1], [1,0,1,0,0,1,0,0,1],
    [1,1,0,0,0,0,0,1,0], [1,1,0,0,0,0,1,0,0], [1,0,1,0,0,1,0,0,0,0], [1,1,0,0,0,0,0,1,0,0]]

def certSeps_5_1_2 : List (List ℕ) :=
  [[0,1], [1,1], [0,1,1], [1,0,1], [0,0,1,1], [0,1,0,1], [0,0,0,1,1], [0,0,1,0,1], [1,0,1,0,1],
    [0,0,0,0,1,1], [0,1,0,1,0,1], [1,0,0,1,0,1], [0,0,0,0,0,1,1], [0,0,1,0,1,0,1],
    [0,1,0,0,1,0,1], [1,0,0,0,0,1,1], [0,0,0,1,0,1,0,1], [0,0,1,0,0,1,0,1], [0,1,0,0,0,0,1,1],
    [1,0,0,0,0,0,1,1], [0,0,0,0,1,0,1,0,1], [0,0,1,0,0,0,0,1,1], [0,1,0,0,0,0,0,1,1],
    [0,0,0,0,0,1,0,1,0,1], [0,0,0,1,0,0,0,0,1,1], [0,0,1,0,0,0,0,0,1,1], [0,1,0,0,1,0,0,1,0,1],
    [0,0,0,0,0,0,1,0,1,0,1], [0,0,0,0,1,0,0,0,0,1,1], [0,0,1,0,0,1,0,0,1,0,1],
    [1,0,0,0,0,0,1,0,1,0,1], [1,0,0,1,0,0,0,0,0,1,1], [0,0,0,0,0,1,0,0,0,0,1,1],
    [0,0,0,1,0,0,1,0,0,1,0,1], [0,0,1,0,1,0,0,0,0,0,1,1], [0,1,0,0,0,0,0,1,0,1,0,1],
    [0,1,0,0,1,0,0,0,0,0,1,1], [0,1,1,0,0,0,1,0,0,1,0,1], [1,0,0,0,0,0,0,1,0,1,0,1],
    [1,0,0,0,0,1,0,0,0,0,1,1]]

def certWords_5_1_4 : List (List ℕ) :=
  [[], [1], [1,0], [1,1], [1,0,0], [1,0,1], [1,1,0], [1,0,0,0], [1,0,0,1], [1,0,1,0], [1,0,1,1],
    [1,1,0,0], [1,1,0,1], [1,0,0,0,0], [1,0,0,0,1], [1,0,0,1,1], [1,0,1,0,1], [1,1,0,0,0],
    [1,1,0,1,0], [1,0,0,0,0,0], [1,0,0,0,1,0], [1,0,1,0,0,0], [1,0,1,0,1,0], [1,1,0,1,0,0],
    [1,1,0,1,0,1], [1,0,0,0,0,0,1], [1,0,1,0,0,0,0], [1,0,1,0,1,0,1], [1,1,0,0,1,0,0],
    [1,0,0,0,0,0,1,1], [1,0,0,0,1,0,0,0], [1,0,0,0,1,0,1,1], [1,0,1,0,0,0,0,1],
    [1,0,1,0,1,0,1,0], [1,1,0,0,1,0,0,0], [1,0,0,0,0,0,1,1,0], [1,0,0,0,1,0,0,0,1],
    [1,0,0,0,1,0,0,1,1], [1,0,1,0,0,0,0,1,0], [1,0,1,0,1,0,1,0,0], [1,1,0,0,1,0,0,0,0]]

def certSeps_5_1_4 : List (List ℕ) :=
  [[0,1,1], [1,0,1], [0,1,0,1], [1,0,1,1], [0,0,0,1,1], [0,0,1,0,1], [0,1,0,1,1], [0,1,1,0,1],
    [1,0,1,0,1], [0,0,1,0,1,1], [0,0,1,1,0,1], [0,1,0,0,1,1], [0,1,0,1,0,1], [1,0,0,0,1,1],
    [1,0,0,1,0,1], [1,1,0,1,0,1], [0,0,0,1,0,1,1], [0,0,1,0,0,1,1], [0,0,1,0,1,0,1],
    [0,1,0,0,0,1,1], [0,1,0,0,1,0,1], [0,1,1,0,1,0,1], [1,0,0,1,1,0,1], [1,0,1,0,0,1,1],
    [1,0,1,0,1,0,1], [1,1,0,0,1,0,1], [0,0,0,0,1,0,1,1], [0,0,0,0,1,1,0,1], [0,0,0,1,0,0,1,1],
    [0,0,1,0,0,0,1,1], [0,0,1,1,0,1,0,1], [0,1,0,0,1,1,0,1], [0,1,0,1,0,0,1,1],
    [0,1,0,1,0,1,0,1], [0,1,1,0,0,1,0,1], [1,0,0,0,1,0,1,1], [1,0,0,1,0,0,1,1],
    [1,0,0,1,0,1,0,1], [1,0,1,0,0,0,1,1], [1,0,1,0,0,1,0,1]]

theorem classes_3_1_1 : HasLiveClasses 3 1 1 15 :=
  hasLiveClasses_of_chainOK 3 1 1 15 (certWords_3_1_1.map bw) (certSeps_3_1_1.map bw) (by decide)
    (by decide +kernel)

theorem classes_3_1_2 : HasLiveClasses 3 1 2 41 :=
  hasLiveClasses_of_chainOK 3 1 2 41 (certWords_3_1_2.map bw) (certSeps_3_1_2.map bw) (by decide)
    (by decide +kernel)

theorem classes_3_1_4 : HasLiveClasses 3 1 4 41 :=
  hasLiveClasses_of_chainOK 3 1 4 41 (certWords_3_1_4.map bw) (certSeps_3_1_4.map bw) (by decide)
    (by decide +kernel)

theorem classes_5_1_1 : HasLiveClasses 5 1 1 15 :=
  hasLiveClasses_of_chainOK 5 1 1 15 (certWords_5_1_1.map bw) (certSeps_5_1_1.map bw) (by decide)
    (by decide +kernel)

theorem classes_5_1_2 : HasLiveClasses 5 1 2 41 :=
  hasLiveClasses_of_chainOK 5 1 2 41 (certWords_5_1_2.map bw) (certSeps_5_1_2.map bw) (by decide)
    (by decide +kernel)

theorem classes_5_1_4 : HasLiveClasses 5 1 4 41 :=
  hasLiveClasses_of_chainOK 5 1 4 41 (certWords_5_1_4.map bw) (certSeps_5_1_4.map bw) (by decide)
    (by decide +kernel)

theorem hasLiveClasses_neg (m : ℕ) (C K : ℕ) (h : HasLiveClasses m 1 C K) :
    HasLiveClasses m (-1) C K := by
  have hW := negationInvariance_proof m 1 C
  unfold negationInvariance at hW
  unfold HasLiveClasses NerodeEquiv at h ⊢
  rw [hW]
  exact h

theorem nerodeLowerBounds_proof : nerodeLowerBounds := by
  intro m b C hcell
  rcases hcell with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
  · refine ⟨fun h => ?_, fun h => ?_⟩
    · subst h; exact classes_3_1_1
    · rcases h with rfl | rfl
      · exact classes_3_1_2
      · exact classes_3_1_4
  · refine ⟨fun h => ?_, fun h => ?_⟩
    · subst h; exact hasLiveClasses_neg 3 1 15 classes_3_1_1
    · rcases h with rfl | rfl
      · exact hasLiveClasses_neg 3 2 41 classes_3_1_2
      · exact hasLiveClasses_neg 3 4 41 classes_3_1_4
  · refine ⟨fun h => ?_, fun h => ?_⟩
    · subst h; exact classes_5_1_1
    · rcases h with rfl | rfl
      · exact classes_5_1_2
      · exact classes_5_1_4

/-! The period map (E) -/

theorem two_pow_sub_ne_zero {m : ℕ} (hm : Odd m) {v : List Bool} (hv : v ≠ []) :
    (2 : ℚ) ^ v.length - (m : ℚ) ^ ones v ≠ 0 := by
  intro h
  have h1 : (m : ℚ) ^ ones v = 2 ^ v.length := by linarith
  have h2 : m ^ ones v = 2 ^ v.length := by exact_mod_cast h1
  have hk : v.length ≠ 0 := fun h0 => hv (List.length_eq_zero_iff.mp h0)
  have h3 : Odd (m ^ ones v) := hm.pow
  rw [h2] at h3
  exact (Nat.not_even_iff_odd.mpr h3) ((Nat.even_pow.mpr ⟨even_two, hk⟩))

theorem periodMapLaw_proof {m : ℕ} {b : ℤ} (hrig : IsRig m b) : periodMapLaw m b := by
  obtain ⟨hm, -, hb⟩ := hrig
  intro v hv
  have hne := two_pow_sub_ne_zero hm hv
  have h2 : (0 : ℚ) < 2 ^ v.length := by positivity
  refine ⟨fun r => walk_eq m b r v, ?_, fun r => ?_⟩
  · intro h
    apply hne
    have h1 : (m : ℚ) ^ ones v = 2 ^ v.length := by
      unfold lam at h
      rw [div_eq_one_iff_eq h2.ne'] at h
      exact h
    linarith
  · rw [walk_eq, fixedPoint, eq_div_iff hne]
    constructor
    · intro h
      field_simp at h
      linarith
    · intro h
      field_simp
      linarith

theorem lam_append (m : ℕ) (u w : List Bool) : lam m (u ++ w) = lam m u * lam m w := by
  unfold lam ones
  rw [List.count_append, List.length_append, pow_add, pow_add]
  field_simp

theorem lam_flatten_replicate (m : ℕ) (v : List Bool) (t : ℕ) :
    lam m (List.replicate t v).flatten = lam m v ^ t := by
  induction t with
  | zero => simp [lam, ones]
  | succ t ih => rw [List.replicate_succ, List.flatten_cons, lam_append, ih, pow_succ']

theorem walk_flatten_replicate (m : ℕ) (b : ℤ) (v : List Bool) (r : ℚ) (h : walk m b r v = r)
    (t : ℕ) : walk m b r (List.replicate t v).flatten = r := by
  induction t with
  | zero => simp [walk_nil]
  | succ t ih => rw [List.replicate_succ, List.flatten_cons, walk_append, h, ih]

theorem length_flatten_replicate (v : List Bool) (t : ℕ) :
    (List.replicate t v).flatten.length = t * v.length := by
  induction t with
  | zero => simp
  | succ t ih => rw [List.replicate_succ, List.flatten_cons, List.length_append, ih]; ring

theorem cast_shortcut {m : ℕ} {b : ℤ} (hm : Odd m) (hb : Odd b) (x : ℤ) :
    ((shortcut m b x : ℤ) : ℚ) = stepF m b (decide (Odd x)) (x : ℚ) := by
  unfold shortcut
  by_cases hx : Even x
  · have hx' : ¬ Odd x := Int.not_odd_iff_even.mpr hx
    simp only [hx, hx', ite_true, decide_false, stepF, Bool.false_eq_true, ite_false]
    obtain ⟨y, rfl⟩ := hx
    have : (y + y) / 2 = y := by omega
    rw [this]
    push_cast
    ring
  · have hx' : Odd x := Int.not_even_iff_odd.mp hx
    simp only [hx, hx', ite_false, decide_true, stepF, ite_true]
    obtain ⟨y, hy⟩ : Even ((m : ℤ) * x + b) := (odd_cast_nat hm |>.mul hx').add_odd hb
    have : ((m : ℤ) * x + b) / 2 = y := by omega
    rw [this]
    have hyq : ((m : ℚ) * x + b) = y + y := by exact_mod_cast hy
    rw [hyq]
    ring

theorem length_codingWord (m : ℕ) (b : ℤ) (n0 : ℤ) (k : ℕ) : (codingWord m b n0 k).length = k := by
  simp [codingWord]

theorem codingWord_succ (m : ℕ) (b : ℤ) (n0 : ℤ) (s : ℕ) :
    codingWord m b n0 (s + 1) =
      codingWord m b n0 s ++ [decide (Odd ((shortcut m b)^[s] n0))] := by
  simp [codingWord, List.range_succ]

theorem walk_codingWord {m : ℕ} {b : ℤ} (hm : Odd m) (hb : Odd b) (n0 : ℤ) (s : ℕ) :
    walk m b (n0 : ℚ) (codingWord m b n0 s) = (((shortcut m b)^[s] n0 : ℤ) : ℚ) := by
  induction s with
  | zero => simp [codingWord, walk_nil]
  | succ s ih =>
    rw [codingWord_succ, walk_append, ih, walk_single, ← cast_shortcut hm hb,
      Function.iterate_succ_apply']

theorem codingWord_take (m : ℕ) (b : ℤ) (n0 : ℤ) {s k : ℕ} (h : s ≤ k) :
    (codingWord m b n0 k).take s = codingWord m b n0 s := by
  unfold codingWord
  rw [← List.map_take, List.take_range, Nat.min_eq_left h]

theorem cycleElementIdentity_proof {m : ℕ} {b : ℤ} (hrig : IsRig m b) :
    cycleElementIdentity m b := by
  obtain ⟨hm, h3, hb⟩ := hrig
  have hb' := odd_of_isRig hb
  intro n0 k hk hcyc
  have hv : codingWord m b n0 k ≠ [] := by
    intro h
    have := length_codingWord m b n0 k
    rw [h] at this
    simp at this
    omega
  have hw := walk_codingWord hm hb' n0 k
  rw [hcyc] at hw
  have := ((periodMapLaw_proof ⟨hm, h3, hb⟩ _ hv).2.2 (n0 : ℚ)).mp hw
  exact this.symm

/-! Periodic words and sign consumption (E3) -/

theorem perWord_length (v : List Bool) (i : ℕ) : (perWord v i).length = i := by
  simp [perWord]

theorem perWord_take (v : List Bool) {j i : ℕ} (h : j ≤ i) :
    (perWord v i).take j = perWord v j := by
  unfold perWord
  rw [← List.map_take, List.take_range, Nat.min_eq_left h]

theorem perWord_of_le (v : List Bool) {s : ℕ} (h : s ≤ v.length) : perWord v s = v.take s := by
  apply List.ext_getElem
  · simp [perWord_length, List.length_take, h]
  · intro j h1 h2
    have hj : j < s := by simpa [perWord_length] using h1
    have hjv : j < v.length := lt_of_lt_of_le hj h
    simp [perWord, Nat.mod_eq_of_lt hjv, List.getElem?_eq_getElem hjv]

theorem perWord_length_self (v : List Bool) : perWord v v.length = v := by
  rw [perWord_of_le v le_rfl, List.take_length]

theorem perWord_add_length (v : List Bool) (i : ℕ) :
    perWord v (v.length + i) = v ++ perWord v i := by
  have h := perWord_length_self v
  unfold perWord at h ⊢
  rw [List.range_add, List.map_append, List.map_map, h]
  congr 1
  apply List.map_congr_left
  intro j _
  simp [Function.comp, Nat.add_mod_left]

theorem perWord_phase (v : List Bool) (t s : ℕ) :
    perWord v (t * v.length + s) = (List.replicate t v).flatten ++ perWord v s := by
  induction t with
  | zero => simp
  | succ t ih =>
    rw [show (t + 1) * v.length + s = v.length + (t * v.length + s) by ring,
      perWord_add_length, ih, List.replicate_succ, List.flatten_cons, List.append_assoc]

theorem perWord_mem_W_iff (m : ℕ) (b : ℤ) (C : ℕ) (v : List Bool) (i : ℕ) :
    perWord v i ∈ W m b C ↔ ∀ j ≤ i, |rNorm m b (perWord v j)| ≤ C := by
  rw [mem_W_iff, perWord_length]
  exact forall_congr' fun j => imp_congr_right fun hj => by rw [perWord_take v hj]

theorem b_mul_rho_nonneg {b : ℤ} (hb : b = 1 ∨ b = -1) (m : ℕ) (p : List Bool) :
    0 ≤ b * rho m b p := by
  have hb2 : b * b = 1 := by rcases hb with rfl | rfl <;> norm_num
  induction p using List.reverseRecOn with
  | nil => simp [rho, rhoFrom]
  | append_singleton p a ih =>
    rw [rho_append_single]
    cases a
    · simpa using ih
    · simp only [ite_true]
      have : b * ((m : ℤ) * rho m b p + b * 2 ^ p.length) =
          (m : ℤ) * (b * rho m b p) + (b * b) * 2 ^ p.length := by ring
      rw [this, hb2]
      have : 0 ≤ (m : ℤ) * (b * rho m b p) := mul_nonneg (Nat.cast_nonneg m) ih
      positivity

theorem iterate_cycle {m : ℕ} {b : ℤ} {n0 : ℤ} {k : ℕ} (hcyc : (shortcut m b)^[k] n0 = n0)
    (t s : ℕ) : (shortcut m b)^[t * k + s] n0 = (shortcut m b)^[s] n0 := by
  have h : (shortcut m b)^[t * k] n0 = n0 := by
    induction t with
    | zero => simp
    | succ t ih =>
      rw [show (t + 1) * k = k + t * k by ring, Function.iterate_add_apply, ih, hcyc]
  rw [show t * k + s = s + t * k by ring, Function.iterate_add_apply, h]

theorem rNorm_perWord_eq {m : ℕ} {b : ℤ} (hm : Odd m) (hb : Odd b) {n0 : ℤ} {k : ℕ} (hk : 1 ≤ k)
    (hcyc : (shortcut m b)^[k] n0 = n0) (i : ℕ) :
    rNorm m b (perWord (codingWord m b n0 k) i) =
      (((shortcut m b)^[i] n0 : ℤ) : ℚ) - lam m (perWord (codingWord m b n0 k) i) * n0 := by
  have hlen := length_codingWord m b n0 k
  have hwalk : walk m b (n0 : ℚ) (codingWord m b n0 k) = n0 := by
    have := walk_codingWord hm hb n0 k
    rwa [hcyc] at this
  have hi : i = (i / k) * k + i % k := by
    have := Nat.div_add_mod i k
    rw [mul_comm] at this
    omega
  have hs : i % k < k := Nat.mod_lt _ (by omega)
  have hw : walk m b (n0 : ℚ) (perWord (codingWord m b n0 k) i) =
      (((shortcut m b)^[i] n0 : ℤ) : ℚ) := by
    conv_lhs => rw [hi]
    conv_rhs => rw [hi]
    have hph := perWord_phase (codingWord m b n0 k) (i / k) (i % k)
    rw [hlen] at hph
    rw [hph, walk_append, walk_flatten_replicate m b _ _ hwalk,
      perWord_of_le _ (by omega), codingWord_take m b n0 (by omega), walk_codingWord hm hb,
      iterate_cycle hcyc]
  have h1 := walk_eq m b (n0 : ℚ) (perWord (codingWord m b n0 k) i)
  rw [hw] at h1
  rw [rNorm]
  unfold lam
  rw [perWord_length] at *
  linarith

theorem signConsumption_proof {m : ℕ} {b : ℤ} (hrig : IsRig m b) : signConsumption m b := by
  obtain ⟨hm, h3, hb⟩ := hrig
  have hb' := odd_of_isRig hb
  have hm0 : (0 : ℚ) < m := by exact_mod_cast (by omega : 0 < m)
  intro n0 k hk hcyc hpos
  have hlen := length_codingWord m b n0 k
  have hv : codingWord m b n0 k ≠ [] := by
    intro h; rw [h] at hlen; simp at hlen; omega
  have hn0 : 0 < n0 := by simpa using hpos 0 (by omega)
  have hn0q : (0 : ℚ) < n0 := by exact_mod_cast hn0
  have hfix := cycleElementIdentity_proof ⟨hm, h3, hb⟩ n0 k hk hcyc
  have hD := two_pow_sub_ne_zero hm hv
  have hcycEq : (rho m b (codingWord m b n0 k) : ℚ) =
      n0 * ((2 : ℚ) ^ k - (m : ℚ) ^ ones (codingWord m b n0 k)) := by
    unfold fixedPoint at hfix
    rw [hlen] at hfix hD
    field_simp at hfix
    linarith
  have hkey := rNorm_perWord_eq hm hb' hk hcyc
  have hlampos : ∀ w : List Bool, 0 < lam m w := fun w => by unfold lam; positivity
  -- reaching the period
  have hphase : ∀ t s : ℕ, rNorm m b (perWord (codingWord m b n0 k) (t * k + s)) =
      (((shortcut m b)^[s] n0 : ℤ) : ℚ) -
        lam m (codingWord m b n0 k) ^ t * lam m (perWord (codingWord m b n0 k) s) * n0 := by
    intro t s
    have hph := perWord_phase (codingWord m b n0 k) t s
    rw [hlen] at hph
    rw [hkey, iterate_cycle hcyc, hph, lam_append, lam_flatten_replicate]
  refine ⟨fun hb1 => ?_, fun hb1 => ?_⟩
  · subst hb1
    have hρ : ∀ p : List Bool, 0 ≤ (rho m 1 p : ℚ) := fun p => by
      have := b_mul_rho_nonneg (Or.inl rfl) m p
      rw [one_mul] at this
      exact_mod_cast this
    have hlam1 : lam m (codingWord m 1 n0 k) < 1 := by
      have h0 := hρ (codingWord m 1 n0 k)
      rw [hcycEq] at h0
      have h1 : 0 ≤ (2 : ℚ) ^ k - (m : ℚ) ^ ones (codingWord m 1 n0 k) :=
        nonneg_of_mul_nonneg_right h0 hn0q
      rw [hlen] at hD
      have h2 : 0 < (2 : ℚ) ^ k - (m : ℚ) ^ ones (codingWord m 1 n0 k) :=
        lt_of_le_of_ne h1 (Ne.symm hD)
      unfold lam
      rw [hlen, div_lt_one (by positivity)]
      linarith
    obtain ⟨s0, hs0, hmax⟩ := Finset.exists_max_image (Finset.range k)
      (fun i => (shortcut m 1)^[i] n0) ⟨0, by simp; omega⟩
    have hs0k : s0 < k := Finset.mem_range.mp hs0
    have hcle : ∀ i : ℕ, (((shortcut m 1)^[i] n0 : ℤ) : ℚ) ≤
        (((shortcut m 1)^[s0] n0 : ℤ) : ℚ) := fun i => by
      have hi : i = (i / k) * k + i % k := by
        have := Nat.div_add_mod i k
        rw [mul_comm] at this
        omega
      have hs : i % k < k := Nat.mod_lt _ (by omega)
      rw [hi, iterate_cycle hcyc]
      exact_mod_cast hmax _ (Finset.mem_range.mpr hs)
    have hub : ∀ i : ℕ, |rNorm m 1 (perWord (codingWord m 1 n0 k) i)| ≤
        (((shortcut m 1)^[s0] n0 : ℤ) : ℚ) := fun i => by
      have h0 : 0 ≤ rNorm m 1 (perWord (codingWord m 1 n0 k) i) := by
        unfold rNorm; have := hρ (perWord (codingWord m 1 n0 k) i); positivity
      rw [abs_of_nonneg h0, hkey]
      have : 0 ≤ lam m (perWord (codingWord m 1 n0 k) i) * n0 :=
        mul_nonneg (hlampos _).le hn0q.le
      linarith [hcle i]
    have hlub : IsLUB (Set.range fun i : ℕ => |rNorm m 1 (perWord (codingWord m 1 n0 k) i)|)
        (((shortcut m 1)^[s0] n0 : ℤ) : ℚ) := by
      refine ⟨by rintro x ⟨i, rfl⟩; exact hub i, fun B hB => ?_⟩
      by_contra hlt
      have hlt' : B < (((shortcut m 1)^[s0] n0 : ℤ) : ℚ) := not_le.mp hlt
      have hA : 0 < lam m (perWord (codingWord m 1 n0 k) s0) * n0 :=
        mul_pos (hlampos _) hn0q
      obtain ⟨t, ht⟩ := exists_pow_lt_of_lt_one (div_pos (sub_pos.mpr hlt') hA) hlam1
      rw [lt_div_iff₀ hA, ← mul_assoc] at ht
      have hB' : |rNorm m 1 (perWord (codingWord m 1 n0 k) (t * k + s0))| ≤ B :=
        hB ⟨t * k + s0, rfl⟩
      have h1 := hphase t s0
      have h2 := le_abs_self (rNorm m 1 (perWord (codingWord m 1 n0 k) (t * k + s0)))
      rw [h1] at h2 hB'
      linarith
    refine ⟨(((shortcut m 1)^[s0] n0 : ℤ) : ℚ), ⟨⟨s0, hs0k, rfl⟩, ?_⟩, hlub, ?_⟩
    · rintro x ⟨i, hi, rfl⟩
      exact_mod_cast hmax i (Finset.mem_range.mpr hi)
    · intro C _
      simp only [perWord_mem_W_iff]
      constructor
      · intro h
        exact hlub.2 fun x ⟨i, hx⟩ => hx ▸ h i i le_rfl
      · intro h i j _
        exact (hub j).trans h
  · subst hb1
    have hρ : ∀ p : List Bool, (rho m (-1) p : ℚ) ≤ 0 := fun p => by
      have := b_mul_rho_nonneg (Or.inr rfl) m p
      have h' : (0 : ℚ) ≤ ((-1 * rho m (-1) p : ℤ) : ℚ) := by exact_mod_cast this
      push_cast at h'
      linarith
    have hlam1 : 1 < lam m (codingWord m (-1) n0 k) := by
      have h0 := hρ (codingWord m (-1) n0 k)
      rw [hcycEq] at h0
      have h1 : (2 : ℚ) ^ k - (m : ℚ) ^ ones (codingWord m (-1) n0 k) ≤ 0 := by
        by_contra hcon
        have := mul_pos hn0q (not_le.mp hcon)
        linarith
      rw [hlen] at hD
      have h2 : (2 : ℚ) ^ k - (m : ℚ) ^ ones (codingWord m (-1) n0 k) < 0 :=
        lt_of_le_of_ne h1 hD
      unfold lam
      rw [hlen, one_lt_div (by positivity)]
      linarith
    intro C _
    obtain ⟨t, ht⟩ := pow_unbounded_of_one_lt ((C : ℚ) / n0 + 1) hlam1
    refine ⟨t * k, fun hin => ?_⟩
    rw [perWord_mem_W_iff] at hin
    have h1 := hin (t * k) le_rfl
    have h2 := hphase t 0
    rw [add_zero] at h2
    rw [h2] at h1
    have hs0 : perWord (codingWord m (-1) n0 k) 0 = [] := by simp [perWord]
    rw [hs0] at h1
    have hl1 : lam m ([] : List Bool) = 1 := by simp [lam, ones]
    rw [hl1, Function.iterate_zero, id] at h1
    rw [div_add_one hn0q.ne', div_lt_iff₀ hn0q] at ht
    have := neg_abs_le ((n0 : ℚ) - lam m (codingWord m (-1) n0 k) ^ t * 1 * n0)
    nlinarith

/-! Non-regularity of `W^(C)` for `m ∈ {3, 5}` -/

theorem liveFrom_nil (m : ℕ) (b : ℤ) (C : ℕ) (r : ℚ) :
    LiveFrom m b C r [] ↔ |r| ≤ C := by
  unfold LiveFrom
  constructor
  · intro h; simpa [walk] using h 0 le_rfl
  · intro h t ht
    have : t = 0 := by simpa using ht
    subst this
    simpa [walk] using h

theorem liveFrom_cons (m : ℕ) (b : ℤ) (C : ℕ) (r : ℚ) (a : Bool) (u : List Bool) :
    LiveFrom m b C r (a :: u) ↔ |r| ≤ C ∧ LiveFrom m b C (stepF m b a r) u := by
  unfold LiveFrom
  constructor
  · intro h
    refine ⟨by simpa [walk] using h 0 (Nat.zero_le _), fun t ht => ?_⟩
    have := h (t + 1) (by simp; omega)
    simpa [walk] using this
  · rintro ⟨h0, h1⟩ t ht
    cases t with
    | zero => simpa [walk] using h0
    | succ t =>
      have := h1 t (by simp at ht; omega)
      simpa [walk] using this

theorem rNorm_nonneg_one (m : ℕ) (p : List Bool) : 0 ≤ rNorm m 1 p := by
  have h := b_mul_rho_nonneg (Or.inl rfl) m p
  rw [one_mul] at h
  have h' : (0 : ℚ) ≤ rho m 1 p := by exact_mod_cast h
  unfold rNorm
  positivity

theorem abs_rNorm_le_of_mem {m : ℕ} {b : ℤ} {C : ℕ} {p : List Bool} (hp : p ∈ W m b C) :
    |rNorm m b p| ≤ C := by
  have := (mem_W_iff m b C p).mp hp p.length le_rfl
  rwa [List.take_length] at this

theorem mem_W_nil (m : ℕ) (b : ℤ) (C : ℕ) : ([] : List Bool) ∈ W m b C := by
  rw [mem_W_def]
  intro i hi
  have : i = 0 := by simpa using hi
  subst this
  simp [rho, rhoFrom]

theorem append_mem_W {m : ℕ} {b : ℤ} {C : ℕ} {p : List Bool} (a : Bool) (hp : p ∈ W m b C)
    (hc : |stepF m b a (rNorm m b p)| ≤ C) : p ++ [a] ∈ W m b C := by
  rw [mem_W_append]
  refine ⟨hp, (liveFrom_cons m b C _ a []).mpr ⟨abs_rNorm_le_of_mem hp, ?_⟩⟩
  exact (liveFrom_nil m b C _).mpr hc

/-- Density of the reachable live carries in `(lo, hi) ⊆ [0, 1]`, in the form of the
constructive pullback: `N` bounds the number of letter-1 pullbacks through the ratio
`hi / (hi - lo)`. -/
def DenseP (m C N : ℕ) : Prop :=
  ∀ lo hi : ℚ, 0 ≤ lo → lo < hi → hi ≤ 1 → hi ≤ 2 ^ N * (hi - lo) →
    ∃ x : List Bool, x ∈ W m 1 C ∧ lo < rNorm m 1 x ∧ rNorm m 1 x < hi

theorem dense_good_step {m C : ℕ} (hm : 3 ≤ m) (hC : 1 ≤ C) (N : ℕ)
    (IH : N = 0 ∨ ∃ N', N = N' + 1 ∧ DenseP m C N') :
    ∀ lo hi : ℚ, 0 ≤ lo → lo < hi → hi ≤ 1 → 1 / 2 < hi → hi ≤ 2 ^ N * (hi - lo) →
      ∃ x : List Bool, x ∈ W m 1 C ∧ lo < rNorm m 1 x ∧ rNorm m 1 x < hi := by
  intro lo hi h0 h1 h2 h3 h4
  have hm' : (3 : ℚ) ≤ m := by exact_mod_cast hm
  have hC' : (1 : ℚ) ≤ C := by exact_mod_cast hC
  by_cases hlo : 1 / 2 ≤ lo
  · rcases IH with rfl | ⟨N', rfl, hN'⟩
    · simp at h4; linarith
    · have hmpos : (0 : ℚ) < m := by linarith
      obtain ⟨x, hx, hl, hh⟩ := hN' ((2 * lo - 1) / m) ((2 * hi - 1) / m)
        (by apply div_nonneg <;> linarith)
        (by apply div_lt_div_of_pos_right _ hmpos; linarith)
        (by rw [div_le_one hmpos]; linarith)
        (by
          rw [pow_succ] at h4
          have key : 2 * hi - 1 ≤ 2 ^ N' * (2 * (hi - lo)) := by linarith
          calc (2 * hi - 1) / m ≤ (2 ^ N' * (2 * (hi - lo))) / m :=
                div_le_div_of_nonneg_right key hmpos.le
            _ = 2 ^ N' * ((2 * hi - 1) / m - (2 * lo - 1) / m) := by field_simp; ring)
      have hc : rNorm m 1 (x ++ [true]) = (m * rNorm m 1 x + 1) / 2 := by
        rw [rNorm_append_single]; simp [stepF]
      have hl' := (div_lt_iff₀ hmpos).mp hl
      have hh' := (lt_div_iff₀ hmpos).mp hh
      refine ⟨x ++ [true], append_mem_W true hx ?_, ?_, ?_⟩
      · rw [← rNorm_append_single, hc, abs_of_nonneg (by nlinarith)]
        have : (m * rNorm m 1 x + 1) / 2 < hi := by nlinarith
        linarith
      · rw [hc]; nlinarith
      · rw [hc]; nlinarith
  · refine ⟨[true], ?_, ?_, ?_⟩
    · have := append_mem_W (m := m) (b := 1) (C := C) true (mem_W_nil m 1 C) ?_
      · simpa using this
      · rw [rNorm_nil]; simp [stepF]; linarith
    · have : rNorm m 1 [true] = 1 / 2 := by
        have := rNorm_append_single m 1 [] true
        simp [rNorm_nil, stepF] at this
        simpa using this
      rw [this]; linarith
    · have : rNorm m 1 [true] = 1 / 2 := by
        have := rNorm_append_single m 1 [] true
        simp [rNorm_nil, stepF] at this
        simpa using this
      rw [this]; linarith

theorem dense_double_closure {m C : ℕ} (N : ℕ)
    (HG : ∀ lo hi : ℚ, 0 ≤ lo → lo < hi → hi ≤ 1 → 1 / 2 < hi → hi ≤ 2 ^ N * (hi - lo) →
      ∃ x : List Bool, x ∈ W m 1 C ∧ lo < rNorm m 1 x ∧ rNorm m 1 x < hi) (hC : 1 ≤ C) :
    ∀ M : ℕ, ∀ lo hi : ℚ, 0 ≤ lo → lo < hi → hi ≤ 1 → hi ≤ 2 ^ N * (hi - lo) →
      1 ≤ 2 ^ M * hi →
      ∃ x : List Bool, x ∈ W m 1 C ∧ lo < rNorm m 1 x ∧ rNorm m 1 x < hi := by
  intro M
  induction M with
  | zero =>
    intro lo hi h0 h1 h2 h4 h5
    exact HG lo hi h0 h1 h2 (by simp at h5; linarith) h4
  | succ M ih =>
    intro lo hi h0 h1 h2 h4 h5
    by_cases hhi : hi ≤ 1 / 2
    · obtain ⟨x, hx, hl, hh⟩ := ih (2 * lo) (2 * hi) (by linarith) (by linarith) (by linarith)
        (by nlinarith) (by rw [pow_succ] at h5; nlinarith)
      have hc : rNorm m 1 (x ++ [false]) = rNorm m 1 x / 2 := by
        rw [rNorm_append_single]; simp [stepF]
      refine ⟨x ++ [false], append_mem_W false hx ?_, ?_, ?_⟩
      · have hnn := rNorm_nonneg_one m x
        have hC' : (1 : ℚ) ≤ C := by exact_mod_cast hC
        simp only [stepF, Bool.false_eq_true, ite_false]
        rw [abs_of_nonneg (by linarith)]
        linarith
      · rw [hc]; linarith
      · rw [hc]; linarith
    · exact HG lo hi h0 h1 h2 (by linarith) h4

theorem dense_aux {m C : ℕ} (hm : 3 ≤ m) (hC : 1 ≤ C) : ∀ N : ℕ, DenseP m C N := by
  intro N
  induction N with
  | zero =>
    intro lo hi h0 h1 h2 h4
    obtain ⟨M, hM⟩ := pow_unbounded_of_one_lt (1 / hi) (one_lt_two : (1 : ℚ) < 2)
    have hhi : 0 < hi := lt_of_le_of_lt h0 h1
    have hM' : 1 ≤ 2 ^ M * hi := by
      rw [div_lt_iff₀ hhi] at hM; linarith
    exact dense_double_closure 0 (dense_good_step hm hC 0 (Or.inl rfl)) hC M lo hi h0 h1 h2 h4 hM'
  | succ N ih =>
    intro lo hi h0 h1 h2 h4
    obtain ⟨M, hM⟩ := pow_unbounded_of_one_lt (1 / hi) (one_lt_two : (1 : ℚ) < 2)
    have hhi : 0 < hi := lt_of_le_of_lt h0 h1
    have hM' : 1 ≤ 2 ^ M * hi := by
      rw [div_lt_iff₀ hhi] at hM; linarith
    exact dense_double_closure (N + 1)
      (dense_good_step hm hC (N + 1) (Or.inr ⟨N, rfl, ih⟩)) hC M lo hi h0 h1 h2 h4 hM'

/-! Thresholds of suffix words and the endpoint orbit -/

/-- `u` has acceptance threshold `y`: from every state `s ≥ 0`, `u` is live
exactly when `s ≤ y` (at `b = +1`). -/
def HasThr (m C : ℕ) (u : List Bool) (y : ℚ) : Prop :=
  ∀ s : ℚ, 0 ≤ s → (LiveFrom m 1 C s u ↔ s ≤ y)

theorem hasThr_zero {m C : ℕ} {u : List Bool} {y : ℚ} (h : HasThr m C u y) (hy : 2 * y ≤ C) :
    HasThr m C (false :: u) (2 * y) := by
  intro s hs
  rw [liveFrom_cons, h (stepF m 1 false s) (by simp [stepF]; positivity)]
  simp only [stepF, Bool.false_eq_true, ite_false]
  rw [abs_of_nonneg hs]
  constructor
  · rintro ⟨_, h2⟩; linarith
  · intro h2; exact ⟨by linarith, by linarith⟩

theorem hasThr_one {m C : ℕ} (hm : 3 ≤ m) {u : List Bool} {y : ℚ} (h : HasThr m C u y)
    (hy : (2 * y - 1) / m ≤ C) : HasThr m C (true :: u) ((2 * y - 1) / m) := by
  have hmpos : (0 : ℚ) < m := by exact_mod_cast (by omega : 0 < m)
  intro s hs
  rw [liveFrom_cons, h (stepF m 1 true s) (by simp [stepF]; positivity)]
  simp only [stepF, ite_true]
  rw [abs_of_nonneg hs, le_div_iff₀ hmpos]
  push_cast
  constructor
  · rintro ⟨_, h2⟩; linarith
  · intro h2
    refine ⟨?_, by linarith⟩
    have : s ≤ (2 * y - 1) / m := by rw [le_div_iff₀ hmpos]; linarith
    linarith

theorem orbit_step {m C : ℕ} (hm : 3 ≤ m) (hC : 1 ≤ C) {u : List Bool} {y : ℚ}
    (hu : HasThr m C u y) (hy0 : 0 < y) (hy1 : y ≤ 1) :
    ∃ (u' : List Bool) (k : ℕ), HasThr m C u' ((2 ^ (k + 1) * y - 1) / m) ∧
      1 / 2 < 2 ^ k * y ∧ 2 ^ k * y ≤ 1 := by
  have hm' : (3 : ℚ) ≤ m := by exact_mod_cast hm
  have hC' : (1 : ℚ) ≤ C := by exact_mod_cast hC
  have hex : ∃ k : ℕ, 1 / 2 < 2 ^ k * y := by
    obtain ⟨k, hk⟩ := pow_unbounded_of_one_lt (1 / (2 * y)) (one_lt_two : (1 : ℚ) < 2)
    refine ⟨k, ?_⟩
    rw [div_lt_iff₀ (by positivity)] at hk
    linarith
  classical
  obtain ⟨k, hk, hmin⟩ : ∃ k : ℕ, 1 / 2 < 2 ^ k * y ∧ ∀ j < k, ¬ 1 / 2 < 2 ^ j * y :=
    ⟨Nat.find hex, Nat.find_spec hex, fun j hj => Nat.find_min hex hj⟩
  have hk1 : 2 ^ k * y ≤ 1 := by
    cases k with
    | zero => simpa using hy1
    | succ j =>
      have := hmin j (Nat.lt_succ_self j)
      rw [pow_succ]
      linarith [not_lt.mp this]
  have hz : ∀ j ≤ k, HasThr m C (List.replicate j false ++ u) (2 ^ j * y) := by
    intro j
    induction j with
    | zero => intro _; simpa using hu
    | succ j ih =>
      intro hj
      have e1 : List.replicate (j + 1) false ++ u = false :: (List.replicate j false ++ u) := by
        simp [List.replicate_succ]
      have e2 : (2 : ℚ) ^ (j + 1) * y = 2 * (2 ^ j * y) := by ring
      have hle : (2 : ℚ) ^ (j + 1) * y ≤ 2 ^ k * y :=
        mul_le_mul_of_nonneg_right (pow_le_pow_right₀ (by norm_num) hj) hy0.le
      rw [e1, e2]
      exact hasThr_zero (ih (by omega)) (by rw [← e2]; linarith)
  refine ⟨true :: (List.replicate k false ++ u), k, ?_, hk, hk1⟩
  have hb : (2 * (2 ^ k * y) - 1) / m ≤ C := by
    calc (2 * (2 ^ k * y) - 1) / m ≤ 1 := by
          rw [div_le_one (by positivity)]; linarith
      _ ≤ C := hC'
  have := hasThr_one hm (hz k le_rfl) hb
  have e : (2 : ℚ) ^ (k + 1) * y - 1 = 2 * (2 ^ k * y) - 1 := by ring
  rw [e]
  exact this

/-- The invariant of the endpoint orbit: a suffix word whose threshold is the
positive number `N / m^e ≤ 1`, with `N` prime to `m` unless `e = 0`. -/
def OrbitInv (m C : ℕ) (u : List Bool) (N : ℤ) (e : ℕ) : Prop :=
  HasThr m C u ((N : ℚ) / (m : ℚ) ^ e) ∧ 0 < (N : ℚ) / (m : ℚ) ^ e ∧
    (N : ℚ) / (m : ℚ) ^ e ≤ 1 ∧ (e = 0 ∨ ¬ (m : ℤ) ∣ N)

theorem orbit_next {m C : ℕ} (hprime : m.Prime) (hm : 3 ≤ m) (hC : 1 ≤ C) {u : List Bool}
    {N : ℤ} {e : ℕ} (h : OrbitInv m C u N e) : ∃ (u' : List Bool) (N' : ℤ), OrbitInv m C u' N' (e + 1) := by
  obtain ⟨h1, h2, h3, h4⟩ := h
  obtain ⟨u', k, hthr, hk1, hk2⟩ := orbit_step hm hC h1 h2 h3
  have hmpos : (0 : ℚ) < m := by exact_mod_cast (by omega : 0 < m)
  have hmpe : (0 : ℚ) < (m : ℚ) ^ e := by positivity
  have hval : (2 ^ (k + 1) * ((N : ℚ) / (m : ℚ) ^ e) - 1) / m =
      ((2 ^ (k + 1) * N - (m : ℤ) ^ e : ℤ) : ℚ) / (m : ℚ) ^ (e + 1) := by
    push_cast
    field_simp
    ring
  refine ⟨u', 2 ^ (k + 1) * N - (m : ℤ) ^ e, ?_, ?_, ?_, ?_⟩
  · rw [← hval]; exact hthr
  · rw [← hval]
    apply div_pos _ hmpos
    have : (2 : ℚ) ^ (k + 1) * ((N : ℚ) / (m : ℚ) ^ e) = 2 * (2 ^ k * ((N : ℚ) / (m : ℚ) ^ e)) := by
      ring
    rw [this]; linarith
  · rw [← hval]
    rw [div_le_one hmpos]
    have : (2 : ℚ) ^ (k + 1) * ((N : ℚ) / (m : ℚ) ^ e) = 2 * (2 ^ k * ((N : ℚ) / (m : ℚ) ^ e)) := by
      ring
    have hm3 : (3 : ℚ) ≤ m := by exact_mod_cast hm
    rw [this]; linarith
  · right
    have hP : Prime (m : ℤ) := Nat.prime_iff_prime_int.mp hprime
    by_cases he : e = 0
    · subst he
      have hN1 : (0 : ℤ) < N := by
        have : (0 : ℚ) < N := by simpa using h2
        exact_mod_cast this
      have hN2 : N ≤ 1 := by
        have : (N : ℚ) ≤ 1 := by simpa using h3
        exact_mod_cast this
      have hN : N = 1 := by omega
      subst hN
      have hk0 : k = 0 := by
        by_contra hk
        have : (1 : ℚ) ≤ 2 ^ (k - 1) := one_le_pow₀ (by norm_num)
        have h2k : (2 : ℚ) ^ k = 2 * 2 ^ (k - 1) := by
          rw [← pow_succ']; congr 1; omega
        simp at hk2
        linarith
      subst hk0
      norm_num
      intro hd
      have := Int.le_of_dvd (by norm_num) hd
      omega
    · have hnd := h4.resolve_left he
      intro hd
      have hd' : (m : ℤ) ∣ 2 ^ (k + 1) * N := by
        have hme : (m : ℤ) ∣ (m : ℤ) ^ e := dvd_pow_self _ he
        have := dvd_add hd hme
        simpa using this
      rcases hP.dvd_or_dvd hd' with h5 | h5
      · have := hP.dvd_of_dvd_pow h5
        have := Int.le_of_dvd (by norm_num) this
        omega
      · exact hnd h5

theorem orbit_prelude {m C : ℕ} (hm : 3 ≤ m) :
    ∀ n : ℕ, ∀ (u : List Bool) (N : ℤ) (e : ℕ), HasThr m C u ((N : ℚ) / (m : ℚ) ^ e) →
      0 < (N : ℚ) / (m : ℚ) ^ e → (N : ℚ) / (m : ℚ) ^ e ≤ C → (N : ℚ) / (m : ℚ) ^ e ≤ n →
      ∃ (u' : List Bool) (N' : ℤ) (e' : ℕ), HasThr m C u' ((N' : ℚ) / (m : ℚ) ^ e') ∧
        0 < (N' : ℚ) / (m : ℚ) ^ e' ∧ (N' : ℚ) / (m : ℚ) ^ e' ≤ 1 := by
  have hm' : (3 : ℚ) ≤ m := by exact_mod_cast hm
  have hmpos : (0 : ℚ) < m := by linarith
  intro n
  induction n with
  | zero =>
    intro u N e h1 h2 h3 h4
    simp at h4
    linarith
  | succ n ih =>
    intro u N e h1 h2 h3 h4
    by_cases hy : (N : ℚ) / (m : ℚ) ^ e ≤ 1
    · exact ⟨u, N, e, h1, h2, hy⟩
    · have hy' : 1 < (N : ℚ) / (m : ℚ) ^ e := not_le.mp hy
      have hval : (2 * ((N : ℚ) / (m : ℚ) ^ e) - 1) / m =
          ((2 * N - (m : ℤ) ^ e : ℤ) : ℚ) / (m : ℚ) ^ (e + 1) := by
        have : (0 : ℚ) < (m : ℚ) ^ e := by positivity
        push_cast
        field_simp
        ring
      have hle : (2 * ((N : ℚ) / (m : ℚ) ^ e) - 1) / m ≤ (N : ℚ) / (m : ℚ) ^ e := by
        rw [div_le_iff₀ hmpos]; nlinarith
      have hthr := hasThr_one hm h1 (hle.trans h3)
      have hn : (1 : ℚ) ≤ n := by
        rcases Nat.eq_zero_or_pos n with rfl | hpos
        · simp at h4; linarith
        · exact_mod_cast hpos
      refine ih (true :: u) (2 * N - (m : ℤ) ^ e) (e + 1) (by rw [← hval]; exact hthr) ?_ ?_ ?_
      · rw [← hval]; apply div_pos _ hmpos; linarith
      · rw [← hval]; exact hle.trans h3
      · rw [← hval, div_le_iff₀ hmpos]; push_cast at h4; nlinarith

theorem reduce_rep (m : ℕ) (hm : 3 ≤ m) : ∀ (e : ℕ) (N : ℤ), ∃ (N' : ℤ) (e' : ℕ),
    (N : ℚ) / (m : ℚ) ^ e = (N' : ℚ) / (m : ℚ) ^ e' ∧ (e' = 0 ∨ ¬ (m : ℤ) ∣ N') := by
  have hmq : (m : ℚ) ≠ 0 := by exact_mod_cast (by omega : m ≠ 0)
  intro e
  induction e with
  | zero => intro N; exact ⟨N, 0, rfl, Or.inl rfl⟩
  | succ e ih =>
    intro N
    by_cases h : (m : ℤ) ∣ N
    · obtain ⟨N'', rfl⟩ := h
      obtain ⟨N', e', h1, h2⟩ := ih N''
      refine ⟨N', e', ?_, h2⟩
      rw [← h1]
      push_cast
      field_simp
      ring
    · exact ⟨N, e + 1, rfl, Or.inr h⟩

theorem orbit_base {m C : ℕ} (hm : 3 ≤ m) (hC : 1 ≤ C) : ∃ (u : List Bool) (N : ℤ) (e : ℕ),
    OrbitInv m C u N e := by
  have hthr : HasThr m C [] (((C : ℤ) : ℚ) / (m : ℚ) ^ 0) := by
    intro s hs
    rw [liveFrom_nil, abs_of_nonneg hs]
    simp
  obtain ⟨u, N, e, h1, h2, h3⟩ := orbit_prelude hm C [] C 0 hthr
    (by simp; exact_mod_cast (by omega : 0 < C)) (by simp) (by simp)
  obtain ⟨N', e', hv, hred⟩ := reduce_rep m hm e N
  refine ⟨u, N', e', ?_, ?_, ?_, hred⟩
  · rw [← hv]; exact h1
  · rw [← hv]; exact h2
  · rw [← hv]; exact h3

theorem exp_unique {m : ℕ} (hm : 3 ≤ m) {N N' : ℤ} {e e' : ℕ} (hlt : e < e')
    (hN' : ¬ (m : ℤ) ∣ N') : (N : ℚ) / (m : ℚ) ^ e ≠ (N' : ℚ) / (m : ℚ) ^ e' := by
  intro h
  have hmq : (m : ℚ) ≠ 0 := by exact_mod_cast (by omega : m ≠ 0)
  rw [div_eq_div_iff (pow_ne_zero _ hmq) (pow_ne_zero _ hmq)] at h
  have h' : N * (m : ℤ) ^ e' = N' * (m : ℤ) ^ e := by exact_mod_cast h
  obtain ⟨d, rfl⟩ : ∃ d, e' = e + d + 1 := ⟨e' - e - 1, by omega⟩
  have hme : (m : ℤ) ^ e ≠ 0 := pow_ne_zero _ (by exact_mod_cast (by omega : m ≠ 0))
  have h'' : N * (m : ℤ) ^ (d + 1) = N' := by
    apply mul_right_cancel₀ hme
    rw [← h', pow_add]; ring
  apply hN'
  rw [← h'']
  exact Dvd.dvd.mul_left (dvd_pow_self _ (by omega)) _

theorem theta_infinite {m C : ℕ} (hprime : m.Prime) (hm : 3 ≤ m) (hC : 1 ≤ C) :
    {y : ℚ | 0 < y ∧ y ≤ 1 ∧ ∃ u, HasThr m C u y}.Infinite := by
  classical
  obtain ⟨u0, N0, e0, h0⟩ := orbit_base hm hC
  let S : Type := {p : List Bool × ℤ × ℕ // OrbitInv m C p.1 p.2.1 p.2.2}
  have hstep : ∀ p : S, ∃ q : S, q.1.2.2 = p.1.2.2 + 1 := fun p => by
    obtain ⟨u', N', h'⟩ := orbit_next hprime hm hC p.2
    exact ⟨⟨(u', N', p.1.2.2 + 1), h'⟩, rfl⟩
  choose g hg using hstep
  let base : S := ⟨(u0, N0, e0), h0⟩
  have hexp : ∀ t : ℕ, (g^[t] base).1.2.2 = e0 + t := by
    intro t
    induction t with
    | zero => rfl
    | succ t ih => rw [Function.iterate_succ_apply', hg, ih]; ring
  let val : ℕ → ℚ := fun t => ((g^[t] base).1.2.1 : ℚ) / (m : ℚ) ^ (g^[t] base).1.2.2
  have hinj : Function.Injective val := by
    have key : ∀ i j : ℕ, i < j → val i ≠ val j := by
      intro i j hij hv
      have hred := (g^[j] base).2.2.2.2
      have hnd : ¬ (m : ℤ) ∣ (g^[j] base).1.2.1 := by
        rcases hred with h | h
        · have := hexp j; omega
        · exact h
      exact exp_unique hm (by rw [hexp i, hexp j]; omega) hnd hv
    intro i j hij
    rcases lt_trichotomy i j with h | h | h
    · exact absurd hij (key i j h)
    · exact h
    · exact absurd hij.symm (key j i h)
  refine Set.infinite_of_injective_forall_mem hinj fun t => ?_
  have h := (g^[t] base).2
  exact ⟨h.2.1, h.2.2.1, _, h.1⟩

theorem dense_exists {m C : ℕ} (hm : 3 ≤ m) (hC : 1 ≤ C) {lo hi : ℚ} (h0 : 0 ≤ lo)
    (h1 : lo < hi) (h2 : hi ≤ 1) :
    ∃ x : List Bool, x ∈ W m 1 C ∧ lo < rNorm m 1 x ∧ rNorm m 1 x < hi := by
  obtain ⟨N, hN⟩ := pow_unbounded_of_one_lt (hi / (hi - lo)) (one_lt_two : (1 : ℚ) < 2)
  rw [div_lt_iff₀ (sub_pos.mpr h1)] at hN
  exact dense_aux hm hC N lo hi h0 h1 h2 (by linarith)

theorem not_nerode_of_thr {m C : ℕ} {x x' u : List Bool} {y : ℚ}
    (hx' : x' ∈ W m 1 C) (hu : HasThr m C u y) (h1 : rNorm m 1 x' ≤ y)
    (h2 : y < rNorm m 1 x) : ¬ NerodeEquiv m 1 C x x' := by
  intro hN
  have := hN u
  rw [mem_W_append, mem_W_append, hu _ (rNorm_nonneg_one m x),
    hu _ (rNorm_nonneg_one m x')] at this
  have := this.mpr ⟨hx', h1⟩
  linarith [this.2]

theorem many_classes {m C : ℕ} (hm : 3 ≤ m) (hC : 1 ≤ C)
    (hΘ : {y : ℚ | 0 < y ∧ y ≤ 1 ∧ ∃ u, HasThr m C u y}.Infinite) (n : ℕ) :
    ∃ f : Fin n → List Bool, (∀ i, f i ∈ W m 1 C) ∧
      ∀ i j, i ≠ j → ¬ NerodeEquiv m 1 C (f i) (f j) := by
  obtain ⟨S, hSsub, hScard⟩ := hΘ.exists_subset_card_eq (n + 1)
  let eps := S.orderEmbOfFin hScard
  have hθ : ∀ i, 0 < eps i ∧ eps i ≤ 1 ∧ ∃ u, HasThr m C u (eps i) := fun i =>
    hSsub (Finset.orderEmbOfFin_mem S hScard i)
  choose u hu using fun i => (hθ i).2.2
  have hgap : ∀ i : Fin n, ∃ x, x ∈ W m 1 C ∧ eps i.castSucc < rNorm m 1 x ∧
      rNorm m 1 x < eps i.succ := fun i =>
    dense_exists hm hC (hθ i.castSucc).1.le (eps.strictMono (Fin.castSucc_lt_succ))
      (hθ i.succ).2.1
  choose x hxW hxl hxh using hgap
  have hsep : ∀ i j : Fin n, i < j → ¬ NerodeEquiv m 1 C (x i) (x j) := by
    intro i j hij
    have : eps i.succ ≤ eps j.castSucc := eps.monotone (by
      rw [Fin.le_def]; simp; exact hij)
    exact fun hN => not_nerode_of_thr (hxW i) (hu i.succ) (hxh i).le
      (lt_of_le_of_lt this (hxl j)) fun s => (hN s).symm
  refine ⟨x, hxW, fun i j hij hN => ?_⟩
  rcases lt_or_gt_of_ne hij with h | h
  · exact hsep i j h hN
  · exact hsep j i h fun s => (hN s).symm

theorem not_regular_one {m C : ℕ} (hprime : m.Prime) (hm : 3 ≤ m) (hC : 1 ≤ C) :
    ¬ (W m 1 C).IsRegular := by
  intro hreg
  have hfin := Language.isRegular_iff_finite_range_leftQuotient.mp hreg
  have := hfin.to_subtype
  obtain ⟨f, -, hfN⟩ := many_classes hm hC (theta_infinite hprime hm hC)
    (Nat.card (Set.range (W m 1 C).leftQuotient) + 1)
  have hinj : Function.Injective
      (fun i => (⟨(W m 1 C).leftQuotient (f i), f i, rfl⟩ : Set.range (W m 1 C).leftQuotient)) := by
    intro i j h
    by_contra hij
    apply hfN i j hij
    have := congrArg Subtype.val h
    intro s
    exact Set.ext_iff.mp this s
  have h := Nat.card_le_card_of_injective _ hinj
  rw [Nat.card_eq_fintype_card, Fintype.card_fin] at h
  exact Nat.not_succ_le_self _ h

theorem nonRegularity_proof : nonRegularity := by
  intro m b C hm hb hC
  have hprime : m.Prime := by rcases hm with rfl | rfl <;> norm_num
  have h3 : 3 ≤ m := by rcases hm with rfl | rfl <;> norm_num
  have hW : W m b C = W m 1 C := by
    rcases hb with rfl | rfl
    · rfl
    · exact negationInvariance_proof m 1 C
  rw [hW]
  exact not_regular_one hprime h3 hC

theorem claim : statement :=
  ⟨fun m b hrig =>
    ⟨⟨rNorm_nil m b, fun p a => rNorm_append_single m b p a⟩, periodMapLaw_proof hrig,
      cycleElementIdentity_proof hrig, signConsumption_proof hrig,
      fun C hC => ⟨atomLemma_proof hrig hC, endpointArithmetic_proof hrig hC,
        negationInvariance_proof m b C, marginLemma_proof hrig C⟩⟩,
    oneSidedMarginForm_false, nerodeLowerBounds_proof, nonRegularity_proof⟩

end Collatz.L128
