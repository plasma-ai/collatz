import Collatz.ModelsComputation.L977_CtCycleFinitenessUndecidable.Bennett
import Collatz.ModelsComputation.L977_CtCycleFinitenessUndecidable.FlowCodes

/-!
# Bennett's flowcharts are primitive recursive in the input

Part of the L977 fragment landing, in `namespace Collatz.CtCycleFiniteness`,
not a claim surface. For a fixed register machine `U`, the codes of the
instructions and annotations of `bennett U n` are primitive recursive in `n`
and the state (`fPrimrec_bennett`): below `nfix U` they do not depend on `n`
and are read from a fixed list, and the chain states above it are given by
explicit formulas (`chainF`, `chainB`).
-/

namespace Collatz.CtCycleFiniteness

namespace Bennett

variable (U : RProg)

lemma fwd_of_lt {q : ℕ} (hq : q < nfix U) (n : ℕ) : (bennett U n).fwd q = (bennett U 0).fwd q := by
  simp only [bennett, decode, hq, ↓reduceIte]
  cases Lbl.decode q <;> rfl

lemma bwd_of_lt {q : ℕ} (hq : q < nfix U) (n : ℕ) : (bennett U n).bwd q = (bennett U 0).bwd q := by
  simp only [bennett, decode, hq, ↓reduceIte]
  cases Lbl.decode q <;> rfl

lemma fwd_of_ge {q : ℕ} (hq : ¬ q < nfix U) (n : ℕ) :
    (bennett U n).fwd q = if CValid U n ((q - nfix U) % 6) ((q - nfix U) / 6) then
      cfwd U n ((q - nfix U) % 6) ((q - nfix U) / 6) else .stop := by
  simp [bennett, decode, hq, sfwd]

lemma bwd_of_ge {q : ℕ} (hq : ¬ q < nfix U) (n : ℕ) :
    (bennett U n).bwd q = if CValid U n ((q - nfix U) % 6) ((q - nfix U) / 6) then
      cbwd U n ((q - nfix U) % 6) ((q - nfix U) / 6) else .none := by
  simp [bennett, decode, hq, sbwd]

/-- The codes of the fixed instructions. -/
def fixF : List Quad := (List.range (nfix U)).map fun q => ((bennett U 0).fwd q).code

/-- The codes of the fixed annotations. -/
def fixB : List Quad := (List.range (nfix U)).map fun q => ((bennett U 0).bwd q).code

/-- The code of the instruction of chain state `d` (lane `d % 6`, index `d / 6`). -/
def chainF (n d : ℕ) : Quad :=
  if CValid U n (d % 6) (d / 6) then
    if d % 6 = 0 then (0, 0, if d / 6 < n then ch U 0 (d / 6 + 1) else ch U 1 n, 0)
    else if d % 6 = 1 then (2, 0, ch U 2 (d / 6), if d / 6 = 0 then fx U .iE else ch U 1 (d / 6 - 1))
    else if d % 6 = 3 then (1, 0, if d / 6 < n then ch U 3 (d / 6 + 1) else ch U 5 0, 0)
    else if d % 6 = 4 then (0, 0, if d / 6 = 0 then fx U .rE else ch U 4 (d / 6 - 1), 0)
    else if d % 6 = 5 ∧ d / 6 = 0 then (2, 0, ch U 4 n, ch U 5 1)
    else (3, 0, 0, 0)
  else (3, 0, 0, 0)

/-- The code of the annotation of chain state `d`. -/
def chainB (n d : ℕ) : Quad :=
  if CValid U n (d % 6) (d / 6) then
    if d % 6 = 0 then (1, 0, if d / 6 = 0 then fx U (.iT (m U - 1)) else ch U 0 (d / 6 - 1), 0)
    else if d % 6 = 1 then (1, 0, if d / 6 = n then ch U 0 n else ch U 1 (d / 6 + 1), 0)
    else if d % 6 = 2 then (1, 0, ch U 1 (d / 6), 0)
    else if d % 6 = 3 then (1, 0, if d / 6 = 0 then fx U (.rT (m U - 2)) else ch U 3 (d / 6 - 1), 0)
    else if d % 6 = 4 then (1, 0, if d / 6 = n then ch U 5 0 else ch U 4 (d / 6 + 1), 0)
    else if d / 6 = 0 then (1, 0, ch U 3 n, 0)
    else (1, 0, ch U 5 0, 0)
  else (0, 0, 0, 0)

