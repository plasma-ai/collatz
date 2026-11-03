/-
Collatz/SpinePotential/L606_HalvingRealizerCorrectness/Proof.lean -- proof
of claim L606.

Wiki claim: wiki/theory/spine_potential/L606_halving_realizer_correctness
(see Statement.lean for the statement transcription; the card's
derivation/derivation.md page carries the prose proof this module
renders).

Proof route:

* A1: the canonical recursion unfolds (`canon_of_ne_zero`), has value
  `N` (`wordVal_canon`, so `canon` is injective), and a nonzero
  canonical word ends in the digit 2 (`canon_eq_append_two`).
* A2: the one-step invariant `N' = 2N + c` propagates
  (`doublingInvariant_holds`), the carry update stays in `{0,1,2}`
  (`dblCarry_lt`), and digit 2 reaches carries 1 and 2
  (`carryClosure_holds`).
* A3: the doubling run on `⟨N⟩` from carry `c` writes `⟨2N + c⟩` up to
  the terminal suffix `⟨c_m⟩` (`dblRun_canon`), with `c_m ≥ 1` for
  `N > 0` (`one_le_dblRun_canon`); hence `c_m ∈ {1,2}` and the length
  offset `len ⟨c_m⟩` (`terminalOffset_holds`).
* B1: the congruence `2b - c ≡ a (mod 3)` and the nine inverse edges
  are checked over the table (`inversion_holds`); the doubling run read
  backwards is a raw main path (`path_dblRun`), the terminal gadget
  consumes `⟨c⟩` (`path_terminal`), and their concatenation accepts
  `(⟨2n⟩, ⟨n⟩)` (`rel_canon`).
* B2: along every path to accept, `[in] = 2[out] + weight` with the
  carry as weight (`wordVal_path`, using `path_from` for the accept and
  auxiliary states), so every accepting split has `[in] = 2[out]`
  (`splitTelescope_holds`).
* B3-B4: on canonical tapes the telescope forces the input value to be
  twice the output value, which gives the graph (`graphExact_holds`,
  odd inputs excluded) and uniqueness of the output in `L_{3/2}`
  (`splitUnique_holds`).
* C2: the deterministic inverse main run undoes the doubling run
  (`halfRun_dblRun`) and turns the terminal suffix into zeros
  (`halfRun_terminal`), so its full output on `⟨2n⟩` is `⟨n⟩ 0^d`
  with `d = len ⟨c_m⟩` (`halfRun_canon_double`).
* C3: the 9-state withholding machine (S) keeps the invariant that it
  has emitted the raw output minus its last `min(t, 2)` letters, `t`
  the trailing zeros (`strict_invariant`, by right induction); with
  `d ≤ 2` and `⟨n⟩` ending in 2 it realizes `⟨2n⟩ ↦ ⟨n⟩`
  (`strictMachine_realizes`), its lag is at most 2 on every prefix
  (`strictMachine_lag_le`), and relabelling `Fin 3 × Fin 3` as `Fin 9`
  keeps both (`strictSequential_holds`).
* C4: every sequential realization has lag 2 at the end of
  `⟨8⟩ = (1,1,0,1,2) ↦ ⟨4⟩ = (2,1,2)` (`lag_canon_eight`), which
  gives attainment and optimality (`delayOptimal_holds`).
-/
import Collatz.SpinePotential.L606_HalvingRealizerCorrectness.Statement
import Mathlib.Data.List.Induction
import Mathlib.Logic.Equiv.Fin.Basic
import Mathlib.Tactic.Linarith

namespace Collatz.L606

/-! A1. The canonical digit recursion -/

theorem canon_zero : canon 0 = [] := by
  rw [canon]; simp

theorem canon_of_ne_zero {N : ℕ} (h : N ≠ 0) :
    canon N = canonDigit N :: canon (canonRem N) := by
  rw [canon]; simp [h]

theorem canonRem_lt {N : ℕ} (h : N ≠ 0) : canonRem N < N := by
  unfold canonRem; omega

theorem canon_one : canon 1 = [2] := by
  rw [canon_of_ne_zero (by norm_num)]
  have : canonRem 1 = 0 := by decide
  rw [this, canon_zero]; rfl

