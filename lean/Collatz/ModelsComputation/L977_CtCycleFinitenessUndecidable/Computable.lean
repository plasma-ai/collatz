import Collatz.ModelsComputation.L977_CtCycleFinitenessUndecidable.Reductions

/-!
# The compilers are computable

Part of the L977 fragment landing, in `namespace Collatz.CtCycleFiniteness`,
not a claim surface. Both compilers are primitive recursive maps from machine
tables to words (`primrec_compileB`, `primrec_compileC`), assembled from
Mathlib's list combinators.
-/

namespace Collatz.CtCycleFiniteness

open Primrec

lemma primrec_two_pow : Primrec fun n : ℕ => 2 ^ n := by
  have h : ∀ n : ℕ, (fun x => 2 * x)^[n] 1 = 2 ^ n := by
    intro n
    induction n with
    | zero => rfl
    | succ n ih => rw [Function.iterate_succ_apply', ih, pow_succ]; ring
  exact (Primrec.nat_iterate Primrec.id (Primrec.const 1)
    (Primrec.nat_mul.comp (Primrec.const 2) Primrec.snd).to₂).of_eq h

lemma primrec_src : Primrec Instr.src := Primrec.fst
lemma primrec_pat : Primrec Instr.pat := Primrec.fst.comp Primrec.snd
lemma primrec_ctr : Primrec Instr.ctr := Primrec.fst.comp (Primrec.snd.comp Primrec.snd)
lemma primrec_op : Primrec Instr.op :=
  Primrec.fst.comp (Primrec.snd.comp (Primrec.snd.comp Primrec.snd))
lemma primrec_tgt : Primrec Instr.tgt :=
  Primrec.snd.comp (Primrec.snd.comp (Primrec.snd.comp Primrec.snd))

lemma primrec_pick : Primrec fun x : List Instr × ℕ × List Bool => pick x.1 x.2.1 x.2.2 := by
  have hp : Primrec₂ fun (x : List Instr × ℕ × List Bool) (ι : Instr) =>
      (ι.src == x.2.1 && ι.pat == x.2.2) :=
    (Primrec.and.comp
      (Primrec.beq.comp (primrec_src.comp Primrec.snd) (Primrec.fst.comp (Primrec.snd.comp Primrec.fst)))
      (Primrec.beq.comp (primrec_pat.comp Primrec.snd)
        (Primrec.snd.comp (Primrec.snd.comp Primrec.fst)))).to₂.of_eq fun x ι => by
        rw [Bool.eq_iff_iff]; simp only [Bool.and_eq_true, beq_iff_eq]
  have hfind := Primrec.list_findIdx Primrec.fst hp
  exact ((Primrec.list_getD _).comp Primrec.fst hfind).of_eq fun _ => rfl

section mode

variable (P : List ℕ) (odd : Bool)

lemma primrec_eN : Primrec (eN odd) :=
  Primrec.nat_add.comp (Primrec.nat_mul.comp (Primrec.const _) Primrec.id) (Primrec.const _)

lemma primrec_patN : Primrec (patN P odd) := by
  have hpred : PrimrecPred fun x : ℕ × ℕ => eN odd x.1 % x.2 = 0 :=
    Primrec.eq.comp (Primrec.nat_mod.comp ((primrec_eN odd).comp Primrec.fst) Primrec.snd)
      (Primrec.const 0)
  have hdvd : Primrec₂ fun (r p : ℕ) => decide (p ∣ eN odd r) :=
    (hpred.decide.of_eq fun x => decide_eq_decide.mpr Nat.dvd_iff_mod_eq_zero.symm).to₂
  exact Primrec.list_map (Primrec.const P) hdvd

lemma primrec_mulP : Primrec (Instr.mulP P) := by
  have hc : PrimrecPred fun ι : Instr => ι.op = 2 := Primrec.eq.comp primrec_op (Primrec.const 2)
  exact (Primrec.ite hc ((Primrec.list_getD 1).comp (Primrec.const P) primrec_ctr)
    (Primrec.const 1)).of_eq fun _ => rfl

lemma primrec_divP : Primrec (Instr.divP P) := by
  have hc : PrimrecPred fun ι : Instr => ι.op = 0 := Primrec.eq.comp primrec_op (Primrec.const 0)
  exact (Primrec.ite hc ((Primrec.list_getD 1).comp (Primrec.const P) primrec_ctr)
    (Primrec.const 1)).of_eq fun _ => rfl

lemma primrec_branchN : Primrec₂ (branchN P odd) :=
  (Primrec.nat_div.comp
    (Primrec.nat_div.comp
      (Primrec.nat_mul.comp ((primrec_mulP P).comp Primrec.fst) ((primrec_eN odd).comp Primrec.snd))
      ((primrec_divP P).comp Primrec.fst))
    (Primrec.const _)).to₂

lemma primrec_modD : Primrec (modD P) :=
  Primrec.nat_div.comp (Primrec.nat_mul.comp (primrec_mulP P) (Primrec.const _)) (primrec_divP P)

/-- The letter of a state and residue, as a function of the modulus, the table,
the state and the residue. -/
lemma primrec_letter :
    Primrec fun x : ℕ × List Instr × ℕ × ℕ => letter P odd x.1 x.2.1 x.2.2.1 x.2.2.2 := by
  -- the selected instruction
  have hι : Primrec fun x : ℕ × List Instr × ℕ × ℕ =>
      pick x.2.1 x.2.2.1 (patN P odd x.2.2.2) :=
    primrec_pick.comp (Primrec.pair (Primrec.fst.comp Primrec.snd)
      (Primrec.pair (Primrec.fst.comp (Primrec.snd.comp Primrec.snd))
        ((primrec_patN P odd).comp (Primrec.snd.comp (Primrec.snd.comp Primrec.snd)))))
  have hMod : Primrec fun x : ℕ × List Instr × ℕ × ℕ => x.1 := Primrec.fst
  have hi : Primrec fun x : ℕ × List Instr × ℕ × ℕ => x.2.2.1 :=
    Primrec.fst.comp (Primrec.snd.comp Primrec.snd)
  have hr : Primrec fun x : ℕ × List Instr × ℕ × ℕ => x.2.2.2 :=
    Primrec.snd.comp (Primrec.snd.comp Primrec.snd)
  have h2 : ∀ {f : ℕ × List Instr × ℕ × ℕ → ℕ}, Primrec f →
      Primrec fun x => 2 * f x := fun hf => Primrec.nat_mul.comp (Primrec.const 2) hf
  refine (Primrec.pair
    (Primrec.nat_add.comp (h2 hi) (Primrec.nat_mul.comp hMod hr))
    (Primrec.pair (Primrec.nat_mul.comp hMod (Primrec.const _))
      (Primrec.pair
        (Primrec.nat_add.comp (Primrec.nat_add.comp (h2 (primrec_tgt.comp hι)) (Primrec.const 1))
          (Primrec.nat_mul.comp hMod ((primrec_branchN P odd).comp hι hr)))
        (Primrec.nat_mul.comp hMod ((primrec_modD P).comp hι))))).of_eq fun _ => rfl

lemma primrec_lettersA : Primrec fun x : ℕ × Machine => lettersA P odd x.1 x.2 := by
  have hinner : Primrec₂ fun (x : (ℕ × Machine) × ℕ) (r : ℕ) =>
      letter P odd x.1.1 x.1.2.2 x.2 r :=
    ((primrec_letter P odd).comp (Primrec.pair (Primrec.fst.comp (Primrec.fst.comp Primrec.fst))
      (Primrec.pair (Primrec.snd.comp (Primrec.snd.comp (Primrec.fst.comp Primrec.fst)))
        (Primrec.pair (Primrec.snd.comp Primrec.fst) Primrec.snd)))).to₂
  have houter : Primrec₂ fun (x : ℕ × Machine) (i : ℕ) =>
      (List.range P.prod).map fun r => letter P odd x.1 x.2.2 i r :=
    (Primrec.list_map (Primrec.const _) hinner).to₂
  exact (Primrec.list_flatMap (Primrec.list_range.comp (Primrec.fst.comp Primrec.snd))
    houter).of_eq fun _ => rfl

lemma primrec_lettersB : Primrec fun x : ℕ × ℕ => lettersB x.1 x.2 := by
  have hg : Primrec₂ fun (x : ℕ × ℕ) (i : ℕ) => ((2 * i, x.1, 2 * i + 1, x.1) : Letter) :=
    (Primrec.pair (Primrec.nat_mul.comp (Primrec.const 2) Primrec.snd)
      (Primrec.pair (Primrec.fst.comp Primrec.fst)
        (Primrec.pair (Primrec.nat_add.comp (Primrec.nat_mul.comp (Primrec.const 2) Primrec.snd)
          (Primrec.const 1)) (Primrec.fst.comp Primrec.fst)))).to₂
  exact (Primrec.list_map (Primrec.list_range.comp Primrec.snd) hg).of_eq fun _ => rfl

lemma primrec_compileWith : Primrec fun x : ℕ × Machine => compileWith P odd x.1 x.2 :=
  (Primrec.list_append.comp (primrec_lettersA P odd)
    ((primrec_lettersB).comp (Primrec.pair Primrec.fst (Primrec.fst.comp Primrec.snd)))).of_eq
    fun _ => rfl

end mode

lemma primrec_compileB : Primrec compileB :=
  ((primrec_compileWith [2, 3] false).comp (Primrec.pair
    (primrec_two_pow.comp (Primrec.nat_add.comp Primrec.fst (Primrec.const 1))) Primrec.id)).of_eq
    fun _ => rfl

lemma primrec_pad : Primrec pad := by
  have hray : Primrec₂ fun (M : Machine) (d : ℕ) => rayInstrs (M.1 + d) := by
    have hq : Primrec fun x : Machine × ℕ => x.1.1 + x.2 :=
      Primrec.nat_add.comp (Primrec.fst.comp Primrec.fst) Primrec.snd
    have hu : Primrec₂ fun (x : Machine × ℕ) (u : List Bool) =>
        ((x.1.1 + x.2, u, 0, 2, x.1.1 + x.2) : Instr) :=
      (Primrec.pair (hq.comp Primrec.fst) (Primrec.pair Primrec.snd (Primrec.pair (Primrec.const 0)
        (Primrec.pair (Primrec.const 2) (hq.comp Primrec.fst))))).to₂
    exact (Primrec.list_map (Primrec.const pats3) hu).to₂
  have hs : Primrec fun M : Machine => 2 ^ M.1 := primrec_two_pow.comp Primrec.fst
  exact (Primrec.pair hs (Primrec.list_append.comp Primrec.snd
    (Primrec.list_flatMap (Primrec.list_range.comp (Primrec.nat_sub.comp hs Primrec.fst))
      hray))).of_eq fun _ => rfl

lemma primrec_compileC : Primrec compileC :=
  ((primrec_compileWith [3, 5, 7] true).comp (Primrec.pair
    (Primrec.nat_mul.comp (Primrec.const 2) (Primrec.fst.comp primrec_pad)) primrec_pad)).of_eq
    fun _ => rfl

end Collatz.CtCycleFiniteness
