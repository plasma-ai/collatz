/-
Collatz/ModelsComputation/L7809_FiniteRecordForest/Proof.lean -- proof of claim L7809.

Wiki claim: wiki/theory/models_computation/pair_trace/L7809_finite_record_forest
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Edges: `ExitData n k z` says `z = T^k n` is the first value above `n` after `k`
  steps; it determines `S n` and `exitIdx n`. A pigeonhole on `[1, n]` shows
  that an exit happens within `n` steps (the bounded search) and that the
  cemetery is the repeat in `[1, n]`; the affine datum `2^k T^k n = 3^o n + b`
  is an induction on `k`.
* Record sources: a running record `z` of `y` is first hit at its `τ`
  (`firstHit_of_record`). Extending a record source `y` of `n` along the edge
  `n → z = S n` gives a record source of `z` with clock multiplied by
  `kappa_n` and one more record (`extend_record`); conversely a record
  source `y < z` of `z` splits at the last record before `z`
  (`split_record`), which is unique (`record_unique`). This gives the
  recurrence of `P_z` as a disjoint union (`P_recurrence`) and, evaluated at
  `(1/2, 1)`, that of `J_z`.
* Demand: for odd `x` and `z = Tx`, the sources paying at `x` are exactly the
  record sources `y < z` of `z` (their last step is `x`, because the other
  predecessor `2z` exceeds `z`), with `h_z = (3/2) h_x` and one more record,
  which gives the demand formula (`recordDemand_formula`) and, using
  `A/((A+r-1)(A+r)) ≤ 1/A`, the bound by `J_z - 2^(-z)`.
* Consequences of `J_z ≤ 4/3`: the record Bellman inequality follows from
  L7808's equivalent form and `16/27`; an unbounded orbit has record endpoints
  `Z` with `J_Z ≥ 2^(-n) (Z / (n exp(K/3)))^2` (L6000 through L7800), so every
  orbit is bounded, which gives L529 and, with the source tail bound
  `∑ y^(-2) < ∞`, the uniform tightness of the trace.
-/
import Collatz.ModelsComputation.L7809_FiniteRecordForest.Statement
import Collatz.ModelsComputation.L7808_OddRecordClockTransfer.Proof
import Mathlib

namespace Collatz.L7809

open Filter Collatz.L7800 Collatz.L7808

/-! Exit data -/

/-- `z = T^k n` is the first value above `n`, reached after `k` steps. -/
def ExitData (n k z : ℕ) : Prop :=
  n < collatzT^[k] n ∧ (∀ j < k, collatzT^[j] n ≤ n) ∧ collatzT^[k] n = z

theorem exitIdx_spec {n : ℕ} (h : ∃ k, n < collatzT^[k] n) : n < collatzT^[exitIdx n] n :=
  Nat.sInf_mem (s := {k | n < collatzT^[k] n}) h

theorem le_of_lt_exitIdx {n j : ℕ} (hj : j < exitIdx n) : collatzT^[j] n ≤ n := by
  have := Nat.notMem_of_lt_sInf (s := {k | n < collatzT^[k] n}) hj
  simpa using this

theorem exitData_of_exists {n : ℕ} (h : ∃ k, n < collatzT^[k] n) :
    ExitData n (exitIdx n) (collatzT^[exitIdx n] n) :=
  ⟨exitIdx_spec h, fun _ hj => le_of_lt_exitIdx hj, rfl⟩

