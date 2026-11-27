/-
Collatz/ModelsComputation/L7708_FiniteLexicographicPathSynthesis/Computable.lean -- part of the
proof of claim L7708: primitive recursiveness of the decision
procedure.
-/
import Collatz.ModelsComputation.L7708_FiniteLexicographicPathSynthesis.Decide

namespace Collatz.L7708

open Primrec

/-! Integer arithmetic is primitive recursive -/

lemma primrec_intParts : Primrec fun z : ℤ => (z.toNat, (-z).toNat) := by
  rw [Primrec.dom_denumerable, ← Primrec.nat_iff]
  have h : ∀ n : ℕ, (fun z : ℤ => (z.toNat, (-z).toNat)) (Denumerable.ofNat ℤ n) =
      if n % 2 = 0 then (n / 2, 0) else (0, n / 2 + 1) := by
    intro n
    obtain ⟨m, rfl | rfl⟩ := Nat.even_or_odd' n
    · have : Denumerable.ofNat ℤ (2 * m) = Int.ofNat m := by
        show Equiv.intEquivNat.symm (2 * m) = _
        rw [Equiv.symm_apply_eq]
        rfl
      rw [this]
      simp only [Int.ofNat_eq_natCast, Int.toNat_natCast, Int.toNat_neg_natCast]
      rw [ite_eq_left (by omega)]
      congr 1
      omega
    · have : Denumerable.ofNat ℤ (2 * m + 1) = Int.negSucc m := by
        show Equiv.intEquivNat.symm (2 * m + 1) = _
        rw [Equiv.symm_apply_eq]
        rfl
      rw [this, ite_eq_right (by omega)]
      simp only [Int.toNat_negSucc, Int.neg_negSucc]
      congr 1
      rw [Int.toNat_natCast]
      omega
  exact Primrec.encode.comp ((Primrec.ite (Primrec.eq.comp (nat_mod.comp Primrec.id (const 2))
    (const 0)) (Primrec.pair (nat_div.comp Primrec.id (const 2)) (const 0))
    (Primrec.pair (const 0) (succ.comp (nat_div.comp Primrec.id (const 2))))).of_eq
    fun n => (h n).symm)

lemma primrec_intSub : Primrec₂ fun a b : ℕ => (a : ℤ) - b := by
  apply Primrec.encode_iff.1
  have h : ∀ p : ℕ × ℕ, Encodable.encode ((p.1 : ℤ) - p.2) =
      if p.2 ≤ p.1 then 2 * (p.1 - p.2) else 2 * (p.2 - p.1 - 1) + 1 := by
    rintro ⟨a, b⟩
    by_cases hab : b ≤ a
    · rw [ite_eq_left hab]
      have : (a : ℤ) - b = Int.ofNat (a - b) := by
        rw [Int.ofNat_eq_natCast]
        omega
      rw [this]
      rfl
    · rw [ite_eq_right hab]
      have : (a : ℤ) - b = Int.negSucc (b - a - 1) := by
        rw [Int.negSucc_eq]
        omega
      rw [this]
      rfl
  exact (Primrec.ite (nat_le.comp snd fst) (nat_mul.comp (const 2) (nat_sub.comp fst snd))
    (succ.comp (nat_mul.comp (const 2) (nat_sub.comp (nat_sub.comp snd fst) (const 1))))).of_eq
    fun p => (h p).symm

lemma int_eq_parts (z : ℤ) : z = (z.toNat : ℤ) - ((-z).toNat : ℤ) :=
  (Int.toNat_sub_toNat_neg z).symm

lemma primrec_intCast : Primrec fun n : ℕ => (n : ℤ) :=
  (primrec_intSub.comp Primrec.id (const 0)).of_eq fun n => by simp

lemma primrec_intAdd : Primrec₂ fun a b : ℤ => a + b := by
  have hp := primrec_intParts
  refine (primrec_intSub.comp (nat_add.comp (fst.comp (hp.comp fst)) (fst.comp (hp.comp snd)))
    (nat_add.comp (snd.comp (hp.comp fst)) (snd.comp (hp.comp snd)))).of_eq fun p => ?_
  conv_rhs => rw [int_eq_parts p.1, int_eq_parts p.2]
  push_cast
  ring

