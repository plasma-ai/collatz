/-
Collatz/ModelsComputation/L5428_ShortFertileBoxedFloor/Proof.lean -- proof of
claim L5428.

Wiki claim: wiki/theory/models_computation/moving_scale_hubs/L5428_short_fertile_boxed_floor
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Odd-edge bookkeeping: `oddEdges` is additive along a concatenated path
  (`oddEdges_add`), and the segment from the child `u` of a branch node
  `2^s w` to `w` has exactly one odd edge (`oddEdges_kid`).
* The constructed subset with depth: `dSet w d X` is the finset of fertile
  odd starts whose `collatzC` path to `w` stays in `[1, X]` with at most `d`
  odd edges. Lemma F with depth (`lemmaF'`): the children's depth-`d` sets
  inject disjointly into the depth-`d + 1` set of a non-cycle root, by the
  disjointness of L52 and `oddEdges_kid`.
* The class bound with depth (`Bound'`): L149's certificate (the class vector
  `cv`, lift minima `cmin`, weights `wt`, `childRatio_bounds`, `wt_mul_le`,
  `shifts_spec`) is reused unchanged; `step_sum'`, `class_step'` and
  `lemmaH_range'` redo L149's induction over `r ≤ 2^54 rho^N` with the depth
  parameter `N`, so a step raises the depth by one and the base has depth `0`.
  No monotonicity of `dSet` in the depth is used.
