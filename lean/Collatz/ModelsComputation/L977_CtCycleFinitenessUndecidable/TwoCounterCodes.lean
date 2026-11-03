import Collatz.ModelsComputation.L977_CtCycleFinitenessUndecidable.TwoCounterWF
import Collatz.ModelsComputation.L977_CtCycleFinitenessUndecidable.FlowCodes

/-!
# The two-counter compiler is primitive recursive

Part of the L977 fragment landing, in `namespace Collatz.CtCycleFiniteness`,
not a claim surface. The code of an instruction or annotation of
`toTwo P R` at a state is a fixed function of the state and of the codes of a
few instructions and annotations of `R`: those of the state's block, of the
targets of its instruction and of the predecessors in its annotation
(`fwd_code`, `bwd_code`). Those functions (`fwdQ`, `bwdQ`) are primitive
recursive, a case split over the 34 kinds of local state, so a family of
flowcharts with primitive recursive codes compiles to one
(`fPrimrec_toTwo`).
-/

namespace Collatz.CtCycleFiniteness

namespace TwoCodes

variable (P : List ℕ)

/-- The context of a local state: block, remainder index and four codes. -/
abbrev Ctx := ℕ × ℕ × Quad × Quad × Quad × Quad

/-- The state of local state `tag + 34 · c` in the block of `q`. -/
def sQ (q tag c : ℕ) : ℕ := q * bsz P + (tag + 34 * c)

/-- `port` from the code of the target's annotation. -/
def portQ (t q : ℕ) (b : Quad) : ℕ :=
  if b.1 = 2 then (if q = b.2.2.1 then sQ P t 23 0 else sQ P t 27 0) else sQ P t 0 0

/-- `exitSt` from the code of the source's instruction. -/
def exitQ (s t : ℕ) (f : Quad) : ℕ :=
  if f.1 = 0 then sQ P s 11 0
  else if f.1 = 1 then sQ P s 14 0
  else if f.1 = 2 then (if t = f.2.2.1 then sQ P s 20 0 else sQ P s 17 0)
  else sQ P s 0 0

/-- The stop code. -/
abbrev stopQ : Quad := (3, 0, 0, 0)

/-- The code of the forward instruction of local state kind `k`. -/
def caseF (k : ℕ) (x : Ctx) : Quad :=
  match k with
  | 0 => if x.2.2.1.1 = 3 then stopQ else (2, 0, sQ P x.1 2 0, sQ P x.1 1 0)
  | 1 =>
    if x.2.2.1.1 = 0 then (2, 1, sQ P x.1 8 0, sQ P x.1 3 0)
    else if x.2.2.1.1 = 3 then stopQ else (2, 1, sQ P x.1 4 0, sQ P x.1 3 0)
  | 4 =>
    if (x.2.2.1.1 = 1 ∨ x.2.2.1.1 = 2) ∧ x.2.1 < pp P x.2.2.1.2.1 then
      (2, 0, if x.2.1 = 0 then (if x.2.2.1.1 = 1 then sQ P x.1 14 0 else sQ P x.1 17 0)
        else (if x.2.2.1.1 = 1 then sQ P x.1 7 x.2.1 else sQ P x.1 20 x.2.1), sQ P x.1 5 x.2.1)
    else stopQ
  | 5 =>
    if (x.2.2.1.1 = 1 ∨ x.2.2.1.1 = 2) ∧ x.2.1 < pp P x.2.2.1.2.1 then
      (1, 0, if x.2.1 + 1 < pp P x.2.2.1.2.1 then sQ P x.1 4 (x.2.1 + 1) else sQ P x.1 6 0, 0)
    else stopQ
  | 6 => if x.2.2.1.1 = 1 ∨ x.2.2.1.1 = 2 then (0, 1, sQ P x.1 4 0, 0) else stopQ
  | 8 => if x.2.2.1.1 = 0 then (2, 0, sQ P x.1 11 0, sQ P x.1 9 0) else stopQ
  | 9 => if x.2.2.1.1 = 0 then (1, 0, sQ P x.1 10 0, 0) else stopQ
  | 10 =>
    if x.2.2.1.1 = 0 ∧ x.2.1 < pp P x.2.2.1.2.1 then
      (0, 1, if x.2.1 + 1 < pp P x.2.2.1.2.1 then sQ P x.1 10 (x.2.1 + 1) else sQ P x.1 8 0, 0)
    else stopQ
  | 11 =>
    if x.2.2.1.1 = 0 then (2, 1, portQ P x.2.2.1.2.2.1 x.1 x.2.2.2.2.1, sQ P x.1 12 0)
    else stopQ
  | 12 => if x.2.2.1.1 = 0 then (1, 1, sQ P x.1 13 0, 0) else stopQ
  | 13 => if x.2.2.1.1 = 0 then (0, 0, sQ P x.1 11 0, 0) else stopQ
  | 14 =>
    if x.2.2.1.1 = 1 then (2, 1, portQ P x.2.2.1.2.2.1 x.1 x.2.2.2.2.1, sQ P x.1 15 0)
    else stopQ
  | 15 => if x.2.2.1.1 = 1 then (1, 1, sQ P x.1 16 0, 0) else stopQ
  | 16 => if x.2.2.1.1 = 1 then (0, 0, sQ P x.1 14 0, 0) else stopQ
  | 17 =>
    if x.2.2.1.1 = 2 then
      (if x.2.1 = 0 then (2, 1, portQ P x.2.2.1.2.2.2 x.1 x.2.2.2.2.2, sQ P x.1 18 0)
        else if x.2.1 < pp P x.2.2.1.2.1 then (0, 0, sQ P x.1 17 (x.2.1 - 1), 0) else stopQ)
    else stopQ
  | 18 => if x.2.2.1.1 = 2 then (1, 1, sQ P x.1 19 0, 0) else stopQ
  | 19 => if x.2.2.1.1 = 2 then (0, 0, sQ P x.1 17 (pp P x.2.2.1.2.1 - 1), 0) else stopQ
  | 20 =>
    if x.2.2.1.1 = 2 then
      (if x.2.1 = 0 then (2, 1, portQ P x.2.2.1.2.2.1 x.1 x.2.2.2.2.1, sQ P x.1 21 0)
        else if x.2.1 < pp P x.2.2.1.2.1 then (0, 0, sQ P x.1 20 (x.2.1 - 1), 0) else stopQ)
    else stopQ
  | 21 => if x.2.2.1.1 = 2 then (1, 1, sQ P x.1 22 0, 0) else stopQ
  | 22 => if x.2.2.1.1 = 2 then (0, 0, sQ P x.1 20 (pp P x.2.2.1.2.1 - 1), 0) else stopQ
  | 23 =>
    if x.2.2.2.1.1 = 2 ∧ x.2.1 < pp P x.2.2.2.1.2.1 then
      (2, 0, if x.2.1 = 0 then sQ P x.1 26 0 else sQ P x.1 31 x.2.1, sQ P x.1 24 x.2.1)
    else stopQ
  | 24 =>
    if x.2.2.2.1.1 = 2 ∧ x.2.1 < pp P x.2.2.2.1.2.1 then
      (1, 0, if x.2.1 + 1 < pp P x.2.2.2.1.2.1 then sQ P x.1 23 (x.2.1 + 1) else sQ P x.1 25 0, 0)
    else stopQ
  | 25 => if x.2.2.2.1.1 = 2 then (0, 1, sQ P x.1 23 0, 0) else stopQ
  | 27 =>
    if x.2.2.2.1.1 = 2 ∧ x.2.1 < pp P x.2.2.2.1.2.1 then
      (2, 0, if x.2.1 = 0 then sQ P x.1 31 0 else sQ P x.1 30 x.2.1, sQ P x.1 28 x.2.1)
    else stopQ
  | 28 =>
    if x.2.2.2.1.1 = 2 ∧ x.2.1 < pp P x.2.2.2.1.2.1 then
      (1, 0, if x.2.1 + 1 < pp P x.2.2.2.1.2.1 then sQ P x.1 27 (x.2.1 + 1) else sQ P x.1 29 0, 0)
    else stopQ
  | 29 => if x.2.2.2.1.1 = 2 then (0, 1, sQ P x.1 27 0, 0) else stopQ
  | 31 =>
    if x.2.2.2.1.1 = 2 ∧ x.2.1 < pp P x.2.2.2.1.2.1 then
      (if x.2.1 = 0 then (2, 1, sQ P x.1 0 0, sQ P x.1 32 0)
        else (0, 0, sQ P x.1 31 (x.2.1 - 1), 0))
    else stopQ
  | 32 => if x.2.2.2.1.1 = 2 then (1, 1, sQ P x.1 33 0, 0) else stopQ
  | 33 => if x.2.2.2.1.1 = 2 then (0, 0, sQ P x.1 31 (pp P x.2.2.2.1.2.1 - 1), 0) else stopQ
  | _ => stopQ

