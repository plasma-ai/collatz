/-
Collatz/ModelsComputation/L5281_ConstantFiberRescheduling/Proof.lean -- proof
of claim L5281.

Wiki claim: wiki/theory/models_computation/source_elimination/L5281_constant_fiber_rescheduling
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Affine form of a run: a word's run satisfies an affine equation, and the
  equation is equivalent to a legal run (`aux_affine`, `run_append`,
  `step_equation`, `halve_affine`, `run_equation`).
* The three cases: for `delta < i`, prepending `i - delta` odd steps gives
  the source; for `delta = i` the run starts at odd `w`, and after its
  first even-letter step normalization gives a rank between `2` and
  `(w+1)/2`, ruling out `w = 1`; for `delta > i`, splitting before the
  first illegal inverse and cancelling coprime powers of two and three
  gives the exact cut and its payment bound (`source_of_even`,
  `source_of_run`, `rank_two_pow`, `split_odds`, `cut_equation`,
  `cut_lt`).
* Supports: splitting words by their final letter gives the support
  recurrence, and at length 14 and constant 24573 the support contains 2
  and 5 but not 3 (`support_zero`, `support_succ`, `supportList`,
  `mem_supportList`, `support_gap`).
-/
import Collatz.ModelsComputation.L5281_ConstantFiberRescheduling.Statement

namespace Collatz.L5281

open Collatz.L5281
open Collatz.L5272 (IsRank)

private theorem counts_length (X : List Bool) :
    oddCount X + evenCount X = X.length := by
  induction X with
  | nil => rfl
  | cons x X ih =>
    change X.count true + X.count false = X.length at ih
    cases x <;> simp [oddCount, evenCount] <;> omega

private theorem aux_affine (X : List Bool) (j b : ℕ) :
    constAux X j b = 3 ^ oddCount X * b + 2 ^ j * constB X := by
  induction X generalizing j b with
  | nil => simp [constAux, constB, oddCount]
  | cons x X ih =>
    cases x with
    | false =>
      have hc : constB (false :: X) = 3 ^ oddCount X + 2 * constB X := by
        change constAux X 1 1 = _
        rw [ih]
        simp
      rw [constAux, ih, hc]
      simp [oddCount, pow_succ]
      ring
    | true =>
      have hc : constB (true :: X) = 2 * constB X := by
        change constAux X 1 0 = _
        rw [ih]
        simp
      rw [constAux, ih, hc]
      simp [oddCount, pow_succ]
      ring

private theorem aux_append (X Y : List Bool) (j b : ℕ) :
    constAux (X ++ Y) j b = constAux Y (j + X.length) (constAux X j b) := by
  induction X generalizing j b with
  | nil => simp [constAux]
  | cons x X ih =>
    cases x <;> simp [constAux, ih, Nat.add_left_comm, Nat.add_comm]

private theorem const_append (X Y : List Bool) :
    constB (X ++ Y) = 3 ^ oddCount Y * constB X + 2 ^ X.length * constB Y := by
  calc
    constB (X ++ Y) = constAux Y X.length (constB X) := by simp [constB, aux_append]
    _ = _ := aux_affine Y X.length (constB X)

private theorem const_snoc_false (X : List Bool) :
    constB (X ++ [false]) = constB X + 2 ^ X.length := by
  rw [const_append]
  change 3 ^ 0 * _ + _ * 1 = _
  simp

private theorem const_snoc_true (X : List Bool) :
    constB (X ++ [true]) = 3 * constB X := by
  rw [const_append]
  change 3 ^ 1 * _ + _ * 0 = _
  simp

private theorem run_append (X Y : List Bool) (a : ℕ) :
    run (X ++ Y) a = (run X a).bind (run Y) := by
  induction X generalizing a with
  | nil => rfl
  | cons x X ih =>
    simp only [List.cons_append, run, Option.bind_assoc]
    cases step x a with
    | none => rfl
    | some u => exact ih u

