/-
Collatz/SpinePotential/L686_TapeFormG2pHorn/Proof.lean -- proof of
claim L686.

Wiki claim: wiki/theory/spine_potential/L686_tape_form_g2p_horn (see
Statement.lean for the statement transcription; the card's Proof
section carries the prose proof this module renders).

Proof route:

* Realization: L601's finite-support criterion
  (`L601.finiteBinarySupport_iff_exists_nat`) and seed realization
  (`L601.nu_eq_nat_iff_realizes`) turn a finitely supported seed into
  a natural realizer `n` (`realized_of_hasFiniteBinarySupport`); DIV*
  excludes `n = 0` (`L601.positive_of_divStar_of_realizes`), and the
  cylinder identity makes DIV* the divergence of the realized orbit
  (`L601.divStar_iff_divergentOrbit`).
* Horn transport: on a realized word, the positional H1 is L527's
  `PdDepthsTendToInfinity` (`L601.wordH1_iff_pdDepths`), and the
  kernel horn identity `L527.h1_iff_not_h2` makes that exactly the
  negation of L528's bounded-depth subsequence.
* Forward: L528 excludes H2 on the realized divergent orbit, so H1
  holds on the word. Backward: a divergent positive orbit with H2 has
  canonical word `L601.wordOf n`, which satisfies DIV* and has the
  finitely supported seed `n`; `L528TapeForm` gives H1, contradicting
  the same horn identity.
-/
import Collatz.SpinePotential.L686_TapeFormG2pHorn.Statement
import Collatz.G1Tower.L601_TapeInfinitudeForm.Proof
import Collatz.SpinePotential.L527_G1TowerKill.Proof

namespace Collatz.L686

/-- L601's finite-support criterion: a parity word whose seed has
finite binary support is realized by a natural number. -/
theorem realized_of_hasFiniteBinarySupport (w : L601.Word)
    (h : L601.HasFiniteBinarySupport (L601.nu w)) :
    ∃ n : ℕ, L601.Realizes n w := by
  obtain ⟨n, hnu⟩ := (L601.finiteBinarySupport_iff_exists_nat (L601.nu w)).1 h
  exact ⟨n, (L601.nu_eq_nat_iff_realizes w n).1 hnu⟩

/-- The canonical word of `n` has the finitely supported seed `n`. -/
theorem hasFiniteBinarySupport_nu_wordOf (n : ℕ) :
    L601.HasFiniteBinarySupport (L601.nu (L601.wordOf n)) :=
  (L601.finiteBinarySupport_iff_exists_nat (L601.nu (L601.wordOf n))).2
    ⟨n, L601.nu_eq_nat_of_realizes (L601.realizes_wordOf n)⟩

/-- Forward direction: L528 gives the tape form. -/
theorem l528TapeForm_of_l528 (hg2 : L528.statement) : L528TapeForm := by
  intro w hdiv hfin
  obtain ⟨n, hreal⟩ := realized_of_hasFiniteBinarySupport w hfin
  have hn : 1 ≤ n := L601.positive_of_divStar_of_realizes hdiv hreal
  have horbit : L529.DivergentOrbit n :=
    (L601.divStar_iff_divergentOrbit hn hreal).1 hdiv
  exact (L601.wordH1_iff_pdDepths hreal).2
    ((L527.h1_iff_not_h2 n).2 (hg2 n hn horbit))

/-- Backward direction: the tape form gives L528. -/
theorem l528_of_l528TapeForm (htape : L528TapeForm) : L528.statement := by
  intro n hn horbit h2
  have hreal : L601.Realizes n (L601.wordOf n) := L601.realizes_wordOf n
  have hdiv : L601.DivStar (L601.wordOf n) :=
    (L601.divStar_iff_divergentOrbit hn hreal).2 horbit
  have hH1 : L601.WordH1 (L601.wordOf n) :=
    htape (L601.wordOf n) hdiv (hasFiniteBinarySupport_nu_wordOf n)
  exact (L527.h1_iff_not_h2 n).1 ((L601.wordH1_iff_pdDepths hreal).1 hH1) h2

/-- **L686.** L528's statement is equivalent to `L528TapeForm`. -/
theorem claim : statement :=
  ⟨l528TapeForm_of_l528, l528_of_l528TapeForm⟩

end Collatz.L686
