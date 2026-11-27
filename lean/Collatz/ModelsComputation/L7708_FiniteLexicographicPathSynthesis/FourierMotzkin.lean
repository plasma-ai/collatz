/-
Collatz/ModelsComputation/L7708_FiniteLexicographicPathSynthesis/FourierMotzkin.lean -- part of the
proof of claim L7708: Fourier-Motzkin elimination over integer
rows with rational assignments.
-/
import Collatz.ModelsComputation.L7708_FiniteLexicographicPathSynthesis.Statement

namespace Collatz.L7708

/-! Integer coefficient lists and their values -/

/-- The value `∑ i, l_i x_i` of an integer coefficient list at a rational assignment. -/
def evalL (l : List ℤ) (x : ℕ → ℚ) : ℚ :=
  ∑ i ∈ Finset.range l.length, (l.getD i 0 : ℚ) * x i

lemma evalL_eq_of_le (l : List ℤ) (x : ℕ → ℚ) {N : ℕ} (hN : l.length ≤ N) :
    evalL l x = ∑ i ∈ Finset.range N, (l.getD i 0 : ℚ) * x i := by
  unfold evalL
  apply Finset.sum_subset (Finset.range_subset_range.2 hN)
  intro i _ hi
  rw [Finset.mem_range, not_lt] at hi
  rw [List.getD_eq_default _ _ hi]
  simp

lemma evalL_nil (x : ℕ → ℚ) : evalL [] x = 0 := by
  simp [evalL]

