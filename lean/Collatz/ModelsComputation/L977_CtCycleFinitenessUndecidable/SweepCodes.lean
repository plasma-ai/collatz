import Collatz.ModelsComputation.L977_CtCycleFinitenessUndecidable.SweepTables
import Collatz.ModelsComputation.L977_CtCycleFinitenessUndecidable.FlowCodes

/-!
# Sweep tables are primitive recursive in the flowchart's codes

Part of the L977 fragment landing, in `namespace Collatz.CtCycleFiniteness`,
not a claim surface. A cell of a sweep table is a function of the codes of
its state's instruction and annotation and of the instructions of the
predecessors the annotation names (`Flow.cell_eq_cellC`). So for a family of
flowcharts with primitive recursive codes (`Flow.FPrimrec`) the sweep tables
are primitive recursive in the index (`primrec_sweepTable`).
-/

namespace Collatz.CtCycleFiniteness

open Sweep

/-- `Flow.fwdAct` read from the code of the instruction. -/
def fwdActC (f : Quad) (u : List Bool) : Option (ℕ × ℕ × ℕ) :=
  if f.1 = 0 then some (f.2.1, 2, f.2.2.1)
  else if f.1 = 1 then (if posL u f.2.1 then some (f.2.1, 0, f.2.2.1) else none)
  else if f.1 = 2 then some (f.2.1, 1, if posL u f.2.1 then f.2.2.2 else f.2.2.1)
  else none

/-- `Flow.undoAct` read from the code of the predecessor's instruction. -/
def undoActC (f : Quad) (s t : ℕ) (u : List Bool) : Option (ℕ × ℕ × ℕ) :=
  if f.1 = 0 then (if posL u f.2.1 then some (f.2.1, 0, s) else none)
  else if f.1 = 1 then some (f.2.1, 2, s)
  else if f.1 = 2 then
    (if (!posL u f.2.1) = decide (t = f.2.2.1) then some (f.2.1, 1, s) else none)
  else none

/-- `Flow.bwdAct` read from the code of the annotation and of the instructions
of the predecessors it names. -/
def bwdActC (b f₀ f₁ : Quad) (t : ℕ) (u : List Bool) : Option (ℕ × ℕ × ℕ) :=
  if b.1 = 0 then none
  else if b.1 = 1 then undoActC f₀ b.2.2.1 t u
  else if posL u b.2.1 then undoActC f₁ b.2.2.2 t u else undoActC f₀ b.2.2.1 t u

/-- `Flow.cellF` read from codes. -/
def cellFC (q : ℕ) (bf : Bool) (u : List Bool) (f : Quad) : Instr :=
  match fwdActC f u with
  | some (i, op, t) => (2 * q, u, i, op, 2 * t)
  | none => (2 * q, u, if bf then 2 else 0, if bf then 2 else 1, 2 * q + 1)

/-- `Flow.cellB` read from codes. -/
def cellBC (q : ℕ) (bb : Bool) (u : List Bool) (b f₀ f₁ : Quad) : Instr :=
  match bwdActC b f₀ f₁ q u with
  | some (i, op, s) => (2 * q + 1, u, i, op, 2 * s + 1)
  | none => (2 * q + 1, u, if bb then 2 else 0, if bb then 2 else 1, 2 * q)

namespace Flow

variable (M : Flow)

lemma fwdAct_eq_C (q : ℕ) (u : List Bool) : M.fwdAct q (posL u) = fwdActC (M.fwd q).code u := by
  unfold fwdAct fwdActC
  cases M.fwd q <;> rfl

lemma undoAct_eq_C (s t : ℕ) (u : List Bool) :
    M.undoAct s t (posL u) = undoActC (M.fwd s).code s t u := by
  unfold undoAct undoActC
  cases M.fwd s <;> rfl

/-- The codes a backward step reads: the annotation and the instructions of
the two predecessors it may name. -/
def bwdCodes (q : ℕ) : Quad × Quad × Quad :=
  ((M.bwd q).code, (M.fwd (M.bwd q).code.2.2.1).code, (M.fwd (M.bwd q).code.2.2.2).code)

