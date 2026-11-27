/-
Collatz/ModelsComputation/L7708_FiniteLexicographicPathSynthesis/Decide.lean -- part of the
proof of claim L7708: the decision procedure on codes and its
correctness.
-/
import Collatz.ModelsComputation.L7708_FiniteLexicographicPathSynthesis.Payment
import Collatz.ModelsComputation.L7708_FiniteLexicographicPathSynthesis.FourierMotzkin
import Collatz.ModelsComputation.L7708_FiniteLexicographicPathSynthesis.Reach

namespace Collatz.L7708

/-! The decision procedure on codes -/

/-- The source of the edge with index `i` of a code. -/
def srcC (x : Code) (i : ℕ) : ℕ := (x.2.2.1.getD i (0, 0)).1

/-- The target of the edge with index `i` of a code. -/
def tgtC (x : Code) (i : ℕ) : ℕ := (x.2.2.1.getD i (0, 0)).2

/-- The pairs `(source, target)` of the listed edges. -/
def fwdPairs (x : Code) (H : List ℕ) : List (ℕ × ℕ) :=
  H.map fun i => (srcC x i, tgtC x i)

/-- The reversed pairs `(target, source)` of the listed edges. -/
def bwdPairs (x : Code) (H : List ℕ) : List (ℕ × ℕ) :=
  H.map fun i => (tgtC x i, srcC x i)

/-- Trimming on edge index lists. -/
def trimC (x : Code) (H : List ℕ) : List ℕ :=
  H.filter fun i => srcC x i ∈ reachSet (fwdPairs x H) x.1 ∧
    tgtC x i ∈ reachSet (bwdPairs x H) x.2.1

/-- The product of the (zero-corrected) denominators of a list of rationals. -/
def denProd (l : List (ℤ × ℕ)) : ℕ :=
  (l.map fun q => max q.2 1).prod

/-- The integer numerators of a list of rationals over the common denominator `denProd`. -/
def clearNum (l : List (ℤ × ℕ)) : List ℤ :=
  l.map fun q => if q.2 = 0 then 0 else q.1 * ((denProd l / q.2 : ℕ) : ℤ)

/-- The integer form of the generator `j`. -/
def genNum (x : Code) (j : ℕ) : List ℤ := clearNum (x.2.2.2.2.1.getD j [])

/-- The scale of the integer form of the generator `j`. -/
def genDen (x : Code) (j : ℕ) : ℕ := denProd (x.2.2.2.2.1.getD j [])

/-- The integer form of the cost functional of the edge `f`. -/
def costNum (x : Code) (f : ℕ) : List ℤ := clearNum (x.2.2.2.2.2.getD f [])

/-- The scale of the integer form of the cost functional of the edge `f`. -/
def costDen (x : Code) (f : ℕ) : ℕ := denProd (x.2.2.2.2.2.getD f [])

/-- The integer dot product over the first `k` coordinates. -/
def dotK (k : ℕ) (a b : List ℤ) : ℤ :=
  ((List.range k).map fun i => a.getD i 0 * b.getD i 0).sum

/-- The scaled cost of the edge `f` at the generator `j`. -/
def coefM (x : Code) (f j : ℕ) : ℤ :=
  dotK x.2.2.2.1 (costNum x f) (genNum x j)

/-- The number of generators. -/
abbrev numGens (x : Code) : ℕ := x.2.2.2.2.1.length

/-- The scaled reduced-cost row of the edge `f`: variables `j < r` are the generator
coefficients and `r + v` the potential of the vertex `v`. -/
def rowE (x : Code) (f : ℕ) : List ℤ :=
  addL (addL ((List.range (numGens x)).map fun j => coefM x f j)
    (unitL (numGens x + srcC x f) (costDen x f))) (unitL (numGens x + tgtC x f) (-(costDen x f : ℤ)))

