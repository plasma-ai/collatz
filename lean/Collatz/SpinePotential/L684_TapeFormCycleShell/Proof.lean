/-
Collatz/SpinePotential/L684_TapeFormCycleShell/Proof.lean -- proof of
claim L684.

Wiki claim: wiki/theory/spine_potential/L684_tape_form_cycle_shell (see
Statement.lean for the statement transcription; the card's Proof section
carries the prose proof this module renders).

Proof route:

* Seed-tail recurrence: L601's `first_bit_and_tail_of_nu_eq_nat` gives
  `ν(tail w) = T(n)` when `ν(w) = n`; iterated, `ν(tail^p w) = T^p(n)`
  (`nu_iterate_tail`).
* Periodicity transport, word to orbit: a `p`-periodic word is fixed by
  `tail^p` (`iterate_tail_eq_of_periodic`), so `ν(w) = n` forces
  `T^p(n) = n` (`iterate_eq_self_of_periodic`); L526 then gives
  `n = 1` or `n = 2`.
* Periodicity transport, orbit to word: if `T^p(n) = n`, the canonical
  parity word `wordOf n` is `p`-periodic (`wordOf_periodic`), and its
  seed is `n` (L601's `nu_eq_nat_of_realizes` with `realizes_wordOf`);
  `L526TapeForm` then gives `n = 1` or `n = 2`.
* `claim` composes the two directions.
-/
import Collatz.SpinePotential.L684_TapeFormCycleShell.Statement
import Collatz.G1Tower.L601_TapeInfinitudeForm.Proof

namespace Collatz.L684

open Collatz.L601

/-- Iterated seed recurrence: `ν(tail^p w) = T^p(n)` whenever the seed
is a natural number `n`. -/
lemma nu_iterate_tail {w : Word} {n : ℕ} (hnu : nu w = (n : ℤ_[2])) :
    ∀ p : ℕ, nu (tail^[p] w) = (Collatz.collatzT^[p] n : ℤ_[2]) := by
  intro p
  induction p generalizing w n with
  | zero => simpa using hnu
  | succ p ih =>
      rw [Function.iterate_succ_apply, Function.iterate_succ_apply]
      exact ih (first_bit_and_tail_of_nu_eq_nat hnu).2

/-- `tail^q` shifts a word by `q` letters. -/
lemma iterate_tail_apply (q : ℕ) (v : Word) (j : ℕ) :
    tail^[q] v j = v (j + q) := by
  induction q generalizing v with
  | zero => simp
  | succ q ih =>
      rw [Function.iterate_succ_apply, ih (tail v)]
      simp only [tail]
      exact congrArg v (by omega)

/-- A `p`-periodic word is a fixed point of `tail^p`. -/
lemma iterate_tail_eq_of_periodic {w : Word} {p : ℕ}
    (hper : ∀ k, w (k + p) = w k) : tail^[p] w = w := by
  funext k
  rw [iterate_tail_apply p w k]
  exact hper k

/-- Word periodicity transports to orbit periodicity through the
seed: a `p`-periodic word with seed `n` makes `n` a `T^p` fixed
point. -/
lemma iterate_eq_self_of_periodic {w : Word} {n p : ℕ}
    (hnu : nu w = (n : ℤ_[2])) (hper : ∀ k, w (k + p) = w k) :
    Collatz.collatzT^[p] n = n := by
  have h := nu_iterate_tail hnu p
  rw [iterate_tail_eq_of_periodic hper, hnu] at h
  exact_mod_cast h.symm

/-- Orbit periodicity transports back: the canonical parity word of a
`T^p` fixed point is `p`-periodic. -/
lemma wordOf_periodic {n p : ℕ} (h : Collatz.collatzT^[p] n = n) (k : ℕ) :
    wordOf n (k + p) = wordOf n k := by
  have hpv : Collatz.parityVec n (k + p) = Collatz.parityVec n k := by
    simp only [Collatz.parityVec]
    rw [Function.iterate_add_apply, h]
  simp only [wordOf, hpv]

theorem claim : statement := by
  constructor
  · intro hg0 w ⟨p, hp, hper⟩ n hn hnu
    exact hg0 n hn ⟨p, hp, iterate_eq_self_of_periodic hnu hper⟩
  · intro htape n hn ⟨p, hp, hcyc⟩
    exact htape (wordOf n) ⟨p, hp, wordOf_periodic hcyc⟩ n hn
      (nu_eq_nat_of_realizes (realizes_wordOf n))

end Collatz.L684
