/-
Collatz/G1Tower/L577_AnchorClearanceReduction/Proof.lean -- proof of
claim L577.

Wiki claim: wiki/theory/g1_tower/L577_anchor_clearance_reduction (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* The run law: `2 (T(x)+1) = 3 (x+1)` at odd `x` gives depth
  decrement by exactly one, and positive depth is odd `x`.
* Anchor structure: anchors are infinite (an odd run and an even run
  are each finite), the run window of an anchor has depths `d, …, 1`,
  the exit has depth zero, gap times have depth zero, and the
  consecutive-anchor and last-anchor-below facts follow.
* Scores: `D3` and the pd predicate transported to the score stream
  `B_k = 3 a_k - 2k` through the term shift of L527's `d3Term`;
  the three-way split of `j > k` gives pd as an anchor-only record.
* The clearance recursion and THEOREM U's identity from the
  closed anchor form, the exit-depth iteration and the gap halving.
* The exact H1 demand, the minimum pd depth, the H1 iff and the
  pd-anchor recurrence.
-/
import Collatz.G1Tower.L577_AnchorClearanceReduction.Statement
import Collatz.SpinePotential.L527_G1TowerKill.Proof

namespace Collatz.L577

/-! ### The run law -/

theorem two_mul_T_add_one {x : ℕ} (h : x % 2 = 1) :
    2 * (collatzT x + 1) = 3 * (x + 1) := by
  rw [collatzT_of_odd h]; omega

theorem run_law {x : ℕ} (h : x % 2 = 1) :
    padicValNat 2 (collatzT x + 1) + 1 = padicValNat 2 (x + 1) := by
  have h1 := two_mul_T_add_one h
  have hne : collatzT x + 1 ≠ 0 := by omega
  have h2 : padicValNat 2 (2 * (collatzT x + 1)) = padicValNat 2 (3 * (x + 1)) := by
    rw [h1]
  rw [padicValNat.mul (by norm_num) hne, padicValNat.mul (by norm_num) (by omega)] at h2
  have h3 : padicValNat 2 3 = 0 := padicValNat.eq_zero_of_not_dvd (by norm_num)
  have h4 : padicValNat 2 2 = 1 := padicValNat.self (by norm_num)
  omega

theorem one_le_padicValNat_iff {x : ℕ} : 1 ≤ padicValNat 2 (x + 1) ↔ x % 2 = 1 := by
  constructor
  · intro h
    by_contra hx
    have hx' : x % 2 = 0 := by omega
    have : padicValNat 2 (x + 1) = 0 :=
      padicValNat.eq_zero_of_not_dvd (by omega)
    omega
  · intro hx
    exact one_le_padicValNat_of_dvd (by omega) (by omega)

/-! ### Orbit points -/

theorem iterate_pos {n : ℕ} (hn : 1 ≤ n) (k : ℕ) : 1 ≤ collatzT^[k] n := by
  induction k with
  | zero => simpa using hn
  | succ k ih =>
      rw [Function.iterate_succ_apply']
      by_cases h : collatzT^[k] n % 2 = 0
      · rw [collatzT_of_even h]; omega
      · rw [collatzT_of_odd (by omega)]; omega

theorem depth_pos_iff (n k : ℕ) : 1 ≤ depth n k ↔ collatzT^[k] n % 2 = 1 :=
  one_le_padicValNat_iff

theorem depth_zero_iff (n k : ℕ) : depth n k = 0 ↔ collatzT^[k] n % 2 = 0 := by
  have := depth_pos_iff n k
  omega

theorem depth_succ_of_pos {n k : ℕ} (h : 1 ≤ depth n k) :
    depth n (k + 1) + 1 = depth n k := by
  have := run_law ((depth_pos_iff n k).mp h)
  unfold depth
  rw [Function.iterate_succ_apply']
  exact this

/-! ### Runs, exits and gaps -/

/-- Depth falls by exactly one per step through a run. -/
theorem depth_run (n k : ℕ) :
    ∀ i, i ≤ depth n k → depth n (k + i) + i = depth n k := by
  intro i
  induction i with
  | zero => simp
  | succ i ih =>
      intro hi
      have h1 := ih (by omega)
      have h2 : 1 ≤ depth n (k + i) := by omega
      have h3 := depth_succ_of_pos h2
      have e : k + (i + 1) = k + i + 1 := rfl
      rw [e]
      omega

theorem depth_exit (n k : ℕ) : depth n (k + depth n k) = 0 := by
  have := depth_run n k (depth n k) le_rfl
  omega

theorem not_isAnchor_of_run {n r ρ : ℕ} (h1 : r < ρ)
    (h2 : ρ ≤ exitTime n r) : ¬ IsAnchor n ρ := by
  intro hρ
  unfold exitTime at h2
  by_cases he : ρ = r + depth n r
  · have := depth_exit n r
    have h3 := hρ.1
    rw [← he] at this
    omega
  · have h3 : depth n (ρ - 1) = 0 := hρ.2 (ρ - 1) (by omega)
    have h4 := depth_run n r (ρ - 1 - r) (by omega)
    have h5 : r + (ρ - 1 - r) = ρ - 1 := by omega
    rw [h5] at h4
    omega

theorem depth_zero_of_noAnchor {n t : ℕ} (h0 : depth n t = 0) :
    ∀ j, t ≤ j → (∀ ρ, t < ρ → ρ ≤ j → ¬ IsAnchor n ρ) → depth n j = 0 := by
  intro j hj
  induction j, hj using Nat.le_induction with
  | base => intro _; exact h0
  | succ j hj ih =>
      intro hno
      have h1 := ih (fun ρ h1 h2 => hno ρ h1 (by omega))
      by_contra hne
      exact hno (j + 1) (by omega) le_rfl ⟨by omega, fun s hs => by
        have : s = j := by omega
        rw [this]; exact h1⟩

theorem exists_depth_zero_ge (n k : ℕ) : ∃ t, k ≤ t ∧ depth n t = 0 := by
  by_contra hcon
  push Not at hcon
  have key : ∀ j, depth n (k + j) + j = depth n k := by
    intro j
    induction j with
    | zero => simp
    | succ j ih =>
        have h1 : 1 ≤ depth n (k + j) := by
          have := hcon (k + j) (by omega); omega
        have h2 := depth_succ_of_pos h1
        have e : k + (j + 1) = k + j + 1 := rfl
        rw [e]
        omega
  have := key (depth n k + 1)
  omega

theorem exists_depth_pos_gt {n : ℕ} (hn : 1 ≤ n) {t : ℕ} (h0 : depth n t = 0) :
    ∃ s, t < s ∧ 1 ≤ depth n s := by
  by_contra hcon
  push Not at hcon
  have hev : ∀ j, collatzT^[t + j] n % 2 = 0 := by
    intro j
    rcases Nat.eq_zero_or_pos j with rfl | hj
    · exact (depth_zero_iff n t).mp h0
    · exact (depth_zero_iff n (t + j)).mp (by have := hcon (t + j) (by omega); omega)
  have key : ∀ j, collatzT^[t + j] n + j ≤ collatzT^[t] n := by
    intro j
    induction j with
    | zero => simp
    | succ j ih =>
        have h1 := hev j
        have h2 := iterate_pos hn (t + j)
        have h3 : collatzT^[t + (j + 1)] n = collatzT^[t + j] n / 2 := by
          rw [← add_assoc, Function.iterate_succ_apply', collatzT_of_even h1]
        omega
  have h1 := key (collatzT^[t] n)
  have h2 := iterate_pos hn (t + collatzT^[t] n)
  omega

theorem exists_anchor_gt {n : ℕ} (hn : 1 ≤ n) {t : ℕ} (h0 : depth n t = 0) :
    ∃ s, t < s ∧ IsAnchor n s := by
  classical
  have hex := exists_depth_pos_gt hn h0
  refine ⟨Nat.find hex, (Nat.find_spec hex).1, (Nat.find_spec hex).2, ?_⟩
  intro s hs
  by_cases hst : s = t
  · rw [hst]; exact h0
  · have hlt : s < Nat.find hex := by omega
    have := Nat.find_min hex hlt
    by_contra hne
    exact this ⟨by have := (Nat.find_spec hex).1; omega, by omega⟩

theorem exists_anchor_ge {n : ℕ} (hn : 1 ≤ n) (k : ℕ) : ∃ r, k ≤ r ∧ IsAnchor n r := by
  obtain ⟨t, ht, h0⟩ := exists_depth_zero_ge n k
  obtain ⟨s, hs, hA⟩ := exists_anchor_gt hn h0
  exact ⟨s, by omega, hA⟩

theorem exists_anchor_le_of_pos {n : ℕ} :
    ∀ k, 1 ≤ depth n k → ∃ ρ, ρ ≤ k ∧ IsAnchor n ρ := by
  intro k
  induction k with
  | zero => intro h; exact ⟨0, le_rfl, h, fun s hs => by omega⟩
  | succ k ih =>
      intro h
      by_cases hk : depth n k = 0
      · exact ⟨k + 1, le_rfl, h, fun s hs => by
          have : s = k := by omega
          rw [this]; exact hk⟩
      · obtain ⟨ρ, h1, h2⟩ := ih (by omega)
        exact ⟨ρ, by omega, h2⟩

theorem exists_next_anchor {n : ℕ} (hn : 1 ≤ n) {r : ℕ} (hr : IsAnchor n r) :
    ∃ r', IsNextAnchor n r r' ∧ exitTime n r < r' := by
  classical
  have hex : ∃ s, exitTime n r < s ∧ IsAnchor n s :=
    exists_anchor_gt hn (depth_exit n r)
  have hd := hr.1
  have hspec := Nat.find_spec hex
  have hrlt : r < Nat.find hex := by
    have h1 : r + depth n r < Nat.find hex := hspec.1
    omega
  refine ⟨Nat.find hex, ⟨hr, hspec.2, hrlt, ?_⟩, hspec.1⟩
  intro ρ hρ
  by_cases h1 : ρ ≤ r
  · exact Or.inl h1
  · right
    by_cases h2 : ρ ≤ exitTime n r
    · exact absurd hρ (not_isAnchor_of_run (by omega) h2)
    · exact Nat.find_min' hex ⟨by omega, hρ⟩

theorem depth_zero_gap {n r r' k : ℕ} (hnext : IsNextAnchor n r r')
    (hk1 : exitTime n r ≤ k) (hk2 : k < r') : depth n k = 0 := by
  refine depth_zero_of_noAnchor (t := exitTime n r) (depth_exit n r) k hk1 ?_
  intro ρ h1 h2 hρ
  have h3 : r < ρ := by unfold exitTime at h1; omega
  rcases hnext.2.2.2 ρ hρ with h | h <;> omega

theorem exists_blockOf {n : ℕ} :
    ∀ k, (∃ ρ, IsAnchor n ρ ∧ ρ ≤ k) →
      ∃ r, IsAnchor n r ∧ r ≤ k ∧ ∀ ρ, IsAnchor n ρ → r < ρ → k < ρ := by
  intro k
  induction k with
  | zero =>
      rintro ⟨ρ, h1, h2⟩
      have : ρ = 0 := by omega
      subst this
      exact ⟨0, h1, le_rfl, fun ρ _ h => h⟩
  | succ k ih =>
      rintro ⟨ρ, h1, h2⟩
      by_cases hk : IsAnchor n (k + 1)
      · exact ⟨k + 1, hk, le_rfl, fun ρ _ h => h⟩
      · have : ρ ≤ k := by
          rcases Nat.lt_or_eq_of_le h2 with h | h
          · omega
          · exact absurd (h ▸ h1) hk
        obtain ⟨r, hr, hrk, hmax⟩ := ih ⟨ρ, h1, this⟩
        refine ⟨r, hr, by omega, fun ρ' hρ' hlt => ?_⟩
        have := hmax ρ' hρ' hlt
        rcases Nat.lt_or_eq_of_le (show k + 1 ≤ ρ' by omega) with h | h
        · exact h
        · exact absurd (h ▸ hρ') hk

theorem blockOf_unique {n k r₁ r₂ : ℕ}
    (h1 : IsAnchor n r₁ ∧ r₁ ≤ k ∧ ∀ ρ, IsAnchor n ρ → r₁ < ρ → k < ρ)
    (h2 : IsAnchor n r₂ ∧ r₂ ≤ k ∧ ∀ ρ, IsAnchor n ρ → r₂ < ρ → k < ρ) :
    r₁ = r₂ := by
  by_contra hne
  rcases Nat.lt_or_gt_of_ne hne with h | h
  · have := h1.2.2 r₂ h2.1 h; omega
  · have := h2.2.2 r₁ h1.1 h; omega

/-! ### Scores, `D3` and pd on the score stream -/

theorem score_run (n r i : ℕ) (hi : i ≤ depth n r) :
    score n (r + i) = score n r - 5 * i := by
  have := depth_run n r i hi
  unfold score
  push_cast
  omega

theorem d3Term_shift (n k j : ℕ) :
    L527.d3Term (collatzT^[k] n) j = score n (k + j) + 2 * k := by
  unfold L527.d3Term score depth
  rw [← Function.iterate_add_apply, Nat.add_comm j k]
  push_cast
  ring

theorem d3_isGreatest_score (n k : ℕ) :
    IsGreatest {s | ∃ j, k ≤ j ∧ s = score n j}
      (L527.d3 (collatzT^[k] n) - 2 * k) := by
  obtain ⟨j, hj⟩ := L527.exists_d3_eq_d3Term (collatzT^[k] n)
  rw [d3Term_shift] at hj
  refine ⟨⟨k + j, by omega, by omega⟩, ?_⟩
  rintro s ⟨j', hj', rfl⟩
  have h1 := L527.d3Term_le_d3 (collatzT^[k] n) (j' - k)
  rw [d3Term_shift] at h1
  have h2 : k + (j' - k) = j' := by omega
  rw [h2] at h1
  omega

theorem pdVal_eq (n k : ℕ) :
    L527.pdVal (collatzT^[k] n) = score n k + 2 * k := by
  unfold L527.pdVal score depth
  ring

theorem isPdTime_iff_le (n k : ℕ) :
    IsPdTime n k ↔ ∀ j, k ≤ j → score n j ≤ score n k := by
  have hG := d3_isGreatest_score n k
  have hp := pdVal_eq n k
  unfold IsPdTime L527.IsPd
  constructor
  · intro h j hj
    have := hG.2 ⟨j, hj, rfl⟩
    omega
  · intro h
    have hgr : IsGreatest {s | ∃ j, k ≤ j ∧ s = score n j} (score n k) :=
      ⟨⟨k, le_rfl, rfl⟩, by rintro s ⟨j, hj, rfl⟩; exact h j hj⟩
    have := hG.unique hgr
    omega

theorem isPdTime_iff_isGreatest (n k : ℕ) :
    IsPdTime n k ↔ IsGreatest {s | ∃ j, k ≤ j ∧ s = score n j} (score n k) := by
  rw [isPdTime_iff_le]
  constructor
  · intro h
    exact ⟨⟨k, le_rfl, rfl⟩, by rintro s ⟨j, hj, rfl⟩; exact h j hj⟩
  · intro h j hj
    exact h.2 ⟨j, hj, rfl⟩

theorem setting_all (n : ℕ) : setting n :=
  ⟨d3_isGreatest_score n, isPdTime_iff_isGreatest n,
    fun s => L527.exists_isPd_iterate_ge n s⟩

/-! ### (A): pd is an anchor-only record -/

theorem depth_lt_exit_of_pos {n r j : ℕ}
    (hmax : ∀ ρ, IsAnchor n ρ → r < ρ → j < ρ) (hj : 1 ≤ depth n j) :
    j < exitTime n r := by
  by_contra hge
  push Not at hge
  have := depth_zero_of_noAnchor (t := exitTime n r) (depth_exit n r) j hge
    (fun ρ h1 h2 hρ => by
      have h3 : r < ρ := by unfold exitTime at h1; omega
      have := hmax ρ hρ h3
      omega)
  omega

theorem score_core {n k j : ℕ} (hkj : k < j) :
    score n j ≤ score n k ∨ ∃ ρ, IsAnchor n ρ ∧ k < ρ ∧ score n j ≤ score n ρ := by
  by_cases hd : depth n j = 0
  · left
    unfold score
    rw [hd]
    have : (0 : ℤ) ≤ (depth n k : ℤ) := by positivity
    push_cast
    omega
  · obtain ⟨ρ0, hρ0, hA0⟩ := exists_anchor_le_of_pos (n := n) j (by omega)
    obtain ⟨r, hr, hrj, hmax⟩ := exists_blockOf (n := n) j ⟨ρ0, hA0, hρ0⟩
    have hlt := depth_lt_exit_of_pos hmax (by omega)
    have hj : score n j = score n r - 5 * ((j - r : ℕ) : ℤ) := by
      have := score_run n r (j - r) (by unfold exitTime at hlt; omega)
      rw [show r + (j - r) = j by omega] at this
      exact this
    by_cases hrk : k < r
    · right
      refine ⟨r, hr, hrk, ?_⟩
      rw [hj]; omega
    · left
      have hk : score n k = score n r - 5 * ((k - r : ℕ) : ℤ) := by
        have := score_run n r (k - r) (by unfold exitTime at hlt; omega)
        rw [show r + (k - r) = k by omega] at this
        exact this
      rw [hj, hk]
      have : ((k - r : ℕ) : ℤ) + 1 ≤ ((j - r : ℕ) : ℤ) := by omega
      omega

theorem pd_iff_anchors (n k : ℕ) :
    IsPdTime n k ↔ ∀ ρ, IsAnchor n ρ → k < ρ → score n ρ ≤ score n k := by
  rw [isPdTime_iff_le]
  constructor
  · intro h ρ _ hρ
    exact h ρ hρ.le
  · intro h j hj
    rcases Nat.lt_or_eq_of_le hj with hlt | rfl
    · rcases score_core (n := n) hlt with h1 | ⟨ρ, hρ, hkρ, h2⟩
      · exact h1
      · exact le_trans h2 (h ρ hρ hkρ)
    · exact le_rfl

theorem d3_mem_anchorDemand (n k : ℕ) :
    IsGreatest (insert (3 * (depth n k : ℤ)) (anchorDemand n k))
      (L527.d3 (collatzT^[k] n)) := by
  have hG := d3_isGreatest_score n k
  constructor
  · obtain ⟨j, hj, hjeq⟩ := hG.1
    rcases Nat.lt_or_eq_of_le hj with hlt | rfl
    · rcases score_core (n := n) hlt with h1 | ⟨ρ, hρ, hkρ, h2⟩
      · left
        have := hG.2 ⟨k, le_rfl, rfl⟩
        unfold score at hjeq h1 this
        omega
      · right
        refine ⟨ρ, hρ, hkρ, ?_⟩
        have := hG.2 ⟨ρ, hkρ.le, rfl⟩
        unfold score at hjeq h2 this
        omega
    · left
      unfold score at hjeq
      omega
  · rintro t (rfl | ⟨ρ, hρ, hkρ, rfl⟩)
    · have := hG.2 ⟨k, le_rfl, rfl⟩
      unfold score at this
      omega
    · have := hG.2 ⟨ρ, hkρ.le, rfl⟩
      unfold score at this
      omega

theorem pdAnchorOnly_all (n : ℕ) : pdAnchorOnly n :=
  ⟨pd_iff_anchors n, d3_mem_anchorDemand n⟩

/-! ### The anchor structure -/

theorem anchorStructure_all {n : ℕ} (hn : 1 ≤ n) : anchorStructure n := by
  refine ⟨fun k => exists_anchor_ge hn k, ?_, ?_⟩
  · intro r hr
    refine ⟨fun i hi => ?_, depth_exit n r, ?_, exists_next_anchor hn hr⟩
    · have := depth_run n r i hi.le
      omega
    · exact (depth_zero_iff n _).mp (depth_exit n r)
  · intro k hk
    obtain ⟨ρ, hρ, hρk⟩ := hk
    obtain ⟨r, hr, hrk, hmax⟩ := exists_blockOf (n := n) k ⟨ρ, hρ, hρk⟩
    exact ⟨r, ⟨hr, hrk, hmax⟩, fun r₂ h => (blockOf_unique h ⟨hr, hrk, hmax⟩)⟩

/-! ### (B), (C): the clearance -/

theorem exitTime_cast (n r : ℕ) : (exitTime n r : ℤ) = r + depth n r := by
  unfold exitTime; push_cast; ring

theorem clearance_greatest (n r : ℕ) :
    IsGreatest (insert 0 (anchorDemand n (exitTime n r))) (clearance n r) := by
  have h := d3_mem_anchorDemand n (exitTime n r)
  have h0 : depth n (exitTime n r) = 0 := depth_exit n r
  rw [h0] at h
  simpa [clearance] using h

theorem clearanceClosedForm_all (n : ℕ) : clearanceClosedForm n := by
  refine ⟨fun r _ => clearance_greatest n r, ?_⟩
  intro ρ _
  rw [pd_iff_anchors]
  unfold score
  constructor
  · intro h ρ' hA hlt
    have := h ρ' hA hlt
    omega
  · intro h ρ' hA hlt
    have := h ρ' hA hlt
    omega

theorem exit_lt_next {n r r' : ℕ} (h : IsNextAnchor n r r') : exitTime n r < r' := by
  by_contra hge
  push Not at hge
  exact not_isAnchor_of_run h.2.2.1 hge h.2.1

theorem clearance_recursion {n r r' : ℕ} (h : IsNextAnchor n r r') :
    clearance n r = max 0 (max (3 * (depth n r' : ℤ) - 2 * ((r' : ℤ) - exitTime n r))
      (clearance n r' - 2 * ((depth n r' : ℤ) + ((r' : ℤ) - exitTime n r)))) := by
  have hlt := exit_lt_next h
  have hB := clearance_greatest n r
  have hB' := clearance_greatest n r'
  have he' := exitTime_cast n r'
  have hgt : ∀ ρ, IsAnchor n ρ → exitTime n r < ρ → r' ≤ ρ := by
    intro ρ hρ h1
    rcases h.2.2.2 ρ hρ with h2 | h2
    · unfold exitTime at h1; omega
    · exact h2
  have hgt' : ∀ ρ, IsAnchor n ρ → r' < ρ → exitTime n r' < ρ := by
    intro ρ hρ h1
    by_contra hge
    push Not at hge
    exact not_isAnchor_of_run h1 hge hρ
  apply le_antisymm
  · rcases hB.1 with h0 | ⟨ρ, hρ, hρe, ht⟩
    · rw [h0]; exact le_max_left _ _
    · rcases Nat.lt_or_eq_of_le (hgt ρ hρ hρe) with hlt' | rfl
      · have hmem : 3 * (depth n ρ : ℤ) - 2 * ((ρ : ℤ) - exitTime n r') ∈
            anchorDemand n (exitTime n r') :=
          ⟨ρ, hρ, hgt' ρ hρ hlt', rfl⟩
        have := hB'.2 (Set.mem_insert_of_mem _ hmem)
        rw [ht]
        refine le_trans ?_ (le_max_right _ _)
        refine le_trans ?_ (le_max_right _ _)
        rw [he'] at this
        omega
      · rw [ht]
        exact le_trans (le_refl _) (le_trans (le_max_left _ _) (le_max_right _ _))
  · refine max_le ?_ (max_le ?_ ?_)
    · exact hB.2 (Set.mem_insert _ _)
    · exact hB.2 (Set.mem_insert_of_mem _ ⟨r', h.2.1, hlt, rfl⟩)
    · rcases hB'.1 with h0 | ⟨ρ, hρ, hρe, ht⟩
      · have := hB.2 (Set.mem_insert _ _)
        rw [h0]
        have hd : (0 : ℤ) ≤ depth n r' := by positivity
        have hg : (exitTime n r : ℤ) < r' := by exact_mod_cast hlt
        omega
      · have hmem : 3 * (depth n ρ : ℤ) - 2 * ((ρ : ℤ) - exitTime n r) ∈
            anchorDemand n (exitTime n r) := by
          refine ⟨ρ, hρ, ?_, rfl⟩
          have : r' < exitTime n r' := by
            have := h.2.1.1; unfold exitTime; omega
          omega
        have := hB.2 (Set.mem_insert_of_mem _ hmem)
        rw [ht]
        rw [he'] at *
        omega

theorem oneBlockRecursion_all (n : ℕ) : oneBlockRecursion n := by
  intro r r' h
  have hrec := clearance_recursion h
  refine ⟨exit_lt_next h, hrec, ?_⟩
  by_cases hc : clearance n r' - 2 * ((depth n r' : ℤ) + ((r' : ℤ) - exitTime n r)) ≤
      max 0 (3 * (depth n r' : ℤ) - 2 * ((r' : ℤ) - exitTime n r))
  · left
    rw [hrec]
    omega
  · right
    rw [hrec]
    omega

/-! ### (D): THEOREM U's stream -/

theorem odd_oddPart {m : ℕ} (hm : m ≠ 0) : Odd (oddPart m) := by
  rw [Nat.odd_iff]
  by_contra h
  have h2 : 2 ∣ oddPart m := by omega
  have h3 := two_pow_padicValNat_mul_oddPart m
  apply pow_succ_padicValNat_not_dvd (p := 2) hm
  obtain ⟨w, hw⟩ := h2
  refine ⟨w, ?_⟩
  calc m = 2 ^ padicValNat 2 m * oddPart m := h3.symm
    _ = 2 ^ padicValNat 2 m * (2 * w) := by rw [← hw]
    _ = 2 ^ (padicValNat 2 m + 1) * w := by ring

theorem run_iterate (n r : ℕ) :
    ∀ i, i ≤ depth n r →
      2 ^ i * (collatzT^[r + i] n + 1) = 3 ^ i * (collatzT^[r] n + 1) := by
  intro i
  induction i with
  | zero => simp
  | succ i ih =>
      intro hi
      have h1 := ih (by omega)
      have hd := depth_run n r i (by omega)
      have hodd : collatzT^[r + i] n % 2 = 1 :=
        (depth_pos_iff n (r + i)).mp (by omega)
      have h2 := two_mul_T_add_one hodd
      have e : collatzT^[r + (i + 1)] n = collatzT (collatzT^[r + i] n) := by
        rw [← add_assoc, Function.iterate_succ_apply']
      rw [e, pow_succ, pow_succ]
      calc 2 ^ i * 2 * (collatzT (collatzT^[r + i] n) + 1)
          = 2 ^ i * (2 * (collatzT (collatzT^[r + i] n) + 1)) := by ring
        _ = 2 ^ i * (3 * (collatzT^[r + i] n + 1)) := by rw [h2]
        _ = 3 * (2 ^ i * (collatzT^[r + i] n + 1)) := by ring
        _ = 3 ^ i * 3 * (collatzT^[r] n + 1) := by rw [h1]; ring

theorem exit_add_one (n r : ℕ) :
    collatzT^[exitTime n r] n + 1 = 3 ^ depth n r * mantissa n r := by
  have h1 := run_iterate n r (depth n r) le_rfl
  have h2 : collatzT^[r] n + 1 = 2 ^ depth n r * mantissa n r :=
    (two_pow_padicValNat_mul_oddPart _).symm
  rw [h2] at h1
  have h3 : 2 ^ depth n r * (collatzT^[exitTime n r] n + 1) =
      2 ^ depth n r * (3 ^ depth n r * mantissa n r) := by
    rw [show exitTime n r = r + depth n r from rfl, h1]; ring
  exact Nat.eq_of_mul_eq_mul_left (pow_pos (by norm_num) _) h3

theorem gap_halving {n r r' : ℕ} (h : IsNextAnchor n r r') :
    ∀ j, j ≤ r' - exitTime n r →
      collatzT^[exitTime n r + j] n * 2 ^ j = collatzT^[exitTime n r] n := by
  have hlt := exit_lt_next h
  intro j
  induction j with
  | zero => simp
  | succ j ih =>
      intro hj
      have h1 := ih (by omega)
      have hd : depth n (exitTime n r + j) = 0 :=
        depth_zero_gap h (by omega) (by omega)
      have hev := (depth_zero_iff n _).mp hd
      have e : collatzT^[exitTime n r + (j + 1)] n =
          collatzT (collatzT^[exitTime n r + j] n) := by
        rw [← add_assoc, Function.iterate_succ_apply']
      rw [e, collatzT_of_even hev, pow_succ, ← h1]
      have : collatzT^[exitTime n r + j] n / 2 * 2 = collatzT^[exitTime n r + j] n := by omega
      calc collatzT^[exitTime n r + j] n / 2 * (2 ^ j * 2)
          = collatzT^[exitTime n r + j] n / 2 * 2 * 2 ^ j := by ring
        _ = _ := by rw [this]

theorem theoremUStream_of_next {n r r' : ℕ} (h : IsNextAnchor n r r') :
    collatzT^[r] n + 1 = 2 ^ depth n r * mantissa n r ∧
    Odd (mantissa n r) ∧
    collatzT^[exitTime n r] n = 3 ^ depth n r * mantissa n r - 1 ∧
    r' - exitTime n r =
      padicValNat 2 (3 ^ depth n r * mantissa n r - 1) ∧
    collatzT^[r'] n =
      (3 ^ depth n r * mantissa n r - 1) / 2 ^ (r' - exitTime n r) ∧
    mantissa n r' * 2 ^ (depth n r' + (r' - exitTime n r)) =
      3 ^ depth n r * mantissa n r + (2 ^ (r' - exitTime n r) - 1) ∧
    1 ≤ depth n r' := by
  have hlt := exit_lt_next h
  have hx : collatzT^[r] n + 1 = 2 ^ depth n r * mantissa n r :=
    (two_pow_padicValNat_mul_oddPart _).symm
  have hx' : collatzT^[r'] n + 1 = 2 ^ depth n r' * mantissa n r' :=
    (two_pow_padicValNat_mul_oddPart _).symm
  have hex := exit_add_one n r
  have hge := gap_halving h (r' - exitTime n r) le_rfl
  rw [show exitTime n r + (r' - exitTime n r) = r' by omega] at hge
  have hodd' : collatzT^[r'] n % 2 = 1 := (depth_pos_iff n r').mp h.2.1.1
  have hxe : collatzT^[exitTime n r] n = 3 ^ depth n r * mantissa n r - 1 := by omega
  have hG : 1 ≤ 2 ^ (r' - exitTime n r) := Nat.one_le_two_pow
  refine ⟨hx, ?_, hxe, ?_, ?_, ?_, h.2.1.1⟩
  · exact odd_oddPart (by omega)
  · rw [← hxe, ← hge]
    rw [padicValNat.mul (by omega) (by omega), padicValNat.prime_pow,
      padicValNat.eq_zero_of_not_dvd (by omega)]
    simp
  · rw [← hxe, ← hge]
    exact (Nat.mul_div_cancel _ (by omega)).symm
  · have e1 : 2 ^ (r' - exitTime n r) * collatzT^[r'] n + 1 = 3 ^ depth n r * mantissa n r := by
      rw [← hex, ← hge]; ring_nf
    have e2 : mantissa n r' * 2 ^ (depth n r' + (r' - exitTime n r)) =
        2 ^ (r' - exitTime n r) * (collatzT^[r'] n + 1) := by
      rw [hx', pow_add]; ring
    rw [e2, mul_add]
    omega

theorem theoremUStream_all {n : ℕ} : theoremUStream n :=
  fun _ _ h => theoremUStream_of_next h

theorem odd_mantissa (n r : ℕ) : Odd (mantissa n r) :=
  odd_oddPart (Nat.succ_ne_zero _)

theorem padicValNat_odd_mul_pow {m : ℕ} (hm : Odd m) (k : ℕ) :
    padicValNat 2 (m * 2 ^ k) = k := by
  have hm0 : m ≠ 0 := by rcases hm with ⟨j, hj⟩; omega
  have hnd : ¬ 2 ∣ m := by have := Nat.odd_iff.mp hm; omega
  rw [padicValNat.mul hm0 (pow_ne_zero _ (by norm_num)), padicValNat.prime_pow,
    padicValNat.eq_zero_of_not_dvd hnd, zero_add]

theorem hopAutonomous_all : hopAutonomous := by
  intro n n' r r' s s' _ _ h1 h2 hd hm
  obtain ⟨-, -, -, hg1, -, hid1, -⟩ := theoremUStream_of_next h1
  obtain ⟨-, -, -, hg2, -, hid2, -⟩ := theoremUStream_of_next h2
  have hg : r' - exitTime n r = s' - exitTime n' s := by
    rw [hg1, hg2, hd, hm]
  rw [← hg, ← hd, ← hm] at hid2
  have hid : mantissa n r' * 2 ^ (depth n r' + (r' - exitTime n r)) =
      mantissa n' s' * 2 ^ (depth n' s' + (r' - exitTime n r)) := by
    rw [hid1, hid2]
  have hv := congrArg (padicValNat 2) hid
  rw [padicValNat_odd_mul_pow (odd_mantissa n r'),
    padicValNat_odd_mul_pow (odd_mantissa n' s')] at hv
  have hdd : depth n r' = depth n' s' := by omega
  rw [hdd] at hid
  exact ⟨hg, hdd, Nat.eq_of_mul_eq_mul_right (pow_pos (by norm_num) _) hid⟩

/-! ### (E): the exact H1 demand -/

theorem exitTime_eq (n r : ℕ) : exitTime n r = r + depth n r := rfl

theorem clearance_nonneg (n r : ℕ) : 0 ≤ clearance n r :=
  (clearance_greatest n r).2 (Set.mem_insert _ _)

theorem clearance_attain (n r : ℕ) :
    (∀ j, exitTime n r ≤ j → score n j ≤ clearance n r - 2 * (exitTime n r : ℤ)) ∧
    ∃ j, exitTime n r ≤ j ∧ score n j = clearance n r - 2 * (exitTime n r : ℤ) := by
  have h := d3_isGreatest_score n (exitTime n r)
  refine ⟨fun j hj => h.2 ⟨j, hj, rfl⟩, ?_⟩
  obtain ⟨j, hj, hjeq⟩ := h.1
  exact ⟨j, hj, hjeq.symm⟩

theorem depth_eq_exit_sub {n r j : ℕ} (h1 : r ≤ j) (h2 : j ≤ exitTime n r) :
    depth n j = exitTime n r - j := by
  have hE := exitTime_eq n r
  have := depth_run n r (j - r) (by omega)
  rw [show r + (j - r) = j by omega] at this
  unfold exitTime
  omega

theorem next_le_of_gt_exit {n r r' ρ : ℕ} (h : IsNextAnchor n r r') (hρ : IsAnchor n ρ)
    (h1 : exitTime n r < ρ) : r' ≤ ρ := by
  have hE := exitTime_eq n r
  rcases h.2.2.2 ρ hρ with h2 | h2
  · omega
  · exact h2

theorem pd_run_iff {n r a : ℕ} (h1 : 1 ≤ a) (h2 : a ≤ depth n r) :
    IsPdTime n (exitTime n r - a) ↔ clearance n r ≤ 5 * (a : ℤ) := by
  have hE := exitTime_eq n r
  obtain ⟨hub, j0, hj0, hj0eq⟩ := clearance_attain n r
  have hk1 : r ≤ exitTime n r - a := by omega
  have hdk : depth n (exitTime n r - a) = a := by
    rw [depth_eq_exit_sub hk1 (by omega)]; omega
  have hsk : score n (exitTime n r - a) = 5 * (a : ℤ) - 2 * (exitTime n r : ℤ) := by
    unfold score
    rw [hdk]
    have : ((exitTime n r - a : ℕ) : ℤ) = (exitTime n r : ℤ) - a := by
      rw [Nat.cast_sub (by omega)]
    rw [this]
    ring
  rw [isPdTime_iff_le]
  constructor
  · intro h
    have := h j0 (by omega)
    omega
  · intro h j hj
    by_cases hje : exitTime n r ≤ j
    · have := hub j hje
      omega
    · push Not at hje
      have hd1 := depth_eq_exit_sub (n := n) (r := r) (j := j) (by omega) hje.le
      have hd2 := depth_eq_exit_sub (n := n) (r := r) (j := exitTime n r - a) hk1 (by omega)
      unfold score
      rw [hd1, hd2]
      have e1 : ((exitTime n r - j : ℕ) : ℤ) = (exitTime n r : ℤ) - j := by
        rw [Nat.cast_sub hje.le]
      have e2 : ((exitTime n r - (exitTime n r - a) : ℕ) : ℤ) = a := by
        have : exitTime n r - (exitTime n r - a) = a := by omega
        rw [this]
      rw [e1, e2]
      have : ((exitTime n r - a : ℕ) : ℤ) = (exitTime n r : ℤ) - a := by
        rw [Nat.cast_sub (by omega)]
      have hjk : ((exitTime n r - a : ℕ) : ℤ) ≤ j := by exact_mod_cast hj
      omega

theorem pd_anchor_iff {n r : ℕ} (hr : IsAnchor n r) :
    IsPdTime n r ↔ clearance n r ≤ 5 * (depth n r : ℤ) := by
  have hE := exitTime_eq n r
  have := pd_run_iff (n := n) (r := r) hr.1 le_rfl
  rwa [show exitTime n r - depth n r = r by omega] at this

theorem clearance_nonpos_of_pd_gap {n r k : ℕ} (hr : IsAnchor n r)
    (hmax : ∀ ρ, IsAnchor n ρ → r < ρ → k < ρ) (hk : exitTime n r ≤ k)
    (hpd : IsPdTime n k) : clearance n r ≤ 0 := by
  have hE := exitTime_eq n r
  have hd : depth n k = 0 := by
    refine depth_zero_of_noAnchor (t := exitTime n r) (depth_exit n r) k hk ?_
    intro ρ h1 h2 hρ
    have h3 : r < ρ := by have := hr.1; omega
    have := hmax ρ hρ h3
    omega
  have hsk : score n k = -2 * (k : ℤ) := by unfold score; rw [hd]; push_cast; ring
  rcases (clearance_greatest n r).1 with h0 | ⟨ρ, hρ, hρe, ht⟩
  · omega
  · have h3 : r < ρ := by have := hr.1; omega
    have := (isPdTime_iff_le n k).mp hpd ρ (hmax ρ hρ h3).le
    unfold score at this
    rw [ht]
    have hk' : (exitTime n r : ℤ) ≤ k := by exact_mod_cast hk
    have : score n k = -2 * (k : ℤ) := hsk
    unfold score at this
    omega

theorem minPdDepth {n r r' : ℕ} (h : IsNextAnchor n r r') (hpd : IsPdTime n r)
    (hQ : 0 < clearance n r) :
    IsLeast {t | ∃ k, r ≤ k ∧ k < r' ∧ IsPdTime n k ∧ t = depth n k}
      (((clearance n r).toNat + 4) / 5) := by
  have hE := exitTime_eq n r
  have hr := h.1
  have hlt := exit_lt_next h
  have hQd := (pd_anchor_iff hr).mp hpd
  have hq : ((clearance n r).toNat : ℤ) = clearance n r := Int.toNat_of_nonneg hQ.le
  have hd := hr.1
  constructor
  · have hc1 : 1 ≤ ((clearance n r).toNat + 4) / 5 := by omega
    have hc2 : ((clearance n r).toNat + 4) / 5 ≤ depth n r := by omega
    refine ⟨exitTime n r - ((clearance n r).toNat + 4) / 5, ?_, ?_, ?_, ?_⟩
    · omega
    · omega
    · rw [pd_run_iff (n := n) (r := r) hc1 hc2]
      omega
    · rw [depth_eq_exit_sub (n := n) (r := r)
        (j := exitTime n r - ((clearance n r).toNat + 4) / 5) (by omega) (by omega)]
      omega
  · rintro t ⟨k, hk1, hk2, hkpd, rfl⟩
    by_cases hke : k < exitTime n r
    · have hdk := depth_eq_exit_sub (n := n) (r := r) (j := k) hk1 hke.le
      have := (pd_run_iff (n := n) (r := r) (a := depth n k) (by omega) (by omega)).mp
        (by rwa [hdk, show exitTime n r - (exitTime n r - k) = k by omega])
      omega
    · push Not at hke
      exfalso
      have := clearance_nonpos_of_pd_gap hr (fun ρ hρ h3 => by
        rcases h.2.2.2 ρ hρ with h4 | h4 <;> omega) hke hkpd
      omega

theorem pd_pullback {n k : ℕ} (hpd : IsPdTime n k) (hk : 1 ≤ depth n k) :
    ∃ r, IsAnchor n r ∧ r ≤ k ∧ (∀ ρ, IsAnchor n ρ → r < ρ → k < ρ) ∧
      IsPdTime n r ∧ clearance n r ≤ 5 * (depth n k : ℤ) := by
  obtain ⟨ρ0, hρ0, hA0⟩ := exists_anchor_le_of_pos (n := n) k hk
  obtain ⟨r, hr, hrk, hmax⟩ := exists_blockOf (n := n) k ⟨ρ0, hA0, hρ0⟩
  have hlt := depth_lt_exit_of_pos hmax hk
  have hE := exitTime_eq n r
  have hdk := depth_eq_exit_sub (n := n) (r := r) (j := k) hrk hlt.le
  have hkeq : exitTime n r - depth n k = k := by omega
  have hQ : clearance n r ≤ 5 * (depth n k : ℤ) := by
    refine (pd_run_iff (n := n) (r := r) hk (by omega)).mp ?_
    rwa [hkeq]
  refine ⟨r, hr, hrk, hmax, ?_, hQ⟩
  rw [pd_anchor_iff hr]
  have : depth n k ≤ depth n r := by omega
  have : (depth n k : ℤ) ≤ depth n r := by exact_mod_cast this
  omega

theorem clearance_tends_of_h1 {n : ℕ} (h1 : L527.PdDepthsTendToInfinity n) :
    ClearanceTends n := by
  intro V
  obtain ⟨K, hK⟩ := h1 V
  refine ⟨K, fun r hrK hr hpd => ?_⟩
  by_contra hle
  push Not at hle
  have hnn := clearance_nonneg n r
  have hE := exitTime_eq n r
  have hQd := (pd_anchor_iff hr).mp hpd
  have hd := hr.1
  have hlt : r < exitTime n r := by omega
  rcases eq_or_lt_of_le hnn with h0 | hpos
  · -- Q = 0: the first even exit is pd at depth 0
    have hpde : IsPdTime n (exitTime n r) := by
      rw [isPdTime_iff_le]
      intro j hj
      have := (clearance_attain n r).1 j hj
      have hs : score n (exitTime n r) = -2 * (exitTime n r : ℤ) := by
        unfold score
        rw [show depth n (exitTime n r) = 0 from depth_exit n r]
        push_cast; ring
      omega
    have : V < depth n (exitTime n r) := hK (exitTime n r) (by omega) hpde
    rw [show depth n (exitTime n r) = 0 from depth_exit n r] at this
    omega
  · have hq : ((clearance n r).toNat : ℤ) = clearance n r := Int.toNat_of_nonneg hnn
    have hc1 : 1 ≤ ((clearance n r).toNat + 4) / 5 := by omega
    have hc2 : ((clearance n r).toNat + 4) / 5 ≤ depth n r := by omega
    have hpdk : IsPdTime n (exitTime n r - ((clearance n r).toNat + 4) / 5) := by
      rw [pd_run_iff (n := n) (r := r) hc1 hc2]
      omega
    have hge : K ≤ exitTime n r - ((clearance n r).toNat + 4) / 5 := by
      omega
    have : V < depth n (exitTime n r - ((clearance n r).toNat + 4) / 5) := hK _ hge hpdk
    rw [depth_eq_exit_sub (n := n) (r := r)
      (j := exitTime n r - ((clearance n r).toNat + 4) / 5) (by omega) (by omega)] at this
    omega

theorem h1_of_clearance_tends {n : ℕ} (hn : 1 ≤ n) (hc : ClearanceTends n) :
    L527.PdDepthsTendToInfinity n := by
  intro V
  obtain ⟨R, hR⟩ := hc (5 * V)
  obtain ⟨K, hKR, hKA⟩ := exists_anchor_ge hn R
  refine ⟨K, fun k hk hpd => ?_⟩
  by_cases hdk : 1 ≤ depth n k
  · obtain ⟨r, hr, hrk, hmax, hpdr, hQ⟩ := pd_pullback hpd hdk
    have hE := exitTime_eq n r
    have hKr : K ≤ r := by
      by_contra hlt
      push Not at hlt
      have := hmax K hKA hlt
      omega
    have := hR r (by omega) hr hpdr
    have : (5 * V : ℤ) < 5 * (depth n k : ℤ) := by push_cast at this; omega
    show V < depth n k
    omega
  · have hd0 : depth n k = 0 := by omega
    obtain ⟨r, hr, hrk, hmax⟩ := exists_blockOf (n := n) k ⟨K, hKA, hk⟩
    have hE := exitTime_eq n r
    have hKr : K ≤ r := by
      by_contra hlt
      push Not at hlt
      have := hmax K hKA hlt
      omega
    have hke : exitTime n r ≤ k := by
      by_contra hlt
      push Not at hlt
      have := depth_eq_exit_sub (n := n) (r := r) (j := k) hrk hlt.le
      omega
    have hQ := clearance_nonpos_of_pd_gap hr hmax hke hpd
    have hnn := clearance_nonneg n r
    have hpdr : IsPdTime n r := by
      rw [pd_anchor_iff hr]
      have := hr.1
      have : (1 : ℤ) ≤ depth n r := by exact_mod_cast this
      omega
    have := hR r (by omega) hr hpdr
    push_cast at this
    omega

theorem clearanceTends_iff_anchorDemandTends (n : ℕ) :
    ClearanceTends n ↔ AnchorDemandTends n := by
  have key : ∀ r (V : ℕ), IsAnchor n r →
      ((V : ℤ) < clearance n r ↔
        ∃ ρ, IsAnchor n ρ ∧ exitTime n r < ρ ∧
          (V : ℤ) < 3 * (depth n ρ : ℤ) - 2 * ((ρ : ℤ) - exitTime n r)) := by
    intro r V _
    have hB := clearance_greatest n r
    constructor
    · intro hV
      rcases hB.1 with h0 | ⟨ρ, hρ, hρe, ht⟩
      · omega
      · exact ⟨ρ, hρ, hρe, by rw [← ht]; exact hV⟩
    · rintro ⟨ρ, hρ, hρe, hV⟩
      have := hB.2 (Set.mem_insert_of_mem _ ⟨ρ, hρ, hρe, rfl⟩)
      omega
  constructor
  · intro h V
    obtain ⟨R, hR⟩ := h V
    exact ⟨R, fun r hrR hr hpd => (key r V hr).mp (hR r hrR hr hpd)⟩
  · intro h V
    obtain ⟨R, hR⟩ := h V
    exact ⟨R, fun r hrR hr hpd => (key r V hr).mpr (hR r hrR hr hpd)⟩

theorem exactH1Demand_all {n : ℕ} (hn : 1 ≤ n) : exactH1Demand n :=
  ⟨fun _ _ _ h1 h2 => pd_run_iff h1 h2,
   fun _ _ h hpd hQ => minPdDepth h hpd hQ,
   ⟨clearance_tends_of_h1, h1_of_clearance_tends hn⟩,
   clearanceTends_iff_anchorDemandTends n⟩

/-! ### (F): pd anchors recur -/

theorem pdAnchorRecurrence_all {n : ℕ} (hn : 1 ≤ n) : pdAnchorRecurrence n := by
  intro k
  let S : Set ℤ := {s | ∃ ρ, k ≤ ρ ∧ IsAnchor n ρ ∧ s = score n ρ}
  have hne : S.Nonempty := by
    obtain ⟨ρ, hρ, hA⟩ := exists_anchor_ge hn k
    exact ⟨_, ρ, hρ, hA, rfl⟩
  have hbdd : BddAbove S := by
    refine ⟨L527.d3 (collatzT^[k] n) - 2 * k, ?_⟩
    rintro s ⟨ρ, hρ, _, rfl⟩
    exact (d3_isGreatest_score n k).2 ⟨ρ, hρ, rfl⟩
  obtain ⟨ρ0, hρ0, hA0, hM⟩ := Int.csSup_mem hne hbdd
  refine ⟨ρ0, hρ0, hA0, ?_⟩
  rw [pd_iff_anchors]
  intro ρ hρ hlt
  rw [← hM]
  exact le_csSup hbdd ⟨ρ, by omega, hρ, rfl⟩

/-! ### The seed witnesses (computed) -/

/-- The 2-adic valuation by fuelled halving, kernel-computable. -/
def vAux : ℕ → ℕ → ℕ
  | 0, _ => 0
  | f + 1, m => if m % 2 = 0 then vAux f (m / 2) + 1 else 0

theorem padicValNat_eq_vAux : ∀ f m : ℕ, 0 < m → m ≤ f → padicValNat 2 m = vAux f m := by
  intro f
  induction f with
  | zero => intro m hm hmf; omega
  | succ f ih =>
      intro m hm hmf
      unfold vAux
      by_cases h : m % 2 = 0
      · simp only [h, ↓reduceIte]
        have hm2 : m = 2 * (m / 2) := by omega
        have h1 : padicValNat 2 m = padicValNat 2 (m / 2) + 1 := by
          conv_lhs => rw [hm2]
          rw [padicValNat.mul (by norm_num) (by omega), padicValNat.self (by norm_num)]
          omega
        rw [h1, ih (m / 2) (by omega) (by omega)]
      · simp only [h, ↓reduceIte]
        exact padicValNat.eq_zero_of_not_dvd (by omega)

/-- The computable depth. -/
def depthC (n k : ℕ) : ℕ :=
  vAux (collatzT^[k] n + 1) (collatzT^[k] n + 1)

theorem depth_eq_depthC (n k : ℕ) : depth n k = depthC n k :=
  padicValNat_eq_vAux _ _ (Nat.succ_pos _) le_rfl

theorem mantissa_eq (n r : ℕ) :
    mantissa n r = (collatzT^[r] n + 1) / 2 ^ depthC n r := by
  unfold mantissa oddPart
  rw [← depth_eq_depthC]
  rfl

theorem isAnchor_of_computed {n r : ℕ} (h1 : 1 ≤ depthC n r)
    (h2 : r = 0 ∨ depthC n (r - 1) = 0) : IsAnchor n r := by
  refine ⟨by rw [depth_eq_depthC]; exact h1, fun s hs => ?_⟩
  rcases h2 with h | h
  · omega
  · rw [depth_eq_depthC]
    have : s = r - 1 := by omega
    rw [this]; exact h

theorem isNextAnchor_of_computed {n r r' : ℕ} (hlt : r < r') (h1 : 1 ≤ depthC n r)
    (h2 : r = 0 ∨ depthC n (r - 1) = 0) (h3 : 1 ≤ depthC n r')
    (h4 : depthC n (r' - 1) = 0)
    (h5 : ∀ ρ < r', r < ρ → 1 ≤ depthC n (ρ - 1) ∨ depthC n ρ = 0) :
    IsNextAnchor n r r' := by
  refine ⟨isAnchor_of_computed h1 h2, isAnchor_of_computed h3 (Or.inr h4), hlt, ?_⟩
  intro ρ hρ
  by_contra hcon
  push Not at hcon
  have h6 := hρ.2 (ρ - 1) (by have := hρ.1; have := hcon.1; omega)
  have h7 := hρ.1
  rw [depth_eq_depthC] at h6 h7
  rcases h5 ρ hcon.2 hcon.1 with h | h <;> omega

theorem iterate_tail {n J : ℕ} (hJ : collatzT^[J] n = 1) :
    ∀ i, collatzT^[J + i] n = 1 ∨ collatzT^[J + i] n = 2 := by
  intro i
  induction i with
  | zero => left; simpa using hJ
  | succ i ih =>
      have e : collatzT^[J + (i + 1)] n = collatzT (collatzT^[J + i] n) := by
        rw [← add_assoc, Function.iterate_succ_apply']
      rw [e]
      rcases ih with h | h <;> rw [h]
      · right; decide
      · left; decide

theorem score_le_tail {n J : ℕ} (hJ : collatzT^[J] n = 1) {j : ℕ} (hj : J ≤ j) :
    score n j ≤ 3 - 2 * (J : ℤ) := by
  have h := iterate_tail hJ (j - J)
  rw [show J + (j - J) = j by omega] at h
  have hd : depth n j ≤ 1 := by
    unfold depth
    rcases h with h | h <;> rw [h]
    · decide +kernel
    · decide +kernel
  unfold score
  have : (depth n j : ℤ) ≤ 1 := by exact_mod_cast hd
  have : (J : ℤ) ≤ j := by exact_mod_cast hj
  omega

theorem clearance_eq_of_tail {n r J : ℕ} {v : ℤ} (hJ : collatzT^[J] n = 1)
    (hfin : ∀ j < J, exitTime n r ≤ j →
      3 * (depthC n j : ℤ) - 2 * j ≤ v - 2 * (exitTime n r : ℤ))
    (j1 : ℕ) (hj1a : exitTime n r ≤ j1)
    (hj1 : 3 * (depthC n j1 : ℤ) - 2 * j1 = v - 2 * (exitTime n r : ℤ))
    (htail : 3 - 2 * (J : ℤ) ≤ v - 2 * (exitTime n r : ℤ)) :
    clearance n r = v := by
  obtain ⟨hub, j0, hj0, hj0eq⟩ := clearance_attain n r
  have h1 := hub j1 hj1a
  have h2 : score n j1 = v - 2 * (exitTime n r : ℤ) := by
    unfold score; rw [depth_eq_depthC]; exact hj1
  have h3 : score n j0 ≤ v - 2 * (exitTime n r : ℤ) := by
    by_cases hj : j0 < J
    · have := hfin j0 hj hj0
      unfold score; rw [depth_eq_depthC]; exact this
    · have := score_le_tail hJ (by omega : J ≤ j0)
      omega
  omega

theorem tieWitness_proof : tieWitness := by
  have hJ : collatzT^[70] 27 = 1 := by decide +kernel
  have hn : IsNextAnchor 27 18 23 := by
    refine isNextAnchor_of_computed (by norm_num) ?_ ?_ ?_ ?_ ?_
    all_goals decide +kernel
  have hd18 : depth 27 18 = 4 := by rw [depth_eq_depthC]; decide +kernel
  have hd23 : depth 27 23 = 1 := by rw [depth_eq_depthC]; decide +kernel
  refine ⟨hn, hd18, hd23, ?_, ?_⟩
  · have he : exitTime 27 18 = 22 := by unfold exitTime; rw [hd18]
    refine clearance_eq_of_tail (J := 70) (v := 1) hJ ?_ 26 (by omega) ?_ ?_
    · rw [he]; decide +kernel
    · rw [he]; decide +kernel
    · rw [he]; decide +kernel
  · have he : exitTime 27 23 = 24 := by unfold exitTime; rw [hd23]
    refine clearance_eq_of_tail (J := 70) (v := 5) hJ ?_ 26 (by omega) ?_ ?_
    · rw [he]; decide +kernel
    · rw [he]; decide +kernel
    · rw [he]; decide +kernel

theorem frozenMantissa_proof : frozenMantissa := by
  refine ⟨⟨?_, ?_⟩, ⟨?_, ?_⟩⟩
  · refine isNextAnchor_of_computed (by norm_num) ?_ ?_ ?_ ?_ ?_
    all_goals decide +kernel
  · rw [mantissa_eq, mantissa_eq]; decide +kernel
  · refine isNextAnchor_of_computed (by norm_num) ?_ ?_ ?_ ?_ ?_
    all_goals decide +kernel
  · rw [mantissa_eq, mantissa_eq]; decide +kernel

/-! ### The claim -/

/-- **L577 (the anchor-clearance reduction).** -/
theorem claim : statement :=
  ⟨⟨fun _ hx => run_law hx, fun _ => one_le_padicValNat_iff⟩, hopAutonomous_all,
   tieWitness_proof, frozenMantissa_proof,
   fun _ hn => ⟨setting_all _, anchorStructure_all hn, pdAnchorOnly_all _,
     clearanceClosedForm_all _, oneBlockRecursion_all _, theoremUStream_all,
     exactH1Demand_all hn, pdAnchorRecurrence_all hn⟩⟩

end Collatz.L577