* The uniform arbitrary root: `exists_seed'` supplies a fertile non-cycle
  child `u` of `b` with `3u + 1 = 2^s b`, `s ≤ 6` (L40's designated children),
  and `part1` applies the bound at `r = X/u`, `N = ⌈32 log_2 X⌉`, appends the
  edge `u → b`, and closes with the certified constant of L149 (`cert_large`).
* The selected-support code: `reach_path'` is the charter-map form of L5412's
  inverse construction (path below `256^n w`, exactly `n` odd edges), applied
  directly to the fertile odd inputs (`exists_good_chain`, `reach_fiber_all`);
  the tops of the resulting good points are routed to the lower supports at
  heights `A` and `2A` (`mem_SA`, `leaf_facts`) and counted (`part2`).
-/
import Collatz.ModelsComputation.L5428_ShortFertileBoxedFloor.Statement
import Collatz.G2Divergence.L149_KlLadderRung4.Proof
import Collatz.ModelsComputation.L5416_UnitEntranceCap.Proof

namespace Collatz.L5428

open Collatz Collatz.L5405 Collatz.L5412 Collatz.L5413 Collatz.L5416

/-! ## Odd-edge bookkeeping -/

theorem oddEdges_succ (n k : ℕ) :
    oddEdges n (k + 1) = oddEdges n k + if collatzC^[k] n % 2 = 1 then 1 else 0 := by
  unfold oddEdges
  rw [Finset.range_add_one, Finset.filter_insert]
  split_ifs with h
  · rw [Finset.card_insert_of_notMem (by simp)]
  · simp

theorem oddEdges_add (n a b : ℕ) :
    oddEdges n (a + b) = oddEdges n a + oddEdges (collatzC^[a] n) b := by
  induction b with
  | zero => simp [oddEdges]
  | succ b ih =>
    rw [← add_assoc, oddEdges_succ, ih, oddEdges_succ, ← Function.iterate_add_apply,
      add_comm b a, add_assoc]

theorem oddEdges_zero_of_even (m s : ℕ) (h : ∀ j < s, collatzC^[j] m % 2 = 0) :
    oddEdges m s = 0 := by
  unfold oddEdges
  rw [Finset.card_eq_zero, Finset.filter_eq_empty_iff]
  intro j hj
  have := h j (Finset.mem_range.mp hj)
  omega

/-- The segment from the child `u` of the branch node `2^s w` down to `w`
has exactly one odd edge. -/
theorem oddEdges_kid {u w s : ℕ} (hu : u % 2 = 1) (h : 3 * u + 1 = 2 ^ s * w) :
    oddEdges u (s + 1) = 1 := by
  rw [add_comm, oddEdges_add]
  have h1 : oddEdges u 1 = 1 := by
    unfold oddEdges
    rw [Finset.range_one, Finset.filter_singleton]
    simp [hu]
  have hc : collatzC u = 2 ^ s * w := by rw [collatzC_of_odd hu, h]
  have h0 : oddEdges (collatzC^[1] u) s = 0 := by
    rw [Function.iterate_one, hc]
    refine oddEdges_zero_of_even _ s fun j hj => ?_
    have hsplit : 2 ^ s * w = 2 ^ j * (2 ^ (s - j) * w) := by
      rw [← mul_assoc, ← pow_add, show j + (s - j) = s by omega]
    rw [hsplit, L40.iterate_two_pow_mul]
    exact Nat.mod_eq_zero_of_dvd (dvd_mul_of_dvd_left (dvd_pow_self 2 (by omega)) w)
  rw [h1, h0]

/-! ## The constructed subset with depth -/

/-- A fertile odd start `n` whose `collatzC` path to `w` stays in `[1, X]`
with at most `d` odd edges. -/
def DPath (X : ℝ) (d w n : ℕ) : Prop :=
  n % 2 = 1 ∧ ¬ 3 ∣ n ∧ ∃ k : ℕ, collatzC^[k] n = w ∧
    (∀ j ≤ k, (collatzC^[j] n : ℝ) ≤ X) ∧ oddEdges n k ≤ d

/-- The finset of such starts (all lie in `[1, ⌊X⌋]`). -/
noncomputable def dSet (w d : ℕ) (X : ℝ) : Finset ℕ :=
  @Finset.filter ℕ (DPath X d w) (Classical.decPred _) (Finset.range (⌊X⌋₊ + 1))

theorem mem_dSet {w d n : ℕ} {X : ℝ} : n ∈ dSet w d X ↔ DPath X d w n := by
  simp only [dSet, Finset.mem_filter, Finset.mem_range]
  constructor
  · exact fun h => h.2
  · intro h
    obtain ⟨-, -, k, -, hX, -⟩ := id h
    refine ⟨Nat.lt_succ_of_le (Nat.le_floor ?_), h⟩
    simpa using hX 0 (Nat.zero_le _)

/-- The trivial path: `w ∈ dSet w d X` for fertile odd `w ≤ X`. -/
theorem self_mem_dSet {w d : ℕ} {X : ℝ} (hw : w % 2 = 1) (hw3 : ¬ 3 ∣ w) (hX : (w : ℝ) ≤ X) :
    w ∈ dSet w d X :=
  mem_dSet.mpr ⟨hw, hw3, 0, rfl, fun j hj => by
    rw [Nat.le_zero.mp hj]
    simpa using hX, by simp [oddEdges]⟩

/-- (Lemma F with depth) For a non-cycle odd `w` and a finite set `S` of
branch-node shifts `s` with `2^s w ≤ X`, the depth-`d` sets of the children
`kid w s` in boxes `Y s ≤ X` are disjoint subsets of the depth-`(d + 1)` set
of `w`. -/
theorem lemmaF' {w : ℕ} (hw : w % 2 = 1) (hnc : ¬ L52.OnCycle w) {X : ℝ} {d : ℕ}
    (S : Finset ℕ) (Y : ℕ → ℝ)
    (hS : ∀ s ∈ S,
      1 ≤ s ∧ 2 ^ s * w % 3 = 1 ∧ ((2 ^ s * w : ℕ) : ℝ) ≤ X ∧ Y s ≤ X) :
    ∑ s ∈ S, (dSet (L52.kid w s) d (Y s)).card ≤ (dSet w (d + 1) X).card := by
  classical
  have hw1 : 1 ≤ w := by omega
  rw [← Finset.card_biUnion]
  · refine Finset.card_le_card fun n hn => ?_
    rw [Finset.mem_biUnion] at hn
    obtain ⟨s, hsS, hn⟩ := hn
    obtain ⟨hs1, hs3, hsX, hYX⟩ := hS s hsS
    obtain ⟨hus, husodd⟩ := L52.kid_spec hs1 hs3
    rw [mem_dSet] at hn ⊢
    obtain ⟨hn2, hn3, k, hk, hkY, hke⟩ := hn
    refine ⟨hn2, hn3, (s + 1) + k, ?_, fun j hj => ?_, ?_⟩
    · have hd := L52.iterate_kid_add husodd hus 0
      rw [add_zero, Function.iterate_zero, id] at hd
      rw [Function.iterate_add_apply, hk, hd]
    · rcases le_or_gt j k with hjk | hjk
      · exact (hkY j hjk).trans hYX
      · have hsplit : collatzC^[j] n = collatzC^[j - k] (L52.kid w s) := by
          rw [← hk, ← Function.iterate_add_apply, Nat.sub_add_cancel hjk.le]
        have hle := L52.iterate_kid_le husodd hus (i := j - k) (by omega) (by omega)
        rw [hsplit]
        exact le_trans (by exact_mod_cast hle) hsX
    · rw [add_comm (s + 1) k, oddEdges_add, hk, oddEdges_kid husodd hus]
      omega
  · intro s hs t ht hst
    simp only [Function.onFun]
    rw [Finset.disjoint_left]
    intro n hns hnt
    obtain ⟨hs1, hs3, -, -⟩ := hS s hs
    obtain ⟨ht1, ht3, -, -⟩ := hS t ht
    obtain ⟨-, -, a, ha, -⟩ := mem_dSet.mp hns
    obtain ⟨-, -, b, hb, -⟩ := mem_dSet.mp hnt
    rcases le_total a b with hab | hab
    · exact L52.kid_orbit_disjoint hnc hw1 hs1 hs3 ht1 ht3 hst ha hb hab
    · exact L52.kid_orbit_disjoint hnc hw1 ht1 ht3 hs1 hs3 (Ne.symm hst) hb ha hab

/-! ## The class bound with depth -/

/-- The class bound at renormalized ratio `r = 2^y` with depth `N`:
`Delta c_{w mod 81} lambda^y ≤ #dSet w N (r w)`, written `c r^(41/64) ≤ K * G`. -/
def Bound' (w : ℕ) (r : ℝ) (N : ℕ) : Prop :=
  L149.cv (w % 81) * r ^ ((41 : ℝ) / 64) ≤ L149.bigK * (dSet w N (r * w)).card

/-- (Base) For `1 ≤ r ≤ 2^54`, the root alone gives `G ≥ 1 ≥ Delta c r^(41/64)`,
at every depth. -/
theorem bound_base' {w : ℕ} (hw : w % 2 = 1) (hw3 : ¬ 3 ∣ w) {r : ℝ} (hr1 : 1 ≤ r)
    (hr : r ≤ 2 ^ 54) (N : ℕ) : Bound' w r N := by
  have hw1 : 1 ≤ w := by omega
  have hw81 : w % 81 < 81 := Nat.mod_lt w (by norm_num)
  have hmem : w ∈ dSet w N (r * w) := by
    refine self_mem_dSet hw hw3 ?_
    have : (0 : ℝ) ≤ w := Nat.cast_nonneg w
    nlinarith
  have hcard : (1 : ℝ) ≤ (dSet w N (r * w)).card := by
    exact_mod_cast Finset.card_pos.mpr ⟨w, hmem⟩
  have hpow : r ^ ((41 : ℝ) / 64) ≤ ((2 : ℝ) ^ 54) ^ ((41 : ℝ) / 64) :=
    Real.rpow_le_rpow (by linarith) hr (by norm_num)
  have hpow0 : 0 ≤ r ^ ((41 : ℝ) / 64) := Real.rpow_nonneg (by linarith) _
  calc L149.cv (w % 81) * r ^ ((41 : ℝ) / 64)
      ≤ L149.cv 71 * ((2 : ℝ) ^ 54) ^ ((41 : ℝ) / 64) :=
        mul_le_mul (L149.cv_le_max hw81) hpow hpow0 (L149.cv_nonneg (by norm_num))
    _ = L149.bigK * 1 := by rw [L149.bigK, mul_one]
    _ ≤ L149.bigK * (dSet w N (r * w)).card := mul_le_mul_of_nonneg_left hcard L149.bigK_nonneg

/-- (Lemmas F and G4 with depth) One induction step: for a fertile non-cycle
`w`, a set `S` of branch-node shifts `s ≤ 54` with fertile children, and the
depth-`N` induction hypothesis on the range `[1, 2^54 rho^N]`, the children's
certified contributions bound `K` times the depth-`(N + 1)` count of `w`. -/
theorem step_sum' {w : ℕ} (hw : L52.Fertile w) {r : ℝ} (hr : 2 ^ 54 < r) {N : ℕ}
    (hrN : r ≤ 2 ^ 54 * L149.rho ^ (N + 1))
    (ih : ∀ v, L52.Fertile v → ∀ r' : ℝ, 1 ≤ r' → r' ≤ 2 ^ 54 * L149.rho ^ N →
      Bound' v r' N)
    (S : Finset ℕ)
    (hS : ∀ s ∈ S, 1 ≤ s ∧ s ≤ 54 ∧ 2 ^ s * w % 3 = 1 ∧ L52.kid w s % 3 ≠ 0) :
    ∑ s ∈ S, L149.cmin (L52.kid w s % 27) * L149.wt s * r ^ ((41 : ℝ) / 64) ≤
      L149.bigK * (dSet w (N + 1) (r * w)).card := by
  obtain ⟨hwodd, -, hnc⟩ := hw
  have hr0 : (0 : ℝ) ≤ r := by linarith
  have hF := lemmaF' (d := N) hwodd hnc (X := r * w) S
    (fun s => L149.childRatio r s * L52.kid w s) (by
    intro s hs
    obtain ⟨hs1, hs54, hs3, -⟩ := hS s hs
    obtain ⟨hk, -⟩ := L52.kid_spec hs1 hs3
    obtain ⟨-, -, hle⟩ := L149.childRatio_bounds hs1 hs54 hr hrN
    have hp54 : (2 : ℝ) ^ s ≤ 2 ^ 54 := pow_le_pow_right₀ (by norm_num) hs54
    have hp0 : (0 : ℝ) < 2 ^ s := by positivity
    have hkR : (3 : ℝ) * L52.kid w s + 1 = 2 ^ s * w := by exact_mod_cast hk
    have hw0 : (0 : ℝ) ≤ w := Nat.cast_nonneg w
    have hk0 : (0 : ℝ) ≤ L52.kid w s := Nat.cast_nonneg _
    refine ⟨hs1, hs3, ?_, ?_⟩
    · push_cast
      nlinarith
    · calc L149.childRatio r s * L52.kid w s ≤ 3 * r / 2 ^ s * L52.kid w s :=
            mul_le_mul_of_nonneg_right hle hk0
        _ = r * (3 * L52.kid w s) / 2 ^ s := by ring
        _ ≤ r * (2 ^ s * w) / 2 ^ s := by gcongr r * ?_ / _; linarith
        _ = r * w := by field_simp)
  calc ∑ s ∈ S, L149.cmin (L52.kid w s % 27) * L149.wt s * r ^ ((41 : ℝ) / 64)
      ≤ ∑ s ∈ S, L149.bigK *
          ((dSet (L52.kid w s) N (L149.childRatio r s * L52.kid w s)).card : ℝ) := by
        refine Finset.sum_le_sum fun s hs => ?_
        obtain ⟨hs1, hs54, hs3, hk3⟩ := hS s hs
        obtain ⟨hk, hkodd⟩ := L52.kid_spec hs1 hs3
        obtain ⟨hlo, hhi, -⟩ := L149.childRatio_bounds hs1 hs54 hr hrN
        have hkf : L52.Fertile (L52.kid w s) :=
          ⟨hkodd, hk3, fun hc => hnc (L52.OnCycle.of_kid hkodd hk hc)⟩
        have hb := ih (L52.kid w s) hkf (L149.childRatio r s) hlo hhi
        have hwt := L149.wt_mul_le s hs1 hs54 hr0
        have hwt0 : 0 ≤ L149.wt s * r ^ ((41 : ℝ) / 64) :=
          mul_nonneg (L149.wt_nonneg s hs54) (Real.rpow_nonneg hr0 _)
        calc L149.cmin (L52.kid w s % 27) * L149.wt s * r ^ ((41 : ℝ) / 64)
            = L149.cmin (L52.kid w s % 27) * (L149.wt s * r ^ ((41 : ℝ) / 64)) := by ring
          _ ≤ L149.cv (L52.kid w s % 81) * (L149.wt s * r ^ ((41 : ℝ) / 64)) :=
            mul_le_mul_of_nonneg_right (L149.cmin_le_cv hk3) hwt0
          _ ≤ L149.cv (L52.kid w s % 81) * L149.childRatio r s ^ ((41 : ℝ) / 64) :=
            mul_le_mul_of_nonneg_left hwt (L149.cv_nonneg (Nat.mod_lt _ (by norm_num)))
          _ ≤ _ := hb
    _ = L149.bigK * ((∑ s ∈ S,
          (dSet (L52.kid w s) N (L149.childRatio r s * L52.kid w s)).card : ℕ) : ℝ) := by
        rw [Nat.cast_sum, Finset.mul_sum]
    _ ≤ L149.bigK * (dSet w (N + 1) (r * w)).card := by
        refine mul_le_mul_of_nonneg_left ?_ L149.bigK_nonneg
        exact_mod_cast hF

/-- (Lemma G4 with certificate inequality (b), with depth) The step for one
class: the bound propagates from `[1, 2^54 rho^N]` at depth `N` to `r` at
depth `N + 1`. -/
theorem class_step' {w : ℕ} (hw : L52.Fertile w) {r : ℝ} (hr : 2 ^ 54 < r) {N : ℕ}
    (hrN : r ≤ 2 ^ 54 * L149.rho ^ (N + 1))
    (ih : ∀ v, L52.Fertile v → ∀ r' : ℝ, 1 ≤ r' → r' ≤ 2 ^ 54 * L149.rho ^ N →
      Bound' v r' N)
    (S : Finset ℕ)
    (hS : ∀ s ∈ S, 1 ≤ s ∧ s ≤ 54 ∧ 2 ^ s * w % 3 = 1 ∧ L52.kid w s % 3 ≠ 0)
    (hcert : L149.cv (w % 81) ≤ ∑ s ∈ S, L149.cmin (L52.kid w s % 27) * L149.wt s) :
    Bound' w r (N + 1) := by
  have h0 : 0 ≤ r ^ ((41 : ℝ) / 64) := Real.rpow_nonneg (by linarith) _
  calc L149.cv (w % 81) * r ^ ((41 : ℝ) / 64)
      ≤ (∑ s ∈ S, L149.cmin (L52.kid w s % 27) * L149.wt s) * r ^ ((41 : ℝ) / 64) :=
        mul_le_mul_of_nonneg_right hcert h0
    _ = ∑ s ∈ S, L149.cmin (L52.kid w s % 27) * L149.wt s * r ^ ((41 : ℝ) / 64) :=
        Finset.sum_mul _ _ _
    _ ≤ _ := step_sum' hw hr hrN ih S hS

/-- (Lemma H4 with depth, the induction over `y ∈ [0, smax + N delta]`) The
class bound holds at depth `N` for every fertile non-cycle root on the range
`1 ≤ r ≤ 2^54 rho^N`. -/
theorem lemmaH_range' (N : ℕ) :
    ∀ w, L52.Fertile w → ∀ r : ℝ, 1 ≤ r → r ≤ 2 ^ 54 * L149.rho ^ N → Bound' w r N := by
  induction N with
  | zero =>
    intro w hw r hr1 hr
    exact bound_base' hw.1 (fun h => hw.2.1 (Nat.mod_eq_zero_of_dvd h)) hr1 (by simpa using hr) 0
  | succ N ih =>
    intro w hw r hr1 hrN
    rcases le_or_gt r (2 ^ 54) with hr | hr
    · exact bound_base' hw.1 (fun h => hw.2.1 (Nat.mod_eq_zero_of_dvd h)) hr1 hr (N + 1)
    · obtain ⟨hS, hcert⟩ := L149.shifts_spec hw.2.1
      exact class_step' hw hr hrN ih (L149.shifts (w % 81)) hS hcert

/-! ## The uniform arbitrary fertile root -/

/-- (The seed, with its shift) Every `m` with `3 ∤ m` has a fertile odd
non-cycle child `u` with `3u + 1 = 2^s m` and `1 ≤ s ≤ 6`: of the two
designated children of L40's first window, at most one lies on a cycle. -/
theorem exists_seed' {m : ℕ} (hm3 : m % 3 ≠ 0) :
    ∃ u s : ℕ, L52.Fertile u ∧ 1 ≤ s ∧ s ≤ 6 ∧ 3 * u + 1 = 2 ^ s * m := by
  obtain ⟨h1, h1c, h1o, h1lt⟩ := L40.child_spec hm3 (Or.inl rfl)
  obtain ⟨h2, h2c, h2o, h2lt⟩ := L40.child_spec hm3 (Or.inr rfl)
  have r1 := L40.child_reaches hm3 (Or.inl rfl)
  have r2 := L40.child_reaches hm3 (Or.inr rfl)
  have e1 := L40.childExp_spec hm3 (Or.inl rfl)
  have e2 := L40.childExp_spec hm3 (Or.inr rfl)
  by_cases c1 : L52.OnCycle (L40.child m 1)
  · by_cases c2 : L52.OnCycle (L40.child m 2)
    · exact (L52.not_both_in_orbit h1o h2o h1 h2 (by omega) (c1.mem_orbit r1)
        (c2.mem_orbit r2)).elim
    · exact ⟨L40.child m 2, L40.childExp m 2, ⟨h2o, by omega, c2⟩, e2.1, e2.2.1, h2⟩
  · exact ⟨L40.child m 1, L40.childExp m 1, ⟨h1o, by omega, c1⟩, e1.1, e1.2.1, h1⟩

/-- The set of fertile odd integers reaching `b` with the whole path at most
`X` and at most `1 + ⌈32 log_2 X⌉` odd edges, as in the statement. -/
def floorSet (b : ℕ) (X : ℝ) : Set ℕ :=
  {n : ℕ | n % 2 = 1 ∧ ¬ 3 ∣ n ∧ ∃ k : ℕ, collatzC^[k] n = b ∧
    (∀ j ≤ k, (collatzC^[j] n : ℝ) ≤ X) ∧ oddEdges n k ≤ 1 + ⌈32 * Real.logb 2 X⌉₊}

theorem floorSet_finite (b : ℕ) (X : ℝ) : (floorSet b X).Finite := by
  refine (Finset.range (⌊X⌋₊ + 1)).finite_toSet.subset fun n hn => ?_
  obtain ⟨-, -, k, -, hX, -⟩ := hn
  refine Finset.mem_coe.mpr (Finset.mem_range.mpr (Nat.lt_succ_of_le (Nat.le_floor ?_)))
  simpa using hX 0 (Nat.zero_le _)

/-- Appending the edge `u → w` of the branch node `2^s w` to a fertile odd
path to `u` stays in the box and adds one odd edge. -/
theorem dPath_extend {X : ℝ} {d u w s n : ℕ} (hu : u % 2 = 1) (hus : 3 * u + 1 = 2 ^ s * w)
    (hsX : ((2 ^ s * w : ℕ) : ℝ) ≤ X) (h : DPath X d u n) :
    n % 2 = 1 ∧ ¬ 3 ∣ n ∧ ∃ k : ℕ, collatzC^[k] n = w ∧
      (∀ j ≤ k, (collatzC^[j] n : ℝ) ≤ X) ∧ oddEdges n k ≤ d + 1 := by
  obtain ⟨hn2, hn3, k, hk, hkX, hke⟩ := h
  refine ⟨hn2, hn3, (s + 1) + k, ?_, fun j hj => ?_, ?_⟩
  · have hd := L52.iterate_kid_add hu hus 0
    rw [add_zero, Function.iterate_zero, id] at hd
    rw [Function.iterate_add_apply, hk, hd]
  · rcases le_or_gt j k with hjk | hjk
    · exact hkX j hjk
    · have hsplit : collatzC^[j] n = collatzC^[j - k] u := by
        rw [← hk, ← Function.iterate_add_apply, Nat.sub_add_cancel hjk.le]
      have hle := L52.iterate_kid_le hu hus (i := j - k) (by omega) (by omega)
      rw [hsplit]
      exact le_trans (by exact_mod_cast hle) hsX
  · rw [add_comm (s + 1) k, oddEdges_add, hk, oddEdges_kid hu hus]
    omega

/-- `2^(N/32) ≥ X` for `N = ⌈32 log_2 X⌉`: `rho^N ≥ X`. -/
theorem le_rho_pow {X : ℝ} (hX : 0 < X) : X ≤ L149.rho ^ ⌈32 * Real.logb 2 X⌉₊ := by
  have h1 : Real.logb 2 X ≤ (⌈32 * Real.logb 2 X⌉₊ : ℝ) / 32 := by
    have := Nat.le_ceil (32 * Real.logb 2 X)
    linarith
  calc X = (2 : ℝ) ^ Real.logb 2 X := (Real.rpow_logb (by norm_num) (by norm_num) hX).symm
    _ ≤ (2 : ℝ) ^ ((⌈32 * Real.logb 2 X⌉₊ : ℝ) / 32) :=
        Real.rpow_le_rpow_of_exponent_le (by norm_num) h1
    _ = L149.rho ^ ⌈32 * Real.logb 2 X⌉₊ := by
        rw [L149.rho, ← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]
        congr 1
        ring

/-- The boxed floor with depth, for a fertile odd root `b` and real `X ≥ 64 b`. -/
theorem part1 {b : ℕ} (hb : b % 2 = 1) (hb3 : ¬ 3 ∣ b) {X : ℝ} (hX : 64 * (b : ℝ) ≤ X) :
    (236623599 / 222935164968095780060 : ℝ) * (X / b) ^ ((41 : ℝ) / 64) ≤
      ((floorSet b X).ncard : ℝ) := by
  have hb3' : b % 3 ≠ 0 := fun h => hb3 (Nat.dvd_of_mod_eq_zero h)
  obtain ⟨u, s, hu, hs1, hs6, hus⟩ := exists_seed' hb3'
  have hu1 : 1 ≤ u := by have := hu.1; omega
  have hbR : (0 : ℝ) < b := by
    have : 1 ≤ b := by omega
    exact_mod_cast this
  have huR : (0 : ℝ) < u := by exact_mod_cast hu1
  have hp6 : (2 : ℝ) ^ s ≤ 64 := by
    calc (2 : ℝ) ^ s ≤ 2 ^ 6 := pow_le_pow_right₀ (by norm_num) hs6
      _ = 64 := by norm_num
  have hkR : (3 : ℝ) * u + 1 = 2 ^ s * b := by exact_mod_cast hus
  have hultR : (3 : ℝ) * u < 64 * b := by nlinarith
  have hsX : ((2 ^ s * b : ℕ) : ℝ) ≤ X := by push_cast; nlinarith
  have hX0 : 0 < X := by linarith
  have hux : (u : ℝ) ≤ X := by linarith
  have hr1 : 1 ≤ X / u := by rw [le_div_iff₀ huR]; linarith
  have hrho : X / u ≤ 2 ^ 54 * L149.rho ^ ⌈32 * Real.logb 2 X⌉₊ := by
    have h1 : X / u ≤ X := div_le_self hX0.le (by exact_mod_cast hu1)
    have h2 := le_rho_pow hX0
    have h3 : 0 ≤ L149.rho ^ ⌈32 * Real.logb 2 X⌉₊ :=
      pow_nonneg (lt_trans one_pos L149.one_lt_rho).le _
    nlinarith
  have hH := lemmaH_range' ⌈32 * Real.logb 2 X⌉₊ u hu (X / u) hr1 hrho
  rw [Bound', div_mul_cancel₀ X huR.ne'] at hH
  have hsub : (dSet u ⌈32 * Real.logb 2 X⌉₊ X : Set ℕ) ⊆ floorSet b X := by
    intro n hn
    obtain ⟨h1, h2, k, hk, hkX, hke⟩ := dPath_extend hu.1 hus hsX
      (mem_dSet.mp (Finset.mem_coe.mp hn))
    exact ⟨h1, h2, k, hk, hkX, by omega⟩
  have hcount : ((dSet u ⌈32 * Real.logb 2 X⌉₊ X).card : ℝ) ≤ (floorSet b X).ncard := by
    have := Set.ncard_le_ncard hsub (floorSet_finite b X)
    rw [Set.ncard_coe_finset] at this
    exact_mod_cast this
  have hexp : (0 : ℝ) ≤ 41 / 64 := by norm_num
  have hxm0 : 0 ≤ X / b := div_nonneg hX0.le hbR.le
  have hc0 : (0 : ℝ) ≤ 236623599 / 222935164968095780060 := by norm_num
  have hr0 : 0 ≤ (X / u) ^ ((41 : ℝ) / 64) := Real.rpow_nonneg (by linarith) _
  have hcv := L149.one_le_cv hu.2.1
  have hmain : (X / u) ^ ((41 : ℝ) / 64) ≤
      L149.bigK * (floorSet b X).ncard := by
    calc (X / u) ^ ((41 : ℝ) / 64) ≤ L149.cv (u % 81) * (X / u) ^ ((41 : ℝ) / 64) :=
          le_mul_of_one_le_left hr0 hcv
      _ ≤ L149.bigK * (dSet u ⌈32 * Real.logb 2 X⌉₊ X).card := hH
      _ ≤ L149.bigK * (floorSet b X).ncard :=
          mul_le_mul_of_nonneg_left hcount L149.bigK_nonneg
  have hxmu : X / b ≤ 64 / 3 * (X / u) := by
    rw [div_le_iff₀ hbR, mul_div_assoc', div_mul_eq_mul_div, le_div_iff₀ huR]
    nlinarith
  have hpow : (X / b) ^ ((41 : ℝ) / 64) ≤
      (64 / 3 : ℝ) ^ ((41 : ℝ) / 64) * (X / u) ^ ((41 : ℝ) / 64) := by
    rw [← Real.mul_rpow (by norm_num) (by linarith)]
    exact Real.rpow_le_rpow hxm0 hxmu hexp
  have hcert := L149.cert_large
  have h64 : 0 ≤ (64 / 3 : ℝ) ^ ((41 : ℝ) / 64) := Real.rpow_nonneg (by norm_num) _
  have hP0 : (0 : ℝ) ≤ (floorSet b X).ncard := Nat.cast_nonneg _
  calc (236623599 / 222935164968095780060 : ℝ) * (X / b) ^ ((41 : ℝ) / 64)
      ≤ (236623599 / 222935164968095780060 : ℝ) *
        ((64 / 3 : ℝ) ^ ((41 : ℝ) / 64) * (L149.bigK * (floorSet b X).ncard)) := by
        refine mul_le_mul_of_nonneg_left (hpow.trans ?_) hc0
        exact mul_le_mul_of_nonneg_left hmain h64
    _ = (236623599 / 222935164968095780060 : ℝ) * (64 / 3 : ℝ) ^ ((41 : ℝ) / 64) *
        L149.bigK * (floorSet b X).ncard := by ring
    _ ≤ 1 * (floorSet b X).ncard := mul_le_mul_of_nonneg_right hcert hP0
    _ = (floorSet b X).ncard := one_mul _

/-! ## The inverse code on the charter path -/

/-- The charter-map form of L5412's inverse construction: the path from `v` down
to `w` stays below `256^n w` and has exactly `n` odd edges. -/
theorem reach_path' (n : ℕ) : ∀ w v : ℕ, Reach n w v →
    ∃ k : ℕ, collatzC^[k] v = w ∧ (∀ i ≤ k, collatzC^[i] v ≤ 256 ^ n * w) ∧
      oddEdges v k = n := by
  induction n with
  | zero =>
    intro w v h
    have h' : w = v := h
    subst h'
    exact ⟨0, rfl, fun i hi => by
      have : i = 0 := by omega
      subst this; simp, by simp [oddEdges]⟩
  | succ n ih =>
    intro w v h
    obtain ⟨s, u, hs1, hs2, he, hf, hr⟩ := h
    obtain ⟨k, hk, hb, hke⟩ := ih u v hr
    have hs : 2 ^ s ≤ 256 := by
      calc 2 ^ s ≤ 2 ^ 8 := Nat.pow_le_pow_right (by norm_num) hs2
        _ = 256 := by norm_num
    have hev : 2 ∣ 2 ^ s * w := dvd_mul_of_dvd_left (dvd_pow_self 2 (by omega)) w
    have hu_odd : u % 2 = 1 := by omega
    have hu256 : u ≤ 256 * w := by
      have : 2 ^ s * w ≤ 256 * w := Nat.mul_le_mul_right w hs
      omega
    have hpos : 0 < 256 ^ n := by positivity
    refine ⟨(s + 1) + k, ?_, fun i hi => ?_, ?_⟩
    · have hd := L52.iterate_kid_add hu_odd he 0
      rw [add_zero, Function.iterate_zero, id] at hd
      rw [Function.iterate_add_apply, hk, hd]
    · by_cases hik : i ≤ k
      · calc collatzC^[i] v ≤ 256 ^ n * u := hb i hik
          _ ≤ 256 ^ n * (256 * w) := Nat.mul_le_mul_left _ hu256
          _ = 256 ^ (n + 1) * w := by ring
      · have hsplit : collatzC^[i] v = collatzC^[i - k] u := by
          rw [← hk, ← Function.iterate_add_apply, Nat.sub_add_cancel (by omega)]
        have hle := L52.iterate_kid_le hu_odd he (i := i - k) (by omega) (by omega)
        rw [hsplit]
        calc collatzC^[i - k] u ≤ 2 ^ s * w := hle
          _ ≤ 256 * w := Nat.mul_le_mul_right w hs
          _ = 256 ^ 1 * w := by ring
          _ ≤ 256 ^ (n + 1) * w :=
              Nat.mul_le_mul_right _ (Nat.pow_le_pow_right (by norm_num) (by omega))
    · rw [add_comm (s + 1) k, oddEdges_add, hk, oddEdges_kid hu_odd he, hke]

/-! ## Supported lower entrances -/

/-- A leaf `y` of height `2D` (`y ≡ 2 mod 3`, `3D + 1 ≤ 4y`, `y < D`) is the
first boundary value of the new selected start `(8y - 1)/3`, so it lies in
`S_(2D)^-`. -/
theorem mem_SA {D y : ℕ} (hy3 : y % 3 = 2) (hy1 : 3 * D + 1 ≤ 4 * y) (hyD : y < D) :
    y ∈ SA (2 * D) := by
  classical
  set n := (8 * y - 1) / 3 with hn
  have h3n : 3 * n + 1 = 8 * y := by omega
  have hn2 : n % 2 = 1 := by omega
  have hn4 : n % 4 = 1 := by omega
  have e1 : collatzT n = 4 * y := by rw [collatzT_of_odd hn2]; omega
  have e2 : collatzT (4 * y) = 2 * y := by rw [collatzT_of_even (by omega)]; omega
  have e3 : collatzT (2 * y) = y := by rw [collatzT_of_even (by omega)]; omega
  have hfb : firstBoundary (2 * D) n = some y := by
    refine firstBoundary_some.mpr ⟨3, ?_, ?_, fun i hi => ?_⟩
    · simp only [Function.iterate_succ_apply, Function.iterate_zero, id, e1, e2, e3]
    · unfold InAnnulus; omega
    · unfold InAnnulus
      interval_cases i
      · simp only [Function.iterate_zero, id]; omega
      · simp only [Function.iterate_one, e1]; omega
      · simp only [Function.iterate_succ_apply, Function.iterate_zero, id, e1, e2]; omega
  have hw : 0 < w (2 * D) y := by
    unfold w
    refine Finset.card_pos.mpr ⟨n, Finset.mem_filter.mpr ⟨?_, hfb⟩⟩
    unfold NA
    simp only [Finset.mem_filter, Finset.mem_Ico]
    omega
  unfold SA
  simp only [Finset.mem_filter, Finset.mem_range]
  exact ⟨by omega, hw⟩

/-! ## The selected-support code across heights `A` and `2A` -/

theorem part2 {b : ℕ} (hb : b % 2 = 1) (hb3 : ¬ 3 ∣ b) {A : ℕ} (hA : IsDyadic A)
    (hX : 64 * (b : ℝ) ≤ ((A : ℝ) / 2 - 1) / 2 ^ 40) :
    ∃ E₁ E₂ : Finset ℕ, E₁ ⊆ SA A ∧ E₂ ⊆ SA (2 * A) ∧ Disjoint E₁ E₂ ∧
      (236623599 / 222935164968095780060 : ℝ) / 9330 *
          ((((A : ℝ) / 2 - 1) / 2 ^ 40) / b) ^ ((41 : ℝ) / 64) ≤
        (E₁.card : ℝ) + (E₂.card : ℝ) ∧
      ∀ e ∈ E₁ ∪ E₂, ∃ k : ℕ, collatzC^[k] (oddPart e) = b ∧
        (∀ j ≤ k, collatzC^[j] (oddPart e) < A / 2) ∧
        oddEdges (oddPart e) k ≤
          6 + ⌈32 * Real.logb 2 (((A : ℝ) / 2 - 1) / 2 ^ 40)⌉₊ := by
  classical
  obtain ⟨k, hk2, hAk⟩ := hA
  obtain ⟨K, rfl⟩ : ∃ K, k = K + 1 := ⟨k - 1, by omega⟩
  have hAK : A = 2 * 2 ^ K := by rw [hAk, pow_succ]; ring
  have hAR : (A : ℝ) / 2 = 2 ^ K := by rw [hAK]; push_cast; ring
  set X : ℝ := ((A : ℝ) / 2 - 1) / 2 ^ 40 with hXdef
  have hb1 : (1 : ℝ) ≤ b := by
    have : 1 ≤ b := by omega
    exact_mod_cast this
  have hX128 : (1 : ℝ) ≤ X := by linarith
  have hX0 : 0 ≤ X := by linarith
  set Xn := ⌊X⌋₊ with hXn
  have hXnX : (Xn : ℝ) ≤ X := Nat.floor_le hX0
  have hXnA : 2 ^ 40 * Xn + 1 ≤ 2 ^ K := by
    have h1 : (2 : ℝ) ^ 40 * Xn ≤ (2 : ℝ) ^ K - 1 := by
      have : (2 : ℝ) ^ 40 * X = (2 : ℝ) ^ K - 1 := by rw [hXdef, hAR]; field_simp
      nlinarith
    have h2 : ((2 ^ 40 * Xn + 1 : ℕ) : ℝ) ≤ ((2 ^ K : ℕ) : ℝ) := by push_cast; linarith
    exact_mod_cast h2
  -- the fertile odd starts of part 1
  have hfin := floorSet_finite b X
  set Q := hfin.toFinset with hQdef
  have hQcard : ((floorSet b X).ncard : ℝ) = Q.card := by
    rw [Set.ncard_eq_toFinset_card _ hfin]
  have hQ : ∀ n ∈ Q, n % 2 = 1 ∧ ¬ 3 ∣ n ∧ ∃ k, collatzC^[k] n = b ∧
      (∀ j ≤ k, collatzC^[j] n ≤ Xn) ∧ oddEdges n k ≤ 1 + ⌈32 * Real.logb 2 X⌉₊ := by
    intro n hn
    obtain ⟨h1, h2, kk, hkk, hj, he⟩ := (Set.Finite.mem_toFinset hfin).mp hn
    exact ⟨h1, h2, kk, hkk, fun j hjk => Nat.le_floor (hj j hjk), he⟩
  have hpart1 := part1 hb hb3 hX
  rw [hQcard] at hpart1
  -- the inverse code
  have H : ∀ w : ℕ, ∃ n v : ℕ, ¬ 3 ∣ w → (1 ≤ n ∧ n ≤ 5 ∧ Reach n w v ∧ Good v) := by
    intro w
    by_cases hw : 3 ∣ w
    · exact ⟨0, 0, fun h => absurd hw h⟩
    · obtain ⟨n, v, h⟩ := exists_good_chain hw
      exact ⟨n, v, fun _ => h⟩
  choose nn g hg using H
  set V := Q.image g with hVdef
  have hc2 : Q.card ≤ 9330 * V.card := by
    refine Finset.card_le_mul_card_image Q 9330 (fun v _ => ?_)
    obtain ⟨F, hF, hFm⟩ := reach_fiber_all v
    calc _ ≤ F.card := by
          refine Finset.card_le_card (fun w hw => ?_)
          obtain ⟨hwQ, hgw⟩ := Finset.mem_filter.mp hw
          have h := hg w (hQ w hwQ).2.1
          exact hFm (nn w) w h.1 h.2.1 (by rw [← hgw]; exact h.2.2.1)
      _ ≤ 9330 := hF
  have hV : ∀ v ∈ V, v % 2 = 1 ∧ ¬ 3 ∣ v ∧ Good v ∧ ∃ kv, collatzC^[kv] v = b ∧
      (∀ j ≤ kv, collatzC^[j] v ≤ 2 ^ 40 * Xn) ∧
      oddEdges v kv ≤ 6 + ⌈32 * Real.logb 2 X⌉₊ := by
    intro v hv
    obtain ⟨w, hwQ, rfl⟩ := Finset.mem_image.mp hv
    obtain ⟨hw2, hw3, kw, hkw, hbw, hew⟩ := hQ w hwQ
    have h := hg w hw3
    obtain ⟨hodd, hf⟩ := reach_odd (nn w) w (g w) h.2.2.1 h.1
    refine ⟨hodd, hf, h.2.2.2, ?_⟩
    obtain ⟨k1, hk1, hb1', hke1⟩ := reach_path' (nn w) w (g w) h.2.2.1
    have hpow : 256 ^ (nn w) ≤ 2 ^ 40 := by
      calc 256 ^ (nn w) ≤ 256 ^ 5 := Nat.pow_le_pow_right (by norm_num) h.2.1
        _ = 2 ^ 40 := by norm_num
    have hwX : w ≤ Xn := by simpa using hbw 0 (Nat.zero_le _)
    refine ⟨kw + k1, ?_, fun j hj => ?_, ?_⟩
    · rw [Function.iterate_add_apply, hk1]; exact hkw
    · by_cases hjk : j ≤ k1
      · calc collatzC^[j] (g w) ≤ 256 ^ (nn w) * w := hb1' j hjk
          _ ≤ 2 ^ 40 * Xn := Nat.mul_le_mul hpow hwX
      · have : j = (j - k1) + k1 := by omega
        rw [this, Function.iterate_add_apply, hk1]
        calc collatzC^[j - k1] w ≤ Xn := hbw _ (by omega)
          _ ≤ 2 ^ 40 * Xn := Nat.le_mul_of_pos_left _ (by positivity)
    · rw [add_comm kw k1, oddEdges_add, hk1, hke1]
      have := h.2.1
      omega
  -- the tops
  set mm : ℕ → ℕ := fun v => v * 2 ^ (K - 1 - Nat.log 2 v) with hmm
  have hvA : ∀ v ∈ V, v < 2 ^ K := by
    intro v hv
    obtain ⟨-, -, -, kv, -, hbd, -⟩ := hV v hv
    have := hbd 0 (Nat.zero_le _)
    simp only [Function.iterate_zero, id] at this
    omega
  have hleaf : ∀ v ∈ V, mm v < 2 ^ K ∧ 3 * 2 ^ K + 1 ≤ 4 * mm v ∧ ¬ 3 ∣ mm v := by
    intro v hv
    obtain ⟨-, hv3, hgood, -⟩ := hV v hv
    obtain ⟨l1, l2, l3⟩ := leaf_facts (e := K - 1 - Nat.log 2 v) hv3 hgood (hvA v hv) rfl
    exact ⟨by simpa only [hmm] using l1, by simpa only [hmm] using l2,
      by simpa only [hmm] using l3⟩
  have hinj : ∀ v ∈ V, ∀ v' ∈ V, mm v = mm v' → v = v' := by
    intro v hv v' hv' h
    exact odd_mul_pow_inj (hV v hv).1 (hV v' hv').1 h
  have hsplit := Finset.card_filter_add_card_filter_not (s := V) (fun v => mm v % 3 = 2)
  refine ⟨(V.filter fun v => mm v % 3 = 2).image mm,
    (V.filter fun v => ¬ mm v % 3 = 2).image (fun v => 2 * mm v), ?_, ?_, ?_, ?_, ?_⟩
  · intro y hy
    obtain ⟨v, hv, rfl⟩ := Finset.mem_image.mp hy
    obtain ⟨hvV, hv1⟩ := Finset.mem_filter.mp hv
    obtain ⟨l1, l2, l3⟩ := hleaf v hvV
    rw [hAK]
    exact mem_SA hv1 l2 l1
  · intro y hy
    obtain ⟨v, hv, rfl⟩ := Finset.mem_image.mp hy
    obtain ⟨hvV, hv1⟩ := Finset.mem_filter.mp hv
    obtain ⟨l1, l2, l3⟩ := hleaf v hvV
    rw [hAK, ← mul_assoc, mul_comm 2 2, mul_assoc]
    exact mem_SA (by omega) (by omega) (by omega)
  · rw [Finset.disjoint_left]
    intro y hy1 hy2
    obtain ⟨v, hv, rfl⟩ := Finset.mem_image.mp hy1
    obtain ⟨v', hv', h'⟩ := Finset.mem_image.mp hy2
    obtain ⟨l1, l2, l3⟩ := hleaf v (Finset.mem_filter.mp hv).1
    obtain ⟨l1', l2', l3'⟩ := hleaf v' (Finset.mem_filter.mp hv').1
    omega
  · have hc1 : ((V.filter fun v => mm v % 3 = 2).image mm).card =
        (V.filter fun v => mm v % 3 = 2).card :=
      Finset.card_image_of_injOn (fun v hv v' hv' h =>
        hinj v (Finset.mem_filter.mp hv).1 v' (Finset.mem_filter.mp hv').1 h)
    have hc2' : ((V.filter fun v => ¬ mm v % 3 = 2).image (fun v => 2 * mm v)).card =
        (V.filter fun v => ¬ mm v % 3 = 2).card :=
      Finset.card_image_of_injOn (fun v hv v' hv' h =>
        hinj v (Finset.mem_filter.mp hv).1 v' (Finset.mem_filter.mp hv').1 (by simpa using h))
    rw [hc1, hc2']
    have hcast : (((V.filter fun v => mm v % 3 = 2).card : ℕ) : ℝ) +
        (((V.filter fun v => ¬ mm v % 3 = 2).card : ℕ) : ℝ) = (V.card : ℝ) := by
      exact_mod_cast hsplit
    rw [hcast]
    have hQV : (Q.card : ℝ) ≤ 9330 * V.card := by exact_mod_cast hc2
    rw [div_mul_eq_mul_div, div_le_iff₀ (by norm_num)]
    linarith
  · intro e he
    have key : ∀ v ∈ V, ∀ t : ℕ, e = 2 ^ t * v → ∃ k : ℕ, collatzC^[k] (oddPart e) = b ∧
        (∀ j ≤ k, collatzC^[j] (oddPart e) < A / 2) ∧
        oddEdges (oddPart e) k ≤ 6 + ⌈32 * Real.logb 2 X⌉₊ := by
      intro v hv t het
      obtain ⟨hodd, -, -, kv, hkv, hbd, hev⟩ := hV v hv
      have hop : oddPart e = v := by
        rw [het]; exact oddPart_two_pow_mul (Nat.odd_iff.mpr hodd)
      rw [hop]
      refine ⟨kv, hkv, fun j hj => ?_, hev⟩
      have := hbd j hj
      omega
    rcases Finset.mem_union.mp he with he | he
    · obtain ⟨v, hv, rfl⟩ := Finset.mem_image.mp he
      exact key v (Finset.mem_filter.mp hv).1 (K - 1 - Nat.log 2 v) (by simp only [hmm]; ring)
    · obtain ⟨v, hv, rfl⟩ := Finset.mem_image.mp he
      exact key v (Finset.mem_filter.mp hv).1 (K - 1 - Nat.log 2 v + 1)
        (by simp only [hmm]; rw [pow_succ]; ring)

/-- The statement of claim L5428. -/
theorem claim : statement := by
  intro b hb hb3
  exact ⟨fun X hX => part1 hb hb3 hX, fun A hA hX => part2 hb hb3 hA hX⟩

end Collatz.L5428