/-- The payability system of the edge `e` on the listed edges `H`. -/
def rowsC (x : Code) (H : List ℕ) (e : ℕ) : List Row :=
  (List.range (numGens x)).map (fun j => (unitL j 1, false)) ++
    [(unitL (numGens x + x.1) 1, false), (unitL (numGens x + x.1) (-1), false),
      (unitL (numGens x + x.2.1) 1, false), (unitL (numGens x + x.2.1) (-1), false)] ++
    H.map (fun f => (rowE x f, false)) ++ [(rowE x e, true)]

/-- Payability decided by Fourier-Motzkin elimination. -/
def payC (x : Code) (H : List ℕ) (e : ℕ) : Bool :=
  fmFeasible (rowsC x H e)

/-- One stage of maximal payment on edge index lists. -/
def payStepC (x : Code) (H : List ℕ) : List ℕ :=
  trimC x (H.filter fun e => !payC x H e)

/-- The decider: after `|E|` stages of maximal payment no edge remains. -/
def decideC (x : Code) : Bool :=
  ((payStepC x)^[x.2.2.1.length] (trimC x (List.range x.2.2.1.length))).isEmpty

/-! Edge index lists and edge sets -/

/-- The edge set listed by an index list. -/
def toSetC (x : Code) (H : List ℕ) : Set (Fin x.2.2.1.length) :=
  {e | e.val ∈ H}

/-- Every listed index is an edge. -/
def ValidC (x : Code) (H : List ℕ) : Prop :=
  ∀ i ∈ H, i < x.2.2.1.length

lemma srcC_eq (x : Code) (e : Fin x.2.2.1.length) : srcC x e = x.graph.src e := by
  simp [srcC, Code.graph]

lemma tgtC_eq (x : Code) (e : Fin x.2.2.1.length) : tgtC x e = x.graph.tgt e := by
  simp [tgtC, Code.graph]

lemma reach_iff_fwd (x : Code) {H : List ℕ} (hH : ValidC x H) (u v : ℕ) :
    x.graph.Reach (toSetC x H) u v ↔ Relation.ReflTransGen (PairRel (fwdPairs x H)) u v := by
  constructor
  · rintro ⟨w, hw⟩
    induction w generalizing u with
    | nil =>
      rw [(Graph.isWalk_nil _ _ _ _).1 hw]
    | cons e w ih =>
      obtain ⟨he, hsrc, hw⟩ := hw
      refine Relation.ReflTransGen.head ?_ (ih _ hw)
      refine List.mem_map.2 ⟨e, he, ?_⟩
      rw [srcC_eq, tgtC_eq, hsrc]
  · intro h
    induction h using Relation.ReflTransGen.head_induction_on with
    | refl => exact ⟨[], rfl⟩
    | head hac _ ih =>
      obtain ⟨w, hw⟩ := ih
      obtain ⟨i, hi, hp⟩ := List.mem_map.1 hac
      let e : Fin x.2.2.1.length := ⟨i, hH i hi⟩
      have hs : srcC x i = x.graph.src e := srcC_eq x e
      have ht : tgtC x i = x.graph.tgt e := tgtC_eq x e
      rw [Prod.mk.injEq] at hp
      refine ⟨e :: w, hi, by rw [← hs, hp.1], ?_⟩
      rw [← ht, hp.2]
      exact hw

lemma reach_iff_bwd (x : Code) {H : List ℕ} (hH : ValidC x H) (u v : ℕ) :
    x.graph.Reach (toSetC x H) u v ↔ Relation.ReflTransGen (PairRel (bwdPairs x H)) v u := by
  have hrel : PairRel (bwdPairs x H) = Function.swap (PairRel (fwdPairs x H)) := by
    funext a b
    simp only [PairRel, bwdPairs, fwdPairs, Function.swap, List.mem_map, Prod.mk.injEq,
      eq_iff_iff]
    constructor
    · rintro ⟨i, hi, h1, h2⟩
      exact ⟨i, hi, h2, h1⟩
    · rintro ⟨i, hi, h1, h2⟩
      exact ⟨i, hi, h2, h1⟩
  rw [hrel, Relation.reflTransGen_swap, reach_iff_fwd x hH]

