import Collatz.ModelsComputation.L977_CtCycleFinitenessUndecidable.TwoCounterWF
import Collatz.ModelsComputation.L977_CtCycleFinitenessUndecidable.Encoding

/-!
# Two-counter configurations and their payloads

Part of the L977 fragment landing, in `namespace Collatz.CtCycleFiniteness`,
not a claim surface. `two x y` is the counter vector with `x` and `y` in
counters `0` and `1`; the payload `enc P v u = u · ∏ P[j] ^ v j` carries the
counters `v` below `P.length` and an inert label `u` (`NLabel`). A boundary
configuration `bd P q v u` sits at the entry of `q`'s block with payload in
`x` and `y = 0`; payloads determine the counters and the label (`bd_inj`), and
every positive `x` is a payload (`bd_of`).
-/

namespace Collatz.CtCycleFiniteness

/-- The counter vector with `x` in counter `0`, `y` in counter `1`. -/
def two (x y : ℕ) : ℕ → ℕ := fun j => if j = 0 then x else if j = 1 then y else 0

/-- An inert label: positive and prime to every member of `P`. -/
def NLabel (P : List ℕ) (u : ℕ) : Prop := 0 < u ∧ ∀ p ∈ P, ¬ p ∣ u

/-- The payload `u · ∏ P[j] ^ v j`. -/
def enc (P : List ℕ) (v : ℕ → ℕ) (u : ℕ) : ℕ := u * ∏ j : Fin P.length, P[j] ^ v j

/-- The boundary configuration of `q` with counters `v` and label `u`. -/
def bd (P : List ℕ) (q : ℕ) (v : ℕ → ℕ) (u : ℕ) : FConf := (q * bsz P, two (enc P v u) 0)

section two

@[simp] lemma two_zero (x y : ℕ) : two x y 0 = x := rfl
@[simp] lemma two_one (x y : ℕ) : two x y 1 = y := rfl

@[simp] lemma update_two_zero (x y a : ℕ) : Function.update (two x y) 0 a = two a y := by
  funext j
  by_cases h : j = 0
  · subst h; simp
  · simp [h, two]

@[simp] lemma update_two_one (x y a : ℕ) : Function.update (two x y) 1 a = two x a := by
  funext j
  by_cases h : j = 1
  · subst h; simp [two]
  · simp [h, two]

lemma low_two (x y : ℕ) : Low 2 (two x y) := by
  intro j hj
  simp [two, show j ≠ 0 by omega, show j ≠ 1 by omega]

lemma eq_two_of_low {v : ℕ → ℕ} (h : Low 2 v) : v = two (v 0) (v 1) := by
  funext j
  rcases Nat.lt_or_ge j 2 with hj | hj
  · interval_cases j <;> rfl
  · rw [h j hj, low_two _ _ j hj]

end two

section enc

variable {P : List ℕ}

lemma pp_eq {i : ℕ} (hi : i < P.length) : pp P i = P[i] := List.getD_eq_getElem _ _ hi

lemma encProd_pos (hP : ∀ p ∈ P, p.Prime) (v : ℕ → ℕ) : 0 < ∏ j : Fin P.length, P[j] ^ v j :=
  Finset.prod_pos fun j _ => pow_pos (hP _ (List.getElem_mem j.isLt)).pos _

lemma enc_pos (hP : ∀ p ∈ P, p.Prime) {u : ℕ} (hu : NLabel P u) (v : ℕ → ℕ) : 0 < enc P v u :=
  Nat.mul_pos hu.1 (encProd_pos hP v)

