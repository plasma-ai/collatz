/-
Collatz/ModelsComputation/L5281_ConstantFiberRescheduling/Proof.lean -- proof
of claim L5281.

Wiki claim: wiki/theory/models_computation/source_elimination/L5281_constant_fiber_rescheduling
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* The affine form: the constant of a word obeys the front recursion
  `constB (E :: X) = 2 constB X + 3^o`, `constB (O :: X) = 2 constB X`
  and the append laws (`constAux_eq`, `constB_append_false/true`), and an
  actual run satisfies `2^L W(a) = 3^o a + B` (`run_affine`).
* Integrality implies actuality: if `2^L` divides `3^o a + B` then the
  run is legal (`run_of_dvd`), which supplies every parity guard of the
  alternative word `V`.
* The recurrence (21): words split at their last letter
  (`oddSupport_succ`), and the holes at length 14 are read off a
  computable model of the recurrence (`fib`, `oddSupport_eq_fib`).
* Canonical normalization: a positive even rank divisible by 3 is the
  O-image of a smaller one (`exists_rank_of_even`), and the initial
  halving run of an odd cut is removed (`exists_halved`).
* The three cases: delta < i is the co-orbit source `R/2^delta`;
  delta = i uses the halving run of `w - 1`; delta > i replays `V`
  backwards by induction on its last letter (`replay`), the replayed
  suffix is literal, and the cut pays by (30).
-/
import Collatz.ModelsComputation.L5281_ConstantFiberRescheduling.Statement

namespace Collatz.L5281

open Collatz.L5272 (IsRank)

/-! ## Words, runs and constants -/

theorem run_append (X Y : List Bool) (a : ℕ) :
    run (X ++ Y) a = (run X a).bind (run Y) := by
  induction X generalizing a with
  | nil => simp [run]
  | cons x X ih =>
    simp only [List.cons_append, run, Option.bind_assoc]
    cases h : step x a with
    | none => simp
    | some b => simpa using ih b

theorem oddCount_nil : oddCount [] = 0 := by simp [oddCount]

theorem oddCount_cons_false (X : List Bool) :
    oddCount (false :: X) = oddCount X := by simp [oddCount]

theorem oddCount_cons_true (X : List Bool) :
    oddCount (true :: X) = oddCount X + 1 := by simp [oddCount]

theorem evenCount_cons_false (X : List Bool) :
    evenCount (false :: X) = evenCount X + 1 := by simp [evenCount]

theorem evenCount_cons_true (X : List Bool) :
    evenCount (true :: X) = evenCount X := by simp [evenCount]

theorem oddCount_append (X Y : List Bool) :
    oddCount (X ++ Y) = oddCount X + oddCount Y := by
  simp [oddCount, List.count_append]

theorem evenCount_append (X Y : List Bool) :
    evenCount (X ++ Y) = evenCount X + evenCount Y := by
  simp [evenCount, List.count_append]

theorem oddCount_add_evenCount (X : List Bool) :
    oddCount X + evenCount X = X.length := by
  induction X with
  | nil => simp [oddCount, evenCount]
  | cons x X ih => cases x <;> simp [oddCount_cons_false, oddCount_cons_true,
      evenCount_cons_false, evenCount_cons_true] <;> omega

theorem constAux_eq (X : List Bool) (j B : ℕ) :
    constAux X j B = 3 ^ oddCount X * B + 2 ^ j * constB X := by
  induction X generalizing j B with
  | nil => simp [constAux, constB, oddCount_nil]
  | cons x X ih =>
    cases x
    · have h1 : constB (false :: X) = 3 ^ oddCount X + 2 * constB X := by
        have := ih 1 (0 + 2 ^ 0)
        simp only [constB, constAux] at this ⊢
        simpa using this
      rw [oddCount_cons_false, h1, constAux, ih]
      ring
    · have h1 : constB (true :: X) = 2 * constB X := by
        have := ih 1 (3 * 0)
        simp only [constB, constAux] at this ⊢
        simpa using this
      rw [oddCount_cons_true, h1, constAux, ih]
      ring