lemma validC_filter (x : Code) {H : List ℕ} (hH : ValidC x H) (p : ℕ → Bool) :
    ValidC x (H.filter p) :=
  fun i hi => hH i (List.mem_filter.1 hi).1

lemma validC_trimC (x : Code) {H : List ℕ} (hH : ValidC x H) : ValidC x (trimC x H) :=
  validC_filter x hH _

lemma toSetC_trimC (x : Code) {H : List ℕ} (hH : ValidC x H) :
    toSetC x (trimC x H) = x.graph.trim (toSetC x H) := by
  ext e
  change e.val ∈ trimC x H ↔ (e.val ∈ H ∧ x.graph.Reach (toSetC x H) x.1 (x.graph.src e) ∧
    x.graph.Reach (toSetC x H) (x.graph.tgt e) x.2.1)
  rw [reach_iff_fwd x hH, reach_iff_bwd x hH]
  simp only [trimC, List.mem_filter, decide_eq_true_eq, mem_reachSet, srcC_eq, tgtC_eq]

/-! Clearing denominators in a code -/

lemma denProd_pos (l : List (ℤ × ℕ)) : 0 < denProd l :=
  List.prod_pos fun a ha => by
    obtain ⟨q, -, rfl⟩ := List.mem_map.1 ha
    exact lt_of_lt_of_le Nat.one_pos (le_max_right _ _)