/-- The code of the backward annotation of local state kind `k`. -/
def caseB (k : ℕ) (x : Ctx) : Quad :=
  match k with
  | 0 =>
    if x.2.2.2.1.1 = 0 then (0, 0, 0, 0)
    else if x.2.2.2.1.1 = 1 then (1, 0, exitQ P x.2.2.2.1.2.2.1 x.1 x.2.2.2.2.1, 0)
    else (1, 0, sQ P x.1 31 0, 0)
  | 1 => if x.2.2.1.1 = 3 then (0, 0, 0, 0) else (1, 0, sQ P x.1 0 0, 0)
  | 2 => if x.2.2.1.1 = 3 then (0, 0, 0, 0) else (1, 0, sQ P x.1 0 0, 0)
  | 3 => if x.2.2.1.1 = 3 then (0, 0, 0, 0) else (1, 0, sQ P x.1 1 0, 0)
  | 4 =>
    if (x.2.2.1.1 = 1 ∨ x.2.2.1.1 = 2) ∧ x.2.1 < pp P x.2.2.1.2.1 then
      (if x.2.1 = 0 then (2, 1, sQ P x.1 1 0, sQ P x.1 6 0) else (1, 0, sQ P x.1 5 (x.2.1 - 1), 0))
    else (0, 0, 0, 0)
  | 5 =>
    if (x.2.2.1.1 = 1 ∨ x.2.2.1.1 = 2) ∧ x.2.1 < pp P x.2.2.1.2.1 then
      (1, 0, sQ P x.1 4 x.2.1, 0)
    else (0, 0, 0, 0)
  | 6 =>
    if x.2.2.1.1 = 1 ∨ x.2.2.1.1 = 2 then (1, 0, sQ P x.1 5 (pp P x.2.2.1.2.1 - 1), 0)
    else (0, 0, 0, 0)
  | 7 =>
    if x.2.2.1.1 = 1 ∧ 0 < x.2.1 ∧ x.2.1 < pp P x.2.2.1.2.1 then (1, 0, sQ P x.1 4 x.2.1, 0)
    else (0, 0, 0, 0)
  | 8 =>
    if x.2.2.1.1 = 0 then (2, 1, sQ P x.1 1 0, sQ P x.1 10 (pp P x.2.2.1.2.1 - 1))
    else (0, 0, 0, 0)
  | 9 => if x.2.2.1.1 = 0 then (1, 0, sQ P x.1 8 0, 0) else (0, 0, 0, 0)
  | 10 =>
    if x.2.2.1.1 = 0 ∧ x.2.1 < pp P x.2.2.1.2.1 then
      (if x.2.1 = 0 then (1, 0, sQ P x.1 9 0, 0) else (1, 0, sQ P x.1 10 (x.2.1 - 1), 0))
    else (0, 0, 0, 0)
  | 11 => if x.2.2.1.1 = 0 then (2, 0, sQ P x.1 8 0, sQ P x.1 13 0) else (0, 0, 0, 0)
  | 12 => if x.2.2.1.1 = 0 then (1, 0, sQ P x.1 11 0, 0) else (0, 0, 0, 0)
  | 13 => if x.2.2.1.1 = 0 then (1, 0, sQ P x.1 12 0, 0) else (0, 0, 0, 0)
  | 14 => if x.2.2.1.1 = 1 then (2, 0, sQ P x.1 4 0, sQ P x.1 16 0) else (0, 0, 0, 0)
  | 15 => if x.2.2.1.1 = 1 then (1, 0, sQ P x.1 14 0, 0) else (0, 0, 0, 0)
  | 16 => if x.2.2.1.1 = 1 then (1, 0, sQ P x.1 15 0, 0) else (0, 0, 0, 0)
  | 17 =>
    if x.2.2.1.1 = 2 ∧ x.2.1 < pp P x.2.2.1.2.1 then
      (if x.2.1 = 0 then
        (2, 0, sQ P x.1 4 0,
          if x.2.1 + 1 < pp P x.2.2.1.2.1 then sQ P x.1 17 (x.2.1 + 1) else sQ P x.1 19 0)
      else
        (1, 0, if x.2.1 + 1 < pp P x.2.2.1.2.1 then sQ P x.1 17 (x.2.1 + 1) else sQ P x.1 19 0,
          0))
    else (0, 0, 0, 0)
  | 18 => if x.2.2.1.1 = 2 then (1, 0, sQ P x.1 17 0, 0) else (0, 0, 0, 0)
  | 19 => if x.2.2.1.1 = 2 then (1, 0, sQ P x.1 18 0, 0) else (0, 0, 0, 0)
  | 20 =>
    if x.2.2.1.1 = 2 ∧ x.2.1 < pp P x.2.2.1.2.1 then
      (if x.2.1 = 0 then
        (1, 0, if x.2.1 + 1 < pp P x.2.2.1.2.1 then sQ P x.1 20 (x.2.1 + 1) else sQ P x.1 22 0,
          0)
      else
        (2, 0, sQ P x.1 4 x.2.1,
          if x.2.1 + 1 < pp P x.2.2.1.2.1 then sQ P x.1 20 (x.2.1 + 1) else sQ P x.1 22 0))
    else (0, 0, 0, 0)
  | 21 => if x.2.2.1.1 = 2 then (1, 0, sQ P x.1 20 0, 0) else (0, 0, 0, 0)
  | 22 => if x.2.2.1.1 = 2 then (1, 0, sQ P x.1 21 0, 0) else (0, 0, 0, 0)
  | 23 =>
    if x.2.2.2.1.1 = 2 ∧ x.2.1 < pp P x.2.2.2.1.2.1 then
      (if x.2.1 = 0 then (2, 1, exitQ P x.2.2.2.1.2.2.1 x.1 x.2.2.2.2.1, sQ P x.1 25 0)
        else (1, 0, sQ P x.1 24 (x.2.1 - 1), 0))
    else (0, 0, 0, 0)
  | 24 =>
    if x.2.2.2.1.1 = 2 ∧ x.2.1 < pp P x.2.2.2.1.2.1 then (1, 0, sQ P x.1 23 x.2.1, 0)
    else (0, 0, 0, 0)
  | 25 =>
    if x.2.2.2.1.1 = 2 then (1, 0, sQ P x.1 24 (pp P x.2.2.2.1.2.1 - 1), 0) else (0, 0, 0, 0)
  | 26 => if x.2.2.2.1.1 = 2 then (1, 0, sQ P x.1 23 0, 0) else (0, 0, 0, 0)
  | 27 =>
    if x.2.2.2.1.1 = 2 ∧ x.2.1 < pp P x.2.2.2.1.2.1 then
      (if x.2.1 = 0 then (2, 1, exitQ P x.2.2.2.1.2.2.2 x.1 x.2.2.2.2.2, sQ P x.1 29 0)
        else (1, 0, sQ P x.1 28 (x.2.1 - 1), 0))
    else (0, 0, 0, 0)
  | 28 =>
    if x.2.2.2.1.1 = 2 ∧ x.2.1 < pp P x.2.2.2.1.2.1 then (1, 0, sQ P x.1 27 x.2.1, 0)
    else (0, 0, 0, 0)
  | 29 =>
    if x.2.2.2.1.1 = 2 then (1, 0, sQ P x.1 28 (pp P x.2.2.2.1.2.1 - 1), 0) else (0, 0, 0, 0)
  | 30 =>
    if x.2.2.2.1.1 = 2 ∧ 0 < x.2.1 ∧ x.2.1 < pp P x.2.2.2.1.2.1 then (1, 0, sQ P x.1 27 x.2.1, 0)
    else (0, 0, 0, 0)
  | 31 =>
    if x.2.2.2.1.1 = 2 ∧ x.2.1 < pp P x.2.2.2.1.2.1 then
      (2, 0, if x.2.1 = 0 then sQ P x.1 27 0 else sQ P x.1 23 x.2.1,
        if x.2.1 + 1 < pp P x.2.2.2.1.2.1 then sQ P x.1 31 (x.2.1 + 1) else sQ P x.1 33 0)
    else (0, 0, 0, 0)
  | 32 => if x.2.2.2.1.1 = 2 then (1, 0, sQ P x.1 31 0, 0) else (0, 0, 0, 0)
  | 33 => if x.2.2.2.1.1 = 2 then (1, 0, sQ P x.1 32 0, 0) else (0, 0, 0, 0)
  | _ => (0, 0, 0, 0)