private theorem step_equation (x : Bool) (a y : ℕ) :
    step x a = some y ↔ 2 * y = (if x then 3 * a else a + 1) := by
  cases x <;> simp only [step, Bool.false_eq_true, ite_false, ite_true]
    <;> split <;> simp_all <;> omega

private theorem halve_affine (k u t b : ℕ) :
    (∃ y, 2 * y = u ∧ t = 3 ^ k * y + b) ↔
      2 * t = 3 ^ k * u + 2 * b := by
  constructor
  · rintro ⟨y, rfl, rfl⟩
    ring
  · intro h
    have hd : 2 ∣ 3 ^ k * u := by omega
    have hc : Nat.Coprime 2 (3 ^ k) := (show Nat.Coprime 2 3 by decide).pow_right k
    obtain ⟨y, hy⟩ := hc.dvd_of_dvd_mul_left hd
    refine ⟨y, hy.symm, ?_⟩
    rw [hy] at h
    nlinarith only [h]

private theorem run_equation (X : List Bool) (a z : ℕ) :
    run X a = some z ↔ 2 ^ X.length * z = 3 ^ oddCount X * a + constB X := by
  induction X generalizing a with
  | nil => simp [run, oddCount, constB, constAux, eq_comm]
  | cons x X ih =>
    simp only [run, Option.bind_eq_some_iff, step_equation, ih]
    rw [halve_affine]
    cases x with
    | false =>
      have hc : constB (false :: X) = 3 ^ oddCount X + 2 * constB X := by
        change constAux X 1 1 = _
        simp [aux_affine]
      simp [hc, oddCount, pow_succ]
      constructor <;> intro h <;> nlinarith only [h]
    | true =>
      have hc : constB (true :: X) = 2 * constB X := by
        change constAux X 1 0 = _
        simp [aux_affine]
      simp [hc, oddCount, pow_succ]
      constructor <;> intro h <;> nlinarith only [h]

private theorem support_zero (B o : ℕ) :
    o ∈ oddSupport 0 B ↔ B = 0 ∧ o = 0 := by
  change (∃ X : List Bool, X.length = 0 ∧ constB X = B ∧ oddCount X = o) ↔ _
  simp [constB, constAux, oddCount, eq_comm]

private theorem unsnoc (X : List Bool) (h : X ≠ []) :
    ∃ P x, X = P ++ [x] := by
  induction X using List.reverseRecOn with
  | nil => contradiction
  | append_singleton P x _ => exact ⟨P, x, rfl⟩

private theorem support_succ (L B : ℕ) : oddSupport (L + 1) B =
    {o | 2 ^ L ≤ B ∧ o ∈ oddSupport L (B - 2 ^ L)} ∪
    {o | 3 ∣ B ∧ o ∈ (fun o' => o' + 1) '' oddSupport L (B / 3)} := by
  ext o
  constructor
  · rintro ⟨X, hlen, hb, ho⟩
    obtain ⟨P, x, rfl⟩ := unsnoc X (by rintro rfl; simp at hlen)
    have hl : P.length = L := by simpa using hlen
    cases x with
    | false =>
      rw [const_snoc_false, hl] at hb
      exact Or.inl ⟨by omega, P, hl, by omega, by simpa [oddCount] using ho⟩
    | true =>
      rw [const_snoc_true] at hb
      refine Or.inr ⟨⟨constB P, hb.symm⟩, oddCount P, ⟨P, hl, by omega, rfl⟩, ?_⟩
      simpa [oddCount] using ho
  · rintro (⟨hle, P, hl, hb, ho⟩ | ⟨hd, k, ⟨P, hl, hb, ho⟩, rfl⟩)
    · refine ⟨P ++ [false], by simp [hl], ?_, by simpa [oddCount] using ho⟩
      rw [const_snoc_false, hl, hb, Nat.sub_add_cancel hle]
    · refine ⟨P ++ [true], by simp [hl], ?_, ?_⟩
      · rw [const_snoc_true, hb]
        omega
      · simp_all [oddCount]