lemma bwdAct_eq_C (q : ℕ) (u : List Bool) :
    M.bwdAct q (posL u) =
      bwdActC (M.bwdCodes q).1 (M.bwdCodes q).2.1 (M.bwdCodes q).2.2 q u := by
  unfold bwdAct bwdActC bwdCodes
  cases M.bwd q <;> simp only [Bwd.code, undoAct_eq_C] <;> rfl

lemma cellF_eq_C (q : ℕ) (bf : Bool) (u : List Bool) :
    M.cellF q bf u = cellFC q bf u (M.fwd q).code := by
  unfold cellF cellFC
  rw [fwdAct_eq_C]
  rcases fwdActC (M.fwd q).code u with _ | ⟨i, op, t⟩ <;> rfl

lemma cellB_eq_C (q : ℕ) (bb : Bool) (u : List Bool) :
    M.cellB q bb u =
      cellBC q bb u (M.bwdCodes q).1 (M.bwdCodes q).2.1 (M.bwdCodes q).2.2 := by
  unfold cellB cellBC
  rw [bwdAct_eq_C]
  rcases bwdActC (M.bwdCodes q).1 (M.bwdCodes q).2.1 (M.bwdCodes q).2.2 q u with
    _ | ⟨i, op, s⟩ <;> rfl

end Flow

section primrec

open Primrec

private lemma primrec_posL : Primrec₂ posL := (list_getD false).of_eq fun _ _ => rfl

lemma primrec_fwdActC : Primrec₂ fwdActC := by
  have hf : Primrec fun x : Quad × List Bool => x.1 := fst
  have hu : Primrec fun x : Quad × List Bool => x.2 := snd
  have h1 : Primrec fun x : Quad × List Bool => x.1.1 := fst.comp hf
  have h2 : Primrec fun x : Quad × List Bool => x.1.2.1 := fst.comp (snd.comp hf)
  have h3 : Primrec fun x : Quad × List Bool => x.1.2.2.1 := fst.comp (snd.comp (snd.comp hf))
  have h4 : Primrec fun x : Quad × List Bool => x.1.2.2.2 := snd.comp (snd.comp (snd.comp hf))
  have hp : PrimrecPred fun x : Quad × List Bool => posL x.2 x.1.2.1 = true :=
    Primrec.eq.comp (primrec_posL.comp hu h2) (const true)
  refine Primrec₂.mk ?_
  refine (ite (Primrec.eq.comp h1 (const 0)) (option_some.comp (pair h2 (pair (const 2) h3)))
    (ite (Primrec.eq.comp h1 (const 1))
      (ite hp (option_some.comp (pair h2 (pair (const 0) h3))) (const none))
      (ite (Primrec.eq.comp h1 (const 2))
        (option_some.comp (pair h2 (pair (const 1) (ite hp h4 h3))))
        (const none)))).of_eq fun x => ?_
  simp only [fwdActC]

lemma primrec_undoActC :
    Primrec fun x : Quad × ℕ × ℕ × List Bool => undoActC x.1 x.2.1 x.2.2.1 x.2.2.2 := by
  have hf : Primrec fun x : Quad × ℕ × ℕ × List Bool => x.1 := fst
  have hs : Primrec fun x : Quad × ℕ × ℕ × List Bool => x.2.1 := fst.comp snd
  have ht : Primrec fun x : Quad × ℕ × ℕ × List Bool => x.2.2.1 := fst.comp (snd.comp snd)
  have hu : Primrec fun x : Quad × ℕ × ℕ × List Bool => x.2.2.2 := snd.comp (snd.comp snd)
  have h1 : Primrec fun x : Quad × ℕ × ℕ × List Bool => x.1.1 := fst.comp hf
  have h2 : Primrec fun x : Quad × ℕ × ℕ × List Bool => x.1.2.1 := fst.comp (snd.comp hf)
  have h3 : Primrec fun x : Quad × ℕ × ℕ × List Bool => x.1.2.2.1 :=
    fst.comp (snd.comp (snd.comp hf))
  have hpos : Primrec fun x : Quad × ℕ × ℕ × List Bool => posL x.2.2.2 x.1.2.1 :=
    primrec_posL.comp hu h2
  refine (ite (Primrec.eq.comp h1 (const 0))
    (ite (Primrec.eq.comp hpos (const true)) (option_some.comp (pair h2 (pair (const 0) hs)))
      (const none))
    (ite (Primrec.eq.comp h1 (const 1)) (option_some.comp (pair h2 (pair (const 2) hs)))
      (ite (Primrec.eq.comp h1 (const 2))
        (ite (Primrec.eq.comp (Primrec.not.comp hpos) (Primrec.eq.decide.comp ht h3))
          (option_some.comp (pair h2 (pair (const 1) hs))) (const none))
        (const none)))).of_eq fun x => ?_
  simp only [undoActC]