theorem canon_two : canon 2 = [1, 2] := by
  rw [canon_of_ne_zero (by norm_num)]
  have : canonRem 2 = 1 := by decide
  rw [this, canon_one]; rfl

theorem canon_four : canon 4 = [2, 1, 2] := by
  rw [canon_of_ne_zero (by norm_num)]
  have : canonRem 4 = 2 := by decide
  rw [this, canon_two]; rfl

theorem canon_eight : canon 8 = [1, 1, 0, 1, 2] := by
  rw [canon_of_ne_zero (by norm_num)]
  have h5 : canonRem 8 = 5 := by decide
  rw [h5, canon_of_ne_zero (by norm_num)]
  have h3 : canonRem 5 = 3 := by decide
  rw [h3, canon_of_ne_zero (by norm_num)]
  have h2 : canonRem 3 = 2 := by decide
  rw [h2, canon_two]; rfl

/-- (1)-(2): the canonical word of `N` has value `N`. -/
theorem wordVal_canon (N : ℕ) : wordVal (canon N) = N := by
  induction N using Nat.strong_induction_on with
  | _ N ih =>
    rcases Nat.eq_zero_or_pos N with rfl | hN
    · simp [canon_zero, wordVal]
    · rw [canon_of_ne_zero hN.ne', wordVal, ih _ (canonRem_lt hN.ne')]
      have h : 3 * canonRem N + 2 * N % 3 = 2 * N := by unfold canonRem; omega
      have h' : (3 : ℚ) * (canonRem N : ℚ) + ((2 * N % 3 : ℕ) : ℚ) = 2 * (N : ℚ) := by
        exact_mod_cast h
      simp only [canonDigit]
      linarith

theorem canon_injective : Function.Injective canon := by
  intro a b h
  have := congrArg wordVal h
  rw [wordVal_canon, wordVal_canon] at this
  exact_mod_cast this