/-- The pointwise sum of two coefficient lists. -/
def addL (l l' : List ℤ) : List ℤ :=
  (List.range (max l.length l'.length)).map fun i => l.getD i 0 + l'.getD i 0

/-- A coefficient list times a scalar. -/
def scaleL (a : ℤ) (l : List ℤ) : List ℤ :=
  l.map fun b => a * b

/-- The coefficient list `a` at position `i` and zero elsewhere. -/
def unitL (i : ℕ) (a : ℤ) : List ℤ :=
  (List.range (i + 1)).map fun t => if t = i then a else 0

lemma length_addL (l l' : List ℤ) : (addL l l').length = max l.length l'.length := by
  simp [addL]

lemma getD_addL (l l' : List ℤ) (i : ℕ) :
    (addL l l').getD i 0 = l.getD i 0 + l'.getD i 0 := by
  by_cases hi : i < max l.length l'.length
  · simp [addL, List.getD_eq_getElem?_getD, hi]
  · rw [not_lt] at hi
    rw [List.getD_eq_default _ _ (by rw [length_addL]; exact hi),
      List.getD_eq_default _ _ (le_trans (le_max_left _ _) hi),
      List.getD_eq_default _ _ (le_trans (le_max_right _ _) hi)]
    simp

lemma evalL_addL (l l' : List ℤ) (x : ℕ → ℚ) :
    evalL (addL l l') x = evalL l x + evalL l' x := by
  rw [evalL_eq_of_le l x (le_max_left l.length l'.length),
    evalL_eq_of_le l' x (le_max_right l.length l'.length), evalL, length_addL,
    ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [getD_addL]
  push_cast
  ring

lemma length_scaleL (a : ℤ) (l : List ℤ) : (scaleL a l).length = l.length := by
  simp [scaleL]

lemma evalL_scaleL (a : ℤ) (l : List ℤ) (x : ℕ → ℚ) :
    evalL (scaleL a l) x = a * evalL l x := by
  unfold evalL
  rw [length_scaleL, Finset.mul_sum]
  refine Finset.sum_congr rfl fun i hi => ?_
  rw [Finset.mem_range] at hi
  simp only [scaleL, List.getD_eq_getElem?_getD, List.getElem?_map, List.getElem?_eq_getElem hi,
    Option.map_some, Option.getD_some]
  push_cast
  ring

lemma evalL_map_range (n : ℕ) (F : ℕ → ℤ) (x : ℕ → ℚ) :
    evalL ((List.range n).map F) x = ∑ j ∈ Finset.range n, (F j : ℚ) * x j := by
  unfold evalL
  simp only [List.length_map, List.length_range]
  refine Finset.sum_congr rfl fun i hi => ?_
  rw [Finset.mem_range] at hi
  simp [List.getD_eq_getElem?_getD, hi]

lemma evalL_unitL (i : ℕ) (a : ℤ) (x : ℕ → ℚ) : evalL (unitL i a) x = a * x i := by
  rw [unitL, evalL_map_range, Finset.sum_eq_single i]
  · simp
  · intro t _ ht
    simp [ht]
  · intro h
    simp at h

lemma evalL_head_tail (l : List ℤ) (x : ℕ → ℚ) :
    evalL l x = l.headI * x 0 + evalL l.tail (fun i => x (i + 1)) := by
  cases l with
  | nil => simp [evalL]
  | cons a t =>
    unfold evalL
    rw [List.length_cons, Finset.sum_range_succ']
    simp only [List.getD_cons_succ, List.getD_cons_zero, List.headI_cons, List.tail_cons]
    ring

/-! Rows and Fourier-Motzkin elimination -/

/-- A row: a coefficient list and a strictness flag. -/
abbrev Row : Type := List ℤ × Bool

/-- An assignment satisfies a row: its value is nonnegative, and positive when strict. -/
def RowSat (r : Row) (x : ℕ → ℚ) : Prop :=
  0 ≤ evalL r.1 x ∧ (r.2 = true → 0 < evalL r.1 x)

/-- An assignment satisfies every row. -/
def Sat (rows : List Row) (x : ℕ → ℚ) : Prop :=
  ∀ r ∈ rows, RowSat r x

/-- The combination eliminating the first variable from a row with positive and a row with
negative leading coefficient. -/
def combine (p q : Row) : Row :=
  (addL (scaleL (-q.1.headI) p.1.tail) (scaleL p.1.headI q.1.tail), p.2 || q.2)

/-- One Fourier-Motzkin step: eliminate the first variable. -/
def elimStep (rows : List Row) : List Row :=
  (rows.filter fun r => r.1.headI = 0).map (fun r => (r.1.tail, r.2)) ++
    (rows.filter fun r => 0 < r.1.headI).flatMap fun p =>
      (rows.filter fun r => r.1.headI < 0).map fun q => combine p q

/-- The longest coefficient list of the rows. -/
def maxLen (rows : List Row) : ℕ :=
  (rows.map fun r => r.1.length).foldr max 0

/-- Fourier-Motzkin feasibility: eliminate every variable and look for a strict row. -/
def fmFeasible (rows : List Row) : Bool :=
  (elimStep^[maxLen rows] rows).all fun r => !r.2

lemma evalL_combine (p q : Row) (x : ℕ → ℚ) :
    evalL (combine p q).1 (fun i => x (i + 1)) =
      (-q.1.headI : ℚ) * evalL p.1 x + p.1.headI * evalL q.1 x := by
  rw [evalL_head_tail p.1 x, evalL_head_tail q.1 x, combine, evalL_addL, evalL_scaleL,
    evalL_scaleL]
  push_cast
  ring

/-- Elimination keeps satisfiable systems satisfiable. -/
lemma sat_elimStep_of_sat {rows : List Row} {x : ℕ → ℚ} (h : Sat rows x) :
    Sat (elimStep rows) (fun i => x (i + 1)) := by
  intro r hr
  rcases List.mem_append.1 hr with hr | hr
  · obtain ⟨r₀, hr₀, rfl⟩ := List.mem_map.1 hr
    obtain ⟨hr₀, hz⟩ := List.mem_filter.1 hr₀
    have hz : r₀.1.headI = 0 := of_decide_eq_true hz
    have := evalL_head_tail r₀.1 x
    rw [hz] at this
    simp only [Int.cast_zero, zero_mul, zero_add] at this
    unfold RowSat
    rw [← this]
    exact h r₀ hr₀
  · obtain ⟨p, hp, hr⟩ := List.mem_flatMap.1 hr
    obtain ⟨q, hq, rfl⟩ := List.mem_map.1 hr
    obtain ⟨hp, ha⟩ := List.mem_filter.1 hp
    obtain ⟨hq, hb⟩ := List.mem_filter.1 hq
    have ha : (0 : ℚ) < p.1.headI := by exact_mod_cast of_decide_eq_true ha
    have hb : (q.1.headI : ℚ) < 0 := by exact_mod_cast of_decide_eq_true hb
    obtain ⟨hp0, hps⟩ := h p hp
    obtain ⟨hq0, hqs⟩ := h q hq
    unfold RowSat
    rw [evalL_combine]
    refine ⟨by nlinarith, fun hs => ?_⟩
    rcases Bool.or_eq_true _ _ ▸ hs with hs | hs
    · nlinarith [hps hs]
    · nlinarith [hqs hs]

/-- A point strictly or weakly above finitely many lower bounds and below finitely many upper
bounds exists when every lower bound lies below every upper bound, strictly when either is
strict. -/
lemma exists_between_bounds {ι κ : Type} (P : List ι) (Q : List κ) (l : ι → ℚ) (sl : ι → Bool)
    (u : κ → ℚ) (su : κ → Bool)
    (h : ∀ i ∈ P, ∀ j ∈ Q, l i ≤ u j ∧ ((sl i || su j) = true → l i < u j)) :
    ∃ x : ℚ, (∀ i ∈ P, l i ≤ x ∧ (sl i = true → l i < x)) ∧
      (∀ j ∈ Q, x ≤ u j ∧ (su j = true → x < u j)) := by
  classical
  by_cases hP : P = []
  · subst hP
    by_cases hQ : Q = []
    · subst hQ
      exact ⟨0, by simp, by simp⟩
    · obtain ⟨j₀, hj₀, hmin⟩ := Finset.exists_min_image Q.toFinset u
        (List.toFinset_nonempty_iff Q |>.2 hQ)
      refine ⟨u j₀ - 1, by simp, fun j hj => ?_⟩
      have := hmin j (List.mem_toFinset.2 hj)
      exact ⟨by linarith, fun _ => by linarith⟩
  · obtain ⟨i₀, hi₀, hmax⟩ := Finset.exists_max_image P.toFinset l
      (List.toFinset_nonempty_iff P |>.2 hP)
    have hi₀ := List.mem_toFinset.1 hi₀
    by_cases hQ : Q = []
    · subst hQ
      refine ⟨l i₀ + 1, fun i hi => ?_, by simp⟩
      have := hmax i (List.mem_toFinset.2 hi)
      exact ⟨by linarith, fun _ => by linarith⟩
    · obtain ⟨j₀, hj₀, hmin⟩ := Finset.exists_min_image Q.toFinset u
        (List.toFinset_nonempty_iff Q |>.2 hQ)
      have hj₀ := List.mem_toFinset.1 hj₀
      rcases (h i₀ hi₀ j₀ hj₀).1.lt_or_eq with hlt | heq
      · refine ⟨(l i₀ + u j₀) / 2, fun i hi => ?_, fun j hj => ?_⟩
        · have := hmax i (List.mem_toFinset.2 hi)
          exact ⟨by linarith, fun _ => by linarith⟩
        · have := hmin j (List.mem_toFinset.2 hj)
          exact ⟨by linarith, fun _ => by linarith⟩
      · refine ⟨l i₀, fun i hi => ⟨hmax i (List.mem_toFinset.2 hi), fun hs => ?_⟩,
          fun j hj => ⟨?_, fun hs => ?_⟩⟩
        · have := (h i hi j₀ hj₀).2 (by simp [hs])
          linarith
        · have := hmin j (List.mem_toFinset.2 hj)
          linarith
        · exact (h i₀ hi₀ j hj).2 (by simp [hs])

/-- Elimination is exact: a solution of the eliminated system extends to the original one. -/
lemma exists_sat_of_sat_elimStep {rows : List Row} {y : ℕ → ℚ} (h : Sat (elimStep rows) y) :
    ∃ x : ℕ → ℚ, Sat rows x := by
  classical
  let P := rows.filter fun r => 0 < r.1.headI
  let Q := rows.filter fun r => r.1.headI < 0
  let lo : Row → ℚ := fun p => -evalL p.1.tail y / p.1.headI
  let hi : Row → ℚ := fun q => evalL q.1.tail y / (-q.1.headI)
  have hpair : ∀ p ∈ P, ∀ q ∈ Q, lo p ≤ hi q ∧ ((p.2 || q.2) = true → lo p < hi q) := by
    intro p hp q hq
    have hc : combine p q ∈ elimStep rows :=
      List.mem_append_right _ (List.mem_flatMap.2 ⟨p, hp, List.mem_map.2 ⟨q, hq, rfl⟩⟩)
    obtain ⟨h0, hs⟩ := h _ hc
    have ha : (0 : ℚ) < p.1.headI := by exact_mod_cast of_decide_eq_true (List.mem_filter.1 hp).2
    have hb : (0 : ℚ) < -q.1.headI := by
      have : (q.1.headI : ℚ) < 0 := by exact_mod_cast of_decide_eq_true (List.mem_filter.1 hq).2
      linarith
    have hval : evalL (combine p q).1 y =
        (-q.1.headI : ℚ) * evalL p.1.tail y + p.1.headI * evalL q.1.tail y := by
      rw [combine, evalL_addL, evalL_scaleL, evalL_scaleL]
      push_cast
      ring
    rw [hval] at h0 hs
    simp only [lo, hi]
    rw [div_le_div_iff₀ ha hb, div_lt_div_iff₀ ha hb]
    refine ⟨by nlinarith, fun hst => by nlinarith [hs hst]⟩
  obtain ⟨x₀, hlo, hhi⟩ := exists_between_bounds P Q lo (fun p => p.2) hi (fun q => q.2) hpair
  refine ⟨fun i => if i = 0 then x₀ else y (i - 1), fun r hr => ?_⟩
  have hev : evalL r.1 (fun i => if i = 0 then x₀ else y (i - 1)) =
      r.1.headI * x₀ + evalL r.1.tail y := by
    rw [evalL_head_tail]
    simp
  unfold RowSat
  rw [hev]
  rcases lt_trichotomy r.1.headI 0 with hneg | hzero | hpos
  · obtain ⟨h1, h2⟩ := hhi r (List.mem_filter.2 ⟨hr, decide_eq_true hneg⟩)
    have hb : (0 : ℚ) < -r.1.headI := by
      have : (r.1.headI : ℚ) < 0 := by exact_mod_cast hneg
      linarith
    simp only [hi] at h1 h2
    rw [le_div_iff₀ hb] at h1
    refine ⟨by linarith, fun hs => ?_⟩
    have := h2 hs
    rw [lt_div_iff₀ hb] at this
    linarith
  · obtain ⟨h1, h2⟩ := h (r.1.tail, r.2)
      (List.mem_append_left _ (List.mem_map.2 ⟨r, List.mem_filter.2 ⟨hr, decide_eq_true hzero⟩,
        rfl⟩))
    rw [hzero]
    simp only [Int.cast_zero, zero_mul, zero_add]
    exact ⟨h1, h2⟩
  · obtain ⟨h1, h2⟩ := hlo r (List.mem_filter.2 ⟨hr, decide_eq_true hpos⟩)
    have ha : (0 : ℚ) < r.1.headI := by exact_mod_cast hpos
    simp only [lo] at h1 h2
    rw [div_le_iff₀ ha] at h1
    refine ⟨by linarith, fun hs => ?_⟩
    have := h2 hs
    rw [div_lt_iff₀ ha] at this
    linarith

lemma exists_sat_elimStep_iff (rows : List Row) :
    (∃ x, Sat (elimStep rows) x) ↔ ∃ x, Sat rows x := by
  constructor
  · rintro ⟨y, hy⟩
    exact exists_sat_of_sat_elimStep hy
  · rintro ⟨x, hx⟩
    exact ⟨_, sat_elimStep_of_sat hx⟩

lemma exists_sat_iterate_iff (rows : List Row) (n : ℕ) :
    (∃ x, Sat (elimStep^[n] rows) x) ↔ ∃ x, Sat rows x := by
  induction n generalizing rows with
  | zero => rfl
  | succ n ih => rw [Function.iterate_succ_apply, ih, exists_sat_elimStep_iff]

lemma length_tail_le (l : List ℤ) {n : ℕ} (h : l.length ≤ n + 1) : l.tail.length ≤ n := by
  rw [List.length_tail]
  omega

lemma elimStep_length {rows : List Row} {n : ℕ} (h : ∀ r ∈ rows, r.1.length ≤ n + 1) :
    ∀ r ∈ elimStep rows, r.1.length ≤ n := by
  intro r hr
  rcases List.mem_append.1 hr with hr | hr
  · obtain ⟨r₀, hr₀, rfl⟩ := List.mem_map.1 hr
    exact length_tail_le _ (h r₀ (List.mem_filter.1 hr₀).1)
  · obtain ⟨p, hp, hr⟩ := List.mem_flatMap.1 hr
    obtain ⟨q, hq, rfl⟩ := List.mem_map.1 hr
    rw [combine, length_addL, length_scaleL, length_scaleL]
    exact max_le (length_tail_le _ (h p (List.mem_filter.1 hp).1))
      (length_tail_le _ (h q (List.mem_filter.1 hq).1))

lemma iterate_length {rows : List Row} {N : ℕ} (h : ∀ r ∈ rows, r.1.length ≤ N) :
    ∀ k ≤ N, ∀ r ∈ elimStep^[k] rows, r.1.length ≤ N - k := by
  intro k hk
  induction k with
  | zero => simpa using h
  | succ k ih =>
    rw [Function.iterate_succ_apply']
    exact elimStep_length (n := N - (k + 1)) fun r hr => by
      have := ih (by omega) r hr
      omega

lemma length_le_maxLen (rows : List Row) : ∀ r ∈ rows, r.1.length ≤ maxLen rows := by
  intro r hr
  unfold maxLen
  induction rows with
  | nil => simp at hr
  | cons s rows ih =>
    simp only [List.map_cons, List.foldr_cons]
    rcases List.mem_cons.1 hr with rfl | hr
    · exact le_max_left _ _
    · exact le_trans (ih hr) (le_max_right _ _)

/-- Fourier-Motzkin decides the satisfiability of a system of rows. -/
theorem fmFeasible_iff (rows : List Row) : fmFeasible rows = true ↔ ∃ x, Sat rows x := by
  rw [← exists_sat_iterate_iff rows (maxLen rows)]
  have hlen := iterate_length (length_le_maxLen rows) _ le_rfl
  simp only [Nat.sub_self, Nat.le_zero, List.length_eq_zero_iff] at hlen
  unfold fmFeasible
  rw [List.all_eq_true]
  constructor
  · intro h
    refine ⟨fun _ => 0, fun r hr => ?_⟩
    rw [RowSat, hlen r hr, evalL_nil]
    refine ⟨le_rfl, fun hs => ?_⟩
    have := h r hr
    simp [hs] at this
  · rintro ⟨x, hx⟩ r hr
    have := hx r hr
    rw [RowSat, hlen r hr, evalL_nil] at this
    cases hs : r.2
    · rfl
    · exact absurd (this.2 hs) (lt_irrefl 0)

end Collatz.L7708