lemma primrec_bwdActC :
    Primrec fun x : (Quad × Quad × Quad) × ℕ × List Bool => bwdActC x.1.1 x.1.2.1 x.1.2.2 x.2.1 x.2.2 := by
  have hb : Primrec fun x : (Quad × Quad × Quad) × ℕ × List Bool => x.1.1 := fst.comp fst
  have hf₀ : Primrec fun x : (Quad × Quad × Quad) × ℕ × List Bool => x.1.2.1 :=
    fst.comp (snd.comp fst)
  have hf₁ : Primrec fun x : (Quad × Quad × Quad) × ℕ × List Bool => x.1.2.2 :=
    snd.comp (snd.comp fst)
  have ht : Primrec fun x : (Quad × Quad × Quad) × ℕ × List Bool => x.2.1 := fst.comp snd
  have hu : Primrec fun x : (Quad × Quad × Quad) × ℕ × List Bool => x.2.2 := snd.comp snd
  have h1 := fst.comp hb
  have h2 := fst.comp (snd.comp hb)
  have h3 := fst.comp (snd.comp (snd.comp hb))
  have h4 := snd.comp (snd.comp (snd.comp hb))
  refine (ite (Primrec.eq.comp h1 (const 0)) (const none)
    (ite (Primrec.eq.comp h1 (const 1)) (primrec_undoActC.comp (pair hf₀ (pair h3 (pair ht hu))))
      (ite (Primrec.eq.comp (primrec_posL.comp hu h2) (const true))
        (primrec_undoActC.comp (pair hf₁ (pair h4 (pair ht hu))))
        (primrec_undoActC.comp (pair hf₀ (pair h3 (pair ht hu))))))).of_eq fun x => ?_
  simp only [bwdActC]

lemma primrec_cellFC :
    Primrec fun x : ℕ × Bool × List Bool × Quad => cellFC x.1 x.2.1 x.2.2.1 x.2.2.2 := by
  have hq : Primrec fun x : ℕ × Bool × List Bool × Quad => x.1 := fst
  have hb : Primrec fun x : ℕ × Bool × List Bool × Quad => x.2.1 := fst.comp snd
  have hu : Primrec fun x : ℕ × Bool × List Bool × Quad => x.2.2.1 := fst.comp (snd.comp snd)
  have hf : Primrec fun x : ℕ × Bool × List Bool × Quad => x.2.2.2 := snd.comp (snd.comp snd)
  have h2q : Primrec fun x : ℕ × Bool × List Bool × Quad => 2 * x.1 := nat_mul.comp (const 2) hq
  have hbb : PrimrecPred fun x : ℕ × Bool × List Bool × Quad => x.2.1 = true :=
    Primrec.eq.comp hb (const true)
  refine (option_casesOn (primrec_fwdActC.comp hf hu)
    (pair h2q (pair hu (pair (ite hbb (const 2) (const 0))
      (pair (ite hbb (const 2) (const 1)) (succ.comp h2q)))))
    (pair (h2q.comp fst) (pair (hu.comp fst) (pair (fst.comp snd)
      (pair (fst.comp (snd.comp snd)) (nat_mul.comp (const 2) (snd.comp (snd.comp snd))))))).to₂
    ).of_eq fun x => ?_
  simp only [cellFC]
  rcases fwdActC x.2.2.2 x.2.2.1 with _ | ⟨i, op, t⟩ <;> rfl