/-- Evaluate the two predecessor constants, keeping their odd counts. -/
private def supportList : ℕ → ℕ → List ℕ
  | 0, B => if B = 0 then [0] else []
  | L + 1, B =>
    (if 2 ^ L ≤ B then supportList L (B - 2 ^ L) else []) ++
    (if 3 ∣ B then (supportList L (B / 3)).map (· + 1) else [])

private theorem mem_supportList (L B o : ℕ) :
    o ∈ oddSupport L B ↔ o ∈ supportList L B := by
  induction L generalizing B o with
  | zero =>
    rw [support_zero]
    by_cases h : B = 0 <;> simp [supportList, h]
  | succ L ih =>
    rw [support_succ]
    by_cases he : 2 ^ L ≤ B <;> by_cases ht : 3 ∣ B <;>
      simp [Set.mem_union, Set.mem_image, supportList, he, ht, ih]

private theorem support_gap : ∃ L B, ¬ (oddSupport L B).OrdConnected := by
  refine ⟨14, 24573, ?_⟩
  intro h
  have h₂ : 2 ∈ oddSupport 14 24573 := (mem_supportList ..).2 (by decide)
  have h₅ : 5 ∈ oddSupport 14 24573 := (mem_supportList ..).2 (by decide)
  have h₃ : 3 ∉ supportList 14 24573 := by decide
  exact h₃ ((mem_supportList ..).1 (h.out h₂ h₅ (show 3 ∈ Set.Icc 2 5 by decide)))

/-- Reversing an O at a multiple of three replaces a factor of three by two.
At an even positive input this decreases the input and preserves evenness. -/
private theorem source_of_even (a z : ℕ) (X : List Bool) (ha : 0 < a)
    (he : Even a) (hr : run X a = some z) :
    ∃ q, q ≤ a ∧ Source z q (evenCount X) := by
  induction a using Nat.strongRecOn generalizing X with
  | ind a ih =>
    by_cases hd : 3 ∣ a
    · obtain ⟨b, rfl⟩ := hd
      have hs : step true (2 * b) = some (3 * b) :=
        (step_equation ..).2 (by simp; ring)
      have hr' : run (true :: X) (2 * b) = some z := by simp [run, hs, hr]
      obtain ⟨q, hq, hsource⟩ :=
        ih (2 * b) (by omega) (true :: X) (by omega) ⟨b, by omega⟩ hr'
      exact ⟨q, by omega, by simpa [evenCount] using hsource⟩
    · exact ⟨a, le_rfl, ⟨ha, he, hd⟩, X, le_rfl, hr⟩

/-- Follow initial E steps until an O is possible, then normalize its input. -/
private theorem source_of_run (X : List Bool) (a z : ℕ) (ha : 0 < a)
    (ho : 0 < oddCount X) (hr : run X a = some z) :
    ∃ q, q ≤ a ∧ (a % 2 = 1 → q ≤ (a + 1) / 2) ∧ Source z q (evenCount X) := by
  induction X generalizing a with
  | nil => simp [oddCount] at ho
  | cons x X ih =>
    cases x with
    | false =>
      obtain ⟨b, hs, htail⟩ := Option.bind_eq_some_iff.mp hr
      have hb : 2 * b = a + 1 := (step_equation false a b).mp hs
      obtain ⟨q, hq, _, hRank, Y, hc, hy⟩ :=
        ih b (by omega) (by simpa [oddCount] using ho) htail
      refine ⟨q, by omega, by omega, hRank, Y, ?_, hy⟩
      change Y.count false ≤ X.count false at hc
      simp [evenCount]
      omega
    | true =>
      obtain ⟨b, hs, _⟩ := Option.bind_eq_some_iff.mp hr
      have hb : 2 * b = 3 * a := (step_equation true a b).mp hs
      have he : Even a := ⟨a / 2, by omega⟩
      obtain ⟨q, hq, hsource⟩ := source_of_even a z (true :: X) ha he hr
      exact ⟨q, hq, by omega, hsource⟩

