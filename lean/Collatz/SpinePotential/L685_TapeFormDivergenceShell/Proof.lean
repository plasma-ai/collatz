/-
Collatz/SpinePotential/L685_TapeFormDivergenceShell/Proof.lean -- proof of
claim L685.

Wiki claim: wiki/theory/spine_potential/L685_tape_form_divergence_shell (see
Statement.lean for the statement transcription; the card's Proof section
carries the prose proof this module renders).

Proof route:

* Vocabulary bridges: the literal `P_N (1 + S_N) → ∞` condition is L601's
  `DivStar` through the cylinder identity
  `divScale_eq_pValue_mul_one_add_sValue` (`divStarCondition_iff`), and
  "infinitely many nonzero binary digits" is the negation of L601's
  `HasFiniteBinarySupport` (`infinitelyManyNonzeroDigits_iff`).
* The localization fence: a word whose seed has finite binary support is
  realized by a natural number (`realized_of_hasFiniteBinarySupport`, from
  `finiteBinarySupport_iff_exists_nat` and `nu_eq_nat_iff_realizes`).
* L529 implies the tape form: a DIV* word with a finite-support seed is
  realized by some `n`; DIV* excludes `n = 0`, whose only word is the
  all-even word of scale `2^{-N}` (`positive_of_divStar_of_realizes`), and
  the exact cylinder identity makes the orbit of `n` divergent
  (`divStar_iff_divergentOrbit`), contradicting L529.
* The tape form implies L529: a divergent positive orbit has canonical word
  `wordOf n` satisfying DIV* with seed `ν(wordOf n) = n`
  (`nu_eq_nat_of_realizes`), which has finite binary support.
-/
import Collatz.SpinePotential.L685_TapeFormDivergenceShell.Statement
import Collatz.G1Tower.L601_TapeInfinitudeForm.Proof

namespace Collatz.L685

open Collatz.L601

/-- The literal positional condition `P_N (1 + S_N) → ∞` is L601's
`DivStar`, by the cylinder identity `divScale = P_N (1 + S_N)`. -/
lemma divStarCondition_iff (w : Word) : DivStarCondition w ↔ DivStar w := by
  have hfun : (fun N => pValue w N * (1 + sValue w N)) = divScale w :=
    funext fun N => (divScale_eq_pValue_mul_one_add_sValue w N).symm
  rw [DivStarCondition, hfun, DivStar]

/-- Infinitely many nonzero binary digits is exactly the failure of finite
binary support. -/
lemma infinitelyManyNonzeroDigits_iff (z : ℤ_[2]) :
    InfinitelyManyNonzeroDigits z ↔ ¬ HasFiniteBinarySupport z := by
  rw [InfinitelyManyNonzeroDigits, ← Nat.frequently_atTop_iff_infinite,
    Filter.frequently_atTop, HasFiniteBinarySupport]
  push Not
  rfl

/-- The localization fence: every word whose seed has finite binary support
is realized by a natural number. -/
lemma realized_of_hasFiniteBinarySupport (w : Word)
    (h : HasFiniteBinarySupport (nu w)) : ∃ n : ℕ, Realizes n w := by
  obtain ⟨n, hnu⟩ := (finiteBinarySupport_iff_exists_nat (nu w)).1 h
  exact ⟨n, (nu_eq_nat_iff_realizes w n).1 hnu⟩

/-- L529 forces the tape form: a DIV* word with a finite-support seed is
realized by a positive integer whose orbit diverges. -/
lemma divStarTapeForm_of_l529 (hnd : Collatz.L529.statement) :
    DivStarTapeForm := by
  intro w hcond
  rw [infinitelyManyNonzeroDigits_iff]
  intro hfin
  have hdiv : DivStar w := (divStarCondition_iff w).1 hcond
  obtain ⟨n, hreal⟩ := realized_of_hasFiniteBinarySupport w hfin
  have hn : 1 ≤ n := positive_of_divStar_of_realizes hdiv hreal
  exact hnd n hn ((divStar_iff_divergentOrbit hn hreal).1 hdiv)

/-- The tape form forces L529: a divergent positive orbit has a canonical
DIV* word whose seed is the natural number `n`. -/
lemma l529_of_divStarTapeForm (htape : DivStarTapeForm) :
    Collatz.L529.statement := by
  intro n hn hdiv
  have hreal : Realizes n (wordOf n) := realizes_wordOf n
  have hcond : DivStarCondition (wordOf n) :=
    (divStarCondition_iff (wordOf n)).2
      ((divStar_iff_divergentOrbit hn hreal).2 hdiv)
  exact (infinitelyManyNonzeroDigits_iff (nu (wordOf n))).1 (htape (wordOf n) hcond)
    ((finiteBinarySupport_iff_exists_nat (nu (wordOf n))).2
      ⟨n, nu_eq_nat_of_realizes hreal⟩)

theorem claim : statement :=
  ⟨divStarTapeForm_of_l529, l529_of_divStarTapeForm⟩

end Collatz.L685
