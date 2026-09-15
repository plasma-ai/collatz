import Mathlib.Analysis.InnerProductSpace.PiL2
import Mathlib.Data.List.Chain
import Mathlib.Tactic

/-!
# Matrix-lift product and Euclidean norm identities

Exploratory formalization of the Construction and Lemmas 3–4 of
`mather_language_lift.md` at revision 37d5c2f5c2a4bf0437a24e46e1b029644ce34938.
Coordinates are vertex × matrix coordinate, with target rows and source columns.
Lists are chronological: the newest factor multiplies on the left.
This source is outside the accepted corpus import closure.
-/

set_option autoImplicit false

noncomputable section

open scoped BigOperators Matrix

namespace MatrixLiftLemmas34

variable {V E S : Type*} {d : ℕ}

/-- One potentially occupied block, with output vertex first. -/
def block [DecidableEq V] (v u : V) (M : Matrix (Fin d) (Fin d) ℂ) :
    Matrix (V × Fin d) (V × Fin d) ℂ :=
  fun a b => if a.1 = v ∧ b.1 = u then M a.2 b.2 else 0

theorem block_entry [DecidableEq V] (v u a b : V)
    (M : Matrix (Fin d) (Fin d) ℂ) (i j : Fin d) :
    block v u M (a, i) (b, j) = if a = v ∧ b = u then M i j else 0 := rfl

@[simp] theorem block_zero [DecidableEq V] (v u : V) :
    block v u (0 : Matrix (Fin d) (Fin d) ℂ) = 0 := by
  ext a b
  simp [block]

theorem block_mul [Fintype V] [DecidableEq V] (v' u' v u : V)
    (N M : Matrix (Fin d) (Fin d) ℂ) :
    block v' u' N * block v u M =
      if u' = v then block v' u (N * M) else 0 := by
  ext ⟨a, i⟩ ⟨b, j⟩
  by_cases ha : a = v' <;> by_cases hb : b = u <;>
    by_cases h : u' = v <;>
    simp [Matrix.mul_apply, block, Fintype.sum_prod_type, ha, hb, h,
      ite_mul, mul_ite, eq_comm]

/-- A list is in time order; reversal puts the latest factor on the left. -/
def chronologicalProduct {T F : Type*} [Monoid F] (f : T → F) (es : List T) : F :=
  (es.map f).reverse.prod

@[simp] theorem chronologicalProduct_nil {T F : Type*} [Monoid F] (f : T → F) :
    chronologicalProduct f [] = 1 := rfl

@[simp] theorem chronologicalProduct_cons {T F : Type*} [Monoid F]
    (f : T → F) (e : T) (es : List T) :
    chronologicalProduct f (e :: es) = chronologicalProduct f es * f e := by
  simp [chronologicalProduct, List.prod_append]

@[simp] theorem chronologicalProduct_singleton {T F : Type*} [Monoid F]
    (f : T → F) (e : T) : chronologicalProduct f [e] = f e := by simp

theorem chronologicalProduct_append {T F : Type*} [Monoid F]
    (f : T → F) (es fs : List T) :
    chronologicalProduct f (es ++ fs) =
      chronologicalProduct f fs * chronologicalProduct f es := by
  simp [chronologicalProduct, List.prod_append]

/-- Compatibility uses only consecutive endpoints, independently of matrices. -/
abbrev Compatible (s t : E → V) (es : List E) : Prop :=
  es.IsChain (fun e f => t e = s f)

theorem compatible_iff_adjacent (s t : E → V) (es : List E) :
    Compatible s t es ↔ ∀ (i : ℕ) (_hi : i + 1 < es.length),
      t es[i] = s es[i + 1] :=
  List.isChain_iff_getElem

@[simp] theorem compatible_nil (s t : E → V) : Compatible s t [] := .nil

@[simp] theorem compatible_singleton (s t : E → V) (e : E) :
    Compatible s t [e] := .singleton e

@[simp] theorem compatible_cons_cons (s t : E → V) (e f : E) (es : List E) :
    Compatible s t (e :: f :: es) ↔ t e = s f ∧ Compatible s t (f :: es) :=
  List.isChain_cons_cons

/-- Each edge carries its labelled matrix in (target, source). -/
def edgeMatrix [DecidableEq V] (s t : E → V) (label : E → S)
    (A : S → Matrix (Fin d) (Fin d) ℂ) (e : E) :=
  block (t e) (s e) (A (label e))