/-- A nonzero canonical word ends in the digit 2 (so it is trimmed). -/
theorem canon_eq_append_two {N : ℕ} (hN : 0 < N) : ∃ w : List Digit, canon N = w ++ [2] := by
  induction N using Nat.strong_induction_on with
  | _ N ih =>
    rw [canon_of_ne_zero hN.ne']
    rcases Nat.eq_zero_or_pos (canonRem N) with h0 | hpos
    · have hN1 : N = 1 := by unfold canonRem at h0; omega
      subst hN1
      exact ⟨[], by rw [h0, canon_zero]; rfl⟩
    · obtain ⟨w, hw⟩ := ih _ (canonRem_lt hN.ne') hpos
      exact ⟨canonDigit N :: w, by rw [hw]; rfl⟩

/-! A2. One-step carry invariant and closure -/

theorem doublingInvariant_holds : doublingInvariant := by
  intro N c hc
  refine ⟨Fin.ext ?_, ?_⟩
  · simp only [dblDigit, canonDigit]; omega
  · simp only [canonRem, dblCarry, dblDigit, canonDigit]; omega

theorem dblCarry_lt {c : ℕ} (a : Digit) (hc : c < 3) : dblCarry c a < 3 := by
  have := a.isLt
  simp only [dblCarry, dblDigit]; omega

theorem carryClosure_holds : carryClosure := by
  refine ⟨fun c a hc => dblCarry_lt a hc, fun c => ⟨fun h => ?_, fun h => ?_⟩⟩
  · induction h with
    | zero => norm_num
    | step a _ ih => exact dblCarry_lt a ih
  · have h1 : CarryReach 1 := by
      have := CarryReach.step (2 : Digit) CarryReach.zero
      exact this
    have h2 : CarryReach 2 := by
      have := CarryReach.step (2 : Digit) h1
      exact this
    obtain rfl | rfl | rfl : c = 0 ∨ c = 1 ∨ c = 2 := by omega
    · exact CarryReach.zero
    · exact h1
    · exact h2

/-! B1. Transition-level inversion -/

theorem inversion_holds : inversion := by
  intro c a
  refine ⟨?_, ?_⟩
  · have hc := c.isLt; have ha := a.isLt
    simp only [dblDigit, Int.ModEq]
    omega
  · revert c a; decide

/-! A3. Doubling on every canonical word -/

theorem dblRun_cons (c : ℕ) (a : Digit) (w : List Digit) :
    dblRun c (a :: w) = (dblDigit c a :: (dblRun (dblCarry c a) w).1,
      (dblRun (dblCarry c a) w).2) := rfl

theorem length_dblRun (c : ℕ) (w : List Digit) : (dblRun c w).1.length = w.length := by
  induction w generalizing c with
  | nil => rfl
  | cons a w ih => simp [dblRun_cons, ih]

theorem dblRun_canon (N c : ℕ) (hc : c < 3) :
    (dblRun c (canon N)).1 ++ canon (dblRun c (canon N)).2 = canon (2 * N + c) ∧
      (dblRun c (canon N)).2 < 3 := by
  induction N using Nat.strong_induction_on generalizing c with
  | _ N ih =>
    rcases Nat.eq_zero_or_pos N with rfl | hN
    · simp [canon_zero, dblRun, hc]
    · obtain ⟨hd, hr⟩ := doublingInvariant_holds N c hc
      obtain ⟨ih1, ih2⟩ := ih _ (canonRem_lt hN.ne') (dblCarry c (canonDigit N))
        (dblCarry_lt _ hc)
      rw [canon_of_ne_zero hN.ne', dblRun_cons]
      refine ⟨?_, ih2⟩
      rw [canon_of_ne_zero (show 2 * N + c ≠ 0 by omega), hr, hd]
      simp [ih1]

theorem one_le_dblRun_canon (N c : ℕ) (hN : 0 < N) (hc : c < 3) :
    1 ≤ (dblRun c (canon N)).2 := by
  induction N using Nat.strong_induction_on generalizing c with
  | _ N ih =>
    rw [canon_of_ne_zero hN.ne', dblRun_cons]
    rcases Nat.eq_zero_or_pos (canonRem N) with h0 | hpos
    · have hN1 : N = 1 := by unfold canonRem at h0; omega
      subst hN1
      rw [h0, canon_zero]
      show 1 ≤ dblCarry c (canonDigit 1)
      simp only [dblCarry, dblDigit, canonDigit]; omega
    · exact ih _ (canonRem_lt hN.ne') _ hpos (dblCarry_lt _ hc)

theorem terminalOffset_holds : terminalOffset := by
  intro n hn
  obtain ⟨h1, h2⟩ := dblRun_canon n 0 (by norm_num)
  have h3 := one_le_dblRun_canon n 0 hn (by norm_num)
  simp only [add_zero] at h1
  have hcm : terminalCarry n = 1 ∨ terminalCarry n = 2 := by
    unfold terminalCarry; omega
  refine ⟨h1, hcm, ?_, ?_⟩
  · rw [← h1, List.length_append, length_dblRun]; rfl
  · rcases hcm with h | h <;> rw [h] <;> simp [canon_one, canon_two]

/-! B1. Accepting paths of the five-state relation -/

theorem Transducer.Path.trans {Q : Type} {T : Transducer Q} {p q r : Q}
    {u v u' v' : List Digit} (h : T.Path p u v q) (h' : T.Path q u' v' r) :
    T.Path p (u ++ u') (v ++ v') r := by
  induction h with
  | nil => simpa using h'
  | cons he _ ih => simpa [List.append_assoc] using Transducer.Path.cons he (ih h')

/-- The doubling run, read backwards, is a main-run path of the raw
relation: inversion in all nine cases. -/
theorem path_dblRun (c : ℕ) (w : List Digit) (hc : c < 3) :
    rawHalving.Path (Fin.ofNat 5 c) (dblRun c w).1 w (Fin.ofNat 5 (dblRun c w).2) := by
  induction w generalizing c with
  | nil => exact Transducer.Path.nil _
  | cons a w ih =>
    rw [dblRun_cons]
    exact Transducer.Path.cons (inversion_holds ⟨c, hc⟩ a).2 (ih _ (dblCarry_lt a hc))

/-- The terminal gadget consumes `⟨c⟩` with empty output. -/
theorem path_terminal (c : ℕ) (hc : c < 3) :
    rawHalving.Path (Fin.ofNat 5 c) (canon c) [] 4 := by
  obtain rfl | rfl | rfl : c = 0 ∨ c = 1 ∨ c = 2 := by omega
  · rw [canon_zero]
    exact Transducer.Path.cons (u := []) (v := []) (q := 4) (by decide)
      (Transducer.Path.nil _)
  · rw [canon_one]
    exact Transducer.Path.cons (u := [2]) (v := []) (q := 4) (by decide)
      (Transducer.Path.nil _)
  · rw [canon_two]
    exact Transducer.Path.cons (u := [1]) (v := []) (q := 3) (by decide)
      (Transducer.Path.cons (u := [2]) (v := []) (q := 4) (by decide)
        (Transducer.Path.nil _))

/-- B1: on `⟨2n⟩` the raw relation accepts `⟨n⟩`. -/
theorem rel_canon (n : ℕ) : rawHalving.Rel (canon (2 * n)) (canon n) := by
  obtain ⟨h1, h2⟩ := dblRun_canon n 0 (by norm_num)
  simp only [add_zero] at h1
  refine ⟨4, rfl, ?_⟩
  have := (path_dblRun 0 (canon n) (by norm_num)).trans (path_terminal _ h2)
  rw [h1, List.append_nil] at this
  exact this

/-! B2. Value identity at an arbitrary accepting split -/

/-- Paths out of the accept state and the auxiliary state. -/
theorem path_from {p q : Fin 5} {u v : List Digit} (h : rawHalving.Path p u v q) :
    (p = 4 → u = [] ∧ v = [] ∧ q = 4) ∧ (p = 3 → q = 4 → u = [2] ∧ v = []) := by
  induction h with
  | nil p =>
    refine ⟨fun hp => ⟨rfl, rfl, hp⟩, fun hp hq => ?_⟩
    rw [hp] at hq; exact absurd hq (by decide)
  | cons he ht ih =>
    simp only [rawHalving, List.mem_cons, List.not_mem_nil, Prod.mk.injEq] at he
    rcases he with ⟨rfl, rfl, rfl, rfl⟩ | ⟨rfl, rfl, rfl, rfl⟩ | ⟨rfl, rfl, rfl, rfl⟩ |
      ⟨rfl, rfl, rfl, rfl⟩ | ⟨rfl, rfl, rfl, rfl⟩ | ⟨rfl, rfl, rfl, rfl⟩ |
      ⟨rfl, rfl, rfl, rfl⟩ | ⟨rfl, rfl, rfl, rfl⟩ | ⟨rfl, rfl, rfl, rfl⟩ |
      ⟨rfl, rfl, rfl, rfl⟩ | ⟨rfl, rfl, rfl, rfl⟩ | ⟨rfl, rfl, rfl, rfl⟩ |
      ⟨rfl, rfl, rfl, rfl⟩ | he
    all_goals first
      | exact absurd he (by simp)
      | (refine ⟨fun hp => absurd hp (by decide), fun hp => absurd hp (by decide)⟩)
      | (refine ⟨fun hp => absurd hp (by decide), fun _ hq => ?_⟩
         obtain ⟨rfl, rfl, -⟩ := ih.1 rfl
         exact ⟨rfl, rfl⟩)

/-- The weight of a state in the telescope: the carry of a carry state,
`1` for the auxiliary state (the pending `(2)` of `⟨2⟩`), `0` at accept. -/
def stateWeight (p : Fin 5) : ℚ :=
  if p = 3 then 1 else if p = 4 then 0 else ((p : ℕ) : ℚ)

/-- (7)-(8): along a path to accept, `[in] = 2[out] + weight`. -/
theorem wordVal_path {p q : Fin 5} {u v : List Digit} (h : rawHalving.Path p u v q) :
    q = 4 → wordVal u = 2 * wordVal v + stateWeight p := by
  induction h with
  | nil p => intro hq; subst hq; simp [wordVal, stateWeight]
  | cons he ht ih =>
    intro hq
    simp only [rawHalving, List.mem_cons, List.not_mem_nil, Prod.mk.injEq] at he
    rcases he with ⟨rfl, rfl, rfl, rfl⟩ | ⟨rfl, rfl, rfl, rfl⟩ | ⟨rfl, rfl, rfl, rfl⟩ |
      ⟨rfl, rfl, rfl, rfl⟩ | ⟨rfl, rfl, rfl, rfl⟩ | ⟨rfl, rfl, rfl, rfl⟩ |
      ⟨rfl, rfl, rfl, rfl⟩ | ⟨rfl, rfl, rfl, rfl⟩ | ⟨rfl, rfl, rfl, rfl⟩ |
      ⟨rfl, rfl, rfl, rfl⟩ | ⟨rfl, rfl, rfl, rfl⟩ | ⟨rfl, rfl, rfl, rfl⟩ |
      ⟨rfl, rfl, rfl, rfl⟩ | he
    all_goals first
      | exact absurd he (by simp)
      | (obtain ⟨rfl, rfl, -⟩ := (path_from ht).1 rfl
         simp [wordVal, stateWeight])
      | (obtain ⟨rfl, rfl⟩ := (path_from ht).2 rfl hq
         simp [wordVal, stateWeight]; norm_num)
      | (have := ih hq
         simp [wordVal, stateWeight] at this ⊢
         linarith)

theorem splitTelescope_holds : splitTelescope := by
  rintro u v ⟨q, hq, h⟩
  simpa [stateWeight, rawHalving] using wordVal_path h hq

/-! B3-B4. Graph, uniqueness and odd-input exclusion -/

theorem graphExact_holds : graphExact := by
  intro u v
  constructor
  · rintro ⟨hr, ⟨N, rfl⟩, ⟨m, rfl⟩⟩
    have h := splitTelescope_holds _ _ hr
    rw [wordVal_canon, wordVal_canon] at h
    have hN : N = 2 * m := by exact_mod_cast h
    exact ⟨m, by rw [hN], rfl⟩
  · rintro ⟨n, rfl, rfl⟩
    exact ⟨rel_canon n, ⟨2 * n, rfl⟩, ⟨n, rfl⟩⟩

theorem splitUnique_holds : splitUnique := by
  rintro u v v' hr hr' ⟨m, rfl⟩ ⟨m', rfl⟩
  have h := splitTelescope_holds _ _ hr
  have h' := splitTelescope_holds _ _ hr'
  rw [wordVal_canon] at h h'
  have : m = m' := by exact_mod_cast (by linarith : (m : ℚ) = m')
  rw [this]

/-! C2. The deterministic inverse main run -/

/-- The inverse main digit `a = (2b - c) mod 3`, written `(2b + 2c) mod 3`. -/
def halfDigit (c : ℕ) (b : Digit) : Digit :=
  ⟨(2 * (b : ℕ) + 2 * c) % 3, Nat.mod_lt _ (by norm_num)⟩

/-- The inverse main carry, by the shared formula `c' = (2c + 2a - b)/3`. -/
def halfCarry (c : ℕ) (b : Digit) : ℕ :=
  (2 * c + 2 * (halfDigit c b : ℕ) - (b : ℕ)) / 3

/-- The deterministic inverse main run over the whole input. -/
def halfRun : ℕ → List Digit → List Digit × ℕ
  | c, [] => ([], c)
  | c, b :: w => (halfDigit c b :: (halfRun (halfCarry c b) w).1, (halfRun (halfCarry c b) w).2)

theorem halfRun_cons (c : ℕ) (b : Digit) (w : List Digit) :
    halfRun c (b :: w) = (halfDigit c b :: (halfRun (halfCarry c b) w).1,
      (halfRun (halfCarry c b) w).2) := rfl

theorem halfCarry_lt {c : ℕ} (b : Digit) (hc : c < 3) : halfCarry c b < 3 := by
  have := b.isLt
  simp only [halfCarry, halfDigit]; omega

theorem length_halfRun (c : ℕ) (w : List Digit) : (halfRun c w).1.length = w.length := by
  induction w generalizing c with
  | nil => rfl
  | cons b w ih => simp [halfRun_cons, ih]

theorem halfRun_append (c : ℕ) (u w : List Digit) :
    halfRun c (u ++ w) = ((halfRun c u).1 ++ (halfRun (halfRun c u).2 w).1,
      (halfRun (halfRun c u).2 w).2) := by
  induction u generalizing c with
  | nil => rfl
  | cons b u ih => simp [halfRun_cons, ih]

/-- Inversion along a run: the inverse main run undoes the doubling run. -/
theorem halfRun_dblRun (c : ℕ) (w : List Digit) (hc : c < 3) :
    halfRun c (dblRun c w).1 = (w, (dblRun c w).2) := by
  induction w generalizing c with
  | nil => rfl
  | cons a w ih =>
    have ha : halfDigit c (dblDigit c a) = a := by
      apply Fin.ext; have := a.isLt; simp only [halfDigit, dblDigit]; omega
    have hc' : halfCarry c (dblDigit c a) = dblCarry c a := by
      simp only [halfCarry, dblCarry, ha]
    rw [dblRun_cons, halfRun_cons, ha, hc', ih _ (dblCarry_lt a hc)]

/-- (11): the inverse run through the terminal suffix `⟨c⟩` writes zeros
and returns to carry 0. -/
theorem halfRun_terminal (c : ℕ) (hc : c < 3) :
    halfRun c (canon c) = (List.replicate (canon c).length 0, 0) := by
  obtain rfl | rfl | rfl : c = 0 ∨ c = 1 ∨ c = 2 := by omega
  · rw [canon_zero]; rfl
  · rw [canon_one]; rfl
  · rw [canon_two]; rfl

/-- (12): the full-run raw output on `⟨2n⟩` is `⟨n⟩ 0^d`, `d = len ⟨c_m⟩`. -/
theorem halfRun_canon_double (n : ℕ) :
    halfRun 0 (canon (2 * n)) =
      (canon n ++ List.replicate (canon (terminalCarry n)).length 0, 0) := by
  obtain ⟨h1, h2⟩ := dblRun_canon n 0 (by norm_num)
  simp only [add_zero] at h1
  rw [← h1, halfRun_append, halfRun_dblRun 0 _ (by norm_num)]
  simp only
  rw [halfRun_terminal _ h2]
  rfl

/-! C3. The strict 9-state sequential machine -/

/-- The withholding step (S) on states `(c, z)`: carry and withheld
zero count. -/
def strictStep (q : Fin 3 × Fin 3) (b : Digit) : (Fin 3 × Fin 3) × List Digit :=
  if halfDigit q.1 b ≠ 0 then
    ((⟨halfCarry q.1 b % 3, Nat.mod_lt _ (by norm_num)⟩, 0),
      List.replicate q.2 0 ++ [halfDigit q.1 b])
  else if h : (q.2 : ℕ) < 2 then
    ((⟨halfCarry q.1 b % 3, Nat.mod_lt _ (by norm_num)⟩, ⟨q.2 + 1, by omega⟩), [])
  else
    ((⟨halfCarry q.1 b % 3, Nat.mod_lt _ (by norm_num)⟩, 2), [0])

/-- The strict machine on `Fin 3 × Fin 3`, from `(0, 0)`. -/
def strictMachine : SeqTransducer (Fin 3 × Fin 3) :=
  ⟨(0, 0), strictStep⟩

/-- The state of a sequential transducer after reading a word. -/
def SeqTransducer.after {Q : Type} (S : SeqTransducer Q) : Q → List Digit → Q
  | q, [] => q
  | q, b :: w => S.after (S.step q b).1 w

theorem SeqTransducer.run_append {Q : Type} (S : SeqTransducer Q) (q : Q) (u w : List Digit) :
    S.run q (u ++ w) = S.run q u ++ S.run (S.after q u) w := by
  induction u generalizing q with
  | nil => rfl
  | cons b u ih => simp [SeqTransducer.run, SeqTransducer.after, ih]

theorem SeqTransducer.after_append {Q : Type} (S : SeqTransducer Q) (q : Q) (u w : List Digit) :
    S.after q (u ++ w) = S.after (S.after q u) w := by
  induction u generalizing q with
  | nil => rfl
  | cons b u ih => simp [SeqTransducer.after, ih]

/-- The number of trailing zeros of a word. -/
def trailingZeros (x : List Digit) : ℕ :=
  (x.reverse.takeWhile (fun d => decide (d = 0))).length

theorem trailingZeros_snoc (x : List Digit) (a : Digit) :
    trailingZeros (x ++ [a]) = if a = 0 then trailingZeros x + 1 else 0 := by
  unfold trailingZeros
  rw [List.reverse_append]
  by_cases ha : a = 0 <;> simp [ha]

theorem trailingZeros_append_replicate (x : List Digit) (d : ℕ) :
    trailingZeros (x ++ List.replicate d 0) = trailingZeros x + d := by
  induction d with
  | zero => simp
  | succ d ih =>
    rw [List.replicate_succ', ← List.append_assoc, trailingZeros_snoc, ih]
    simp; omega

/-- The C3 invariant: after any input `u`, the strict machine holds the
inverse run's carry, has emitted the raw output with its last
`min(t, 2)` letters withheld (`t` its trailing zeros), and counts them. -/
theorem strict_invariant (u : List Digit) :
    ((strictMachine.after (0, 0) u).1 : ℕ) = (halfRun 0 u).2 ∧
      strictMachine.run (0, 0) u ++ List.replicate (strictMachine.after (0, 0) u).2 0 =
        (halfRun 0 u).1 ∧
      ((strictMachine.after (0, 0) u).2 : ℕ) = min 2 (trailingZeros (halfRun 0 u).1) := by
  induction u using List.reverseRecOn with
  | nil => simp [SeqTransducer.after, SeqTransducer.run, halfRun, trailingZeros]
  | append_singleton u b ih =>
    obtain ⟨ih1, ih2, ih3⟩ := ih
    rw [SeqTransducer.after_append, SeqTransducer.run_append, halfRun_append]
    generalize hq : strictMachine.after (0, 0) u = q at ih1 ih2 ih3
    generalize ho : (halfRun 0 u).1 = o at ih2 ih3
    generalize hc : (halfRun 0 u).2 = c at ih1
    have hc3 : c < 3 := by rw [← ih1]; exact q.1.isLt
    have hcar : halfCarry c b % 3 = halfCarry c b := Nat.mod_eq_of_lt (halfCarry_lt b hc3)
    obtain ⟨q1, q2⟩ := q
    simp only at ih1 ih2 ih3
    subst ih1
    have hstep : strictMachine.step = strictStep := rfl
    simp only [SeqTransducer.after, SeqTransducer.run, halfRun, hstep, List.append_nil]
    by_cases ha : halfDigit q1 b = 0
    · by_cases hz : (q2 : ℕ) < 2
      · simp only [strictStep, ha, ne_eq, not_true_eq_false, ↓reduceIte, hz, ↓reduceDIte]
        refine ⟨hcar, ?_, ?_⟩
        · rw [← ih2]; simp [List.replicate_succ']
        · rw [trailingZeros_snoc]; simp; omega
      · simp only [strictStep, ha, ne_eq, not_true_eq_false, ↓reduceIte, hz, ↓reduceDIte]
        have hq2 : (q2 : ℕ) = 2 := by omega
        refine ⟨hcar, ?_, ?_⟩
        · rw [← ih2, hq2]; simp
        · rw [trailingZeros_snoc]; simp; omega
    · simp only [strictStep, ha, ne_eq, not_false_eq_true, ↓reduceIte]
      refine ⟨hcar, ?_, ?_⟩
      · rw [← ih2]; simp
      · rw [trailingZeros_snoc]; simp [ha]

/-- C3: the strict machine sends `⟨2n⟩` to `⟨n⟩`; the `d ≤ 2` withheld
zeros are exactly the terminal block `0^d` and are never emitted. -/
theorem strictMachine_realizes : strictMachine.Realizes := by
  intro n
  rcases Nat.eq_zero_or_pos n with rfl | hn
  · rw [canon_zero]; rfl
  obtain ⟨-, h2, -, h4⟩ := terminalOffset_holds n hn
  obtain ⟨w, hw⟩ := canon_eq_append_two hn
  obtain ⟨-, i2, i3⟩ := strict_invariant (canon (2 * n))
  rw [halfRun_canon_double] at i2 i3
  simp only at i2 i3
  have htz : trailingZeros (canon n ++ List.replicate (canon (terminalCarry n)).length 0) =
      (canon (terminalCarry n)).length := by
    rw [trailingZeros_append_replicate, hw, trailingZeros_snoc]; simp
  rw [htz] at i3
  have hz : ((strictMachine.after (0, 0) (canon (2 * n))).2 : ℕ) =
      (canon (terminalCarry n)).length := by omega
  rw [hz] at i2
  exact List.append_cancel_right i2

/-- The lag of the strict machine is its withheld-zero count, at most 2. -/
theorem strictMachine_lag_le (w : List Digit) (k : ℕ) (hk : k ≤ w.length) :
    strictMachine.lag w k ≤ 2 := by
  obtain ⟨-, i2, -⟩ := strict_invariant (w.take k)
  have hlen := congrArg List.length i2
  rw [List.length_append, List.length_replicate, length_halfRun, List.length_take] at hlen
  have hz := (strictMachine.after (0, 0) (w.take k)).2.isLt
  unfold SeqTransducer.lag
  have : strictMachine.init = (0, 0) := rfl
  rw [this]
  omega

/-! C4. The delay is optimal -/

/-- Any sequential realization lags by 2 at the end of `⟨8⟩ ↦ ⟨4⟩`. -/
theorem lag_canon_eight {Q : Type} (S : SeqTransducer Q) (hS : S.Realizes) :
    (5 : ℕ) ≤ (canon (2 * 4)).length ∧ S.lag (canon (2 * 4)) 5 = 2 := by
  have h8 : canon (2 * 4) = [1, 1, 0, 1, 2] := canon_eight
  refine ⟨by rw [h8]; rfl, ?_⟩
  have := hS 4
  unfold SeqTransducer.lag
  have ht : (canon (2 * 4)).take 5 = canon (2 * 4) := by rw [h8]; rfl
  rw [ht, this, canon_four]
  rfl

theorem delayOptimal_holds : delayOptimal := by
  intro Q S hS
  obtain ⟨h1, h2⟩ := lag_canon_eight S hS
  exact ⟨4, 5, h1, h2.ge⟩

/-! The 9-state presentation -/

/-- Relabel the states of a sequential transducer along an equivalence. -/
def SeqTransducer.relabel {Q Q' : Type} (S : SeqTransducer Q) (e : Q ≃ Q') :
    SeqTransducer Q' :=
  ⟨e S.init, fun q b => (e (S.step (e.symm q) b).1, (S.step (e.symm q) b).2)⟩

theorem SeqTransducer.run_relabel {Q Q' : Type} (S : SeqTransducer Q) (e : Q ≃ Q') (q : Q)
    (w : List Digit) : (S.relabel e).run (e q) w = S.run q w := by
  induction w generalizing q with
  | nil => rfl
  | cons b w ih =>
    simp only [SeqTransducer.run, SeqTransducer.relabel, Equiv.symm_apply_apply]
    rw [← ih]; rfl

theorem strictSequential_holds : strictSequential := by
  let S9 : SeqTransducer (Fin 9) := strictMachine.relabel finProdFinEquiv
  have hrun : ∀ w, S9.run S9.init w = strictMachine.run strictMachine.init w :=
    fun w => SeqTransducer.run_relabel _ _ _ w
  have hlag : ∀ w k, S9.lag w k = strictMachine.lag w k := by
    intro w k; unfold SeqTransducer.lag; rw [hrun]
  have hreal : S9.Realizes := fun n => by rw [hrun]; exact strictMachine_realizes n
  refine ⟨S9, hreal, fun w k hk => by rw [hlag]; exact strictMachine_lag_le w k hk, ?_⟩
  obtain ⟨h1, h2⟩ := lag_canon_eight S9 hreal
  exact ⟨4, 5, h1, h2⟩

/-! The claim -/

theorem claim : statement :=
  ⟨graphExact_holds, doublingInvariant_holds, carryClosure_holds, inversion_holds,
    splitTelescope_holds, splitUnique_holds, terminalOffset_holds, strictSequential_holds,
    delayOptimal_holds⟩

end Collatz.L606