theorem constB_cons_false (X : List Bool) :
    constB (false :: X) = 3 ^ oddCount X + 2 * constB X := by
  have := constAux_eq X 1 (0 + 2 ^ 0)
  simp only [constB, constAux] at this ⊢
  simpa using this

theorem constB_cons_true (X : List Bool) :
    constB (true :: X) = 2 * constB X := by
  have := constAux_eq X 1 (3 * 0)
  simp only [constB, constAux] at this ⊢
  simpa using this

theorem constAux_append (X Y : List Bool) (j B : ℕ) :
    constAux (X ++ Y) j B = constAux Y (j + X.length) (constAux X j B) := by
  induction X generalizing j B with
  | nil => simp [constAux]
  | cons x X ih =>
    cases x <;> simp [constAux, ih] <;> ring_nf

theorem constB_append_false (X : List Bool) :
    constB (X ++ [false]) = constB X + 2 ^ X.length := by
  simp [constB, constAux_append, constAux]

theorem constB_append_true (X : List Bool) :
    constB (X ++ [true]) = 3 * constB X := by
  simp [constB, constAux_append, constAux]

/-! ## The affine form and integrality -/

theorem run_affine (X : List Bool) (a z : ℕ) (h : run X a = some z) :
    2 ^ X.length * z = 3 ^ oddCount X * a + constB X := by
  induction X generalizing a with
  | nil =>
    simp only [run, Option.some.injEq] at h
    simp [h, oddCount_nil, constB, constAux]
  | cons x X ih =>
    cases x
    · simp only [run, step] at h
      split_ifs at h with h1
      · have := ih _ h
        rw [List.length_cons, oddCount_cons_false, constB_cons_false, pow_succ]
        have h2 : a + 1 = 2 * ((a + 1) / 2) := by omega
        calc 2 ^ X.length * 2 * z = 2 * (2 ^ X.length * z) := by ring
          _ = 2 * (3 ^ oddCount X * ((a + 1) / 2) + constB X) := by rw [this]
          _ = 3 ^ oddCount X * (2 * ((a + 1) / 2)) + 2 * constB X := by ring
          _ = 3 ^ oddCount X * a + (3 ^ oddCount X + 2 * constB X) := by
            rw [← h2]; ring
      · simp at h
    · simp only [run, step] at h
      split_ifs at h with h1
      · have := ih _ h
        rw [List.length_cons, oddCount_cons_true, constB_cons_true, pow_succ]
        have h2 : 3 * a / 2 * 2 = 3 * a := by omega
        calc 2 ^ X.length * 2 * z = 2 * (2 ^ X.length * z) := by ring
          _ = 2 * (3 ^ oddCount X * (3 * a / 2) + constB X) := by rw [this]
          _ = 3 ^ oddCount X * (3 * a / 2 * 2) + 2 * constB X := by ring
          _ = 3 ^ (oddCount X + 1) * a + 2 * constB X := by rw [h2]; ring
      · simp at h