/-- A local code decodes. -/
def ValidQ (m : ℕ) : Prop :=
  m % 34 = 4 ∨ m % 34 = 5 ∨ m % 34 = 7 ∨ m % 34 = 10 ∨ m % 34 = 17 ∨ m % 34 = 20 ∨
    m % 34 = 23 ∨ m % 34 = 24 ∨ m % 34 = 27 ∨ m % 34 = 28 ∨ m % 34 = 30 ∨ m % 34 = 31 ∨
    m / 34 = 0

instance (m : ℕ) : Decidable (ValidQ m) := by unfold ValidQ; infer_instance

/-- The code of the forward instruction of a state of `toTwo`. -/
def fwdQ (s : ℕ) (f b b₀ b₁ : Quad) : Quad :=
  if ValidQ (s % bsz P) then
    caseF P (s % bsz P % 34) (s / bsz P, s % bsz P / 34, f, b, b₀, b₁)
  else stopQ

/-- The code of the backward annotation of a state of `toTwo`. -/
def bwdQ (s : ℕ) (f b f₀ f₁ : Quad) : Quad :=
  if ValidQ (s % bsz P) then
    caseB P (s % bsz P % 34) (s / bsz P, s % bsz P / 34, f, b, f₀, f₁)
  else (0, 0, 0, 0)

variable {P} {R : Flow}

lemma st_eq_sQ (q : ℕ) (l : Loc) : st P q l = sQ P q l.tag l.idx := rfl

lemma port_eq_Q (t q : ℕ) : port P R t q = portQ P t q (R.bwd t).code := by
  unfold port portQ
  cases R.bwd t <;> simp [Bwd.code, st_eq_sQ, Loc.tag, Loc.idx]
  split <;> simp_all

lemma exitSt_eq_Q (s t : ℕ) : exitSt P R s t = exitQ P s t (R.fwd s).code := by
  unfold exitSt exitQ
  cases R.fwd s <;> simp [Fwd.code, st_eq_sQ, Loc.tag, Loc.idx]
  split <;> simp_all