lemma primrec_cellBC :
    Primrec fun x : ℕ × Bool × List Bool × Quad × Quad × Quad =>
      cellBC x.1 x.2.1 x.2.2.1 x.2.2.2.1 x.2.2.2.2.1 x.2.2.2.2.2 := by
  have hq : Primrec fun x : ℕ × Bool × List Bool × Quad × Quad × Quad => x.1 := fst
  have hb : Primrec fun x : ℕ × Bool × List Bool × Quad × Quad × Quad => x.2.1 := fst.comp snd
  have hu : Primrec fun x : ℕ × Bool × List Bool × Quad × Quad × Quad => x.2.2.1 :=
    fst.comp (snd.comp snd)
  have hc : Primrec fun x : ℕ × Bool × List Bool × Quad × Quad × Quad => x.2.2.2 :=
    snd.comp (snd.comp snd)
  have h2q := nat_mul.comp (const 2) hq
  have hbb : PrimrecPred fun x : ℕ × Bool × List Bool × Quad × Quad × Quad => x.2.1 = true :=
    Primrec.eq.comp hb (const true)
  refine (option_casesOn (primrec_bwdActC.comp (pair hc (pair hq hu)))
    (pair (succ.comp h2q) (pair hu (pair (ite hbb (const 2) (const 0))
      (pair (ite hbb (const 2) (const 1)) h2q))))
    (pair ((succ.comp h2q).comp fst) (pair (hu.comp fst) (pair (fst.comp snd)
      (pair (fst.comp (snd.comp snd))
        (succ.comp (nat_mul.comp (const 2) (snd.comp (snd.comp snd)))))))).to₂).of_eq fun x => ?_
  simp only [cellBC]
  rcases bwdActC x.2.2.2.1 x.2.2.2.2.1 x.2.2.2.2.2 x.1 x.2.2.1 with _ | ⟨i, op, s⟩ <;> rfl

/-- The cells of a family of flowcharts with primitive recursive codes are
primitive recursive in the index and the state. -/
theorem primrec_cell {M : ℕ → Flow} (hM : Flow.FPrimrec M) (pats : List (List Bool))
    {bF bB : ℕ × ℕ → Bool} (hbF : Primrec bF) (hbB : Primrec bB) :
    Primrec fun x : ℕ × ℕ => (M x.1).cell pats (bF x) (bB x) x.2 := by
  have hf : Primrec fun x : ℕ × ℕ => ((M x.1).fwd x.2).code := hM.1
  have hb : Primrec fun x : ℕ × ℕ => ((M x.1).bwd x.2).code := hM.2
  have hf₀ : Primrec fun x : ℕ × ℕ => ((M x.1).fwd ((M x.1).bwd x.2).code.2.2.1).code :=
    hM.1.comp (pair fst (fst.comp (snd.comp (snd.comp hb))))
  have hf₁ : Primrec fun x : ℕ × ℕ => ((M x.1).fwd ((M x.1).bwd x.2).code.2.2.2).code :=
    hM.1.comp (pair fst (snd.comp (snd.comp (snd.comp hb))))
  have hF : Primrec₂ fun (x : ℕ × ℕ) (u : List Bool) => (M x.1).cellF x.2 (bF x) u :=
    (primrec_cellFC.comp (pair (snd.comp fst) (pair (hbF.comp fst) (pair snd (hf.comp fst))))).of_eq
      fun _ => (Flow.cellF_eq_C _ _ _ _).symm
  have hB : Primrec₂ fun (x : ℕ × ℕ) (u : List Bool) => (M x.1).cellB x.2 (bB x) u :=
    (primrec_cellBC.comp (pair (snd.comp fst) (pair (hbB.comp fst) (pair snd
      (pair (hb.comp fst) (pair (hf₀.comp fst) (hf₁.comp fst))))))).of_eq
      fun _ => (Flow.cellB_eq_C _ _ _ _).symm
  exact list_flatMap (const pats)
    (list_cons.comp₂ hF (list_cons.comp₂ hB (Primrec₂.const []))).to₂

/-- Sweep tables of a family of flowcharts with primitive recursive codes and
a primitive recursive number of states are primitive recursive. -/
theorem primrec_sweepTable {M : ℕ → Flow} (hM : Flow.FPrimrec M) (pats : List (List Bool))
    {N : ℕ → ℕ} (hN : Primrec N) {bF bB : ℕ × ℕ → Bool} (hbF : Primrec bF)
    (hbB : Primrec bB) :
    Primrec fun n => sweepTable pats (N n) (M n) (fun q => bF (n, q)) (fun q => bB (n, q)) :=
  list_flatMap (list_range.comp hN) (primrec_cell hM pats hbF hbB).to₂

end primrec

end Collatz.CtCycleFiniteness