lemma primrec_intMul : Primrec₂ fun a b : ℤ => a * b := by
  have hp := primrec_intParts
  have a := fst.comp (hp.comp (fst : Primrec fun p : ℤ × ℤ => p.1))
  have b := snd.comp (hp.comp (fst : Primrec fun p : ℤ × ℤ => p.1))
  have c := fst.comp (hp.comp (snd : Primrec fun p : ℤ × ℤ => p.2))
  have d := snd.comp (hp.comp (snd : Primrec fun p : ℤ × ℤ => p.2))
  refine (primrec_intSub.comp (nat_add.comp (nat_mul.comp a c) (nat_mul.comp b d))
    (nat_add.comp (nat_mul.comp a d) (nat_mul.comp b c))).of_eq fun p => ?_
  conv_rhs => rw [int_eq_parts p.1, int_eq_parts p.2]
  push_cast
  ring

lemma primrec_intNeg : Primrec fun a : ℤ => -a := by
  have hp := primrec_intParts
  refine (primrec_intSub.comp (snd.comp hp) (fst.comp hp)).of_eq fun z => ?_
  conv_rhs => rw [int_eq_parts z]
  push_cast
  ring

lemma primrec_intLt : PrimrecRel fun a b : ℤ => a < b := by
  have hp := primrec_intParts
  have a := fst.comp (hp.comp (fst : Primrec fun p : ℤ × ℤ => p.1))
  have b := snd.comp (hp.comp (fst : Primrec fun p : ℤ × ℤ => p.1))
  have c := fst.comp (hp.comp (snd : Primrec fun p : ℤ × ℤ => p.2))
  have d := snd.comp (hp.comp (snd : Primrec fun p : ℤ × ℤ => p.2))
  refine (nat_lt.comp (nat_add.comp a d) (nat_add.comp c b)).of_eq fun p => ?_
  conv_rhs => rw [int_eq_parts p.1, int_eq_parts p.2]
  constructor <;> intro h <;> omega

/-! The Fourier-Motzkin layer is primitive recursive -/

lemma primrec_getD0 : Primrec₂ fun (l : List ℤ) (i : ℕ) => l.getD i 0 :=
  list_getD 0

lemma primrec_addL : Primrec₂ addL :=
  list_map (list_range.comp (nat_max.comp (list_length.comp fst) (list_length.comp snd)))
    (primrec_intAdd.comp (primrec_getD0.comp (fst.comp fst) snd)
      (primrec_getD0.comp (snd.comp fst) snd)).to₂

lemma primrec_scaleL : Primrec₂ scaleL :=
  list_map snd (primrec_intMul.comp (fst.comp fst) snd).to₂

lemma primrec_unitL : Primrec₂ unitL :=
  list_map (list_range.comp (succ.comp fst))
    (Primrec.ite (Primrec.eq.comp snd (fst.comp fst)) (snd.comp fst) (const 0)).to₂

lemma primrec_combine : Primrec₂ combine :=
  Primrec.pair
    (primrec_addL.comp
      (primrec_scaleL.comp (primrec_intNeg.comp (list_headI.comp (fst.comp snd)))
        (list_tail.comp (fst.comp fst)))
      (primrec_scaleL.comp (list_headI.comp (fst.comp fst)) (list_tail.comp (fst.comp snd))))
    (Primrec.or.comp (snd.comp fst) (snd.comp snd))

lemma primrec_elimStep : Primrec elimStep := by
  have hz : Primrec fun rows : List Row => rows.filter fun r => r.1.headI = 0 :=
    Primrec.listFilter (Primrec.eq.comp (list_headI.comp fst) (const 0))
  have hp : Primrec fun rows : List Row => rows.filter fun r => 0 < r.1.headI :=
    Primrec.listFilter (primrec_intLt.comp (const 0) (list_headI.comp fst))
  have hn : Primrec fun rows : List Row => rows.filter fun r => r.1.headI < 0 :=
    Primrec.listFilter (primrec_intLt.comp (list_headI.comp fst) (const 0))
  exact list_append.comp
    (list_map hz (Primrec.pair (list_tail.comp (fst.comp snd)) (snd.comp snd)).to₂)
    (list_flatMap hp (list_map (hn.comp fst) (primrec_combine.comp (snd.comp fst) snd).to₂).to₂)