theorem exitData_unique {n k k' z z' : ℕ} (h : ExitData n k z) (h' : ExitData n k' z') :
    k = k' := by
  by_contra hne
  rcases lt_or_gt_of_ne hne with hlt | hlt
  · exact absurd (h'.2.1 k hlt) (not_le.mpr h.1)
  · exact absurd (h.2.1 k' hlt) (not_le.mpr h'.1)

theorem S_eq_some_iff {n z : ℕ} : S n = some z ↔ ∃ k, ExitData n k z := by
  classical
  constructor
  · intro h
    unfold S at h
    split_ifs at h with hex
    · cases h
      exact ⟨_, exitData_of_exists hex⟩
  · rintro ⟨k, hk⟩
    have hex : ∃ k, n < collatzT^[k] n := ⟨k, hk.1⟩
    have hidx : exitIdx n = k := exitData_unique (exitData_of_exists hex) hk
    unfold S
    simp only [hex, ↓reduceIte, hidx, hk.2.2]

theorem exitIdx_eq {n k z : ℕ} (h : ExitData n k z) : exitIdx n = k :=
  exitData_unique (exitData_of_exists ⟨k, h.1⟩) h

theorem S_eq_none_iff {n : ℕ} : S n = none ↔ ∀ k, collatzT^[k] n ≤ n := by
  classical
  unfold S
  split_ifs with hex
  · simp only [false_iff, not_forall, not_le]
    exact hex
  · simp only [true_iff]
    push Not at hex
    exact hex

/-! Pigeonhole inside `[1, n]` -/

theorem orbit_prefix {n i j : ℕ} (hij : i < j) (h : collatzT^[i] n = collatzT^[j] n) (m : ℕ) :
    ∃ k < j, collatzT^[m] n = collatzT^[k] n := by
  by_cases hm : m < j
  · exact ⟨m, hm, rfl⟩
  · have hper : Function.IsPeriodicPt collatzT (j - i) (collatzT^[i] n) := by
      show collatzT^[j - i] (collatzT^[i] n) = collatzT^[i] n
      rw [← Function.iterate_add_apply, Nat.sub_add_cancel hij.le, ← h]
    refine ⟨(m - i) % (j - i) + i, ?_, ?_⟩
    · have := Nat.mod_lt (m - i) (show 0 < j - i by omega)
      omega
    · have e1 : collatzT^[m] n = collatzT^[m - i] (collatzT^[i] n) := by
        rw [← Function.iterate_add_apply, Nat.sub_add_cancel (by omega)]
      rw [e1, Function.iterate_add_apply, hper.iterate_mod_apply]

theorem repeat_of_forall_le {n : ℕ} (hn : 0 < n) (h : ∀ k ≤ n, collatzT^[k] n ≤ n) :
    OrbitRepeats n := by
  have hmaps : ∀ k ∈ Finset.range (n + 1), collatzT^[k] n ∈ Finset.Icc 1 n := by
    intro k hk
    rw [Finset.mem_range] at hk
    rw [Finset.mem_Icc]
    exact ⟨iter_pos hn k, h k (by omega)⟩
  obtain ⟨i, hi, j, hj, hne, heq⟩ :=
    Finset.exists_ne_map_eq_of_card_lt_of_maps_to (by simp) hmaps
  rw [Finset.mem_range] at hi hj
  rcases lt_or_gt_of_ne hne with hlt | hlt
  · exact ⟨i, j, hlt, by omega, heq, fun k hk => h k (by omega)⟩
  · exact ⟨j, i, hlt, by omega, heq.symm, fun k hk => h k (by omega)⟩

theorem S_none_iff_repeats {n : ℕ} (hn : 0 < n) : S n = none ↔ OrbitRepeats n := by
  rw [S_eq_none_iff]
  constructor
  · intro h
    exact repeat_of_forall_le hn (fun k _ => h k)
  · rintro ⟨i, j, hij, hjn, heq, hle⟩ m
    obtain ⟨k, hk, hmk⟩ := orbit_prefix hij heq m
    rw [hmk]
    exact hle k hk.le

theorem exitIdx_le {n : ℕ} (hn : 0 < n) {z : ℕ} (h : S n = some z) : exitIdx n ≤ n := by
  obtain ⟨k, hk⟩ := S_eq_some_iff.mp h
  rw [exitIdx_eq hk]
  by_contra hlt
  push Not at hlt
  have hrep := repeat_of_forall_le hn (fun j hj => hk.2.1 j (by omega))
  have hnone := (S_none_iff_repeats hn).mpr hrep
  rw [h] at hnone
  cases hnone

theorem S_eq_search {n : ℕ} (hn : 0 < n) :
    S n = (exitSearch n).map (fun k => collatzT^[k] n) := by
  cases hS : S n with
  | none =>
    have hall := S_eq_none_iff.mp hS
    unfold exitSearch
    rw [List.find?_eq_none.mpr]
    · rfl
    · intro k _
      simpa using hall k
  | some z =>
    obtain ⟨k, hk⟩ := S_eq_some_iff.mp hS
    have hkn : k ≤ n := by
      have := exitIdx_le hn hS
      rwa [exitIdx_eq hk] at this
    have hfind : exitSearch n = some k := by
      unfold exitSearch
      rw [List.find?_eq_some_iff_append]
      refine ⟨by simpa using hk.1, List.range k, List.range' (k + 1) (n - k), ?_, ?_⟩
      · have h1 : n + 1 = k + (n - k + 1) := by omega
        rw [List.range_eq_range', List.range_eq_range', h1, ← List.range'_append_1, zero_add,
          List.range'_succ]
      · intro a ha
        rw [List.mem_range] at ha
        simpa using hk.2.1 a ha
    rw [hfind]
    simp [hk.2.2]

/-! The affine datum -/

theorem affine (y m : ℕ) : ∃ b : ℕ, 2 ^ m * collatzT^[m] y = 3 ^ oddCount y m * y + b := by
  induction m with
  | zero => exact ⟨0, by simp [oddCount]⟩
  | succ m ih =>
    obtain ⟨b, hb⟩ := ih
    rw [oddCount_succ, Function.iterate_succ_apply', pow_succ]
    generalize collatzT^[m] y = w at hb ⊢
    rcases Nat.mod_two_eq_zero_or_one w with h | h
    · have h1 := two_mul_T_even h
      have : ¬ w % 2 = 1 := by omega
      simp only [this, ite_false, add_zero]
      refine ⟨b, ?_⟩
      have h2 : 2 ^ m * 2 * collatzT w = 2 ^ m * (2 * collatzT w) := by ring
      rw [h2, h1]
      exact hb
    · have h1 := two_mul_T_odd h
      refine ⟨3 * b + 2 ^ m, ?_⟩
      simp only [h, ite_true, pow_add, pow_one]
      have h2 : 2 ^ m * 2 * collatzT w = 2 ^ m * (2 * collatzT w) := by ring
      rw [h2, h1]
      nlinarith [hb]

/-! Record sources -/

theorem iter_add' (y a b : ℕ) :
    collatzT^[a + b] y = collatzT^[b] (collatzT^[a] y) := by
  rw [add_comm, Function.iterate_add_apply]

theorem firstHit_of_record {z y τ : ℕ} (h : collatzT^[τ] y = z)
    (hlt : ∀ j < τ, collatzT^[j] y < z) : firstHit z y = τ := by
  have hle := firstHit_le h
  by_contra hne
  have hl : firstHit z y < τ := lt_of_le_of_ne hle hne
  have := hlt _ hl
  rw [firstHit_spec ⟨τ, h⟩] at this
  exact lt_irrefl _ this

theorem le_of_record {z y : ℕ} (h : IsRecordSource z y) : y ≤ z := by
  obtain ⟨τ, hτ, hlt⟩ := h
  rcases Nat.eq_zero_or_pos τ with rfl | hpos
  · simp only [Function.iterate_zero, id_eq] at hτ
    omega
  · have := hlt 0 hpos
    simpa using this.le

theorem exitData_pos {n e z : ℕ} (hx : ExitData n e z) : 0 < e := by
  rcases Nat.eq_zero_or_pos e with rfl | h
  · exact absurd hx.1 (by simp)
  · exact h

theorem lt_of_exitData {n e z : ℕ} (hx : ExitData n e z) : n < z := by
  have := hx.1
  rwa [hx.2.2] at this

theorem extend_record {n e z y j0 : ℕ} (hx : ExitData n e z)
    (hj0 : collatzT^[j0] y = n) (hlt0 : ∀ j < j0, collatzT^[j] y < n) :
    collatzT^[j0 + e] y = z ∧ (∀ j < j0 + e, collatzT^[j] y < z) ∧
      firstHit z y = j0 + e ∧ firstHit n y = j0 ∧
      hitClock z y = edgeClock n * hitClock n y ∧
      recordCount y (firstHit z y) = recordCount y (firstHit n y) + 1 := by
  have hnz := lt_of_exitData hx
  have h1 : collatzT^[j0 + e] y = z := by
    rw [iter_add', hj0]; exact hx.2.2
  have h2 : ∀ j < j0 + e, collatzT^[j] y < z := by
    intro j hj
    by_cases hjj : j < j0
    · exact lt_trans (hlt0 j hjj) hnz
    · obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le (not_lt.mp hjj)
      have hk : k < e := by omega
      have := hx.2.1 k hk
      rw [iter_add', hj0]
      omega
  have hfz := firstHit_of_record h1 h2
  have hfn := firstHit_of_record hj0 hlt0
  refine ⟨h1, h2, hfz, hfn, ?_, ?_⟩
  · rw [hitClock_of_hit ⟨_, h1⟩, hitClock_of_hit ⟨_, hj0⟩, hfz, hfn]
    unfold clockAt edgeClock edgeOdd
    rw [exitIdx_eq hx, oddCount_add, hj0, pow_add, pow_add]
    field_simp
  · rw [hfz, hfn]
    have hflat : ∀ k, k < e → recordCount y (j0 + k) = recordCount y j0 := by
      intro k
      induction k with
      | zero => intro _; rfl
      | succ k ih =>
        intro hk
        rw [← add_assoc, recordCount_succ, ih (by omega)]
        have hle : collatzT^[j0 + k + 1] y ≤ n := by
          have e1 : j0 + k + 1 = j0 + (k + 1) := by omega
          rw [e1, iter_add' y j0 (k + 1), hj0]; exact hx.2.1 (k + 1) hk
        have hrm : n ≤ runMax y (j0 + k) := by
          rw [← hj0]; exact le_runMax (by omega)
        have : ¬ runMax y (j0 + k) < collatzT^[j0 + k + 1] y := by omega
        rw [if_neg this, add_zero]
    obtain ⟨e', he⟩ : ∃ e', e = e' + 1 := ⟨e - 1, by have := exitData_pos hx; omega⟩
    subst he
    rw [← add_assoc, recordCount_succ, hflat e' (by omega)]
    have : runMax y (j0 + e') < collatzT^[j0 + e' + 1] y := by
      rw [runMax_lt_iff]
      intro j hj
      have := h2 j (by omega)
      have h3 : collatzT^[j0 + e' + 1] y = z := h1
      omega
    rw [if_pos this]

theorem split_record {z y : ℕ} (hy : 0 < y) (hyz : y < z) (h : IsRecordSource z y) :
    ∃ n e j0 : ℕ, 0 < n ∧ n < z ∧ ExitData n e z ∧ collatzT^[j0] y = n ∧
      ∀ j < j0, collatzT^[j] y < n := by
  obtain ⟨τ, hτ, hlt⟩ := h
  have hτpos : 0 < τ := by
    rcases Nat.eq_zero_or_pos τ with rfl | hpos
    · simp only [Function.iterate_zero, id_eq] at hτ
      omega
    · exact hpos
  set m := (Finset.range τ).sup (fun j => collatzT^[j] y) with hm
  obtain ⟨j1, hj1, hmj1⟩ := Finset.exists_mem_eq_sup (Finset.range τ)
    ⟨0, Finset.mem_range.mpr hτpos⟩ (fun j => collatzT^[j] y)
  have hex : ∃ j, collatzT^[j] y = m := ⟨j1, hmj1.symm⟩
  classical
  set j0 := Nat.find hex with hj0def
  have hj0 : collatzT^[j0] y = m := Nat.find_spec hex
  have hj0le : j0 ≤ j1 := Nat.find_min' hex hmj1.symm
  have hj1τ : j1 < τ := Finset.mem_range.mp hj1
  have hlem : ∀ j < τ, collatzT^[j] y ≤ m := fun j hj =>
    Finset.le_sup (f := fun j => collatzT^[j] y) (Finset.mem_range.mpr hj)
  have hmz : m < z := by rw [hm.trans hmj1]; exact hlt j1 hj1τ
  have hmin : ∀ j < j0, collatzT^[j] y < m := by
    intro j hj
    have hne : collatzT^[j] y ≠ m := fun h => Nat.find_min hex hj h
    exact lt_of_le_of_ne (hlem j (by omega)) hne
  have hT : collatzT^[τ - j0] m = z := by
    rw [← hj0, ← iter_add', Nat.add_sub_cancel' (by omega)]
    exact hτ
  refine ⟨m, τ - j0, j0, ?_, hmz, ⟨?_, ?_, hT⟩, hj0, hmin⟩
  · rw [← hj0]; exact iter_pos hy j0
  · rw [hT]; exact hmz
  · intro k hk
    have h := hlem (j0 + k) (by omega)
    rw [iter_add', hj0] at h
    exact h

theorem record_unique_aux {n1 e1 z y j1 j2 n2 : ℕ} (hx1 : ExitData n1 e1 z)
    (hj1 : collatzT^[j1] y = n1) (hj2 : collatzT^[j2] y = n2)
    (hl2 : ∀ j < j2, collatzT^[j] y < n2) (hjj : j1 < j2) (hτ : j2 < j1 + e1) : False := by
  have h1 := hx1.2.1 (j2 - j1) (by omega)
  have h2 : collatzT^[j2 - j1] n1 = n2 := by
    rw [← hj1, ← iter_add', Nat.add_sub_cancel' hjj.le]
    exact hj2
  have h3 := hl2 j1 hjj
  rw [hj1] at h3
  omega

theorem record_unique {z y n1 n2 e1 e2 j1 j2 : ℕ} (hx1 : ExitData n1 e1 z)
    (hx2 : ExitData n2 e2 z) (hj1 : collatzT^[j1] y = n1) (hl1 : ∀ j < j1, collatzT^[j] y < n1)
    (hj2 : collatzT^[j2] y = n2) (hl2 : ∀ j < j2, collatzT^[j] y < n2) : n1 = n2 := by
  have f1 := (extend_record hx1 hj1 hl1).2.2.1
  have f2 := (extend_record hx2 hj2 hl2).2.2.1
  have p1 := exitData_pos hx1
  have p2 := exitData_pos hx2
  rcases lt_trichotomy j1 j2 with hlt | heq | hgt
  · exact (record_unique_aux hx1 hj1 hj2 hl2 hlt (by omega)).elim
  · rw [← hj1, ← hj2, heq]
  · exact (record_unique_aux hx2 hj2 hj1 hl1 hgt (by omega)).elim

/-! The record polynomial -/

open scoped Classical in
/-- The positive record sources `y ≤ z` of `z`. -/
noncomputable def srcs (z : ℕ) : Finset ℕ :=
  (Finset.range (z + 1)).filter (fun y => 0 < y ∧ IsRecordSource z y)

open scoped Classical in
/-- The edges `n < z` of the forest with `S n = z`. -/
noncomputable def nodes (z : ℕ) : Finset ℕ :=
  (Finset.Ico 1 z).filter (fun n => S n = some z)

open scoped Classical in
theorem mem_srcs {z y : ℕ} : y ∈ srcs z ↔ 0 < y ∧ IsRecordSource z y := by
  unfold srcs
  rw [Finset.mem_filter, Finset.mem_range]
  constructor
  · exact fun h => h.2
  · intro h
    exact ⟨Nat.lt_succ_of_le (le_of_record h.2), h⟩

open scoped Classical in
theorem mem_nodes {z n : ℕ} : n ∈ nodes z ↔ 1 ≤ n ∧ n < z ∧ S n = some z := by
  unfold nodes
  rw [Finset.mem_filter, Finset.mem_Ico]
  tauto

/-- The monomial of the source `y` in `P_z`. -/
noncomputable def term (z y : ℕ) : MvPolynomial (Fin 2) ℝ :=
  MvPolynomial.C (hitClock z y ^ 2) * MvPolynomial.X 0 ^ y *
    MvPolynomial.X 1 ^ recordCount y (firstHit z y)

theorem P_eq (z : ℕ) : P z = ∑ y ∈ srcs z, term z y := rfl

theorem self_mem_srcs {z : ℕ} (hz : 0 < z) : z ∈ srcs z :=
  mem_srcs.mpr ⟨hz, 0, rfl, fun j hj => absurd hj (Nat.not_lt_zero j)⟩

theorem term_self {z : ℕ} : term z z = MvPolynomial.X 0 ^ z := by
  have h0 : firstHit z z = 0 := Nat.le_zero.mp (firstHit_le (m := 0) rfl)
  simp [term, h0, hitClock_self, recordCount]

theorem srcs_erase {z : ℕ} : (srcs z).erase z = (nodes z).biUnion srcs := by
  ext y
  rw [Finset.mem_erase, Finset.mem_biUnion]
  constructor
  · rintro ⟨hyz, hy⟩
    obtain ⟨hy0, hrec⟩ := mem_srcs.mp hy
    have hlt : y < z := lt_of_le_of_ne (le_of_record hrec) hyz
    obtain ⟨n, e, j0, hn, hnz, hx, hj0, hlt0⟩ := split_record hy0 hlt hrec
    exact ⟨n, mem_nodes.mpr ⟨hn, hnz, S_eq_some_iff.mpr ⟨e, hx⟩⟩,
      mem_srcs.mpr ⟨hy0, j0, hj0, hlt0⟩⟩
  · rintro ⟨n, hn, hy⟩
    obtain ⟨hn1, hnz, hS⟩ := mem_nodes.mp hn
    obtain ⟨hy0, j0, hj0, hlt0⟩ := mem_srcs.mp hy
    obtain ⟨e, hx⟩ := S_eq_some_iff.mp hS
    obtain ⟨h1, h2, -⟩ := extend_record hx hj0 hlt0
    have hyn : y ≤ n := le_of_record ⟨j0, hj0, hlt0⟩
    exact ⟨by omega, mem_srcs.mpr ⟨hy0, j0 + e, h1, h2⟩⟩

theorem srcs_disjoint {z : ℕ} :
    (↑(nodes z) : Set ℕ).PairwiseDisjoint srcs := by
  intro n1 hn1 n2 hn2 hne
  rw [Function.onFun, Finset.disjoint_left]
  intro y hy1 hy2
  obtain ⟨-, -, hS1⟩ := mem_nodes.mp hn1
  obtain ⟨-, -, hS2⟩ := mem_nodes.mp hn2
  obtain ⟨e1, hx1⟩ := S_eq_some_iff.mp hS1
  obtain ⟨e2, hx2⟩ := S_eq_some_iff.mp hS2
  obtain ⟨-, j1, hj1, hl1⟩ := mem_srcs.mp hy1
  obtain ⟨-, j2, hj2, hl2⟩ := mem_srcs.mp hy2
  exact hne (record_unique hx1 hx2 hj1 hl1 hj2 hl2)

theorem term_step {z n y : ℕ} (hn : n ∈ nodes z) (hy : y ∈ srcs n) :
    term z y = MvPolynomial.X 1 * (MvPolynomial.C (edgeClock n ^ 2) * term n y) := by
  obtain ⟨-, -, hS⟩ := mem_nodes.mp hn
  obtain ⟨e, hx⟩ := S_eq_some_iff.mp hS
  obtain ⟨-, j0, hj0, hlt0⟩ := mem_srcs.mp hy
  obtain ⟨-, -, -, -, hclock, hrec⟩ := extend_record hx hj0 hlt0
  unfold term
  rw [hclock, hrec, mul_pow, map_mul, pow_succ]
  ring

theorem P_recurrence {z : ℕ} (hz : 0 < z) :
    P z = MvPolynomial.X 0 ^ z + MvPolynomial.X 1 *
      ∑ n ∈ nodes z, MvPolynomial.C (edgeClock n ^ 2) * P n := by
  rw [P_eq, ← Finset.add_sum_erase _ _ (self_mem_srcs hz), term_self, srcs_erase,
    Finset.sum_biUnion srcs_disjoint, Finset.mul_sum]
  congr 1
  refine Finset.sum_congr rfl fun n hn => ?_
  rw [Finset.sum_congr rfl fun y hy => term_step hn hy, ← Finset.mul_sum, ← Finset.mul_sum, P_eq]

theorem J_eq {z : ℕ} : J z = ∑ y ∈ srcs z, hitClock z y ^ 2 * (1 / 2 : ℝ) ^ y := by
  unfold J
  rw [P_eq]
  simp [term, map_sum]

theorem J_recurrence {z : ℕ} (hz : 0 < z) :
    J z = ((2 : ℝ) ^ z)⁻¹ + ∑ n ∈ nodes z, edgeClock n ^ 2 * J n := by
  unfold J
  rw [P_recurrence hz]
  simp [map_sum, Finset.mul_sum]

/-! The coefficients of `P_z` -/

/-- The exponent `(y, R_z y)` of the monomial of the source `y`. -/
noncomputable def expo (z y : ℕ) : Fin 2 →₀ ℕ :=
  Finsupp.single 0 y + Finsupp.single 1 (recordCount y (firstHit z y))

theorem term_eq_monomial (z y : ℕ) :
    term z y = MvPolynomial.monomial (expo z y) (hitClock z y ^ 2) := by
  unfold term expo
  rw [MvPolynomial.monomial_eq, Finsupp.prod_add_index' (by simp) (by simp [pow_add])]
  simp [Finsupp.prod_single_index, mul_assoc]

theorem expo_zero (z y : ℕ) : expo z y 0 = y := by simp [expo]

theorem expo_one (z y : ℕ) : expo z y 1 = recordCount y (firstHit z y) := by simp [expo]

theorem expo_injective (z y y' : ℕ) (h : expo z y = expo z y') : y = y' := by
  have := congrArg (fun m => m 0) h
  simpa [expo_zero] using this

theorem coeff_expo {z y : ℕ} (hy : y ∈ srcs z) : (P z).coeff (expo z y) = hitClock z y ^ 2 := by
  rw [P_eq, MvPolynomial.coeff_sum]
  simp_rw [term_eq_monomial, MvPolynomial.coeff_monomial]
  rw [Finset.sum_eq_single y]
  · simp
  · intro y' _ hne
    rw [if_neg]
    intro h
    exact hne (expo_injective z _ _ h)
  · intro h
    exact absurd hy h

theorem exists_expo_of_coeff_ne {z : ℕ} {m : Fin 2 →₀ ℕ} (h : (P z).coeff m ≠ 0) :
    ∃ y ∈ srcs z, expo z y = m := by
  rw [P_eq, MvPolynomial.coeff_sum] at h
  simp_rw [term_eq_monomial, MvPolynomial.coeff_monomial] at h
  obtain ⟨y, hy, hne⟩ := Finset.exists_ne_zero_of_sum_ne_zero h
  refine ⟨y, hy, ?_⟩
  by_contra hne'
  exact hne (if_neg hne')

theorem support_sum {z : ℕ} (F : ℕ → ℕ → ℝ) :
    ∑ m ∈ (P z).support.filter (fun m => m 0 < z), (P z).coeff m * F (m 0) (m 1) =
      ∑ y ∈ (srcs z).filter (fun y => y < z),
        hitClock z y ^ 2 * F y (recordCount y (firstHit z y)) := by
  classical
  have h1 : ∑ m ∈ (P z).support.filter (fun m => m 0 < z), (P z).coeff m * F (m 0) (m 1) =
      ∑ m ∈ ((srcs z).image (expo z)).filter (fun m => m 0 < z),
        (P z).coeff m * F (m 0) (m 1) := by
    apply Finset.sum_subset
    · intro m hm
      rw [Finset.mem_filter] at hm ⊢
      obtain ⟨hs, hlt⟩ := hm
      have hne : (P z).coeff m ≠ 0 := MvPolynomial.mem_support_iff.mp hs
      obtain ⟨y, hy, rfl⟩ := exists_expo_of_coeff_ne hne
      exact ⟨Finset.mem_image_of_mem _ hy, hlt⟩
    · intro m hm hnot
      have : m ∉ (P z).support := fun h =>
        hnot (Finset.mem_filter.mpr ⟨h, (Finset.mem_filter.mp hm).2⟩)
      rw [MvPolynomial.notMem_support_iff.mp this, zero_mul]
  rw [h1, Finset.sum_filter, Finset.sum_image (fun a _ b _ h => expo_injective z a b h),
    Finset.sum_filter]
  refine Finset.sum_congr rfl fun y hy => ?_
  rw [expo_zero]
  split_ifs with h
  · rw [coeff_expo hy, expo_one]
  · rfl

/-! The paid sources at an odd point -/

theorem pred_unique {x w : ℕ} (hx : x % 2 = 1) (hT : collatzT w = collatzT x)
    (hw : w < collatzT x) : w = x := by
  rcases Nat.mod_two_eq_zero_or_one w with h | h
  · have h1 := two_mul_T_even h
    omega
  · have h1 := two_mul_T_odd h
    have h2 := two_mul_T_odd hx
    omega

theorem forward_pay {x y : ℕ} (hx : x % 2 = 1) (hy : 0 < y) (hhit : ∃ m, collatzT^[m] y = x)
    (hc : runMax y (firstHit x y) < collatzT x) :
    y ∈ srcs (collatzT x) ∧ y < collatzT x ∧
      hitClock (collatzT x) y = 3 / 2 * hitClock x y ∧
      recordCount y (firstHit (collatzT x) y) = recordCount y (firstHit x y) + 1 := by
  have hτ := firstHit_spec hhit
  have hT : collatzT^[firstHit x y + 1] y = collatzT x := by
    rw [Function.iterate_succ_apply', hτ]
  have hlt : ∀ j < firstHit x y + 1, collatzT^[j] y < collatzT x := fun j hj =>
    runMax_lt_iff.mp hc j (by omega)
  have hfz : firstHit (collatzT x) y = firstHit x y + 1 := firstHit_of_record hT hlt
  refine ⟨mem_srcs.mpr ⟨hy, _, hT, hlt⟩, by simpa using hlt 0 (by omega), ?_, ?_⟩
  · rw [hitClock_of_hit ⟨_, hT⟩, hitClock_of_hit hhit, hfz, clockAt_succ hτ]
    have : ¬ x % 2 = 0 := by omega
    simp [stepFactor, this]
  · rw [hfz, recordCount_succ, hT, if_pos hc]

theorem backward_pay {x y : ℕ} (hx : x % 2 = 1) (hy : y ∈ srcs (collatzT x))
    (hyz : y < collatzT x) :
    (∃ m, collatzT^[m] y = x) ∧ runMax y (firstHit x y) < collatzT x := by
  obtain ⟨hy0, τ, hτ, hlt⟩ := mem_srcs.mp hy
  have hτpos : 0 < τ := by
    rcases Nat.eq_zero_or_pos τ with rfl | h
    · simp only [Function.iterate_zero, id_eq] at hτ
      omega
    · exact h
  obtain ⟨τ', rfl⟩ : ∃ τ', τ = τ' + 1 := ⟨τ - 1, by omega⟩
  have hw : collatzT (collatzT^[τ'] y) = collatzT x := by
    exact (Function.iterate_succ_apply' collatzT τ' y).symm.trans hτ
  have hwx := pred_unique hx hw (hlt τ' (by omega))
  have hhit : ∃ m, collatzT^[m] y = x := ⟨τ', hwx⟩
  have hfle := firstHit_le hwx
  have hfeq : firstHit x y = τ' := by
    by_contra hne
    have hl : firstHit x y < τ' := lt_of_le_of_ne hfle hne
    have h1 : collatzT^[firstHit x y + 1] y = collatzT x := by
      rw [Function.iterate_succ_apply', firstHit_spec hhit]
    have := hlt (firstHit x y + 1) (by omega)
    rw [h1] at this
    exact lt_irrefl _ this
  refine ⟨hhit, ?_⟩
  rw [runMax_lt_iff, hfeq]
  intro j hj
  exact hlt j (by omega)

theorem harmonic_diff (y r : ℕ) :
    L7808.harmonic y r - L7808.harmonic y (r + 1) = recordWeight y (r + 1) := by
  unfold L7808.harmonic recordWeight
  have h1 : (0 : ℝ) < 2 ^ y := by positivity
  have h2 : (0 : ℝ) < 2 ^ y + r := by positivity
  have h3 : (2 : ℝ) ^ y + ((r + 1 : ℕ) : ℝ) - 1 = 2 ^ y + r := by push_cast; ring
  rw [h3]
  push_cast
  field_simp
  ring

theorem paid_eq {x : ℕ} (hx : x % 2 = 1) {y : ℕ} (hy : 0 < y) :
    paid L7808.harmonic Clock.R x y =
      if y ∈ srcs (collatzT x) ∧ y < collatzT x then
        4 / 9 * (hitClock (collatzT x) y ^ 2 *
          recordWeight y (recordCount y (firstHit (collatzT x) y)))
      else 0 := by
  by_cases hB : y ∈ srcs (collatzT x) ∧ y < collatzT x
  · rw [if_pos hB]
    obtain ⟨hhit, hc⟩ := backward_pay hx hB.1 hB.2
    obtain ⟨-, -, hclock, hrec⟩ := forward_pay hx hy hhit hc
    unfold paid
    have hrho : rho Clock.R x y = 1 := by
      simp only [rho]
      rw [if_pos hc]
    have hage : age Clock.R x y = recordCount y (firstHit x y) := rfl
    rw [hrho, hage, harmonic_diff, hrec, hclock]
    ring
  · rw [if_neg hB]
    by_cases hhit : ∃ m, collatzT^[m] y = x
    · by_cases hc : runMax y (firstHit x y) < collatzT x
      · obtain ⟨h1, h2, -⟩ := forward_pay hx hy hhit hc
        exact (hB ⟨h1, h2⟩).elim
      · unfold paid
        have hrho : rho Clock.R x y = 0 := by
          simp only [rho]
          rw [if_neg hc]
        rw [hrho, add_zero, sub_self, mul_zero]
    · unfold paid
      rw [hitClock_of_not_hit hhit]
      simp

theorem recordDemand_eq_sum {x : ℕ} (hx0 : 0 < x) (hx : x % 2 = 1) :
    recordDemand x = ∑ y ∈ (srcs (collatzT x)).filter (fun y => y < collatzT x),
      4 / 9 * (hitClock (collatzT x) y ^ 2 *
        recordWeight y (recordCount y (firstHit (collatzT x) y))) := by
  classical
  have hxr : (x : ℝ) ^ 2 ≠ 0 := by positivity
  unfold recordDemand dPot
  rw [mul_div_cancel₀ _ hxr]
  set B := (srcs (collatzT x)).filter (fun y => y < collatzT x) with hB
  have hinj : Set.InjOn (fun y : ℕ+ => (y : ℕ)) ((fun y : ℕ+ => (y : ℕ)) ⁻¹' (↑B : Set ℕ)) :=
    fun a _ b _ h => PNat.coe_injective h
  rw [tsum_eq_sum (s := B.preimage (fun y : ℕ+ => (y : ℕ)) hinj)]
  · rw [Finset.sum_preimage (fun y : ℕ+ => (y : ℕ)) B hinj
      (fun n => paid L7808.harmonic Clock.R x n)]
    · refine Finset.sum_congr rfl fun y hy => ?_
      have hy' := Finset.mem_filter.mp hy
      rw [paid_eq hx (mem_srcs.mp hy'.1).1, if_pos hy']
    · intro n hn hnot
      exact absurd ⟨⟨n, (mem_srcs.mp (Finset.mem_filter.mp hn).1).1⟩, rfl⟩ hnot
  · intro y hy
    rw [paid_eq hx y.pos, if_neg]
    intro h
    exact hy (Finset.mem_preimage.mpr (Finset.mem_filter.mpr h))

theorem recordDemand_formula {x : ℕ} (hx0 : 0 < x) (hx : x % 2 = 1) :
    recordDemand x = 4 / 9 *
      ∑ m ∈ (P ((3 * x + 1) / 2)).support.filter (fun m => m 0 < (3 * x + 1) / 2),
        (P ((3 * x + 1) / 2)).coeff m * recordWeight (m 0) (m 1) := by
  have hz : (3 * x + 1) / 2 = collatzT x := (collatzT_of_odd hx).symm
  rw [hz, support_sum (fun y r => recordWeight y r), recordDemand_eq_sum hx0 hx, Finset.mul_sum]

/-! The bound by `J_z` -/

theorem recordWeight_le {y r : ℕ} (hr : 1 ≤ r) : recordWeight y r ≤ ((2 : ℝ) ^ y)⁻¹ := by
  unfold recordWeight
  have hA : (0 : ℝ) < 2 ^ y := by positivity
  have hr1 : (1 : ℝ) ≤ r := by exact_mod_cast hr
  have h1 : (2 : ℝ) ^ y ≤ 2 ^ y + r - 1 := by linarith
  have h2 : (2 : ℝ) ^ y ≤ 2 ^ y + r := by linarith
  have h3 : (2 : ℝ) ^ y * 2 ^ y ≤ (2 ^ y + r - 1) * (2 ^ y + r) :=
    mul_le_mul h1 h2 hA.le (hA.le.trans h1)
  rw [div_le_iff₀ (lt_of_lt_of_le (mul_pos hA hA) h3)]
  calc (2 : ℝ) ^ y = ((2 : ℝ) ^ y)⁻¹ * (2 ^ y * 2 ^ y) := by field_simp
    _ ≤ ((2 : ℝ) ^ y)⁻¹ * ((2 ^ y + r - 1) * (2 ^ y + r)) := by gcongr

theorem srcs_erase_eq {z : ℕ} :
    (srcs z).erase z = (srcs z).filter (fun y => y < z) := by
  ext y
  rw [Finset.mem_erase, Finset.mem_filter]
  constructor
  · rintro ⟨hne, hy⟩
    exact ⟨hy, lt_of_le_of_ne (le_of_record (mem_srcs.mp hy).2) hne⟩
  · rintro ⟨hy, hlt⟩
    exact ⟨hlt.ne, hy⟩

theorem J_sub {z : ℕ} (hz : 0 < z) :
    J z - ((2 : ℝ) ^ z)⁻¹ =
      ∑ y ∈ (srcs z).filter (fun y => y < z), hitClock z y ^ 2 * (1 / 2 : ℝ) ^ y := by
  rw [J_eq, ← Finset.add_sum_erase _ _ (self_mem_srcs hz), srcs_erase_eq, hitClock_self]
  simp

theorem recordDemand_le {x : ℕ} (hx0 : 0 < x) (hx : x % 2 = 1) :
    recordDemand x ≤ 4 / 9 * (J ((3 * x + 1) / 2) - ((2 : ℝ) ^ ((3 * x + 1) / 2))⁻¹) := by
  have hz : (3 * x + 1) / 2 = collatzT x := (collatzT_of_odd hx).symm
  rw [hz, J_sub (T_pos hx0), recordDemand_eq_sum hx0 hx, Finset.mul_sum]
  refine Finset.sum_le_sum fun y hy => ?_
  have hy' := Finset.mem_filter.mp hy
  obtain ⟨hhit, hc⟩ := backward_pay hx hy'.1 hy'.2
  obtain ⟨-, -, -, hrec⟩ := forward_pay hx (mem_srcs.mp hy'.1).1 hhit hc
  have hw := recordWeight_le (y := y) (r := recordCount y (firstHit (collatzT x) y))
    (by omega)
  have hh : 0 ≤ hitClock (collatzT x) y ^ 2 := sq_nonneg _
  rw [one_div, inv_pow]
  nlinarith [mul_le_mul_of_nonneg_left hw hh]

/-! The record Bellman inequality under the scalar bound -/

theorem bellman_of_J (H : ∀ z : ℕ, 3 ≤ z → J z ≤ 4 / 3) {x : ℕ} (hx0 : 0 < x)
    (hx : Noncyclic x) :
    g x ^ 8 * fPot L7808.harmonic Clock.R x ≤ fPot L7808.harmonic Clock.R (collatzT x) := by
  obtain ⟨hmain, -⟩ := L7808.claim
  obtain ⟨hcoer, -, -, -, hnon⟩ := hmain Clock.R L7808.harmonic L7808.harmonic_schedule
  obtain ⟨-, -, -, heven, hodd, hiff⟩ := hnon x hx0 hx
  refine hiff.mpr ?_
  have hf : (0 : ℝ) ≤ fPot L7808.harmonic Clock.R x :=
    le_trans (inv_nonneg.mpr (sq_nonneg _)) (hcoer x hx0).2.1
  have hgp := g_pos hx0
  have hg1 := g_le_one hx0
  have hg6 : g x ^ 6 ≤ 1 := pow_le_one₀ hgp.le hg1
  have hrest : 0 ≤ (1 - g x ^ 6) * ((x : ℝ) ^ 2 * fPot L7808.harmonic Clock.R x) :=
    mul_nonneg (by linarith) (mul_nonneg (sq_nonneg _) hf)
  rcases Nat.mod_two_eq_zero_or_one x with h | h
  · rw [heven h, mul_zero]
    have hB : 0 ≤ bPot L7808.harmonic Clock.R x :=
      div_nonneg (tsum_nonneg fun y => outside_nonneg L7808.harmonic_schedule Clock.R x y.pos)
        (sq_nonneg _)
    have : 0 ≤ (x : ℝ) ^ 2 * bPot L7808.harmonic Clock.R x / g x ^ 2 := by positivity
    linarith
  · obtain ⟨h16, -⟩ := hodd h
    have hx3 : 3 ≤ x := by
      have := noncyclic_ne_one hx
      omega
    have hz3 : 3 ≤ (3 * x + 1) / 2 := by omega
    have hJ := H _ hz3
    have hD := recordDemand_le hx0 h
    have hpos : (0 : ℝ) < ((2 : ℝ) ^ ((3 * x + 1) / 2))⁻¹ := by positivity
    have hD' : recordDemand x ≤ 16 / 27 := by nlinarith
    have hdef : recordDemand x = (x : ℝ) ^ 2 * dPot L7808.harmonic Clock.R x := rfl
    rw [← hdef]
    linarith

/-! Bounded orbits -/

theorem bounded_of_J (H : ∀ z : ℕ, 3 ≤ z → J z ≤ 4 / 3) {n : ℕ} (hn : 0 < n) :
    ∃ B : ℕ, ∀ m : ℕ, collatzT^[m] n ≤ B := by
  classical
  by_contra hu
  set Λ : ℝ := n * Real.exp (L6000.reciprocalConst / 3) with hΛ
  have hn0 : (0 : ℝ) < n := by exact_mod_cast hn
  have hΛ0 : 0 < Λ := by positivity
  obtain ⟨N, hN⟩ := exists_nat_gt (2 * 2 ^ n * Λ ^ 2 + 2)
  have hex : ∃ m, N < collatzT^[m] n := by
    by_contra hc
    exact hu ⟨N, fun m => not_lt.mp (fun h => hc ⟨m, h⟩)⟩
  set m := Nat.find hex with hmdef
  have hm : N < collatzT^[m] n := Nat.find_spec hex
  have hmin : ∀ j < m, collatzT^[j] n ≤ N := fun j hj => not_lt.mp (Nat.find_min hex hj)
  have hrec : IsRecordSource (collatzT^[m] n) n :=
    ⟨m, rfl, fun j hj => lt_of_le_of_lt (hmin j hj) hm⟩
  have hmem : n ∈ srcs (collatzT^[m] n) := mem_srcs.mpr ⟨hn, hrec⟩
  have hJ : hitClock (collatzT^[m] n) n ^ 2 * (1 / 2 : ℝ) ^ n ≤ J (collatzT^[m] n) := by
    rw [J_eq]
    exact Finset.single_le_sum (f := fun y => hitClock (collatzT^[m] n) y ^ 2 * (1 / 2 : ℝ) ^ y)
      (fun y _ => by positivity) hmem
  have hclock : hitClock (collatzT^[m] n) n = clockAt n m := hitClock_orbit hu m
  have hr := ratio_le hn hu m
  have hc := clockAt_pos n m
  have hZ0 : (0 : ℝ) < (collatzT^[m] n : ℝ) := by exact_mod_cast iter_pos hn m
  have h1 : (collatzT^[m] n : ℝ) / Λ ≤ clockAt n m := by
    rw [div_le_iff₀ hΛ0]
    rw [div_le_iff₀ hc] at hr
    linarith
  have hZgt : (2 * 2 ^ n * Λ ^ 2 + 2 : ℝ) < (collatzT^[m] n : ℝ) := by
    have : (N : ℝ) < (collatzT^[m] n : ℝ) := by exact_mod_cast hm
    linarith
  have hZ3 : 3 ≤ collatzT^[m] n := by
    have h2 : (2 : ℝ) < (collatzT^[m] n : ℝ) := by
      have : (0 : ℝ) ≤ 2 * 2 ^ n * Λ ^ 2 := by positivity
      linarith
    have : 2 < collatzT^[m] n := by exact_mod_cast h2
    omega
  have hZ1 : (1 : ℝ) ≤ (collatzT^[m] n : ℝ) := by exact_mod_cast (by omega : 1 ≤ collatzT^[m] n)
  have hbig : 4 / 3 < ((collatzT^[m] n : ℝ) / Λ) ^ 2 * (1 / 2 : ℝ) ^ n := by
    have e1 : ((collatzT^[m] n : ℝ) / Λ) ^ 2 * (1 / 2 : ℝ) ^ n =
        (collatzT^[m] n : ℝ) ^ 2 / (Λ ^ 2 * 2 ^ n) := by
      rw [div_pow, one_div, inv_pow]
      field_simp
    rw [e1, lt_div_iff₀ (by positivity)]
    have hp : (0 : ℝ) ≤ Λ ^ 2 * 2 ^ n := by positivity
    nlinarith [mul_le_mul_of_nonneg_left hZ1 (le_trans zero_le_one hZ1)]
  have hsq : ((collatzT^[m] n : ℝ) / Λ) ^ 2 ≤ hitClock (collatzT^[m] n) n ^ 2 := by
    rw [hclock]
    exact pow_le_pow_left₀ (by positivity) h1 2
  have := H _ hZ3
  have h3 : ((collatzT^[m] n : ℝ) / Λ) ^ 2 * (1 / 2 : ℝ) ^ n ≤
      hitClock (collatzT^[m] n) n ^ 2 * (1 / 2 : ℝ) ^ n :=
    mul_le_mul_of_nonneg_right hsq (by positivity)
  linarith

theorem no_divergence (H : ∀ z : ℕ, 3 ≤ z → J z ≤ 4 / 3) :
    ∀ n : ℕ, 1 ≤ n → ¬ Tendsto (fun k => collatzT^[k] n) atTop atTop := by
  intro n hn ht
  obtain ⟨B, hB⟩ := bounded_of_J H hn
  obtain ⟨i, hi⟩ := Filter.tendsto_atTop_atTop.mp ht (B + 1)
  have h1 := hi i le_rfl
  have h2 := hB i
  omega

/-! Uniform tightness of the trace -/

theorem trace_term_le {M y : ℕ} (hy : 0 < y) :
    ((3 : ℝ) ^ oddCount y M / 2 ^ M) ^ 2 / (collatzT^[M] y : ℝ) ^ 2 ≤ ((y : ℝ) ^ 2)⁻¹ := by
  have hx : (0 : ℝ) < (collatzT^[M] y : ℝ) := by exact_mod_cast iter_pos hy M
  have hy' : (0 : ℝ) < y := by exact_mod_cast hy
  have h : (3 : ℝ) ^ oddCount y M * y ≤ (collatzT^[M] y : ℝ) * 2 ^ M := by
    exact_mod_cast carry_le y M
  have h2 : (3 : ℝ) ^ oddCount y M / 2 ^ M / (collatzT^[M] y : ℝ) ≤ 1 / y := by
    rw [div_div, div_le_div_iff₀ (by positivity) hy']
    linarith
  have e : ((y : ℝ) ^ 2)⁻¹ = (1 / (y : ℝ)) ^ 2 := by rw [one_div, inv_pow]
  rw [e, ← div_pow]
  exact pow_le_pow_left₀ (by positivity) h2 2

theorem tight_of_J (H : ∀ z : ℕ, 3 ≤ z → J z ≤ 4 / 3) {ε : ℝ} (hε : 0 < ε) :
    ∃ F : Finset ℕ, ∀ M : ℕ,
      Summable (fun x : ℕ => if x ∈ F then 0 else traceMeasure M x) ∧
      ∑' x : ℕ, (if x ∈ F then 0 else traceMeasure M x) ≤ ε := by
  classical
  have hu : Summable (fun y : ℕ+ => (((y : ℕ) : ℝ) ^ 2)⁻¹) := summable_inv_sq
  obtain ⟨Fs, hFs⟩ : ∃ s : Finset ℕ+,
      ∑' y : ℕ+, (((y : ℕ) : ℝ) ^ 2)⁻¹ - ε < ∑ y ∈ s, (((y : ℕ) : ℝ) ^ 2)⁻¹ := by
    have h := Metric.tendsto_nhds.mp hu.hasSum ε hε
    obtain ⟨s, hs⟩ := h.exists
    refine ⟨s, ?_⟩
    rw [Real.dist_eq, abs_lt] at hs
    linarith [hs.1, hs.2]
  choose B hB using fun y : ℕ+ => bounded_of_J H y.pos
  refine ⟨Finset.range (∑ y ∈ Fs, B y + 1), fun M => ?_⟩
  set F := Finset.range (∑ y ∈ Fs, B y + 1) with hF
  set c : ℕ+ → ℝ := fun y =>
    ((3 : ℝ) ^ oddCount (y : ℕ) M / 2 ^ M) ^ 2 / (collatzT^[M] (y : ℕ) : ℝ) ^ 2 with hc
  set f' : ℕ+ → ℝ := fun y => if collatzT^[M] (y : ℕ) ∈ F then 0 else c y with hf'
  have hc0 : ∀ y, 0 ≤ c y := fun y => by positivity
  have hcu : ∀ y : ℕ+, c y ≤ (((y : ℕ) : ℝ) ^ 2)⁻¹ := fun y => trace_term_le y.pos
  have hf0 : ∀ y, 0 ≤ f' y := fun y => by
    simp only [hf']
    split_ifs
    · exact le_rfl
    · exact hc0 y
  have hfu : ∀ y : ℕ+, f' y ≤ if y ∈ Fs then 0 else (((y : ℕ) : ℝ) ^ 2)⁻¹ := by
    intro y
    by_cases hy : y ∈ Fs
    · rw [if_pos hy]
      have : collatzT^[M] (y : ℕ) ∈ F := by
        rw [hF, Finset.mem_range]
        have h1 := hB y M
        have h2 := Finset.single_le_sum (f := fun y => B y) (fun _ _ => Nat.zero_le _) hy
        omega
      simp [hf', this]
    · rw [if_neg hy]
      simp only [hf']
      split_ifs
      · positivity
      · exact hcu y
  have hsw : Summable (fun y : ℕ+ => if y ∈ Fs then 0 else (((y : ℕ) : ℝ) ^ 2)⁻¹) :=
    Summable.of_nonneg_of_le (fun y => by split_ifs <;> positivity)
      (fun y => by split_ifs <;> simp) hu
  have hsf : Summable f' := Summable.of_nonneg_of_le hf0 hfu hsw
  have hfib := hsf.hasSum.tsum_fiberwise (fun y : ℕ+ => collatzT^[M] (y : ℕ))
  have hterm : ∀ x : ℕ, ∑' y : (fun y : ℕ+ => collatzT^[M] (y : ℕ)) ⁻¹' {x}, f' y =
      if x ∈ F then 0 else traceMeasure M x := by
    intro x
    by_cases hx : x ∈ F
    · rw [if_pos hx]
      have : ∀ y : (fun y : ℕ+ => collatzT^[M] (y : ℕ)) ⁻¹' {x}, f' y = 0 := by
        intro y
        have hyx : collatzT^[M] ((y : ℕ+) : ℕ) = x := y.2
        simp [hf', hyx, hx]
      rw [tsum_congr this, tsum_zero]
    · rw [if_neg hx]
      unfold traceMeasure traceDemand
      rw [← tsum_div_const]
      refine tsum_congr fun y => ?_
      have hyx : collatzT^[M] ((y : ℕ+) : ℕ) = x := y.2
      simp [hf', hyx, hx, hc]
  have heq : (fun x : ℕ => if x ∈ F then 0 else traceMeasure M x) =
      fun x : ℕ => ∑' y : (fun y : ℕ+ => collatzT^[M] (y : ℕ)) ⁻¹' {x}, f' y :=
    funext fun x => (hterm x).symm
  rw [heq]
  refine ⟨hfib.summable, ?_⟩
  rw [hfib.tsum_eq]
  have hv : HasSum (fun y : ℕ+ => if y ∈ Fs then (((y : ℕ) : ℝ) ^ 2)⁻¹ else 0)
      (∑ y ∈ Fs, (((y : ℕ) : ℝ) ^ 2)⁻¹) := by
    have h : HasSum (fun y : ℕ+ => if y ∈ Fs then (((y : ℕ) : ℝ) ^ 2)⁻¹ else 0)
        (∑ y ∈ Fs, if y ∈ Fs then (((y : ℕ) : ℝ) ^ 2)⁻¹ else 0) :=
      hasSum_sum_of_ne_finset_zero (fun b hb => by simp [hb])
    rwa [Finset.sum_congr rfl (fun y hy => if_pos hy)] at h
  have hw : HasSum (fun y : ℕ+ => if y ∈ Fs then 0 else (((y : ℕ) : ℝ) ^ 2)⁻¹)
      (∑' y : ℕ+, (((y : ℕ) : ℝ) ^ 2)⁻¹ - ∑ y ∈ Fs, (((y : ℕ) : ℝ) ^ 2)⁻¹) := by
    convert hu.hasSum.sub hv using 1
    funext y
    split_ifs <;> simp
  calc ∑' y, f' y ≤ ∑' y : ℕ+, (if y ∈ Fs then 0 else (((y : ℕ) : ℝ) ^ 2)⁻¹) :=
        hsf.tsum_le_tsum hfu hsw
    _ = ∑' y : ℕ+, (((y : ℕ) : ℝ) ^ 2)⁻¹ - ∑ y ∈ Fs, (((y : ℕ) : ℝ) ^ 2)⁻¹ := hw.tsum_eq
    _ ≤ ε := by linarith

/-! The claim -/

theorem claim : statement := by
  refine ⟨fun n hn => ⟨S_none_iff_repeats hn, S_eq_search hn, fun z hz => ?_⟩,
    fun z y _ hr => le_of_record hr, fun z hz => P_recurrence hz,
    fun x hx0 hx => recordDemand_formula hx0 hx, fun z hz => J_recurrence hz,
    fun x hx0 hx => recordDemand_le hx0 hx,
    fun H => ⟨fun x hx0 hnc => bellman_of_J H hx0 hnc, no_divergence H,
      fun ε hε => tight_of_J H hε⟩⟩
  obtain ⟨k, hk⟩ := S_eq_some_iff.mp hz
  obtain ⟨b, hb⟩ := affine n k
  refine ⟨b, ?_⟩
  rw [edgeOdd, exitIdx_eq hk]
  have h1 : 2 ^ k * z = 3 ^ oddCount n k * n + b := by
    rw [← hk.2.2]
    exact hb
  have h2 : (0 : ℝ) < 2 ^ k := by positivity
  rw [eq_div_iff h2.ne']
  have h3 := congrArg (Nat.cast : ℕ → ℝ) h1
  push_cast at h3
  linarith

end Collatz.L7809