theorem run_of_dvd (X : List Bool) (a : ℕ)
    (h : 2 ^ X.length ∣ 3 ^ oddCount X * a + constB X) : ∃ z, run X a = some z := by
  induction X generalizing a with
  | nil => exact ⟨a, by simp [run]⟩
  | cons x X ih =>
    rw [List.length_cons, pow_succ] at h
    have h3 : Odd (3 ^ oddCount X) := Odd.pow (by decide)
    cases x
    · rw [oddCount_cons_false, constB_cons_false] at h
      have h2 : 2 ∣ 3 ^ oddCount X * (a + 1) := by
        have : 2 ∣ 3 ^ oddCount X * (a + 1) + 2 * constB X :=
          (Dvd.intro_left _ rfl).trans (by
            have e : 3 ^ oddCount X * (a + 1) + 2 * constB X
                = 3 ^ oddCount X * a + (3 ^ oddCount X + 2 * constB X) := by ring
            rw [e]; exact h)
        exact (Nat.dvd_add_left (Dvd.intro _ rfl)).mp this
      have h4 : 2 ∣ a + 1 := by
        rcases (Nat.Prime.dvd_mul Nat.prime_two).mp h2 with h5 | h5
        · exact absurd (Nat.even_iff.mpr (Nat.mod_eq_zero_of_dvd h5)) (Nat.not_even_iff_odd.mpr h3)
        · exact h5
      obtain ⟨c, hc⟩ := h4
      have ha : a % 2 = 1 := by omega
      have hz : (a + 1) / 2 = c := by omega
      have : 2 ^ X.length ∣ 3 ^ oddCount X * c + constB X := by
        have e : 3 ^ oddCount X * a + (3 ^ oddCount X + 2 * constB X)
            = 2 * (3 ^ oddCount X * c + constB X) := by
          have : a = 2 * c - 1 := by omega
          have h6 : a + 1 = 2 * c := hc
          calc 3 ^ oddCount X * a + (3 ^ oddCount X + 2 * constB X)
              = 3 ^ oddCount X * (a + 1) + 2 * constB X := by ring
            _ = 2 * (3 ^ oddCount X * c + constB X) := by rw [h6]; ring
        rw [e, mul_comm (2 ^ X.length) 2] at h
        exact Nat.dvd_of_mul_dvd_mul_left (by norm_num) h
      obtain ⟨z, hz'⟩ := ih c this
      exact ⟨z, by simp [run, step, ha, hz, hz']⟩
    · rw [oddCount_cons_true, constB_cons_true] at h
      have h2 : 2 ∣ 3 ^ (oddCount X + 1) * a := by
        have : 2 ∣ 3 ^ (oddCount X + 1) * a + 2 * constB X := (Dvd.intro_left _ rfl).trans h
        exact (Nat.dvd_add_left (Dvd.intro _ rfl)).mp this
      have h3' : Odd (3 ^ (oddCount X + 1)) := Odd.pow (by decide)
      have h4 : 2 ∣ a := by
        rcases (Nat.Prime.dvd_mul Nat.prime_two).mp h2 with h5 | h5
        · exact absurd (Nat.even_iff.mpr (Nat.mod_eq_zero_of_dvd h5)) (Nat.not_even_iff_odd.mpr h3')
        · exact h5
      obtain ⟨c, hc⟩ := h4
      have ha : a % 2 = 0 := by omega
      have hz : 3 * a / 2 = 3 * c := by omega
      have : 2 ^ X.length ∣ 3 ^ oddCount X * (3 * c) + constB X := by
        have e : 3 ^ (oddCount X + 1) * a + 2 * constB X
            = 2 * (3 ^ oddCount X * (3 * c) + constB X) := by
          rw [hc]; ring
        rw [e, mul_comm (2 ^ X.length) 2] at h
        exact Nat.dvd_of_mul_dvd_mul_left (by norm_num) h
      obtain ⟨z, hz'⟩ := ih (3 * c) this
      exact ⟨z, by simp [run, step, ha, hz, hz']⟩

/-! ## The constant recurrence and the support holes -/

theorem oddSupport_zero_zero : oddSupport 0 0 = {0} := by
  ext o
  constructor
  · rintro ⟨X, hX, -, rfl⟩
    rw [List.length_eq_zero_iff.mp hX]
    simp [oddCount_nil]
  · intro h
    exact ⟨[], rfl, by simp [constB, constAux], by simpa [oddCount_nil] using h.symm⟩

theorem oddSupport_zero_ne (B : ℕ) (hB : B ≠ 0) : oddSupport 0 B = ∅ := by
  ext o
  simp only [Set.mem_empty_iff_false, iff_false]
  rintro ⟨X, hX, hc, -⟩
  rw [List.length_eq_zero_iff.mp hX] at hc
  exact hB (by simpa [constB, constAux] using hc.symm)

theorem oddSupport_succ (L B : ℕ) : oddSupport (L + 1) B =
    {o | 2 ^ L ≤ B ∧ o ∈ oddSupport L (B - 2 ^ L)} ∪
      {o | 3 ∣ B ∧ o ∈ (fun o' => o' + 1) '' oddSupport L (B / 3)} := by
  ext o
  constructor
  · rintro ⟨X, hX, hB, ho⟩
    rcases List.eq_nil_or_concat X with rfl | ⟨X', x, rfl⟩
    · simp at hX
    · simp only [List.concat_eq_append] at hX hB ho
      have hL : X'.length = L := by simpa using hX
      cases x
      · left
        rw [constB_append_false, hL] at hB
        refine ⟨by omega, X', hL, by omega, ?_⟩
        simpa [oddCount_append, oddCount] using ho
      · right
        rw [constB_append_true] at hB
        refine ⟨⟨constB X', by omega⟩, oddCount X', ⟨X', hL, by omega, rfl⟩, ?_⟩
        simp only [oddCount_append] at ho
        simp [oddCount] at ho ⊢
        omega
  · rintro (⟨hle, X, hX, hB, ho⟩ | ⟨h3, o', ⟨X, hX, hB, ho⟩, rfl⟩)
    · refine ⟨X ++ [false], by simp [hX], ?_, ?_⟩
      · rw [constB_append_false, hX, hB]; omega
      · simp [oddCount] at ho ⊢
        omega
    · refine ⟨X ++ [true], by simp [hX], ?_, ?_⟩
      · rw [constB_append_true, hB]; omega
      · simp [oddCount] at ho ⊢
        omega

/-- A computable model of the recurrence. -/
def fib : ℕ → ℕ → Finset ℕ
  | 0, B => if B = 0 then {0} else ∅
  | L + 1, B =>
    (if 2 ^ L ≤ B then fib L (B - 2 ^ L) else ∅) ∪
      (if 3 ∣ B then (fib L (B / 3)).image (fun o' => o' + 1) else ∅)

theorem oddSupport_eq_fib (L B : ℕ) : oddSupport L B = ↑(fib L B) := by
  induction L generalizing B with
  | zero =>
    by_cases hB : B = 0
    · subst hB; simp [fib, oddSupport_zero_zero]
    · simp [fib, hB, oddSupport_zero_ne B hB]
  | succ L ih =>
    rw [oddSupport_succ]
    ext o
    simp only [Set.mem_union, Set.mem_ofPred_eq, fib, Finset.coe_union, Finset.mem_coe]
    rw [ih, ih]
    by_cases h1 : 2 ^ L ≤ B <;> by_cases h2 : 3 ∣ B <;> simp [h1, h2]

theorem not_ordConnected : ∃ L B, ¬ (oddSupport L B).OrdConnected := by
  refine ⟨14, 24573, fun h => ?_⟩
  have e : fib 14 24573 = {1, 2, 5, 6} := by decide +kernel
  rw [oddSupport_eq_fib, e] at h
  have := h.out (x := 2) (y := 5) (by simp) (by simp) (Set.mem_Icc.mpr ⟨by norm_num, by norm_num⟩ : (3 : ℕ) ∈ Set.Icc 2 5)
  simp at this

/-! ## Canonical normalization and the halving run -/

theorem run_replicate_true (k m : ℕ) :
    run (List.replicate k true) (2 ^ k * m) = some (3 ^ k * m) := by
  induction k generalizing m with
  | zero => simp [run]
  | succ k ih =>
    have e1 : 2 ^ (k + 1) * m = 2 * (2 ^ k * m) := by ring
    have e2 : 2 ^ k * (3 * m) = 3 * (2 ^ k * m) := by ring
    have h1 : (2 ^ (k + 1) * m) % 2 = 0 := by omega
    have h2 : 3 * (2 ^ (k + 1) * m) / 2 = 2 ^ k * (3 * m) := by omega
    rw [List.replicate_succ]
    simp only [run, step, h1, ite_true, Option.bind_some, h2]
    rw [ih (3 * m)]
    congr 1
    ring

theorem exists_rank (q : ℕ) (hq : 0 < q) (he : Even q) :
    ∃ q' k, IsRank q' ∧ q' ≤ q ∧ run (List.replicate k true) q' = some q := by
  induction q using Nat.strong_induction_on with
  | _ q ih =>
    by_cases h3 : 3 ∣ q
    · obtain ⟨t, ht⟩ := h3
      obtain ⟨c, hc⟩ := he
      have hq'0 : 0 < 2 * t := by omega
      have hq'e : Even (2 * t) := ⟨t, by omega⟩
      obtain ⟨q', k, hr, hle, hrun⟩ := ih (2 * t) (by omega) hq'0 hq'e
      refine ⟨q', k + 1, hr, by omega, ?_⟩
      rw [List.replicate_succ', run_append, hrun]
      have h1 : (2 * t) % 2 = 0 := by omega
      simp only [Option.bind_some, run, step, h1, ite_true]
      have : 3 * (2 * t) / 2 = q := by omega
      simp [this]
    · exact ⟨q, 0, ⟨hq, he, h3⟩, le_refl _, by simp [run]⟩

theorem source_of_run (z q d : ℕ) (X : List Bool) (hq : 0 < q) (he : Even q)
    (hX : evenCount X ≤ d) (h : run X q = some z) :
    ∃ q', q' ≤ q ∧ Source z q' d := by
  obtain ⟨q', k, hr, hle, hrun⟩ := exists_rank q hq he
  refine ⟨q', hle, hr, List.replicate k true ++ X, ?_, ?_⟩
  · rw [evenCount_append]
    simpa [evenCount, List.count_replicate] using hX
  · rw [run_append, hrun]
    simpa using h

theorem run_one (X : List Bool) (z : ℕ) (h : run X 1 = some z) : oddCount X = 0 := by
  induction X with
  | nil => simp [oddCount_nil]
  | cons x X ih =>
    cases x
    · simp [run, step] at h
      rw [oddCount_cons_false]
      exact ih h
    · simp [run, step] at h

theorem exists_halved (S : List Bool) (a z : ℕ) (h : run S a = some z)
    (hS : 1 ≤ oddCount S) (ha : 0 < a) (hodd : a % 2 = 1) :
    ∃ q X, 0 < q ∧ Even q ∧ q ≤ (a + 1) / 2 ∧ evenCount X ≤ evenCount S ∧
      run X q = some z := by
  induction S generalizing a with
  | nil => simp [oddCount_nil] at hS
  | cons x S ih =>
    cases x
    · simp only [run, step, hodd, ite_true, Option.bind_some] at h
      rw [oddCount_cons_false] at hS
      rw [evenCount_cons_false]
      by_cases h2 : ((a + 1) / 2) % 2 = 0
      · exact ⟨(a + 1) / 2, S, by omega, ⟨(a + 1) / 4, by omega⟩, le_refl _, by omega, h⟩
      · obtain ⟨q, X, hq0, hqe, hqle, hX, hrun⟩ := ih ((a + 1) / 2) h hS (by omega) (by omega)
        exact ⟨q, X, hq0, hqe, by omega, by omega, hrun⟩
    · simp [run, step, hodd] at h

/-! ## The backwards replay -/

theorem replay (w : ℕ) (hw : 0 < w) (h3 : ¬ 3 ∣ w) (V : List Bool) :
    ∀ (m y : ℕ), m < oddCount V → 2 ^ V.length * y = 3 ^ m * w + constB V →
      ∃ (V' S : List Bool) (a : ℕ), V = V' ++ S ∧ oddCount S = m ∧
        V'.getLast? = some true ∧ run S a = some y ∧
        2 ^ V'.length * a = w + constB V' ∧ ¬ 3 ∣ a := by
  induction V using List.reverseRecOn with
  | nil => intro m y hm; simp [oddCount_nil] at hm
  | append_singleton V0 x ih =>
    intro m y hm he
    rw [List.length_append, List.length_singleton, pow_succ] at he
    have hw3 : 0 < 3 ^ m * w := Nat.mul_pos (pow_pos (by norm_num) _) hw
    cases x
    · rw [constB_append_false] at he
      obtain ⟨y', rfl⟩ : ∃ y', y = y' + 1 := by
        refine ⟨y - 1, ?_⟩
        rcases Nat.eq_zero_or_pos y with h0 | h0
        · subst h0; rw [Nat.mul_zero] at he
          exact absurd he (Nat.ne_of_lt (lt_of_lt_of_le hw3 (Nat.le_add_right _ _)))
        · omega
      have hm0 : m < oddCount V0 := by
        rw [oddCount_append] at hm; simpa [oddCount] using hm
      obtain ⟨V', S, a, hV, hS, hlast, hrun, hcon, hna⟩ :=
        ih m (2 * y' + 1) hm0 (by linarith)
      refine ⟨V', S ++ [false], a, by simp [hV], by simpa [oddCount_append, oddCount] using hS,
        hlast, ?_, hcon, hna⟩
      rw [run_append, hrun]
      have h1 : (2 * y' + 1) % 2 = 1 := by omega
      simp only [Option.bind_some, run, step, h1, ite_true]
      have : (2 * y' + 1 + 1) / 2 = y' + 1 := by omega
      simp [this]
    · rw [constB_append_true] at he
      rw [oddCount_append] at hm
      have hm' : m < oddCount V0 + 1 := by simpa [oddCount] using hm
      rcases Nat.eq_zero_or_pos m with hm0 | hmpos
      · subst hm0
        refine ⟨V0 ++ [true], [], y, by simp, by simp [oddCount], by simp, by simp [run], ?_, ?_⟩
        · rw [List.length_append, List.length_singleton, pow_succ, constB_append_true]
          simpa using he
        · rintro ⟨t, rfl⟩
          apply h3
          have h4 : 3 ∣ 2 ^ V0.length * 2 * (3 * t) := ⟨2 ^ V0.length * 2 * t, by ring⟩
          rw [he] at h4
          simpa using (Nat.dvd_add_left (Dvd.intro _ rfl : 3 ∣ 3 * constB V0)).mp (by simpa using h4)
      · obtain ⟨m', rfl⟩ : ∃ m', m = m' + 1 := ⟨m - 1, by omega⟩
        have hy3 : 3 ∣ y := by
          have h4 : 3 ∣ 2 ^ V0.length * 2 * y := by
            rw [he]
            exact Dvd.dvd.add (Dvd.dvd.mul_right (dvd_pow_self 3 (by omega)) _)
              (Dvd.intro _ rfl)
          have hc : Nat.Coprime 3 (2 ^ V0.length * 2) :=
            Nat.Coprime.mul_right (Nat.Coprime.pow_right _ (by norm_num)) (by norm_num)
          exact hc.dvd_of_dvd_mul_left h4
        obtain ⟨t, rfl⟩ := hy3
        have hm0 : m' < oddCount V0 := by omega
        have he' : 2 ^ V0.length * (2 * t) = 3 ^ m' * w + constB V0 := by
          have : 3 * (2 ^ V0.length * (2 * t)) = 3 * (3 ^ m' * w + constB V0) := by
            calc 3 * (2 ^ V0.length * (2 * t)) = 2 ^ V0.length * 2 * (3 * t) := by ring
              _ = 3 ^ (m' + 1) * w + 3 * constB V0 := he
              _ = 3 * (3 ^ m' * w + constB V0) := by ring
          exact Nat.eq_of_mul_eq_mul_left (by norm_num) this
        obtain ⟨V', S, a, hV, hS, hlast, hrun, hcon, hna⟩ := ih m' (2 * t) hm0 he'
        refine ⟨V', S ++ [true], a, by simp [hV], by simpa [oddCount_append, oddCount] using hS,
          hlast, ?_, hcon, hna⟩
        rw [run_append, hrun]
        have h1 : (2 * t) % 2 = 0 := by omega
        simp only [Option.bind_some, run, step, h1, ite_true]
        have : 3 * (2 * t) / 2 = 3 * t := by omega
        simp [this]

/-! ## The claim -/

theorem run_of_affine (V : List Bool) (a z : ℕ)
    (h : 2 ^ V.length * z = 3 ^ oddCount V * a + constB V) : run V a = some z := by
  obtain ⟨z', hz'⟩ := run_of_dvd V a ⟨z, h.symm⟩
  have := run_affine V a z' hz'
  have hz : z' = z := by
    apply Nat.eq_of_mul_eq_mul_left (pow_pos (by norm_num : 0 < 2) V.length)
    rw [this, h]
  rw [hz'] at *
  rw [hz]

theorem not_three_dvd_of_coprime {w : ℕ} (h : Nat.Coprime w 6) : ¬ 3 ∣ w := by
  intro h3
  have hc : Nat.gcd w 3 = 1 := Nat.Coprime.coprime_dvd_right (show 3 ∣ 6 by norm_num) h
  rw [Nat.gcd_eq_right h3] at hc
  omega

theorem odd_of_coprime {w : ℕ} (h : Nat.Coprime w 6) : w % 2 = 1 := by
  by_contra h2
  have h2' : 2 ∣ w := by omega
  have hc : Nat.gcd w 2 = 1 := Nat.Coprime.coprime_dvd_right (show 2 ∣ 6 by norm_num) h
  rw [Nat.gcd_eq_right h2'] at hc
  omega

theorem isRank_mk {q : ℕ} (h0 : 0 < q) (he : Even q) (h3 : ¬ 3 ∣ q) : IsRank q :=
  ⟨h0, he, h3⟩

theorem claim : statement := by
  refine ⟨run_affine, ⟨oddSupport_zero_zero, oddSupport_zero_ne⟩, oddSupport_succ,
    not_ordConnected, ?_⟩
  intro i w δ W V z hi hw hcop hδ hlen hB hodd hrun
  have hz := run_affine W _ z hrun
  have hw3 : ¬ 3 ∣ w := not_three_dvd_of_coprime hcop
  have hev : evenCount V = evenCount W - δ := by
    have h1 := oddCount_add_evenCount V
    have h2 := oddCount_add_evenCount W
    omega
  have h2i : 2 ≤ 2 ^ i := by
    calc 2 = 2 ^ 1 := by norm_num
      _ ≤ 2 ^ i := Nat.pow_le_pow_right (by norm_num) hi
  refine ⟨?_, ?_, ?_⟩
  · -- delta < i: the co-orbit source R / 2^delta
    intro hδi
    have hQ : 2 ^ i * w / 2 ^ δ = 2 ^ (i - δ) * w := by
      have : 2 ^ i * w = 2 ^ δ * (2 ^ (i - δ) * w) := by
        rw [← mul_assoc, ← pow_add]; congr 2; omega
      rw [this, Nat.mul_div_cancel_left _ (pow_pos (by norm_num) _)]
    rw [hQ]
    have hVrun : run V (3 ^ (i - δ) * w) = some z := by
      apply run_of_affine
      rw [hlen, hB, hodd]
      rw [hlen, hB] at *
      have e3 : 3 ^ i = 3 ^ δ * 3 ^ (i - δ) := by rw [← pow_add]; congr 1; omega
      rw [pow_add, hz, e3]
      ring
    have hrank : IsRank (2 ^ (i - δ) * w) := by
      refine isRank_mk (Nat.mul_pos (pow_pos (by norm_num) _) hw)
        (Even.mul_right (Nat.even_pow.mpr ⟨even_two, by omega⟩) _) ?_
      intro h3
      rcases (Nat.Prime.dvd_mul Nat.prime_three).mp h3 with h | h
      · have := Nat.Prime.dvd_of_dvd_pow Nat.prime_three h
        omega
      · exact hw3 h
    refine ⟨Nat.mul_lt_mul_of_pos_right (Nat.pow_lt_pow_right (by norm_num) (by omega)) hw,
      hrank, List.replicate (i - δ) true ++ V, ?_, ?_⟩
    · rw [evenCount_append, hev]
      simp [evenCount, List.count_replicate]
    · rw [run_append, show 2 ^ (i - δ) * w = 2 ^ (i - δ) * w from rfl,
        run_replicate_true]
      simpa using hVrun
  · -- delta = i: odd-part normalization of the even head w - 1
    intro hδi
    have hodd' : oddCount V = oddCount W + i := by omega
    have hVrun : run V w = some z := by
      apply run_of_affine
      rw [hlen, hB, hodd', pow_add, hz]
      ring
    have hw1 : 1 < w := by
      by_contra hle
      have hw1 : w = 1 := by omega
      rw [hw1] at hVrun
      have := run_one V z hVrun
      omega
    obtain ⟨q, X, hq0, hqe, hqle, hX, hXrun⟩ :=
      exists_halved V w z hVrun (by omega) hw (odd_of_coprime hcop)
    obtain ⟨q', hq'le, hsrc⟩ := source_of_run z q _ X hq0 hqe (hX.trans hev.le) hXrun
    refine ⟨hw1, q', by omega, ?_, hsrc⟩
    have : 2 * w ≤ 2 ^ i * w := Nat.mul_le_mul_right w h2i
    omega
  · -- delta > i: the backwards replay
    intro hδi
    have hdiv : 2 ^ V.length * z = 3 ^ (i + oddCount W) * w + constB V := by
      rw [hlen, hB, pow_add, hz]
      ring
    obtain ⟨V', S, a, hV, hS, hlast, hrunS, hcon, hna⟩ :=
      replay w hw hw3 V (i + oddCount W) z (by omega) hdiv
    have ha0 : 0 < a := by
      rcases Nat.eq_zero_or_pos a with h0 | h0
      · rw [h0, Nat.mul_zero] at hcon
        omega
      · exact h0
    have ha1 : a ≠ 1 := by
      intro h1
      rw [h1] at hrunS
      have := run_one S z hrunS
      omega
    refine ⟨V', S, a, hV, hS, hlast, hrunS, hcon, ha0, hna, ?_⟩
    intro hlt
    rw [Nat.sub_mul, one_mul] at hlt
    have hK : 2 ^ (i + V'.length) * w = 2 ^ V'.length * (2 ^ i * w) := by
      rw [pow_add]; ring
    have hwle : w ≤ 2 ^ (i + V'.length) * w :=
      Nat.le_mul_of_pos_left w (pow_pos (by norm_num) _)
    have haR : a < 2 ^ i * w := by
      apply lt_of_mul_lt_mul_left (a := 2 ^ V'.length)
      · rw [hcon, ← hK]
        omega
      · exact Nat.zero_le _
    by_cases hae : a % 2 = 0
    · refine ⟨a, haR, isRank_mk ha0 ⟨a / 2, by omega⟩ hna, S, le_refl _, hrunS⟩
    · obtain ⟨q, X, hq0, hqe, hqle, hX, hXrun⟩ :=
        exists_halved S a z hrunS (by omega) ha0 (by omega)
      obtain ⟨q', hq'le, hsrc⟩ := source_of_run z q _ X hq0 hqe hX hXrun
      exact ⟨q', by omega, hsrc⟩

end Collatz.L5281