lemma primrec_maxLen : Primrec maxLen :=
  (list_foldr (list_map Primrec.id (list_length.comp (fst.comp snd)).to₂) (const 0)
    (nat_max.comp (fst.comp snd) (snd.comp snd)).to₂).of_eq fun _ => rfl

lemma primrec_fmFeasible : Primrec fmFeasible := by
  have hit : Primrec fun rows : List Row => elimStep^[maxLen rows] rows :=
    nat_iterate primrec_maxLen Primrec.id (primrec_elimStep.comp snd).to₂
  have hall : PrimrecPred fun l : List Row => ∀ r ∈ l, r.2 = false :=
    PrimrecPred.forall_mem_list (Primrec.eq.comp snd (const false))
  refine ((hall.comp hit).decide).of_eq fun rows => ?_
  rw [fmFeasible, Bool.eq_iff_iff, List.all_eq_true, decide_eq_true_iff]
  simp

/-! Reachability and trimming are primitive recursive -/

lemma primrec_mem : PrimrecRel fun (a : ℕ) (l : List ℕ) => a ∈ l :=
  ((PrimrecRel.exists_mem_list (Primrec.eq : PrimrecRel (@Eq ℕ))).comp snd fst).of_eq
    fun p => by simp

lemma primrec_reachStep : Primrec₂ reachStep := by
  have hR : PrimrecRel fun (pr : ℕ × ℕ) (R : List ℕ) => pr.1 ∈ R :=
    primrec_mem.comp (fst.comp fst) snd
  exact list_append.comp snd (list_map ((PrimrecRel.listFilter hR).comp fst snd) (snd.comp snd).to₂)

lemma primrec_reachSet : Primrec₂ reachSet :=
  nat_iterate (succ.comp (list_length.comp fst)) (list_cons.comp snd (const []))
    (primrec_reachStep.comp (fst.comp fst) snd).to₂

lemma primrec_edges : Primrec fun x : Code => x.2.2.1 :=
  fst.comp (snd.comp snd)

lemma primrec_srcC : Primrec₂ srcC :=
  fst.comp ((list_getD (0, 0)).comp (primrec_edges.comp fst) snd)

lemma primrec_tgtC : Primrec₂ tgtC :=
  snd.comp ((list_getD (0, 0)).comp (primrec_edges.comp fst) snd)

lemma primrec_fwdPairs : Primrec₂ fwdPairs :=
  list_map snd (Primrec.pair (primrec_srcC.comp (fst.comp fst) snd)
    (primrec_tgtC.comp (fst.comp fst) snd)).to₂

lemma primrec_bwdPairs : Primrec₂ bwdPairs :=
  list_map snd (Primrec.pair (primrec_tgtC.comp (fst.comp fst) snd)
    (primrec_srcC.comp (fst.comp fst) snd)).to₂

lemma primrec_trimC : Primrec₂ trimC := by
  have hx : Primrec fun q : ℕ × (Code × List ℕ) => q.2.1 := fst.comp snd
  have hH : Primrec fun q : ℕ × (Code × List ℕ) => q.2.2 := snd.comp snd
  have h1 : PrimrecRel fun (i : ℕ) (c : Code × List ℕ) =>
      srcC c.1 i ∈ reachSet (fwdPairs c.1 c.2) c.1.1 :=
    primrec_mem.comp (primrec_srcC.comp hx fst)
      (primrec_reachSet.comp (primrec_fwdPairs.comp hx hH) (fst.comp hx))
  have h2 : PrimrecRel fun (i : ℕ) (c : Code × List ℕ) =>
      tgtC c.1 i ∈ reachSet (bwdPairs c.1 c.2) c.1.2.1 :=
    primrec_mem.comp (primrec_tgtC.comp hx fst)
      (primrec_reachSet.comp (primrec_bwdPairs.comp hx hH) (fst.comp (snd.comp hx)))
  have h3 : PrimrecRel fun (i : ℕ) (c : Code × List ℕ) =>
      srcC c.1 i ∈ reachSet (fwdPairs c.1 c.2) c.1.1 ∧
        tgtC c.1 i ∈ reachSet (bwdPairs c.1 c.2) c.1.2.1 := h1.and h2
  exact ((PrimrecRel.listFilter h3).comp snd Primrec.id).of_eq fun _ => rfl

/-! The payability systems and the decider are primitive recursive -/