theorem product_cases [Fintype V] [DecidableEq V]
    (s t : E → V) (label : E → S) (A : S → Matrix (Fin d) (Fin d) ℂ)
    (es : List E) (hne : es ≠ []) :
    chronologicalProduct (edgeMatrix s t label A) es =
      if Compatible s t es then
        block (t (es.getLast hne)) (s (es.head hne))
          (chronologicalProduct (fun e => A (label e)) es)
      else 0 := by
  classical
  induction es with
  | nil => exact (hne rfl).elim
  | cons e es ih =>
    cases es with
    | nil => simp [edgeMatrix]
    | cons f fs =>
      rw [chronologicalProduct_cons, ih (by simp)]
      by_cases hc : Compatible s t (f :: fs) <;>
        by_cases he : t e = s f <;>
        simp [hc, he, edgeMatrix, block_mul, List.getLast,
          (eq_comm : s f = t e ↔ t e = s f)]

theorem product_compatible [Fintype V] [DecidableEq V]
    (s t : E → V) (label : E → S) (A : S → Matrix (Fin d) (Fin d) ℂ)
    (es : List E) (hne : es ≠ []) (hc : Compatible s t es) :
    chronologicalProduct (edgeMatrix s t label A) es =
      block (t (es.getLast hne)) (s (es.head hne))
        (chronologicalProduct (fun e => A (label e)) es) := by
  rw [product_cases s t label A es hne, if_pos hc]

theorem product_incompatible [Fintype V] [DecidableEq V]
    (s t : E → V) (label : E → S) (A : S → Matrix (Fin d) (Fin d) ℂ)
    (es : List E) (hc : ¬ Compatible s t es) :
    chronologicalProduct (edgeMatrix s t label A) es = 0 := by
  have hne : es ≠ [] := by
    intro h
    subst es
    exact hc (compatible_nil s t)
  rw [product_cases s t label A es hne, if_neg hc]

/-! ## Actual Euclidean operators -/

/-- Matrix action on the square-sum Euclidean space, bundled continuously. -/
def matrixOperator {ι : Type*} [Fintype ι] [DecidableEq ι]
    (M : Matrix ι ι ℂ) : EuclideanSpace ℂ ι →L[ℂ] EuclideanSpace ℂ ι :=
  LinearMap.toContinuousLinearMap (Matrix.toEuclideanLin M)

theorem matrixOperator_apply {ι : Type*} [Fintype ι] [DecidableEq ι]
    (M : Matrix ι ι ℂ) (x : EuclideanSpace ℂ ι) (i : ι) :
    matrixOperator M x i = ∑ j, M i j * x j := rfl

@[simp] theorem matrixOperator_zero {ι : Type*} [Fintype ι] [DecidableEq ι] :
    matrixOperator (0 : Matrix ι ι ℂ) = 0 := by
  ext x i
  simp [matrixOperator_apply]

@[simp] theorem matrixOperator_one {ι : Type*} [Fintype ι] [DecidableEq ι] :
    matrixOperator (1 : Matrix ι ι ℂ) = ContinuousLinearMap.id ℂ _ := by
  ext x i
  simp [matrixOperator_apply, Matrix.one_apply]

theorem matrixOperator_mul {ι : Type*} [Fintype ι] [DecidableEq ι]
    (M N : Matrix ι ι ℂ) :
    matrixOperator (M * N) = (matrixOperator M).comp (matrixOperator N) := by
  change LinearMap.toContinuousLinearMap (Matrix.toLpLin 2 2 (M * N)) = _
  rw [Matrix.toLpLin_mul_same]
  rfl

theorem matrixOperator_product {T ι : Type*} [Fintype ι] [DecidableEq ι]
    (f : T → Matrix ι ι ℂ) (es : List T) :
    matrixOperator (chronologicalProduct f es) =
      chronologicalProduct (fun e => matrixOperator (f e)) es := by
  induction es with
  | nil =>
    simp only [chronologicalProduct_nil, matrixOperator_one]
    rfl
  | cons e es ih =>
    simp only [chronologicalProduct_cons, matrixOperator_mul, ih]
    rfl

