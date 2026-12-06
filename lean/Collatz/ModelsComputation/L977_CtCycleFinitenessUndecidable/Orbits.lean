import Collatz.ModelsComputation.L977_CtCycleFinitenessUndecidable.WordAction

/-!
# Cycles of the compiled word and periodicity of the machine

Part of the L977 fragment landing, in `namespace Collatz.CtCycleFiniteness`,
not a claim surface. These are the orbit correspondences of Sections 3 and 4
of the card's proof: in the mode without offset, the word has only finite
cycles exactly when the machine is periodic (`onlyFinite_iff_periodic`); in odd
mode with no unused codes, the word has a finite cycle exactly when the
machine has a periodic configuration (`hasFinite_iff_hasPeriodic`).
-/

namespace Collatz.CtCycleFiniteness

variable {P : List ℕ} {odd : Bool} {M : Machine} {Mod : ℕ}

namespace Setup

variable (h : Setup P odd M) (hM : ModOK Mod M.1)
include h hM

/-- Iterating the word on a positive-copy code iterates `hatT`. -/
lemma eval_iterate_pos (t : ℕ) {i : ℕ} (hi : i < M.1) (y : ℤ) :
    (eval (compileWith P odd Mod M))^[t] (2 * i + Mod * y) =
      2 * ((hatT P odd M)^[t] (i, y)).1 + Mod * ((hatT P odd M)^[t] (i, y)).2 ∧
      ((hatT P odd M)^[t] (i, y)).1 < M.1 := by
  induction t generalizing i y with
  | zero => exact ⟨rfl, hi⟩
  | succ t ih =>
    rw [Function.iterate_succ_apply, Function.iterate_succ_apply, h.eval_pos hM hi y]
    have hz : hatT P odd M (i, y) = ((hatT P odd M (i, y)).1, (hatT P odd M (i, y)).2) := rfl
    rw [hz]
    exact ih (h.hatT_fst_lt hi y) _