private theorem const_replicate_true (k : ℕ) : constB (List.replicate k true) = 0 := by
  induction k with
  | zero => rfl
  | succ k ih => rw [List.replicate_succ', const_snoc_true, ih, Nat.mul_zero]

private theorem run_replicate_true (k w : ℕ) :
    run (List.replicate k true) (2 ^ k * w) = some (3 ^ k * w) := by
  apply (run_equation ..).2
  simp [oddCount, const_replicate_true]
  ring

private theorem rank_two_pow (k w : ℕ) (hk : 0 < k) (hw : 0 < w) (h3 : ¬ 3 ∣ w) :
    IsRank (2 ^ k * w) := by
  refine ⟨by positivity, ?_, ?_⟩
  · cases k with
    | zero => omega
    | succ k =>
      refine ⟨2 ^ k * w, ?_⟩
      rw [pow_succ]
      ring
  · have hc := (show Nat.Coprime 3 2 by decide).pow_right k
    exact fun hd => h3 (hc.dvd_of_dvd_mul_left hd)

/-- Choose the O just before the suffix containing the last s occurrences of O. -/
private theorem split_odds (V : List Bool) (s : ℕ) (h : s < oddCount V) :
    ∃ P S : List Bool, V = (P ++ [true]) ++ S ∧ oddCount S = s := by
  induction V with
  | nil => simp [oddCount] at h
  | cons x V ih =>
    by_cases ht : s < oddCount V
    · obtain ⟨P, S, hP, hS⟩ := ih ht
      exact ⟨x :: P, S, congrArg (List.cons x) hP, hS⟩
    · cases x with
      | false => exact (ht (by simpa [oddCount] using h)).elim
      | true =>
        have : s < oddCount V + 1 := by simpa [oddCount] using h
        exact ⟨[], V, rfl, by omega⟩

/-- Cancel the power of two belonging to the prefix to recover the input of the
suffix. Coprimality makes this division exact even after the reserve is spent. -/
private theorem cut_equation (P S : List Bool) (w z : ℕ)
    (h : 2 ^ (P ++ S).length * z = 3 ^ oddCount S * w + constB (P ++ S)) :
    ∃ a, 2 ^ P.length * a = w + constB P ∧ run S a = some z := by
  have h' : 2 ^ P.length * (2 ^ S.length * z) =
      3 ^ oddCount S * (w + constB P) + 2 ^ P.length * constB S := by
    rw [List.length_append, pow_add, const_append] at h
    nlinarith only [h]
  have hd : 2 ^ P.length ∣ 3 ^ oddCount S * (w + constB P) := by
    apply (Nat.dvd_add_left (show 2 ^ P.length ∣ 2 ^ P.length * constB S from ⟨_, rfl⟩)).mp
    rw [← h']
    exact ⟨_, rfl⟩
  have hc := ((show Nat.Coprime 2 3 by decide).pow_left P.length).pow_right (oddCount S)
  obtain ⟨a, ha⟩ := hc.dvd_of_dvd_mul_left hd
  refine ⟨a, ha.symm, (run_equation ..).2 ?_⟩
  apply Nat.mul_left_cancel (n := 2 ^ P.length) (by positivity)
  rw [h', ha]
  ring

private theorem cut_lt (r i w b a : ℕ) (ha : 2 ^ r * a = w + b)
    (hb : b < (2 ^ (i + r) - 1) * w) : a < 2 ^ i * w := by
  apply Nat.lt_of_mul_lt_mul_left (a := 2 ^ r)
  rw [ha]
  calc
    w + b < w + (2 ^ (i + r) - 1) * w := Nat.add_lt_add_left hb w
    _ = (1 + (2 ^ (i + r) - 1)) * w := by ring
    _ = 2 ^ r * (2 ^ i * w) := by
      have hpos : 0 < 2 ^ (i + r) := by positivity
      rw [show 1 + (2 ^ (i + r) - 1) = 2 ^ (i + r) by omega, pow_add]
      ring

open Collatz.L5281

/-- Claim L5281. -/
theorem claim : statement := by
  refine ⟨fun X a z => (run_equation X a z).mp, ⟨?_, ?_⟩, support_succ, support_gap, ?_⟩
  · ext o
    rw [support_zero]
    simp
  · intro B hB
    ext o
    rw [support_zero]
    simp [hB]
  intro i w δ W V z hi hw hcop hδ hlen hconst hodd hrun
  have hnum : 2 ^ V.length * z = 3 ^ (i + oddCount W) * w + constB V := by
    rw [hlen, hconst, (run_equation ..).mp hrun, pow_add]
    ring
  have hcost : evenCount V = evenCount W - δ := by
    have := counts_length V
    have := counts_length W
    omega
  have hthree : ¬ 3 ∣ w :=
    Nat.prime_three.coprime_iff_not_dvd.mp (hcop.symm.of_dvd_left (by decide : 3 ∣ 6))
  have hwodd : w % 2 = 1 :=
    Nat.odd_iff.mp (Nat.coprime_two_left.mp (hcop.symm.of_dvd_left (by decide : 2 ∣ 6)))
  refine ⟨?_, ?_, ?_⟩
  · intro hlt
    let k := i - δ
    have hk : 0 < k := by dsimp [k]; omega
    have hsum : δ + k = i := by dsimp [k]; omega
    have hq : 2 ^ i * w / 2 ^ δ = 2 ^ k * w := by
      calc
        2 ^ i * w / 2 ^ δ = 2 ^ (δ + k) * w / 2 ^ δ := by rw [hsum]
        _ = 2 ^ k * w := by rw [pow_add, Nat.mul_assoc, Nat.mul_div_cancel_left _ (by positivity)]
    refine ⟨Nat.div_lt_self (by positivity) (Nat.one_lt_pow (by omega) (by decide)), ?_⟩
    rw [hq, ← hcost]
    refine ⟨rank_two_pow k w hk hw hthree, List.replicate k true ++ V, ?_, ?_⟩
    · simp [evenCount, List.count_replicate]
    · rw [run_append, run_replicate_true]
      apply (run_equation V (3 ^ k * w) z).2
      have hexp : i + oddCount W = oddCount V + k := by omega
      rw [hnum, hexp, pow_add]
      ring
  · intro heq
    have hv : run V w = some z := by
      apply (run_equation ..).2
      have hexp : i + oddCount W = oddCount V := by omega
      rw [hnum, hexp]
    obtain ⟨q, hqw, hhalf, hs⟩ := source_of_run V w z hw (by omega) hv
    have hmin : 2 ≤ q := by
      rcases hs.1 with ⟨hp, ⟨b, hb⟩, _⟩
      omega
    have hsmall : w < 2 ^ i * w := by
      have hp : 1 < 2 ^ i := Nat.one_lt_pow (by omega) (by decide)
      simpa using Nat.mul_lt_mul_of_pos_right hp hw
    exact ⟨by omega, q, hhalf hwodd, lt_of_le_of_lt hqw hsmall, hcost ▸ hs⟩
  · intro hgt
    obtain ⟨T, S, hsplit, hS⟩ := split_odds V (i + oddCount W) (by omega)
    let P := T ++ [true]
    have hcat : V = P ++ S := hsplit
    obtain ⟨a, ha, hs⟩ := cut_equation P S w z (by rw [← hcat, hnum, hS])
    have hpos : 0 < a := by
      by_contra! h
      have hz : a = 0 := by omega
      rw [hz, Nat.mul_zero] at ha
      omega
    refine ⟨P, S, a, hcat, hS, List.getLast?_concat, hs, ha, hpos, ?_, ?_⟩
    · intro hd
      have hP : 3 ∣ constB P := by
        dsimp [P]
        rw [const_snoc_true]
        exact ⟨_, rfl⟩
      apply hthree
      apply (Nat.dvd_add_left hP).mp
      rw [← ha]
      exact dvd_mul_of_dvd_right hd _
    · intro hb
      obtain ⟨q, hq, _, hsource⟩ := source_of_run S a z hpos (by omega) hs
      exact ⟨q, lt_of_le_of_lt hq (cut_lt P.length i w (constB P) a ha hb), hsource⟩

end Collatz.L5281
