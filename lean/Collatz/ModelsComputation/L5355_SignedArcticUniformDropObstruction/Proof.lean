/-
Collatz/ModelsComputation/L5355_SignedArcticUniformDropObstruction/Proof.lean -- proof of claim L5355.

Wiki claim: wiki/theory/models_computation/non_well_founded_loop_exclusion/L5355_signed_arctic_uniform_drop_obstruction
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Section 1: the affine automaton is homogenized (`homog`), shifted by a
  bound `B` on its weights and negated into a min-plus automaton with
  nonnegative digit weights (`mpMat`, `mpInit`, `mpFin`), whose word value
  is `2B + B |w| - g(w)` (`wordValue_mp`, `wordValue_mp_binTail`).
* Sections 2 and 3 are the min-plus machinery of `Machinery.lean`: the
  minimal-ideal marker word, the spread theorem and the bound (N) on fair
  words, the configuration rates `muX` with `word_lower_of_path` (here
  from nonnegative entries) and `word_upper`, aligning words, support
  matching, the maximizing recurrent support state (`choose_X0_max`) and
  an absorbing word (`exists_absorbing`).
* Fair words are typical (`card_not_fairU`, `fairU_typical`) and contain
  every short pattern (`infix_of_fairU`).
* Section 4: the Terras formula `cast_eq_rho` identifies the residue of a
  parity word with the residue `rho` of L5354; the matched source residue
  `resR` of the parity word `η y η` has suffix `σ = a e e` and the
  endpoint `Z 2^s + r` (`binTail_source`, `iterate_resR`,
  `endpoint_word`). Blocks of the source residue have laws within the
  total variation of L5354 of uniform (`ex_block_ge`, `ex_ublock_bad'`,
  `ex_Su_le`); blocks of a uniform free residue, of its affine image and
  of the top part of that image are uniform or nearly uniform
  (`card_block`, `affine_perm_card`, `card_high_block`).
* Section 3 counting: for every parity tail a free residue is matched,
  has good top blocks and few bad blocks (`exists_good_x`); the block
  forms of the source lower bound and the endpoint upper bound
  (`source_bound`, `endpoint_bound`) and the drop along the segment give
  one linear inequality per tail (`per_tail`, `tail_hpt`).
* Section 5: averaging over the biased parity tail (`ex_lin`), with odd
  probability 1/2 when the configuration rate exceeds the length shift and
  3/4 otherwise, gives an affine function of the segment length that is
  nonpositive and increasing (`slope_pos`, `affine_contra`), which is
  `minplus_main`; `scalar_of_counts` and `scalarObstruction_holds` apply
  it to the three sets `E`.
* The YAH transfer: an A rule is the affine identity `3b + d = 2d' + b'`,
  so pushing a ternary digit through a binary word keeps the mixed value
  and weakly lowers the interpretation; with a B rule it yields the
  canonical numeral of `T(n)`, and the dynamic margin becomes a uniform
  drop on even or odd `n` (`interpretationObstruction_of_scalar`).
-/
import Collatz.ModelsComputation.L5355_SignedArcticUniformDropObstruction.Machinery
import Collatz.ModelsComputation.L5354_BiasedParityBlockMixing.Proof

namespace Collatz.L5355

/-! ## From the max-plus automaton to a min-plus one (Section 1) -/

theorem sup_option {α : Type} [Fintype α] (f : Option α → WithBot ℝ) :
    Finset.univ.sup f = max (f none) (Finset.univ.sup fun a => f (some a)) := by
  apply le_antisymm
  · refine Finset.sup_le fun o _ => ?_
    cases o with
    | none => exact le_max_left _ _
    | some a =>
      exact le_max_of_le_right (Finset.le_sup (f := fun a => f (some a)) (Finset.mem_univ a))
  · exact max_le (Finset.le_sup (Finset.mem_univ _))
      (Finset.sup_le fun a _ => Finset.le_sup (Finset.mem_univ _))

/-- The max-plus matrix-vector product `(M ⊗ x) i = max_j (M i j + x j)`. -/
def mpApply {ι : Type} [Fintype ι] (M : ι → ι → WithBot ℝ) (x : ι → WithBot ℝ) :
    ι → WithBot ℝ :=
  fun i => Finset.univ.sup fun j => M i j + x j

/-- A plain (linear) max-plus automaton on a finite state type. -/
structure PlainAutomaton (ι : Type) where
  /-- The initial vector. -/
  init : ι → WithBot ℝ
  /-- The digit matrices. -/
  mat : Bool → ι → ι → WithBot ℝ
  /-- The final weights. -/
  fin : ι → WithBot ℝ

/-- The state vector after a word. -/
def PlainAutomaton.run {ι : Type} [Fintype ι] (P : PlainAutomaton ι) (w : List Bool) :
    ι → WithBot ℝ :=
  w.foldl (fun x b => mpApply (P.mat b) x) P.init

/-- The value of a word. -/
def PlainAutomaton.wval {ι : Type} [Fintype ι] (P : PlainAutomaton ι) (w : List Bool) :
    WithBot ℝ :=
  Finset.univ.sup fun j => P.fin j + P.run w j

/-- The homogenization of an affine automaton: an extra state `none`
carrying the constant 1 (max-plus `0`). -/
def homog {d : ℕ} (A : ArcticAutomaton d) : PlainAutomaton (Option (Fin d)) where
  init o := o.elim 0 A.init
  mat b i j := match i, j with
    | some i, some j => A.mat b i j
    | some i, none => A.cst b i
    | none, none => 0
    | none, some _ => ⊥
  fin o := o.elim A.out0 A.out

theorem homog_step {d : ℕ} (A : ArcticAutomaton d) (b : Bool) (x : Fin d → WithBot ℝ) :
    mpApply ((homog A).mat b) (fun o => o.elim 0 x) =
      fun o => o.elim 0 (affineMap (A.mat b) (A.cst b) x) := by
  funext o
  cases o with
  | none => simp [mpApply, sup_option, homog]
  | some i => simp [mpApply, sup_option, homog, affineMap, max_comm]

theorem homog_run {d : ℕ} (A : ArcticAutomaton d) (w : List Bool) :
    (homog A).run w = fun o => o.elim 0 (A.run w) := by
  unfold PlainAutomaton.run ArcticAutomaton.run
  suffices h : ∀ (x : Fin d → WithBot ℝ),
      w.foldl (fun x b => mpApply ((homog A).mat b) x) (fun o => o.elim 0 x) =
        fun o => o.elim 0 (w.foldl (fun x b => affineMap (A.mat b) (A.cst b) x) x) by
    have := h A.init
    convert this using 2
    funext o; cases o <;> rfl
  induction w with
  | nil => intro x; rfl
  | cons b w ih => intro x; simp only [List.foldl_cons]; rw [homog_step, ih]

theorem homog_value {d : ℕ} (A : ArcticAutomaton d) (n : ℕ) :
    A.value n = (homog A).wval (binTail n) := by
  rw [ArcticAutomaton.value, PlainAutomaton.wval, homog_run, sup_option]
  simp [homog, affineOut, max_comm]

/-- `c - x` from max-plus to min-plus scalars (`⊥ ↦ ⊤`). -/
def negB (c : ℝ) (x : WithBot ℝ) : WithTop ℝ :=
  WithBot.recBotCoe ⊤ (fun r => ((c - r : ℝ) : WithTop ℝ)) x

@[simp] theorem negB_bot (c : ℝ) : negB c ⊥ = ⊤ := rfl

@[simp] theorem negB_coe (c r : ℝ) : negB c (r : WithBot ℝ) = ((c - r : ℝ) : WithTop ℝ) := rfl

theorem negB_add (a b : ℝ) (x y : WithBot ℝ) : negB (a + b) (x + y) = negB a x + negB b y := by
  induction x using WithBot.recBotCoe with
  | bot => simp
  | coe r =>
    induction y using WithBot.recBotCoe with
    | bot => simp
    | coe t =>
      rw [← WithBot.coe_add, negB_coe, negB_coe, negB_coe, ← WithTop.coe_add]
      congr 1; ring

theorem negB_anti (c : ℝ) : Antitone (negB c) := by
  intro x y hxy
  induction x using WithBot.recBotCoe with
  | bot =>
    induction y using WithBot.recBotCoe with
    | bot => exact le_rfl
    | coe t => simp
  | coe r =>
    induction y using WithBot.recBotCoe with
    | bot => exact absurd hxy (by simp)
    | coe t =>
      rw [negB_coe, negB_coe, WithTop.coe_le_coe]
      have := WithBot.coe_le_coe.mp hxy
      linarith

theorem negB_sup {ι : Type} (c : ℝ) (s : Finset ι) (f : ι → WithBot ℝ) :
    negB c (s.sup f) = s.inf fun i => negB c (f i) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | insert a s ha ih =>
    rw [Finset.sup_insert, Finset.inf_insert, ← ih]
    exact (negB_anti c).map_max

theorem negB_ne_top {c : ℝ} {x : WithBot ℝ} : negB c x ≠ ⊤ ↔ x ≠ ⊥ := by
  induction x using WithBot.recBotCoe with
  | bot => simp
  | coe r => simp

theorem sup_univ_equiv {ι κ : Type} [Fintype ι] [Fintype κ] (e : ι ≃ κ)
    (f : κ → WithBot ℝ) : (Finset.univ.sup fun i => f (e i)) = Finset.univ.sup f := by
  classical
  rw [← Finset.map_univ_equiv e, Finset.sup_map]
  rfl

section MinPlusOf

variable {d : ℕ} (A : ArcticAutomaton d)

/-- A bound on the absolute values of all finite weights of the
homogenized automaton. -/
noncomputable def wbound : ℝ :=
  (∑ b : Bool, ∑ i : Option (Fin d), ∑ j : Option (Fin d),
      |WithBot.unbotD 0 ((homog A).mat b i j)|) +
    (∑ i : Option (Fin d), |WithBot.unbotD 0 ((homog A).init i)|) +
    ∑ i : Option (Fin d), |WithBot.unbotD 0 ((homog A).fin i)|

/-- The min-plus digit matrices: `A_b i j = B - M_b (j) (i)`, transposed
and reflected, with `⊥ ↦ ⊤`. -/
noncomputable def mpMat (b : Bool) : Fin (d + 1) → Fin (d + 1) → WithTop ℝ :=
  fun i j => negB (wbound A) ((homog A).mat b (finSuccEquiv d j) (finSuccEquiv d i))

/-- The min-plus initial row. -/
noncomputable def mpInit : Fin (d + 1) → WithTop ℝ :=
  fun i => negB (wbound A) ((homog A).init (finSuccEquiv d i))

/-- The min-plus terminal column. -/
noncomputable def mpFin : Fin (d + 1) → WithTop ℝ :=
  fun i => negB (wbound A) ((homog A).fin (finSuccEquiv d i))

theorem rowWord_mp (w : List Bool) (i : Fin (d + 1)) :
    rowWord (mpMat A false) (mpMat A true) (mpInit A) w i =
      negB (wbound A + wbound A * w.length) ((homog A).run w (finSuccEquiv d i)) := by
  induction w using List.reverseRecOn generalizing i with
  | nil => simp [rowWord, mpInit, PlainAutomaton.run]
  | append_singleton w b ih =>
    rw [rowWord_concat]
    unfold rowMul
    simp_rw [ih]
    have h1 : (homog A).run (w ++ [b]) =
        mpApply ((homog A).mat b) ((homog A).run w) := by
      simp [PlainAutomaton.run, List.foldl_append]
    rw [h1]
    unfold mpApply
    rw [← sup_univ_equiv (finSuccEquiv d), negB_sup]
    refine Finset.inf_congr rfl fun k _ => ?_
    rw [show wbound A + wbound A * (w ++ [b]).length =
      (wbound A + wbound A * w.length) + wbound A by simp; ring, add_comm (((homog A).mat b _ _)),
      negB_add]
    cases b <;> rfl

theorem wordValue_mp (w : List Bool) :
    wordValue (mpMat A false) (mpMat A true) (mpInit A) (mpFin A) w =
      negB (2 * wbound A + wbound A * w.length) ((homog A).wval w) := by
  unfold wordValue pairing PlainAutomaton.wval
  rw [← sup_univ_equiv (finSuccEquiv d), negB_sup]
  refine Finset.inf_congr rfl fun k _ => ?_
  rw [rowWord_mp, show 2 * wbound A + wbound A * w.length =
    (wbound A + wbound A * w.length) + wbound A by ring, add_comm (((homog A).fin _)), negB_add]
  simp [mpFin]

end MinPlusOf

section WordLower

variable {d : ℕ} (A0 A1 : Fin d → Fin d → WithTop ℝ) (α β : Fin d → WithTop ℝ) (e z : List Bool)
  (hidem : supp A0 A1 (e ++ e) = supp A0 A1 e)
  (hmin : ∀ x : List Bool, ∃ a b : List Bool,
    supp A0 A1 (a ++ (e ++ x ++ e) ++ b) = supp A0 A1 e)