set_option maxHeartbeats 4000000 in
lemma fwdA_code (q : ℕ) (l : Loc) : (fwdA P R q l).code = caseF P l.tag
    (q, l.idx, (R.fwd q).code, (R.bwd q).code, (R.bwd (R.fwd q).code.2.2.1).code,
      (R.bwd (R.fwd q).code.2.2.2).code) := by
  cases hf : R.fwd q <;> cases hb : R.bwd q <;> cases l <;>
    dsimp only [fwdA, caseF, Loc.tag, Loc.idx, Fwd.code, Bwd.code] <;>
    simp only [hf, hb, isInc, isDec, isTest, isDM, isJoin, fp, bp, Fwd.ctr,
      Bwd.ctr, Bwd.code, Loc.tag, Loc.idx, st_eq_sQ, port_eq_Q] <;>
    (try split_ifs) <;> simp_all

set_option maxHeartbeats 4000000 in
lemma bwdA_code (q : ℕ) (l : Loc) : (bwdA P R q l).code = caseB P l.tag
    (q, l.idx, (R.fwd q).code, (R.bwd q).code, (R.fwd (R.bwd q).code.2.2.1).code,
      (R.fwd (R.bwd q).code.2.2.2).code) := by
  cases hf : R.fwd q <;> cases hb : R.bwd q <;> cases l <;>
    dsimp only [bwdA, caseB, Loc.tag, Loc.idx, Fwd.code, Bwd.code] <;>
    simp only [hf, hb, isInc, isDec, isTest, isDM, isJoin, fp, bp, fPos, bPos,
      Fwd.ctr, Bwd.ctr, Fwd.code, Loc.tag, Loc.idx, st_eq_sQ, exitSt_eq_Q] <;>
    (try split_ifs) <;> simp_all

lemma validQ_of_ofCode {m : ℕ} {l : Loc} (h : Loc.ofCode m = some l) : ValidQ m := by
  rw [← Loc.code_of_ofCode h]
  cases l <;> simp [ValidQ, Loc.code, Loc.tag, Loc.idx]

lemma not_validQ_of_ofCode {m : ℕ} (h : Loc.ofCode m = none) : ¬ ValidQ m := by
  intro hv
  unfold Loc.ofCode at h
  unfold ValidQ at hv
  have := Nat.mod_lt m (show 0 < 34 by norm_num)
  generalize m % 34 = r at *
  interval_cases r <;> simp_all <;> omega

/-- The code of a forward instruction of `toTwo P R`. -/
lemma fwd_code (s : ℕ) : ((toTwo P R).fwd s).code = fwdQ P s (R.fwd (s / bsz P)).code
    (R.bwd (s / bsz P)).code (R.bwd (R.fwd (s / bsz P)).code.2.2.1).code
    (R.bwd (R.fwd (s / bsz P)).code.2.2.2).code := by
  simp only [toTwo, fwdQ]
  cases h : Loc.ofCode (s % bsz P) with
  | none => simp [not_validQ_of_ofCode h, Fwd.code]
  | some l =>
    have hc := Loc.code_of_ofCode h
    simp only [validQ_of_ofCode h, ↓reduceIte]
    simp only [← hc, l.code_mod, l.code_div]
    exact fwdA_code _ l

/-- The code of a backward annotation of `toTwo P R`. -/
lemma bwd_code (s : ℕ) : ((toTwo P R).bwd s).code = bwdQ P s (R.fwd (s / bsz P)).code
    (R.bwd (s / bsz P)).code (R.fwd (R.bwd (s / bsz P)).code.2.2.1).code
    (R.fwd (R.bwd (s / bsz P)).code.2.2.2).code := by
  simp only [toTwo, bwdQ]
  cases h : Loc.ofCode (s % bsz P) with
  | none => simp [not_validQ_of_ofCode h, Bwd.code]
  | some l =>
    have hc := Loc.code_of_ofCode h
    simp only [validQ_of_ofCode h, ↓reduceIte]
    simp only [← hc, l.code_mod, l.code_div]
    exact bwdA_code _ l

section primrec

open Primrec

variable {α : Type*} [Primcodable α]