lemma chainF_eq (n d : ℕ) : chainF U n d =
    (if CValid U n (d % 6) (d / 6) then cfwd U n (d % 6) (d / 6) else .stop).code := by
  unfold chainF
  by_cases hv : CValid U n (d % 6) (d / 6)
  · simp only [hv, ↓reduceIte]
    have h6 : d % 6 < 6 := Nat.mod_lt _ (by norm_num)
    generalize d % 6 = lane at *
    generalize d / 6 = i at *
    interval_cases lane <;> rcases i with _ | i <;> simp [cfwd, Fwd.code]
  · simp only [hv, ↓reduceIte]
    rfl

lemma chainB_eq (n d : ℕ) : chainB U n d =
    (if CValid U n (d % 6) (d / 6) then cbwd U n (d % 6) (d / 6) else .none).code := by
  unfold chainB
  by_cases hv : CValid U n (d % 6) (d / 6)
  · simp only [hv, ↓reduceIte]
    have h6 : d % 6 < 6 := Nat.mod_lt _ (by norm_num)
    generalize d % 6 = lane at *
    generalize d / 6 = i at *
    interval_cases lane <;> rcases i with _ | i <;> simp [cbwd, Bwd.code] <;> split_ifs <;> rfl
  · simp only [hv, ↓reduceIte]
    rfl

lemma fwd_code (n q : ℕ) : ((bennett U n).fwd q).code =
    if q < nfix U then (fixF U).getD q (3, 0, 0, 0) else chainF U n (q - nfix U) := by
  split_ifs with hq
  · rw [fwd_of_lt U hq, fixF, List.getD_eq_getElem _ _ (by simpa using hq)]
    simp
  · rw [fwd_of_ge U hq, chainF_eq]

lemma bwd_code (n q : ℕ) : ((bennett U n).bwd q).code =
    if q < nfix U then (fixB U).getD q (0, 0, 0, 0) else chainB U n (q - nfix U) := by
  split_ifs with hq
  · rw [bwd_of_lt U hq, fixB, List.getD_eq_getElem _ _ (by simpa using hq)]
    simp
  · rw [bwd_of_ge U hq, chainB_eq]

section primrec

open Primrec

/-- Primitive recursive functions of a pair, written `n, d`. -/
private abbrev P2 (f : ℕ × ℕ → ℕ) : Prop := Primrec f

private lemma pr_n : Primrec fun x : ℕ × ℕ => x.1 := fst
private lemma pr_d : Primrec fun x : ℕ × ℕ => x.2 := snd
private lemma pr_lane : Primrec fun x : ℕ × ℕ => x.2 % 6 := nat_mod.comp snd (const 6)
private lemma pr_i : Primrec fun x : ℕ × ℕ => x.2 / 6 := nat_div.comp snd (const 6)

private lemma pr_ch (lane : ℕ) {f : ℕ × ℕ → ℕ} (hf : Primrec f) :
    Primrec fun x => ch U lane (f x) :=
  (nat_add.comp (nat_add.comp (const _) (nat_mul.comp (const 6) hf)) (const lane)).of_eq
    fun _ => rfl

private lemma pr_eqc {f : ℕ × ℕ → ℕ} (hf : Primrec f) (c : ℕ) : PrimrecPred fun x => f x = c :=
  Primrec.eq.comp hf (const c)

private lemma pr_le {f g : ℕ × ℕ → ℕ} (hf : Primrec f) (hg : Primrec g) :
    PrimrecPred fun x => f x ≤ g x :=
  nat_le.comp hf hg

private lemma pr_lt {f g : ℕ × ℕ → ℕ} (hf : Primrec f) (hg : Primrec g) :
    PrimrecPred fun x => f x < g x :=
  nat_lt.comp hf hg

private lemma pr_cvalid : PrimrecPred fun x : ℕ × ℕ => CValid U x.1 (x.2 % 6) (x.2 / 6) := by
  by_cases hS : 0 < S U
  · refine (PrimrecPred.or (PrimrecPred.and (pr_le pr_lane (const 2)) (pr_le pr_i pr_n))
      (PrimrecPred.or
        (PrimrecPred.and (pr_le (const 3) pr_lane)
          (PrimrecPred.and (pr_le pr_lane (const 4)) (pr_le pr_i pr_n)))
        (PrimrecPred.and (pr_eqc pr_lane 5) (pr_le pr_i (const 1))))).of_eq fun x => ?_
    simp [CValid, hS]
  · refine (PrimrecPred.and (pr_le pr_lane (const 2)) (pr_le pr_i pr_n)).of_eq fun x => ?_
    simp [CValid, hS]