include hidem hmin in
/-- Section 4, (C) lower half in final form, from a lower bound on
all trimmed entries: the value of
`pre P_1 ... P_n e e z` is at least the configuration rate of the final
support times the total length of the fair marker-containing pieces, up to
`ε` per letter, a constant per piece, `B` per letter of the other pieces
and `d B maxlen` for the component changes. -/
theorem word_lower_of_path (C1 : ℝ)
    (hC1 : ∀ i j : Fin d, Accessible A0 A1 α i → Coaccessible A0 A1 β j →
      ∀ (w : List Bool) (x : ℝ), ent A0 A1 i w j = x → -C1 ≤ x) (he : e ≠ []) (ε : ℝ) (hε : 0 < ε) :
    ∃ H : ℕ, 1 ≤ H ∧ ∃ η : ℝ, 0 < η ∧ ∃ K : ℝ, 0 ≤ K ∧
      ∀ (pre : List Bool) (Ps : List (List Bool)) (maxlen : ℕ), (∀ P ∈ Ps, P.length ≤ maxlen) →
        (((Ps.map (pieceBound A0 A1 e H η
            (muX A0 A1 β e z hidem hmin (sup A0 A1 α (pre ++ Ps.flatten))) ε K)).sum -
          d * (entBound A0 A1 * maxlen) - K * (Ps.length + 1) : ℝ) : WithTop ℝ) ≤
          wordValue A0 A1 α β (pre ++ Ps.flatten ++ e ++ e ++ z) := by
  classical
  obtain ⟨H, hH, η, hη, C', hN⟩ := uniform_N A0 A1 e hidem hmin ε hε
  obtain ⟨δ, hδ, C, hC⟩ : ∃ δ : ℝ, 0 ≤ δ ∧ ∃ C : ℝ, ∀ i j : Fin d, Accessible A0 A1 α i →
      Coaccessible A0 A1 β j → ∀ (w : List Bool) (x : ℝ), ent A0 A1 i w j = x →
        δ * w.length - C ≤ x :=
    ⟨0, le_rfl, C1, fun i j hi hj w x hx => by have := hC1 i j hi hj w x hx; simpa using this⟩
  set C0 := max C 0
  set C'' := max C' 0
  have hN' : ∀ q, supp A0 A1 e q q → ∀ x : List Bool, FairU H η x →
      ∀ i j, scc A0 A1 q i → scc A0 A1 q j → ∀ z : ℝ, ent A0 A1 i x j = z →
        (compRate A0 A1 e hidem hmin q - ε) * x.length - C'' ≤ z ∧
          z ≤ (compRate A0 A1 e hidem hmin q + ε) * x.length + C'' := by
    intro q hq x hx i j hi hj z hz
    obtain ⟨h1, h2⟩ := hN q hq x hx i j hi hj z hz
    exact ⟨by linarith [le_max_left C' 0], by linarith [le_max_left C' 0]⟩
  have hpath : ∀ i j, Accessible A0 A1 α i → Coaccessible A0 A1 β j →
      ∀ (w : List Bool) (x : ℝ), ent A0 A1 i w j = x → -C0 ≤ x := by
    intro i j hi hj w x hx
    have := hC i j hi hj w x hx
    have : 0 ≤ δ * w.length := mul_nonneg hδ (Nat.cast_nonneg _)
    linarith [le_max_left C 0]
  set Sα : ℝ := ∑ i : Fin d, |WithTop.untopD 0 (α i)|
  set Sβ : ℝ := ∑ i : Fin d, |WithTop.untopD 0 (β i)|
  have hSα : ∀ i, |WithTop.untopD 0 (α i)| ≤ Sα := fun i =>
    Finset.single_le_sum (f := fun i => |WithTop.untopD 0 (α i)|) (fun _ _ => abs_nonneg _)
      (Finset.mem_univ i)
  have hSβ : ∀ i, |WithTop.untopD 0 (β i)| ≤ Sβ := fun i =>
    Finset.single_le_sum (f := fun i => |WithTop.untopD 0 (β i)|) (fun _ _ => abs_nonneg _)
      (Finset.mem_univ i)
  have hSα0 : 0 ≤ Sα := Finset.sum_nonneg fun _ _ => abs_nonneg _
  have hSβ0 : 0 ≤ Sβ := Finset.sum_nonneg fun _ _ => abs_nonneg _
  have hC00 : 0 ≤ C0 := le_max_right C 0
  have hC''0 : 0 ≤ C'' := le_max_right C' 0
  refine ⟨H, hH, η, hη, C'' + 3 * C0 + Sα + Sβ + d * C0, by positivity, fun pre Ps maxlen hlen => ?_⟩
  set B := entBound A0 A1
  have hB : 0 ≤ B := entBound_nonneg A0 A1
  cases hW : wordValue A0 A1 α β (pre ++ Ps.flatten ++ e ++ e ++ z) with
  | top => exact le_top
  | coe x =>
  rw [WithTop.coe_le_coe]
  obtain ⟨i, j, a, ev, b, ha, hev, hb, hsum, hi, hj⟩ := exists_value_path A0 A1 α β hW
  rw [show pre ++ Ps.flatten ++ e ++ e ++ z = pre ++ (Ps.flatten ++ (e ++ e ++ z)) by
    simp [List.append_assoc]] at hev
  obtain ⟨k, z0, z12, h0, h12, h012⟩ := ent_split_real A0 A1 hev
  obtain ⟨j', zv, z3, hv, h3, hv3⟩ := ent_split_real A0 A1 h12
  -- the support and continuation facts
  have hk : sup A0 A1 α pre k := by
    unfold sup
    refine ne_top_of_le_ne_top ?_ (rowWord_le_through A0 A1 α i pre k)
    rw [ha]; exact WithTop.add_ne_top.mpr ⟨WithTop.coe_ne_top, by
      change ent A0 A1 i pre k ≠ ⊤; rw [h0]; exact WithTop.coe_ne_top⟩
  have hj' : Cont A0 A1 β e z j' := by
    unfold Cont
    refine ne_top_of_le_ne_top ?_ (pairing_le_through _ β j)
    rw [pairing_unitRow, hb]
    exact WithTop.add_ne_top.mpr ⟨by change ent A0 A1 j' _ j ≠ ⊤; rw [h3]; exact WithTop.coe_ne_top,
      WithTop.coe_ne_top⟩
  have h0' : ent A0 A1 i pre k ≠ ⊤ := by rw [h0]; exact WithTop.coe_ne_top
  have hv' : ent A0 A1 k Ps.flatten j' ≠ ⊤ := by rw [hv]; exact WithTop.coe_ne_top
  have h12' : ent A0 A1 k (Ps.flatten ++ (e ++ e ++ z)) j ≠ ⊤ := by rw [h12]; exact WithTop.coe_ne_top
  have hacc_j' : Accessible A0 A1 α j' := accessible_of_ent A0 A1 α (accessible_of_ent A0 A1 α hi h0') hv'
  have hco_k : Coaccessible A0 A1 β k := coaccessible_of_ent A0 A1 β hj h12'
  have hz0 := hpath i k hi hco_k pre z0 h0
  have hz3 := hpath j' j hacc_j' hj _ z3 h3
  have ha' : -Sα ≤ a := by
    have := hSα i; rw [ha] at this; exact (abs_le.mp this).1
  have hb' : -Sβ ≤ b := by
    have := hSβ j; rw [hb] at this; exact (abs_le.mp this).1
  set X := sup A0 A1 α (pre ++ Ps.flatten)
  have hDmax : ∀ P ∈ Ps, pieceVal A0 A1 β e z X P ≤ B * maxlen := by
    intro P hP'
    refine le_trans (pieceVal_bounds A0 A1 β e z hidem hmin he ε hε.le H η C'' hC''0 hN' X P).2.1 ?_
    exact mul_le_mul_of_nonneg_left (by exact_mod_cast hlen P hP') hB
  have hch := chain_lower A0 A1 α β e z hidem hmin C0 (B * maxlen) hC00 (by positivity) hpath Ps pre
    k j' zv hk hv hj' hDmax
  have hsum : (Ps.map (pieceBound A0 A1 e H η (muX A0 A1 β e z hidem hmin X) ε
      (C'' + 3 * C0 + Sα + Sβ + d * C0))).sum ≤ (Ps.map (pieceVal A0 A1 β e z X)).sum := by
    apply List.sum_le_sum
    intro P _
    have hpb := pieceVal_bounds A0 A1 β e z hidem hmin he ε hε.le H η C'' hC''0 hN' X P
    unfold pieceBound
    split_ifs with hg
    · have := hpb.2.2 hg.1 hg.2
      have : C'' ≤ C'' + 3 * C0 + Sα + Sβ + d * C0 := by
        have : (0 : ℝ) ≤ d * C0 := mul_nonneg (Nat.cast_nonneg _) hC00
        linarith
      linarith
    · exact hpb.1
  have hnk : ((nreach A0 A1 k : ℝ) - nreach A0 A1 j') ≤ d := by
    have h1 : (nreach A0 A1 k : ℝ) ≤ d := by exact_mod_cast nreach_le_d A0 A1 k
    have h2 : (0 : ℝ) ≤ nreach A0 A1 j' := Nat.cast_nonneg _
    linarith
  have hnk' : ((nreach A0 A1 k : ℝ) - nreach A0 A1 j') * (B * maxlen + C0) ≤
      d * (B * maxlen + C0) :=
    mul_le_mul_of_nonneg_right hnk (by positivity)
  have hlenP : (0 : ℝ) ≤ Ps.length := Nat.cast_nonneg _
  have hK1 : (Ps.length : ℝ) * C0 ≤ (C'' + 3 * C0 + Sα + Sβ + d * C0) * Ps.length := by
    have : (0 : ℝ) ≤ d * C0 := mul_nonneg (Nat.cast_nonneg _) hC00
    nlinarith
  have hx : x = a + (z0 + (zv + z3)) + b := by rw [hv3, h012]; linarith
  rw [hx]
  linarith

end WordLower

section Setup

variable {d : ℕ} (A : ArcticAutomaton d)

theorem negB_nonneg {c : ℝ} {x : WithBot ℝ} (h : |x.unbotD 0| ≤ c) : 0 ≤ negB c x := by
  induction x using WithBot.recBotCoe with
  | bot => simp
  | coe r =>
    rw [negB_coe]
    have : r ≤ c := le_trans (le_abs_self r) (by simpa using h)
    exact WithTop.coe_le_coe.mpr (by linarith)

theorem mpMat_nonneg (b : Bool) (i j : Fin (d + 1)) : 0 ≤ mpMat A b i j := by
  apply negB_nonneg
  unfold wbound
  have h1 := Finset.single_le_sum (f := fun j' => |WithBot.unbotD 0
    ((homog A).mat b ((finSuccEquiv d) j) j')|) (fun _ _ => abs_nonneg _)
    (Finset.mem_univ ((finSuccEquiv d) i))
  have h2 := Finset.single_le_sum (f := fun i' => ∑ j' : Option (Fin d), |WithBot.unbotD 0
    ((homog A).mat b i' j')|) (fun _ _ => Finset.sum_nonneg fun _ _ => abs_nonneg _)
    (Finset.mem_univ ((finSuccEquiv d) j))
  have h3 := Finset.single_le_sum (f := fun b' => ∑ i' : Option (Fin d), ∑ j' : Option (Fin d),
    |WithBot.unbotD 0 ((homog A).mat b' i' j')|)
    (fun _ _ => Finset.sum_nonneg fun _ _ => Finset.sum_nonneg fun _ _ => abs_nonneg _)
    (Finset.mem_univ b)
  have h4 : (0 : ℝ) ≤ ∑ i : Option (Fin d), |WithBot.unbotD 0 ((homog A).init i)| :=
    Finset.sum_nonneg fun _ _ => abs_nonneg _
  have h5 : (0 : ℝ) ≤ ∑ i : Option (Fin d), |WithBot.unbotD 0 ((homog A).fin i)| :=
    Finset.sum_nonneg fun _ _ => abs_nonneg _
  linarith

theorem digitMat_mp_nonneg (c : Bool) (i j : Fin (d + 1)) :
    0 ≤ digitMat (mpMat A false) (mpMat A true) c i j := by
  cases c <;> exact mpMat_nonneg A _ i j

theorem ent_nonneg {D : ℕ} (A0 A1 : Fin D → Fin D → WithTop ℝ)
    (h : ∀ c i j, 0 ≤ digitMat A0 A1 c i j) : ∀ (w : List Bool) (i j : Fin D),
      0 ≤ ent A0 A1 i w j := by
  intro w
  induction w with
  | nil => intro i j; rw [ent_nil]; unfold unitRow; split_ifs <;> simp
  | cons c w ih =>
    intro i j
    rw [ent_cons]
    exact Finset.le_inf fun k _ => add_nonneg (h c i k) (ih k j)

theorem wordValue_mp_binTail (n : ℕ) (g : ℝ) (hg : A.value n = (g : WithBot ℝ)) :
    wordValue (mpMat A false) (mpMat A true) (mpInit A) (mpFin A) (binTail n) =
      ((2 * wbound A + wbound A * (binTail n).length - g : ℝ) : WithTop ℝ) := by
  rw [wordValue_mp, ← homog_value, hg, negB_coe]

theorem wordValue_mp_ne_top (hfin : ∀ n : ℕ, 1 ≤ n → A.value n ≠ ⊥) (w : List Bool) :
    wordValue (mpMat A false) (mpMat A true) (mpInit A) (mpFin A) w ≠ ⊤ := by
  have h := hfin (numOf w) (one_le_numOf w)
  rw [homog_value, binTail_numOf] at h
  rw [wordValue_mp]
  exact negB_ne_top.mpr h

end Setup

section ChooseMax

variable {d : ℕ} (A0 A1 : Fin d → Fin d → WithTop ℝ) (α β : Fin d → WithTop ℝ) (e z : List Bool)
  (hidem : supp A0 A1 (e ++ e) = supp A0 A1 e)
  (hmin : ∀ x : List Bool, ∃ a b : List Bool,
    supp A0 A1 (a ++ (e ++ x ++ e) ++ b) = supp A0 A1 e)

include hidem hmin in
/-- Section 5: a universal aligning word `a`, and a recurrent support
state `X0` reachable from the initial support whose configuration after
`a` has the greatest rate among all such states. -/
theorem choose_X0_max : ∃ N : ℕ, ∃ a : List Bool, (∀ X, Aligning (sstep A0 A1) X N a) ∧
    ∃ X0 : Fin d → Prop, Recurrent (sstep A0 A1) X0 ∧
      (∃ τ0, run (sstep A0 A1) (sup A0 A1 α []) τ0 = X0) ∧
      ∀ Y, Recurrent (sstep A0 A1) Y → (∃ u, run (sstep A0 A1) (sup A0 A1 α []) u = Y) →
        muX A0 A1 β e z hidem hmin (run (sstep A0 A1) Y a) ≤
          muX A0 A1 β e z hidem hmin (run (sstep A0 A1) X0 a) := by
  classical
  obtain ⟨N, a, ha⟩ := universal_aligning (sstep A0 A1)
  refine ⟨N, a, ha, ?_⟩
  set T := Finset.univ.filter fun Y : Fin d → Prop =>
    Recurrent (sstep A0 A1) Y ∧ ∃ u, run (sstep A0 A1) (sup A0 A1 α []) u = Y
  have hT : T.Nonempty := by
    obtain ⟨w, hw⟩ := exists_recurrent_run (sstep A0 A1) (sup A0 A1 α [])
    exact ⟨_, Finset.mem_filter.mpr ⟨Finset.mem_univ _, hw, w, rfl⟩⟩
  obtain ⟨X0, hX0, hmax0⟩ := T.exists_max_image
    (fun Y => muX A0 A1 β e z hidem hmin (run (sstep A0 A1) Y a)) hT
  obtain ⟨-, hrec, hreach⟩ := Finset.mem_filter.mp hX0
  exact ⟨X0, hrec, hreach, fun Y hY hYr =>
    hmax0 Y (Finset.mem_filter.mpr ⟨Finset.mem_univ _, hY, hYr⟩)⟩

/-- A single word drives every support state to a recurrent one. -/
theorem exists_absorbing : ∃ w : List Bool, ∀ X : Fin d → Prop,
    Recurrent (sstep A0 A1) (run (sstep A0 A1) X w) := by
  classical
  have key : ∀ L : List (Fin d → Prop), ∃ w : List Bool, ∀ X ∈ L,
      Recurrent (sstep A0 A1) (run (sstep A0 A1) X w) := by
    intro L
    induction L with
    | nil => exact ⟨[], fun X hX => absurd hX (List.not_mem_nil)⟩
    | cons X L ih =>
      obtain ⟨w1, h1⟩ := ih
      obtain ⟨w2, h2⟩ := exists_recurrent_run (sstep A0 A1) (run (sstep A0 A1) X w1)
      refine ⟨w1 ++ w2, fun Y hY => ?_⟩
      rcases List.mem_cons.mp hY with rfl | hY
      · rw [run_append]; exact h2
      · rw [run_append]; exact recurrent_run (sstep A0 A1) (h1 Y hY) w2
  obtain ⟨w, hw⟩ := key Finset.univ.toList
  exact ⟨w, fun X => hw X (Finset.mem_toList.mpr (Finset.mem_univ X))⟩

include hidem in
/-- Every support after an initial word has an eligible occupied point,
when every word has a finite value. -/
theorem eoSet_nonempty (hfinW : ∀ w, wordValue A0 A1 α β w ≠ ⊤) (u : List Bool) :
    (eoSet A0 A1 β e z (sup A0 A1 α u)).Nonempty := by
  have hR := supp_mul A0 A1
  have hEidem : relComp (supp A0 A1 e) (supp A0 A1 e) = supp A0 A1 e := by rw [← hR, hidem]
  have hv := hfinW (u ++ (e ++ (e ++ z)))
  obtain ⟨x, hx⟩ := WithTop.ne_top_iff_exists.mp hv
  obtain ⟨i, j, a, ev, b, ha, hev, hb, -, -, -⟩ := exists_value_path A0 A1 α β hx.symm
  obtain ⟨j', z0, z1, h0, h1, -⟩ := ent_split_real A0 A1 hev
  obtain ⟨t0, z2, z3, h2, h3, -⟩ := ent_split_real A0 A1 h1
  obtain ⟨t1, z4, z5, h4, h5, -⟩ := ent_split_real A0 A1 h3
  have hfe : ∀ {k l : Fin d} {w : List Bool} {zz : ℝ}, ent A0 A1 k w l = zz → supp A0 A1 w k l :=
    fun h => by change ent A0 A1 _ _ _ ≠ ⊤; rw [h]; exact WithTop.coe_ne_top
  obtain ⟨p, hj'p, hpp, hpt0⟩ := idem_factor (supp A0 A1 e) hEidem (hfe h2)
  have hj' : sup A0 A1 α u j' := by
    unfold sup
    refine ne_top_of_le_ne_top ?_ (rowWord_le_through A0 A1 α i u j')
    rw [ha]; exact WithTop.add_ne_top.mpr ⟨WithTop.coe_ne_top, hfe h0⟩
  refine ⟨p, (mem_eoSet A0 A1 β e z).mpr ⟨⟨hpp, j', hj', hj'p⟩, t1,
    idem_trans (supp A0 A1 e) hEidem hpt0 (hfe h4), ?_⟩⟩
  refine ne_top_of_le_ne_top ?_ (pairing_le_through _ β j)
  rw [pairing_unitRow, hb]
  exact WithTop.add_ne_top.mpr ⟨hfe h5, WithTop.coe_ne_top⟩

end ChooseMax

/-! ## Fair words are typical (Chebyshev for window counts) -/

theorem window_append' (u y v : List Bool) (H : ℕ) (hy : y.length = H) :
    window (u ++ (y ++ v)) u.length H = y := by
  rw [window, List.drop_left, ← hy, List.take_left]

/-- A fixed window of a uniform word is uniform. -/
theorem sum_window_indicator (N t H : ℕ) (x : List Bool) (hx : x.length = H)
    (htH : t + H ≤ N) :
    ∑ w ∈ wordsLen N, (if window w t H = x then (1 : ℝ) else 0) = 2 ^ (N - H) := by
  obtain ⟨r, rfl⟩ : ∃ r, N = t + (H + r) := ⟨N - t - H, by omega⟩
  rw [sum_wordsLen_add]
  have : ∀ u ∈ wordsLen t, ∑ v ∈ wordsLen (H + r), (if window (u ++ v) t H = x then (1 : ℝ) else 0)
      = 2 ^ r := by
    intro u hu
    rw [sum_wordsLen_add]
    have hu' := (mem_wordsLen _ _).mp hu
    calc ∑ y ∈ wordsLen H, ∑ v ∈ wordsLen r,
          (if window (u ++ (y ++ v)) t H = x then (1 : ℝ) else 0)
        = ∑ y ∈ wordsLen H, ∑ v ∈ wordsLen r, (if y = x then (1 : ℝ) else 0) := by
          refine Finset.sum_congr rfl fun y hy => Finset.sum_congr rfl fun v _ => ?_
          rw [← hu', window_append' u y v H ((mem_wordsLen _ _).mp hy)]
      _ = 2 ^ r := by
          rw [Finset.sum_comm, Finset.sum_congr rfl fun v _ => Finset.sum_ite_eq' _ _ _]
          simp [(mem_wordsLen _ _).mpr hx, card_wordsLen]
  rw [Finset.sum_congr rfl this, Finset.sum_const, card_wordsLen]
  simp only [nsmul_eq_mul, Nat.cast_pow, Nat.cast_ofNat]
  rw [show t + (H + r) - H = t + r by omega, pow_add]

/-- Independence of the two halves of a uniform word. -/
theorem sum_wordsLen_mul (a b : ℕ) (F G : List Bool → ℝ) :
    ∑ w ∈ wordsLen (a + b), F (w.take a) * G (w.drop a) =
      (∑ u ∈ wordsLen a, F u) * (∑ v ∈ wordsLen b, G v) := by
  rw [sum_wordsLen_add, Finset.sum_mul_sum]
  refine Finset.sum_congr rfl fun u hu => Finset.sum_congr rfl fun v _ => ?_
  rw [← (mem_wordsLen _ _).mp hu, List.take_left, List.drop_left]

theorem window_take (w : List Bool) (t t' H : ℕ) (h : t + H ≤ t') :
    window w t H = window (w.take t') t H := by
  rw [window, window, List.drop_take, List.take_take]
  congr 1; omega

/-- Two separated windows of a uniform word are independent and uniform. -/
theorem sum_window_indicator_pair (N t t' H : ℕ) (x x' : List Bool) (hx : x.length = H)
    (hx' : x'.length = H) (htt' : t + H ≤ t') (ht'N : t' + H ≤ N) :
    ∑ w ∈ wordsLen N, (if window w t H = x then (1 : ℝ) else 0) *
      (if window w t' H = x' then (1 : ℝ) else 0) = 2 ^ (N - 2 * H) := by
  obtain ⟨b, rfl⟩ : ∃ b, N = t' + b := ⟨N - t', by omega⟩
  have e : ∀ w : List Bool, (if window w t H = x then (1 : ℝ) else 0) *
      (if window w t' H = x' then (1 : ℝ) else 0) =
      (fun u => if window u t H = x then (1 : ℝ) else 0) (w.take t') *
      (fun v => if window v 0 H = x' then (1 : ℝ) else 0) (w.drop t') := by
    intro w
    simp only
    rw [← window_take w t t' H htt']
    rfl
  rw [Finset.sum_congr rfl fun w _ => e w,
    sum_wordsLen_mul t' b (fun u => if window u t H = x then (1 : ℝ) else 0)
      (fun v => if window v 0 H = x' then (1 : ℝ) else 0),
    sum_window_indicator t' t H x hx htt', sum_window_indicator b 0 H x' hx' (by omega),
    ← pow_add]
  congr 1; omega

theorem occ_eq_sum (w : List Bool) (H : ℕ) (x : List Bool) :
    (occ H w x : ℝ) =
      ∑ t ∈ Finset.range (w.length + 1 - H), (if window w t H = x then (1 : ℝ) else 0) := by
  rw [occ, Finset.card_filter]; push_cast; rfl

/-- The second moment of a window count of a uniform word:
`Σ_w (count - μ)² ≤ 2^N · 2H · (N + 1 - H)`. -/
theorem sum_sq_occ_le (N H : ℕ) (x : List Bool) (hx : x.length = H) :
    ∑ w ∈ wordsLen N, ((occ H w x : ℝ) - ((N + 1 - H : ℕ) : ℝ) / (2 : ℝ) ^ H) ^ 2 ≤
      (2 : ℝ) ^ N * (2 * H) * ((N + 1 - H : ℕ) : ℝ) := by
  set T := N + 1 - H
  set p : ℝ := 1 / 2 ^ H with hp
  let ind : List Bool → ℕ → ℝ := fun w t => if window w t H = x then 1 else 0
  have hcount : ∀ w ∈ wordsLen N, (occ H w x : ℝ) - T / 2 ^ H =
      ∑ t ∈ Finset.range T, (ind w t - p) := by
    intro w hw
    rw [occ_eq_sum, (mem_wordsLen _ _).mp hw, Finset.sum_sub_distrib]
    congr 1
    simp [p, div_eq_mul_one_div (T : ℝ)]
  have hone : ∀ t ∈ Finset.range T, ∑ w ∈ wordsLen N, ind w t = 2 ^ N * p := by
    intro t ht
    simp only [Finset.mem_range] at ht
    rw [sum_window_indicator N t H x hx (by omega), hp]
    rw [show N = (N - H) + H by omega, pow_add]
    field_simp
    congr 1; omega
  -- each pair contributes `Σ_w (ind t - p)(ind t' - p) = Σ_w ind t ind t' - 2^N p²`
  have hpair : ∀ t ∈ Finset.range T, ∀ t' ∈ Finset.range T,
      ∑ w ∈ wordsLen N, (ind w t - p) * (ind w t' - p) ≤
        if t < t' + H ∧ t' < t + H then 2 ^ N else 0 := by
    intro t ht t' ht'
    have hexp : ∑ w ∈ wordsLen N, (ind w t - p) * (ind w t' - p) =
        ∑ w ∈ wordsLen N, ind w t * ind w t' - 2 ^ N * p ^ 2 := by
      have e : ∀ w, (ind w t - p) * (ind w t' - p) =
          ind w t * ind w t' - p * ind w t - p * ind w t' + p ^ 2 := fun w => by ring
      simp only [e, Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum,
        hone t ht, hone t' ht', Finset.sum_const, card_wordsLen]
      simp; ring
    simp only [Finset.mem_range] at ht ht'
    rw [hexp]
    have hp2 : 0 ≤ (2 : ℝ) ^ N * p ^ 2 := by positivity
    split_ifs with hclose
    · have hle : ∑ w ∈ wordsLen N, ind w t * ind w t' ≤ ∑ w ∈ wordsLen N, (1 : ℝ) :=
        Finset.sum_le_sum fun w _ => by
          simp only [ind]; split_ifs <;> norm_num
      have : ∑ w ∈ wordsLen N, (1 : ℝ) = 2 ^ N := by simp [card_wordsLen]
      linarith
    · have hsep : ∑ w ∈ wordsLen N, ind w t * ind w t' = 2 ^ N * p ^ 2 := by
        have h2H : (2 : ℝ) ^ N * p ^ 2 = 2 ^ (N - 2 * H) := by
          have e2 : (2 : ℝ) ^ N = 2 ^ (N - 2 * H) * (2 ^ H) ^ 2 := by
            rw [← pow_mul, ← pow_add]; congr 1; omega
          rw [e2, hp]; field_simp
        rw [h2H]
        rcases not_and_or.mp hclose with h | h
        · rw [Finset.sum_congr rfl fun w _ => mul_comm (ind w t) (ind w t')]
          exact sum_window_indicator_pair N t' t H x x hx hx (by omega) (by omega)
        · exact sum_window_indicator_pair N t t' H x x hx hx (by omega) (by omega)
      linarith
  have hclose_card : ∀ t ∈ Finset.range T,
      ((Finset.range T).filter fun t' => t < t' + H ∧ t' < t + H).card ≤ 2 * H := by
    intro t _
    calc ((Finset.range T).filter fun t' => t < t' + H ∧ t' < t + H).card
        ≤ (Finset.Ico (t + 1 - H) (t + H)).card := by
          apply Finset.card_le_card
          intro t' ht'
          simp only [Finset.mem_filter, Finset.mem_range] at ht'
          simp only [Finset.mem_Ico]; omega
      _ ≤ 2 * H := by simp; omega
  calc ∑ w ∈ wordsLen N, ((occ H w x : ℝ) - (T : ℝ) / (2 : ℝ) ^ H) ^ 2
      = ∑ w ∈ wordsLen N, ∑ t ∈ Finset.range T, ∑ t' ∈ Finset.range T,
          (ind w t - p) * (ind w t' - p) := by
        refine Finset.sum_congr rfl fun w hw => ?_
        rw [hcount w hw, sq, Finset.sum_mul_sum]
    _ = ∑ t ∈ Finset.range T, ∑ t' ∈ Finset.range T, ∑ w ∈ wordsLen N,
          (ind w t - p) * (ind w t' - p) := by
        rw [Finset.sum_comm]
        refine Finset.sum_congr rfl fun t _ => ?_
        rw [Finset.sum_comm]
    _ ≤ ∑ t ∈ Finset.range T, ∑ t' ∈ Finset.range T,
          (if t < t' + H ∧ t' < t + H then (2 : ℝ) ^ N else 0) :=
        Finset.sum_le_sum fun t ht => Finset.sum_le_sum fun t' ht' => hpair t ht t' ht'
    _ ≤ ∑ t ∈ Finset.range T, (2 : ℝ) ^ N * (2 * H) := by
        refine Finset.sum_le_sum fun t ht => ?_
        rw [← Finset.sum_filter, Finset.sum_const, nsmul_eq_mul, mul_comm]
        gcongr
        exact_mod_cast hclose_card t ht
    _ = (2 : ℝ) ^ N * (2 * H) * T := by simp; ring

open Classical in
/-- Few uniform words fail to be `(H, η)`-fair. -/
theorem card_not_fair (N H : ℕ) (hH : 1 ≤ H) (η : ℝ) (hη : 0 < η) (hN : 1 ≤ N) :
    (((wordsLen N).filter fun w => ¬ Fair H η w).card : ℝ) ≤
      2 ^ N * (2 ^ H * (2 * H) / (η ^ 2 * N)) := by
  classical
  set T := N + 1 - H
  have hTN : (T : ℝ) ≤ N := by exact_mod_cast (show T ≤ N by omega)
  have hNr : (0 : ℝ) < N := by exact_mod_cast hN
  have hsub : ((wordsLen N).filter fun w => ¬ Fair H η w) ⊆
      (wordsLen H).biUnion fun x => (wordsLen N).filter fun w =>
        (η * N) ^ 2 ≤ ((occ H w x : ℝ) - (T : ℝ) / (2 : ℝ) ^ H) ^ 2 := by
    intro w hw
    simp only [Finset.mem_filter, Fair, not_forall, not_le] at hw
    obtain ⟨hwN, x, hx, hlt⟩ := hw
    refine Finset.mem_biUnion.mpr ⟨x, hx, Finset.mem_filter.mpr ⟨hwN, ?_⟩⟩
    rw [(mem_wordsLen _ _).mp hwN] at hlt
    have h0 : 0 ≤ η * N := by positivity
    have := sq_le_sq' (by linarith [neg_abs_le ((occ H w x : ℝ) - (T : ℝ) / (2 : ℝ) ^ H)])
      hlt.le
    rwa [sq_abs] at this
  have hper : ∀ x ∈ wordsLen H,
      (((wordsLen N).filter fun w =>
        (η * N) ^ 2 ≤ ((occ H w x : ℝ) - (T : ℝ) / (2 : ℝ) ^ H) ^ 2).card : ℝ) * (η * N) ^ 2 ≤
        (2 : ℝ) ^ N * (2 * H) * T := by
    intro x hx
    refine le_trans ?_ (sum_sq_occ_le N H x ((mem_wordsLen _ _).mp hx))
    calc (((wordsLen N).filter fun w =>
          (η * N) ^ 2 ≤ ((occ H w x : ℝ) - (T : ℝ) / (2 : ℝ) ^ H) ^ 2).card : ℝ) * (η * N) ^ 2
        = ∑ w ∈ (wordsLen N).filter (fun w =>
            (η * N) ^ 2 ≤ ((occ H w x : ℝ) - (T : ℝ) / (2 : ℝ) ^ H) ^ 2), (η * N) ^ 2 := by
          rw [Finset.sum_const, nsmul_eq_mul]
      _ ≤ ∑ w ∈ (wordsLen N).filter (fun w =>
            (η * N) ^ 2 ≤ ((occ H w x : ℝ) - (T : ℝ) / (2 : ℝ) ^ H) ^ 2),
            ((occ H w x : ℝ) - (T : ℝ) / (2 : ℝ) ^ H) ^ 2 :=
          Finset.sum_le_sum fun w hw => (Finset.mem_filter.mp hw).2
      _ ≤ ∑ w ∈ wordsLen N, ((occ H w x : ℝ) - (T : ℝ) / (2 : ℝ) ^ H) ^ 2 :=
          Finset.sum_le_sum_of_subset_of_nonneg (Finset.filter_subset _ _)
            fun _ _ _ => sq_nonneg _
  have hpos : (0 : ℝ) < (η * N) ^ 2 := by positivity
  have hmain : (((wordsLen N).filter fun w => ¬ Fair H η w).card : ℝ) * (η * N) ^ 2 ≤
      2 ^ H * ((2 : ℝ) ^ N * (2 * H) * T) :=
    calc (((wordsLen N).filter fun w => ¬ Fair H η w).card : ℝ) * (η * N) ^ 2
        ≤ (((wordsLen H).biUnion fun x => (wordsLen N).filter fun w =>
          (η * N) ^ 2 ≤ ((occ H w x : ℝ) - (T : ℝ) / (2 : ℝ) ^ H) ^ 2).card : ℝ) *
            (η * N) ^ 2 := by
          gcongr
      _ ≤ (∑ x ∈ wordsLen H, (((wordsLen N).filter fun w =>
          (η * N) ^ 2 ≤ ((occ H w x : ℝ) - (T : ℝ) / (2 : ℝ) ^ H) ^ 2).card : ℝ)) *
            (η * N) ^ 2 := by
          gcongr
          exact_mod_cast Finset.card_biUnion_le
      _ ≤ ∑ x ∈ wordsLen H, (2 : ℝ) ^ N * (2 * H) * T := by
          rw [Finset.sum_mul]
          exact Finset.sum_le_sum hper
      _ = 2 ^ H * ((2 : ℝ) ^ N * (2 * H) * T) := by
          rw [Finset.sum_const, card_wordsLen, nsmul_eq_mul]; push_cast; ring
  rw [← le_div_iff₀ hpos] at hmain
  refine le_trans hmain ?_
  rw [div_le_iff₀ hpos]
  have : (2 : ℝ) ^ H * ((2 : ℝ) ^ N * (2 * H) * T) ≤ 2 ^ H * ((2 : ℝ) ^ N * (2 * H) * N) := by
    gcongr
  calc (2 : ℝ) ^ H * ((2 : ℝ) ^ N * (2 * H) * T) ≤ 2 ^ H * ((2 : ℝ) ^ N * (2 * H) * N) := this
    _ = 2 ^ N * (2 ^ H * (2 * H) / (η ^ 2 * N)) * (η * N) ^ 2 := by
        field_simp

open Classical in
/-- Few uniform words fail to be fair up to window length `H0`. -/
theorem card_not_fairU (N H0 : ℕ) (η : ℝ) (hη : 0 < η) (hN : 1 ≤ N) :
    (((wordsLen N).filter fun w => ¬ FairU H0 η w).card : ℝ) ≤
      2 ^ N * (H0 * (2 ^ H0 * (2 * H0) / (η ^ 2 * N))) := by
  have hsub : ((wordsLen N).filter fun w => ¬ FairU H0 η w) ⊆
      (Finset.Icc 1 H0).biUnion fun H => (wordsLen N).filter fun w => ¬ Fair H η w := by
    intro w hw
    simp only [Finset.mem_filter, FairU, not_forall] at hw
    obtain ⟨hwN, H, h1, h2, hH⟩ := hw
    exact Finset.mem_biUnion.mpr ⟨H, Finset.mem_Icc.mpr ⟨h1, h2⟩, Finset.mem_filter.mpr ⟨hwN, hH⟩⟩
  have hNr : (0 : ℝ) < N := by exact_mod_cast hN
  calc (((wordsLen N).filter fun w => ¬ FairU H0 η w).card : ℝ)
      ≤ (((Finset.Icc 1 H0).biUnion fun H => (wordsLen N).filter fun w => ¬ Fair H η w).card : ℝ) := by
        exact_mod_cast Finset.card_le_card hsub
    _ ≤ ∑ H ∈ Finset.Icc 1 H0, (((wordsLen N).filter fun w => ¬ Fair H η w).card : ℝ) := by
        exact_mod_cast Finset.card_biUnion_le
    _ ≤ ∑ H ∈ Finset.Icc 1 H0, 2 ^ N * (2 ^ H0 * (2 * H0) / (η ^ 2 * N)) := by
        refine Finset.sum_le_sum fun H hH => ?_
        obtain ⟨h1, h2⟩ := Finset.mem_Icc.mp hH
        refine le_trans (card_not_fair N H h1 η hη hN) ?_
        have h2' : (H : ℝ) ≤ H0 := by exact_mod_cast h2
        have h3 : (2 : ℝ) ^ H ≤ 2 ^ H0 := pow_le_pow_right₀ (by norm_num) h2
        have h4 : (2 : ℝ) ^ H * (2 * H) ≤ 2 ^ H0 * (2 * H0) :=
          mul_le_mul h3 (by linarith) (by positivity) (by positivity)
        have h5 : (0 : ℝ) < η ^ 2 * N := by positivity
        gcongr
    _ = 2 ^ N * (H0 * (2 ^ H0 * (2 * H0) / (η ^ 2 * N))) := by
        rw [Finset.sum_const, Nat.card_Icc, nsmul_eq_mul]; push_cast; ring

open Classical in
/-- The fair words up to window length `H0` have density tending to one. -/
theorem fairU_typical (H0 : ℕ) (η : ℝ) (hη : 0 < η) (θ : ℝ) (hθ : 0 < θ) :
    ∃ N0 : ℕ, ∀ N, N0 ≤ N →
      (((wordsLen N).filter fun w => ¬ FairU H0 η w).card : ℝ) ≤ θ * 2 ^ N := by
  set c : ℝ := H0 * (2 ^ H0 * (2 * H0) / η ^ 2)
  have hc : 0 ≤ c := by positivity
  obtain ⟨N0, hN0⟩ := exists_nat_gt (c / θ)
  refine ⟨N0 + 1, fun N hN => ?_⟩
  have hN1 : 1 ≤ N := by omega
  have hNr : (0 : ℝ) < N := by exact_mod_cast hN1
  refine le_trans (card_not_fairU N H0 η hη hN1) ?_
  have hcN : c / N ≤ θ := by
    rw [div_le_iff₀ hNr]
    have : (N0 : ℝ) + 1 ≤ N := by exact_mod_cast hN
    rw [div_lt_iff₀ hθ] at hN0
    nlinarith
  have e : H0 * (2 ^ H0 * (2 * H0) / (η ^ 2 * N)) = c / N := by
    simp only [c]; field_simp
  rw [e, mul_comm]
  exact mul_le_mul_of_nonneg_right hcN (by positivity)

/-- A fair word contains every pattern of a window length it is fair for,
once it is long enough. -/
theorem infix_of_fair {H : ℕ} {η : ℝ} {x p : List Bool} (hx : Fair H η x) (hp : p.length = H)
    (hH : 1 ≤ H) (hηx : η * x.length < ((x.length + 1 - H : ℕ) : ℝ) / 2 ^ H) : p <:+: x := by
  classical
  have h1 := hx p ((mem_wordsLen _ _).mpr hp)
  have hocc : 0 < occ H x p := by
    by_contra h0
    push_neg at h0
    have : occ H x p = 0 := by omega
    rw [this, Nat.cast_zero, zero_sub, abs_neg] at h1
    have := le_abs_self (((x.length + 1 - H : ℕ) : ℝ) / 2 ^ H)
    linarith
  obtain ⟨t, ht⟩ := Finset.card_pos.mp hocc
  have hw := (Finset.mem_filter.mp ht).2
  rw [← hw]
  exact (List.take_prefix _ _).isInfix.trans (List.drop_suffix _ _).isInfix

/-- A word fair up to window length `H0`, with `η ≤ 2^(-H0-1)` and length
at least `2 H0`, contains every pattern of length between `1` and `H0`. -/
theorem infix_of_fairU {H0 : ℕ} {η : ℝ} {x p : List Bool} (hx : FairU H0 η x)
    (hp1 : 1 ≤ p.length) (hp : p.length ≤ H0) (hη : η < 1 / 2 ^ (H0 + 1))
    (hlen : 2 * H0 ≤ x.length) : p <:+: x := by
  refine infix_of_fair (hx p.length hp1 hp) rfl hp1 ?_
  have hL : (0 : ℝ) < x.length := by
    have : 1 ≤ x.length := by omega
    exact_mod_cast this
  have h2 : (x.length : ℝ) / 2 ≤ ((x.length + 1 - p.length : ℕ) : ℝ) := by
    rw [Nat.cast_sub (by omega)]; push_cast
    have : (2 * p.length : ℝ) ≤ x.length := by exact_mod_cast (show 2 * p.length ≤ x.length by omega)
    linarith
  have h3 : (2 : ℝ) ^ p.length ≤ 2 ^ H0 := pow_le_pow_right₀ (by norm_num) hp
  calc η * x.length < 1 / 2 ^ (H0 + 1) * x.length := by gcongr
    _ = (x.length : ℝ) / 2 / 2 ^ H0 := by
        rw [pow_succ]; field_simp
    _ ≤ ((x.length + 1 - p.length : ℕ) : ℝ) / 2 ^ p.length := by
        gcongr

/-! ## The residue of a parity word (Section 4) -/

/-- The Terras formula: a number whose first parities are `P` is
`rho_K(P) + 2^|P| 3^(-ones P) T^|P|(n)` modulo `2^K`. -/
theorem cast_eq_rho (K : ℕ) : ∀ (P : List Bool) (n : ℕ),
    (∀ i < P.length, collatzT^[i] n % 2 = (P.getD i false).toNat) →
    ((n : ℕ) : ZMod (2 ^ K)) = L5354.rho K P +
      2 ^ P.length * (3 : ZMod (2 ^ K))⁻¹ ^ L5354.ones P * ((collatzT^[P.length] n : ℕ) : ZMod (2 ^ K)) := by
  intro P
  induction P with
  | nil => intro n _; simp [L5354.rho, L5354.ones]
  | cons c t ih =>
    intro n hP
    have h0 : n % 2 = c.toNat := by simpa using hP 0 (by simp)
    have ht : ∀ i < t.length, collatzT^[i] (collatzT n) % 2 = (t.getD i false).toNat := by
      intro i hi
      have := hP (i + 1) (by simp; omega)
      simpa [Function.iterate_succ_apply] using this
    have hih := ih (collatzT n) ht
    have hit : collatzT^[(c :: t).length] n = collatzT^[t.length] (collatzT n) := by
      simp [Function.iterate_succ_apply]
    rw [hit]
    have h3 := L5354.three_mul_inv K
    cases c
    · -- even step: `n = 2 T(n)`
      have hn : n = 2 * collatzT n := by
        rw [collatzT_of_even (by simpa using h0)]; simp at h0; omega
      have e1 : ((n : ℕ) : ZMod (2 ^ K)) = 2 * ((collatzT n : ℕ) : ZMod (2 ^ K)) := by
        conv_lhs => rw [hn]
        push_cast; ring
      rw [e1, hih]
      simp only [L5354.rho, L5354.ones, List.length_cons]
      simp; ring
    · -- odd step: `3 n + 1 = 2 T(n)`
      have hn : 3 * n + 1 = 2 * collatzT n := by
        rw [collatzT_of_odd (by simpa using h0)]; simp at h0; omega
      have e1 : ((n : ℕ) : ZMod (2 ^ K)) =
          (3 : ZMod (2 ^ K))⁻¹ * (2 * ((collatzT n : ℕ) : ZMod (2 ^ K)) - 1) := by
        have : (3 : ZMod (2 ^ K)) * ((n : ℕ) : ZMod (2 ^ K)) + 1 =
            2 * ((collatzT n : ℕ) : ZMod (2 ^ K)) := by
          have := congrArg (fun x : ℕ => (x : ZMod (2 ^ K))) hn
          push_cast at this; exact this
        calc ((n : ℕ) : ZMod (2 ^ K)) = (3 : ZMod (2 ^ K))⁻¹ * (3 * (n : ZMod (2 ^ K))) := by
              rw [← mul_assoc, mul_comm _ (3 : ZMod (2 ^ K)), h3, one_mul]
          _ = _ := by rw [← this]; ring
      rw [e1, hih]
      simp only [L5354.rho, L5354.ones, List.length_cons]
      simp; ring

/-- A number whose first `|P|` parities are `P` is `rho(P)` modulo `2^|P|`. -/
theorem mod_eq_rho (P : List Bool) (n : ℕ)
    (hP : ∀ i < P.length, collatzT^[i] n % 2 = (P.getD i false).toNat) :
    n % 2 ^ P.length = (L5354.rho P.length P).val := by
  have h := cast_eq_rho P.length P n hP
  have h2 : (2 : ZMod (2 ^ P.length)) ^ P.length = 0 := by
    exact_mod_cast ZMod.natCast_self (2 ^ P.length)
  rw [h2, zero_mul, zero_mul, add_zero] at h
  rw [← h, ZMod.val_natCast]

theorem mod_eq_rho' (P : List Bool) (n K : ℕ) (hK : P.length = K)
    (hP : ∀ i < P.length, collatzT^[i] n % 2 = (P.getD i false).toNat) :
    n % 2 ^ K = (L5354.rho K P).val := by
  subst hK; exact mod_eq_rho P n hP

/-- The residue `rho(P)` has the parities `P`. -/
theorem rho_parity (P : List Bool) :
    ∀ i < P.length, collatzT^[i] (L5354.rho P.length P).val % 2 = (P.getD i false).toNat := by
  obtain ⟨r, c, hr, -, hrt⟩ := affine_parity P
  obtain ⟨-, hpar, -⟩ := hrt 0
  simp only [mul_zero, add_zero] at hpar
  have hmod := mod_eq_rho P r hpar
  rw [Nat.mod_eq_of_lt hr] at hmod
  rw [← hmod]
  exact hpar

/-! ## Binary words of residues -/

theorem toBits_add (a : ℕ) : ∀ (b L : ℕ), toBits (a + b) L = toBits a (L / 2 ^ b) ++ toBits b L := by
  intro b
  induction b with
  | zero => intro L; simp [toBits]
  | succ b ih =>
    intro L
    rw [← add_assoc, toBits, ih, toBits, List.append_assoc, Nat.div_div_eq_div_mul, pow_succ']

theorem toBits_mod : ∀ (k L : ℕ), toBits k (L % 2 ^ k) = toBits k L := by
  intro k L
  have h1 := toBits_bval (toBits k L)
  rw [toBits_length, bval_toBits] at h1
  exact h1

/-- The length-`H` window at position `a` of a binary word of `L`. -/
theorem window_toBits (a H c L : ℕ) :
    window (toBits (a + (H + c)) L) a H = toBits H (L / 2 ^ c) := by
  rw [toBits_add, toBits_add]
  have ha : (toBits a (L / 2 ^ (H + c))).length = a := toBits_length _ _
  have := window_append' (toBits a (L / 2 ^ (H + c))) (toBits H (L / 2 ^ c)) (toBits c L) H
    (toBits_length _ _)
  rwa [ha] at this

theorem sum_range_toBits (H : ℕ) (f : List Bool → ℝ) :
    ∑ w ∈ wordsLen H, f w = ∑ k ∈ Finset.range (2 ^ H), f (toBits H k) := by
  refine Finset.sum_nbij' bval (toBits H) ?_ ?_ ?_ ?_ ?_
  · intro w hw
    have := (mem_wordsLen _ _).mp hw
    exact Finset.mem_coe.mpr (Finset.mem_range.mpr (by rw [← this]; exact bval_lt w))
  · intro k _
    exact Finset.mem_coe.mpr ((mem_wordsLen _ _).mpr (toBits_length _ _))
  · intro w hw
    have := (mem_wordsLen _ _).mp hw
    rw [← this]; exact toBits_bval w
  · intro k hk
    rw [bval_toBits, Nat.mod_eq_of_lt (Finset.mem_range.mp (Finset.mem_coe.mp hk))]
  · intro w hw
    have := (mem_wordsLen _ _).mp hw
    rw [← this, toBits_bval]

/-! ## Blocks of the biased residue (Section 4, via L5354) -/

theorem bern_sum (p : ℝ) : ∑ c : Bool, L5354.bern p c = 1 := by
  simp [L5354.bern]

theorem bern_nonneg {p : ℝ} (hp0 : 0 ≤ p) (hp1 : p ≤ 1) (c : Bool) : 0 ≤ L5354.bern p c := by
  cases c <;> simp [L5354.bern] <;> linarith

/-- An expectation of a function of the first `n` biased bits only. -/
theorem Ex_take (p : ℝ) (n K : ℕ) (hn : n ≤ K) (G : List Bool → ℝ) :
    L5354.Ex (L5354.bern p) K (fun y => G (y.take n)) = L5354.Ex (L5354.bern p) n G := by
  obtain ⟨k, rfl⟩ : ∃ k, K = n + k := ⟨K - n, by omega⟩
  rw [L5354.Ex_append]
  refine L5354.Ex_congr _ _ _ _ fun t ht => ?_
  rw [L5354.Ex_congr _ _ _ (fun _ => G t) (fun t' _ => by rw [← ht, List.take_left]),
    L5354.Ex_const (bern_sum p)]

/-- The expectation of a function of the top `H` bits of the biased
residue of length `j` differs from the uniform average by at most twice
the bound times the total variation of L5354. -/
theorem ex_block_ge (p : ℝ) (hp0 : 0 ≤ p) (hp1 : p ≤ 1) (η : List Bool) (H n : ℕ) (hH : H ≤ η.length + n)
    (f : List Bool → ℝ) (Mf : ℝ) (hf : ∀ x, x.length = H → |f x| ≤ Mf) :
    wavg f H - 2 * Mf * L5354.blockTV p η H (η.length + n) ≤
      L5354.Ex (L5354.bern p) n (fun t =>
        f (toBits H ((L5354.rho (η.length + n) (η ++ t)).val / 2 ^ (η.length + n - H)))) := by
  set j := η.length + n
  have hval : ∀ t : List Bool, (L5354.rho j (η ++ t)).val / 2 ^ (j - H) =
      (L5354.rho j (η ++ t)).val * 2 ^ H / 2 ^ j := by
    intro t
    generalize (L5354.rho j (η ++ t)).val = x
    rw [show 2 ^ j = 2 ^ (j - H) * 2 ^ H by rw [← pow_add]; congr 1; omega,
      Nat.mul_div_mul_right _ _ (by positivity)]
  have hlt : ∀ t : List Bool, (L5354.rho j (η ++ t)).val * 2 ^ H / 2 ^ j < 2 ^ H := by
    intro t
    rw [Nat.div_lt_iff_lt_mul (by positivity)]
    have := ZMod.val_lt (L5354.rho j (η ++ t))
    calc (L5354.rho j (η ++ t)).val * 2 ^ H < 2 ^ j * 2 ^ H := by
          exact Nat.mul_lt_mul_of_pos_right this (by positivity)
      _ = 2 ^ H * 2 ^ j := by ring
  -- the expectation as a sum against the block law
  have hsplit : ∀ t : List Bool, f (toBits H ((L5354.rho j (η ++ t)).val / 2 ^ (j - H))) =
      ∑ k ∈ Finset.range (2 ^ H), f (toBits H k) *
        (if (L5354.rho j (η ++ t)).val * 2 ^ H / 2 ^ j = k then 1 else 0) := by
    intro t
    rw [hval t, Finset.sum_eq_single ((L5354.rho j (η ++ t)).val * 2 ^ H / 2 ^ j)]
    · simp
    · intro k _ hk; simp [Ne.symm hk]
    · intro h; exact absurd (Finset.mem_range.mpr (hlt t)) h
  have hEx : L5354.Ex (L5354.bern p) n (fun t =>
      f (toBits H ((L5354.rho j (η ++ t)).val / 2 ^ (j - H)))) =
      ∑ k ∈ Finset.range (2 ^ H), f (toBits H k) * L5354.blockLaw p η H j k := by
    simp_rw [hsplit]
    rw [L5354.Ex_sum]
    refine Finset.sum_congr rfl fun k _ => ?_
    rw [L5354.Ex_const_mul, L5354.blockLaw_eq]
  rw [hEx]
  have hw : wavg f H = ∑ k ∈ Finset.range (2 ^ H), f (toBits H k) * (1 / 2 ^ H) := by
    unfold wavg
    rw [sum_range_toBits, Finset.sum_div]
    refine Finset.sum_congr rfl fun k _ => by ring
  rw [hw]
  have hdiff : |∑ k ∈ Finset.range (2 ^ H), f (toBits H k) * L5354.blockLaw p η H j k -
      ∑ k ∈ Finset.range (2 ^ H), f (toBits H k) * (1 / 2 ^ H)| ≤
      2 * Mf * L5354.blockTV p η H j := by
    rw [← Finset.sum_sub_distrib]
    refine le_trans (Finset.abs_sum_le_sum_abs _ _) ?_
    have hb : ∀ k ∈ Finset.range (2 ^ H), |f (toBits H k) * L5354.blockLaw p η H j k -
        f (toBits H k) * (1 / 2 ^ H)| ≤ Mf * |L5354.blockLaw p η H j k - 1 / 2 ^ H| := by
      intro k _
      rw [← mul_sub, abs_mul]
      exact mul_le_mul_of_nonneg_right (hf _ (toBits_length _ _)) (abs_nonneg _)
    refine le_trans (Finset.sum_le_sum hb) ?_
    rw [← Finset.mul_sum, L5354.blockTV]
    have : 0 ≤ Mf := le_trans (abs_nonneg _) (hf (toBits H 0) (toBits_length _ _))
    nlinarith [Finset.sum_nonneg (fun k (_ : k ∈ Finset.range (2 ^ H)) =>
      abs_nonneg (L5354.blockLaw p η H j k - 1 / 2 ^ H))]
  linarith [(abs_le.mp hdiff).1]

/-! ## Collatz segments with matched suffixes (Section 4) -/

theorem collatzT_two_pow_mul_add (k Q R : ℕ) (hk : 1 ≤ k) :
    collatzT (2 ^ k * Q + R) = 2 ^ (k - 1) * 3 ^ (R % 2) * Q + collatzT R := by
  obtain ⟨k, rfl⟩ : ∃ k', k = k' + 1 := ⟨k - 1, by omega⟩
  simp only [Nat.add_sub_cancel]
  rw [show 2 ^ (k + 1) * Q = 2 * (2 ^ k * Q) by ring,
    show 2 ^ k * 3 ^ (R % 2) * Q = 3 ^ (R % 2) * (2 ^ k * Q) by ring]
  generalize 2 ^ k * Q = X
  rcases Nat.mod_two_eq_zero_or_one R with h | h
  · rw [collatzT_of_even (by omega), collatzT_of_even h, h]; simp; omega
  · rw [collatzT_of_odd (by omega), collatzT_of_odd h, h]; simp; omega

theorem oddSteps_succ (n j : ℕ) : oddSteps n (j + 1) = oddSteps n j + parityVec n j := by
  simp [oddSteps, Finset.sum_range_succ]

/-- The affine segment identity: `T^j (2^k Q + R) = 2^(k-j) 3^(o_j(R)) Q + T^j R`
for `j ≤ k`. -/
theorem iterate_two_pow_mul_add (k Q R : ℕ) :
    ∀ j ≤ k, collatzT^[j] (2 ^ k * Q + R) =
      2 ^ (k - j) * 3 ^ oddSteps R j * Q + collatzT^[j] R := by
  intro j
  induction j with
  | zero => intro _; simp [oddSteps]
  | succ j ih =>
    intro hj
    rw [Function.iterate_succ_apply', Function.iterate_succ_apply', ih (by omega),
      show 2 ^ (k - j) * 3 ^ oddSteps R j * Q = 2 ^ (k - j) * (3 ^ oddSteps R j * Q) by ring,
      collatzT_two_pow_mul_add _ _ _ (by omega), oddSteps_succ, pow_add]
    simp only [parityVec]
    rw [show k - (j + 1) = k - j - 1 by omega]
    ring

theorem parityVec_two_pow_mul_add (k Q R j : ℕ) (hj : j < k) :
    parityVec (2 ^ k * Q + R) j = parityVec R j := by
  unfold parityVec
  rw [iterate_two_pow_mul_add k Q R j hj.le]
  obtain ⟨i, hi⟩ : ∃ i, k - j = i + 1 := ⟨k - j - 1, by omega⟩
  rw [hi, pow_succ]
  simp [Nat.add_mod, Nat.mul_mod, Nat.mul_assoc]

theorem oddSteps_two_pow_mul_add (k Q R j : ℕ) (hj : j ≤ k) :
    oddSteps (2 ^ k * Q + R) j = oddSteps R j := by
  unfold oddSteps
  exact Finset.sum_congr rfl fun i hi =>
    parityVec_two_pow_mul_add k Q R i (by simp at hi; omega)

/-- The offset bound `2^j T^j(R) + 2^j ≤ 3^(o_j(R)) (R + 2^j)`. -/
theorem iterate_offset_bound (R : ℕ) :
    ∀ j, 2 ^ j * collatzT^[j] R + 2 ^ j ≤ 3 ^ oddSteps R j * (R + 2 ^ j) := by
  intro j
  induction j with
  | zero => simp [oddSteps]
  | succ j ih =>
    rw [Function.iterate_succ_apply', oddSteps_succ, pow_succ, pow_add]
    have h3 : 1 ≤ 3 ^ oddSteps R j := Nat.one_le_pow _ _ (by norm_num)
    have h2 : 2 ^ j ≤ 3 ^ oddSteps R j * 2 ^ j := Nat.le_mul_of_pos_left _ h3
    unfold parityVec
    generalize collatzT^[j] R = x at ih ⊢
    rcases Nat.even_or_odd' x with ⟨c, rfl | rfl⟩
    · rw [collatzT_of_even (by omega), show 2 * c % 2 = 0 by omega,
        show 2 * c / 2 = c by omega]
      simp only [pow_zero, mul_one]
      nlinarith
    · rw [collatzT_of_odd (by omega), show (2 * c + 1) % 2 = 1 by omega,
        show (3 * (2 * c + 1) + 1) / 2 = 3 * c + 2 by omega]
      simp only [pow_one]
      nlinarith

/-! ## Chaining the drop along a segment (Section 5) -/

/-- Summing the uniform drop along an orbit segment staying at or above 2:
`g(T^m n) + Σ_(j<m) δ 1_E(T^j n) ≤ g(n)`. -/
theorem drop_chain {g : ℕ → WithBot ℝ} {E : Set ℕ} {δ : ℝ} (hg : UniformDrop g E δ) (n : ℕ) :
    ∀ m : ℕ, (∀ j < m, 2 ≤ collatzT^[j] n) →
      g (collatzT^[m] n) + ((∑ j ∈ Finset.range m, E.indicator (fun _ => δ) (collatzT^[j] n) : ℝ) :
        WithBot ℝ) ≤ g n := by
  intro m
  induction m with
  | zero => intro _; simp
  | succ m ih =>
    intro h2
    have hstep := hg (collatzT^[m] n) (h2 m (by omega))
    rw [Finset.sum_range_succ, Function.iterate_succ_apply', WithBot.coe_add]
    calc g (collatzT (collatzT^[m] n)) +
          (((∑ j ∈ Finset.range m, E.indicator (fun _ => δ) (collatzT^[j] n) : ℝ) : WithBot ℝ) +
            ((E.indicator (fun _ => δ) (collatzT^[m] n) : ℝ) : WithBot ℝ))
        = (g (collatzT (collatzT^[m] n)) +
            ((E.indicator (fun _ => δ) (collatzT^[m] n) : ℝ) : WithBot ℝ)) +
          ((∑ j ∈ Finset.range m, E.indicator (fun _ => δ) (collatzT^[j] n) : ℝ) : WithBot ℝ) := by
          rw [add_comm (((∑ j ∈ Finset.range m, E.indicator (fun _ => δ) (collatzT^[j] n) : ℝ) :
            WithBot ℝ)), ← add_assoc]
      _ ≤ g (collatzT^[m] n) +
          ((∑ j ∈ Finset.range m, E.indicator (fun _ => δ) (collatzT^[j] n) : ℝ) : WithBot ℝ) :=
          add_le_add hstep le_rfl
      _ ≤ g n := ih fun j hj => h2 j (by omega)

/-- Every point of the segment from `2^k Q + R` with `Q ≥ 1` before step `k`
is at least 2. -/
theorem iterate_ge_two (k Q R : ℕ) (hQ : 1 ≤ Q) (j : ℕ) (hj : j < k) :
    2 ≤ collatzT^[j] (2 ^ k * Q + R) := by
  rw [iterate_two_pow_mul_add k Q R j hj.le]
  have h1 : 2 ≤ 2 ^ (k - j) := by
    calc 2 = 2 ^ 1 := by norm_num
      _ ≤ 2 ^ (k - j) := Nat.pow_le_pow_right (by norm_num) (by omega)
  have h3 : 1 ≤ 3 ^ oddSteps R j := Nat.one_le_pow _ _ (by norm_num)
  have := Nat.mul_le_mul (Nat.mul_le_mul h1 h3) hQ
  omega

/-- The drop counts on the three sets: odd steps, even steps, all steps. -/
theorem sum_indicator_oddSet (δ : ℝ) (n m : ℕ) (h2 : ∀ j < m, 2 ≤ collatzT^[j] n) :
    ∑ j ∈ Finset.range m, oddSet.indicator (fun _ => δ) (collatzT^[j] n) =
      δ * oddSteps n m := by
  unfold oddSteps
  rw [Nat.cast_sum, Finset.mul_sum]
  refine Finset.sum_congr rfl fun j hj => ?_
  have hj2 := h2 j (Finset.mem_range.mp hj)
  unfold parityVec
  rcases Nat.mod_two_eq_zero_or_one (collatzT^[j] n) with h | h
  · rw [Set.indicator_of_notMem (fun hm => by
      obtain ⟨_, k, hk⟩ := hm; omega), h]; simp
  · rw [Set.indicator_of_mem (show collatzT^[j] n ∈ oddSet from ⟨by omega, Nat.odd_iff.mpr h⟩),
      h]; simp

theorem sum_indicator_evenSet (δ : ℝ) (n m : ℕ) (h2 : ∀ j < m, 2 ≤ collatzT^[j] n) :
    ∑ j ∈ Finset.range m, evenSet.indicator (fun _ => δ) (collatzT^[j] n) =
      δ * ((m : ℝ) - oddSteps n m) := by
  have hsplit : ∀ j ∈ Finset.range m, evenSet.indicator (fun _ => δ) (collatzT^[j] n) =
      δ - oddSet.indicator (fun _ => δ) (collatzT^[j] n) := by
    intro j hj
    have hj2 := h2 j (Finset.mem_range.mp hj)
    rcases Nat.mod_two_eq_zero_or_one (collatzT^[j] n) with h | h
    · rw [Set.indicator_of_mem (show collatzT^[j] n ∈ evenSet from ⟨hj2, Nat.even_iff.mpr h⟩),
        Set.indicator_of_notMem (fun hm => by
        obtain ⟨_, k, hk⟩ := hm; omega)]; simp
    · rw [Set.indicator_of_notMem (fun hm => by obtain ⟨_, k, hk⟩ := hm; omega),
        Set.indicator_of_mem (show collatzT^[j] n ∈ oddSet from ⟨by omega, Nat.odd_iff.mpr h⟩)]
      simp
  rw [Finset.sum_congr rfl hsplit, Finset.sum_sub_distrib, sum_indicator_oddSet δ n m h2]
  simp; ring

theorem sum_indicator_allSet (δ : ℝ) (n m : ℕ) (h2 : ∀ j < m, 2 ≤ collatzT^[j] n) :
    ∑ j ∈ Finset.range m, allSet.indicator (fun _ => δ) (collatzT^[j] n) = δ * m := by
  rw [Finset.sum_congr rfl fun j hj => Set.indicator_of_mem
    (show collatzT^[j] n ∈ allSet from h2 j (Finset.mem_range.mp hj)) _]
  simp; ring

/-! ## The matched segment (Section 4) -/

theorem sum_getD_toNat : ∀ L : List Bool,
    ∑ i ∈ Finset.range L.length, (L.getD i false).toNat = L5354.ones L := by
  intro L
  induction L with
  | nil => simp [L5354.ones]
  | cons c t ih =>
    rw [List.length_cons, Finset.sum_range_succ', L5354.ones]
    simp only [List.getD_cons_succ, List.getD_cons_zero, ih]
    cases c <;> simp <;> ring

theorem getD_append_left {L L' : List Bool} {i : ℕ} (h : i < L.length) :
    (L ++ L').getD i false = L.getD i false := by
  simp [List.getD_eq_getElem?_getD, List.getElem?_append_left h]

theorem getD_append_right {L L' : List Bool} {i : ℕ} :
    (L ++ L').getD (L.length + i) false = L'.getD i false := by
  simp [List.getD_eq_getElem?_getD, List.getElem?_append_right]

section Segment

variable (σ y : List Bool)

/-- The parity word `η` of the suffix residue `r = bval σ`. -/
def etaW : List Bool := parityWord (bval σ) σ.length

/-- The full parity word `η y η` of the source residue. -/
def parW : List Bool := etaW σ ++ y ++ etaW σ

/-- The source residue `R`, below `2^(m+s)`, with parities `η y η`. -/
noncomputable def resR : ℕ := (L5354.rho (parW σ y).length (parW σ y)).val

theorem parW_length : (parW σ y).length = σ.length + y.length + σ.length := by
  simp [parW, etaW, parityWord_length]; ring

theorem resR_parity : ∀ i < (parW σ y).length,
    collatzT^[i] (resR σ y) % 2 = ((parW σ y).getD i false).toNat :=
  rho_parity (parW σ y)

theorem resR_lt : resR σ y < 2 ^ (σ.length + y.length + σ.length) := by
  rw [← parW_length]; exact ZMod.val_lt _

theorem etaW_spec : ∀ i < σ.length, collatzT^[i] (bval σ) % 2 = ((etaW σ).getD i false).toNat := by
  intro i hi
  have := parityWord_spec (bval σ) σ.length i (by rw [parityWord_length]; exact hi)
  exact this

theorem resR_mod : resR σ y % 2 ^ σ.length = bval σ := by
  have h := modEq_of_parity σ.length (resR σ y) (bval σ) fun i hi => by
    rw [resR_parity σ y i (by rw [parW_length]; omega), etaW_spec σ i hi, parW,
      List.append_assoc, getD_append_left (by simp [etaW, parityWord_length]; exact hi)]
  unfold Nat.ModEq at h
  rw [h, Nat.mod_eq_of_lt (bval_lt σ)]

/-- The odd count of the first `m = s + |y|` steps of `R` is `ones (η y)`. -/
theorem oddSteps_resR : oddSteps (resR σ y) (σ.length + y.length) = L5354.ones (etaW σ ++ y) := by
  unfold oddSteps
  have hlen : (etaW σ ++ y).length = σ.length + y.length := by simp [etaW, parityWord_length]
  rw [← sum_getD_toNat, hlen]
  refine Finset.sum_congr rfl fun i hi => ?_
  have hi' := Finset.mem_range.mp hi
  unfold parityVec
  rw [resR_parity σ y i (by rw [parW_length]; omega), parW, getD_append_left (by rw [hlen]; exact hi')]

/-- The source `n = Q 2^(m+s) + R` has binary tail `τ v u σ`. -/
theorem binTail_source (pre : List Bool) :
    binTail (numOf pre * 2 ^ (σ.length + y.length + σ.length) + resR σ y) =
      pre ++ toBits (σ.length + y.length) (resR σ y / 2 ^ σ.length) ++ σ := by
  have hR : resR σ y < 2 ^ (σ.length + y.length + σ.length) := resR_lt σ y
  have hb : bval (toBits (σ.length + y.length) (resR σ y / 2 ^ σ.length) ++ σ) = resR σ y := by
    rw [bval_append, bval_toBits, Nat.mod_eq_of_lt, ← resR_mod σ y]
    · exact Nat.div_add_mod' _ _
    · rw [Nat.div_lt_iff_lt_mul (by positivity), ← pow_add]; exact hR
  have : numOf pre * 2 ^ (σ.length + y.length + σ.length) + resR σ y =
      numOf (pre ++ (toBits (σ.length + y.length) (resR σ y / 2 ^ σ.length) ++ σ)) := by
    rw [numOf_append, hb]; simp [toBits_length]
  rw [this, binTail_numOf, List.append_assoc]

/-- The endpoint residue: `T^m(R) = C 2^s + r` with `C < 2 · 3^o`. -/
theorem iterate_resR :
    collatzT^[σ.length + y.length] (resR σ y) % 2 ^ σ.length = bval σ ∧
      collatzT^[σ.length + y.length] (resR σ y) <
        2 ^ σ.length * (2 * 3 ^ L5354.ones (etaW σ ++ y)) := by
  set m := σ.length + y.length
  constructor
  · have h := modEq_of_parity σ.length (collatzT^[m] (resR σ y)) (bval σ) fun i hi => by
      rw [← Function.iterate_add_apply, show i + m = (etaW σ ++ y).length + i by
        simp [etaW, parityWord_length, m]; ring]
      rw [resR_parity σ y _ (by rw [parW_length]; simp [etaW, parityWord_length]; omega), parW,
        getD_append_right, etaW_spec σ i hi]
    unfold Nat.ModEq at h
    rw [h, Nat.mod_eq_of_lt (bval_lt σ)]
  · have hb := iterate_offset_bound (resR σ y) m
    rw [oddSteps_resR] at hb
    have hR := resR_lt σ y
    set o := L5354.ones (etaW σ ++ y)
    have hM : 2 ^ (σ.length + y.length + σ.length) = 2 ^ m * 2 ^ σ.length := by
      rw [← pow_add]
    have h3 : 0 < 3 ^ o := by positivity
    have hm : 0 < 2 ^ m := by positivity
    -- `2^m T^m R < 3^o (2^m 2^s + 2^m) ≤ 2^m (2^s 2 3^o)`
    have h1 : 2 ^ m * collatzT^[m] (resR σ y) < 3 ^ o * (2 ^ m * 2 ^ σ.length + 2 ^ m) := by
      have : 3 ^ o * (resR σ y + 2 ^ m) < 3 ^ o * (2 ^ m * 2 ^ σ.length + 2 ^ m) :=
        Nat.mul_lt_mul_of_pos_left (by omega) h3
      omega
    have h2 : 3 ^ o * (2 ^ m * 2 ^ σ.length + 2 ^ m) ≤ 2 ^ m * (2 ^ σ.length * (2 * 3 ^ o)) := by
      have h4 : 2 ^ σ.length + 1 ≤ 2 * 2 ^ σ.length := by
        have : 1 ≤ 2 ^ σ.length := Nat.one_le_two_pow
        omega
      calc 3 ^ o * (2 ^ m * 2 ^ σ.length + 2 ^ m) = 2 ^ m * 3 ^ o * (2 ^ σ.length + 1) := by ring
        _ ≤ 2 ^ m * 3 ^ o * (2 * 2 ^ σ.length) := Nat.mul_le_mul_left _ h4
        _ = 2 ^ m * (2 ^ σ.length * (2 * 3 ^ o)) := by ring
    exact Nat.lt_of_mul_lt_mul_left (lt_of_lt_of_le h1 h2)

end Segment

/-! ## Counting blocks of residues -/

/-- A fixed block of the binary word of a uniform residue is uniform. -/
theorem card_block (N c H : ℕ) (hcH : c + H ≤ N) (P : List Bool → Prop) [DecidablePred P] :
    (((Finset.range (2 ^ N)).filter fun x => P (toBits H (x / 2 ^ c))).card : ℝ) =
      2 ^ (N - H) * ((wordsLen H).filter P).card := by
  set t := N - (H + c)
  have e1 : ∀ x, toBits H (x / 2 ^ c) = window (toBits N x) t H := by
    intro x
    have := window_toBits t H c x
    rw [show t + (H + c) = N by omega] at this
    exact this.symm
  rw [Finset.card_filter, Nat.cast_sum]
  simp_rw [e1]
  have h1 := sum_range_toBits N (fun w => ((if P (window w t H) then 1 else 0 : ℕ) : ℝ))
  rw [← h1]
  have h2 : ∀ w ∈ wordsLen N, ((if P (window w t H) then 1 else 0 : ℕ) : ℝ) =
      ∑ p ∈ (wordsLen H).filter P, (if window w t H = p then (1 : ℝ) else 0) := by
    intro w hw
    have hwl := (mem_wordsLen _ _).mp hw
    have hmem : window w t H ∈ wordsLen H :=
      (mem_wordsLen _ _).mpr (window_length (by omega))
    by_cases hP : P (window w t H)
    · rw [Finset.sum_eq_single (window w t H)]
      · simp [hP]
      · intro p _ hp; simp [Ne.symm hp]
      · intro h; exact absurd (Finset.mem_filter.mpr ⟨hmem, hP⟩) h
    · rw [Finset.sum_eq_zero]
      · simp [hP]
      · intro p hp
        have := (Finset.mem_filter.mp hp).2
        rw [if_neg]; intro h; rw [h] at hP; exact hP this
  rw [Finset.sum_congr rfl h2, Finset.sum_comm]
  rw [Finset.sum_congr rfl fun p hp => sum_window_indicator N t H p
    ((mem_wordsLen _ _).mp (Finset.mem_filter.mp hp).1) (by omega)]
  rw [Finset.sum_const, nsmul_eq_mul]; ring

theorem toBits_div_mod (x b c H : ℕ) (hcH : c + H ≤ b) :
    toBits H (x % 2 ^ b / 2 ^ c) = toBits H (x / 2 ^ c) := by
  rw [← toBits_mod H (x % 2 ^ b / 2 ^ c), ← toBits_mod H (x / 2 ^ c)]
  congr 1
  rw [show 2 ^ b = 2 ^ c * 2 ^ (b - c) by rw [← pow_add]; congr 1; omega,
    Nat.mod_mul_right_div_self, Nat.mod_mod_of_dvd]
  exact pow_dvd_pow 2 (by omega)

/-- A fixed block of the low bits of the top part of an affine image of a
uniform residue is nearly uniform. -/
theorem card_high_block (A Q F b c H : ℕ) (hQ : 0 < Q) (hcH : c + H ≤ b) (P : List Bool → Prop)
    [DecidablePred P] :
    (((Finset.range (2 ^ F)).filter fun v => P (toBits H ((A + Q * v) / 2 ^ F / 2 ^ c))).card : ℝ) ≤
      2 ^ F / 2 ^ H * ((wordsLen H).filter P).card +
        (2 * 2 ^ F * Q / 2 ^ F + 2 * (2 ^ b + 2) * ((2 ^ F : ℕ) / (Q : ℝ) + 1)) := by
  set V := 2 ^ F
  set g : ℕ → ℕ := fun v => (A + Q * v) / 2 ^ F % 2 ^ b
  set P' : ℕ → Prop := fun j => P (toBits H (j / 2 ^ c))
  have e1 : ∀ v, P (toBits H ((A + Q * v) / 2 ^ F / 2 ^ c)) ↔ P' (g v) := by
    intro v; simp only [P', g]; rw [toBits_div_mod _ b c H hcH]
  have hsplit : (((Finset.range V).filter fun v => P (toBits H ((A + Q * v) / 2 ^ F / 2 ^ c))).card : ℝ) =
      ∑ j ∈ (Finset.range (2 ^ b)).filter P',
        (((Finset.range V).filter fun v => g v = j).card : ℝ) := by
    rw [Finset.filter_congr fun v _ => e1 v]
    have hmaps : ∀ v ∈ (Finset.range V).filter fun v => P' (g v),
        g v ∈ (Finset.range (2 ^ b)).filter P' := by
      intro v hv
      exact Finset.mem_filter.mpr ⟨Finset.mem_range.mpr (Nat.mod_lt _ (by positivity)),
        (Finset.mem_filter.mp hv).2⟩
    rw [Finset.card_eq_sum_card_fiberwise hmaps, Nat.cast_sum]
    refine Finset.sum_congr rfl fun j hj => ?_
    congr 2
    ext v
    simp only [Finset.mem_filter]
    constructor
    · rintro ⟨⟨h1, _⟩, h3⟩; exact ⟨h1, h3⟩
    · rintro ⟨h1, h3⟩; exact ⟨⟨h1, h3 ▸ (Finset.mem_filter.mp hj).2⟩, h3⟩
  have htv := top_window_tv A Q (2 ^ F) V (2 ^ b) hQ (by positivity) (by positivity)
  have hcard := card_block b c H hcH P
  have hcb : ((((Finset.range (2 ^ b)).filter P').card : ℕ) : ℝ) =
      2 ^ (b - H) * ((wordsLen H).filter P).card := hcard
  rw [hsplit]
  calc ∑ j ∈ (Finset.range (2 ^ b)).filter P', (((Finset.range V).filter fun v => g v = j).card : ℝ)
      ≤ ∑ j ∈ (Finset.range (2 ^ b)).filter P',
          ((V : ℝ) / (2 ^ b : ℕ) + |(((Finset.range V).filter fun v => g v = j).card : ℝ) -
            (V : ℝ) / (2 ^ b : ℕ)|) :=
        Finset.sum_le_sum fun j _ => by
          have := le_abs_self ((((Finset.range V).filter fun v => g v = j).card : ℝ) -
            (V : ℝ) / (2 ^ b : ℕ))
          linarith
    _ = ((((Finset.range (2 ^ b)).filter P').card : ℕ) : ℝ) * ((V : ℝ) / (2 ^ b : ℕ)) +
          ∑ j ∈ (Finset.range (2 ^ b)).filter P',
            |(((Finset.range V).filter fun v => g v = j).card : ℝ) - (V : ℝ) / (2 ^ b : ℕ)| := by
        rw [Finset.sum_add_distrib, Finset.sum_const, nsmul_eq_mul]
    _ ≤ ((((Finset.range (2 ^ b)).filter P').card : ℕ) : ℝ) * ((V : ℝ) / (2 ^ b : ℕ)) +
          ∑ j ∈ Finset.range (2 ^ b),
            |(((Finset.range V).filter fun v => g v = j).card : ℝ) - (V : ℝ) / (2 ^ b : ℕ)| := by
        exact add_le_add le_rfl (Finset.sum_le_sum_of_subset_of_nonneg
          (Finset.filter_subset P' (Finset.range (2 ^ b)))
          fun j _ _ => abs_nonneg ((((Finset.range V).filter fun v => g v = j).card : ℝ) -
            (V : ℝ) / (2 ^ b : ℕ)))
    _ ≤ 2 ^ F / 2 ^ H * ((wordsLen H).filter P).card +
        (2 * 2 ^ F * Q / 2 ^ F + 2 * (2 ^ b + 2) * ((2 ^ F : ℕ) / (Q : ℝ) + 1)) := by
        rw [hcb]
        have hV : (V : ℝ) = 2 ^ F := by simp [V]
        have e2 : (2 : ℝ) ^ (b - H) * ((wordsLen H).filter P).card * ((V : ℝ) / (2 ^ b : ℕ)) =
            2 ^ F / 2 ^ H * ((wordsLen H).filter P).card := by
          rw [hV]; push_cast
          rw [show (2 : ℝ) ^ b = 2 ^ (b - H) * 2 ^ H by rw [← pow_add]; congr 1; omega]
          field_simp
        rw [e2]
        have : ∑ j ∈ Finset.range (2 ^ b),
            |(((Finset.range V).filter fun v => g v = j).card : ℝ) - (V : ℝ) / (2 ^ b : ℕ)| ≤
            2 * V * Q / (2 ^ F : ℕ) + 2 * ((2 ^ b : ℕ) + 2) * (((2 ^ F : ℕ) : ℝ) / Q + 1) := htv
        push_cast at this ⊢
        rw [hV] at this ⊢
        linarith

/-! ## Blocks of a binary word and the piece bounds -/

/-- The `k` consecutive length-`H` blocks of the `k H`-digit word of `X`,
most significant first. -/
def blocksOf (H : ℕ) : ℕ → ℕ → List (List Bool)
  | 0, _ => []
  | k + 1, X => toBits H (X / 2 ^ (k * H)) :: blocksOf H k X

theorem blocksOf_flatten (H : ℕ) : ∀ k X, (blocksOf H k X).flatten = toBits (k * H) X := by
  intro k
  induction k with
  | zero => intro X; simp [blocksOf, toBits]
  | succ k ih =>
    intro X
    rw [blocksOf, List.flatten_cons, ih, show (k + 1) * H = H + k * H by ring, toBits_add]

theorem blocksOf_length (H : ℕ) : ∀ k X, (blocksOf H k X).length = k := by
  intro k; induction k with
  | zero => intro X; rfl
  | succ k ih => intro X; simp [blocksOf, ih]

theorem mem_blocksOf_length {H k X : ℕ} {P : List Bool} (h : P ∈ blocksOf H k X) : P.length = H := by
  induction k with
  | zero => simp [blocksOf] at h
  | succ k ih =>
    rcases List.mem_cons.mp h with rfl | h
    · exact toBits_length _ _
    · exact ih h

theorem sum_blocksOf (H : ℕ) (f : List Bool → ℝ) : ∀ k X,
    ((blocksOf H k X).map f).sum = ∑ i ∈ Finset.range k, f (toBits H (X / 2 ^ (i * H))) := by
  intro k; induction k with
  | zero => intro X; simp [blocksOf]
  | succ k ih => intro X; rw [blocksOf, List.map_cons, List.sum_cons, ih, Finset.sum_range_succ]; ring

section PieceBounds

variable {d : ℕ} (A0 A1 : Fin d → Fin d → WithTop ℝ) (e : List Bool)

/-- A piece credit is at least the rate credit, less the full cost on a
bad piece. -/
theorem pieceBound_ge (H : ℕ) (η μ ε K : ℝ) (hK : 0 ≤ K) (hε : 0 ≤ ε) (P : List Bool) (good : Prop)
    (hgood : good → FairU H η P ∧ e <:+: P) :
    (μ - ε) * P.length - K - (entBound A0 A1 + |μ| + ε) * P.length * (by classical exact if good then 0 else 1) ≤
      pieceBound A0 A1 e H η μ ε K P := by
  classical
  have hB := entBound_nonneg A0 A1
  have hl : (0 : ℝ) ≤ P.length := Nat.cast_nonneg _
  unfold pieceBound
  by_cases hg : good
  · rw [if_pos (hgood hg)]; simp [hg]
  · simp only [hg, if_false, mul_one]
    have h1 : μ * P.length ≤ |μ| * P.length := mul_le_mul_of_nonneg_right (le_abs_self μ) hl
    have h2 := mul_nonneg hε hl
    have h3 := mul_nonneg (abs_nonneg μ) hl
    have h4 := mul_nonneg hB hl
    split_ifs
    · nlinarith
    · nlinarith

/-- A piece debit is at most the rate debit, plus the full cost on a bad
piece. -/
theorem pieceUB_le (H : ℕ) (η r ε K : ℝ) (hK : 0 ≤ K) (hε : 0 ≤ ε) (P : List Bool) (good : Prop)
    (hgood : good → FairU H η P) :
    pieceUB A0 A1 H η r ε K P ≤
      (r + ε) * P.length + K + (entBound A0 A1 + |r| + ε) * P.length *
        (by classical exact if good then 0 else 1) := by
  classical
  have hB := entBound_nonneg A0 A1
  have hl : (0 : ℝ) ≤ P.length := Nat.cast_nonneg _
  unfold pieceUB
  by_cases hg : good
  · rw [if_pos (hgood hg)]; simp [hg]
  · simp only [hg, if_false, mul_one]
    have h1 : 0 ≤ r * P.length + |r| * P.length := by
      rw [← add_mul]; exact mul_nonneg (by linarith [neg_abs_le r]) hl
    have h2 := mul_nonneg hε hl
    have h3 := mul_nonneg hB hl
    have h4 := mul_nonneg (abs_nonneg r) hl
    split_ifs
    · nlinarith
    · nlinarith

end PieceBounds

/-! ## Expected odd counts -/

theorem Ex_ones (p : ℝ) : ∀ K : ℕ, L5354.Ex (L5354.bern p) K (fun l => (L5354.ones l : ℝ)) = p * K := by
  intro K
  induction K with
  | zero => simp [L5354.Ex_zero, L5354.ones]
  | succ K ih =>
    rw [L5354.Ex_succ, Fintype.sum_bool]
    simp only [L5354.ones, Nat.cast_add]
    rw [L5354.Ex_add, L5354.Ex_add, L5354.Ex_const (bern_sum p), L5354.Ex_const (bern_sum p), ih]
    simp [L5354.bern]; ring

/-! ## Blocks of the source residue have nearly uniform laws -/

theorem take_parW (σ y : List Bool) {j : ℕ} (h1 : σ.length ≤ j) (h2 : j ≤ σ.length + y.length) :
    (parW σ y).take j = etaW σ ++ y.take (j - σ.length) := by
  have hη : (etaW σ).length = σ.length := by simp [etaW, parityWord_length]
  rw [parW, List.append_assoc, List.take_append, hη, List.take_of_length_le (by omega),
    List.take_append_of_le_length (by omega)]

/-- A block of the top bits of `R` below position `j ≤ m` is the top block of
the residue of the first `j` parities. -/
theorem ublock_eq (σ y : List Bool) (H i : ℕ) (hj : σ.length + (i + 1) * H ≤ σ.length + y.length) :
    toBits H (resR σ y / 2 ^ σ.length / 2 ^ (i * H)) =
      toBits H ((L5354.rho (σ.length + (i + 1) * H)
        (etaW σ ++ y.take ((i + 1) * H))).val / 2 ^ (σ.length + (i + 1) * H - H)) := by
  have hiH : (i + 1) * H = i * H + H := by ring
  set j := σ.length + (i + 1) * H
  have hc : σ.length + i * H = j - H := by simp only [j]; omega
  rw [Nat.div_div_eq_div_mul, ← pow_add, hc,
    ← toBits_div_mod (resR σ y) j (j - H) H (by omega)]
  congr 2
  have hlen : ((parW σ y).take j).length = j := by
    rw [List.length_take, parW_length]; omega
  have hpar : ∀ i' < ((parW σ y).take j).length,
      collatzT^[i'] (resR σ y) % 2 = (((parW σ y).take j).getD i' false).toNat := by
    intro i' hi'
    rw [hlen] at hi'
    rw [resR_parity σ y i' (by rw [parW_length]; omega)]
    simp [List.getD_eq_getElem?_getD, hi']
  rw [mod_eq_rho' _ _ j hlen hpar, take_parW σ y (by omega) (by omega),
    show j - σ.length = (i + 1) * H by simp only [j]; omega]

/-! ## Sums of piece bounds -/

/-- The bad length of a list of pieces: the total length of the pieces
that are not good. -/
noncomputable def badLen (good : List Bool → Prop) (Ps : List (List Bool)) : ℝ := by
  classical exact (Ps.map fun P => (P.length : ℝ) * (if good P then 0 else 1)).sum

theorem badLen_append (good : List Bool → Prop) (Ps Qs : List (List Bool)) :
    badLen good (Ps ++ Qs) = badLen good Ps + badLen good Qs := by
  simp [badLen]

theorem badLen_nonneg (good : List Bool → Prop) (Ps : List (List Bool)) : 0 ≤ badLen good Ps := by
  classical
  unfold badLen
  exact List.sum_nonneg fun x hx => by
    obtain ⟨P, -, rfl⟩ := List.mem_map.mp hx
    split_ifs <;> simp

theorem badLen_single_le (good : List Bool → Prop) (P : List Bool) :
    badLen good [P] ≤ P.length := by
  classical
  simp only [badLen, List.map_cons, List.map_nil, List.sum_cons, List.sum_nil, add_zero]
  split_ifs <;> simp

open Classical in
theorem badLen_blocksOf (good : List Bool → Prop) (H k X : ℕ) :
    badLen good (blocksOf H k X) =
      H * ∑ i ∈ Finset.range k, (if good (toBits H (X / 2 ^ (i * H))) then (0 : ℝ) else 1) := by
  unfold badLen
  rw [sum_blocksOf, Finset.mul_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [toBits_length]

section PieceSums

variable {d : ℕ} (A0 A1 : Fin d → Fin d → WithTop ℝ) (e : List Bool)

theorem sum_pieceBound_ge (H : ℕ) (η μ ε K : ℝ) (hK : 0 ≤ K) (hε : 0 ≤ ε)
    (good : List Bool → Prop) (hgood : ∀ P, good P → FairU H η P ∧ e <:+: P) (Ps : List (List Bool)) :
    (μ - ε) * Ps.flatten.length - K * Ps.length - (entBound A0 A1 + |μ| + ε) * badLen good Ps ≤
      (Ps.map (pieceBound A0 A1 e H η μ ε K)).sum := by
  classical
  induction Ps with
  | nil => simp [badLen]
  | cons P Ps ih =>
    have h1 := pieceBound_ge A0 A1 e H η μ ε K hK hε P (good P) (hgood P)
    have hb : badLen good (P :: Ps) = (P.length : ℝ) * (if good P then 0 else 1) + badLen good Ps := by
      simp [badLen]
    rw [List.map_cons, List.sum_cons, hb, List.flatten_cons, List.length_append, List.length_cons]
    push_cast
    have : (entBound A0 A1 + |μ| + ε) * P.length * (if good P then (0 : ℝ) else 1) =
        (entBound A0 A1 + |μ| + ε) * ((P.length : ℝ) * (if good P then 0 else 1)) := by ring
    linarith

theorem sum_pieceUB_le (H : ℕ) (η r ε K : ℝ) (hK : 0 ≤ K) (hε : 0 ≤ ε)
    (good : List Bool → Prop) (hgood : ∀ P, good P → FairU H η P) (Ys : List (List Bool)) :
    (Ys.map (pieceUB A0 A1 H η r ε K)).sum ≤
      (r + ε) * Ys.flatten.length + K * Ys.length + (entBound A0 A1 + |r| + ε) * badLen good Ys := by
  classical
  induction Ys with
  | nil => simp [badLen]
  | cons P Ps ih =>
    have h1 := pieceUB_le A0 A1 H η r ε K hK hε P (good P) (hgood P)
    have hb : badLen good (P :: Ps) = (P.length : ℝ) * (if good P then 0 else 1) + badLen good Ps := by
      simp [badLen]
    rw [List.map_cons, List.sum_cons, hb, List.flatten_cons, List.length_append, List.length_cons]
    push_cast
    have : (entBound A0 A1 + |r| + ε) * P.length * (if good P then (0 : ℝ) else 1) =
        (entBound A0 A1 + |r| + ε) * ((P.length : ℝ) * (if good P then 0 else 1)) := by ring
    linarith

end PieceSums

/-! ## The source and endpoint bounds in block form -/

theorem fairU_mono' {H H' : ℕ} {η η' : ℝ} {x : List Bool} (hx : FairU H' η' x) (hH : H ≤ H')
    (hη : η' ≤ η) : FairU H η x := by
  intro H'' h1 h2 p hp
  refine le_trans (hx H'' h1 (le_trans h2 hH) p hp) ?_
  exact mul_le_mul_of_nonneg_right hη (Nat.cast_nonneg _)

theorem le_untopD_of_le {x : WithTop ℝ} {r : ℝ} (hx : x ≠ ⊤) (h : (r : WithTop ℝ) ≤ x) :
    r ≤ x.untopD 0 := by
  obtain ⟨t, rfl⟩ := WithTop.ne_top_iff_exists.mp hx
  simpa using h

theorem untopD_le_of_le {x : WithTop ℝ} {r : ℝ} (hx : x ≠ ⊤) (h : x ≤ (r : WithTop ℝ)) :
    x.untopD 0 ≤ r := by
  obtain ⟨t, rfl⟩ := WithTop.ne_top_iff_exists.mp hx
  simpa using h

section Bounds

variable {d : ℕ} (A0 A1 : Fin d → Fin d → WithTop ℝ) (α β : Fin d → WithTop ℝ) (e : List Bool)
  (hidem : supp A0 A1 (e ++ e) = supp A0 A1 e)
  (hmin : ∀ x : List Bool, ∃ a b : List Bool,
    supp A0 A1 (a ++ (e ++ x ++ e) ++ b) = supp A0 A1 e)

open Classical in
/-- The source lower bound in block form. -/
theorem source_bound (ε : ℝ) (hε : 0 < ε) (H1 : ℕ) (η1 K1 : ℝ) (hK1 : 0 ≤ K1)
    (hWL : ∀ (pre : List Bool) (Ps : List (List Bool)) (maxlen : ℕ), (∀ P ∈ Ps, P.length ≤ maxlen) →
      (((Ps.map (pieceBound A0 A1 e H1 η1
          (muX A0 A1 β e [] hidem hmin (sup A0 A1 α (pre ++ Ps.flatten))) ε K1)).sum -
        d * (entBound A0 A1 * maxlen) - K1 * (Ps.length + 1) : ℝ) : WithTop ℝ) ≤
        wordValue A0 A1 α β (pre ++ Ps.flatten ++ e ++ e ++ []))
    (good : List Bool → Prop) (hgood : ∀ P, good P → FairU H1 η1 P ∧ e <:+: P)
    (τ0 a : List Bool) (H kF ku x U : ℕ) (μ : ℝ) (hμ0 : 0 ≤ μ)
    (hμ : muX A0 A1 β e [] hidem hmin (sup A0 A1 α (τ0 ++ (toBits (kF * H) x ++ toBits (ku * H) U ++ a))) = μ)
    (hfin : wordValue A0 A1 α β (τ0 ++ toBits (kF * H) x ++ toBits (ku * H) U ++ a ++ e ++ e) ≠ ⊤) :
    (μ - ε) * ((kF * H + ku * H : ℕ) + a.length) - K1 * (2 * (kF + ku + 1) + 1) -
        (entBound A0 A1 + μ + ε) *
          (H * ∑ i ∈ Finset.range kF, (if good (toBits H (x / 2 ^ (i * H))) then (0 : ℝ) else 1) +
            H * ∑ i ∈ Finset.range ku, (if good (toBits H (U / 2 ^ (i * H))) then (0 : ℝ) else 1) +
              a.length) - d * (entBound A0 A1 * (H + a.length)) ≤
      (wordValue A0 A1 α β (τ0 ++ toBits (kF * H) x ++ toBits (ku * H) U ++ a ++ e ++ e)).untopD 0 := by
  set Ps := blocksOf H kF x ++ blocksOf H ku U ++ [a]
  have hflat : Ps.flatten = toBits (kF * H) x ++ toBits (ku * H) U ++ a := by
    simp [Ps, blocksOf_flatten]
  have hlen : ∀ P ∈ Ps, P.length ≤ H + a.length := by
    intro P hP
    simp only [Ps, List.mem_append, List.mem_singleton] at hP
    rcases hP with (hP | hP) | rfl
    · rw [mem_blocksOf_length hP]; omega
    · rw [mem_blocksOf_length hP]; omega
    · omega
  have h1 := hWL τ0 Ps (H + a.length) hlen
  rw [hflat, hμ] at h1
  have hw : τ0 ++ (toBits (kF * H) x ++ toBits (ku * H) U ++ a) ++ e ++ e ++ [] =
      τ0 ++ toBits (kF * H) x ++ toBits (ku * H) U ++ a ++ e ++ e := by simp
  rw [hw] at h1
  have h2 := le_untopD_of_le hfin h1
  have h3 := sum_pieceBound_ge A0 A1 e H1 η1 μ ε K1 hK1 hε.le good hgood Ps
  have hPl : Ps.length = kF + ku + 1 := by simp [Ps, blocksOf_length]; ring
  have hbad : badLen good Ps ≤ H * ∑ i ∈ Finset.range kF,
        (if good (toBits H (x / 2 ^ (i * H))) then (0 : ℝ) else 1) +
      H * ∑ i ∈ Finset.range ku, (if good (toBits H (U / 2 ^ (i * H))) then (0 : ℝ) else 1) +
        a.length := by
    simp only [Ps, badLen_append, badLen_blocksOf]
    have := badLen_single_le good a
    linarith
  rw [hflat, hPl, abs_of_nonneg hμ0] at h3
  rw [hPl] at h2
  have hfl : ((toBits (kF * H) x ++ toBits (ku * H) U ++ a).length : ℝ) =
      ((kF * H + ku * H : ℕ) : ℝ) + a.length := by
    simp [toBits_length]; ring
  rw [hfl] at h3
  have hc : 0 ≤ entBound A0 A1 + μ + ε := by linarith [entBound_nonneg A0 A1]
  have h4 := mul_le_mul_of_nonneg_left hbad hc
  push_cast at h2 h3 h4 ⊢
  nlinarith

include hidem in
theorem compRate_nonneg (hnn : ∀ c i j, 0 ≤ digitMat A0 A1 c i j) {q : Fin d} (hq : supp A0 A1 e q q) :
    0 ≤ compRate A0 A1 e hidem hmin q := by
  refine (compRate_spec A0 A1 e hidem hmin hq).1 0 0 fun i j _ _ x z hz => ?_
  have := ent_nonneg A0 A1 hnn x i j
  rw [hz] at this
  simpa using this

open Classical in
/-- The endpoint upper bound in block form: the top block of the long part
contains `e e`. -/
theorem endpoint_bound (ε : ℝ) (hε : 0 < ε) (H2 : ℕ) (η2 K2 : ℝ) (hK2 : 0 ≤ K2)
    (hWU : ∀ (pre : List Bool) (Ys : List (List Bool)) (q : Fin d),
      Occ A0 A1 e (sup A0 A1 α (pre ++ e ++ e ++ Ys.flatten)) q → Elig A0 A1 β e [] q →
      wordValue A0 A1 α β (pre ++ e ++ e ++ Ys.flatten ++ e ++ e ++ []) ≤
        ((K2 + entBound A0 A1 * pre.length +
          (Ys.map (pieceUB A0 A1 H2 η2 (compRate A0 A1 e hidem hmin q) ε K2)).sum : ℝ) : WithTop ℝ))
    (good : List Bool → Prop) (hgood : ∀ P, good P → FairU H2 η2 P)
    (hnn : ∀ c i j, 0 ≤ digitMat A0 A1 c i j) (hfinW : ∀ w, wordValue A0 A1 α β w ≠ ⊤)
    (pt a : List Bool) (H kb kF Zh Zl : ℕ) (μ : ℝ)
    (hle : muX A0 A1 β e [] hidem hmin
      (sup A0 A1 α (pt ++ toBits ((kb + 1) * H) Zh ++ toBits (kF * H) Zl ++ a)) ≤ μ)
    (hβ : e ++ e <:+: toBits H (Zh / 2 ^ (kb * H))) :
    (wordValue A0 A1 α β (pt ++ toBits ((kb + 1) * H) Zh ++ toBits (kF * H) Zl ++ a ++ e ++ e)).untopD 0 ≤
      K2 + entBound A0 A1 * (pt.length + H) + (μ + ε) * (((kb + 1) * H + kF * H : ℕ) + a.length) +
        K2 * (kb + kF + 2) + (entBound A0 A1 + μ + ε) * (H + a.length +
          (H * ∑ i ∈ Finset.range kb, (if good (toBits H (Zh / 2 ^ (i * H))) then (0 : ℝ) else 1) +
            H * ∑ i ∈ Finset.range kF, (if good (toBits H (Zl / 2 ^ (i * H))) then (0 : ℝ) else 1))) := by
  obtain ⟨p1, q1, hpq⟩ := hβ
  have hβlen : (toBits H (Zh / 2 ^ (kb * H))).length = H := toBits_length _ _
  have hq1 : q1.length ≤ H := by
    rw [← hβlen, ← hpq]; simp; omega
  have hp1 : p1.length ≤ H := by
    rw [← hβlen, ← hpq]; simp
  have hsplit : toBits ((kb + 1) * H) Zh = toBits H (Zh / 2 ^ (kb * H)) ++ toBits (kb * H) Zh := by
    rw [← blocksOf_flatten, blocksOf, List.flatten_cons, blocksOf_flatten]
  set Ys := [q1] ++ blocksOf H kb Zh ++ blocksOf H kF Zl ++ [a]
  set pre := pt ++ p1
  have hYs : Ys.flatten = q1 ++ toBits (kb * H) Zh ++ toBits (kF * H) Zl ++ a := by
    simp [Ys, blocksOf_flatten]
  have hword : pt ++ toBits ((kb + 1) * H) Zh ++ toBits (kF * H) Zl ++ a ++ e ++ e =
      pre ++ e ++ e ++ Ys.flatten ++ e ++ e ++ [] := by
    rw [hYs, hsplit, ← hpq]; simp [pre]
  have hsup : pre ++ e ++ e ++ Ys.flatten = pt ++ toBits ((kb + 1) * H) Zh ++ toBits (kF * H) Zl ++ a := by
    rw [hYs, hsplit, ← hpq]; simp [pre]
  have hne := eoSet_nonempty A0 A1 α β e [] hidem hfinW (pre ++ e ++ e ++ Ys.flatten)
  obtain ⟨q, hqmem, hqeq⟩ := Finset.exists_mem_eq_inf' hne (compRate A0 A1 e hidem hmin)
  obtain ⟨hocc, helig⟩ := (mem_eoSet A0 A1 β e []).mp hqmem
  have hrq : compRate A0 A1 e hidem hmin q ≤ μ := by
    rw [← hqeq]
    have : muX A0 A1 β e [] hidem hmin (sup A0 A1 α (pre ++ e ++ e ++ Ys.flatten)) =
        (eoSet A0 A1 β e [] (sup A0 A1 α (pre ++ e ++ e ++ Ys.flatten))).inf' hne
          (compRate A0 A1 e hidem hmin) := by unfold muX; rw [dif_pos hne]
    rw [← this, hsup]; exact hle
  have hr0 := compRate_nonneg A0 A1 e hidem hmin hnn hocc.1
  set r := compRate A0 A1 e hidem hmin q
  have h1 := hWU pre Ys q hocc helig
  rw [← hword] at h1
  have h2 := untopD_le_of_le (hfinW _) h1
  have h3 := sum_pieceUB_le A0 A1 H2 η2 r ε K2 hK2 hε.le good hgood Ys
  have hYl : Ys.length = kb + kF + 2 := by simp [Ys, blocksOf_length]; ring
  have hfl : (Ys.flatten.length : ℝ) ≤ ((kb + 1) * H + kF * H : ℕ) + a.length := by
    rw [hYs]; simp [toBits_length]
    have : (q1.length : ℝ) ≤ H := by exact_mod_cast hq1
    push_cast; nlinarith
  have hbad : badLen good Ys ≤ H + a.length +
      (H * ∑ i ∈ Finset.range kb, (if good (toBits H (Zh / 2 ^ (i * H))) then (0 : ℝ) else 1) +
        H * ∑ i ∈ Finset.range kF, (if good (toBits H (Zl / 2 ^ (i * H))) then (0 : ℝ) else 1)) := by
    simp only [Ys, badLen_append, badLen_blocksOf]
    have h4 := badLen_single_le good a
    have h5 := badLen_single_le good q1
    have : (q1.length : ℝ) ≤ H := by exact_mod_cast hq1
    linarith
  rw [hYl, abs_of_nonneg hr0] at h3
  have hpre : (pre.length : ℝ) ≤ pt.length + H := by
    simp only [pre, List.length_append]; push_cast
    have : (p1.length : ℝ) ≤ H := by exact_mod_cast hp1
    linarith
  have hB := entBound_nonneg A0 A1
  have hbn := badLen_nonneg good Ys
  have hfl0 : (0 : ℝ) ≤ Ys.flatten.length := Nat.cast_nonneg _
  have h6 : (r + ε) * Ys.flatten.length ≤ (μ + ε) * (((kb + 1) * H + kF * H : ℕ) + a.length) := by
    calc (r + ε) * Ys.flatten.length ≤ (μ + ε) * Ys.flatten.length := by
          apply mul_le_mul_of_nonneg_right _ hfl0; linarith
      _ ≤ _ := by apply mul_le_mul_of_nonneg_left hfl; linarith
  have h7 : (entBound A0 A1 + r + ε) * badLen good Ys ≤ (entBound A0 A1 + μ + ε) * (H + a.length +
      (H * ∑ i ∈ Finset.range kb, (if good (toBits H (Zh / 2 ^ (i * H))) then (0 : ℝ) else 1) +
        H * ∑ i ∈ Finset.range kF, (if good (toBits H (Zl / 2 ^ (i * H))) then (0 : ℝ) else 1))) := by
    calc (entBound A0 A1 + r + ε) * badLen good Ys ≤ (entBound A0 A1 + μ + ε) * badLen good Ys := by
          apply mul_le_mul_of_nonneg_right _ hbn; linarith
      _ ≤ _ := by apply mul_le_mul_of_nonneg_left hbad; linarith
  have h8 : entBound A0 A1 * pre.length ≤ entBound A0 A1 * (pt.length + H) :=
    mul_le_mul_of_nonneg_left hpre hB
  push_cast at h3 h6 h7 h8 ⊢
  linarith

end Bounds

/-! ## A good free residue exists (Section 3 counting) -/

theorem sum_ind_eq_card (s : Finset ℕ) (P : ℕ → Prop) [DecidablePred P] :
    ∑ x ∈ s, (if P x then (1 : ℝ) else 0) = ((s.filter P).card : ℝ) := by
  rw [Finset.card_filter]; push_cast; rfl

/-- Among the free residues `x < 2^F`, one is matched, has good top
blocks in both endpoint parts, and has at most `Mb` bad blocks. -/
theorem exists_good_x (good : List Bool → Prop) [DecidablePred good] (H F kF kb Q C A Dm : ℕ) (hQ : Q % 2 = 1)
    (hF : kF * H = F) (hkF : 1 ≤ kF) (θ tv : ℝ)
    (hθ : (((wordsLen H).filter fun w => ¬ good w).card : ℝ) = θ * 2 ^ H)
    (htv : 2 * 2 ^ F * Q / 2 ^ F + 2 * (2 ^ ((kb + 1) * H) + 2) * ((2 ^ F : ℕ) / (Q : ℝ) + 1) ≤ tv * 2 ^ F)
    (hsmall : 2 * θ + tv ≤ 1 / 2 ^ Dm / 4)
    (Mt : ℕ → Prop) [DecidablePred Mt] (hMt : (2 : ℝ) ^ F / 2 ^ Dm ≤ ((Finset.range (2 ^ F)).filter Mt).card) :
    ∃ x < 2 ^ F, Mt x ∧ good (toBits H ((A + Q * x) / 2 ^ F / 2 ^ (kb * H))) ∧
      good (toBits H ((Q * x + C) % 2 ^ F / 2 ^ ((kF - 1) * H))) ∧
      (∑ i ∈ Finset.range kF, (if good (toBits H (x / 2 ^ (i * H))) then (0 : ℝ) else 1)) +
        (∑ i ∈ Finset.range kb, (if good (toBits H ((A + Q * x) / 2 ^ F / 2 ^ (i * H))) then (0 : ℝ) else 1)) +
        (∑ i ∈ Finset.range kF, (if good (toBits H ((Q * x + C) % 2 ^ F / 2 ^ (i * H))) then (0 : ℝ) else 1)) ≤
        4 * 2 ^ Dm * (2 * kF * θ + kb * (θ + tv)) := by
  have hQ0 : 0 < Q := by omega
  have hHF : ∀ i < kF, (i + 1) * H ≤ F := fun i hi => by rw [← hF]; exact Nat.mul_le_mul_right _ hi
  have h2F : (0 : ℝ) < 2 ^ F := by positivity
  -- per-block counts
  have cv : ∀ i < kF, (((Finset.range (2 ^ F)).filter fun x => ¬ good (toBits H (x / 2 ^ (i * H)))).card : ℝ) = θ * 2 ^ F := by
    intro i hi
    have hiH : i * H + H ≤ F := by
      have := hHF i hi
      calc i * H + H = (i + 1) * H := by ring
        _ ≤ _ := this
    rw [card_block F (i * H) H hiH (fun w => ¬ good w), hθ]
    rw [show (2 : ℝ) ^ F = 2 ^ (F - H) * 2 ^ H by
      rw [← pow_add]; congr 1; have := hHF 0 (by omega); simp at this; omega]
    ring
  have cl : ∀ i < kF, (((Finset.range (2 ^ F)).filter fun x => ¬ good (toBits H ((Q * x + C) % 2 ^ F / 2 ^ (i * H)))).card : ℝ) =
      θ * 2 ^ F := by
    intro i hi
    have := affine_perm_card Q C F hQ (fun z => ¬ good (toBits H (z / 2 ^ (i * H))))
    rw [this]; exact cv i hi
  have ch : ∀ i < kb + 1, (((Finset.range (2 ^ F)).filter fun x => ¬ good (toBits H ((A + Q * x) / 2 ^ F / 2 ^ (i * H)))).card : ℝ) ≤
      (θ + tv) * 2 ^ F := by
    intro i hi
    have hiH : i * H + H ≤ (kb + 1) * H := by
      have := Nat.mul_le_mul_right H (show i + 1 ≤ kb + 1 from hi)
      calc i * H + H = (i + 1) * H := by ring
        _ ≤ _ := this
    have := card_high_block A Q F ((kb + 1) * H) (i * H) H hQ0 hiH (fun w => ¬ good w)
    have e1 : (2 : ℝ) ^ F / 2 ^ H * (((wordsLen H).filter fun w => ¬ good w).card : ℝ) = θ * 2 ^ F := by
      rw [hθ]; field_simp
    linarith
  -- the total expected bad count
  obtain ⟨nb, hnb⟩ : ∃ nb : ℕ → ℝ, ∀ x, nb x =
    (∑ i ∈ Finset.range kF, (if good (toBits H (x / 2 ^ (i * H))) then (0 : ℝ) else 1)) +
      (∑ i ∈ Finset.range kb, (if good (toBits H ((A + Q * x) / 2 ^ F / 2 ^ (i * H))) then (0 : ℝ) else 1)) +
      (∑ i ∈ Finset.range kF, (if good (toBits H ((Q * x + C) % 2 ^ F / 2 ^ (i * H))) then (0 : ℝ) else 1)) := ⟨_, fun x => rfl⟩
  have hnb0 : ∀ x, 0 ≤ nb x := fun x => by
    rw [hnb]
    refine add_nonneg (add_nonneg ?_ ?_) ?_ <;>
      exact Finset.sum_nonneg fun i _ => by split_ifs <;> norm_num
  have hite : ∀ (p : Prop) [Decidable p], (if p then (0 : ℝ) else 1) = if ¬ p then 1 else 0 := by
    intro p _; split_ifs <;> simp_all
  have htot : ∑ x ∈ Finset.range (2 ^ F), nb x ≤ 2 ^ F * (2 * kF * θ + kb * (θ + tv)) := by
    simp only [hnb, Finset.sum_add_distrib]
    rw [Finset.sum_comm, Finset.sum_comm (s := Finset.range (2 ^ F)) (t := Finset.range kb),
      Finset.sum_comm (s := Finset.range (2 ^ F)) (t := Finset.range kF)]
    simp_rw [hite, sum_ind_eq_card]
    have s1 : ∑ i ∈ Finset.range kF, (((Finset.range (2 ^ F)).filter fun x => ¬ good (toBits H (x / 2 ^ (i * H)))).card : ℝ) =
        kF * (θ * 2 ^ F) := by
      rw [Finset.sum_congr rfl fun i hi => cv i (Finset.mem_range.mp hi)]; simp
    have s3 : ∑ i ∈ Finset.range kF,
        (((Finset.range (2 ^ F)).filter fun x => ¬ good (toBits H ((Q * x + C) % 2 ^ F / 2 ^ (i * H)))).card : ℝ) =
        kF * (θ * 2 ^ F) := by
      rw [Finset.sum_congr rfl fun i hi => cl i (Finset.mem_range.mp hi)]; simp
    have s2 : ∑ i ∈ Finset.range kb,
        (((Finset.range (2 ^ F)).filter fun x => ¬ good (toBits H ((A + Q * x) / 2 ^ F / 2 ^ (i * H)))).card : ℝ) ≤
        kb * ((θ + tv) * 2 ^ F) := by
      calc _ ≤ ∑ i ∈ Finset.range kb, (θ + tv) * 2 ^ F :=
            Finset.sum_le_sum fun i hi => ch i (by have := Finset.mem_range.mp hi; omega)
        _ = _ := by simp
    rw [s1, s3]; nlinarith
  set Mb : ℝ := 4 * 2 ^ Dm * (2 * kF * θ + kb * (θ + tv))
  -- the bad sets
  set S1 := (Finset.range (2 ^ F)).filter fun x => ¬ good (toBits H ((A + Q * x) / 2 ^ F / 2 ^ (kb * H)))
  set S2 := (Finset.range (2 ^ F)).filter fun x => ¬ good (toBits H ((Q * x + C) % 2 ^ F / 2 ^ ((kF - 1) * H)))
  set S3 := (Finset.range (2 ^ F)).filter fun x => Mb < nb x
  have hS1 : (S1.card : ℝ) ≤ (θ + tv) * 2 ^ F := ch kb (by omega)
  have hS2 : (S2.card : ℝ) = θ * 2 ^ F := cl (kF - 1) (by omega)
  have hDm : (0 : ℝ) < 2 ^ Dm := by positivity
  have hS3 : (S3.card : ℝ) * Mb ≤ 2 ^ F * (2 * kF * θ + kb * (θ + tv)) := by
    calc (S3.card : ℝ) * Mb = ∑ x ∈ S3, Mb := by rw [Finset.sum_const, nsmul_eq_mul]
      _ ≤ ∑ x ∈ S3, nb x := Finset.sum_le_sum fun x hx => (Finset.mem_filter.mp hx).2.le
      _ ≤ ∑ x ∈ Finset.range (2 ^ F), nb x := Finset.sum_le_sum_of_subset_of_nonneg (Finset.filter_subset _ _)
          fun x _ _ => hnb0 x
      _ ≤ _ := htot
  have hS3' : (S3.card : ℝ) ≤ 2 ^ F / 2 ^ Dm / 4 := by
    rcases (show (0 : ℝ) ≤ 2 * kF * θ + kb * (θ + tv) by
        have : 0 ≤ θ := by
          have h0 : (0 : ℝ) ≤ (((wordsLen H).filter fun w => ¬ good w).card : ℝ) := Nat.cast_nonneg _
          rw [hθ] at h0; exact nonneg_of_mul_nonneg_left h0 (by positivity)
        have : 0 ≤ tv := by
          have h0 : (0 : ℝ) ≤ 2 * 2 ^ F * Q / 2 ^ F +
              2 * (2 ^ ((kb + 1) * H) + 2) * ((2 ^ F : ℕ) / (Q : ℝ) + 1) := by positivity
          exact nonneg_of_mul_nonneg_left (le_trans h0 htv) h2F
        positivity).eq_or_lt with h0 | h0
    · -- no bad blocks in expectation: S3 is empty
      have : S3 = ∅ := by
        refine Finset.filter_eq_empty_iff.mpr fun x hx => ?_
        have hle : nb x ≤ 0 := by
          have := Finset.single_le_sum (fun x _ => hnb0 x) hx
          rw [← h0] at htot; simp at htot; linarith
        simp only [Mb, ← h0, mul_zero]; linarith
      rw [this]; simp; positivity
    · have hMb : 0 < Mb := by positivity
      rw [← le_div_iff₀ hMb] at hS3
      refine le_trans hS3 (le_of_eq ?_)
      simp only [Mb]; field_simp
  -- the matched set is larger than the union of the bad sets
  have hcount : ((S1 ∪ S2 ∪ S3).card : ℝ) < (((Finset.range (2 ^ F)).filter Mt).card : ℝ) := by
    have hu : ((S1 ∪ S2 ∪ S3).card : ℝ) ≤ S1.card + S2.card + S3.card := by
      have := Finset.card_union_le (S1 ∪ S2) S3
      have := Finset.card_union_le S1 S2
      exact_mod_cast (by omega : (S1 ∪ S2 ∪ S3).card ≤ S1.card + S2.card + S3.card)
    have h1 : (θ + tv) * 2 ^ F + θ * 2 ^ F ≤ 2 ^ F / 2 ^ Dm / 4 := by
      have : (θ + tv) * 2 ^ F + θ * 2 ^ F = (2 * θ + tv) * 2 ^ F := by ring
      rw [this]
      calc (2 * θ + tv) * 2 ^ F ≤ 1 / 2 ^ Dm / 4 * 2 ^ F := mul_le_mul_of_nonneg_right hsmall h2F.le
        _ = _ := by ring
    have h2 : (0 : ℝ) < 2 ^ F / 2 ^ Dm := by positivity
    linarith
  obtain ⟨x, hx, hxn⟩ : ∃ x ∈ (Finset.range (2 ^ F)).filter Mt, x ∉ S1 ∪ S2 ∪ S3 := by
    by_contra h
    push_neg at h
    have := Finset.card_le_card (fun x hx => h x hx : (Finset.range (2 ^ F)).filter Mt ⊆ S1 ∪ S2 ∪ S3)
    have : (((Finset.range (2 ^ F)).filter Mt).card : ℝ) ≤ ((S1 ∪ S2 ∪ S3).card : ℝ) := by exact_mod_cast this
    linarith
  obtain ⟨hxR, hxM⟩ := Finset.mem_filter.mp hx
  simp only [Finset.mem_union, not_or, S1, S2, S3, Finset.mem_filter, not_and, not_not, not_lt] at hxn
  exact ⟨x, Finset.mem_range.mp hxR, hxM, hxn.1.1 hxR, hxn.1.2 hxR, by rw [← hnb]; exact hxn.2 hxR⟩

/-! ## The endpoint word of the matched segment -/

theorem pow_binTail_le {n : ℕ} (hn : 1 ≤ n) : 2 ^ (binTail n).length ≤ n ∧ n < 2 ^ ((binTail n).length + 1) := by
  have h := numOf_eq (binTail n)
  rw [numOf_binTail hn] at h
  have := bval_lt (binTail n)
  constructor
  · omega
  · rw [pow_succ]; omega

/-- The endpoint of the segment: `T^m(Q 2^M + R) = Z 2^s + r` with
`Z = 3^o Q + C`, and its binary tail splits at `F` and `b`. -/
theorem endpoint_word (σ y : List Bool) (Qt F x b : ℕ) (hQt : 1 ≤ Qt) (hx : x < 2 ^ F)
    (hb : 1 ≤ (3 ^ L5354.ones (etaW σ ++ y) * (Qt * 2 ^ F + x) +
      collatzT^[σ.length + y.length] (resR σ y) / 2 ^ σ.length) / 2 ^ F / 2 ^ b) :
    let o := L5354.ones (etaW σ ++ y)
    let Z := 3 ^ o * (Qt * 2 ^ F + x) + collatzT^[σ.length + y.length] (resR σ y) / 2 ^ σ.length
    binTail (collatzT^[σ.length + y.length]
        ((Qt * 2 ^ F + x) * 2 ^ (σ.length + y.length + σ.length) + resR σ y)) =
      binTail (Z / 2 ^ F / 2 ^ b) ++ toBits b (Z / 2 ^ F) ++ toBits F (Z % 2 ^ F) ++ σ := by
  intro o Z
  have hit := iterate_two_pow_mul_add (σ.length + y.length + σ.length) (Qt * 2 ^ F + x) (resR σ y)
    (σ.length + y.length) (by omega)
  rw [oddSteps_resR, show σ.length + y.length + σ.length - (σ.length + y.length) = σ.length by omega]
    at hit
  obtain ⟨hmod, -⟩ := iterate_resR σ y
  have hTm : collatzT^[σ.length + y.length]
      ((Qt * 2 ^ F + x) * 2 ^ (σ.length + y.length + σ.length) + resR σ y) =
      Z * 2 ^ σ.length + bval σ := by
    rw [mul_comm (Qt * 2 ^ F + x), hit, ← hmod]
    simp only [Z, o]
    generalize collatzT^[σ.length + y.length] (resR σ y) = T
    have := Nat.div_add_mod T (2 ^ σ.length)
    generalize L5354.ones (etaW σ ++ y) = o' at *
    nlinarith
  rw [hTm]
  have hZ1 : 1 ≤ Z / 2 ^ F / 2 ^ b := hb
  have hZF : 1 ≤ Z / 2 ^ F := by
    have : Z / 2 ^ F / 2 ^ b ≤ Z / 2 ^ F := Nat.div_le_self _ _
    omega
  have hZ : 1 ≤ Z := by
    have : Z / 2 ^ F ≤ Z := Nat.div_le_self _ _
    omega
  rw [binTail_shift_add hZ (bval_lt σ), toBits_bval]
  conv_lhs => rw [← Nat.div_add_mod Z (2 ^ F), mul_comm]
  rw [binTail_shift_add hZF (Nat.mod_lt _ (by positivity))]
  conv_lhs => rw [← Nat.div_add_mod (Z / 2 ^ F) (2 ^ b), mul_comm (2 ^ b)]
  rw [binTail_shift_add hZ1 (Nat.mod_lt _ (by positivity)), toBits_mod]

/-- The bad-block probability for a parity tail with a fixed prefix `pre0`. -/
theorem ex_ublock_bad' (p : ℝ) (hp0 : 0 ≤ p) (hp1 : p ≤ 1) (σ pre0 : List Bool) (K H i : ℕ)
    (hpre : pre0.length ≤ (i + 1) * H)
    (hj : σ.length + (i + 1) * H ≤ σ.length + (pre0.length + K)) (bad : List Bool → Prop)
    [DecidablePred bad] :
    L5354.Ex (L5354.bern p) K (fun y =>
        if bad (toBits H (resR σ (pre0 ++ y) / 2 ^ σ.length / 2 ^ (i * H))) then (1 : ℝ) else 0) ≤
      (((wordsLen H).filter bad).card : ℝ) / 2 ^ H +
        2 * L5354.blockTV p (etaW σ ++ pre0) H (σ.length + (i + 1) * H) := by
  have hη : (etaW σ ++ pre0).length = σ.length + pre0.length := by simp [etaW, parityWord_length]
  set n := (i + 1) * H - pre0.length
  have hjn : σ.length + (i + 1) * H = (etaW σ ++ pre0).length + n := by rw [hη]; omega
  set f : List Bool → ℝ := fun x => if bad x then -1 else 0
  have hcongr : L5354.Ex (L5354.bern p) K (fun y =>
        if bad (toBits H (resR σ (pre0 ++ y) / 2 ^ σ.length / 2 ^ (i * H))) then (1 : ℝ) else 0) =
      -L5354.Ex (L5354.bern p) K (fun y => f (toBits H ((L5354.rho ((etaW σ ++ pre0).length + n)
        ((etaW σ ++ pre0) ++ y.take n)).val / 2 ^ ((etaW σ ++ pre0).length + n - H)))) := by
    rw [← neg_one_mul, ← L5354.Ex_const_mul]
    refine L5354.Ex_congr _ _ _ _ fun y hy => ?_
    rw [ublock_eq σ (pre0 ++ y) H i (by simp; omega), ← hjn]
    have ht : (pre0 ++ y).take ((i + 1) * H) = pre0 ++ y.take n := by
      rw [List.take_append, List.take_of_length_le hpre]
    rw [ht, List.append_assoc]
    simp only [f]; split_ifs <;> simp
  rw [hcongr]
  rw [Ex_take p n K (by omega) (fun t => f (toBits H ((L5354.rho
    ((etaW σ ++ pre0).length + n) ((etaW σ ++ pre0) ++ t)).val /
      2 ^ ((etaW σ ++ pre0).length + n - H))))]
  have hH : H ≤ (i + 1) * H := Nat.le_mul_of_pos_left H (by omega)
  have hb := ex_block_ge p hp0 hp1 (etaW σ ++ pre0) H n (by omega) f 1
    (fun x _ => by simp only [f]; split_ifs <;> simp)
  have hw : wavg f H = -((((wordsLen H).filter bad).card : ℝ) / 2 ^ H) := by
    unfold wavg
    simp only [f]
    rw [Finset.sum_ite, Finset.sum_const_zero, add_zero, Finset.sum_const, nsmul_eq_mul]
    ring
  rw [hw] at hb
  rw [hjn]
  linarith

theorem card_range_toBits (F : ℕ) (P : List Bool → Prop) [DecidablePred P] :
    ((Finset.range (2 ^ F)).filter fun x => P (toBits F x)).card = ((wordsLen F).filter P).card := by
  have h := sum_range_toBits F (fun w => if P w then (1 : ℝ) else 0)
  rw [← Finset.sum_filter, ← Finset.sum_filter] at h
  simp only [Finset.sum_const, nsmul_eq_mul, mul_one] at h
  exact_mod_cast h.symm

/-! ## The inequality for one parity tail -/

theorem mul_le_of_window (k b l w : ℝ) (h1 : b ≤ l) (h2 : l - w ≤ b) (hw : 0 ≤ w) :
    k * b ≤ k * l + |k| * w := by
  rcases le_or_gt 0 k with h | h
  · have := mul_le_mul_of_nonneg_left h1 h
    have : 0 ≤ |k| * w := mul_nonneg (abs_nonneg k) hw
    linarith
  · rw [abs_of_neg h]
    have := mul_le_mul_of_nonpos_left h2 h.le
    nlinarith

theorem zh_bounds (t Qt P x C : ℕ) (hQt : 1 ≤ Qt) (hP : 2 ≤ P) (hx : x < P) (hC : C < 2 * t) :
    t * Qt ≤ (t * (Qt * P + x) + C) / P ∧ (t * (Qt * P + x) + C) / P < 3 * (t * Qt) := by
  have hP0 : 0 < P := by omega
  constructor
  · rw [Nat.le_div_iff_mul_le hP0]; nlinarith
  · rw [Nat.div_lt_iff_lt_mul hP0]
    have ht : 1 ≤ t := by omega
    have h1 : t * x < t * P := Nat.mul_lt_mul_of_pos_left hx (by omega)
    have h2 : 2 * t ≤ t * P := by nlinarith
    have h3 : t * P ≤ t * Qt * P := by nlinarith
    nlinarith

theorem muX_nonneg {D : ℕ} (A0 A1 : Fin D → Fin D → WithTop ℝ) (β : Fin D → WithTop ℝ) (e z : List Bool)
    (hidem : supp A0 A1 (e ++ e) = supp A0 A1 e)
    (hmin : ∀ x : List Bool, ∃ a b : List Bool,
      supp A0 A1 (a ++ (e ++ x ++ e) ++ b) = supp A0 A1 e)
    (hnn : ∀ c i j, 0 ≤ digitMat A0 A1 c i j) (X : Fin D → Prop) :
    0 ≤ muX A0 A1 β e z hidem hmin X := by
  unfold muX
  split_ifs with h
  · exact Finset.le_inf' h _ fun q hq =>
      compRate_nonneg A0 A1 e hidem hmin hnn ((mem_eoSet A0 A1 β e z).mp hq).1.1
  · exact le_rfl

section PerTail

open Classical

variable {D : ℕ} (A0 A1 : Fin D → Fin D → WithTop ℝ) (α β : Fin D → WithTop ℝ) (e : List Bool)
  (hidem : supp A0 A1 (e ++ e) = supp A0 A1 e)
  (hmin : ∀ x : List Bool, ∃ a b : List Bool,
    supp A0 A1 (a ++ (e ++ x ++ e) ++ b) = supp A0 A1 e)

include hidem in
/-- Section 5 for one parity tail `y`: some free residue gives a matched
source and a recurrent endpoint, and the two piece bounds with the drop
along the segment give a linear inequality in `m` and the endpoint
length `ℓ_o`. -/
theorem per_tail (hnn : ∀ c i j, 0 ≤ digitMat A0 A1 c i j) (hfinW : ∀ w, wordValue A0 A1 α β w ≠ ⊤)
    (W' δ c0 c1 : ℝ) (hW' : 0 ≤ W')
    (hchain : ∀ n m : ℕ, 1 ≤ n → (∀ j < m, 2 ≤ collatzT^[j] n) →
      (wordValue A0 A1 α β (binTail n)).untopD 0 +
        W' * (((binTail (collatzT^[m] n)).length : ℝ) - (binTail n).length) +
        δ * (c0 * ((m : ℝ) - oddSteps n m) + c1 * oddSteps n m) ≤
        (wordValue A0 A1 α β (binTail (collatzT^[m] n))).untopD 0)
    (a τ0 wAbs : List Bool) (X0 : Fin D → Prop)
    (hτ0 : run (sstep A0 A1) (sup A0 A1 α []) τ0 = X0)
    (hX0max : ∀ Y, Recurrent (sstep A0 A1) Y → (∃ u, run (sstep A0 A1) (sup A0 A1 α []) u = Y) →
      muX A0 A1 β e [] hidem hmin (run (sstep A0 A1) Y a) ≤
        muX A0 A1 β e [] hidem hmin (run (sstep A0 A1) X0 a))
    (hwAbs : ∀ X, Recurrent (sstep A0 A1) (run (sstep A0 A1) X wAbs))
    (lam Dm : ℕ)
    (hmatch : ∀ (u w : List Bool) (F : ℕ), Dm ≤ F → lam ∣ F + w.length →
      2 ^ (F - Dm) ≤ ((wordsLen F).filter fun v =>
        run (sstep A0 A1) X0 (v ++ w ++ u ++ a) = run (sstep A0 A1) X0 (u ++ a)).card)
    (ε : ℝ) (hε : 0 < ε) (H1 : ℕ) (η1 K1 : ℝ) (hK1 : 0 ≤ K1)
    (hWL : ∀ (pre : List Bool) (Ps : List (List Bool)) (maxlen : ℕ), (∀ P ∈ Ps, P.length ≤ maxlen) →
      (((Ps.map (pieceBound A0 A1 e H1 η1
          (muX A0 A1 β e [] hidem hmin (sup A0 A1 α (pre ++ Ps.flatten))) ε K1)).sum -
        D * (entBound A0 A1 * maxlen) - K1 * (Ps.length + 1) : ℝ) : WithTop ℝ) ≤
        wordValue A0 A1 α β (pre ++ Ps.flatten ++ e ++ e ++ []))
    (H2 : ℕ) (η2 K2 : ℝ) (hK2 : 0 ≤ K2)
    (hWU : ∀ (pre : List Bool) (Ys : List (List Bool)) (q : Fin D),
      Occ A0 A1 e (sup A0 A1 α (pre ++ e ++ e ++ Ys.flatten)) q → Elig A0 A1 β e [] q →
      wordValue A0 A1 α β (pre ++ e ++ e ++ Ys.flatten ++ e ++ e ++ []) ≤
        ((K2 + entBound A0 A1 * pre.length +
          (Ys.map (pieceUB A0 A1 H2 η2 (compRate A0 A1 e hidem hmin q) ε K2)).sum : ℝ) : WithTop ℝ))
    (good : List Bool → Prop) (hg1 : ∀ P, good P → FairU H1 η1 P ∧ e <:+: P)
    (hg2 : ∀ P, good P → FairU H2 η2 P) (hgee : ∀ P, good P → e ++ e <:+: P)
    (hgw : ∀ P, good P → wAbs <:+: P)
    (H kF ku Δ : ℕ) (hH : 1 ≤ H) (hkF : 1 ≤ kF) (hDm : Dm ≤ kF * H) (θ : ℝ)
    (hθ : (((wordsLen H).filter fun w => ¬ good w).card : ℝ) = θ * 2 ^ H)
    (y : List Bool) (hm : ku * H = (a ++ e ++ e).length + y.length)
    (hlam : lam ∣ kF * H + ku * H)
    (tv : ℝ)
    (hkb : Δ + H ≤ (binTail (3 ^ L5354.ones (etaW (a ++ e ++ e) ++ y) * numOf τ0)).length)
    (htv : 2 * 2 ^ (kF * H) * 3 ^ L5354.ones (etaW (a ++ e ++ e) ++ y) / 2 ^ (kF * H) +
      2 * (2 ^ (((binTail (3 ^ L5354.ones (etaW (a ++ e ++ e) ++ y) * numOf τ0)).length - Δ) / H * H) + 2) *
        ((2 ^ (kF * H) : ℕ) / ((3 ^ L5354.ones (etaW (a ++ e ++ e) ++ y) : ℕ) : ℝ) + 1) ≤
          tv * 2 ^ (kF * H))
    (hsmall : 2 * θ + tv ≤ 1 / 2 ^ Dm / 4) :
    let σ := a ++ e ++ e
    let o := L5354.ones (etaW σ ++ y)
    let ℓo := (binTail (3 ^ o * numOf τ0)).length
    let μ := muX A0 A1 β e [] hidem hmin (run (sstep A0 A1) X0 a)
    let cB := entBound A0 A1 + μ + ε
    δ * (c0 * ((ku * H : ℕ) - (o : ℝ)) + c1 * o) + μ * (ku * H : ℕ) -
        cB * H * ∑ i ∈ Finset.range ku,
          (if good (toBits H (resR σ y / 2 ^ σ.length / 2 ^ (i * H))) then (0 : ℝ) else 1) ≤
      (μ - W') * ℓo + W' * (ku * H : ℕ) +
        (ε * ℓo + |μ - W'| * (Δ + H) + W' * τ0.length + ε * (ku * H : ℕ) + 2 * ε * (kF * H : ℕ) +
          2 * ε * a.length + K2 * (ℓo / H + kF + 3) + entBound A0 A1 * (Δ + 2 * H + 1) +
          K1 * (2 * (kF + ku + 1) + 1) +
          cB * (H + 2 * a.length + H * (4 * 2 ^ Dm * (2 * kF * θ + ℓo / H * (θ + tv)))) +
          D * (entBound A0 A1 * (H + a.length))) := by
  intro σ o ℓo μ cB
  have hσ : σ.length = (a ++ e ++ e).length := rfl
  have hμ0 : 0 ≤ μ := muX_nonneg A0 A1 β e [] hidem hmin hnn _
  have hB := entBound_nonneg A0 A1
  set F := kF * H with hFdef
  set m := ku * H with hmdef
  set R := resR σ y with hRdef
  set U := R / 2 ^ σ.length with hUdef
  set C := collatzT^[σ.length + y.length] R / 2 ^ σ.length with hCdef
  set Qt := numOf τ0 with hQtdef
  have hQt : 1 ≤ Qt := one_le_numOf τ0
  set kb1 := (ℓo - Δ) / H with hkb1def
  set b := kb1 * H with hbdef
  have hkb' : Δ + H ≤ ℓo := hkb
  have hkb1 : 1 ≤ kb1 := by
    rw [hkb1def, Nat.le_div_iff_mul_le hH]; omega
  have hbℓ : b ≤ ℓo - Δ := Nat.div_mul_le_self _ _
  have hbℓ' : ℓo - Δ < b + H := by
    have := Nat.lt_div_mul_add (a := ℓo - Δ) (b := H) hH
    omega
  set A' := 3 ^ o * Qt * 2 ^ F + C with hA'def
  have hodd : (3 ^ o) % 2 = 1 := Nat.odd_iff.mp (Odd.pow (by decide))
  -- matching
  have hMt := hmatch [] (toBits m U) F hDm (by rw [toBits_length]; exact hlam)
  have hMt' : (2 : ℝ) ^ F / 2 ^ Dm ≤ ((Finset.range (2 ^ F)).filter fun x =>
      run (sstep A0 A1) X0 (toBits F x ++ toBits m U ++ [] ++ a) =
        run (sstep A0 A1) X0 ([] ++ a)).card := by
    rw [card_range_toBits F (fun v => run (sstep A0 A1) X0 (v ++ toBits m U ++ [] ++ a) =
        run (sstep A0 A1) X0 ([] ++ a))]
    have e1 : (2 : ℝ) ^ F / 2 ^ Dm = 2 ^ (F - Dm) := by
      rw [div_eq_iff (by positivity), ← pow_add]; congr 1; omega
    rw [e1]; exact_mod_cast hMt
  have htv' : 2 * 2 ^ F * ((3 ^ o : ℕ) : ℝ) / 2 ^ F + 2 * (2 ^ ((kb1 - 1 + 1) * H) + 2) *
      ((2 ^ F : ℕ) / ((3 ^ o : ℕ) : ℝ) + 1) ≤ tv * 2 ^ F := by
    rw [Nat.sub_add_cancel hkb1]; push_cast at htv ⊢; exact htv
  obtain ⟨x, hx, hxM, hβ, hω, hnb⟩ := exists_good_x good H F kF (kb1 - 1) (3 ^ o) C A' Dm hodd rfl hkF
    θ tv hθ htv' hsmall _ hMt'
  have hmy : σ.length + y.length = m := hm.symm
  set Q := Qt * 2 ^ F + x with hQdef
  have hQ1 : 1 ≤ Q := by
    have : 1 ≤ Qt * 2 ^ F := Nat.one_le_iff_ne_zero.mpr (by positivity)
    omega
  set M := σ.length + y.length + σ.length with hMdef
  set n := Q * 2 ^ M + R with hndef
  have hnum : numOf (τ0 ++ toBits F x) = Q := by
    rw [numOf_append, toBits_length, bval_toBits, Nat.mod_eq_of_lt hx]
  have hsrc : binTail n = τ0 ++ toBits F x ++ toBits m U ++ σ := by
    have := binTail_source σ y (τ0 ++ toBits F x)
    rw [hnum] at this
    rw [hndef, this, hmy]
  -- the endpoint
  set Z := 3 ^ o * Q + C with hZdef
  have hZA : Z = A' + 3 ^ o * x := by rw [hZdef, hA'def, hQdef]; ring
  have hCle : C < 2 * 3 ^ o := by
    obtain ⟨-, hlt⟩ := iterate_resR σ y
    rw [hCdef, Nat.div_lt_iff_lt_mul (by positivity)]
    calc collatzT^[σ.length + y.length] R < 2 ^ σ.length * (2 * 3 ^ L5354.ones (etaW σ ++ y)) := hlt
      _ = 2 * 3 ^ o * 2 ^ σ.length := by ring
  set Zh := Z / 2 ^ F with hZhdef
  set Zl := Z % 2 ^ F with hZldef
  have h2F : 2 ≤ 2 ^ F := by
    calc 2 = 2 ^ 1 := by norm_num
      _ ≤ 2 ^ F := Nat.pow_le_pow_right (by norm_num) (by rw [hFdef]; exact Nat.one_le_iff_ne_zero.mpr (by positivity))
  have hzb := zh_bounds (3 ^ o) Qt (2 ^ F) x C hQt h2F hx hCle
  have hZh_lo : 3 ^ o * Qt ≤ Zh := hzb.1
  have hZh_hi : Zh < 3 * (3 ^ o * Qt) := hzb.2
  have h3Q : 1 ≤ 3 ^ o * Qt := Nat.one_le_iff_ne_zero.mpr (by positivity)
  have hℓ12 := pow_binTail_le h3Q
  have hℓ1 : 2 ^ ℓo ≤ 3 ^ o * Qt := hℓ12.1
  have hℓ2 : 3 ^ o * Qt < 2 ^ (ℓo + 1) := hℓ12.2
  have hZhpos : 1 ≤ Zh := le_trans h3Q hZh_lo
  obtain ⟨hz1, hz2⟩ := pow_binTail_le hZhpos
  have hlenZ1 : ℓo ≤ (binTail Zh).length := by
    by_contra h; push_neg at h
    have := Nat.pow_le_pow_right (show 0 < 2 by norm_num) h
    have : 2 ^ ((binTail Zh).length + 1) ≤ 2 ^ ℓo := this
    omega
  have hlenZ2 : (binTail Zh).length ≤ ℓo + 2 := by
    by_contra h; push_neg at h
    have h4 := Nat.pow_le_pow_right (show 0 < 2 by norm_num) (show ℓo + 3 ≤ (binTail Zh).length by omega)
    have : 2 ^ (ℓo + 3) = 8 * 2 ^ ℓo := by ring
    have h5 : 3 ^ o * Qt < 2 ^ (ℓo + 1) := hℓ2
    rw [pow_succ] at h5
    omega
  have hb1 : 1 ≤ Zh / 2 ^ b := by
    rw [Nat.le_div_iff_mul_le (by positivity), one_mul]
    calc 2 ^ b ≤ 2 ^ ℓo := Nat.pow_le_pow_right (by norm_num) (by omega)
      _ ≤ Zh := le_trans hℓ1 hZh_lo
  have hend := endpoint_word σ y Qt F x b hQt hx hb1
  simp only at hend
  have hsplitZh : binTail Zh = binTail (Zh / 2 ^ b) ++ toBits b Zh := by
    conv_lhs => rw [← Nat.div_add_mod Zh (2 ^ b), mul_comm (2 ^ b)]
    rw [binTail_shift_add hb1 (Nat.mod_lt _ (by positivity)), toBits_mod]
  have hlenpt : (binTail (Zh / 2 ^ b)).length + b = (binTail Zh).length := by
    rw [hsplitZh, List.length_append, toBits_length]
  -- the source bound
  have hxM' : run (sstep A0 A1) X0 (toBits F x ++ toBits m U ++ a) = run (sstep A0 A1) X0 a := by
    simpa using hxM
  have hμsrc : muX A0 A1 β e [] hidem hmin
      (sup A0 A1 α (τ0 ++ (toBits (kF * H) x ++ toBits (ku * H) U ++ a))) = μ := by
    rw [sup_eq_run, run_append, hτ0]
    exact congrArg _ hxM'
  have hS := source_bound A0 A1 α β e hidem hmin ε hε H1 η1 K1 hK1 hWL good hg1 τ0 a H kF ku x U μ hμ0
    hμsrc (hfinW _)
  have hsrcw : τ0 ++ toBits (kF * H) x ++ toBits (ku * H) U ++ a ++ e ++ e = binTail n := by
    rw [hsrc]; simp only [σ, List.append_assoc]; rfl
  rw [hsrcw] at hS
  -- the endpoint bound
  have hZl : Zl = (3 ^ o * x + C) % 2 ^ F := by
    rw [hZldef, hZdef, hQdef, show 3 ^ o * (Qt * 2 ^ F + x) + C = (3 ^ o * x + C) + (3 ^ o * Qt) * 2 ^ F by
      ring, Nat.add_mul_mod_self_right]
  have hZh' : (A' + 3 ^ o * x) / 2 ^ F = Zh := by rw [← hZA]
  rw [hZh'] at hβ
  rw [← hZl] at hω
  have hβ' : e ++ e <:+: toBits H (Zh / 2 ^ ((kb1 - 1) * H)) := hgee _ hβ
  have hkb1' : (kb1 - 1 + 1) * H = b := by rw [Nat.sub_add_cancel hkb1]
  have hle : muX A0 A1 β e [] hidem hmin (sup A0 A1 α (binTail (Zh / 2 ^ b) ++
      toBits ((kb1 - 1 + 1) * H) Zh ++ toBits (kF * H) Zl ++ a)) ≤ μ := by
    rw [hkb1', sup_eq_run, run_append]
    apply hX0max _ _ ⟨_, rfl⟩
    have hsplitF : toBits (kF * H) Zl = toBits H (Zl / 2 ^ ((kF - 1) * H)) ++ toBits ((kF - 1) * H) Zl := by
      rw [← blocksOf_flatten, show kF = kF - 1 + 1 by omega, blocksOf, List.flatten_cons, blocksOf_flatten,
        Nat.add_sub_cancel]
    obtain ⟨s1, s2, hs⟩ := hgw _ hω
    rw [hsplitF, ← hs]
    simp only [List.append_assoc, run_append]
    repeat (first | exact hwAbs _ | refine recurrent_run (sstep A0 A1) ?_ _)
  have hE := endpoint_bound A0 A1 α β e hidem hmin ε hε H2 η2 K2 hK2 hWU good hg2 hnn hfinW
    (binTail (Zh / 2 ^ b)) a H (kb1 - 1) kF Zh Zl μ hle hβ'
  have hendw : binTail (Zh / 2 ^ b) ++ toBits ((kb1 - 1 + 1) * H) Zh ++ toBits (kF * H) Zl ++ a ++ e ++ e =
      binTail (collatzT^[σ.length + y.length] n) := by
    rw [hkb1', hndef, hQdef, hend]
    show binTail (Zh / 2 ^ b) ++ toBits b Zh ++ toBits F Zl ++ a ++ e ++ e =
      binTail (Zh / 2 ^ b) ++ toBits b Zh ++ toBits F Zl ++ σ
    simp only [σ, List.append_assoc]
  rw [hendw] at hE
  -- the chain along the segment
  have hseg : ∀ j < σ.length + y.length, 2 ≤ collatzT^[j] n := by
    intro j hj
    have := iterate_ge_two M Q R hQ1 j (by omega)
    rwa [mul_comm] at this
  have hodd : oddSteps n (σ.length + y.length) = o := by
    rw [hndef, mul_comm, oddSteps_two_pow_mul_add M Q R _ (by omega), hRdef, oddSteps_resR]
  have hn1 : 1 ≤ n := by
    have : 0 < Q * 2 ^ M := Nat.mul_pos (by omega) (by positivity)
    omega
  have hC := hchain n (σ.length + y.length) hn1 hseg
  rw [hodd] at hC
  -- lengths
  have hls : ((binTail n).length : ℝ) = τ0.length + F + m + σ.length := by
    rw [hsrc]; simp [toBits_length]; ring
  have hle' : ((binTail (collatzT^[σ.length + y.length] n)).length : ℝ) =
      (binTail (Zh / 2 ^ b)).length + b + F + σ.length := by
    rw [← hendw]; simp [toBits_length, hkb1', σ]; rw [hFdef]; push_cast; ring
  have hHr : (1 : ℝ) ≤ H := by exact_mod_cast hH
  have hbR : (b : ℝ) ≤ ℓo := by exact_mod_cast (show b ≤ ℓo by omega)
  have hbR2 : (ℓo : ℝ) ≤ b + Δ + H := by exact_mod_cast (show ℓo ≤ b + Δ + H by omega)
  have hptR : ((binTail (Zh / 2 ^ b)).length : ℝ) ≤ Δ + H + 1 := by
    have : (binTail (Zh / 2 ^ b)).length ≤ Δ + H + 1 := by omega
    exact_mod_cast this
  have hkbR : ((kb1 - 1 : ℕ) : ℝ) ≤ ℓo / H := by
    rw [le_div_iff₀ (by linarith)]
    have : (kb1 - 1) * H ≤ ℓo := le_trans (Nat.mul_le_mul_right _ (Nat.sub_le _ _)) (by omega)
    exact_mod_cast this
  have hmR : ((σ.length + y.length : ℕ) : ℝ) = m := by exact_mod_cast hmy
  have hcB : 0 ≤ cB := by simp only [cB]; linarith
  have hθ0 : 0 ≤ θ := by
    have h0 : (0 : ℝ) ≤ (((wordsLen H).filter fun w => ¬ good w).card : ℝ) := Nat.cast_nonneg _
    rw [hθ] at h0; exact nonneg_of_mul_nonneg_left h0 (by positivity)
  have htv0 : 0 ≤ tv := by
    have h0 : (0 : ℝ) ≤ 2 * 2 ^ F * ((3 ^ o : ℕ) : ℝ) / 2 ^ F + 2 * (2 ^ ((kb1 - 1 + 1) * H) + 2) *
      ((2 ^ F : ℕ) / ((3 ^ o : ℕ) : ℝ) + 1) := by positivity
    exact nonneg_of_mul_nonneg_left (le_trans h0 htv') (by positivity)
  -- the bad counts
  rw [hZh', ← hZl] at hnb
  set Sv := ∑ i ∈ Finset.range kF, (if good (toBits H (x / 2 ^ (i * H))) then (0 : ℝ) else 1)
  set Sh := ∑ i ∈ Finset.range (kb1 - 1), (if good (toBits H (Zh / 2 ^ (i * H))) then (0 : ℝ) else 1)
  set Sl := ∑ i ∈ Finset.range kF, (if good (toBits H (Zl / 2 ^ (i * H))) then (0 : ℝ) else 1)
  set Su := ∑ i ∈ Finset.range ku, (if good (toBits H (U / 2 ^ (i * H))) then (0 : ℝ) else 1)
  have hMb : Sv + Sh + Sl ≤ 4 * 2 ^ Dm * (2 * kF * θ + ℓo / H * (θ + tv)) := by
    refine le_trans hnb ?_
    have : ((kb1 - 1 : ℕ) : ℝ) * (θ + tv) ≤ ℓo / H * (θ + tv) :=
      mul_le_mul_of_nonneg_right hkbR (by linarith)
    have h2 : (0 : ℝ) < 4 * 2 ^ Dm := by positivity
    have h3 := mul_le_mul_of_nonneg_left (add_le_add_left this (2 * kF * θ)) h2.le
    linarith
  -- the products
  have p1 : (μ - W') * b ≤ (μ - W') * ℓo + |μ - W'| * (Δ + H) :=
    mul_le_of_window _ _ _ _ hbR (by linarith) (by positivity)
  have p2 : ε * b ≤ ε * ℓo := mul_le_mul_of_nonneg_left hbR hε.le
  have p3 : 0 ≤ W' * (binTail (Zh / 2 ^ b)).length := mul_nonneg hW' (Nat.cast_nonneg _)
  have p4 : entBound A0 A1 * (binTail (Zh / 2 ^ b)).length ≤ entBound A0 A1 * (Δ + H + 1) :=
    mul_le_mul_of_nonneg_left hptR hB
  have p5 : K2 * ((kb1 - 1 : ℕ) : ℝ) ≤ K2 * (ℓo / H) := mul_le_mul_of_nonneg_left hkbR hK2
  have p6 : cB * (H * (Sv + Sh + Sl)) ≤
      cB * (H * (4 * 2 ^ Dm * (2 * kF * θ + ℓo / H * (θ + tv)))) :=
    mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left hMb (by linarith)) hcB
  rw [hls, hle', hmR] at hC
  have hcBe : cB = entBound A0 A1 + μ + ε := rfl
  rw [hcBe] at p6 ⊢
  push_cast at hS hE hC p5 ⊢
  have hFR : (kF : ℝ) * H = F := by rw [hFdef]; push_cast; ring
  have hmR' : (ku : ℝ) * H = m := by rw [hmdef]; push_cast; ring
  have hbR' : (((kb1 - 1 : ℕ) : ℝ) + 1) * H = b := by
    rw [← hkb1']; push_cast; ring
  rw [hFR, hmR'] at hS
  rw [hFR, hbR'] at hE
  linarith

end PerTail

/-! ## Expectations over the biased parity tail -/

theorem Ex_ind_le_one (p : ℝ) (hp0 : 0 ≤ p) (hp1 : p ≤ 1) (K : ℕ) (P : List Bool → Prop) [DecidablePred P] :
    L5354.Ex (L5354.bern p) K (fun y => if P y then (0 : ℝ) else 1) ≤ 1 := by
  have := L5354.Ex_mono (bern_nonneg hp0 hp1) K (fun y => if P y then (0 : ℝ) else 1) (fun _ => 1)
    (fun l _ => by split_ifs <;> norm_num)
  rwa [L5354.Ex_const (bern_sum p)] at this

/-- The expected number of bad blocks of the source residue. -/
theorem ex_Su_le (p : ℝ) (hp0 : 0 ≤ p) (hp1 : p ≤ 1) (σ pre0 : List Bool) (K H ku : ℕ) (hH : 1 ≤ H)
    (hsH : σ.length ≤ H) (hm : ku * H = σ.length + (pre0.length + K)) (good : List Bool → Prop)
    [DecidablePred good] (θ τ : ℝ) (hθ0 : 0 ≤ θ) (hτ0 : 0 ≤ τ)
    (hθ : (((wordsLen H).filter fun w => ¬ good w).card : ℝ) ≤ θ * 2 ^ H) (J0 : ℕ)
    (hJ0 : ∀ j, J0 ≤ j → L5354.blockTV p (etaW σ ++ pre0) H j ≤ τ) :
    L5354.Ex (L5354.bern p) K (fun y => ∑ i ∈ Finset.range ku,
        (if good (toBits H (resR σ (pre0 ++ y) / 2 ^ σ.length / 2 ^ (i * H))) then (0 : ℝ) else 1)) ≤
      ku * (θ + 2 * τ) + (J0 + pre0.length + 1) := by
  rw [L5354.Ex_sum]
  set crude : ℕ → Prop := fun i => (i + 1) * H < J0 + pre0.length ∨ i = ku - 1
  have hterm : ∀ i ∈ Finset.range ku, L5354.Ex (L5354.bern p) K (fun y =>
      if good (toBits H (resR σ (pre0 ++ y) / 2 ^ σ.length / 2 ^ (i * H))) then (0 : ℝ) else 1) ≤
      (θ + 2 * τ) + (if crude i then 1 else 0) := by
    intro i hi
    have hi' := Finset.mem_range.mp hi
    by_cases hc : crude i
    · rw [if_pos hc]
      have := Ex_ind_le_one p hp0 hp1 K
        (fun y => good (toBits H (resR σ (pre0 ++ y) / 2 ^ σ.length / 2 ^ (i * H))))
      linarith
    · rw [if_neg hc]
      simp only [crude, not_or, not_lt] at hc
      obtain ⟨h1, h2⟩ := hc
      have hiku : i + 2 ≤ ku := by omega
      have hle : (i + 1) * H + H ≤ ku * H := by
        have := Nat.mul_le_mul_right H hiku
        calc (i + 1) * H + H = (i + 2) * H := by ring
          _ ≤ _ := this
      have hneg : ∀ y, (if good (toBits H (resR σ (pre0 ++ y) / 2 ^ σ.length / 2 ^ (i * H)))
          then (0 : ℝ) else 1) = (if ¬ good (toBits H (resR σ (pre0 ++ y) / 2 ^ σ.length /
            2 ^ (i * H))) then 1 else 0) := fun y => by split_ifs <;> simp_all
      simp_rw [hneg]
      have hb := ex_ublock_bad' p hp0 hp1 σ pre0 K H i (by omega) (by omega) (fun w => ¬ good w)
      have htv := hJ0 (σ.length + (i + 1) * H) (by omega)
      have : (((wordsLen H).filter fun w => ¬ good w).card : ℝ) / 2 ^ H ≤ θ := by
        rw [div_le_iff₀ (by positivity)]; exact hθ
      linarith
  refine le_trans (Finset.sum_le_sum hterm) ?_
  rw [Finset.sum_add_distrib, Finset.sum_const, Finset.card_range, nsmul_eq_mul]
  have hcount : ∑ i ∈ Finset.range ku, (if crude i then (1 : ℝ) else 0) ≤ J0 + pre0.length + 1 := by
    rw [← Finset.sum_filter, Finset.sum_const, nsmul_eq_mul, mul_one]
    have hsub : (Finset.range ku).filter crude ⊆ Finset.range (J0 + pre0.length) ∪ {ku - 1} := by
      intro i hi
      obtain ⟨-, hc⟩ := Finset.mem_filter.mp hi
      rcases hc with h | h
      · refine Finset.mem_union_left _ (Finset.mem_range.mpr ?_)
        have : i + 1 ≤ (i + 1) * H := Nat.le_mul_of_pos_right _ hH
        omega
      · exact Finset.mem_union_right _ (Finset.mem_singleton.mpr h)
    have := Finset.card_le_card hsub
    have h2 := Finset.card_union_le (Finset.range (J0 + pre0.length)) {ku - 1}
    simp only [Finset.card_range, Finset.card_singleton] at h2
    exact_mod_cast (by omega : ((Finset.range ku).filter crude).card ≤ J0 + pre0.length + 1)
  linarith

/-- Taking the expectation of a pointwise linear inequality in the odd
count and a bad count. -/
theorem ex_lin (p : ℝ) (hp0 : 0 ≤ p) (hp1 : p ≤ 1) (K c : ℕ) (γ C0 cH Sb : ℝ) (hcH : 0 ≤ cH)
    (S : List Bool → ℝ) (hS : L5354.Ex (L5354.bern p) K S ≤ Sb)
    (hpt : ∀ y : List Bool, y.length = K → γ * ((c + L5354.ones y : ℕ) : ℝ) + C0 - cH * S y ≤ 0) :
    γ * (c + p * K) + C0 - cH * Sb ≤ 0 := by
  have h := L5354.Ex_mono (bern_nonneg hp0 hp1) K
    (fun y => γ * ((c + L5354.ones y : ℕ) : ℝ) + C0 - cH * S y) (fun _ => 0) hpt
  rw [L5354.Ex_const (bern_sum p)] at h
  have e1 : L5354.Ex (L5354.bern p) K (fun y => γ * ((c + L5354.ones y : ℕ) : ℝ) + C0 - cH * S y) =
      γ * c + γ * L5354.Ex (L5354.bern p) K (fun y => (L5354.ones y : ℝ)) + C0 -
        cH * L5354.Ex (L5354.bern p) K S := by
    have : (fun y => γ * ((c + L5354.ones y : ℕ) : ℝ) + C0 - cH * S y) =
        fun y => (γ * c + C0 + γ * (L5354.ones y : ℝ)) - cH * S y := by
      funext y; push_cast; ring
    rw [this, L5354.Ex_sub, L5354.Ex_add, L5354.Ex_const (bern_sum p), L5354.Ex_const_mul,
      L5354.Ex_const_mul]
    ring
  rw [e1, Ex_ones] at h
  have := mul_le_mul_of_nonneg_left hS hcH
  nlinarith

/-- Linear bounds for the binary length of `3^o Q`. -/
theorem ell_bounds (o Qt : ℕ) (hQt : 1 ≤ Qt) :
    (3 / 2 : ℝ) * o - 3 / 2 ≤ (binTail (3 ^ o * Qt)).length ∧
      ((binTail (3 ^ o * Qt)).length : ℝ) ≤ (8 / 5) * o + 9 + (binTail Qt).length := by
  have h1 : 1 ≤ 3 ^ o * Qt := Nat.one_le_iff_ne_zero.mpr (by positivity)
  obtain ⟨hl1, hl2⟩ := pow_binTail_le h1
  obtain ⟨hq1, hq2⟩ := pow_binTail_le hQt
  set ℓ := (binTail (3 ^ o * Qt)).length
  set lq := (binTail Qt).length
  constructor
  · have h9 : 2 ^ (3 * (o / 2)) ≤ 3 ^ o := by
      calc 2 ^ (3 * (o / 2)) = 8 ^ (o / 2) := by rw [pow_mul]; norm_num
        _ ≤ 9 ^ (o / 2) := Nat.pow_le_pow_left (by norm_num) _
        _ = 3 ^ (2 * (o / 2)) := by rw [pow_mul]; norm_num
        _ ≤ 3 ^ o := Nat.pow_le_pow_right (by norm_num) (by omega)
    have h3 : 2 ^ (3 * (o / 2)) < 2 ^ (ℓ + 1) := by
      calc 2 ^ (3 * (o / 2)) ≤ 3 ^ o := h9
        _ ≤ 3 ^ o * Qt := Nat.le_mul_of_pos_right _ (by omega)
        _ < _ := hl2
    have h4 := (Nat.pow_lt_pow_iff_right (by norm_num : 1 < 2)).mp h3
    have h5 : (o : ℝ) - 1 ≤ 2 * ((o / 2 : ℕ) : ℝ) := by
      have : o ≤ 2 * (o / 2) + 1 := by omega
      have : (o : ℝ) ≤ 2 * ((o / 2 : ℕ) : ℝ) + 1 := by exact_mod_cast this
      linarith
    have h6 : (3 * (o / 2) : ℕ) ≤ ℓ := by omega
    have h7 : (3 : ℝ) * ((o / 2 : ℕ) : ℝ) ≤ ℓ := by exact_mod_cast h6
    linarith
  · have h9 : 3 ^ o ≤ 2 ^ (8 * (o / 5 + 1)) := by
      calc 3 ^ o ≤ 3 ^ (5 * (o / 5 + 1)) := Nat.pow_le_pow_right (by norm_num) (by omega)
        _ = 243 ^ (o / 5 + 1) := by rw [pow_mul]; norm_num
        _ ≤ 256 ^ (o / 5 + 1) := Nat.pow_le_pow_left (by norm_num) _
        _ = 2 ^ (8 * (o / 5 + 1)) := by rw [pow_mul]; norm_num
    have h3 : 2 ^ ℓ < 2 ^ (8 * (o / 5 + 1) + (lq + 1)) := by
      calc 2 ^ ℓ ≤ 3 ^ o * Qt := hl1
        _ < 3 ^ o * 2 ^ (lq + 1) := Nat.mul_lt_mul_of_pos_left hq2 (by positivity)
        _ ≤ 2 ^ (8 * (o / 5 + 1)) * 2 ^ (lq + 1) := Nat.mul_le_mul_right _ h9
        _ = _ := by rw [← pow_add]
    have h4 := (Nat.pow_lt_pow_iff_right (by norm_num : 1 < 2)).mp h3
    have h5 : (5 : ℝ) * ((o / 5 : ℕ) : ℝ) ≤ o := by exact_mod_cast (Nat.mul_div_le o 5)
    have h6 : (ℓ : ℝ) ≤ 8 * ((o / 5 : ℕ) : ℝ) + 8 + lq := by
      have : ℓ ≤ 8 * (o / 5) + 8 + lq := by omega
      exact_mod_cast this
    linarith

/-- The total variation bound of the endpoint's top part in closed form. -/
theorem htv_bound (o Qt F b Δ kΔ : ℕ) (h3F : 3 ^ o * 2 ^ kΔ ≤ 2 ^ F) (hb : 2 ^ b * 2 ^ Δ ≤ 3 ^ o * Qt)
    (hΔo : 2 ^ Δ ≤ 3 ^ o) (hΔk : Δ ≤ kΔ) :
    2 * 2 ^ F * (3 : ℝ) ^ o / 2 ^ F + 2 * (2 ^ b + 2) * ((2 ^ F : ℕ) / ((3 ^ o : ℕ) : ℝ) + 1) ≤
      ((10 + 4 * Qt) / 2 ^ Δ) * 2 ^ F := by
  have hT : (0 : ℝ) < 3 ^ o := by positivity
  have hP : (0 : ℝ) < 2 ^ F := by positivity
  have hD : (0 : ℝ) < 2 ^ Δ := by positivity
  have h3F' : (3 : ℝ) ^ o * 2 ^ kΔ ≤ 2 ^ F := by exact_mod_cast h3F
  have hb' : (2 : ℝ) ^ b * 2 ^ Δ ≤ 3 ^ o * Qt := by exact_mod_cast hb
  have hΔo' : (2 : ℝ) ^ Δ ≤ 3 ^ o := by exact_mod_cast hΔo
  have hk : (2 : ℝ) ^ Δ ≤ 2 ^ kΔ := pow_le_pow_right₀ (by norm_num) hΔk
  push_cast
  -- the four pieces
  have e1 : 2 * 2 ^ F * (3 : ℝ) ^ o / 2 ^ F = 2 * 3 ^ o := by field_simp
  rw [e1]
  have i1 : (3 : ℝ) ^ o * 2 ^ Δ ≤ 2 ^ F := le_trans (mul_le_mul_of_nonneg_left hk hT.le) h3F'
  have i2 : (2 : ℝ) ^ b ≤ 3 ^ o * Qt / 2 ^ Δ := by rw [le_div_iff₀ hD]; exact hb'
  have i3 : (2 : ℝ) ^ b * (2 ^ F / 3 ^ o) ≤ Qt * 2 ^ F / 2 ^ Δ := by
    calc (2 : ℝ) ^ b * (2 ^ F / 3 ^ o) ≤ 3 ^ o * Qt / 2 ^ Δ * (2 ^ F / 3 ^ o) :=
          mul_le_mul_of_nonneg_right i2 (by positivity)
      _ = Qt * 2 ^ F / 2 ^ Δ := by field_simp
  have i4 : (2 : ℝ) ^ b ≤ Qt * 2 ^ F / 2 ^ Δ := by
    calc (2 : ℝ) ^ b ≤ 3 ^ o * Qt / 2 ^ Δ := i2
      _ ≤ Qt * 2 ^ F / 2 ^ Δ := by
          apply div_le_div_of_nonneg_right _ hD.le
          have : (3 : ℝ) ^ o ≤ 2 ^ F := le_trans (le_mul_of_one_le_right hT.le (one_le_pow₀ (by norm_num))) i1
          have hQ : (0 : ℝ) ≤ Qt := Nat.cast_nonneg _
          nlinarith
  have i5 : (2 : ℝ) ^ F / 3 ^ o ≤ 2 ^ F / 2 ^ Δ := div_le_div_of_nonneg_left hP.le hD hΔo'
  have i6 : (3 : ℝ) ^ o ≤ 2 ^ F / 2 ^ Δ := by rw [le_div_iff₀ hD]; exact i1
  have i7 : (1 : ℝ) ≤ 2 ^ F / 2 ^ Δ := by
    rw [le_div_iff₀ hD, one_mul]; exact le_trans (le_mul_of_one_le_left hD.le (one_le_pow₀ (by norm_num))) i1
  have e2 : 2 * ((2 : ℝ) ^ b + 2) * (2 ^ F / 3 ^ o + 1) =
      2 * (2 ^ b * (2 ^ F / 3 ^ o)) + 2 * 2 ^ b + 4 * (2 ^ F / 3 ^ o) + 4 := by ring
  rw [e2]
  have e3 : ((10 + 4 * (Qt : ℝ)) / 2 ^ Δ) * 2 ^ F =
      2 * (2 ^ F / 2 ^ Δ) + 2 * (Qt * 2 ^ F / 2 ^ Δ) + 2 * (Qt * 2 ^ F / 2 ^ Δ) +
        4 * (2 ^ F / 2 ^ Δ) + 4 * (2 ^ F / 2 ^ Δ) := by ring
  rw [e3]
  linarith

/-! ## Real arithmetic for the final contradiction -/

theorem kappa_lin (κ ℓ o lq : ℝ) (h1 : 3 / 2 * o - 3 / 2 ≤ ℓ) (h2 : ℓ ≤ 8 / 5 * o + 9 + lq) :
    κ * ℓ ≤ κ * ((if 0 ≤ κ then (8 / 5 : ℝ) else 3 / 2) * o + (if 0 ≤ κ then 9 + lq else -(3 / 2))) := by
  split_ifs with h
  · have := mul_le_mul_of_nonneg_left h2 h; linarith
  · have := mul_le_mul_of_nonpos_left h1 (le_of_lt (not_le.mp h)); linarith

theorem pointwise_lin (δ c0 c1 μ W' cB H m o ℓ Su κ e2 L1 L0 R0 lq : ℝ) (hκ : κ = μ - W')
    (hP : δ * (c0 * (m - o) + c1 * o) + μ * m - cB * H * Su ≤ κ * ℓ + W' * m + (e2 * ℓ + R0))
    (hk : κ * ℓ ≤ κ * (L1 * o + L0)) (he : e2 * ℓ ≤ e2 * (8 / 5 * o + (9 + lq))) :
    (δ * (c1 - c0) - L1 * κ - 8 / 5 * e2) * o +
      (δ * c0 * m + μ * m - W' * m - κ * L0 - e2 * (9 + lq) - R0) - cB * H * Su ≤ 0 := by
  subst hκ; nlinarith

theorem affine_contra (f : ℕ → ℝ) (t0 : ℕ) (hf : ∀ T, f (t0 + T) ≤ 0)
    (hlin : ∀ T : ℕ, f (t0 + T) = f t0 + T * (f (t0 + 1) - f t0)) (hpos : 0 < f (t0 + 1) - f t0) :
    False := by
  obtain ⟨T, hT⟩ := exists_nat_gt (-f t0 / (f (t0 + 1) - f t0))
  have h1 := hf T
  rw [hlin T] at h1
  rw [div_lt_iff₀ hpos] at hT
  linarith

theorem slope_pos (δ c0 c1 κ e2 ε cB θ x0 K1 K2 H Dp : ℝ) (hδ : 0 < δ) (hc0 : 0 ≤ c0) (hc1 : 0 ≤ c1)
    (hc : 1 ≤ c0 + c1) (he2 : 0 ≤ e2) (hH : 0 < H)
    (hsm : 6 / 5 * e2 + 5 * ε + (2 * K2 + 6 * K1) / H + 16 * cB * Dp * θ + cB * (θ + 2 * x0) ≤ δ / 8) :
    0 < H * ((δ * (c1 - c0) - (if 0 ≤ κ then (8 / 5 : ℝ) else 3 / 2) * κ - 8 / 5 * e2) *
        (if 0 ≤ κ then (1 / 2 : ℝ) else 3 / 4) + δ * c0 + κ - 5 * ε - 16 * cB * Dp * θ -
          cB * (θ + 2 * x0)) - 2 * K2 - 6 * K1 := by
  have hK : (2 * K2 + 6 * K1) / H * H = 2 * K2 + 6 * K1 := by field_simp
  have hmain : δ / 8 < (δ * (c1 - c0) - (if 0 ≤ κ then (8 / 5 : ℝ) else 3 / 2) * κ - 8 / 5 * e2) *
        (if 0 ≤ κ then (1 / 2 : ℝ) else 3 / 4) + δ * c0 + κ - 5 * ε - 16 * cB * Dp * θ -
          cB * (θ + 2 * x0) - (2 * K2 + 6 * K1) / H := by
    split_ifs with h
    · nlinarith
    · push_neg at h; nlinarith
  have := mul_lt_mul_of_pos_left hmain hH
  nlinarith

theorem err_split (ε ℓ κ Δ H W' τl m F al K2 kF B K1 ku cB Dp θ tv D : ℝ) (hH : H ≠ 0) :
    ε * ℓ + |κ| * (Δ + H) + W' * τl + ε * m + 2 * ε * F + 2 * ε * al + K2 * (ℓ / H + kF + 3) +
        B * (Δ + 2 * H + 1) + K1 * (2 * (kF + ku + 1) + 1) +
        cB * (H + 2 * al + H * (4 * Dp * (2 * kF * θ + ℓ / H * (θ + tv)))) + D * (B * (H + al)) =
      (ε + K2 / H + 4 * cB * Dp * (θ + tv)) * ℓ + (|κ| * (Δ + H) + W' * τl + ε * m + 2 * ε * F +
        2 * ε * al + K2 * (kF + 3) + B * (Δ + 2 * H + 1) + K1 * (2 * (kF + ku + 1) + 1) +
        cB * (H + 2 * al + H * (4 * Dp * (2 * kF * θ))) + D * (B * (H + al))) := by
  field_simp; ring

theorem ones_replicate (k : ℕ) : L5354.ones (List.replicate k true) = k := by
  induction k with
  | zero => rfl
  | succ k ih => rw [List.replicate_succ, L5354.ones, ih]; simp; ring

theorem ones_le_length : ∀ l : List Bool, L5354.ones l ≤ l.length := by
  intro l; induction l with
  | nil => simp [L5354.ones]
  | cons c t ih => simp only [L5354.ones, List.length_cons]; split_ifs <;> omega

theorem smallness (δ ε K1 K2 H B μ cB Dp θ x0 δ1 e2 : ℝ) (hδ : 0 < δ) (hεdef : ε = δ / 200)
    (hH : 0 < H) (hHK : 1000 * (K1 + K2 + 1) / δ ≤ H) (hK1 : 0 ≤ K1) (hK2 : 0 ≤ K2) (hB : 0 ≤ B)
    (hμ : 0 ≤ μ) (hcB : cB = B + μ + ε) (hDp : 1 ≤ Dp) (hθ0 : 0 ≤ θ) (hθx : θ ≤ x0) (hx0 : 0 < x0)
    (hx0def : x0 = δ1 / (4000 * (1 + (B + μ + 1)) * Dp)) (hδ1 : 0 < δ1) (hδ1δ : δ1 ≤ δ) (hδ11 : δ1 ≤ 1)
    (he2def : e2 = ε + K2 / H + 4 * cB * Dp * (θ + x0)) :
    6 / 5 * e2 + 5 * ε + (2 * K2 + 6 * K1) / H + 16 * cB * Dp * θ + cB * (θ + 2 * x0) ≤ δ / 8 := by
  have hε : 0 < ε := by rw [hεdef]; positivity
  have hcB0 : 0 ≤ cB := by rw [hcB]; linarith
  have hKH : (2 * K2 + 6 * K1) / H ≤ 6 * δ / 1000 := by
    rw [div_le_iff₀ hH]
    rw [div_le_iff₀ hδ] at hHK
    nlinarith
  have hK2H : K2 / H ≤ δ / 1000 := by
    rw [div_le_iff₀ hH]
    rw [div_le_iff₀ hδ] at hHK
    nlinarith
  have hcx : cB * Dp * x0 ≤ δ / 2000 := by
    have hc1 : 0 < 1 + (B + μ + 1) := by linarith
    have hx0e : Dp * x0 = δ1 / (4000 * (1 + (B + μ + 1))) := by
      rw [hx0def]; field_simp
    rw [mul_assoc, hx0e, mul_div_assoc', div_le_iff₀ (by positivity)]
    have h1 : cB ≤ (1 + (B + μ + 1)) * (1 + ε) := by rw [hcB]; nlinarith
    have h2 : cB * δ1 ≤ (1 + (B + μ + 1)) * (1 + ε) * δ1 := mul_le_mul_of_nonneg_right h1 hδ1.le
    have h3 : (1 + ε) * δ1 ≤ δ + ε := by nlinarith
    have h4 : (1 + (B + μ + 1)) * ((1 + ε) * δ1) ≤ (1 + (B + μ + 1)) * (δ + ε) :=
      mul_le_mul_of_nonneg_left h3 hc1.le
    rw [hεdef] at h4
    nlinarith
  have hθ1 : cB * Dp * θ ≤ cB * Dp * x0 :=
    mul_le_mul_of_nonneg_left hθx (mul_nonneg hcB0 (by linarith))
  have hx1 : cB * x0 ≤ cB * Dp * x0 := by
    have := mul_le_mul_of_nonneg_left hDp (mul_nonneg hcB0 hx0.le); nlinarith
  have hθ2 : cB * θ ≤ cB * x0 := mul_le_mul_of_nonneg_left hθx hcB0
  have he2' : e2 = ε + K2 / H + 4 * (cB * Dp * θ) + 4 * (cB * Dp * x0) := by rw [he2def]; ring
  rw [he2']
  have : cB * (θ + 2 * x0) = cB * θ + 2 * (cB * x0) := by ring
  rw [this]
  rw [hεdef]
  nlinarith

theorem tail_point (δ c0 c1 μ W' ε cB H m o ℓ Su κ e2 lq Δ τl F al K2 kF B K1 ku Dp θ tv D : ℝ)
    (hH : H ≠ 0) (hκ : κ = μ - W') (he2 : e2 = ε + K2 / H + 4 * cB * Dp * (θ + tv)) (he2nn : 0 ≤ e2)
    (hP : δ * (c0 * (m - o) + c1 * o) + μ * m - cB * H * Su ≤ κ * ℓ + W' * m +
      (ε * ℓ + |κ| * (Δ + H) + W' * τl + ε * m + 2 * ε * F + 2 * ε * al + K2 * (ℓ / H + kF + 3) +
        B * (Δ + 2 * H + 1) + K1 * (2 * (kF + ku + 1) + 1) +
        cB * (H + 2 * al + H * (4 * Dp * (2 * kF * θ + ℓ / H * (θ + tv)))) + D * (B * (H + al))))
    (hℓlo : 3 / 2 * o - 3 / 2 ≤ ℓ) (hℓhi : ℓ ≤ 8 / 5 * o + 9 + lq) :
    (δ * (c1 - c0) - (if 0 ≤ κ then (8 / 5 : ℝ) else 3 / 2) * κ - 8 / 5 * e2) * o +
      (δ * c0 * m + μ * m - W' * m - κ * (if 0 ≤ κ then 9 + lq else -(3 / 2)) - e2 * (9 + lq) -
        (|κ| * (Δ + H) + W' * τl + ε * m + 2 * ε * F + 2 * ε * al + K2 * (kF + 3) +
          B * (Δ + 2 * H + 1) + K1 * (2 * (kF + ku + 1) + 1) +
          cB * (H + 2 * al + H * (4 * Dp * (2 * kF * θ))) + D * (B * (H + al)))) - cB * H * Su ≤ 0 := by
  rw [err_split ε ℓ κ Δ H W' τl m F al K2 kF B K1 ku cB Dp θ tv D hH, ← he2] at hP
  refine pointwise_lin δ c0 c1 μ W' cB H m o ℓ Su κ e2 _ _ _ lq hκ hP (kappa_lin κ ℓ o lq hℓlo hℓhi) ?_
  have := mul_le_mul_of_nonneg_left hℓhi he2nn
  linarith

section TailHpt

open Classical

variable {D : ℕ} (A0 A1 : Fin D → Fin D → WithTop ℝ) (α β : Fin D → WithTop ℝ) (e : List Bool)
  (hidem : supp A0 A1 (e ++ e) = supp A0 A1 e)
  (hmin : ∀ x : List Bool, ∃ a b : List Bool,
    supp A0 A1 (a ++ (e ++ x ++ e) ++ b) = supp A0 A1 e)

include hidem in
/-- The pointwise linear inequality of one parity tail `pre0 ++ y'`. -/
theorem tail_hpt (hnn : ∀ c i j, 0 ≤ digitMat A0 A1 c i j) (hfinW : ∀ w, wordValue A0 A1 α β w ≠ ⊤)
    (W' δ c0 c1 : ℝ) (hW' : 0 ≤ W')
    (hchain : ∀ n m : ℕ, 1 ≤ n → (∀ j < m, 2 ≤ collatzT^[j] n) →
      (wordValue A0 A1 α β (binTail n)).untopD 0 +
        W' * (((binTail (collatzT^[m] n)).length : ℝ) - (binTail n).length) +
        δ * (c0 * ((m : ℝ) - oddSteps n m) + c1 * oddSteps n m) ≤
        (wordValue A0 A1 α β (binTail (collatzT^[m] n))).untopD 0)
    (a τ0 wAbs : List Bool) (X0 : Fin D → Prop)
    (hτ0 : run (sstep A0 A1) (sup A0 A1 α []) τ0 = X0)
    (hX0max : ∀ Y, Recurrent (sstep A0 A1) Y → (∃ u, run (sstep A0 A1) (sup A0 A1 α []) u = Y) →
      muX A0 A1 β e [] hidem hmin (run (sstep A0 A1) Y a) ≤
        muX A0 A1 β e [] hidem hmin (run (sstep A0 A1) X0 a))
    (hwAbs : ∀ X, Recurrent (sstep A0 A1) (run (sstep A0 A1) X wAbs))
    (lam Dm : ℕ)
    (hmatch : ∀ (u w : List Bool) (F : ℕ), Dm ≤ F → lam ∣ F + w.length →
      2 ^ (F - Dm) ≤ ((wordsLen F).filter fun v =>
        run (sstep A0 A1) X0 (v ++ w ++ u ++ a) = run (sstep A0 A1) X0 (u ++ a)).card)
    (ε : ℝ) (hε : 0 < ε) (H1 : ℕ) (η1 K1 : ℝ) (hK1 : 0 ≤ K1)
    (hWL : ∀ (pre : List Bool) (Ps : List (List Bool)) (maxlen : ℕ), (∀ P ∈ Ps, P.length ≤ maxlen) →
      (((Ps.map (pieceBound A0 A1 e H1 η1
          (muX A0 A1 β e [] hidem hmin (sup A0 A1 α (pre ++ Ps.flatten))) ε K1)).sum -
        D * (entBound A0 A1 * maxlen) - K1 * (Ps.length + 1) : ℝ) : WithTop ℝ) ≤
        wordValue A0 A1 α β (pre ++ Ps.flatten ++ e ++ e ++ []))
    (H2 : ℕ) (η2 K2 : ℝ) (hK2 : 0 ≤ K2)
    (hWU : ∀ (pre : List Bool) (Ys : List (List Bool)) (q : Fin D),
      Occ A0 A1 e (sup A0 A1 α (pre ++ e ++ e ++ Ys.flatten)) q → Elig A0 A1 β e [] q →
      wordValue A0 A1 α β (pre ++ e ++ e ++ Ys.flatten ++ e ++ e ++ []) ≤
        ((K2 + entBound A0 A1 * pre.length +
          (Ys.map (pieceUB A0 A1 H2 η2 (compRate A0 A1 e hidem hmin q) ε K2)).sum : ℝ) : WithTop ℝ))
    (good : List Bool → Prop) (hg1 : ∀ P, good P → FairU H1 η1 P ∧ e <:+: P)
    (hg2 : ∀ P, good P → FairU H2 η2 P) (hgee : ∀ P, good P → e ++ e <:+: P)
    (hgw : ∀ P, good P → wAbs <:+: P)
    (H kΔ Δ o0 t Kp : ℕ) (hH1 : 1 ≤ H) (hDmk : Dm ≤ kΔ) (hΔk : Δ ≤ kΔ) (hlamH : lam ∣ H) (θ x0 : ℝ)
    (hθeq : (((wordsLen H).filter fun w => ¬ good w).card : ℝ) = θ * 2 ^ H)
    (hΔ : (10 + 4 * (numOf τ0 : ℝ)) / 2 ^ Δ ≤ x0) (hsm : 2 * θ + x0 ≤ 1 / 2 ^ Dm / 4)
    (ho0 : o0 = Δ + H + 2) (htK : t * H = (a ++ e ++ e).length + (o0 + Kp))
    (y' : List Bool) (hy' : y'.length = Kp)
    (μ κ cB e2 lq : ℝ) (hμ : μ = muX A0 A1 β e [] hidem hmin (run (sstep A0 A1) X0 a)) (hκ : κ = μ - W')
    (hcB : cB = entBound A0 A1 + μ + ε) (he2 : e2 = ε + K2 / H + 4 * cB * 2 ^ Dm * (θ + x0))
    (he2nn : 0 ≤ e2) (hlq : lq = (binTail (numOf τ0)).length) :
    (δ * (c1 - c0) - (if 0 ≤ κ then (8 / 5 : ℝ) else 3 / 2) * κ - 8 / 5 * e2) *
        (((L5354.ones (etaW (a ++ e ++ e)) + o0 : ℕ) + L5354.ones y' : ℕ) : ℝ) +
      (δ * c0 * ((t : ℝ) * H) + μ * ((t : ℝ) * H) - W' * ((t : ℝ) * H) -
        κ * (if 0 ≤ κ then 9 + lq else -(3 / 2)) - e2 * (9 + lq) -
        (|κ| * (Δ + H) + W' * τ0.length + ε * ((t : ℝ) * H) + 2 * ε * ((2 * t + kΔ : ℝ) * H) +
          2 * ε * a.length + K2 * ((2 * t + kΔ : ℝ) + 3) + entBound A0 A1 * (Δ + 2 * H + 1) +
          K1 * (2 * ((2 * t + kΔ : ℝ) + t + 1) + 1) +
          cB * (H + 2 * a.length + H * (4 * 2 ^ Dm * (2 * (2 * t + kΔ : ℝ) * θ))) +
          D * (entBound A0 A1 * (H + a.length)))) -
      cB * H * (∑ i ∈ Finset.range t, (if good (toBits H (resR (a ++ e ++ e)
        (List.replicate o0 true ++ y') / 2 ^ (a ++ e ++ e).length / 2 ^ (i * H))) then (0 : ℝ) else 1)) ≤ 0 := by
  set pre0 := List.replicate o0 true with hpre0
  have hpre0len : pre0.length = o0 := List.length_replicate
  have hm : t * H = (a ++ e ++ e).length + (pre0 ++ y').length := by
    have : (pre0 ++ y').length = o0 + Kp := by rw [List.length_append, hpre0len, hy']
    rw [this]; exact htK
  have hηlen : (etaW (a ++ e ++ e)).length = (a ++ e ++ e).length := by simp [etaW, parityWord_length]
  have hones : L5354.ones (etaW (a ++ e ++ e) ++ (pre0 ++ y')) =
      (L5354.ones (etaW (a ++ e ++ e)) + o0) + L5354.ones y' := by
    rw [L5354.ones_append, L5354.ones_append, hpre0, ones_replicate]; ring
  obtain ⟨o, hodef⟩ : ∃ o, o = L5354.ones (etaW (a ++ e ++ e) ++ (pre0 ++ y')) := ⟨_, rfl⟩
  have hoge : o0 ≤ o := by rw [hodef, hones]; omega
  have hole : o ≤ t * H := by
    have := ones_le_length (etaW (a ++ e ++ e) ++ (pre0 ++ y'))
    rw [← hodef] at this
    have h2 : (etaW (a ++ e ++ e) ++ (pre0 ++ y')).length = t * H := by
      rw [List.length_append, hm, hηlen]
    omega
  have hQt : 1 ≤ numOf τ0 := one_le_numOf τ0
  have hell := ell_bounds o (numOf τ0) hQt
  obtain ⟨ℓ, hℓdef⟩ : ∃ ℓ, ℓ = (binTail (3 ^ o * numOf τ0)).length := ⟨_, rfl⟩
  rw [← hℓdef] at hell
  have hkb : Δ + H ≤ ℓ := by
    have h1 : ((Δ + H : ℕ) : ℝ) ≤ ℓ := by
      have : ((o0 : ℕ) : ℝ) ≤ o := by exact_mod_cast hoge
      rw [ho0] at this
      push_cast at this ⊢
      linarith [hell.1]
    exact_mod_cast h1
  obtain ⟨b, hbdef⟩ : ∃ b, b = (ℓ - Δ) / H * H := ⟨_, rfl⟩
  have hbl : b + Δ ≤ ℓ := by
    have : b ≤ ℓ - Δ := by rw [hbdef]; exact Nat.div_mul_le_self _ _
    omega
  have h3F : 3 ^ o * 2 ^ kΔ ≤ 2 ^ ((2 * t + kΔ) * H) := by
    calc 3 ^ o * 2 ^ kΔ ≤ 4 ^ (t * H) * 2 ^ kΔ :=
          Nat.mul_le_mul_right _ (le_trans (Nat.pow_le_pow_left (by norm_num) _)
            (Nat.pow_le_pow_right (by norm_num) hole))
      _ = 2 ^ (2 * (t * H) + kΔ) := by
            rw [pow_add]; congr 1
            rw [show (4 : ℕ) = 2 ^ 2 by norm_num, ← pow_mul]
      _ ≤ 2 ^ ((2 * t + kΔ) * H) := Nat.pow_le_pow_right (by norm_num) (by
          have : kΔ ≤ kΔ * H := Nat.le_mul_of_pos_right _ hH1
          nlinarith)
  have hb : 2 ^ b * 2 ^ Δ ≤ 3 ^ o * numOf τ0 := by
    rw [← pow_add]
    have h1 := (pow_binTail_le (Nat.one_le_iff_ne_zero.mpr (by positivity) : 1 ≤ 3 ^ o * numOf τ0)).1
    rw [← hℓdef] at h1
    exact le_trans (Nat.pow_le_pow_right (by norm_num) hbl) h1
  have hΔo : 2 ^ Δ ≤ 3 ^ o :=
    le_trans (Nat.pow_le_pow_left (by norm_num) _) (Nat.pow_le_pow_right (by norm_num) (by omega))
  have htv := le_trans (htv_bound o (numOf τ0) ((2 * t + kΔ) * H) b Δ kΔ h3F hb hΔo (by omega))
    (mul_le_mul_of_nonneg_right hΔ (by positivity))
  rw [hℓdef, hodef] at hkb
  rw [hbdef, hℓdef, hodef] at htv
  have ht1 : 1 ≤ t := by
    rcases Nat.eq_zero_or_pos t with h | h
    · rw [h, zero_mul] at htK; omega
    · exact h
  have hP := per_tail A0 A1 α β e hidem hmin hnn hfinW W' δ c0 c1 hW' hchain a τ0 wAbs X0 hτ0
    hX0max hwAbs lam Dm hmatch ε hε H1 η1 K1 hK1 hWL H2 η2 K2 hK2 hWU good hg1 hg2 hgee hgw
    H (2 * t + kΔ) t Δ hH1 (by omega) (by nlinarith) θ hθeq (pre0 ++ y') hm
    (Dvd.dvd.add (Dvd.dvd.mul_left hlamH _) (Dvd.dvd.mul_left hlamH _)) x0 hkb htv hsm
  dsimp only at hP
  rw [← hodef, ← hℓdef, ← hμ, ← hcB, ← hκ] at hP
  push_cast at hP
  have hHne : (H : ℝ) ≠ 0 := by exact_mod_cast (show H ≠ 0 by omega)
  have hlo : 3 / 2 * (o : ℝ) - 3 / 2 ≤ ℓ := hell.1
  have hhi : (ℓ : ℝ) ≤ 8 / 5 * o + 9 + lq := by rw [hlq]; exact hell.2
  have hT := tail_point δ c0 c1 μ W' ε cB H ((t : ℝ) * H) o ℓ _ κ e2 lq Δ τ0.length
    ((2 * t + kΔ : ℝ) * H) a.length K2 (2 * t + kΔ : ℝ) (entBound A0 A1) K1 t (2 ^ Dm) θ x0 D
    hHne hκ he2 he2nn hP hlo hhi
  have hoeq : (((L5354.ones (etaW (a ++ e ++ e)) + o0 : ℕ) + L5354.ones y' : ℕ) : ℝ) = o := by
    rw [hodef, hones]
  rw [hoeq]
  linarith

end TailHpt

theorem x0_small (θ x0 δ1 c : ℝ) (Dm : ℕ) (hθx : θ ≤ x0) (hx0def : x0 = δ1 / (4000 * (1 + c) * 2 ^ Dm))
    (hδ1 : 0 < δ1) (hδ11 : δ1 ≤ 1) (hc : 0 ≤ c) : 2 * θ + x0 ≤ 1 / 2 ^ Dm / 4 := by
  have h2 : (0 : ℝ) < 2 ^ Dm := by positivity
  have h1 : x0 ≤ 1 / (4000 * 2 ^ Dm) := by
    rw [hx0def, div_le_div_iff₀ (by positivity) (by positivity)]
    nlinarith
  have h3 : 1 / (4000 * (2 : ℝ) ^ Dm) * 3 ≤ 1 / 2 ^ Dm / 4 := by
    rw [div_div]; field_simp; norm_num
  linarith

set_option maxHeartbeats 1600000 in
open Classical in
/-- Section 5, the contradiction for the negated automaton: a min-plus
value with nonnegative digit weights, finite on every word, cannot rise
along every segment by the length correction and a uniform drop. -/
theorem minplus_main {D : ℕ} (A0 A1 : Fin D → Fin D → WithTop ℝ) (α β : Fin D → WithTop ℝ)
    (hnn : ∀ c i j, 0 ≤ digitMat A0 A1 c i j) (hfinW : ∀ w, wordValue A0 A1 α β w ≠ ⊤)
    (W' δ c0 c1 : ℝ) (hW' : 0 ≤ W') (hδ : 0 < δ) (hc0 : 0 ≤ c0) (hc1 : 0 ≤ c1) (hc : 1 ≤ c0 + c1)
    (hchain : ∀ n m : ℕ, 1 ≤ n → (∀ j < m, 2 ≤ collatzT^[j] n) →
      (wordValue A0 A1 α β (binTail n)).untopD 0 +
        W' * (((binTail (collatzT^[m] n)).length : ℝ) - (binTail n).length) +
        δ * (c0 * ((m : ℝ) - oddSteps n m) + c1 * oddSteps n m) ≤
        (wordValue A0 A1 α β (binTail (collatzT^[m] n))).untopD 0) : False := by
  obtain ⟨e, he, hidem, hmin⟩ := exists_minimal_idempotent (supp A0 A1) (supp_mul A0 A1)
  obtain ⟨NA, a, hal, X0, hrec, ⟨τ0, hτ0⟩, hX0max⟩ := choose_X0_max A0 A1 α β e [] hidem hmin
  obtain ⟨wAbs, hwAbs⟩ := exists_absorbing A0 A1
  obtain ⟨lam, Dm, hlam1, hmatch⟩ := support_matching' (sstep A0 A1) hrec (hal X0)
  set μ := muX A0 A1 β e [] hidem hmin (run (sstep A0 A1) X0 a) with hμdef
  have hμ0 : 0 ≤ μ := muX_nonneg A0 A1 β e [] hidem hmin hnn _
  set κ := μ - W' with hκdef
  set B := entBound A0 A1 with hBdef
  have hB : 0 ≤ B := entBound_nonneg A0 A1
  set σ := a ++ e ++ e with hσdef
  set s := σ.length with hsdef
  set Qt := numOf τ0 with hQtdef
  have hQt : 1 ≤ Qt := one_le_numOf τ0
  set lq := (binTail Qt).length with hlqdef
  set p : ℝ := if 0 ≤ κ then 1 / 2 else 3 / 4 with hpdef
  have hp0 : 0 < p := by rw [hpdef]; split_ifs <;> norm_num
  have hp1 : p < 1 := by rw [hpdef]; split_ifs <;> norm_num
  -- the rate tolerance
  set ε : ℝ := δ / 200 with hεdef
  have hε : 0 < ε := by positivity
  obtain ⟨H1, -, η1, hη1, K1, hK1, hWL⟩ := word_lower_of_path A0 A1 α β e [] hidem hmin 0
    (fun i j _ _ w x hx => by
      have := ent_nonneg A0 A1 hnn w i j; rw [hx] at this; simpa using this) he ε hε
  obtain ⟨H2, -, η2, hη2, K2, hK2, hWU⟩ := word_upper A0 A1 α β e [] hidem hmin ε hε
  -- the good blocks
  set Hc := H1 + H2 + 2 * e.length + wAbs.length + 1 with hHcdef
  set ηc : ℝ := min (min η1 η2) (1 / 2 ^ (Hc + 2)) with hηcdef
  have hηc : 0 < ηc := lt_min (lt_min hη1 hη2) (by positivity)
  have hηc1 : ηc < 1 / 2 ^ (Hc + 1) := by
    refine lt_of_le_of_lt (min_le_right _ _) ?_
    exact one_div_lt_one_div_of_lt (by positivity) (pow_lt_pow_right₀ (by norm_num) (by omega))
  obtain ⟨good, hgooddef⟩ : ∃ g : List Bool → Prop, g = fun P => FairU Hc ηc P ∧ 2 * Hc ≤ P.length :=
    ⟨_, rfl⟩
  have hgd : ∀ P, good P → FairU Hc ηc P ∧ 2 * Hc ≤ P.length := fun P hP => by
    rw [hgooddef] at hP; exact hP
  have hinf : ∀ P q, good P → 1 ≤ q.length → q.length ≤ Hc → q <:+: P := fun P q hP h1 h2 =>
    infix_of_fairU (hgd P hP).1 h1 h2 hηc1 (hgd P hP).2
  have hg1 : ∀ P, good P → FairU H1 η1 P ∧ e <:+: P := fun P hP =>
    ⟨fairU_mono' (hgd P hP).1 (by omega) (le_trans (min_le_left _ _) (min_le_left _ _)),
      hinf P e hP (List.length_pos_iff.mpr he) (by omega)⟩
  have hg2 : ∀ P, good P → FairU H2 η2 P := fun P hP =>
    fairU_mono' (hgd P hP).1 (by omega) (le_trans (min_le_left _ _) (min_le_right _ _))
  have hgee : ∀ P, good P → e ++ e <:+: P := fun P hP =>
    hinf P (e ++ e) hP (by simp; have := List.length_pos_iff.mpr he; omega) (by simp; omega)
  have hgw : ∀ P, good P → wAbs <:+: P := by
    intro P hP
    rcases Nat.eq_zero_or_pos wAbs.length with h0 | h0
    · rw [List.length_eq_zero_iff.mp h0]; exact List.nil_infix
    · exact hinf P wAbs hP h0 (by omega)
  -- the smallness targets
  set cB1 := B + μ + 1 with hcB1def
  have hcB1 : 0 ≤ cB1 := by positivity
  set δ1 := min δ 1 with hδ1def
  have hδ1 : 0 < δ1 := lt_min hδ (by norm_num)
  have hδ1δ : δ1 ≤ δ := min_le_left _ _
  have hδ11 : δ1 ≤ 1 := min_le_right _ _
  set x0 : ℝ := δ1 / (4000 * (1 + cB1) * 2 ^ Dm) with hx0def
  have hx0 : 0 < x0 := by positivity
  obtain ⟨N0, hN0⟩ := fairU_typical Hc ηc hηc x0 hx0
  -- the block length, a multiple of `lam`
  obtain ⟨Hk, hHk⟩ := exists_nat_gt (1000 * (K1 + K2 + 1) / δ)
  set H := lam * (N0 + 2 * Hc + s + Hk + 1) with hHdef
  have hHge : N0 + 2 * Hc + s + Hk + 1 ≤ H := Nat.le_mul_of_pos_left _ (by omega)
  have hH1 : 1 ≤ H := by omega
  have hHK : 1000 * (K1 + K2 + 1) / δ ≤ H := by
    have : (Hk : ℝ) ≤ H := by exact_mod_cast (show Hk ≤ H by omega)
    linarith
  obtain ⟨θ, hθdef⟩ : ∃ θ : ℝ, θ = (((wordsLen H).filter fun w => ¬ good w).card : ℝ) / 2 ^ H :=
    ⟨_, rfl⟩
  have hθeq : (((wordsLen H).filter fun w => ¬ good w).card : ℝ) = θ * 2 ^ H := by
    rw [hθdef, div_mul_cancel₀ _ (by positivity)]
  have hθ0 : 0 ≤ θ := by rw [hθdef]; positivity
  have hθx : θ ≤ x0 := by
    have h1 := hN0 H (by omega)
    have hsub : ((wordsLen H).filter fun w => ¬ good w) ⊆ (wordsLen H).filter fun w => ¬ FairU Hc ηc w := by
      intro w hw
      obtain ⟨hwl, hng⟩ := Finset.mem_filter.mp hw
      refine Finset.mem_filter.mpr ⟨hwl, fun hf => hng ?_⟩
      rw [hgooddef]
      exact ⟨hf, by rw [(mem_wordsLen _ _).mp hwl]; omega⟩
    have h2 : (((wordsLen H).filter fun w => ¬ good w).card : ℝ) ≤ x0 * 2 ^ H :=
      le_trans (by exact_mod_cast Finset.card_le_card hsub) h1
    rw [hθdef, div_le_iff₀ (by positivity)]; exact h2
  -- the shift `Δ` of the endpoint's top part
  obtain ⟨Δ, hΔ⟩ : ∃ Δ : ℕ, (10 + 4 * (Qt : ℝ)) / 2 ^ Δ ≤ x0 := by
    obtain ⟨Δ, hΔ⟩ := exists_nat_gt ((10 + 4 * (Qt : ℝ)) / x0)
    refine ⟨Δ, ?_⟩
    rw [div_le_iff₀ (by positivity)]
    have h1 : (Δ : ℝ) ≤ 2 ^ Δ := by exact_mod_cast (Nat.lt_two_pow_self).le
    rw [div_lt_iff₀ hx0] at hΔ
    nlinarith
  set kΔ := Δ + Dm with hkΔdef
  set o0 := Δ + H + 2 with ho0def
  set pre0 := List.replicate o0 true with hpre0def
  -- the threshold of L5354 for blocks of length `H`
  obtain ⟨J0, hJ0⟩ : ∃ J0 : ℕ, ∀ j, J0 ≤ j → L5354.blockTV p (etaW σ ++ pre0) H j ≤ x0 := by
    have ht := (L5354.claim).2 p hp0 hp1 (etaW σ ++ pre0) H hH1
    rw [Metric.tendsto_atTop] at ht
    obtain ⟨J0, hJ⟩ := ht x0 hx0
    refine ⟨J0, fun j hj => ?_⟩
    have := hJ j hj
    rw [Real.dist_eq, sub_zero] at this
    exact le_trans (le_abs_self _) this.le
  -- the linearization constants
  set L1 : ℝ := if 0 ≤ κ then 8 / 5 else 3 / 2 with hL1def
  set L0 : ℝ := if 0 ≤ κ then 9 + (lq : ℝ) else -(3 / 2) with hL0def
  obtain ⟨cB, hcBdef⟩ : ∃ x : ℝ, x = B + μ + ε := ⟨_, rfl⟩
  have hHpos : (0 : ℝ) < H := by exact_mod_cast hH1
  have hcB0 : 0 ≤ cB := by rw [hcBdef]; exact add_nonneg (add_nonneg hB hμ0) hε.le
  have hDp : (1 : ℝ) ≤ 2 ^ Dm := one_le_pow₀ (by norm_num)
  obtain ⟨e2, he2def⟩ : ∃ x : ℝ, x = ε + K2 / H + 4 * cB * (2 ^ Dm : ℝ) * (θ + x0) := ⟨_, rfl⟩
  have he2 : 0 ≤ e2 := by
    rw [he2def]
    have h1 : 0 ≤ K2 / H := div_nonneg hK2 hHpos.le
    have h2 : 0 ≤ 4 * cB * (2 ^ Dm : ℝ) * (θ + x0) :=
      mul_nonneg (mul_nonneg (mul_nonneg (by norm_num) hcB0) (by linarith)) (by linarith)
    linarith
  set oη := L5354.ones (etaW σ) with hoηdef
  have hηlen : (etaW σ).length = s := by simp [etaW, parityWord_length, s]
  have hoη : oη ≤ s := hηlen ▸ ones_le_length _
  set t0 := s + o0 + 1 with ht0def
  let R0 : ℕ → ℝ := fun t => |κ| * (Δ + H) + W' * τ0.length + ε * ((t : ℝ) * H) +
    2 * ε * ((2 * t + kΔ : ℝ) * H) + 2 * ε * a.length + K2 * ((2 * t + kΔ : ℝ) + 3) +
    B * (Δ + 2 * H + 1) + K1 * (2 * ((2 * t + kΔ : ℝ) + t + 1) + 1) +
    cB * (H + 2 * a.length + H * (4 * (2 ^ Dm : ℝ) * (2 * (2 * t + kΔ : ℝ) * θ))) + D * (B * (H + a.length))
  let f : ℕ → ℝ := fun t => (δ * (c1 - c0) - L1 * κ - 8 / 5 * e2) *
      ((oη + o0 : ℕ) + p * ((t : ℝ) * H - (s + o0))) +
    (δ * c0 * ((t : ℝ) * H) + μ * ((t : ℝ) * H) - W' * ((t : ℝ) * H) - κ * L0 - e2 * (9 + lq) - R0 t) -
      cB * H * (t * (θ + 2 * x0) + (J0 + o0 + 1))
  have hsm : 2 * θ + x0 ≤ 1 / 2 ^ Dm / 4 := x0_small θ x0 δ1 cB1 Dm hθx hx0def hδ1 hδ11 (by
    rw [hcB1def]; linarith)
  have hf : ∀ T, f (t0 + T) ≤ 0 := by
    intro T
    obtain ⟨t, htdef⟩ : ∃ t, t = t0 + T := ⟨_, rfl⟩
    rw [← htdef]
    have htH : s + o0 + 1 ≤ t * H := by
      have : t ≤ t * H := Nat.le_mul_of_pos_right _ hH1
      omega
    obtain ⟨Kp, hKpdef⟩ : ∃ Kp, Kp = t * H - (s + o0) := ⟨_, rfl⟩
    have hKpR : (Kp : ℝ) = t * H - (s + o0) := by
      rw [hKpdef, Nat.cast_sub (by omega)]; push_cast; ring
    have hlamH : lam ∣ H := Dvd.intro _ rfl
    have hpt : ∀ y' : List Bool, y'.length = Kp →
        (δ * (c1 - c0) - L1 * κ - 8 / 5 * e2) * (((oη + o0 : ℕ) + L5354.ones y' : ℕ) : ℝ) +
          (δ * c0 * ((t : ℝ) * H) + μ * ((t : ℝ) * H) - W' * ((t : ℝ) * H) - κ * L0 - e2 * (9 + lq) -
            R0 t) -
          cB * H * (∑ i ∈ Finset.range t, (if good (toBits H (resR σ (pre0 ++ y') / 2 ^ σ.length /
            2 ^ (i * H))) then (0 : ℝ) else 1)) ≤ 0 := by
      intro y' hy'
      have hsσ : s = (a ++ e ++ e).length := rfl
      exact tail_hpt A0 A1 α β e hidem hmin hnn hfinW W' δ c0 c1 hW' hchain a τ0 wAbs X0 hτ0 hX0max
        hwAbs lam Dm hmatch ε hε H1 η1 K1 hK1 hWL H2 η2 K2 hK2 hWU good hg1 hg2 hgee hgw H kΔ Δ o0 t Kp
        hH1 (by omega) (by omega) hlamH θ x0 hθeq hΔ hsm ho0def (by omega) y' hy' μ κ cB e2 lq hμdef
        hκdef hcBdef he2def he2 (by rw [hlqdef])
    have hpre0len : pre0.length = o0 := List.length_replicate
    have hmK : t * H = s + (pre0.length + Kp) := by rw [hpre0len]; omega
    have hθle : (((wordsLen H).filter fun w => ¬ good w).card : ℝ) ≤ θ * 2 ^ H := le_of_eq hθeq
    have hSu := ex_Su_le p hp0.le hp1.le σ pre0 Kp H t hH1 (by omega) hmK good θ x0 hθ0 hx0.le hθle J0 hJ0
    have hlin := ex_lin p hp0.le hp1.le Kp (oη + o0) (δ * (c1 - c0) - L1 * κ - 8 / 5 * e2)
      (δ * c0 * ((t : ℝ) * H) + μ * ((t : ℝ) * H) - W' * ((t : ℝ) * H) - κ * L0 - e2 * (9 + lq) - R0 t)
      (cB * H) _ (mul_nonneg hcB0 hHpos.le) _ hSu hpt
    rw [hpre0len, hKpR] at hlin
    show (δ * (c1 - c0) - L1 * κ - 8 / 5 * e2) * ((oη + o0 : ℕ) + p * ((t : ℝ) * H - (s + o0))) +
      (δ * c0 * ((t : ℝ) * H) + μ * ((t : ℝ) * H) - W' * ((t : ℝ) * H) - κ * L0 - e2 * (9 + lq) - R0 t) -
        cB * H * (t * (θ + 2 * x0) + (J0 + o0 + 1)) ≤ 0
    convert hlin using 4
  refine affine_contra f t0 hf (fun T => ?_) ?_
  · simp only [f, R0]; push_cast; ring
  · have hsl : f (t0 + 1) - f t0 = H * ((δ * (c1 - c0) - L1 * κ - 8 / 5 * e2) * p + δ * c0 + κ - 5 * ε -
        16 * cB * (2 ^ Dm : ℝ) * θ - cB * (θ + 2 * x0)) - 2 * K2 - 6 * K1 := by
      simp only [f, R0]; push_cast; ring
    rw [hsl]
    refine slope_pos δ c0 c1 κ e2 ε cB θ x0 K1 K2 H (2 ^ Dm : ℝ) hδ hc0 hc1 hc he2 hHpos ?_
    exact smallness δ ε K1 K2 H B μ cB (2 ^ Dm : ℝ) θ x0 δ1 e2 hδ hεdef hHpos hHK hK1 hK2 hB hμ0 hcBdef hDp hθ0 hθx
      hx0 (by rw [hx0def, hcB1def]) hδ1 hδ1δ hδ11 he2def

/-! ## The scalar obstruction -/

theorem one_le_collatzT {x : ℕ} (hx : 2 ≤ x) : 1 ≤ collatzT x := by
  rcases Nat.mod_two_eq_zero_or_one x with h | h
  · rw [collatzT_of_even h]; omega
  · rw [collatzT_of_odd h]; omega

theorem one_le_iterate {n : ℕ} (hn : 1 ≤ n) : ∀ m : ℕ, (∀ j < m, 2 ≤ collatzT^[j] n) →
    1 ≤ collatzT^[m] n := by
  intro m hm
  cases m with
  | zero => exact hn
  | succ m =>
    rw [Function.iterate_succ_apply']
    exact one_le_collatzT (hm m (by omega))

/-- The scalar obstruction for a set `E` whose drop count along a segment is
`c0` times its even steps plus `c1` times its odd steps. -/
theorem scalar_of_counts {d : ℕ} (A : ArcticAutomaton d) (hfin : ∀ n : ℕ, 1 ≤ n → A.value n ≠ ⊥)
    (E : Set ℕ) (δ : ℝ) (hδ : 0 < δ) (c0 c1 : ℝ) (hc0 : 0 ≤ c0) (hc1 : 0 ≤ c1) (hc : 1 ≤ c0 + c1)
    (hcnt : ∀ n m : ℕ, (∀ j < m, 2 ≤ collatzT^[j] n) →
      ∑ j ∈ Finset.range m, E.indicator (fun _ => δ) (collatzT^[j] n) =
        δ * (c0 * ((m : ℝ) - oddSteps n m) + c1 * oddSteps n m))
    (hU : UniformDrop A.value E δ) : False := by
  have hW : 0 ≤ wbound A := by unfold wbound; positivity
  refine minplus_main (mpMat A false) (mpMat A true) (mpInit A) (mpFin A) (digitMat_mp_nonneg A)
    (wordValue_mp_ne_top A hfin) (wbound A) δ c0 c1 hW hδ hc0 hc1 hc ?_
  intro n m hn hseg
  have hch := drop_chain hU n m hseg
  rw [hcnt n m hseg] at hch
  obtain ⟨g1, hg1⟩ := WithBot.ne_bot_iff_exists.mp (hfin n hn)
  obtain ⟨g2, hg2⟩ := WithBot.ne_bot_iff_exists.mp (hfin _ (one_le_iterate hn m hseg))
  rw [← hg1, ← hg2, ← WithBot.coe_add, WithBot.coe_le_coe] at hch
  rw [wordValue_mp_binTail A n g1 hg1.symm, wordValue_mp_binTail A _ g2 hg2.symm]
  simp only [WithTop.untopD_coe]
  linarith

theorem scalarObstruction_holds : scalarObstruction := by
  intro d A hfin E hE ⟨δ, hδ, hU⟩
  rcases hE with rfl | rfl | rfl
  · exact scalar_of_counts A hfin _ δ hδ 1 0 (by norm_num) le_rfl (by norm_num)
      (fun n m hseg => by rw [sum_indicator_evenSet δ n m hseg]; ring) hU
  · exact scalar_of_counts A hfin _ δ hδ 0 1 le_rfl (by norm_num) (by norm_num)
      (fun n m hseg => by rw [sum_indicator_oddSet δ n m hseg]; ring) hU
  · exact scalar_of_counts A hfin _ δ hδ 1 1 (by norm_num) (by norm_num) (by norm_num)
      (fun n m hseg => by rw [sum_indicator_allSet δ n m hseg]; ring) hU

/-! ## Binary words below the leading 1 -/

theorem bits_two_mul_add (k : ℕ) (b : Bool) (hk : k ≠ 0) :
    Nat.bits (2 * k + b.toNat) = b :: Nat.bits k := by
  have := Nat.bits_append_bit k b (fun h => absurd h hk)
  simpa [Nat.bit_val] using this

theorem bits_ne_nil {k : ℕ} (hk : k ≠ 0) : Nat.bits k ≠ [] := by
  have hb : k = 2 * (k / 2) + (decide (k % 2 = 1)).toNat := by
    rcases Nat.mod_two_eq_zero_or_one k with h | h <;> simp [h] <;> omega
  have hz : k / 2 = 0 → decide (k % 2 = 1) = true := by
    intro h; simp; omega
  have := Nat.bits_append_bit (k / 2) (decide (k % 2 = 1)) hz
  rw [Nat.bit_val, ← hb] at this
  rw [this]; simp

theorem binTail_two_mul_add (k : ℕ) (b : Bool) (hk : k ≠ 0) :
    binTail (2 * k + b.toNat) = binTail k ++ [b] := by
  unfold binTail
  rw [bits_two_mul_add k b hk, List.reverse_cons]
  obtain ⟨x, l, hl⟩ : ∃ x l, (Nat.bits k).reverse = x :: l := by
    cases h : (Nat.bits k).reverse with
    | nil => exact absurd (List.reverse_eq_nil_iff.mp h) (bits_ne_nil hk)
    | cons x l => exact ⟨x, l, rfl⟩
  rw [hl]; rfl

theorem binTail_one : binTail 1 = [] := by
  decide

/-! ## Mixed values of digit words -/

/-- One digit of the mixed reading: `f(x) = 2x`, `t(x) = 2x + 1`,
`d(x) = 3x + d`. -/
def digitStep (a : ℕ) : Digit → ℕ
  | Digit.f => 2 * a
  | Digit.t => 2 * a + 1
  | Digit.zero => 3 * a
  | Digit.one => 3 * a + 1
  | Digit.two => 3 * a + 2

/-- The mixed value of a digit word read from left to right from `a`. -/
def mval (a : ℕ) (u : List Digit) : ℕ :=
  u.foldl digitStep a

theorem mval_append (a : ℕ) (u v : List Digit) : mval a (u ++ v) = mval (mval a u) v := by
  simp [mval, List.foldl_append]

/-- A binary digit as a letter. -/
def bd (b : Bool) : Digit :=
  if b then Digit.t else Digit.f

/-- A ternary digit as a letter. -/
def tern : Fin 3 → Digit
  | 0 => Digit.zero
  | 1 => Digit.one
  | 2 => Digit.two

theorem canonical_eq (n : ℕ) : canonical n = (binTail n).map bd := rfl

theorem mval_bd (a : ℕ) (b : Bool) : mval a [bd b] = 2 * a + b.toNat := by
  cases b <;> simp [mval, bd, digitStep]

theorem one_le_mval_binary (v : List Bool) : 1 ≤ mval 1 (v.map bd) := by
  induction v using List.reverseRecOn with
  | nil => simp [mval]
  | append_singleton v b ih =>
    rw [List.map_append, mval_append, List.map_singleton, mval_bd]; omega

theorem binTail_mval (v : List Bool) : binTail (mval 1 (v.map bd)) = v := by
  induction v using List.reverseRecOn with
  | nil => simp [mval, binTail_one]
  | append_singleton v b ih =>
    rw [List.map_append, mval_append, List.map_singleton, mval_bd,
      binTail_two_mul_add _ _ (by have := one_le_mval_binary v; omega), ih]

theorem mval_canonical (n : ℕ) (hn : 1 ≤ n) : mval 1 (canonical n) = n := by
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    rcases Nat.lt_or_ge n 2 with h | h
    · obtain rfl : n = 1 := by omega
      simp [canonical, binTail_one, mval]
    · have hk : n / 2 ≠ 0 := by omega
      have hn' : n = 2 * (n / 2) + (decide (n % 2 = 1)).toNat := by
        rcases Nat.mod_two_eq_zero_or_one n with h | h <;> simp [h] <;> omega
      rw [canonical_eq, hn', binTail_two_mul_add _ _ hk, List.map_append, mval_append,
        List.map_singleton, mval_bd, ← canonical_eq, ih (n / 2) (by omega) (by omega)]

theorem canonical_mval (v : List Bool) : canonical (mval 1 (v.map bd)) = v.map bd := by
  rw [canonical_eq, binTail_mval]

/-! ## The A and B rules -/

theorem ruleA_step (b : Bool) (e : Fin 3) : ∃ (e' : Fin 3) (b' : Bool),
    IsRuleA [bd b, tern e] [tern e', bd b'] ∧
      ∀ a, mval a [bd b, tern e] = mval a [tern e', bd b'] := by
  cases b <;> fin_cases e
  · exact ⟨0, false, IsRuleA.f0, fun a => by simp [mval, bd, tern, digitStep]; ring⟩
  · exact ⟨0, true, IsRuleA.f1, fun a => by simp [mval, bd, tern, digitStep]; ring⟩
  · exact ⟨1, false, IsRuleA.f2, fun a => by simp [mval, bd, tern, digitStep]; ring⟩
  · exact ⟨1, true, IsRuleA.t0, fun a => by simp [mval, bd, tern, digitStep]; ring⟩
  · exact ⟨2, false, IsRuleA.t1, fun a => by simp [mval, bd, tern, digitStep]; ring⟩
  · exact ⟨2, true, IsRuleA.t2, fun a => by simp [mval, bd, tern, digitStep]; ring⟩

theorem ruleB_step (e : Fin 3) : ∃ v : List Bool,
    IsRuleB [tern e] (v.map bd) ∧ mval 1 [tern e] = mval 1 (v.map bd) := by
  fin_cases e
  · exact ⟨[true], IsRuleB.zero, by simp [mval, bd, tern, digitStep]⟩
  · exact ⟨[false, false], IsRuleB.one, by simp [mval, bd, tern, digitStep]⟩
  · exact ⟨[false, true], IsRuleB.two, by simp [mval, bd, tern, digitStep]⟩

/-- Pushing a ternary digit left through a binary word with A rules keeps
the mixed value and weakly lowers the interpretation in every right
context. -/
theorem push {d : ℕ} (I : ArcticInterpretation d) (hI : AuxWeak I) (w : List Bool) :
    ∀ e : Fin 3, ∃ (e' : Fin 3) (w' : List Bool),
      (∀ a, mval a (w.map bd ++ [tern e]) = mval a (tern e' :: w'.map bd)) ∧
      ∀ s, I.val (tern e' :: w'.map bd ++ s) ≤ I.val (w.map bd ++ [tern e] ++ s) := by
  induction w using List.reverseRecOn with
  | nil => intro e; exact ⟨e, [], fun a => rfl, fun s => le_rfl⟩
  | append_singleton w0 b ih =>
    intro e
    obtain ⟨e1, b1, hA, hv⟩ := ruleA_step b e
    obtain ⟨e2, w2, hv2, hle2⟩ := ih e1
    refine ⟨e2, w2 ++ [b1], fun a => ?_, fun s => ?_⟩
    · calc mval a ((w0 ++ [b]).map bd ++ [tern e])
          = mval (mval a (w0.map bd)) [bd b, tern e] := by
            rw [List.map_append, List.append_assoc, mval_append]; rfl
        _ = mval (mval a (w0.map bd)) [tern e1, bd b1] := hv _
        _ = mval (mval a (w0.map bd ++ [tern e1])) [bd b1] := by
            rw [mval_append a, ← mval_append (mval a _) [tern e1] [bd b1]]; rfl
        _ = mval (mval a (tern e2 :: w2.map bd)) [bd b1] := by rw [hv2]
        _ = mval a (tern e2 :: (w2 ++ [b1]).map bd) := by
            rw [← mval_append, List.map_append]; rfl
    · calc I.val (tern e2 :: (w2 ++ [b1]).map bd ++ s)
          = I.val (tern e2 :: w2.map bd ++ ([bd b1] ++ s)) := by simp
        _ ≤ I.val (w0.map bd ++ [tern e1] ++ ([bd b1] ++ s)) := hle2 _
        _ = I.val (w0.map bd ++ [tern e1, bd b1] ++ s) := by simp
        _ ≤ I.val (w0.map bd ++ [bd b, tern e] ++ s) := hI.1 _ _ hA _ _
        _ = I.val ((w0 ++ [b]).map bd ++ [tern e] ++ s) := by simp

/-- The odd transfer: `canonical m ++ [two]` reaches `canonical (3m + 2)`
through A and B rules, weakly lowering the interpretation. -/
theorem odd_transfer {d : ℕ} (I : ArcticInterpretation d) (hI : AuxWeak I) (m : ℕ)
    (hm : 1 ≤ m) : I.val (canonical (3 * m + 2)) ≤ I.val (canonical m ++ [Digit.two]) := by
  obtain ⟨e', w', hv, hle⟩ := push I hI (binTail m) 2
  obtain ⟨v, hB, hvB⟩ := ruleB_step e'
  have hval : mval 1 ((v ++ w').map bd) = 3 * m + 2 := by
    rw [List.map_append, mval_append, ← hvB, ← mval_append]
    have := hv 1
    simp only [List.singleton_append] at this ⊢
    rw [← this, mval_append, ← canonical_eq, mval_canonical m hm]
    rfl
  have hc : canonical (3 * m + 2) = v.map bd ++ w'.map bd := by
    rw [← hval, canonical_mval, List.map_append]
  calc I.val (canonical (3 * m + 2)) = I.val (v.map bd ++ w'.map bd) := by rw [hc]
    _ ≤ I.val ([tern e'] ++ w'.map bd) := hI.2 _ _ hB _
    _ ≤ I.val ((binTail m).map bd ++ [tern 2] ++ []) := by simpa using hle []
    _ = I.val (canonical m ++ [Digit.two]) := by simp [canonical_eq, tern]

/-! ## From an interpretation to a scalar automaton -/

/-- The scalar automaton of an interpretation: `L`'s vector, the maps of
`f` and `t`, and the first row of `R`'s map. -/
def toAutomaton {d : ℕ} (I : ArcticInterpretation d) : ArcticAutomaton (d + 1) where
  init := I.lvec
  mat b := I.mat (bd b)
  cst b := I.cst (bd b)
  out := I.matR 0
  out0 := I.cstR 0

theorem toAutomaton_value {d : ℕ} (I : ArcticInterpretation d) (n : ℕ) :
    (toAutomaton I).value n = I.val (canonical n) := by
  simp only [ArcticAutomaton.value, ArcticAutomaton.run, ArcticInterpretation.val,
    canonical_eq, List.foldl_map]
  rfl

theorem collatzT_two_mul (k : ℕ) : collatzT (2 * k) = k := by
  unfold collatzT; simp

theorem collatzT_two_mul_add_one (k : ℕ) : collatzT (2 * k + 1) = 3 * k + 2 := by
  unfold collatzT; split_ifs with h <;> omega

theorem canonical_two_mul (k : ℕ) (hk : k ≠ 0) :
    canonical (2 * k) = canonical k ++ [Digit.f] := by
  have := binTail_two_mul_add k false hk
  simp only [Bool.toNat_false, add_zero] at this
  rw [canonical_eq, this, List.map_append]; rfl

theorem canonical_two_mul_add_one (k : ℕ) (hk : k ≠ 0) :
    canonical (2 * k + 1) = canonical k ++ [Digit.t] := by
  have := binTail_two_mul_add k true hk
  simp only [Bool.toNat_true] at this
  rw [canonical_eq, this, List.map_append]; rfl

/-- The consequence: the scalar obstruction excludes every interpretation
of the mixed system with weak auxiliary comparisons and a dynamic
margin. -/
theorem interpretationObstruction_of_scalar (hS : scalarObstruction) :
    interpretationObstruction := by
  intro d I hfin hI ⟨δ, hδ, hD⟩
  have hval := toAutomaton_value I
  have hfin' : ∀ n : ℕ, 1 ≤ n → (toAutomaton I).value n ≠ ⊥ := fun n hn => by
    rw [hval]; exact hfin n hn
  rcases hD with ⟨hf, ht⟩ | ⟨hf, ht⟩
  · refine hS (d + 1) (toAutomaton I) hfin' evenSet (by simp) ⟨δ, hδ, fun n hn => ?_⟩
    rw [hval, hval]
    rcases Nat.even_or_odd' n with ⟨k, rfl | rfl⟩
    · have hk : k ≠ 0 := by omega
      rw [Set.indicator_of_mem (show 2 * k ∈ evenSet from ⟨hn, even_two_mul k⟩),
        collatzT_two_mul, canonical_two_mul k hk]
      exact hf _
    · have hk : k ≠ 0 := by omega
      have hne : 2 * k + 1 ∉ evenSet := fun h => by
        obtain ⟨_, j, hj⟩ := h; omega
      rw [Set.indicator_of_notMem hne, collatzT_two_mul_add_one, canonical_two_mul_add_one k hk,
        WithBot.coe_zero, add_zero]
      exact (odd_transfer I hI k (by omega)).trans (ht _)
  · refine hS (d + 1) (toAutomaton I) hfin' oddSet (by simp) ⟨δ, hδ, fun n hn => ?_⟩
    rw [hval, hval]
    rcases Nat.even_or_odd' n with ⟨k, rfl | rfl⟩
    · have hk : k ≠ 0 := by omega
      have hne : 2 * k ∉ oddSet := fun h => by
        obtain ⟨_, j, hj⟩ := h; omega
      rw [Set.indicator_of_notMem hne, collatzT_two_mul, canonical_two_mul k hk,
        WithBot.coe_zero, add_zero]
      exact hf _
    · have hk : k ≠ 0 := by omega
      rw [Set.indicator_of_mem (show 2 * k + 1 ∈ oddSet from ⟨by omega, odd_two_mul_add_one k⟩),
        collatzT_two_mul_add_one, canonical_two_mul_add_one k hk]
      exact (add_le_add (odd_transfer I hI k (by omega)) le_rfl).trans (ht _)

/-- The full claim: the scalar obstruction for the three sets `E`, and its
consequence for the mixed binary-ternary system. -/
theorem claim : statement :=
  ⟨scalarObstruction_holds, interpretationObstruction_of_scalar scalarObstruction_holds⟩

end Collatz.L5355