/-- Selecting one of finitely many primitive recursive functions by index is
primitive recursive. -/
lemma primrec_select (fs : List (α → Quad)) (d : Quad) (h : ∀ f ∈ fs, Primrec f) :
    Primrec fun p : ℕ × α => (fs.getD p.1 fun _ => d) p.2 := by
  induction fs with
  | nil => exact (const d).of_eq fun p => by simp
  | cons f fs ih =>
    have hf := h f (by simp)
    have ih' := ih fun g hg => h g (by simp [hg])
    refine (ite (Primrec.eq.comp fst (const 0)) (hf.comp snd)
      (ih'.comp (pair (nat_sub.comp fst (const 1)) snd))).of_eq fun p => ?_
    rcases p with ⟨_ | k, a⟩ <;> simp

lemma pr_pp {f : α → ℕ} (hf : Primrec f) : Primrec fun x => pp P (f x) :=
  ((list_getD 2).comp (const P) hf).of_eq fun _ => rfl

lemma pr_sQ {q c : α → ℕ} (hq : Primrec q) (tag : ℕ) (hc : Primrec c) :
    Primrec fun x => sQ P (q x) tag (c x) :=
  nat_add.comp (nat_mul.comp hq (const _)) (nat_add.comp (const tag) (nat_mul.comp (const 34) hc))

lemma pr_portQ {t q : α → ℕ} {b : α → Quad} (ht : Primrec t) (hq : Primrec q) (hb : Primrec b) :
    Primrec fun x => portQ P (t x) (q x) (b x) :=
  ite (Primrec.eq.comp (fst.comp hb) (const 2))
    (ite (Primrec.eq.comp hq (fst.comp (snd.comp (snd.comp hb))))
      (pr_sQ ht 23 (const 0)) (pr_sQ ht 27 (const 0)))
    (pr_sQ ht 0 (const 0))

lemma pr_exitQ {s t : α → ℕ} {f : α → Quad} (hs : Primrec s) (ht : Primrec t) (hf : Primrec f) :
    Primrec fun x => exitQ P (s x) (t x) (f x) :=
  ite (Primrec.eq.comp (fst.comp hf) (const 0)) (pr_sQ hs 11 (const 0))
    (ite (Primrec.eq.comp (fst.comp hf) (const 1)) (pr_sQ hs 14 (const 0))
      (ite (Primrec.eq.comp (fst.comp hf) (const 2))
        (ite (Primrec.eq.comp ht (fst.comp (snd.comp (snd.comp hf))))
          (pr_sQ hs 20 (const 0)) (pr_sQ hs 17 (const 0)))
        (pr_sQ hs 0 (const 0))))

private lemma xq : Primrec fun x : Ctx => x.1 := fst
private lemma xc : Primrec fun x : Ctx => x.2.1 := fst.comp snd
private lemma xfk : Primrec fun x : Ctx => x.2.2.1.1 := fst.comp (fst.comp (snd.comp snd))
private lemma xfi : Primrec fun x : Ctx => x.2.2.1.2.1 :=
  fst.comp (snd.comp (fst.comp (snd.comp snd)))
private lemma xt0 : Primrec fun x : Ctx => x.2.2.1.2.2.1 :=
  fst.comp (snd.comp (snd.comp (fst.comp (snd.comp snd))))
private lemma xt1 : Primrec fun x : Ctx => x.2.2.1.2.2.2 :=
  snd.comp (snd.comp (snd.comp (fst.comp (snd.comp snd))))
private lemma xbk : Primrec fun x : Ctx => x.2.2.2.1.1 :=
  fst.comp (fst.comp (snd.comp (snd.comp snd)))
private lemma xbi : Primrec fun x : Ctx => x.2.2.2.1.2.1 :=
  fst.comp (snd.comp (fst.comp (snd.comp (snd.comp snd))))
private lemma xs0 : Primrec fun x : Ctx => x.2.2.2.1.2.2.1 :=
  fst.comp (snd.comp (snd.comp (fst.comp (snd.comp (snd.comp snd)))))
private lemma xs1 : Primrec fun x : Ctx => x.2.2.2.1.2.2.2 :=
  snd.comp (snd.comp (snd.comp (fst.comp (snd.comp (snd.comp snd)))))
private lemma xe0 : Primrec fun x : Ctx => x.2.2.2.2.1 :=
  fst.comp (snd.comp (snd.comp (snd.comp snd)))
private lemma xe1 : Primrec fun x : Ctx => x.2.2.2.2.2 :=
  snd.comp (snd.comp (snd.comp (snd.comp snd)))
private lemma xfp : Primrec fun x : Ctx => pp P x.2.2.1.2.1 := pr_pp xfi
private lemma xbp : Primrec fun x : Ctx => pp P x.2.2.2.1.2.1 := pr_pp xbi

private lemma eqk {f : Ctx → ℕ} (hf : Primrec f) (k : ℕ) : PrimrecPred fun x => f x = k :=
  Primrec.eq.comp hf (const k)

private lemma ltp {f g : Ctx → ℕ} (hf : Primrec f) (hg : Primrec g) :
    PrimrecPred fun x => f x < g x :=
  nat_lt.comp hf hg

private lemma quad {a b c d : Ctx → ℕ} (ha : Primrec a) (hb : Primrec b) (hc : Primrec c)
    (hd : Primrec d) : Primrec fun x => ((a x, b x, c x, d x) : Quad) :=
  pair ha (pair hb (pair hc hd))

lemma primrec_caseF {k : ℕ} (hk : k < 34) : Primrec (caseF P k) := by
  interval_cases k
  · exact ((ite (eqk xfk 3) (const _) (quad (const 2) (const 0) (pr_sQ xq 2 (const 0)) (pr_sQ xq 1 (const 0))))).of_eq fun x => rfl
  · exact ((ite (eqk xfk 0) (quad (const 2) (const 1) (pr_sQ xq 8 (const 0)) (pr_sQ xq 3 (const 0))) (ite (eqk xfk 3) (const _) (quad (const 2) (const 1) (pr_sQ xq 4 (const 0)) (pr_sQ xq 3 (const 0)))))).of_eq fun x => rfl
  · exact ((const _)).of_eq fun x => rfl
  · exact ((const _)).of_eq fun x => rfl
  · exact ((ite (PrimrecPred.and (PrimrecPred.or (eqk xfk 1) (eqk xfk 2)) (ltp xc xfp)) (quad (const 2) (const 0) (ite (eqk xc 0) (ite (eqk xfk 1) (pr_sQ xq 14 (const 0)) (pr_sQ xq 17 (const 0))) (ite (eqk xfk 1) (pr_sQ xq 7 xc) (pr_sQ xq 20 xc))) (pr_sQ xq 5 xc)) (const _))).of_eq fun x => rfl
  · exact ((ite (PrimrecPred.and (PrimrecPred.or (eqk xfk 1) (eqk xfk 2)) (ltp xc xfp)) (quad (const 1) (const 0) (ite (ltp (nat_add.comp xc (const 1)) xfp) (pr_sQ xq 4 (nat_add.comp xc (const 1))) (pr_sQ xq 6 (const 0))) (const 0)) (const _))).of_eq fun x => rfl
  · exact ((ite (PrimrecPred.or (eqk xfk 1) (eqk xfk 2)) (quad (const 0) (const 1) (pr_sQ xq 4 (const 0)) (const 0)) (const _))).of_eq fun x => rfl
  · exact ((const _)).of_eq fun x => rfl
  · exact ((ite (eqk xfk 0) (quad (const 2) (const 0) (pr_sQ xq 11 (const 0)) (pr_sQ xq 9 (const 0))) (const _))).of_eq fun x => rfl
  · exact ((ite (eqk xfk 0) (quad (const 1) (const 0) (pr_sQ xq 10 (const 0)) (const 0)) (const _))).of_eq fun x => rfl
  · exact ((ite (PrimrecPred.and (eqk xfk 0) (ltp xc xfp)) (quad (const 0) (const 1) (ite (ltp (nat_add.comp xc (const 1)) xfp) (pr_sQ xq 10 (nat_add.comp xc (const 1))) (pr_sQ xq 8 (const 0))) (const 0)) (const _))).of_eq fun x => rfl
  · exact ((ite (eqk xfk 0) (quad (const 2) (const 1) (pr_portQ xt0 xq xe0) (pr_sQ xq 12 (const 0))) (const _))).of_eq fun x => rfl
  · exact ((ite (eqk xfk 0) (quad (const 1) (const 1) (pr_sQ xq 13 (const 0)) (const 0)) (const _))).of_eq fun x => rfl
  · exact ((ite (eqk xfk 0) (quad (const 0) (const 0) (pr_sQ xq 11 (const 0)) (const 0)) (const _))).of_eq fun x => rfl
  · exact ((ite (eqk xfk 1) (quad (const 2) (const 1) (pr_portQ xt0 xq xe0) (pr_sQ xq 15 (const 0))) (const _))).of_eq fun x => rfl
  · exact ((ite (eqk xfk 1) (quad (const 1) (const 1) (pr_sQ xq 16 (const 0)) (const 0)) (const _))).of_eq fun x => rfl
  · exact ((ite (eqk xfk 1) (quad (const 0) (const 0) (pr_sQ xq 14 (const 0)) (const 0)) (const _))).of_eq fun x => rfl
  · exact ((ite (eqk xfk 2) (ite (eqk xc 0) (quad (const 2) (const 1) (pr_portQ xt1 xq xe1) (pr_sQ xq 18 (const 0))) (ite (ltp xc xfp) (quad (const 0) (const 0) (pr_sQ xq 17 (nat_sub.comp xc (const 1))) (const 0)) (const _))) (const _))).of_eq fun x => rfl
  · exact ((ite (eqk xfk 2) (quad (const 1) (const 1) (pr_sQ xq 19 (const 0)) (const 0)) (const _))).of_eq fun x => rfl
  · exact ((ite (eqk xfk 2) (quad (const 0) (const 0) (pr_sQ xq 17 (nat_sub.comp xfp (const 1))) (const 0)) (const _))).of_eq fun x => rfl
  · exact ((ite (eqk xfk 2) (ite (eqk xc 0) (quad (const 2) (const 1) (pr_portQ xt0 xq xe0) (pr_sQ xq 21 (const 0))) (ite (ltp xc xfp) (quad (const 0) (const 0) (pr_sQ xq 20 (nat_sub.comp xc (const 1))) (const 0)) (const _))) (const _))).of_eq fun x => rfl
  · exact ((ite (eqk xfk 2) (quad (const 1) (const 1) (pr_sQ xq 22 (const 0)) (const 0)) (const _))).of_eq fun x => rfl
  · exact ((ite (eqk xfk 2) (quad (const 0) (const 0) (pr_sQ xq 20 (nat_sub.comp xfp (const 1))) (const 0)) (const _))).of_eq fun x => rfl
  · exact ((ite (PrimrecPred.and (eqk xbk 2) (ltp xc xbp)) (quad (const 2) (const 0) (ite (eqk xc 0) (pr_sQ xq 26 (const 0)) (pr_sQ xq 31 xc)) (pr_sQ xq 24 xc)) (const _))).of_eq fun x => rfl
  · exact ((ite (PrimrecPred.and (eqk xbk 2) (ltp xc xbp)) (quad (const 1) (const 0) (ite (ltp (nat_add.comp xc (const 1)) xbp) (pr_sQ xq 23 (nat_add.comp xc (const 1))) (pr_sQ xq 25 (const 0))) (const 0)) (const _))).of_eq fun x => rfl
  · exact ((ite (eqk xbk 2) (quad (const 0) (const 1) (pr_sQ xq 23 (const 0)) (const 0)) (const _))).of_eq fun x => rfl
  · exact ((const _)).of_eq fun x => rfl
  · exact ((ite (PrimrecPred.and (eqk xbk 2) (ltp xc xbp)) (quad (const 2) (const 0) (ite (eqk xc 0) (pr_sQ xq 31 (const 0)) (pr_sQ xq 30 xc)) (pr_sQ xq 28 xc)) (const _))).of_eq fun x => rfl
  · exact ((ite (PrimrecPred.and (eqk xbk 2) (ltp xc xbp)) (quad (const 1) (const 0) (ite (ltp (nat_add.comp xc (const 1)) xbp) (pr_sQ xq 27 (nat_add.comp xc (const 1))) (pr_sQ xq 29 (const 0))) (const 0)) (const _))).of_eq fun x => rfl
  · exact ((ite (eqk xbk 2) (quad (const 0) (const 1) (pr_sQ xq 27 (const 0)) (const 0)) (const _))).of_eq fun x => rfl
  · exact ((const _)).of_eq fun x => rfl
  · exact ((ite (PrimrecPred.and (eqk xbk 2) (ltp xc xbp)) (ite (eqk xc 0) (quad (const 2) (const 1) (pr_sQ xq 0 (const 0)) (pr_sQ xq 32 (const 0))) (quad (const 0) (const 0) (pr_sQ xq 31 (nat_sub.comp xc (const 1))) (const 0))) (const _))).of_eq fun x => rfl
  · exact ((ite (eqk xbk 2) (quad (const 1) (const 1) (pr_sQ xq 33 (const 0)) (const 0)) (const _))).of_eq fun x => rfl
  · exact ((ite (eqk xbk 2) (quad (const 0) (const 0) (pr_sQ xq 31 (nat_sub.comp xbp (const 1))) (const 0)) (const _))).of_eq fun x => rfl

lemma primrec_caseB {k : ℕ} (hk : k < 34) : Primrec (caseB P k) := by
  interval_cases k
  · exact ((ite (eqk xbk 0) (const _) (ite (eqk xbk 1) (quad (const 1) (const 0) (pr_exitQ xs0 xq xe0) (const 0)) (quad (const 1) (const 0) (pr_sQ xq 31 (const 0)) (const 0))))).of_eq fun x => rfl
  · exact ((ite (eqk xfk 3) (const _) (quad (const 1) (const 0) (pr_sQ xq 0 (const 0)) (const 0)))).of_eq fun x => rfl
  · exact ((ite (eqk xfk 3) (const _) (quad (const 1) (const 0) (pr_sQ xq 0 (const 0)) (const 0)))).of_eq fun x => rfl
  · exact ((ite (eqk xfk 3) (const _) (quad (const 1) (const 0) (pr_sQ xq 1 (const 0)) (const 0)))).of_eq fun x => rfl
  · exact ((ite (PrimrecPred.and (PrimrecPred.or (eqk xfk 1) (eqk xfk 2)) (ltp xc xfp)) (ite (eqk xc 0) (quad (const 2) (const 1) (pr_sQ xq 1 (const 0)) (pr_sQ xq 6 (const 0))) (quad (const 1) (const 0) (pr_sQ xq 5 (nat_sub.comp xc (const 1))) (const 0))) (const _))).of_eq fun x => rfl
  · exact ((ite (PrimrecPred.and (PrimrecPred.or (eqk xfk 1) (eqk xfk 2)) (ltp xc xfp)) (quad (const 1) (const 0) (pr_sQ xq 4 xc) (const 0)) (const _))).of_eq fun x => rfl
  · exact ((ite (PrimrecPred.or (eqk xfk 1) (eqk xfk 2)) (quad (const 1) (const 0) (pr_sQ xq 5 (nat_sub.comp xfp (const 1))) (const 0)) (const _))).of_eq fun x => rfl
  · exact ((ite (PrimrecPred.and (eqk xfk 1) (PrimrecPred.and (ltp (const 0) xc) (ltp xc xfp))) (quad (const 1) (const 0) (pr_sQ xq 4 xc) (const 0)) (const _))).of_eq fun x => rfl
  · exact ((ite (eqk xfk 0) (quad (const 2) (const 1) (pr_sQ xq 1 (const 0)) (pr_sQ xq 10 (nat_sub.comp xfp (const 1)))) (const _))).of_eq fun x => rfl
  · exact ((ite (eqk xfk 0) (quad (const 1) (const 0) (pr_sQ xq 8 (const 0)) (const 0)) (const _))).of_eq fun x => rfl
  · exact ((ite (PrimrecPred.and (eqk xfk 0) (ltp xc xfp)) (ite (eqk xc 0) (quad (const 1) (const 0) (pr_sQ xq 9 (const 0)) (const 0)) (quad (const 1) (const 0) (pr_sQ xq 10 (nat_sub.comp xc (const 1))) (const 0))) (const _))).of_eq fun x => rfl
  · exact ((ite (eqk xfk 0) (quad (const 2) (const 0) (pr_sQ xq 8 (const 0)) (pr_sQ xq 13 (const 0))) (const _))).of_eq fun x => rfl
  · exact ((ite (eqk xfk 0) (quad (const 1) (const 0) (pr_sQ xq 11 (const 0)) (const 0)) (const _))).of_eq fun x => rfl
  · exact ((ite (eqk xfk 0) (quad (const 1) (const 0) (pr_sQ xq 12 (const 0)) (const 0)) (const _))).of_eq fun x => rfl
  · exact ((ite (eqk xfk 1) (quad (const 2) (const 0) (pr_sQ xq 4 (const 0)) (pr_sQ xq 16 (const 0))) (const _))).of_eq fun x => rfl
  · exact ((ite (eqk xfk 1) (quad (const 1) (const 0) (pr_sQ xq 14 (const 0)) (const 0)) (const _))).of_eq fun x => rfl
  · exact ((ite (eqk xfk 1) (quad (const 1) (const 0) (pr_sQ xq 15 (const 0)) (const 0)) (const _))).of_eq fun x => rfl
  · exact ((ite (PrimrecPred.and (eqk xfk 2) (ltp xc xfp)) (ite (eqk xc 0) (quad (const 2) (const 0) (pr_sQ xq 4 (const 0)) (ite (ltp (nat_add.comp xc (const 1)) xfp) (pr_sQ xq 17 (nat_add.comp xc (const 1))) (pr_sQ xq 19 (const 0)))) (quad (const 1) (const 0) (ite (ltp (nat_add.comp xc (const 1)) xfp) (pr_sQ xq 17 (nat_add.comp xc (const 1))) (pr_sQ xq 19 (const 0))) (const 0))) (const _))).of_eq fun x => rfl
  · exact ((ite (eqk xfk 2) (quad (const 1) (const 0) (pr_sQ xq 17 (const 0)) (const 0)) (const _))).of_eq fun x => rfl
  · exact ((ite (eqk xfk 2) (quad (const 1) (const 0) (pr_sQ xq 18 (const 0)) (const 0)) (const _))).of_eq fun x => rfl
  · exact ((ite (PrimrecPred.and (eqk xfk 2) (ltp xc xfp)) (ite (eqk xc 0) (quad (const 1) (const 0) (ite (ltp (nat_add.comp xc (const 1)) xfp) (pr_sQ xq 20 (nat_add.comp xc (const 1))) (pr_sQ xq 22 (const 0))) (const 0)) (quad (const 2) (const 0) (pr_sQ xq 4 xc) (ite (ltp (nat_add.comp xc (const 1)) xfp) (pr_sQ xq 20 (nat_add.comp xc (const 1))) (pr_sQ xq 22 (const 0))))) (const _))).of_eq fun x => rfl
  · exact ((ite (eqk xfk 2) (quad (const 1) (const 0) (pr_sQ xq 20 (const 0)) (const 0)) (const _))).of_eq fun x => rfl
  · exact ((ite (eqk xfk 2) (quad (const 1) (const 0) (pr_sQ xq 21 (const 0)) (const 0)) (const _))).of_eq fun x => rfl
  · exact ((ite (PrimrecPred.and (eqk xbk 2) (ltp xc xbp)) (ite (eqk xc 0) (quad (const 2) (const 1) (pr_exitQ xs0 xq xe0) (pr_sQ xq 25 (const 0))) (quad (const 1) (const 0) (pr_sQ xq 24 (nat_sub.comp xc (const 1))) (const 0))) (const _))).of_eq fun x => rfl
  · exact ((ite (PrimrecPred.and (eqk xbk 2) (ltp xc xbp)) (quad (const 1) (const 0) (pr_sQ xq 23 xc) (const 0)) (const _))).of_eq fun x => rfl
  · exact ((ite (eqk xbk 2) (quad (const 1) (const 0) (pr_sQ xq 24 (nat_sub.comp xbp (const 1))) (const 0)) (const _))).of_eq fun x => rfl
  · exact ((ite (eqk xbk 2) (quad (const 1) (const 0) (pr_sQ xq 23 (const 0)) (const 0)) (const _))).of_eq fun x => rfl
  · exact ((ite (PrimrecPred.and (eqk xbk 2) (ltp xc xbp)) (ite (eqk xc 0) (quad (const 2) (const 1) (pr_exitQ xs1 xq xe1) (pr_sQ xq 29 (const 0))) (quad (const 1) (const 0) (pr_sQ xq 28 (nat_sub.comp xc (const 1))) (const 0))) (const _))).of_eq fun x => rfl
  · exact ((ite (PrimrecPred.and (eqk xbk 2) (ltp xc xbp)) (quad (const 1) (const 0) (pr_sQ xq 27 xc) (const 0)) (const _))).of_eq fun x => rfl
  · exact ((ite (eqk xbk 2) (quad (const 1) (const 0) (pr_sQ xq 28 (nat_sub.comp xbp (const 1))) (const 0)) (const _))).of_eq fun x => rfl
  · exact ((ite (PrimrecPred.and (eqk xbk 2) (PrimrecPred.and (ltp (const 0) xc) (ltp xc xbp))) (quad (const 1) (const 0) (pr_sQ xq 27 xc) (const 0)) (const _))).of_eq fun x => rfl
  · exact ((ite (PrimrecPred.and (eqk xbk 2) (ltp xc xbp)) (quad (const 2) (const 0) (ite (eqk xc 0) (pr_sQ xq 27 (const 0)) (pr_sQ xq 23 xc)) (ite (ltp (nat_add.comp xc (const 1)) xbp) (pr_sQ xq 31 (nat_add.comp xc (const 1))) (pr_sQ xq 33 (const 0)))) (const _))).of_eq fun x => rfl
  · exact ((ite (eqk xbk 2) (quad (const 1) (const 0) (pr_sQ xq 31 (const 0)) (const 0)) (const _))).of_eq fun x => rfl
  · exact ((ite (eqk xbk 2) (quad (const 1) (const 0) (pr_sQ xq 32 (const 0)) (const 0)) (const _))).of_eq fun x => rfl


lemma caseF_sel (k : ℕ) (x : Ctx) :
    caseF P k x = (((List.range 34).map (caseF P)).getD k fun _ => stopQ) x := by
  by_cases hk : k < 34
  · rw [List.getD_eq_getElem _ _ (by simpa using hk)]
    simp
  · rw [List.getD_eq_default _ _ (by simp; omega)]
    unfold caseF
    split <;> first | rfl | omega

lemma caseB_sel (k : ℕ) (x : Ctx) :
    caseB P k x = (((List.range 34).map (caseB P)).getD k fun _ => (0, 0, 0, 0)) x := by
  by_cases hk : k < 34
  · rw [List.getD_eq_getElem _ _ (by simpa using hk)]
    simp
  · rw [List.getD_eq_default _ _ (by simp; omega)]
    unfold caseB
    split <;> first | rfl | omega

lemma primrec_validQ {f : α → ℕ} (hf : Primrec f) : PrimrecPred fun x => ValidQ (f x) := by
  have hm : Primrec fun x => f x % 34 := nat_mod.comp hf (const 34)
  have e : ∀ k, PrimrecPred fun x => f x % 34 = k := fun k => Primrec.eq.comp hm (const k)
  exact (PrimrecPred.or (e 4) (PrimrecPred.or (e 5) (PrimrecPred.or (e 7) (PrimrecPred.or (e 10)
    (PrimrecPred.or (e 17) (PrimrecPred.or (e 20) (PrimrecPred.or (e 23) (PrimrecPred.or (e 24)
      (PrimrecPred.or (e 27) (PrimrecPred.or (e 28) (PrimrecPred.or (e 30) (PrimrecPred.or (e 31)
        (Primrec.eq.comp (nat_div.comp hf (const 34)) (const 0)))))))))))))).of_eq
    fun x => Iff.rfl

/-- `fwdQ` is primitive recursive in the state and the four codes. -/
lemma primrec_fwdQ : Primrec fun y : ℕ × Quad × Quad × Quad × Quad =>
    fwdQ P y.1 y.2.1 y.2.2.1 y.2.2.2.1 y.2.2.2.2 := by
  have hm : Primrec fun y : ℕ × Quad × Quad × Quad × Quad => y.1 % bsz P :=
    nat_mod.comp fst (const _)
  have hsel := primrec_select ((List.range 34).map (caseF P)) stopQ (by
    intro f hf
    simp only [List.mem_map, List.mem_range] at hf
    obtain ⟨k, hk, rfl⟩ := hf
    exact primrec_caseF hk)
  refine (ite (primrec_validQ hm) (hsel.comp (pair (nat_mod.comp hm (const 34))
    (pair (nat_div.comp fst (const (bsz P))) (pair (nat_div.comp hm (const 34)) snd))))
    (const stopQ)).of_eq fun y => ?_
  simp only [fwdQ, caseF_sel]

/-- `bwdQ` is primitive recursive in the state and the four codes. -/
lemma primrec_bwdQ : Primrec fun y : ℕ × Quad × Quad × Quad × Quad =>
    bwdQ P y.1 y.2.1 y.2.2.1 y.2.2.2.1 y.2.2.2.2 := by
  have hm : Primrec fun y : ℕ × Quad × Quad × Quad × Quad => y.1 % bsz P :=
    nat_mod.comp fst (const _)
  have hsel := primrec_select ((List.range 34).map (caseB P)) (0, 0, 0, 0) (by
    intro f hf
    simp only [List.mem_map, List.mem_range] at hf
    obtain ⟨k, hk, rfl⟩ := hf
    exact primrec_caseB hk)
  refine (ite (primrec_validQ hm) (hsel.comp (pair (nat_mod.comp hm (const 34))
    (pair (nat_div.comp fst (const (bsz P))) (pair (nat_div.comp hm (const 34)) snd))))
    (const ((0, 0, 0, 0) : Quad))).of_eq fun y => ?_
  simp only [bwdQ, caseB_sel]

end primrec

end TwoCodes

open TwoCodes Primrec in
/-- A family of flowcharts with primitive recursive codes compiles to a family
of two-counter flowcharts with primitive recursive codes. -/
theorem fPrimrec_toTwo (P : List ℕ) {R : ℕ → Flow} (hR : Flow.FPrimrec R) :
    Flow.FPrimrec fun n => toTwo P (R n) := by
  obtain ⟨hF, hB⟩ := hR
  have hq : Primrec fun p : ℕ × ℕ => p.2 / bsz P := nat_div.comp snd (const _)
  have hfq : Primrec fun p : ℕ × ℕ => ((R p.1).fwd (p.2 / bsz P)).code := hF.comp (pair fst hq)
  have hbq : Primrec fun p : ℕ × ℕ => ((R p.1).bwd (p.2 / bsz P)).code := hB.comp (pair fst hq)
  refine ⟨?_, ?_⟩
  · refine ((primrec_fwdQ (P := P)).comp (pair snd (pair hfq (pair hbq
      (pair (hB.comp (pair fst (fst.comp (snd.comp (snd.comp hfq)))))
        (hB.comp (pair fst (snd.comp (snd.comp (snd.comp hfq)))))))))).of_eq fun p => ?_
    exact (fwd_code p.2).symm
  · refine ((primrec_bwdQ (P := P)).comp (pair snd (pair hfq (pair hbq
      (pair (hF.comp (pair fst (fst.comp (snd.comp (snd.comp hbq)))))
        (hF.comp (pair fst (snd.comp (snd.comp (snd.comp hbq)))))))))).of_eq fun p => ?_
    exact (bwd_code p.2).symm

end Collatz.CtCycleFiniteness
