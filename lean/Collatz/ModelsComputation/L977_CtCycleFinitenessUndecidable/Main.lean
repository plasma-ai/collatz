import Collatz.ModelsComputation.L977_CtCycleFinitenessUndecidable.Computable

/-!
# Kourovka 21.74 (b) and (c), given Kari and Ollinger

Kernel core of claim L977 (cycle finiteness in CT(Z) undecidable), whose card
is `wiki/theory/models_computation/L977_ct_cycle_finiteness_undecidable`. This
is a fragment landing in `namespace Collatz.CtCycleFiniteness`, not a claim
surface: it proves L977's reductions and its two undecidability conclusions
with Kari and Ollinger's Theorems 3 and 6 (MFCS 2008) as hypotheses, `KO3` and
`KO6` (`Machines.lean`), which are not formalized here.

* `undecidable_onlyFinite` — L977 (i): given `KO3`, no algorithm decides, for
  words in class transpositions with `{2, 3}`-smooth moduli, whether the
  permutation of `ℤ` they denote has only finite cycles.
* `undecidable_noFinite` — L977 (ii)'s undecidability: given `KO6`, no algorithm
  decides, for words with `{2, 3, 5, 7}`-smooth moduli, whether the permutation
  has no finite cycle.

The second clause of L977 (ii), that the words without a finite cycle form no
recursively enumerable set, is not formalized: its proof on the card combines
`undecidable_noFinite` with the semi-decidability of having a finite cycle,
which needs the word's action on `ℤ` as a computable function. Inputs are
words, lists of quadruples `(r₁, m₁, r₂, m₂)`; "algorithm" is Mathlib's
`Computable`.
-/

namespace Collatz.CtCycleFiniteness

/-- L977 (i), given Kari and Ollinger's Theorem 3: no algorithm decides, for
words in class transpositions with `{2, 3}`-smooth moduli, whether the
permutation has only finite cycles. -/
theorem undecidable_onlyFinite (hKO : KO3) :
    ¬ DecidableOn (fun w : Word => ValidWord w ∧ Smooth [2, 3] w)
      (fun w => OnlyFiniteCycles (eval w)) := by
  rintro ⟨f, hf, hdec⟩
  apply hKO
  refine ⟨fun M => f (compileB M), hf.comp primrec_compileB.to_comp, fun M hM => ?_⟩
  obtain ⟨hv, hs, hiff⟩ := reduction_b hM
  exact (hdec _ ⟨hv, hs⟩).trans hiff

/-- L977 (ii)'s undecidability, given Kari and Ollinger's Theorem 6: no
algorithm decides, for words in class transpositions with `{2, 3, 5, 7}`-smooth
moduli, whether the permutation has no finite cycle. -/
theorem undecidable_noFinite (hKO : KO6) :
    ¬ DecidableOn (fun w : Word => ValidWord w ∧ Smooth [2, 3, 5, 7] w)
      (fun w => NoFiniteCycle (eval w)) := by
  rintro ⟨f, hf, hdec⟩
  apply hKO
  refine ⟨fun M => !f (compileC M), Primrec.not.to_comp.comp (hf.comp primrec_compileC.to_comp),
    fun M hM => ?_⟩
  obtain ⟨hv, hs, hiff⟩ := reduction_c hM
  have h : f (compileC M) = true ↔ ¬ HasFiniteCycle (eval (compileC M)) := hdec _ ⟨hv, hs⟩
  rw [← hiff]
  constructor
  · intro hb
    by_contra hn
    simp [h.mpr hn] at hb
  · intro hc
    have hf : f (compileC M) ≠ true := fun ht => h.mp ht hc
    simpa using hf

end Collatz.CtCycleFiniteness
