/-
Collatz/G0Cycles/L59_UnipotentTransferMatrixIdentity/Proof.lean -- proof of claim L59.

Wiki claim: wiki/theory/g0_cycles/L59_unipotent_transfer_matrix_identity (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Generic unipotent bidiagonal factors `bidiag K w q` (superdiagonal
  weights `w j q`): right multiplication adds the left neighbour of a row
  entry times its weight (`mul_bidiag_apply`), the proof's
  `(P M_b)_{0,j} = P_{0,j} + P_{0,j-1} x(3^{k-j} 2^b)`.
* The last-slot split of the nested slot sums: a slot vector on
  `[a, c]` stays inside `[a, c)` or ends at `c` after a shorter vector on
  `[a, c)` (`sum_tuplesIn_succ`, via `Fin.init`/`Fin.snoc`).
* The entry statements (I_j) for every row-0 entry, by induction on the
  number of positions (`bidiag_prod_row`); (a) is the corner `j = k`
  (`unpinnedForm_holds`).
* The binomial count by the same split and Pascal's rule
  (`card_tuplesIn_Ico`); pinning `q_1 = 0` is `Fin.cons 0` onto slot
  vectors on `[1, n - 1]` (`sum_admissible`), which gives the admissible
  count and, with the slot weights shifted by one, (b)
  (`pinnedForm_holds`).
* (c): (b) read at `ψ = e_.`, the basis product `e_c e_{c'} = e_{c+c'}`
  collapsing each admissible term to `e_{rho(q) mod p}`
  (`charSum_basisE`), and fiberwise collection over the residues
  (`sum_residue_fiber`); the checksum and `N_0 = c_0` follow, and the
  character transport is the lift `Z[Z/p] →+* R` of the character,
  applied entrywise (`characterTransport_holds`).
* The census: on coefficient lists, instrumented addition is entrywise
  addition with one count per entry (`addCount_eq`, `toC_add`) and the
  shift is multiplication by a basis element (`toC_shift`), so each
  position of the dynamic program is the row vector times `M'_q` at
  `(k - 1) p` additions (`dpStep_toC`, `dpRun_aux`); the output is the
  coefficient list of `sum_r c_r e_r` (`coeff_distribution`), with
  `(n - 1)(k - 1) p <= n k p` additions (`censusDP_holds`).
-/
import Collatz.G0Cycles.L59_UnipotentTransferMatrixIdentity.Statement
import Mathlib.Order.Fin.Tuple
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Algebra.MonoidAlgebra.Basic
import Mathlib.Data.Matrix.Basic
import Mathlib.Data.List.GetD

namespace Collatz.L59

open Finset

/-! Generic unipotent bidiagonal factors -/

/-- The unipotent bidiagonal matrix of size `K` with superdiagonal
weights `w j q` at `(j, j+1)`. -/
def bidiag {R : Type} [CommRing R] (K : ℕ) (w : ℕ → ℕ → R) (q : ℕ) :
    Matrix (Fin K) (Fin K) R :=
  Matrix.of fun i j => if i = j then 1 else if j.val = i.val + 1 then w i.val q else 0

open Classical in
/-- The strictly increasing `m`-slot vectors with values in `s`. -/
noncomputable def tuplesIn (m : ℕ) (s : Finset ℕ) : Finset (Fin m → ℕ) :=
  (Fintype.piFinset fun _ : Fin m => s).filter StrictMono

theorem mul_bidiag_apply {R : Type} [CommRing R] {K : ℕ} (P : Matrix (Fin K) (Fin K) R)
    (w : ℕ → ℕ → R) (q : ℕ) (i j : Fin K) :
    (P * bidiag K w q) i j =
      P i j + if h : j.val = 0 then 0
        else P i ⟨j.val - 1, by have := j.isLt; omega⟩ * w (j.val - 1) q := by
  rw [Matrix.mul_apply]
  have hsplit : ∀ l : Fin K, P i l * bidiag K w q l j =
      (if l = j then P i l else 0) + (if j.val = l.val + 1 then P i l * w l.val q else 0) := by
    intro l
    simp only [bidiag, Matrix.of_apply]
    by_cases hl : l = j
    · subst hl; simp
    · simp [hl]
  simp only [hsplit, Finset.sum_add_distrib, Finset.sum_ite_eq', Finset.mem_univ, ite_true]
  congr 1
  split_ifs with h
  · refine Finset.sum_eq_zero fun l _ => ?_
    rw [if_neg (by omega)]
  · rw [Finset.sum_eq_single ⟨j.val - 1, by have := j.isLt; omega⟩]
    · rw [if_pos (by simp; omega)]
    · intro l _ hl
      rw [if_neg]
      intro hj
      exact hl (Fin.ext (by simp; omega))
    · simp

theorem tuplesIn_zero (s : Finset ℕ) : tuplesIn 0 s = {Fin.elim0} := by
  rw [Finset.eq_singleton_iff_unique_mem]
  refine ⟨?_, fun t _ => funext fun i => i.elim0⟩
  simp only [tuplesIn, Finset.mem_filter, Fintype.mem_piFinset]
  exact ⟨fun i => i.elim0, fun a => a.elim0⟩

theorem tuplesIn_succ_empty (m : ℕ) : tuplesIn (m + 1) ∅ = ∅ := by
  rw [Finset.eq_empty_iff_forall_notMem]
  intro t ht
  simp [tuplesIn] at ht

theorem strictMono_snoc {m : ℕ} {s : Fin m → ℕ} (hs : StrictMono s) (c : ℕ)
    (hc : ∀ i, s i < c) : StrictMono (Fin.snoc (α := fun _ => ℕ) s c) := by
  rw [Fin.strictMono_iff_lt_succ]
  intro i
  cases m with
  | zero => exact i.elim0
  | succ m =>
    obtain ⟨i, rfl⟩ | rfl := i.eq_castSucc_or_eq_last
    · rw [Fin.succ_castSucc, Fin.snoc_castSucc, Fin.snoc_castSucc]
      exact hs Fin.castSucc_lt_succ
    · simpa using hc (Fin.last m)

/-- The last-slot split: a slot vector on `[a, c]` either stays inside
`[a, c)` or ends at `c`, after an `m`-slot vector on `[a, c)`. -/
theorem sum_tuplesIn_succ {M : Type} [AddCommMonoid M] (m a c : ℕ) (hac : a ≤ c)
    (F : (Fin (m + 1) → ℕ) → M) :
    ∑ t ∈ tuplesIn (m + 1) (Ico a (c + 1)), F t =
      ∑ t ∈ tuplesIn (m + 1) (Ico a c), F t +
        ∑ s ∈ tuplesIn m (Ico a c), F (Fin.snoc s c) := by
  rw [← Finset.sum_filter_not_add_sum_filter _ (fun t => t (Fin.last m) = c)]
  congr 1
  · congr 1
    ext t
    simp only [tuplesIn, Finset.mem_filter, Fintype.mem_piFinset, Finset.mem_Ico]
    constructor
    · rintro ⟨⟨hv, hm⟩, hl⟩
      have hlast : t (Fin.last m) < c := by have := hv (Fin.last m); omega
      refine ⟨fun i => ⟨(hv i).1, ?_⟩, hm⟩
      exact lt_of_le_of_lt (hm.monotone (Fin.le_last i)) hlast
    · rintro ⟨hv, hm⟩
      refine ⟨⟨fun i => ⟨(hv i).1, by have := hv i; omega⟩, hm⟩, ?_⟩
      have := hv (Fin.last m); omega
  · refine Finset.sum_nbij' (fun t => Fin.init t) (fun s => Fin.snoc s c) ?_ ?_ ?_ ?_ ?_
    · intro t ht
      simp only [tuplesIn, Finset.mem_filter, Fintype.mem_piFinset, Finset.mem_Ico] at ht ⊢
      obtain ⟨⟨hv, hm⟩, hl⟩ := ht
      refine ⟨fun i => ⟨(hv _).1, ?_⟩, hm.comp Fin.strictMono_castSucc⟩
      rw [← hl]
      exact hm (Fin.castSucc_lt_last i)
    · intro s hs
      simp only [tuplesIn, Finset.mem_filter, Fintype.mem_piFinset, Finset.mem_Ico] at hs ⊢
      obtain ⟨hv, hm⟩ := hs
      refine ⟨⟨fun i => ?_, strictMono_snoc hm c fun i => (hv i).2⟩, by simp⟩
      obtain ⟨i, rfl⟩ | rfl := i.eq_castSucc_or_eq_last
      · simp only [Fin.snoc_castSucc]; have := hv i; omega
      · simp; omega
    · intro t ht
      simp only [Finset.mem_filter] at ht
      rw [← ht.2]
      exact Fin.snoc_init_self t
    · intro s _
      exact Fin.init_snoc (α := fun _ => ℕ) c s
    · intro t ht
      simp only [Finset.mem_filter] at ht
      conv_lhs => rw [← Fin.snoc_init_self t]
      rw [ht.2]

/-- Row-0 entries of a product of bidiagonal factors over the positions
`[a, a + L)` are nested slot sums. -/
theorem bidiag_prod_row {R : Type} [CommRing R] (K : ℕ) (w : ℕ → ℕ → R) (a L : ℕ)
    (i j : Fin K) (hi : i.val = 0) :
    ((List.range' a L).map (bidiag K w)).prod i j =
      ∑ t ∈ tuplesIn j.val (Ico a (a + L)), ∏ l : Fin j.val, w l (t l) := by
  induction L generalizing j with
  | zero =>
    obtain ⟨j, hj⟩ := j
    cases j with
    | zero =>
      have : i = ⟨0, hj⟩ := Fin.ext hi
      subst this
      simp [tuplesIn_zero]
    | succ m =>
      have hij : i ≠ ⟨m + 1, hj⟩ := fun h => by rw [h] at hi; simp at hi
      simp [hij, tuplesIn_succ_empty]
  | succ L ih =>
    rw [List.range'_concat, List.map_append, List.prod_append]
    simp only [List.map_cons, List.map_nil, List.prod_cons, List.prod_nil, mul_one]
    rw [mul_bidiag_apply, ih j]
    obtain ⟨j, hj⟩ := j
    cases j with
    | zero => simp [tuplesIn_zero]
    | succ m =>
      simp only [Nat.add_one_ne_zero, dite_false, Nat.add_sub_cancel, one_mul]
      rw [ih ⟨m, by omega⟩]
      rw [show a + (L + 1) = a + L + 1 by omega, sum_tuplesIn_succ m a (a + L) (by omega)]
      congr 1
      rw [Finset.sum_mul]
      refine Finset.sum_congr rfl fun s _ => ?_
      rw [Fin.prod_univ_castSucc]
      simp

/-! (a) The unpinned form -/

theorem nestedTuples_eq (m a b : ℕ) :
    nestedTuples m a b = tuplesIn m (Ico a (a + (b + 1 - a))) := by
  have : Icc a b = Ico a (a + (b + 1 - a)) := by
    ext t; simp; omega
  rw [nestedTuples, this]
  rfl

theorem unpinnedForm_holds (k : ℕ) : unpinnedForm k := by
  intro R _ x a b
  have hM : transferM k x = bidiag (k + 1) (fun j q => x (3 ^ (k - (j + 1)) * 2 ^ q)) := rfl
  rw [rangeProd, hM, bidiag_prod_row _ _ _ _ _ _ rfl, nestedTuples_eq]
  rfl

/-! The binomial count of slot vectors -/

theorem card_tuplesIn_Ico (m a L : ℕ) : (tuplesIn m (Ico a (a + L))).card = L.choose m := by
  induction L generalizing m with
  | zero =>
    cases m with
    | zero => simp [tuplesIn_zero]
    | succ m => simp [tuplesIn_succ_empty]
  | succ L ih =>
    cases m with
    | zero => simp [tuplesIn_zero]
    | succ m =>
      rw [Finset.card_eq_sum_ones, show a + (L + 1) = a + L + 1 by omega,
        sum_tuplesIn_succ m a (a + L) (by omega), ← Finset.card_eq_sum_ones,
        ← Finset.card_eq_sum_ones, ih, ih, Nat.choose_succ_succ, add_comm]

/-! (b) The pinned form -/

theorem strictMono_cons_zero {m : ℕ} {s : Fin m → ℕ} (hs : StrictMono s)
    (hpos : ∀ i, 0 < s i) : StrictMono (Fin.cons (α := fun _ => ℕ) 0 s) := by
  rw [Fin.strictMono_iff_lt_succ]
  intro i
  cases m with
  | zero => exact i.elim0
  | succ m =>
    obtain rfl | ⟨i, rfl⟩ := i.eq_zero_or_eq_succ
    · simpa using hpos 0
    · rw [← Fin.succ_castSucc, Fin.cons_succ, Fin.cons_succ]
      exact hs Fin.castSucc_lt_succ

theorem mem_admissible {n k : ℕ} {q : Fin k → ℕ} :
    q ∈ admissible n k ↔ (∀ i, q i < n) ∧ StrictMono q ∧ ∀ i : Fin k, i.val = 0 → q i = 0 := by
  classical
  unfold admissible
  rw [Finset.mem_filter, Fintype.mem_piFinset]
  simp only [Finset.mem_range, AdmissiblePositions]
  tauto

theorem mem_tuplesIn {m : ℕ} {s : Finset ℕ} {t : Fin m → ℕ} :
    t ∈ tuplesIn m s ↔ (∀ i, t i ∈ s) ∧ StrictMono t := by
  classical
  unfold tuplesIn
  rw [Finset.mem_filter, Fintype.mem_piFinset]

/-- Pinning the first slot at `0`: admissible parity vectors are `0`
followed by an `m`-slot vector on `[1, n - 1]`. -/
theorem sum_admissible {M : Type} [AddCommMonoid M] (n m : ℕ) (hn : 1 ≤ n)
    (F : (Fin (m + 1) → ℕ) → M) :
    ∑ q ∈ admissible n (m + 1), F q =
      ∑ s ∈ tuplesIn m (Ico 1 (1 + (n - 1))), F (Fin.cons 0 s) := by
  refine Finset.sum_nbij' (fun q => Fin.tail q) (fun s => Fin.cons 0 s) ?_ ?_ ?_ ?_ ?_
  · intro q hq
    simp only [mem_admissible, mem_tuplesIn, Finset.mem_Ico] at hq ⊢
    obtain ⟨hv, hm, h0⟩ := hq
    have hq0 : q 0 = 0 := h0 0 rfl
    refine ⟨fun i => ⟨?_, ?_⟩, hm.comp (Fin.strictMono_succ)⟩
    · have := hm (Fin.succ_pos i)
      simp only [Fin.tail]
      omega
    · have := hv i.succ
      simp only [Fin.tail]
      omega
  · intro s hs
    simp only [mem_admissible, mem_tuplesIn, Finset.mem_Ico] at hs ⊢
    obtain ⟨hv, hm⟩ := hs
    have hlt : ∀ i : Fin (m + 1), (Fin.cons (α := fun _ => ℕ) 0 s) i < n := by
      intro i
      obtain rfl | ⟨i, rfl⟩ := i.eq_zero_or_eq_succ
      · simp; omega
      · simp; have := hv i; omega
    refine ⟨hlt, strictMono_cons_zero hm fun i => by have := hv i; omega, ?_⟩
    intro i hi
    have : i = 0 := Fin.ext hi
    subst this
    simp
  · intro q hq
    simp only [mem_admissible] at hq
    have hq0 : q 0 = 0 := hq.2.2 0 rfl
    conv_rhs => rw [← Fin.cons_self_tail q, hq0]
  · intro s _
    exact Fin.tail_cons _ _
  · intro q hq
    simp only [mem_admissible] at hq
    have hq0 : q 0 = 0 := hq.2.2 0 rfl
    conv_lhs => rw [← Fin.cons_self_tail q, hq0]

theorem admissibleCount_holds (n k : ℕ) (hk : 1 ≤ k) (hkn : k ≤ n) : admissibleCount n k := by
  obtain ⟨m, rfl⟩ : ∃ m, k = m + 1 := ⟨k - 1, by omega⟩
  rw [admissibleCount, Finset.card_eq_sum_ones, sum_admissible n m (by omega),
    ← Finset.card_eq_sum_ones, card_tuplesIn_Ico]
  rfl

theorem pinnedForm_holds (n k : ℕ) (hk : 1 ≤ k) (hkn : k ≤ n) : pinnedForm n k hk := by
  intro R _ ψ
  obtain ⟨m, rfl⟩ : ∃ m, k = m + 1 := ⟨k - 1, by omega⟩
  have hM : pinnedM (m + 1) ψ = bidiag (m + 1) (fun j q => ψ (3 ^ (m + 1 - (j + 2)) * 2 ^ q)) :=
    rfl
  rw [rangeProd, hM, bidiag_prod_row _ _ _ _ _ _ rfl, charSum, sum_admissible n m (by omega),
    Finset.mul_sum]
  simp only [Nat.add_sub_cancel]
  refine Finset.sum_congr rfl fun s _ => ?_
  rw [Fin.prod_univ_succ]
  simp only [Fin.cons_zero, Fin.cons_succ, Fin.val_zero, Fin.val_succ, pow_zero, mul_one]
  rfl

/-! (c) The group-ring form -/

theorem basisE_prod {p : ℕ} {ι : Type} (s : Finset ι) (c : ι → ℕ) :
    ∏ i ∈ s, basisE p (c i) = AddMonoidAlgebra.single (∑ i ∈ s, (c i : ZMod p)) 1 := by
  simp [basisE, AddMonoidAlgebra.prod_single]

theorem rho_cast (p k : ℕ) (q : Fin k → ℕ) :
    ∑ i : Fin k, ((3 ^ (k - (i.val + 1)) * 2 ^ q i : ℕ) : ZMod p) =
      ((cycleRho k q : ℤ) : ZMod p) := by
  simp only [cycleRho]
  push_cast
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [show k - (i.val + 1) = k - 1 - i.val by omega]

theorem charSum_basisE (n k p : ℕ) :
    charSum n k (basisE p) =
      ∑ q ∈ admissible n k, AddMonoidAlgebra.single ((cycleRho k q : ℤ) : ZMod p) 1 := by
  unfold charSum
  refine Finset.sum_congr rfl fun q _ => ?_
  rw [basisE_prod, rho_cast]

/-- Fiberwise collection over the residue representatives
`0, ..., p - 1`. -/
theorem sum_residue_fiber {α M : Type} [AddCommMonoid M] (p : ℕ) [NeZero p] (s : Finset α)
    (g : α → ZMod p) (f : ZMod p → M) :
    ∑ x ∈ s, f (g x) = ∑ r ∈ range p, (s.filter fun x => g x = (r : ZMod p)).card • f r := by
  classical
  rw [← Finset.sum_fiberwise_of_maps_to (g := fun x => (g x).val) (t := range p)
    (fun x _ => Finset.mem_range.2 (ZMod.val_lt _))]
  refine Finset.sum_congr rfl fun r hr => ?_
  rw [Finset.mem_range] at hr
  have hfil : (s.filter fun x => (g x).val = r) = s.filter fun x => g x = (r : ZMod p) := by
    refine Finset.filter_congr fun x _ => ?_
    constructor
    · intro h
      rw [← h, ZMod.natCast_zmod_val]
    · intro h
      rw [h, ZMod.val_natCast, Nat.mod_eq_of_lt hr]
  rw [hfil, ← Finset.sum_const]
  refine Finset.sum_congr rfl fun x hx => ?_
  rw [(Finset.mem_filter.1 hx).2]

theorem charSum_basisE_eq (n k p : ℕ) [NeZero p] :
    charSum n k (basisE p) =
      ∑ r ∈ range p, (residueCount n k p r : ℤ) • AddMonoidAlgebra.single (r : ZMod p) 1 := by
  rw [charSum_basisE,
    sum_residue_fiber p _ (fun q => ((cycleRho k q : ℤ) : ZMod p))
      (fun c => AddMonoidAlgebra.single c (1 : ℤ))]
  refine Finset.sum_congr rfl fun r _ => ?_
  rw [Nat.cast_smul_eq_nsmul]
  rfl

theorem groupRingForm_holds (n k : ℕ) (hk : 1 ≤ k) (hkn : k ≤ n) (p : ℕ) [NeZero p] :
    groupRingForm n k hk p := by
  rw [groupRingForm, ← pinnedForm_holds n k hk hkn (AddMonoidAlgebra ℤ (ZMod p)) (basisE p),
    charSum_basisE_eq]

theorem checksum_holds (n k : ℕ) (hk : 1 ≤ k) (hkn : k ≤ n) (p : ℕ) [NeZero p] :
    checksum n k p := by
  have h := sum_residue_fiber p (admissible n k) (fun q => ((cycleRho k q : ℤ) : ZMod p))
    (fun _ => (1 : ℕ))
  simp only [smul_eq_mul, mul_one, Finset.sum_const, smul_eq_mul] at h
  rw [checksum, ← admissibleCount_holds n k hk hkn]
  exact h.symm

theorem zeroCountEq_holds (n k p : ℕ) : zeroCountEq n k p := by
  unfold zeroCountEq zeroCount residueCount
  congr 1
  ext q
  simp [ZMod.intCast_zmod_eq_zero_iff_dvd]

theorem characterTransport_holds (n k p : ℕ) [NeZero p] : characterTransport n k p := by
  intro R _ ψ
  let φ : AddMonoidAlgebra ℤ (ZMod p) →+* R :=
    (AddMonoidAlgebra.lift ℤ R (ZMod p) ψ.toMonoidHom).toRingHom
  have hφ : ∀ c : ZMod p, φ (AddMonoidAlgebra.single c 1) = ψ c := by
    intro c
    simp [φ, AddMonoidAlgebra.lift_single]
  have hφE : ∀ c : ℕ, φ (basisE p c) = ψ (c : ZMod p) := fun c => hφ _
  refine ⟨φ, hφ, ?_, ?_⟩
  · rw [rangeProd, rangeProd, ← RingHom.mapMatrix_apply, map_list_prod, List.map_map]
    congr 1
    refine List.map_congr_left fun q _ => ?_
    ext i j
    simp only [Function.comp, RingHom.mapMatrix_apply, Matrix.map_apply, pinnedM, Matrix.of_apply]
    split_ifs <;> simp [hφE]
  · have h1 : charSum n k (fun c => ψ (c : ZMod p)) = φ (charSum n k (basisE p)) := by
      simp only [charSum, map_sum, map_prod, hφE]
    rw [h1, charSum_basisE_eq, map_sum]
    refine Finset.sum_congr rfl fun r _ => ?_
    rw [map_zsmul, hφ, zsmul_eq_mul]
    simp

/-! The O(n k p) census: the dynamic program as the row-vector product -/

/-- The coefficient list of a group-ring element: entry `r < p` is the
coefficient of `e_r`. -/
noncomputable def toC (p : ℕ) (f : AddMonoidAlgebra ℤ (ZMod p)) : List ℤ :=
  (List.range p).map fun r : ℕ => f.coeff ((r : ℕ) : ZMod p)

theorem length_toC (p : ℕ) (f : AddMonoidAlgebra ℤ (ZMod p)) : (toC p f).length = p := by
  simp [toC]

theorem addCount_eq : ∀ l₁ l₂ : List ℤ,
    addCount l₁ l₂ = (List.zipWith (· + ·) l₁ l₂, min l₁.length l₂.length)
  | a :: as, b :: bs => by
    rw [addCount, addCount_eq as bs]
    simp [Nat.add_min_add_right]
  | [], _ => by simp [addCount]
  | _ :: _, [] => by simp [addCount]

theorem toC_add (p : ℕ) (f g : AddMonoidAlgebra ℤ (ZMod p)) :
    List.zipWith (· + ·) (toC p f) (toC p g) = toC p (f + g) := by
  apply List.ext_getElem
  · simp [toC]
  · intro r h1 h2
    simp [toC, AddMonoidAlgebra.coeff_add]

theorem toC_shift (p : ℕ) [NeZero p] (w : ℕ) (f : AddMonoidAlgebra ℤ (ZMod p)) :
    shiftBy p w (toC p f) = toC p (f * AddMonoidAlgebra.single (w : ZMod p) 1) := by
  apply List.ext_getElem
  · simp [shiftBy, toC]
  · intro r h1 h2
    simp only [shiftBy, List.getElem_rotate, toC, List.getElem_map, List.getElem_range,
      List.length_map, List.length_range]
    rw [AddMonoidAlgebra.coeff_mul_single_apply, mul_one]
    congr 1
    rw [ZMod.natCast_mod, Nat.cast_add, Nat.cast_sub (Nat.mod_lt _ (NeZero.pos p)).le,
      ZMod.natCast_self, ZMod.natCast_mod]
    ring

theorem dpInit_eq (p k : ℕ) [NeZero p] (hk : 1 ≤ k) :
    dpInit p k = fun j => toC p ((1 : Matrix (Fin k) (Fin k) (AddMonoidAlgebra ℤ (ZMod p)))
      ⟨0, hk⟩ j) := by
  funext j
  rw [dpInit, Matrix.one_apply]
  by_cases hj : j.val = 0
  · have : (⟨0, hk⟩ : Fin k) = j := Fin.ext hj.symm
    rw [if_pos hj, if_pos this, toC]
    refine List.map_congr_left fun r hr => ?_
    rw [List.mem_range] at hr
    rw [AddMonoidAlgebra.one_def, AddMonoidAlgebra.coeff_single, Finsupp.single_apply]
    by_cases hr0 : r = 0
    · subst hr0; simp
    · have : (0 : ZMod p) ≠ (r : ZMod p) := by
        intro h
        have := congrArg ZMod.val h
        rw [ZMod.val_zero, ZMod.val_natCast, Nat.mod_eq_of_lt hr] at this
        exact hr0 this.symm
      rw [if_neg hr0, if_neg this]
  · have : (⟨0, hk⟩ : Fin k) ≠ j := fun h => hj (by rw [← h])
    rw [if_neg hj, if_neg this]
    apply List.ext_getElem
    · simp [toC]
    · intro r h1 h2
      simp [toC]

theorem dpStep_toC (p k q : ℕ) [NeZero p] (hk : 1 ≤ k)
    (P : Matrix (Fin k) (Fin k) (AddMonoidAlgebra ℤ (ZMod p))) :
    dpStep p k q (fun j => toC p (P ⟨0, hk⟩ j)) =
      (fun j => toC p ((P * pinnedM k (basisE p) q) ⟨0, hk⟩ j), (k - 1) * p) := by
  have hM : pinnedM k (basisE p) q =
      bidiag k (fun j q => basisE p (3 ^ (k - (j + 2)) * 2 ^ q)) q := rfl
  refine Prod.ext ?_ ?_
  · funext j
    simp only [dpStep, dpEntry]
    rw [hM, mul_bidiag_apply]
    by_cases hj : j.val = 0
    · rw [dif_pos hj, dif_pos hj, add_zero]
    · rw [dif_neg hj, dif_neg hj, addCount_eq, toC_shift, toC_add, basisE,
        show j.val - 1 + 2 = j.val + 1 by omega]
  · obtain ⟨m, rfl⟩ : ∃ m, k = m + 1 := ⟨k - 1, by omega⟩
    simp only [dpStep]
    rw [Fin.sum_univ_succ]
    simp [dpEntry, addCount_eq, length_toC, shiftBy]

theorem dpRun_aux (p k : ℕ) [NeZero p] (hk : 1 ≤ k) (L : ℕ) :
    (List.range' 1 L).foldl
        (fun s q => ((dpStep p k q s.1).1, s.2 + (dpStep p k q s.1).2)) (dpInit p k, 0) =
      (fun j => toC p (((List.range' 1 L).map (pinnedM k (basisE p))).prod ⟨0, hk⟩ j),
        L * ((k - 1) * p)) := by
  induction L with
  | zero => simp [dpInit_eq p k hk]
  | succ L ih =>
    rw [List.range'_concat, List.foldl_append, ih, List.map_append, List.prod_append]
    simp only [List.foldl_cons, List.foldl_nil, List.map_cons, List.map_nil, List.prod_cons,
      List.prod_nil, mul_one]
    rw [dpStep_toC]
    simp only [Prod.mk.injEq, true_and]
    ring

theorem coeff_distribution (p : ℕ) [NeZero p] (a : ℕ → ℕ) (r : ℕ) (hr : r < p) :
    (∑ r' ∈ range p, (a r' : ℤ) • AddMonoidAlgebra.single (r' : ZMod p) (1 : ℤ)).coeff
      (r : ZMod p) = a r := by
  rw [AddMonoidAlgebra.coeff_sum, Finsupp.finsetSum_apply, Finset.sum_eq_single r]
  · simp [AddMonoidAlgebra.coeff_single]
  · intro r' hr' hne
    have hne' : (r' : ZMod p) ≠ (r : ZMod p) := by
      intro h
      rw [ZMod.natCast_eq_natCast_iff', Nat.mod_eq_of_lt hr,
        Nat.mod_eq_of_lt (Finset.mem_range.1 hr')] at h
      exact hne h
    simp [AddMonoidAlgebra.coeff_single, hne']
  · intro h
    exact absurd (Finset.mem_range.2 hr) h

theorem censusDP_holds (n k : ℕ) (hk : 1 ≤ k) (hkn : k ≤ n) (p : ℕ) [NeZero p] :
    censusDP n k hk p := by
  have hrun := dpRun_aux p k hk (n - 1)
  have hgr := groupRingForm_holds n k hk hkn p
  rw [groupRingForm, rangeProd, show n - 1 + 1 - 1 = n - 1 by omega] at hgr
  have hout : shiftBy p (3 ^ (k - 1)) ((dpRun p n k).1 ⟨k - 1, by omega⟩) =
      toC p (∑ r ∈ range p, (residueCount n k p r : ℤ) • AddMonoidAlgebra.single (r : ZMod p) 1) := by
    rw [dpRun, hrun, ← hgr, toC_shift, mul_comm, basisE]
  refine ⟨?_, ?_, ?_⟩
  · rw [hout, length_toC]
  · intro r hr
    rw [hout, List.getD_eq_getElem _ _ (by rw [length_toC]; exact hr)]
    simp only [toC, List.getElem_map, List.getElem_range]
    exact coeff_distribution p (fun r => residueCount n k p r) r hr
  · rw [dpRun, hrun, ← mul_assoc]
    exact Nat.mul_le_mul (Nat.mul_le_mul (Nat.sub_le n 1) (Nat.sub_le k 1)) le_rfl

/-- The full claim (see `statement`). -/
theorem claim : statement := by
  intro n k hk hkn
  refine ⟨admissibleCount_holds n k hk hkn, unpinnedForm_holds k, pinnedForm_holds n k hk hkn, ?_⟩
  intro p hp _ _
  have : NeZero p := ⟨hp.ne_zero⟩
  exact ⟨groupRingForm_holds n k hk hkn p, checksum_holds n k hk hkn p, zeroCountEq_holds n k p,
    characterTransport_holds n k p, censusDP_holds n k hk hkn p⟩

end Collatz.L59
