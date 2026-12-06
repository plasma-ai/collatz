import Collatz.ModelsComputation.L977_CtCycleFinitenessUndecidable.BennettRun
import Collatz.ModelsComputation.L977_CtCycleFinitenessUndecidable.BennettRank
import Collatz.ModelsComputation.L977_CtCycleFinitenessUndecidable.BennettCodes
import Collatz.ModelsComputation.L977_CtCycleFinitenessUndecidable.TwoCounterSim
import Collatz.ModelsComputation.L977_CtCycleFinitenessUndecidable.TwoCounterCodes
import Collatz.ModelsComputation.L977_CtCycleFinitenessUndecidable.Sweep
import Collatz.ModelsComputation.L977_CtCycleFinitenessUndecidable.SweepCodes
import Collatz.ModelsComputation.L977_CtCycleFinitenessUndecidable.Transfer
import Collatz.ModelsComputation.L977_CtCycleFinitenessUndecidable.HaltingReduction

/-!
# Kari and Ollinger's Theorems 3 and 6

Part of the L977 fragment landing, in `namespace Collatz.CtCycleFiniteness`,
not a claim surface. `ko3` and `ko6` prove `KO3` and `KO6` (`Machines.lean`)
from Mathlib's halting problem, by constructions of their own rather than
through the conversions Kari and Ollinger cite from Morita: the register
machine `U` of `exists_halting_rm` runs inside Bennett's simulation with a
budget (`bennett`), compiled into two counters (`toTwo`), and swept forwards
and backwards into a complete reversible machine (`sweep2`, `sweep3`). The
machine of input `n` is periodic, or has a periodic configuration, exactly
when `U` halts on `n + 1`, and the machines are primitive recursive in `n`.
-/

namespace Collatz.CtCycleFiniteness

open Bennett
open Nat.Partrec (Code)

/-- The first `k` primes. -/
noncomputable def primesL (k : ℕ) : List ℕ := (List.range k).map (Nat.nth Nat.Prime)

lemma primesL_prime (k : ℕ) : ∀ p ∈ primesL k, p.Prime := by
  intro p hp
  obtain ⟨i, -, rfl⟩ := List.mem_map.mp hp
  exact Nat.prime_nth_prime i

lemma primesL_nodup (k : ℕ) : (primesL k).Nodup :=
  (List.nodup_range).map (Nat.nth_injective Nat.infinite_setOfPred_prime)

@[simp] lemma primesL_length (k : ℕ) : (primesL k).length = k := by simp [primesL]

section blockSim

variable {P : List ℕ} {R : Flow}

/-- The two-counter compiler simulates its source block by block. -/
theorem blockSim_toTwo (hP : ∀ p ∈ P, p.Prime) (hnd : P.Nodup) (hR : R.WF)
    (hU : R.Uses P.length) :
    BlockSim R (toTwo P R) (bsz P) (bd P) (NLabel P) P.length where
  bd_state _ _ _ := rfl
  sim hu h := toTwo_sim hP hnd hR hU hu h
  stopF hu h := toTwo_stopF hP hnd hU hu h
  stopB hu h := (toTwo_stopB hP hR hnd hU hu h).imp fun _ h => h.1
  reachF c hc := toTwo_reachF hP hc
  reachB c hc := toTwo_reachB hP hR hc
  entryF c hc hl hb := by
    by_cases hxy : c.2 1 ≠ 0 ∨ c.2 0 = 0
    · exact toTwo_entryF hc hl hxy
    · push Not at hxy
      exact absurd (bd_of hP hc hl hxy.1 hxy.2) hb
  bd_inj hu hu' h := bd_inj hP hnd hu hu' h
  bs_pos := by unfold bsz; positivity

end blockSim

section machines

variable (U : RProg)

/-- The counter primes. -/
noncomputable def kP : List ℕ := primesL (m U)

/-- The two-counter machine of input `n`. -/
noncomputable def kM (n : ℕ) : Flow := toTwo (kP U) (bennett U n)

/-- Its number of states. -/
noncomputable def kN (n : ℕ) : ℕ := (nfix U + 6 * (n + 2)) * bsz (kP U)

/-- `INIT`'s block. -/
noncomputable def kA : ℕ := fx U (.iT 0) * bsz (kP U)

/-- `SUCCESS`'s block. -/
noncomputable def kZ : ℕ := fx U (.fw (S U) 0) * bsz (kP U)

/-- The complete reversible two-counter machine of input `n`. -/
noncomputable def kT2 (n : ℕ) : Machine := sweep2 (kN U n) (kM U n)

/-- The complete reversible three-counter machine of input `n`. -/
noncomputable def kT3 (n : ℕ) : Machine := sweep3 (kN U n) (kA U) (kZ U) (kM U n)

variable {U} (hU0 : ∀ ι ∈ U, ¬ ι.Into 0) (n : ℕ)
include hU0

lemma kM_wf : (kM U n).WF := toTwo_wf (primesL_prime _) (bennett_wf U n hU0)

lemma kM_closed : (kM U n).Closed (kN U n) := toTwo_closed (bennett_closed U n hU0)

lemma kSim : BlockSim (bennett U n) (kM U n) (bsz (kP U)) (bd (kP U)) (NLabel (kP U)) (m U) := by
  have e : (kP U).length = m U := primesL_length _
  have h := blockSim_toTwo (P := kP U) (R := bennett U n) (primesL_prime _) (primesL_nodup _)
    (bennett_wf U n hU0) (by rw [e]; exact bennett_uses U n)
  exact e ▸ h

omit hU0 in
lemma one_label : NLabel (kP U) 1 := by
  refine ⟨one_pos, fun p hp h => ?_⟩
  exact (primesL_prime _ p hp).one_lt.ne' (Nat.dvd_one.mp h)