lemma primrec_denProd : Primrec denProd :=
  (list_foldr (list_map Primrec.id (nat_max.comp (snd.comp snd) (const 1)).to₂) (const 1)
    (nat_mul.comp (fst.comp snd) (snd.comp snd)).to₂).of_eq fun l => by
      rw [denProd, List.prod_eq_foldr]
      rfl

lemma primrec_clearNum : Primrec clearNum :=
  list_map Primrec.id
    (Primrec.ite (Primrec.eq.comp (snd.comp snd) (const 0)) (const 0)
      (primrec_intMul.comp (fst.comp snd)
        (primrec_intCast.comp (nat_div.comp (primrec_denProd.comp fst) (snd.comp snd))))).to₂

lemma primrec_gensL : Primrec fun x : Code => x.2.2.2.2.1 :=
  fst.comp (snd.comp (snd.comp (snd.comp snd)))

lemma primrec_costsL : Primrec fun x : Code => x.2.2.2.2.2 :=
  snd.comp (snd.comp (snd.comp (snd.comp snd)))

lemma primrec_genNum : Primrec₂ genNum :=
  primrec_clearNum.comp ((list_getD []).comp (primrec_gensL.comp fst) snd)

lemma primrec_genDen : Primrec₂ genDen :=
  primrec_denProd.comp ((list_getD []).comp (primrec_gensL.comp fst) snd)

lemma primrec_costNum : Primrec₂ costNum :=
  primrec_clearNum.comp ((list_getD []).comp (primrec_costsL.comp fst) snd)

lemma primrec_costDen : Primrec₂ costDen :=
  primrec_denProd.comp ((list_getD []).comp (primrec_costsL.comp fst) snd)

lemma primrec_sumZ : Primrec fun l : List ℤ => l.sum :=
  (list_foldr Primrec.id (const 0) (primrec_intAdd.comp (fst.comp snd) (snd.comp snd)).to₂).of_eq
    fun l => by rw [List.sum_eq_foldr]; rfl

lemma primrec_coefM : Primrec fun p : Code × ℕ × ℕ => coefM p.1 p.2.1 p.2.2 := by
  have ha : Primrec fun p : Code × ℕ × ℕ => costNum p.1 p.2.1 := primrec_costNum.comp fst (fst.comp snd)
  have hb : Primrec fun p : Code × ℕ × ℕ => genNum p.1 p.2.2 := primrec_genNum.comp fst (snd.comp snd)
  have hk : Primrec fun p : Code × ℕ × ℕ => p.1.2.2.2.1 := fst.comp (snd.comp (snd.comp (snd.comp fst)))
  exact primrec_sumZ.comp (list_map (list_range.comp hk)
    (primrec_intMul.comp (primrec_getD0.comp (ha.comp fst) snd)
      (primrec_getD0.comp (hb.comp fst) snd)).to₂)

lemma primrec_numGens : Primrec numGens :=
  list_length.comp primrec_gensL

lemma primrec_rowE : Primrec₂ rowE := by
  have hr : Primrec fun p : Code × ℕ => numGens p.1 := primrec_numGens.comp fst
  have hD : Primrec fun p : Code × ℕ => (costDen p.1 p.2 : ℤ) :=
    primrec_intCast.comp (primrec_costDen.comp fst snd)
  have hM : Primrec fun p : Code × ℕ => (List.range (numGens p.1)).map fun j => coefM p.1 p.2 j :=
    list_map (list_range.comp hr)
      (primrec_coefM.comp (Primrec.pair (fst.comp fst) (Primrec.pair (snd.comp fst) snd))).to₂
  exact primrec_addL.comp
    (primrec_addL.comp hM (primrec_unitL.comp (nat_add.comp hr (primrec_srcC.comp fst snd)) hD))
    (primrec_unitL.comp (nat_add.comp hr (primrec_tgtC.comp fst snd)) (primrec_intNeg.comp hD))