/-- Iterating the word on the negative-copy code of an iterated image runs
`hatT` backwards. -/
lemma eval_iterate_neg (m : ℕ) {w : ℕ × ℤ} (hw : w.1 < M.1) :
    (eval (compileWith P odd Mod M))^[m]
        (2 * ((hatT P odd M)^[m] w).1 + 1 + Mod * ((hatT P odd M)^[m] w).2) =
      2 * w.1 + 1 + Mod * w.2 := by
  induction m with
  | zero => rfl
  | succ m ih =>
    have hlt : ∀ k : ℕ, ((hatT P odd M)^[k] w).1 < M.1 := by
      intro k
      induction k with
      | zero => exact hw
      | succ k ihk =>
        rw [Function.iterate_succ_apply']
        exact h.hatT_fst_lt ihk _
    rw [Function.iterate_succ_apply, Function.iterate_succ_apply']
    have hv : ((hatT P odd M)^[m] w) =
        (((hatT P odd M)^[m] w).1, ((hatT P odd M)^[m] w).2) := rfl
    rw [hv, h.eval_neg_image hM (hlt m) _]
    exact ih

omit h in
/-- Every integer is a code: positive copy, negative copy or unused. -/
lemma code_cases (n : ℤ) :
    (∃ i < M.1, ∃ y : ℤ, n = 2 * i + Mod * y) ∨ (∃ j < M.1, ∃ y : ℤ, n = 2 * j + 1 + Mod * y) ∨
      (∃ c : ℕ, 2 * M.1 ≤ c ∧ c < Mod ∧ ∃ y : ℤ, n = c + Mod * y) := by
  have hpos : (0 : ℤ) < Mod := by exact_mod_cast hM.pos
  have h0 := Int.emod_nonneg n hpos.ne'
  have h1 := Int.emod_lt_of_pos n hpos
  have hn : n = n % Mod + Mod * (n / Mod) := by
    have := Int.emod_add_ediv_mul n Mod; linarith
  set c := (n % (Mod : ℤ)).toNat with hc
  have hcc : (c : ℤ) = n % Mod := Int.toNat_of_nonneg h0
  rw [← hcc] at hn h1
  rcases Nat.lt_or_ge c (2 * M.1) with hlt | hge
  · rcases Nat.even_or_odd c with ⟨k, hk⟩ | ⟨k, hk⟩
    · left
      refine ⟨k, by omega, n / Mod, ?_⟩
      rw [hk] at hn; push_cast at hn; linarith
    · right; left
      refine ⟨k, by omega, n / Mod, ?_⟩
      rw [hk] at hn; push_cast at hn; linarith
  · right; right
    exact ⟨c, hge, by exact_mod_cast h1, n / Mod, hn⟩

end Setup

/-- The label `1`. -/
lemma isLabel_one (hP : ∀ p ∈ P, p.Prime) : IsLabel P 1 := by
  intro p hp h
  have := Int.eq_one_of_dvd_one (by positivity) h
  have := (hP p hp).one_lt
  omega

section modeP

variable (h : Setup P false M) (hM : ModOK Mod M.1)
include h hM

omit hM in
/-- In the mode without offset, if the machine is periodic, every
(state, payload) pair is periodic under `hatT`. -/
lemma Setup.hatT_periodic (hper : Periodic P.length M) {i : ℕ} (hi : i < M.1) (y : ℤ) :
    ∃ t, 0 < t ∧ (hatT P false M)^[t] (i, y) = (i, y) := by
  by_cases hy : y = 0
  · -- the zero payloads: an injective map of the finite set of states
    subst hy
    let f : Fin M.1 → Fin M.1 := fun i => ⟨(hatT P false M (i, 0)).1, h.hatT_fst_lt i.isLt 0⟩
    have hf : Function.Injective f := by
      intro a b hab
      exact Fin.ext (h.zero_tgt_inj a.isLt b.isLt (congrArg Fin.val hab))
    let σ : Equiv.Perm (Fin M.1) := Equiv.ofBijective f (Finite.injective_iff_bijective.mp hf)
    have hσ : IsOfFinOrder σ := isOfFinOrder_of_finite σ
    refine ⟨orderOf σ, hσ.orderOf_pos, ?_⟩
    have hiter : ∀ k : ℕ,
        (hatT P false M)^[k] (i, 0) = ((((σ ^ k) ⟨i, hi⟩ : Fin M.1) : ℕ), (0 : ℤ)) := by
      intro k
      induction k with
      | zero => rfl
      | succ k ih =>
        rw [Function.iterate_succ_apply', ih, pow_succ', Equiv.Perm.mul_apply]
        refine Prod.ext rfl (hatT_zero _)
    rw [hiter, pow_orderOf_eq_one]
    rfl
  · -- a nonzero payload encodes a configuration, which is periodic
    have hy' : eZ false y ≠ 0 := by simpa [eZ, mult, off] using hy
    obtain ⟨u, c, hu, hc⟩ := decomp_exists h.prime hy'
    obtain ⟨t, ht, hper'⟩ := hper i hi c
    obtain ⟨h1, h2, -⟩ := h.hatT_iterate_sim t hi hu hc
    rw [hper'] at h1 h2
    refine ⟨t, ht, Prod.ext h1 (eZ_injective (odd := false) ?_)⟩
    rw [h2, hc]

/-- Part (i)'s correspondence: the word has only finite cycles exactly when the
machine is periodic. -/
theorem onlyFinite_iff_periodic :
    OnlyFiniteCycles (eval (compileWith P false Mod M)) ↔ Periodic P.length M := by
  constructor
  · intro hfin q hq c
    obtain ⟨t, ht, hret⟩ := hfin (2 * q + Mod * ppow P c)
    obtain ⟨hev, hlt⟩ := h.eval_iterate_pos hM t hq (ppow P c)
    rw [hev] at hret
    have hc : (((2 * ((hatT P false M)^[t] (q, ppow P c)).1 : ℕ) : ℤ) +
        Mod * ((hatT P false M)^[t] (q, ppow P c)).2) = ((2 * q : ℕ) : ℤ) + Mod * ppow P c := by
      push_cast; exact hret
    obtain ⟨hs, hp⟩ := code_inj (hM.two_lt hlt) (hM.two_lt hq) hc
    have hsim := h.hatT_iterate_sim t hq (isLabel_one h.prime)
      (c := c) (y := ppow P c) (by simp [eZ, mult, off])
    refine ⟨t, ht, Prod.ext ?_ ?_⟩
    · rw [← hsim.1]; omega
    · have h2 := hsim.2.1
      rw [hp] at h2
      simp only [eZ, mult, off, Bool.false_eq_true, ↓reduceIte, Nat.cast_one, one_mul,
        Nat.cast_zero, add_zero] at h2
      exact (decomp_unique h.prime h.nodup (isLabel_one h.prime) (isLabel_one h.prime)
        (by rw [one_mul, one_mul]; exact h2.symm)).2
  · intro hper n
    rcases Setup.code_cases hM n with ⟨i, hi, y, rfl⟩ | ⟨j, hj, y, rfl⟩ | ⟨c, hc₁, hc₂, y, rfl⟩
    · obtain ⟨t, ht, hT⟩ := h.hatT_periodic hper hi y
      refine ⟨t, ht, ?_⟩
      rw [(h.eval_iterate_pos hM t hi y).1, hT]
    · obtain ⟨t, ht, hT⟩ := h.hatT_periodic hper hj y
      refine ⟨t, ht, ?_⟩
      have := h.eval_iterate_neg hM t (w := (j, y)) hj
      rw [hT] at this
      exact this
    · exact ⟨1, Nat.one_pos, h.eval_unused hM hc₁ hc₂ y⟩

end modeP

section modeO

variable (h : Setup P true M) (hM : ModOK Mod M.1) (hfull : Mod = 2 * M.1)
include h hM

omit h hM in
/-- In odd mode every payload value is nonzero. -/
lemma eZ_true_ne_zero (y : ℤ) : eZ true y ≠ 0 := by
  simp only [eZ, mult, off, ↓reduceIte]
  push_cast
  omega

omit hM in
/-- In odd mode every product of the primes is a payload value. -/
lemma Setup.exists_payload (c : Fin P.length → ℕ) : ∃ y : ℤ, eZ true y = 1 * ppow P c := by
  have ho := h.odd_val rfl odd_one c
  obtain ⟨k, hk⟩ := ho
  refine ⟨k, ?_⟩
  simp only [eZ, mult, off, ↓reduceIte]
  push_cast
  linarith

omit hM in
/-- In odd mode, a periodic payload of `hatT` encodes a periodic configuration. -/
lemma Setup.periodicConfig_of_hatT {i : ℕ} (hi : i < M.1) {y : ℤ} {t : ℕ} (ht : 0 < t)
    (hT : (hatT P true M)^[t] (i, y) = (i, y)) : HasPeriodicConfig P.length M := by
  obtain ⟨u, c, hu, hc⟩ := decomp_exists h.prime (eZ_true_ne_zero y)
  obtain ⟨h1, h2, -⟩ := h.hatT_iterate_sim t hi hu hc
  rw [hT] at h1 h2
  rw [hc] at h2
  obtain ⟨-, hcc⟩ := decomp_unique h.prime h.nodup hu hu h2
  exact ⟨i, hi, c, t, ht, Prod.ext h1.symm hcc.symm⟩

include hfull

/-- Part (ii)'s correspondence: the word has a finite cycle exactly when the
machine has a periodic configuration. -/
theorem hasFinite_iff_hasPeriodic :
    HasFiniteCycle (eval (compileWith P true Mod M)) ↔ HasPeriodicConfig P.length M := by
  constructor
  · rintro ⟨n, t, ht, hret⟩
    rcases Setup.code_cases hM n with ⟨i, hi, y, rfl⟩ | ⟨j, hj, y, rfl⟩ | ⟨c, hc₁, hc₂, y, -⟩
    · -- a positive-copy cycle is a cycle of `hatT`
      obtain ⟨hev, hlt⟩ := h.eval_iterate_pos hM t hi y
      rw [hev] at hret
      have hc : (((2 * ((hatT P true M)^[t] (i, y)).1 : ℕ) : ℤ) +
          Mod * ((hatT P true M)^[t] (i, y)).2) = ((2 * i : ℕ) : ℤ) + Mod * y := by
        push_cast; exact hret
      obtain ⟨hs, hp⟩ := code_inj (hM.two_lt hlt) (hM.two_lt hi) hc
      exact h.periodicConfig_of_hatT hi ht (Prod.ext (by omega) hp)
    · -- a negative-copy cycle never visits the positive copy, so it runs `hatT` backwards
      have key : ∀ m ≤ t, ∃ w : ℕ × ℤ, w.1 < M.1 ∧
          (eval (compileWith P true Mod M))^[m] (2 * j + 1 + Mod * y) = 2 * w.1 + 1 + Mod * w.2 ∧
          (hatT P true M)^[m] w = (j, y) := by
        intro m hm
        induction m with
        | zero => exact ⟨(j, y), hj, rfl, rfl⟩
        | succ m ih =>
          obtain ⟨w, hw, hev, hT⟩ := ih (by omega)
          by_cases hfree : ∀ i < M.1, ∀ y' : ℤ, hatT P true M (i, y') ≠ (w.1, w.2)
          · -- the orbit moves to the positive copy and stays there: impossible
            exfalso
            have hpos := h.eval_neg_free hM hw w.2 hfree
            have hstay := h.eval_iterate_pos hM (t - (m + 1)) hw w.2
            have hsplit : (eval (compileWith P true Mod M))^[t] (2 * j + 1 + Mod * y) =
                (eval (compileWith P true Mod M))^[t - (m + 1)]
                  ((eval (compileWith P true Mod M)) ((eval (compileWith P true Mod M))^[m]
                    (2 * j + 1 + Mod * y))) := by
              rw [← Function.iterate_succ_apply' (f := eval (compileWith P true Mod M)),
                ← Function.iterate_add_apply]
              congr 1
              omega
            rw [hsplit, hev, hpos, hstay.1] at hret
            have hc : (((2 * ((hatT P true M)^[t - (m + 1)] (w.1, w.2)).1 : ℕ) : ℤ) +
                Mod * ((hatT P true M)^[t - (m + 1)] (w.1, w.2)).2) =
                ((2 * j + 1 : ℕ) : ℤ) + Mod * y := by
              push_cast; exact hret
            have := (code_inj (hM.two_lt hstay.2) (hM.two_succ_lt hj) hc).1
            omega
          · push Not at hfree
            obtain ⟨i, hi, y', hT'⟩ := hfree
            refine ⟨(i, y'), hi, ?_, ?_⟩
            · rw [Function.iterate_succ_apply', hev]
              have := h.eval_neg_image hM hi y'
              rw [hT'] at this
              simpa using this
            · rw [Function.iterate_succ_apply, hT']
              simpa using hT
      obtain ⟨w, hw, hev, hT⟩ := key t le_rfl
      rw [hev] at hret
      have hc : (((2 * w.1 + 1 : ℕ) : ℤ) + Mod * w.2) = ((2 * j + 1 : ℕ) : ℤ) + Mod * y := by
        push_cast; exact hret
      obtain ⟨hs, hp⟩ := code_inj (hM.two_succ_lt hw) (hM.two_succ_lt hj) hc
      have hwj : w = (j, y) := Prod.ext (by omega) hp
      rw [hwj] at hT
      exact h.periodicConfig_of_hatT hj ht hT
    · -- the unused codes do not exist when `Mod = 2 · M.1`
      omega
  · rintro ⟨q, hq, c, t, ht, hper⟩
    obtain ⟨y, hy⟩ := h.exists_payload c
    refine ⟨2 * q + Mod * y, t, ht, ?_⟩
    obtain ⟨hev, hlt⟩ := h.eval_iterate_pos hM t hq y
    obtain ⟨h1, h2, -⟩ := h.hatT_iterate_sim t hq (isLabel_one h.prime) hy
    rw [hper] at h1 h2
    rw [hev, h1, show ((hatT P true M)^[t] (q, y)).2 = y from
      eZ_injective (odd := true) (by rw [h2, hy])]

end modeO

end Collatz.CtCycleFiniteness