/-- The boundary configuration of `INIT` with clean counters. -/
noncomputable def kInit : FConf := bd (kP U) (fx U (.iT 0)) 0 1

lemma periodic_iff : Periodic 2 (kT2 U n) ↔ Stops U.step (0, input (n + 1)) := by
  have hs := kSim hU0 n
  constructor
  · intro hper
    by_contra hH
    refine sweep2_not_periodic (kM_wf hU0 n) toTwo_uses (kM_closed hU0 n) ?_ hper
    refine ⟨kA U, ?_, two (enc (kP U) 0 1) 0, low_two _ _, ?_, ?_⟩
    · exact Nat.mul_lt_mul_of_pos_right (init_lt U n) (by unfold bsz; positivity)
    · simp only [Flow.B, kA, kM, toTwo_bwd_none (bennett_bwd_init U n)]
    · exact hs.immortal (one_label) (bennett_immortal hU0 hH)
  · intro hH
    exact sweep2_periodic (kM_wf hU0 n) toTwo_uses (kM_closed hU0 n)
      fun q _ v hv => hs.mortal (kM_wf hU0 n) (bennett_wf U n hU0)
        (bennett_mortal hU0 hH) (q, v) hv

lemma hasPeriodic_iff :
    HasPeriodicConfig 3 (kT3 U n) ↔ Stops U.step (0, input (n + 1)) := by
  have hs := kSim hU0 n
  rw [kT3, kA, kZ, sweep3_hasPeriodic (kM_wf hU0 n) toTwo_uses (kM_closed hU0 n)
    (Nat.mul_lt_mul_of_pos_right (init_lt U n) (by unfold bsz; positivity))
    (toTwo_bwd_none (bennett_bwd_init U n)) (toTwo_fwd_stop (bennett_fwd_succ U n))
    fun q v hv => hs.not_periodic (bennett_uses U n) (bennett_not_periodic hU0) (q, v) hv]
  constructor
  · rintro ⟨v, hv, k, v', hk⟩
    rcases Nat.eq_zero_or_pos k with rfl | hk0
    · simp only [iter_zero, Option.some.injEq, Prod.mk.injEq] at hk
      have h := Nat.eq_of_mul_eq_mul_right (by unfold bsz; positivity) hk.1
      have := Lbl.ix_injective h
      cases this
    · obtain ⟨w, w', j, hj⟩ := hs.reach_back hv hk rfl hk0
      exact bennett_halts_of_reach hU0 hj
  · intro hH
    obtain ⟨k, v', hk⟩ := bennett_reach_of_halts hU0 hH
    obtain ⟨n', hn'⟩ := hs.reach (one_label) hk
    exact ⟨_, low_two _ _, n', _, hn'⟩

end machines

section primrec

variable (U : RProg)

lemma primrec_kN : Primrec (kN U) :=
  (Primrec.nat_mul.comp (Primrec.nat_add.comp (Primrec.const _)
    (Primrec.nat_mul.comp (Primrec.const 6) (Primrec.nat_add.comp Primrec.id (Primrec.const 2))))
    (Primrec.const _)).of_eq fun _ => rfl

lemma fPrimrec_kM : Flow.FPrimrec (kM U) := fPrimrec_toTwo (kP U) (fPrimrec_bennett U)

lemma primrec_kT2 : Primrec (kT2 U) :=
  (Primrec.pair (Primrec.nat_mul.comp (Primrec.const 2) (primrec_kN U))
    (primrec_sweepTable (fPrimrec_kM U) (Sweep.allPats 2) (primrec_kN U) (bF := fun _ => false)
      (bB := fun _ => false) (Primrec.const false) (Primrec.const false))).of_eq fun _ => rfl

lemma primrec_kT3 : Primrec (kT3 U) := by
  have hne : ∀ z : ℕ, Primrec fun x : ℕ × ℕ => decide (x.2 ≠ z) := fun z =>
    (Primrec.not.comp (Primrec.eq.decide.comp Primrec.snd (Primrec.const z))).of_eq
      fun x => by simp
  exact (Primrec.pair (Primrec.nat_mul.comp (Primrec.const 2) (primrec_kN U))
    (primrec_sweepTable (fPrimrec_kM U) (Sweep.allPats 3) (primrec_kN U) (hne (kZ U))
      (hne (kA U)))).of_eq fun _ => rfl

end primrec

/-- Kari and Ollinger's Theorem 3 over the promise class: no algorithm
decides whether a two-counter machine of `Promise 2` is periodic. The class
holds every complete reversible two-counter machine; the theorem is not stated
for those machines alone. -/
theorem ko3 : KO3 := by
  obtain ⟨U, hU0, hU⟩ := exists_halting_rm
  refine not_decidableOn_of_reduction (T := kT2 U) ?_
    (fun n => sweep2_promise (kM_wf hU0 n) toTwo_uses (kM_closed hU0 n))
    (fun n => (periodic_iff hU0 n).trans (hU n))
  exact primrec_kT2 U

/-- Kari and Ollinger's Theorem 6 over the promise class: no algorithm
decides whether a three-counter machine of `Promise 3` has a periodic
configuration. The class holds every complete reversible three-counter
machine; the theorem is not stated for those machines alone. -/
theorem ko6 : KO6 := by
  obtain ⟨U, hU0, hU⟩ := exists_halting_rm
  refine not_decidableOn_of_reduction (T := kT3 U) ?_
    (fun n => sweep3_promise (kM_wf hU0 n) toTwo_uses (kM_closed hU0 n))
    (fun n => (hasPeriodic_iff hU0 n).trans (hU n))
  exact primrec_kT3 U

end Collatz.CtCycleFiniteness