lemma primrec_rowsC : Primrec fun p : Code × List ℕ × ℕ => rowsC p.1 p.2.1 p.2.2 := by
  have hx : Primrec fun p : Code × List ℕ × ℕ => p.1 := fst
  have hr : Primrec fun p : Code × List ℕ × ℕ => numGens p.1 := primrec_numGens.comp hx
  have hS : Primrec fun p : Code × List ℕ × ℕ => numGens p.1 + p.1.1 :=
    nat_add.comp hr (fst.comp hx)
  have hZ : Primrec fun p : Code × List ℕ × ℕ => numGens p.1 + p.1.2.1 :=
    nat_add.comp hr (fst.comp (snd.comp hx))
  have hunit : Primrec fun p : Code × List ℕ × ℕ =>
      (List.range (numGens p.1)).map (fun j => ((unitL j 1, false) : Row)) :=
    list_map (list_range.comp hr) (Primrec.pair (primrec_unitL.comp snd (const 1)) (const false)).to₂
  have hrow : ∀ {f : Code × List ℕ × ℕ → ℕ} {z : ℤ}, Primrec f →
      Primrec fun p : Code × List ℕ × ℕ => ((unitL (f p) z, false) : Row) :=
    fun hf => Primrec.pair (primrec_unitL.comp hf (const _)) (const false)
  have hmid : Primrec fun p : Code × List ℕ × ℕ =>
      ([(unitL (numGens p.1 + p.1.1) 1, false), (unitL (numGens p.1 + p.1.1) (-1), false),
        (unitL (numGens p.1 + p.1.2.1) 1, false), (unitL (numGens p.1 + p.1.2.1) (-1), false)] :
        List Row) :=
    list_cons.comp (hrow hS) (list_cons.comp (hrow hS) (list_cons.comp (hrow hZ)
      (list_cons.comp (hrow hZ) (const []))))
  have hedges : Primrec fun p : Code × List ℕ × ℕ =>
      p.2.1.map (fun f => ((rowE p.1 f, false) : Row)) :=
    list_map (fst.comp snd) (Primrec.pair (primrec_rowE.comp (fst.comp fst) snd) (const false)).to₂
  have hlast : Primrec fun p : Code × List ℕ × ℕ => ([(rowE p.1 p.2.2, true)] : List Row) :=
    list_cons.comp (Primrec.pair (primrec_rowE.comp fst (snd.comp snd)) (const true)) (const [])
  exact list_append.comp (list_append.comp (list_append.comp hunit hmid) hedges) hlast

lemma primrec_payStepC : Primrec₂ payStepC := by
  have hg : Primrec fun q : ℕ × (Code × List ℕ) => (q.2.1, q.2.2, q.1) :=
    Primrec.pair (fst.comp snd) (Primrec.pair (snd.comp snd) fst)
  have hrows : Primrec fun q : ℕ × (Code × List ℕ) => rowsC q.2.1 q.2.2 q.1 :=
    (primrec_rowsC.comp hg).of_eq fun _ => rfl
  have h1 : Primrec fun q : ℕ × (Code × List ℕ) => fmFeasible (rowsC q.2.1 q.2.2 q.1) :=
    primrec_fmFeasible.comp hrows
  have hpay0 : Primrec fun q : ℕ × (Code × List ℕ) => payC q.2.1 q.2.2 q.1 :=
    h1.of_eq fun q => by rw [payC]
  have hpay : PrimrecRel fun (e : ℕ) (c : Code × List ℕ) => payC c.1 c.2 e = false :=
    Primrec.eq.comp hpay0 (const false)
  refine (primrec_trimC.comp fst ((PrimrecRel.listFilter hpay).comp snd Primrec.id)).of_eq
    fun c => ?_
  rw [payStepC]
  congr 1
  apply List.filter_congr
  intro e _
  simp

theorem primrec_decideC : Primrec decideC := by
  have hit : Primrec fun x : Code =>
      (payStepC x)^[x.2.2.1.length] (trimC x (List.range x.2.2.1.length)) :=
    nat_iterate (list_length.comp primrec_edges)
      (primrec_trimC.comp Primrec.id (list_range.comp (list_length.comp primrec_edges)))
      primrec_payStepC
  refine ((Primrec.eq.comp (list_length.comp hit) (const 0)).decide).of_eq fun x => ?_
  rw [decideC]
  cases ((payStepC x)^[x.2.2.1.length] (trimC x (List.range x.2.2.1.length))) <;> simp

theorem decidability_holds : decidability :=
  ⟨decideC, primrec_decideC.to_comp, fun x hSZ hA => decideC_iff x hSZ hA⟩

end Collatz.L7708