lemma clearNum_getD (l : List (ℤ × ℕ)) (i : ℕ) :
    ((clearNum l).getD i 0 : ℚ) = denProd l * ratOf (l.getD i (0, 1)) := by
  by_cases hi : i < l.length
  · have hi' : i < (clearNum l).length := by simp [clearNum, hi]
    rw [List.getD_eq_getElem _ _ hi', List.getD_eq_getElem _ _ hi]
    simp only [clearNum, List.getElem_map]
    set q := l[i]
    by_cases hq : q.2 = 0
    · simp [hq, ratOf]
    · have hdvd : q.2 ∣ denProd l := List.dvd_prod (List.mem_map.2 ⟨q, List.getElem_mem hi,
        by simp only [max_eq_left (Nat.one_le_iff_ne_zero.2 hq)]⟩)
      have hq' : (q.2 : ℚ) ≠ 0 := by exact_mod_cast hq
      simp only [hq, ↓reduceIte, ratOf]
      rw [Int.cast_mul, Int.cast_natCast, Nat.cast_div hdvd hq']
      field_simp
  · rw [not_lt] at hi
    rw [List.getD_eq_default _ _ (by simpa [clearNum] using hi), List.getD_eq_default _ _ hi]
    simp [ratOf]

lemma gens_mul (x : Code) (j : Fin (numGens x)) (i : Fin x.2.2.2.1) :
    (genDen x j : ℚ) * x.gens j i = (genNum x j).getD i 0 := by
  rw [genNum, clearNum_getD, genDen]
  unfold Code.gens
  rw [List.getD_eq_getElem _ _ j.2]
  rfl

lemma costs_mul (x : Code) (f : Fin x.2.2.1.length) (i : Fin x.2.2.2.1) :
    (costDen x f : ℚ) * x.costs f i = (costNum x f).getD i 0 := by
  rw [costNum, clearNum_getD, costDen, Code.costs]

lemma sum_map_range {M : Type} [AddCommMonoid M] (k : ℕ) (F : ℕ → M) :
    ((List.range k).map F).sum = ∑ i ∈ Finset.range k, F i := by
  induction k with
  | zero => simp
  | succ k ih => rw [List.range_succ, List.map_append, List.sum_append, ih, Finset.sum_range_succ]
                 simp

/-- The cone point of an assignment: generator coefficients `a j * genDen j`. -/
def thetaOf (x : Code) (a : ℕ → ℚ) : Fin x.2.2.2.1 → ℚ :=
  ∑ j : Fin (numGens x), (a j * genDen x j) • x.gens j

lemma costDen_mul_linCost (x : Code) (a : ℕ → ℚ) (f : Fin x.2.2.1.length) :
    (costDen x f : ℚ) * linCost x.costs (thetaOf x a) f =
      ∑ j ∈ Finset.range (numGens x), (coefM x f j : ℚ) * a j := by
  calc (costDen x f : ℚ) * linCost x.costs (thetaOf x a) f
      = ∑ i : Fin x.2.2.2.1, ∑ j : Fin (numGens x),
          a j * (((costNum x f).getD i 0 : ℚ) * (genNum x j).getD i 0) := by
        rw [linCost, Finset.mul_sum]
        refine Finset.sum_congr rfl fun i _ => ?_
        rw [thetaOf, Finset.sum_apply, Finset.mul_sum, Finset.mul_sum]
        refine Finset.sum_congr rfl fun j _ => ?_
        rw [← costs_mul, ← gens_mul, Pi.smul_apply, smul_eq_mul]
        ring
    _ = ∑ j : Fin (numGens x), a j * ∑ i : Fin x.2.2.2.1,
          ((costNum x f).getD i 0 : ℚ) * (genNum x j).getD i 0 := by
        rw [Finset.sum_comm]
        exact Finset.sum_congr rfl fun j _ => by rw [Finset.mul_sum]
    _ = ∑ j ∈ Finset.range (numGens x), (coefM x f j : ℚ) * a j := by
        rw [← Fin.sum_univ_eq_sum_range (fun j => (coefM x f j : ℚ) * a j)]
        refine Finset.sum_congr rfl fun j _ => ?_
        rw [coefM, dotK, sum_map_range, mul_comm]
        push_cast
        rw [← Fin.sum_univ_eq_sum_range]

lemma evalL_rowE (x : Code) (a : ℕ → ℚ) (f : Fin x.2.2.1.length) :
    evalL (rowE x f) a = costDen x f *
      x.graph.reduced (linCost x.costs (thetaOf x a)) (fun v => a (numGens x + v)) f := by
  rw [rowE, evalL_addL, evalL_addL, evalL_map_range, evalL_unitL, evalL_unitL, Graph.reduced,
    mul_sub, mul_add, costDen_mul_linCost, srcC_eq, tgtC_eq]
  push_cast
  ring

/-! Payability by Fourier-Motzkin -/

lemma sat_rowsC_iff (x : Code) (H : List ℕ) (e : ℕ) (a : ℕ → ℚ) :
    Sat (rowsC x H e) a ↔ (∀ j < numGens x, 0 ≤ a j) ∧ a (numGens x + x.1) = 0 ∧
      a (numGens x + x.2.1) = 0 ∧ (∀ f ∈ H, 0 ≤ evalL (rowE x f) a) ∧
      0 < evalL (rowE x e) a := by
  simp only [Sat, rowsC, List.mem_append, List.mem_map, List.mem_range, List.mem_cons,
    List.not_mem_nil, or_false]
  constructor
  · intro h
    have hS1 := h _ (Or.inl (Or.inl (Or.inr (Or.inl rfl))))
    have hS2 := h _ (Or.inl (Or.inl (Or.inr (Or.inr (Or.inl rfl)))))
    have hZ1 := h _ (Or.inl (Or.inl (Or.inr (Or.inr (Or.inr (Or.inl rfl))))))
    have hZ2 := h _ (Or.inl (Or.inl (Or.inr (Or.inr (Or.inr (Or.inr rfl))))))
    simp only [RowSat, evalL_unitL] at hS1 hS2 hZ1 hZ2
    refine ⟨fun j hj => ?_, by push_cast at hS1 hS2; linarith [hS1.1, hS2.1],
      by push_cast at hZ1 hZ2; linarith [hZ1.1, hZ2.1], fun f hf => ?_, ?_⟩
    · have := h _ (Or.inl (Or.inl (Or.inl ⟨j, hj, rfl⟩)))
      simpa [RowSat, evalL_unitL] using this.1
    · exact (h _ (Or.inl (Or.inr ⟨f, hf, rfl⟩))).1
    · exact (h _ (Or.inr rfl)).2 rfl
  · rintro ⟨hj, hS, hZ, hf, he⟩ r hr
    rcases hr with ((⟨j, hjr, rfl⟩ | rfl | rfl | rfl | rfl) | ⟨f, hfH, rfl⟩) | rfl
    · simpa [RowSat, evalL_unitL] using hj j hjr
    · simp [RowSat, evalL_unitL, hS]
    · simp [RowSat, evalL_unitL, hS]
    · simp [RowSat, evalL_unitL, hZ]
    · simp [RowSat, evalL_unitL, hZ]
    · exact ⟨hf f hfH, fun h => by simp at h⟩
    · exact ⟨he.le, fun _ => he⟩

lemma payC_iff (x : Code) {H : List ℕ} (hH : ValidC x H) (e : Fin x.2.2.1.length)
    (he : e.val ∈ H) :
    payC x H e = true ↔ x.graph.Payable x.gens x.costs (toSetC x H) e := by
  rw [payC, fmFeasible_iff]
  constructor
  · rintro ⟨a, ha⟩
    obtain ⟨hj, hS, hZ, hf, hpos⟩ := (sat_rowsC_iff x H e a).1 ha
    refine ⟨he, thetaOf x a, ?_, fun v => a (numGens x + v), ?_, ?_, fun f hfH => ?_, ?_⟩
    · refine ⟨fun j => a j * genDen x j, fun j => mul_nonneg (hj j j.2) (Nat.cast_nonneg _), ?_⟩
      unfold thetaOf
      exact Finset.sum_congr rfl fun j _ => rfl
    · exact hS
    · exact hZ
    · have h := hf f hfH
      rw [evalL_rowE] at h
      exact (mul_nonneg_iff_of_pos_left (by exact_mod_cast denProd_pos _)).1 h
    · rw [evalL_rowE] at hpos
      exact (mul_pos_iff_of_pos_left (by exact_mod_cast denProd_pos _)).1 hpos
  · rintro ⟨-, θ, ⟨μ, hμ, hθ⟩, p, hS, hZ, hf, hpos⟩
    let a : ℕ → ℚ := fun i => if h : i < numGens x then μ ⟨i, h⟩ / genDen x i
      else p (i - numGens x)
    have hθa : thetaOf x a = θ := by
      rw [hθ, thetaOf]
      refine Finset.sum_congr rfl fun j _ => ?_
      have hD : (genDen x j : ℚ) ≠ 0 := by exact_mod_cast (denProd_pos _).ne'
      simp only [a, j.2, ↓reduceDIte]
      rw [div_mul_cancel₀ _ hD]
    have hpa : (fun v => a (numGens x + v)) = p := by
      funext v
      simp [a]
    refine ⟨a, (sat_rowsC_iff x H e a).2 ⟨fun j hj => ?_, ?_, ?_, fun f hfH => ?_, ?_⟩⟩
    · simp only [a, hj, ↓reduceDIte]
      exact div_nonneg (hμ _) (Nat.cast_nonneg _)
    · exact (congrFun hpa x.1).trans hS
    · exact (congrFun hpa x.2.1).trans hZ
    · let f' : Fin x.2.2.1.length := ⟨f, hH f hfH⟩
      have := evalL_rowE x a f'
      simp only [f'] at this
      rw [this, hθa, hpa]
      exact mul_nonneg (Nat.cast_nonneg _) (hf f' hfH)
    · rw [evalL_rowE, hθa, hpa]
      exact mul_pos (by exact_mod_cast denProd_pos _) hpos

lemma toSetC_payStepC (x : Code) {H : List ℕ} (hH : ValidC x H) :
    toSetC x (payStepC x H) = x.graph.payStep x.gens x.costs (toSetC x H) := by
  rw [payStepC, toSetC_trimC x (validC_filter x hH _), Graph.payStep]
  congr 1
  ext e
  change e.val ∈ H.filter (fun e => !payC x H e) ↔
    (e.val ∈ H ∧ ¬ x.graph.Payable x.gens x.costs (toSetC x H) e)
  rw [List.mem_filter, Bool.not_eq_true']
  constructor
  · rintro ⟨he, hp⟩
    refine ⟨he, fun h => ?_⟩
    rw [← payC_iff x hH e he, hp] at h
    exact Bool.false_ne_true h
  · rintro ⟨he, hp⟩
    refine ⟨he, ?_⟩
    cases h : payC x H e
    · rfl
    · exact absurd ((payC_iff x hH e he).1 h) hp

lemma iterate_payStepC (x : Code) {H : List ℕ} (hH : ValidC x H) :
    ∀ n, ValidC x ((payStepC x)^[n] H) ∧
      toSetC x ((payStepC x)^[n] H) = (x.graph.payStep x.gens x.costs)^[n] (toSetC x H) := by
  intro n
  induction n with
  | zero => exact ⟨hH, rfl⟩
  | succ n ih =>
    rw [Function.iterate_succ_apply', Function.iterate_succ_apply']
    exact ⟨validC_trimC x (validC_filter x ih.1 _), by rw [toSetC_payStepC x ih.1, ih.2]⟩

lemma exists_trim_iterate {V E : Type} (G : Graph V E) {k r : ℕ} (g : Fin r → Fin k → ℚ)
    (L : E → Fin k → ℚ) (H : Set E) :
    ∀ n, ∃ H', (G.payStep g L)^[n] (G.trim H) = G.trim H' := by
  intro n
  cases n with
  | zero => exact ⟨H, rfl⟩
  | succ n =>
    rw [Function.iterate_succ_apply']
    exact ⟨_, rfl⟩

theorem decideC_iff (x : Code) (hSZ : x.graph.start ≠ x.graph.finish)
    (hA : x.graph.Absorbing) : decideC x = true ↔ x.graph.TupleExists x.gens x.costs := by
  have hv0 : ValidC x (List.range x.2.2.1.length) := fun i hi => List.mem_range.1 hi
  have h0 : toSetC x (trimC x (List.range x.2.2.1.length)) = x.graph.trim Set.univ := by
    rw [toSetC_trimC x hv0]
    congr 1
    ext e
    simp [toSetC]
  obtain ⟨hv, hset⟩ := iterate_payStepC x (validC_trimC x hv0) x.2.2.1.length
  rw [h0] at hset
  rw [maxPayment_holds _ _ x.graph _ _ x.gens x.costs hSZ hA, Fintype.card_fin, decideC,
    List.isEmpty_iff]
  obtain ⟨H', hH'⟩ := exists_trim_iterate x.graph x.gens x.costs Set.univ x.2.2.1.length
  rw [hH', x.graph.hasComplete_trim_iff_nonempty hSZ, ← hH', ← hset, Set.not_nonempty_iff_eq_empty]
  constructor
  · intro h
    rw [h]
    ext e
    simp [toSetC]
  · intro h
    set l := (payStepC x)^[x.2.2.1.length] (trimC x (List.range x.2.2.1.length))
    cases hl : l with
    | nil => rfl
    | cons i t =>
      have hi : i < x.2.2.1.length := hv i (by rw [hl]; exact List.mem_cons_self)
      have : (⟨i, hi⟩ : Fin x.2.2.1.length) ∈ toSetC x l := by
        simp [toSetC, hl]
      rw [h] at this
      exact absurd this (Set.notMem_empty _)

end Collatz.L7708