/-- An increment of counter `i` multiplies the payload by `P[i]`. -/
lemma enc_inc {i : ℕ} (hi : i < P.length) (v : ℕ → ℕ) (u : ℕ) :
    enc P (Function.update v i (v i + 1)) u = pp P i * enc P v u := by
  unfold enc
  have h : ∀ j : Fin P.length, P[j] ^ Function.update v i (v i + 1) j =
      P[j] ^ v j * (if j = ⟨i, hi⟩ then P[j] else 1) := by
    intro j
    by_cases hj : (j : ℕ) = i
    · have : j = ⟨i, hi⟩ := Fin.ext hj
      subst this
      simp [pow_succ]
    · have : j ≠ ⟨i, hi⟩ := fun h => hj (by rw [h])
      simp [hj, this]
  rw [Finset.prod_congr rfl fun j _ => h j, Finset.prod_mul_distrib, Finset.prod_ite_eq']
  simp only [Finset.mem_univ, ↓reduceIte, pp_eq hi, Fin.getElem_fin]
  ring

/-- A decrement of a positive counter `i` divides the payload by `P[i]`. -/
lemma enc_dec {i : ℕ} (hi : i < P.length) {v : ℕ → ℕ} (hv : 0 < v i) (u : ℕ) :
    enc P v u = pp P i * enc P (Function.update v i (v i - 1)) u := by
  rw [← enc_inc hi]
  congr 1
  funext j
  by_cases hj : j = i
  · subst hj; simp; omega
  · simp [hj]

/-- The payload as an integer. -/
lemma enc_cast (v : ℕ → ℕ) (u : ℕ) :
    (enc P v u : ℤ) = (u : ℤ) * ppow P (fun j => v j) := by
  simp [enc, ppow]

lemma isLabel_of {u : ℕ} (hu : NLabel P u) : IsLabel P (u : ℤ) := fun p hp h =>
  hu.2 p hp (Int.natCast_dvd_natCast.mp h)

/-- `P[i]` divides the payload exactly when counter `i` is positive. -/
lemma dvd_enc_iff (hP : ∀ p ∈ P, p.Prime) (hnd : P.Nodup) {i : ℕ} (hi : i < P.length)
    {u : ℕ} (hu : NLabel P u) (v : ℕ → ℕ) : pp P i ∣ enc P v u ↔ 0 < v i := by
  rw [← Int.natCast_dvd_natCast, enc_cast, pp_eq hi]
  exact dvd_iff_pos hP hnd (isLabel_of hu) (fun j => v j) ⟨i, hi⟩

/-- Payloads determine the counters below `P.length` and the label. -/
lemma enc_inj (hP : ∀ p ∈ P, p.Prime) (hnd : P.Nodup) {u u' : ℕ} {v v' : ℕ → ℕ}
    (hu : NLabel P u) (hu' : NLabel P u') (h : enc P v u = enc P v' u') :
    (∀ j < P.length, v j = v' j) ∧ u = u' := by
  have h' : (u : ℤ) * ppow P (fun j => v j) = (u' : ℤ) * ppow P (fun j => v' j) := by
    rw [← enc_cast, ← enc_cast, h]
  obtain ⟨huu, hvv⟩ := decomp_unique hP hnd (isLabel_of hu) (isLabel_of hu') h'
  exact ⟨fun j hj => congrFun hvv ⟨j, hj⟩, by exact_mod_cast huu⟩

/-- Every positive number is a payload. -/
lemma exists_enc (hP : ∀ p ∈ P, p.Prime) {x : ℕ} (hx : x ≠ 0) :
    ∃ v u, NLabel P u ∧ x = enc P v u := by
  obtain ⟨u, c, hu, hc⟩ := decomp_exists hP (v := (x : ℤ)) (by exact_mod_cast hx)
  have hpp : 0 < ppow P c := by
    unfold ppow
    exact Finset.prod_pos fun j _ => pow_pos (by exact_mod_cast (hP _ (List.getElem_mem j.isLt)).pos) _
  have hu0 : 0 < u := by
    by_contra h
    push Not at h
    have : (x : ℤ) ≤ 0 := by rw [hc]; exact mul_nonpos_of_nonpos_of_nonneg h hpp.le
    omega
  let v : ℕ → ℕ := fun j => if h : j < P.length then c ⟨j, h⟩ else 0
  refine ⟨v, u.toNat, ⟨by omega, fun p hp hd => hu p hp ?_⟩, ?_⟩
  · have : ((u.toNat : ℕ) : ℤ) = u := Int.toNat_of_nonneg hu0.le
    rw [← this]
    exact Int.natCast_dvd_natCast.mpr hd
  · have hv : (fun j : Fin P.length => v j) = c := by
      funext j
      simp [v, j.isLt]
    have : ((enc P v u.toNat : ℕ) : ℤ) = (x : ℤ) := by
      rw [enc_cast, hv, Int.toNat_of_nonneg hu0.le, hc]
    exact_mod_cast this.symm

end enc

section bd

variable {P : List ℕ}

lemma bd_mod (q : ℕ) (v : ℕ → ℕ) (u : ℕ) : (bd P q v u).1 % bsz P = 0 := by
  simp [bd]

/-- Boundary configurations determine their state, counters and label. -/
theorem bd_inj (hP : ∀ p ∈ P, p.Prime) (hnd : P.Nodup) {q q' u u' : ℕ} {v v' : ℕ → ℕ}
    (hu : NLabel P u) (hu' : NLabel P u') (h : bd P q v u = bd P q' v' u') :
    q = q' ∧ (∀ j < P.length, v j = v' j) ∧ u = u' := by
  simp only [bd, Prod.mk.injEq] at h
  have hb : 0 < bsz P := by unfold bsz; positivity
  refine ⟨Nat.eq_of_mul_eq_mul_right hb h.1, enc_inj hP hnd hu hu' ?_⟩
  have := congrFun h.2 0
  simpa using this

/-- A configuration at a block entry with `y = 0` and `x > 0` is a boundary
configuration. -/
theorem bd_of (hP : ∀ p ∈ P, p.Prime) {c : FConf} (hc : c.1 % bsz P = 0) (hl : Low 2 c.2)
    (hy : c.2 1 = 0) (hx : c.2 0 ≠ 0) : ∃ v u, NLabel P u ∧ c = bd P (c.1 / bsz P) v u := by
  obtain ⟨v, u, hu, he⟩ := exists_enc hP hx
  refine ⟨v, u, hu, ?_⟩
  obtain ⟨s, w⟩ := c
  simp only at hc hl hy hx he ⊢
  simp only [bd, Prod.mk.injEq]
  refine ⟨(Nat.div_mul_cancel (Nat.dvd_of_mod_eq_zero hc)).symm, ?_⟩
  rw [eq_two_of_low hl, hy, he]

end bd

end Collatz.CtCycleFiniteness