/-- Read just the specified input block. -/
def inputBlock [Fintype V] (u : V) :
    EuclideanSpace ℂ (V × Fin d) →L[ℂ] EuclideanSpace ℂ (Fin d) :=
  LinearMap.toContinuousLinearMap
    { toFun := fun x => WithLp.toLp 2 (fun i => x (u, i))
      map_add' := fun x y => by ext i; rfl
      map_smul' := fun c x => by ext i; rfl }

theorem inputBlock_apply [Fintype V] (u : V)
    (x : EuclideanSpace ℂ (V × Fin d)) (i : Fin d) :
    inputBlock u x i = x (u, i) := rfl

/-- Place a vector in the specified output block and put zero elsewhere. -/
def outputBlock [Fintype V] [DecidableEq V] (v : V) :
    EuclideanSpace ℂ (Fin d) →L[ℂ] EuclideanSpace ℂ (V × Fin d) :=
  LinearMap.toContinuousLinearMap
    { toFun := fun y => WithLp.toLp 2 (fun a => if a.1 = v then y a.2 else 0)
      map_add' := fun x y => by
        ext ⟨a, i⟩
        by_cases h : a = v <;> simp [h]
      map_smul' := fun c x => by
        ext ⟨a, i⟩
        by_cases h : a = v <;> simp [h] }

theorem outputBlock_apply [Fintype V] [DecidableEq V] (v a : V)
    (y : EuclideanSpace ℂ (Fin d)) (i : Fin d) :
    outputBlock v y (a, i) = if a = v then y i else 0 := rfl

theorem inputBlock_norm_le [Fintype V] (u : V)
    (x : EuclideanSpace ℂ (V × Fin d)) : ‖inputBlock u x‖ ≤ ‖x‖ := by
  rw [PiLp.norm_eq_of_L2, PiLp.norm_eq_of_L2]
  apply Real.sqrt_le_sqrt
  simp only [inputBlock_apply, Fintype.sum_prod_type]
  exact Finset.single_le_sum
    (fun v _ => Finset.sum_nonneg (fun i _ => sq_nonneg ‖x (v, i)‖))
    (Finset.mem_univ u)

theorem inputBlock_opNorm_le_one [Fintype V] (u : V) :
    ‖inputBlock (d := d) u‖ ≤ 1 := by
  apply ContinuousLinearMap.opNorm_le_bound _ zero_le_one
  intro x
  simpa using inputBlock_norm_le u x

@[simp] theorem outputBlock_norm [Fintype V] [DecidableEq V] (v : V)
    (y : EuclideanSpace ℂ (Fin d)) : ‖outputBlock v y‖ = ‖y‖ := by
  simp [PiLp.norm_eq_of_L2, outputBlock_apply, Fintype.sum_prod_type, apply_ite]

theorem outputBlock_isometry [Fintype V] [DecidableEq V] (v : V) :
    Isometry (outputBlock (d := d) v) := by
  apply Isometry.of_dist_eq
  intro x y
  rw [dist_eq_norm, ← map_sub, outputBlock_norm, dist_eq_norm]

@[simp] theorem inputBlock_outputBlock [Fintype V] [DecidableEq V]
    (u : V) (y : EuclideanSpace ℂ (Fin d)) :
    inputBlock u (outputBlock u y) = y := by
  ext i
  simp [inputBlock_apply, outputBlock_apply]

theorem matrixOperator_block_apply [Fintype V] [DecidableEq V]
    (v u a : V) (M : Matrix (Fin d) (Fin d) ℂ)
    (x : EuclideanSpace ℂ (V × Fin d)) (i : Fin d) :
    matrixOperator (block v u M) x (a, i) =
      if a = v then ∑ j, M i j * x (u, j) else 0 := by
  simp only [matrixOperator_apply, block, Fintype.sum_prod_type]
  by_cases h : a = v <;> simp [h, ite_mul]

theorem matrixOperator_block_factor [Fintype V] [DecidableEq V]
    (v u : V) (M : Matrix (Fin d) (Fin d) ℂ) :
    matrixOperator (block v u M) =
      (outputBlock v).comp ((matrixOperator M).comp (inputBlock u)) := by
  ext x ⟨a, i⟩
  rw [matrixOperator_block_apply]
  simp [outputBlock_apply, matrixOperator_apply, inputBlock_apply]

theorem norm_block [Fintype V] [DecidableEq V]
    (v u : V) (M : Matrix (Fin d) (Fin d) ℂ) :
    ‖matrixOperator (block v u M)‖ = ‖matrixOperator M‖ := by
  apply le_antisymm
  · apply ContinuousLinearMap.opNorm_le_bound _ (norm_nonneg _)
    intro x
    rw [matrixOperator_block_factor]
    simp only [ContinuousLinearMap.comp_apply, outputBlock_norm]
    exact ((matrixOperator M).le_opNorm (inputBlock u x)).trans
      (mul_le_mul_of_nonneg_left (inputBlock_norm_le u x) (norm_nonneg _))
  · apply (matrixOperator M).opNorm_le_bound (norm_nonneg _)
    intro y
    calc
      ‖matrixOperator M y‖ =
          ‖matrixOperator (block v u M) (outputBlock u y)‖ := by
        rw [matrixOperator_block_factor]
        simp
      _ ≤ ‖matrixOperator (block v u M)‖ * ‖outputBlock u y‖ :=
        (matrixOperator (block v u M)).le_opNorm _
      _ = ‖matrixOperator (block v u M)‖ * ‖y‖ := by rw [outputBlock_norm]

theorem norm_block_zero [Fintype V] [DecidableEq V] (v u : V) :
    ‖matrixOperator (block v u (0 : Matrix (Fin d) (Fin d) ℂ))‖ = 0 := by simp

theorem product_norm_compatible [Fintype V] [DecidableEq V]
    (s t : E → V) (label : E → S) (A : S → Matrix (Fin d) (Fin d) ℂ)
    (es : List E) (hne : es ≠ []) (hc : Compatible s t es) :
    ‖matrixOperator (chronologicalProduct (edgeMatrix s t label A) es)‖ =
      ‖matrixOperator (chronologicalProduct (fun e => A (label e)) es)‖ := by
  rw [product_compatible s t label A es hne hc, norm_block]

theorem product_norm_incompatible [Fintype V] [DecidableEq V]
    (s t : E → V) (label : E → S) (A : S → Matrix (Fin d) (Fin d) ℂ)
    (es : List E) (hc : ¬ Compatible s t es) :
    ‖matrixOperator (chronologicalProduct (edgeMatrix s t label A) es)‖ = 0 := by
  rw [product_incompatible s t label A es hc, matrixOperator_zero, norm_zero]

/-! ## Finite-prefix source specialization -/

/-- Zero-based version of the source's one-sided left shift. -/
def sequenceShift (x : ℕ → S) : ℕ → S := fun k => x (k + 1)

/-- The first n letters; Lean coordinate 0 is the source's coordinate 1. -/
def finitePrefix (n : ℕ) (x : ℕ → S) : Fin n → S := fun i => x i.val

/-- Product topology with a discrete alphabet, fixed explicitly. -/
abbrev sequenceTopology (S : Type*) : TopologicalSpace (ℕ → S) :=
  @Pi.topologicalSpace ℕ (fun _ => S) (fun _ => ⊥)

/-- Exactly a nonempty closed one-sided, forward-invariant language. -/
structure SourceLanguage (S : Type*) where
  carrier : Set (ℕ → S)
  nonempty : carrier.Nonempty
  closed : @IsClosed (ℕ → S) (sequenceTopology S) carrier
  shift_mem : ∀ x ∈ carrier, sequenceShift x ∈ carrier

/-- Actual prefix words realized by points of X. -/
abbrev Word (X : SourceLanguage S) (n : ℕ) :=
  {w : Fin n → S // ∃ x ∈ X.carrier, finitePrefix n x = w}

instance wordFintype [Fintype S] (X : SourceLanguage S) (n : ℕ) :
    Fintype (Word X n) := Fintype.ofFinite _

instance wordDecidableEq (X : SourceLanguage S) (n : ℕ) :
    DecidableEq (Word X n) := Classical.decEq _

instance wordNonempty (X : SourceLanguage S) (n : ℕ) : Nonempty (Word X n) := by
  obtain ⟨x, hx⟩ := X.nonempty
  exact ⟨⟨finitePrefix n x, x, hx, rfl⟩⟩

/-- The first m letters of an edge; its original realizing point witnesses membership. -/
def sourceVertex (X : SourceLanguage S) (m : ℕ) (e : Word X (m + 1)) : Word X m :=
  ⟨fun i => e.val i.castSucc, by
    obtain ⟨x, hx, h⟩ := e.property
    refine ⟨x, hx, ?_⟩
    funext i
    exact congrFun h i.castSucc⟩

/-- The last m letters; forward invariance supplies the shifted realizing point. -/
def targetVertex (X : SourceLanguage S) (m : ℕ) (e : Word X (m + 1)) : Word X m :=
  ⟨fun i => e.val i.succ, by
    obtain ⟨x, hx, h⟩ := e.property
    refine ⟨sequenceShift x, X.shift_mem x hx, ?_⟩
    funext i
    exact congrFun h i.succ⟩

/-- The label is the first letter, independently of m's size. -/
def firstLabel (X : SourceLanguage S) (m : ℕ) (e : Word X (m + 1)) : S :=
  e.val ⟨0, Nat.zero_lt_succ m⟩

theorem sourceVertex_apply (X : SourceLanguage S) (m : ℕ)
    (e : Word X (m + 1)) (i : Fin m) :
    (sourceVertex X m e).val i = e.val i.castSucc := rfl

theorem targetVertex_apply (X : SourceLanguage S) (m : ℕ)
    (e : Word X (m + 1)) (i : Fin m) :
    (targetVertex X m e).val i = e.val i.succ := rfl

theorem firstLabel_apply (X : SourceLanguage S) (m : ℕ)
    (e : Word X (m + 1)) : firstLabel X m e = e.val ⟨0, Nat.zero_lt_succ m⟩ := rfl

/-- The matrix attached to an actual (m+1)-prefix edge. -/
def sourceMatrix (X : SourceLanguage S) (m : ℕ)
    (A : S → Matrix (Fin d) (Fin d) ℂ) (e : Word X (m + 1)) :=
  edgeMatrix (sourceVertex X m) (targetVertex X m) (firstLabel X m) A e

abbrev SourceCompatible (X : SourceLanguage S) (m : ℕ) (es : List (Word X (m + 1))) :=
  Compatible (sourceVertex X m) (targetVertex X m) es

section SourceConclusions

theorem source_coordinate_count [Fintype S] [Nonempty S] (X : SourceLanguage S) (m : ℕ)
    (_hd : 1 ≤ d) (_hm : 1 ≤ m) :
    Fintype.card (Word X m × Fin d) = d * Fintype.card (Word X m) := by
  simp [Nat.mul_comm]

theorem source_matrix_entry [Fintype S] [Nonempty S] (X : SourceLanguage S) (m : ℕ)
    (A : S → Matrix (Fin d) (Fin d) ℂ) (_hd : 1 ≤ d) (_hm : 1 ≤ m)
    (e : Word X (m + 1)) (a b : Word X m) (i j : Fin d) :
    sourceMatrix X m A e (a, i) (b, j) =
      if a = targetVertex X m e ∧ b = sourceVertex X m e then
        A (e.val ⟨0, Nat.zero_lt_succ m⟩) i j else 0 := rfl

theorem source_operator_apply [Fintype S] [Nonempty S] (X : SourceLanguage S) (m : ℕ)
    (A : S → Matrix (Fin d) (Fin d) ℂ) (_hd : 1 ≤ d) (_hm : 1 ≤ m)
    (e : Word X (m + 1)) (x : EuclideanSpace ℂ (Word X m × Fin d))
    (a : Word X m) (i : Fin d) :
    matrixOperator (sourceMatrix X m A e) x (a, i) =
      if a = targetVertex X m e then
        ∑ j, A (firstLabel X m e) i j * x (sourceVertex X m e, j) else 0 :=
  matrixOperator_block_apply _ _ _ _ _ _

theorem source_norm_block [Fintype S] [Nonempty S] (X : SourceLanguage S) (m : ℕ)
    (_hd : 1 ≤ d) (_hm : 1 ≤ m) (v u : Word X m)
    (M : Matrix (Fin d) (Fin d) ℂ) :
    ‖matrixOperator (block v u M)‖ = ‖matrixOperator M‖ := norm_block v u M

theorem source_product_cases [Fintype S] [Nonempty S] (X : SourceLanguage S) (m : ℕ)
    (A : S → Matrix (Fin d) (Fin d) ℂ) (_hd : 1 ≤ d) (_hm : 1 ≤ m)
    (es : List (Word X (m + 1))) (hne : es ≠ []) :
    chronologicalProduct (sourceMatrix X m A) es =
      if SourceCompatible X m es then
        block (targetVertex X m (es.getLast hne)) (sourceVertex X m (es.head hne))
          (chronologicalProduct (fun e => A (firstLabel X m e)) es)
      else 0 :=
  product_cases _ _ _ _ es hne

theorem source_product_compatible [Fintype S] [Nonempty S] (X : SourceLanguage S) (m : ℕ)
    (A : S → Matrix (Fin d) (Fin d) ℂ) (_hd : 1 ≤ d) (_hm : 1 ≤ m)
    (es : List (Word X (m + 1))) (hne : es ≠ []) (hc : SourceCompatible X m es) :
    chronologicalProduct (sourceMatrix X m A) es =
      block (targetVertex X m (es.getLast hne)) (sourceVertex X m (es.head hne))
        (chronologicalProduct (fun e => A (firstLabel X m e)) es) :=
  product_compatible _ _ _ _ es hne hc

theorem source_product_incompatible [Fintype S] [Nonempty S] (X : SourceLanguage S) (m : ℕ)
    (A : S → Matrix (Fin d) (Fin d) ℂ) (_hd : 1 ≤ d) (_hm : 1 ≤ m)
    (es : List (Word X (m + 1))) (hc : ¬ SourceCompatible X m es) :
    chronologicalProduct (sourceMatrix X m A) es = 0 :=
  product_incompatible _ _ _ _ es hc

theorem source_product_norm_compatible [Fintype S] [Nonempty S]
    (X : SourceLanguage S) (m : ℕ)
    (A : S → Matrix (Fin d) (Fin d) ℂ) (_hd : 1 ≤ d) (_hm : 1 ≤ m)
    (es : List (Word X (m + 1))) (hne : es ≠ []) (hc : SourceCompatible X m es) :
    ‖matrixOperator (chronologicalProduct (sourceMatrix X m A) es)‖ =
      ‖matrixOperator (chronologicalProduct (fun e => A (firstLabel X m e)) es)‖ :=
  product_norm_compatible _ _ _ _ es hne hc

theorem source_product_norm_incompatible [Fintype S] [Nonempty S]
    (X : SourceLanguage S) (m : ℕ)
    (A : S → Matrix (Fin d) (Fin d) ℂ) (_hd : 1 ≤ d) (_hm : 1 ≤ m)
    (es : List (Word X (m + 1))) (hc : ¬ SourceCompatible X m es) :
    ‖matrixOperator (chronologicalProduct (sourceMatrix X m A) es)‖ = 0 :=
  product_norm_incompatible _ _ _ _ es hc

theorem source_product_singleton [Fintype S] [Nonempty S] (X : SourceLanguage S) (m : ℕ)
    (A : S → Matrix (Fin d) (Fin d) ℂ) (_hd : 1 ≤ d) (_hm : 1 ≤ m)
    (e : Word X (m + 1)) :
    chronologicalProduct (sourceMatrix X m A) [e] =
      block (targetVertex X m e) (sourceVertex X m e) (A (firstLabel X m e)) := by
  simp [sourceMatrix, edgeMatrix]

theorem source_product_nil [Fintype S] [Nonempty S] (X : SourceLanguage S) (m : ℕ)
    (A : S → Matrix (Fin d) (Fin d) ℂ) (_hd : 1 ≤ d) (_hm : 1 ≤ m) :
    chronologicalProduct (sourceMatrix X m A) [] = 1 := rfl

end SourceConclusions

/-! ## Small exact author checks -/

def shearM : Matrix (Fin 2) (Fin 2) ℂ := !![1, 1; 0, 1]
def shearN : Matrix (Fin 2) (Fin 2) ℂ := !![1, 0; 1, 1]
def nilpotentZ : Matrix (Fin 2) (Fin 2) ℂ := !![0, 1; 0, 0]

def sampleSource : Fin 3 → Fin 2 := ![0, 1, 1]
def sampleTarget : Fin 3 → Fin 2 := ![1, 0, 1]
def sampleMatrices : Fin 3 → Matrix (Fin 2) (Fin 2) ℂ := ![shearM, shearN, nilpotentZ]
def sampleLift (e : Fin 3) := edgeMatrix sampleSource sampleTarget id sampleMatrices e

theorem check_shear_product : shearN * shearM = !![1, 1; 1, 2] := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    norm_num [shearN, shearM, Matrix.mul_apply, Fin.sum_univ_two]

theorem check_noncommuting : shearM * shearN ≠ shearN * shearM := by
  intro h
  have h00 := congrFun (congrFun h 0) 0
  norm_num [shearN, shearM, Matrix.mul_apply, Fin.sum_univ_two] at h00

theorem check_two_edges :
    chronologicalProduct sampleLift [0, 1] = block (0 : Fin 2) 0 !![1, 1; 1, 2] := by
  simp [sampleLift, edgeMatrix, sampleSource, sampleTarget, sampleMatrices,
    block_mul, check_shear_product]

theorem check_incompatible_repeat :
    ¬ Compatible sampleSource sampleTarget [0, 0] ∧
      chronologicalProduct sampleLift [0, 0] = 0 ∧ shearM * shearM ≠ 0 := by
  refine ⟨by simp [sampleSource, sampleTarget], ?_, ?_⟩
  · simp [sampleLift, edgeMatrix, sampleSource, sampleTarget, sampleMatrices, block_mul]
  · intro h
    have h00 := congrFun (congrFun h 0) 0
    norm_num [shearM, Matrix.mul_apply, Fin.sum_univ_two] at h00

theorem check_nilpotent_square : nilpotentZ * nilpotentZ = 0 := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    norm_num [nilpotentZ, Matrix.mul_apply, Fin.sum_univ_two]

theorem check_compatible_zero :
    Compatible sampleSource sampleTarget [2, 2] ∧
      chronologicalProduct sampleLift [2, 2] = 0 ∧ nilpotentZ ≠ 0 := by
  refine ⟨by simp [sampleSource, sampleTarget], ?_, ?_⟩
  · simp [sampleLift, edgeMatrix, sampleSource, sampleTarget, sampleMatrices,
      block_mul, check_nilpotent_square]
  · intro h
    have h01 := congrFun (congrFun h 0) 1
    norm_num [nilpotentZ] at h01

theorem check_compatible_zero_norm :
    ‖matrixOperator (chronologicalProduct sampleLift [2, 2])‖ = 0 := by
  rw [check_compatible_zero.2.1, matrixOperator_zero, norm_zero]

theorem check_singleton :
    chronologicalProduct sampleLift [0] = block (1 : Fin 2) 0 shearM := by
  simp [sampleLift, edgeMatrix, sampleSource, sampleTarget, sampleMatrices]

theorem check_empty : chronologicalProduct sampleLift [] = 1 := rfl

/-- A source-domain example, independent of any particular Collatz consumer. -/
def fullBinaryLanguage : SourceLanguage (Fin 2) where
  carrier := Set.univ
  nonempty := ⟨fun _ => 0, Set.mem_univ _⟩
  closed := @isClosed_univ _ (sequenceTopology (Fin 2))
  shift_mem := fun _ _ => Set.mem_univ _

def binary10 : Word fullBinaryLanguage 2 :=
  ⟨![1, 0], ⟨fun k => if k = 0 then 1 else 0, Set.mem_univ _, by
    funext i
    fin_cases i <;> rfl⟩⟩

theorem check_source_first_letter :
    firstLabel fullBinaryLanguage 1 binary10 = 1 ∧
      (sourceVertex fullBinaryLanguage 1 binary10).val 0 = 1 ∧
      (targetVertex fullBinaryLanguage 1 binary10).val 0 = 0 := ⟨rfl, rfl, rfl⟩

/-! ## Local signatures and kernel axiom dependencies -/

#check @block
#print axioms block
#check @chronologicalProduct
#print axioms chronologicalProduct
#check @Compatible
#print axioms Compatible
#check @edgeMatrix
#print axioms edgeMatrix
#check @matrixOperator
#print axioms matrixOperator
#check @inputBlock
#print axioms inputBlock
#check @outputBlock
#print axioms outputBlock
#check @sequenceShift
#print axioms sequenceShift
#check @finitePrefix
#print axioms finitePrefix
#check @sequenceTopology
#print axioms sequenceTopology
#check @SourceLanguage
#print axioms SourceLanguage
#check @Word
#print axioms Word
#check @wordFintype
#print axioms wordFintype
#check @wordDecidableEq
#print axioms wordDecidableEq
#check @wordNonempty
#print axioms wordNonempty
#check @sourceVertex
#print axioms sourceVertex
#check @targetVertex
#print axioms targetVertex
#check @firstLabel
#print axioms firstLabel
#check @sourceMatrix
#print axioms sourceMatrix
#check @SourceCompatible
#print axioms SourceCompatible
#check @shearM
#print axioms shearM
#check @shearN
#print axioms shearN
#check @nilpotentZ
#print axioms nilpotentZ
#check @sampleSource
#print axioms sampleSource
#check @sampleTarget
#print axioms sampleTarget
#check @sampleMatrices
#print axioms sampleMatrices
#check @sampleLift
#print axioms sampleLift
#check @fullBinaryLanguage
#print axioms fullBinaryLanguage
#check @binary10
#print axioms binary10

#print SourceLanguage
set_option pp.explicit true in
#check @SourceLanguage.mk

#check @block_entry
#print axioms block_entry
#check @block_zero
#print axioms block_zero
#check @block_mul
#print axioms block_mul
#check @chronologicalProduct_nil
#print axioms chronologicalProduct_nil
#check @chronologicalProduct_cons
#print axioms chronologicalProduct_cons
#check @chronologicalProduct_singleton
#print axioms chronologicalProduct_singleton
#check @chronologicalProduct_append
#print axioms chronologicalProduct_append
#check @compatible_iff_adjacent
#print axioms compatible_iff_adjacent
#check @compatible_nil
#print axioms compatible_nil
#check @compatible_singleton
#print axioms compatible_singleton
#check @compatible_cons_cons
#print axioms compatible_cons_cons
#check @product_cases
#print axioms product_cases
#check @product_compatible
#print axioms product_compatible
#check @product_incompatible
#print axioms product_incompatible
#check @matrixOperator_apply
#print axioms matrixOperator_apply
#check @matrixOperator_zero
#print axioms matrixOperator_zero
#check @matrixOperator_one
#print axioms matrixOperator_one
#check @matrixOperator_mul
#print axioms matrixOperator_mul
#check @matrixOperator_product
#print axioms matrixOperator_product
#check @inputBlock_apply
#print axioms inputBlock_apply
#check @outputBlock_apply
#print axioms outputBlock_apply
#check @inputBlock_norm_le
#print axioms inputBlock_norm_le
#check @inputBlock_opNorm_le_one
#print axioms inputBlock_opNorm_le_one
#check @outputBlock_norm
#print axioms outputBlock_norm
#check @outputBlock_isometry
#print axioms outputBlock_isometry
#check @inputBlock_outputBlock
#print axioms inputBlock_outputBlock
#check @matrixOperator_block_apply
#print axioms matrixOperator_block_apply
#check @matrixOperator_block_factor
#print axioms matrixOperator_block_factor
#check @norm_block
#print axioms norm_block
#check @norm_block_zero
#print axioms norm_block_zero
#check @product_norm_compatible
#print axioms product_norm_compatible
#check @product_norm_incompatible
#print axioms product_norm_incompatible
#check @sourceVertex_apply
#print axioms sourceVertex_apply
#check @targetVertex_apply
#print axioms targetVertex_apply
#check @firstLabel_apply
#print axioms firstLabel_apply
#check @source_coordinate_count
#print axioms source_coordinate_count
#check @source_matrix_entry
#print axioms source_matrix_entry
#check @source_operator_apply
#print axioms source_operator_apply
#check @source_norm_block
#print axioms source_norm_block
#check @source_product_cases
#print axioms source_product_cases
#check @source_product_compatible
#print axioms source_product_compatible
#check @source_product_incompatible
#print axioms source_product_incompatible
#check @source_product_norm_compatible
#print axioms source_product_norm_compatible
#check @source_product_norm_incompatible
#print axioms source_product_norm_incompatible
#check @source_product_singleton
#print axioms source_product_singleton
#check @source_product_nil
#print axioms source_product_nil
#check @check_shear_product
#print axioms check_shear_product
#check @check_noncommuting
#print axioms check_noncommuting
#check @check_two_edges
#print axioms check_two_edges
#check @check_incompatible_repeat
#print axioms check_incompatible_repeat
#check @check_nilpotent_square
#print axioms check_nilpotent_square
#check @check_compatible_zero
#print axioms check_compatible_zero
#check @check_compatible_zero_norm
#print axioms check_compatible_zero_norm
#check @check_singleton
#print axioms check_singleton
#check @check_empty
#print axioms check_empty
#check @check_source_first_letter
#print axioms check_source_first_letter

end MatrixLiftLemmas34