private lemma pr_quad {a b c d : ℕ × ℕ → ℕ} (ha : Primrec a) (hb : Primrec b) (hc : Primrec c)
    (hd : Primrec d) : Primrec fun x => ((a x, b x, c x, d x) : Quad) :=
  pair ha (pair hb (pair hc hd))

lemma primrec_chainF : Primrec fun x : ℕ × ℕ => chainF U x.1 x.2 := by
  unfold chainF
  refine ite (pr_cvalid U) ?_ (const _)
  refine ite (pr_eqc pr_lane 0) (pr_quad (const 0) (const 0)
    (ite (pr_lt pr_i pr_n) (pr_ch U 0 (succ.comp pr_i)) (pr_ch U 1 pr_n)) (const 0)) ?_
  refine ite (pr_eqc pr_lane 1) (pr_quad (const 2) (const 0) (pr_ch U 2 pr_i)
    (ite (pr_eqc pr_i 0) (const _) (pr_ch U 1 (nat_sub.comp pr_i (const 1))))) ?_
  refine ite (pr_eqc pr_lane 3) (pr_quad (const 1) (const 0)
    (ite (pr_lt pr_i pr_n) (pr_ch U 3 (succ.comp pr_i)) (const _)) (const 0)) ?_
  refine ite (pr_eqc pr_lane 4) (pr_quad (const 0) (const 0)
    (ite (pr_eqc pr_i 0) (const _) (pr_ch U 4 (nat_sub.comp pr_i (const 1)))) (const 0)) ?_
  exact ite (PrimrecPred.and (pr_eqc pr_lane 5) (pr_eqc pr_i 0))
    (pr_quad (const 2) (const 0) (pr_ch U 4 pr_n) (const _)) (const _)

lemma primrec_chainB : Primrec fun x : ℕ × ℕ => chainB U x.1 x.2 := by
  unfold chainB
  refine ite (pr_cvalid U) ?_ (const _)
  refine ite (pr_eqc pr_lane 0) (pr_quad (const 1) (const 0)
    (ite (pr_eqc pr_i 0) (const _) (pr_ch U 0 (nat_sub.comp pr_i (const 1)))) (const 0)) ?_
  refine ite (pr_eqc pr_lane 1) (pr_quad (const 1) (const 0)
    (ite (Primrec.eq.comp pr_i pr_n) (pr_ch U 0 pr_n) (pr_ch U 1 (succ.comp pr_i))) (const 0)) ?_
  refine ite (pr_eqc pr_lane 2) (pr_quad (const 1) (const 0) (pr_ch U 1 pr_i) (const 0)) ?_
  refine ite (pr_eqc pr_lane 3) (pr_quad (const 1) (const 0)
    (ite (pr_eqc pr_i 0) (const _) (pr_ch U 3 (nat_sub.comp pr_i (const 1)))) (const 0)) ?_
  refine ite (pr_eqc pr_lane 4) (pr_quad (const 1) (const 0)
    (ite (Primrec.eq.comp pr_i pr_n) (const _) (pr_ch U 4 (succ.comp pr_i))) (const 0)) ?_
  exact ite (pr_eqc pr_i 0) (pr_quad (const 1) (const 0) (pr_ch U 3 pr_n) (const 0)) (const _)

/-- The codes of `bennett U n` are primitive recursive in `n` and the state. -/
theorem fPrimrec_bennett : Flow.FPrimrec (bennett U) := by
  refine ⟨?_, ?_⟩
  · refine (ite (pr_lt pr_d (const (nfix U))) ((list_getD (3, 0, 0, 0)).comp (const (fixF U)) pr_d)
      ((primrec_chainF U).comp (pair pr_n (nat_sub.comp pr_d (const (nfix U)))))).of_eq
      fun x => ?_
    exact (fwd_code U x.1 x.2).symm
  · refine (ite (pr_lt pr_d (const (nfix U))) ((list_getD (0, 0, 0, 0)).comp (const (fixB U)) pr_d)
      ((primrec_chainB U).comp (pair pr_n (nat_sub.comp pr_d (const (nfix U)))))).of_eq
      fun x => ?_
    exact (bwd_code U x.1 x.2).symm

end primrec

end Bennett

end Collatz.CtCycleFiniteness
