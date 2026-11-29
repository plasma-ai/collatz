/-
Collatz/ModelsComputation/L11171_NativeSourceModules/Proof.lean -- proof of
claim L11171.

Wiki claim: wiki/theory/models_computation/L11171_native_source_modules (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Path identities: both representations satisfy `2 z_(j+1) = z_j + c_j`
  (`step_eq`), whence the endpoint identity `x_0 + E_M(2) = 2^M z_M`
  (`endpoint`) and the 2-adic integrality of `z_j, c_j` (`z_norm`,
  `c_norm`).
* The module: `inModule_rowU`, `inModule_rowV` lie in it, every member is
  a combination (`module_span`), and the two rows are independent
  (`module_indep`).
* Row reduction: leading positions in coefficient form (`LeadC`,
  `isLead_iff`); one cancellation step lowers the larger leading
  position (`step_lead`), so `reduce_exists` reaches distinct leading
  columns through a determinant-one transformation (`reduced_exists`);
  the pivot degrees sum to `M + 1` by comparing the top coefficient of the
  determinant (`det_pivot`, `pivot_sum`).
* Remainders: `reduceB` (with `reduce_S3`, `reduce_S4`, `reduce_rows`)
  reduces any vector so its pivot components fall below the pivot degrees.
* The differential: `diff_source` (the determinant's derivative at 2 gives
  source value `-2^M`), `diff_contact` (contact `M - 1`), and
  `remainder_props` (both pass to a remainder).
* Clearing: `cleared_exists` (denominator clearing and content division),
  `clearing_value` (value `-t 2^M`, divisibility by `2^(M-1)` through the
  2-adic integers `padicInt`, and `2 t` a positive integer), and
  `affine_content` (the primitive original value, its valuation and
  price). `claim` composes these.
-/
import Collatz.ModelsComputation.L11171_NativeSourceModules.Statement

namespace Collatz.L11171

open Polynomial

lemma e_eq (x : ℕ → ℤ) (j : ℕ) : (e x j : ℤ) = x j % 2 := by
  have h := Int.emod_nonneg (x j) (by norm_num : (2 : ℤ) ≠ 0)
  unfold e
  omega

lemma e_cases (x : ℕ → ℤ) (j : ℕ) :
    (x j % 2 = 0 ∧ e x j = 0) ∨ (x j % 2 = 1 ∧ e x j = 1) := by
  have h := e_eq x j
  have h2 : x j % 2 = 0 ∨ x j % 2 = 1 := by omega
  rcases h2 with h2 | h2
  · left; exact ⟨h2, by omega⟩
  · right; exact ⟨h2, by omega⟩

lemma o_succ (x : ℕ → ℤ) (j : ℕ) : o x (j + 1) = o x j + e x j := by
  simp [o, Finset.sum_range_succ]

lemma o_zero (x : ℕ → ℤ) : o x 0 = 0 := by
  simp [o]

lemma z_zero {a b : ℤ} {x : ℕ → ℤ} {z c : ℕ → ℚ}
    (hr : NativeRep a b x z c ∨ NormalizedRep a b x z c) : z 0 = x 0 := by
  rcases hr with h | h
  · exact (h 0).1
  · rw [(h 0).1, o_zero]; simp

lemma step_eq {a b : ℤ} {M : ℕ} {x : ℕ → ℤ} {z c : ℕ → ℚ}
    (ha : a = 3 ∨ a = 5) (hp : IsShortcutPath a b M x)
    (hr : NativeRep a b x z c ∨ NormalizedRep a b x z c) {j : ℕ} (hj : j < M) :
    2 * z (j + 1) = z j + c j := by
  have hp2 : (2 : ℚ) * x (j + 1) = x j + e x j * ((a - 1) * x j + b) := by
    exact_mod_cast hp.2 j hj
  rcases hr with h | h
  · rw [(h j).1, (h (j + 1)).1, (h j).2]
    exact hp2
  · have ha0 : (a : ℚ) ≠ 0 := by
      rcases ha with rfl | rfl <;> norm_num
    have hpow : ((a : ℚ) ^ o x j) ≠ 0 := pow_ne_zero _ ha0
    rw [(h j).1, (h (j + 1)).1, (h j).2, o_succ]
    rcases e_cases x j with ⟨_, he⟩ | ⟨_, he⟩
    · rw [he] at hp2 ⊢
      simp only [Nat.cast_zero, mul_zero, add_zero, zero_mul, zero_div] at hp2 ⊢
      field_simp
      linarith
    · rw [he] at hp2 ⊢
      simp only [Nat.cast_one, one_mul, mul_one, pow_succ] at hp2 ⊢
      field_simp
      linear_combination hp2

lemma endpoint {a b : ℤ} {M : ℕ} {x : ℕ → ℤ} {z c : ℕ → ℚ}
    (ha : a = 3 ∨ a = 5) (hp : IsShortcutPath a b M x)
    (hr : NativeRep a b x z c ∨ NormalizedRep a b x z c) :
    ∀ n ≤ M, (x 0 : ℚ) + ∑ j ∈ Finset.range n, c j * 2 ^ j = 2 ^ n * z n := by
  intro n
  induction n with
  | zero => intro _; simp [z_zero hr]
  | succ n ih =>
    intro hn
    have h1 := ih (by omega)
    have h2 := step_eq ha hp hr (show n < M by omega)
    rw [Finset.sum_range_succ, pow_succ]
    linear_combination h1 - 2 ^ n * h2

lemma eval_seriesE (M : ℕ) (c : ℕ → ℚ) :
    (seriesE M c).eval 2 = ∑ j ∈ Finset.range M, c j * 2 ^ j := by
  simp [seriesE, eval_finsetSum]

lemma endpoint_E {a b : ℤ} {M : ℕ} {x : ℕ → ℤ} {z c : ℕ → ℚ}
    (ha : a = 3 ∨ a = 5) (hp : IsShortcutPath a b M x)
    (hr : NativeRep a b x z c ∨ NormalizedRep a b x z c) :
    (x 0 : ℚ) + (seriesE M c).eval 2 = 2 ^ M * z M := by
  rw [eval_seriesE]
  exact endpoint ha hp hr M le_rfl

lemma z_ne_zero {a b : ℤ} {M : ℕ} {x : ℕ → ℤ} {z c : ℕ → ℚ}
    (ha : a = 3 ∨ a = 5) (hp : IsShortcutPath a b M x)
    (hr : NativeRep a b x z c ∨ NormalizedRep a b x z c) :
    z M ≠ 0 := by
  have hx : (0 : ℚ) < x M := by exact_mod_cast hp.1 M le_rfl
  have ha0 : (0 : ℚ) < a := by
    rcases ha with rfl | rfl <;> norm_num
  rcases hr with h | h
  · rw [(h M).1]; exact hx.ne'
  · rw [(h M).1]; exact (div_pos hx (pow_pos ha0 _)).ne'

/-- The 2-adic integers inside the rationals. -/
def padicInt : Subring ℚ where
  carrier := {r | padicNorm 2 r ≤ 1}
  mul_mem' := by
    intro p q hp hq
    change padicNorm 2 p ≤ 1 at hp
    change padicNorm 2 q ≤ 1 at hq
    change padicNorm 2 (p * q) ≤ 1
    rw [padicNorm.mul]
    calc padicNorm 2 p * padicNorm 2 q ≤ 1 * 1 :=
          mul_le_mul hp hq (padicNorm.nonneg _) zero_le_one
      _ = 1 := one_mul 1
  one_mem' := by change padicNorm 2 1 ≤ 1; simp
  add_mem' := by
    intro p q hp hq
    change padicNorm 2 p ≤ 1 at hp
    change padicNorm 2 q ≤ 1 at hq
    change padicNorm 2 (p + q) ≤ 1
    exact (padicNorm.nonarchimedean).trans (max_le hp hq)
  zero_mem' := by change padicNorm 2 0 ≤ 1; simp
  neg_mem' := by
    intro p hp
    change padicNorm 2 p ≤ 1 at hp
    change padicNorm 2 (-p) ≤ 1
    rwa [padicNorm.neg]

lemma mem_padicInt {r : ℚ} : r ∈ padicInt ↔ padicNorm 2 r ≤ 1 := Iff.rfl

lemma int_mem_padicInt (n : ℤ) : (n : ℚ) ∈ padicInt := by
  rw [mem_padicInt]; exact padicNorm.of_int n

lemma odd_pow_inv_mem {a : ℤ} (ha : a = 3 ∨ a = 5) (n : ℕ) :
    (1 / (a : ℚ) ^ n) ∈ padicInt := by
  rw [mem_padicInt]
  have hodd : Odd a := by rcases ha with rfl | rfl <;> decide
  have h1 : padicNorm 2 ((a ^ n : ℤ) : ℚ) = 1 := by
    rw [padicNorm.int_eq_one_iff]
    have := hodd.pow (n := n)
    exact fun h => (Int.not_even_iff_odd.mpr this) (even_iff_two_dvd.mpr (by exact_mod_cast h))
  have : (1 / (a : ℚ) ^ n) = 1 / ((a ^ n : ℤ) : ℚ) := by push_cast; rfl
  rw [this, padicNorm.div, padicNorm.one, h1]
  norm_num

lemma z_mem {a b : ℤ} {x : ℕ → ℤ} {z c : ℕ → ℚ}
    (ha : a = 3 ∨ a = 5)
    (hr : NativeRep a b x z c ∨ NormalizedRep a b x z c) (j : ℕ) :
    z j ∈ padicInt := by
  rcases hr with h | h
  · rw [(h j).1]; exact int_mem_padicInt _
  · rw [(h j).1]
    have : (x j : ℚ) / (a : ℚ) ^ o x j = (x j : ℚ) * (1 / (a : ℚ) ^ o x j) := by ring
    rw [this]
    exact mul_mem (int_mem_padicInt _) (odd_pow_inv_mem ha _)

lemma c_mem {a b : ℤ} {x : ℕ → ℤ} {z c : ℕ → ℚ}
    (ha : a = 3 ∨ a = 5)
    (hr : NativeRep a b x z c ∨ NormalizedRep a b x z c) (j : ℕ) :
    c j ∈ padicInt := by
  rcases hr with h | h
  · rw [(h j).2]
    have : ((e x j : ℕ) : ℚ) * (((a : ℚ) - 1) * x j + b) =
        (((e x j : ℤ) * ((a - 1) * x j + b) : ℤ) : ℚ) := by push_cast; ring
    rw [this]; exact int_mem_padicInt _
  · rw [(h j).2]
    have : (b : ℚ) * (e x j : ℚ) / (a : ℚ) ^ o x (j + 1) =
        (((b * (e x j : ℤ)) : ℤ) : ℚ) * (1 / (a : ℚ) ^ o x (j + 1)) := by
      push_cast; ring
    rw [this]
    exact mul_mem (int_mem_padicInt _) (odd_pow_inv_mem ha _)

lemma inModule_rowU {a b : ℤ} {M : ℕ} {x : ℕ → ℤ} {z c : ℕ → ℚ}
    (ha : a = 3 ∨ a = 5) (hp : IsShortcutPath a b M x)
    (hr : NativeRep a b x z c ∨ NormalizedRep a b x z c) :
    inModule M (x 0) (seriesE M c) (rowU M (seriesE M c) (z M)) := by
  refine ⟨⟨C (z M), ?_⟩, ?_⟩
  · simp only [rowU]; ring
  · have := endpoint_E ha hp hr
    simp only [rowU, eval_one, eval_sub, eval_mul, eval_C, eval_pow, eval_X]
    linear_combination this

lemma inModule_rowV (M : ℕ) (x0 : ℤ) (E : ℚ[X]) : inModule M x0 E (rowV M) := by
  refine ⟨⟨-(X - C 2), ?_⟩, ?_⟩
  · simp only [rowV]; ring
  · simp [rowV]

lemma module_span {a b : ℤ} {M : ℕ} {x : ℕ → ℤ} {z c : ℕ → ℚ}
    (ha : a = 3 ∨ a = 5) (hp : IsShortcutPath a b M x)
    (hr : NativeRep a b x z c ∨ NormalizedRep a b x z c)
    (p : ℚ[X] × ℚ[X]) (hpm : inModule M (x 0) (seriesE M c) p) :
    ∃ s t : ℚ[X], p = s • rowU M (seriesE M c) (z M) + t • rowV M := by
  obtain ⟨⟨S, hS⟩, hsrc⟩ := hpm
  have hend := endpoint_E ha hp hr
  have hP : p.2 = p.1 * seriesE M c - X ^ M * S := by linear_combination -hS
  have hev : p.2.eval 2 = p.1.eval 2 * (seriesE M c).eval 2 - 2 ^ M * S.eval 2 := by
    rw [hP]; simp
  have hS2 : S.eval 2 = z M * p.1.eval 2 := by
    have h2 : (2 : ℚ) ^ M ≠ 0 := by positivity
    apply mul_left_cancel₀ h2
    rw [hev] at hsrc
    linear_combination -hsrc + p.1.eval 2 * hend
  have hroot : (S - C (z M) * p.1).IsRoot 2 := by
    simp [hS2]
  obtain ⟨W, hW⟩ := dvd_iff_isRoot.mpr hroot
  refine ⟨p.1, -W, ?_⟩
  apply Prod.ext
  · simp [rowU, rowV]
  · simp only [rowU, rowV, Prod.snd_add, Prod.smul_snd, smul_eq_mul]
    rw [hP]
    linear_combination (-(X ^ M : ℚ[X])) * hW

lemma module_indep {M : ℕ} (E : ℚ[X]) (zM : ℚ) (s t : ℚ[X])
    (h : s • rowU M E zM + t • rowV M = 0) : s = 0 ∧ t = 0 := by
  have h1 := congrArg Prod.fst h
  have h2 := congrArg Prod.snd h
  simp only [rowU, rowV, Prod.fst_add, Prod.smul_fst, smul_eq_mul, mul_one, mul_zero,
    add_zero, Prod.fst_zero] at h1
  subst h1
  simp only [rowU, rowV, Prod.snd_add, Prod.smul_snd, smul_eq_mul, zero_mul, zero_add,
    Prod.snd_zero] at h2
  refine ⟨rfl, ?_⟩
  rcases mul_eq_zero.mp h2 with h | h
  · exact h
  · exfalso
    rcases mul_eq_zero.mp h with h | h
    · exact X_sub_C_ne_zero 2 h
    · exact pow_ne_zero _ X_ne_zero h

/-! Leading positions and the reduction of rows. -/

/-- `deg f < n`, in coefficient form. -/
def Bd (f : ℚ[X]) (n : ℕ) : Prop :=
  ∀ m, n ≤ m → f.coeff m = 0

lemma Bd.mono {f : ℚ[X]} {n n' : ℕ} (h : Bd f n) (hn : n ≤ n') : Bd f n' :=
  fun m hm => h m (hn.trans hm)

lemma Bd.sub {f g : ℚ[X]} {n : ℕ} (hf : Bd f n) (hg : Bd g n) : Bd (f - g) n := by
  intro m hm
  rw [coeff_sub, hf m hm, hg m hm]; simp

lemma Bd.zero (n : ℕ) : Bd 0 n := by
  intro m _; simp

lemma Bd.mulMon {f : ℚ[X]} {n : ℕ} (α : ℚ) (e : ℕ) (hf : Bd f n) :
    Bd (C α * X ^ e * f) (n + e) := by
  intro m hm
  rw [mul_assoc, coeff_C_mul, coeff_X_pow_mul']
  by_cases h : e ≤ m
  · rw [if_pos h, hf _ (by omega)]; simp
  · omega

lemma coeff_mulMon (α : ℚ) (e d : ℕ) (f : ℚ[X]) :
    coeff (C α * X ^ e * f) (d + e) = α * coeff f d := by
  rw [mul_assoc, coeff_C_mul, coeff_X_pow_mul]

lemma kill_coeff {A : ℚ[X]} {δ n : ℕ} (f : ℚ[X]) (hA : A.coeff δ ≠ 0) (hδ : δ ≤ n) :
    coeff (f - C (coeff f n / A.coeff δ) * X ^ (n - δ) * A) n = 0 := by
  obtain ⟨e, rfl⟩ := Nat.exists_eq_add_of_le hδ
  rw [coeff_sub, Nat.add_sub_cancel_left, coeff_mulMon]
  field_simp
  ring

lemma coeff_seriesE (M : ℕ) (c : ℕ → ℚ) (m : ℕ) :
    (seriesE M c).coeff m = if m < M then c m else 0 := by
  simp [seriesE, finset_sum_coeff, coeff_C_mul, coeff_X_pow]

lemma Bd_seriesE (M : ℕ) (c : ℕ → ℚ) : Bd (seriesE M c) M := by
  intro m hm
  rw [coeff_seriesE, if_neg (by omega)]

lemma comp_sub (r s : ℚ[X] × ℚ[X]) (k : Bool) : comp (r - s) k = comp r k - comp s k := by
  cases k <;> simp [comp]

lemma comp_smul (q : ℚ[X]) (r : ℚ[X] × ℚ[X]) (k : Bool) : comp (q • r) k = q * comp r k := by
  cases k <;> simp [comp]

lemma comp_zero_iff (r : ℚ[X] × ℚ[X]) : r = 0 ↔ comp r false = 0 ∧ comp r true = 0 := by
  constructor
  · rintro rfl; simp [comp]
  · rintro ⟨h1, h2⟩
    exact Prod.ext h1 h2

/-- Coefficient form of the leading position. -/
def LeadC (R : ℚ[X] × ℚ[X]) (δ : ℕ) (k : Bool) : Prop :=
  (comp R k).coeff δ ≠ 0 ∧ ∀ j : Bool, Bd (comp R j) (if j ≤ k then δ + 1 else δ)

/-- Strictly below the position `(δ, k)`. -/
def LtC (R : ℚ[X] × ℚ[X]) (δ : ℕ) (k : Bool) : Prop :=
  ∀ j : Bool, Bd (comp R j) (if j < k then δ + 1 else δ)

lemma Bd_of_natDegree {f : ℚ[X]} {n : ℕ} (h : f.natDegree < n) : Bd f n := by
  intro m hm
  exact coeff_eq_zero_of_natDegree_lt (by omega)

lemma natDegree_lt_of_Bd {f : ℚ[X]} {n : ℕ} (hf : f ≠ 0) (h : Bd f n) : f.natDegree < n := by
  by_contra hlt
  have := h f.natDegree (by omega)
  exact hf (leadingCoeff_eq_zero.mp this)

lemma isLead_iff {R : ℚ[X] × ℚ[X]} {δ : ℕ} {k : Bool} : IsLead R δ k ↔ LeadC R δ k := by
  constructor
  · rintro ⟨h0, hd, h⟩
    refine ⟨?_, fun j => ?_⟩
    · rw [← hd]; exact leadingCoeff_ne_zero.mpr h0
    · by_cases hz : comp R j = 0
      · rw [hz]; exact Bd.zero _
      · rcases h j hz with h1 | ⟨h1, h2⟩
        · apply Bd.mono (Bd_of_natDegree h1)
          split_ifs <;> omega
        · rw [if_pos h2]; exact Bd_of_natDegree (by omega)
  · rintro ⟨h0, h⟩
    have hk : comp R k ≠ 0 := fun hz => h0 (by rw [hz]; simp)
    have hd : (comp R k).natDegree = δ := by
      apply le_antisymm
      · have := natDegree_lt_of_Bd hk (h k)
        rw [if_pos le_rfl] at this; omega
      · exact le_natDegree_of_ne_zero h0
    refine ⟨hk, hd, fun j hj => ?_⟩
    by_cases hjk : j ≤ k
    · have := natDegree_lt_of_Bd hj (h j)
      rw [if_pos hjk] at this
      rcases Nat.lt_or_ge (comp R j).natDegree δ with h1 | h1
      · exact Or.inl h1
      · exact Or.inr ⟨by omega, hjk⟩
    · left
      have := natDegree_lt_of_Bd hj (h j)
      rw [if_neg hjk] at this; exact this

def rankPos (δ : ℕ) (k : Bool) : ℕ := 2 * δ + k.toNat

lemma lead_exists {r : ℚ[X] × ℚ[X]} (hr : r ≠ 0) : ∃ δ k, LeadC r δ k := by
  by_cases hb : r.2 ≠ 0 ∧ (r.1 = 0 ∨ r.1.natDegree ≤ r.2.natDegree)
  · refine ⟨r.2.natDegree, true, ?_, fun j => ?_⟩
    · simpa [comp] using leadingCoeff_ne_zero.mpr hb.1
    · cases j
      · simp only [comp, cond_false, Bool.false_le, if_true]
        rcases hb.2 with h | h
        · rw [h]; exact Bd.zero _
        · exact Bd_of_natDegree (by omega)
      · simp only [comp, cond_true, le_refl, if_true]
        exact Bd_of_natDegree (by omega)
  · have ha : r.1 ≠ 0 := by
      intro h1
      apply hr
      apply Prod.ext h1
      by_contra h2
      exact hb ⟨h2, Or.inl h1⟩
    have hlt : r.2 = 0 ∨ r.2.natDegree < r.1.natDegree := by
      by_contra hcon
      push_neg at hcon
      exact hb ⟨hcon.1, Or.inr hcon.2⟩
    refine ⟨r.1.natDegree, false, ?_, fun j => ?_⟩
    · simpa [comp] using leadingCoeff_ne_zero.mpr ha
    · cases j
      · simp only [comp, cond_false, le_refl, if_true]
        exact Bd_of_natDegree (by omega)
      · simp only [comp, cond_true]
        rw [if_neg (by decide)]
        rcases hlt with h | h
        · rw [h]; exact Bd.zero _
        · exact Bd_of_natDegree h

lemma lead_of_ltC {r : ℚ[X] × ℚ[X]} {δ : ℕ} {k : Bool} (hr : r ≠ 0) (h : LtC r δ k) :
    ∃ δ' k', LeadC r δ' k' ∧ rankPos δ' k' < rankPos δ k := by
  obtain ⟨δ', k', hl⟩ := lead_exists hr
  refine ⟨δ', k', hl, ?_⟩
  have h1 : δ' < (if k' < k then δ + 1 else δ) := by
    by_contra hc
    exact hl.1 (h k' δ' (by omega))
  unfold rankPos
  revert h1
  cases k <;> cases k' <;> simp +decide <;> omega

lemma step_lead {P Q : ℚ[X] × ℚ[X]} {δP δQ : ℕ} {k : Bool} (hP : LeadC P δP k)
    (hQ : LeadC Q δQ k) (h : δQ ≤ δP) : ∃ m : ℚ[X], LtC (P - m • Q) δP k := by
  refine ⟨C ((comp P k).coeff δP / (comp Q k).coeff δQ) * X ^ (δP - δQ), fun j => ?_⟩
  rw [comp_sub, comp_smul]
  have hQj := Bd.mulMon ((comp P k).coeff δP / (comp Q k).coeff δQ) (δP - δQ) (hQ.2 j)
  have hPj := hP.2 j
  by_cases hjk : j = k
  · subst hjk
    simp only [le_refl, if_true, lt_irrefl, if_false] at hPj hQj ⊢
    intro n hn
    rcases Nat.eq_or_lt_of_le hn with rfl | hlt
    · exact kill_coeff (comp P j) hQ.1 h
    · exact Bd.sub hPj (hQj.mono (by omega)) n (by omega)
  · cases j <;> cases k <;> first | exact absurd rfl hjk | skip
    · simp +decide at hPj hQj ⊢
      exact Bd.sub hPj (hQj.mono (by omega))
    · simp +decide at hPj hQj ⊢
      exact Bd.sub hPj (hQj.mono (by omega))

lemma det_ne {R1 R2 : ℚ[X] × ℚ[X]} {m : ℚ[X]}
    (h : R1.1 * R2.2 - R1.2 * R2.1 ≠ 0) :
    (R1 - m • R2).1 * R2.2 - (R1 - m • R2).2 * R2.1 ≠ 0 := by
  intro h'
  apply h
  simp only [Prod.fst_sub, Prod.snd_sub, Prod.smul_fst, Prod.smul_snd, smul_eq_mul] at h'
  linear_combination h'

lemma ne_zero_of_det {R1 R2 : ℚ[X] × ℚ[X]} (h : R1.1 * R2.2 - R1.2 * R2.1 ≠ 0) :
    R1 ≠ 0 := by
  rintro rfl
  simp at h

lemma ne_zero_of_det' {R1 R2 : ℚ[X] × ℚ[X]} (h : R1.1 * R2.2 - R1.2 * R2.1 ≠ 0) :
    R2 ≠ 0 := by
  rintro rfl
  simp at h

lemma reduce_exists : ∀ N : ℕ, ∀ (R1 R2 : ℚ[X] × ℚ[X]) (δ1 δ2 : ℕ) (k1 k2 : Bool),
    LeadC R1 δ1 k1 → LeadC R2 δ2 k2 → rankPos δ1 k1 + rankPos δ2 k2 = N →
    R1.1 * R2.2 - R1.2 * R2.1 ≠ 0 →
    ∃ (S1 S2 : ℚ[X] × ℚ[X]) (δ1' δ2' : ℕ) (k1' k2' : Bool),
      LeadC S1 δ1' k1' ∧ LeadC S2 δ2' k2' ∧ k1' ≠ k2' ∧
      ∃ s t u w : ℚ[X], S1 = s • R1 + t • R2 ∧ S2 = u • R1 + w • R2 ∧
        s * w - t * u = 1 := by
  intro N
  induction N using Nat.strong_induction_on with
  | _ N ih =>
    intro R1 R2 δ1 δ2 k1 k2 h1 h2 hN hdet
    by_cases hk : k1 = k2
    · subst hk
      by_cases hδ : δ2 ≤ δ1
      · obtain ⟨m, hm⟩ := step_lead h1 h2 hδ
        have hne : R1 - m • R2 ≠ 0 := by
          intro hz
          apply hdet
          rw [sub_eq_zero] at hz
          rw [hz]; simp only [Prod.smul_fst, Prod.smul_snd, smul_eq_mul]; ring
        obtain ⟨δ', k', hl, hr⟩ := lead_of_ltC hne hm
        obtain ⟨S1, S2, a1, a2, b1, b2, hS1, hS2, hb, s, t, u, w, e1, e2, e3⟩ :=
          ih (rankPos δ' k' + rankPos δ2 k1) (by omega) (R1 - m • R2) R2 δ' δ2 k' k1 hl h2 rfl
            (det_ne hdet)
        refine ⟨S1, S2, a1, a2, b1, b2, hS1, hS2, hb, s, t - s * m, u, w - u * m, ?_, ?_, ?_⟩
        · rw [e1]; apply Prod.ext <;> simp <;> ring
        · rw [e2]; apply Prod.ext <;> simp <;> ring
        · linear_combination e3
      · have hδ' : δ1 ≤ δ2 := by omega
        obtain ⟨m, hm⟩ := step_lead h2 h1 hδ'
        have hne : R2 - m • R1 ≠ 0 := by
          intro hz
          apply hdet
          rw [sub_eq_zero] at hz
          rw [hz]; simp only [Prod.smul_fst, Prod.smul_snd, smul_eq_mul]; ring
        obtain ⟨δ', k', hl, hr⟩ := lead_of_ltC hne hm
        have hdet' : R1.1 * (R2 - m • R1).2 - R1.2 * (R2 - m • R1).1 ≠ 0 := by
          intro h'
          apply hdet
          simp only [Prod.fst_sub, Prod.snd_sub, Prod.smul_fst, Prod.smul_snd,
            smul_eq_mul] at h'
          linear_combination h'
        obtain ⟨S1, S2, a1, a2, b1, b2, hS1, hS2, hb, s, t, u, w, e1, e2, e3⟩ :=
          ih (rankPos δ1 k1 + rankPos δ' k') (by omega) R1 (R2 - m • R1) δ1 δ' k1 k' h1 hl rfl
            hdet'
        refine ⟨S1, S2, a1, a2, b1, b2, hS1, hS2, hb, s - t * m, t, u - w * m, w, ?_, ?_, ?_⟩
        · rw [e1]; apply Prod.ext <;> simp <;> ring
        · rw [e2]; apply Prod.ext <;> simp <;> ring
        · linear_combination e3
    · refine ⟨R1, R2, δ1, δ2, k1, k2, h1, h2, hk, 1, 0, 0, 1, ?_, ?_, by ring⟩
      · simp
      · simp

lemma reduce_S3 {A1 A2 : ℚ[X]} {δA δB : ℕ} (hA : A2.coeff δA ≠ 0)
    (hA1 : Bd A1 (δA + 1)) (hA2 : Bd A2 (δA + 1)) :
    ∀ n : ℕ, ∀ r1 r2 : ℚ[X], Bd r1 δB → Bd r2 n → n ≤ δB →
      ∃ a : ℚ[X], Bd (r2 - a * A2) δA ∧ Bd (r1 - a * A1) δB := by
  intro n
  induction n with
  | zero =>
    intro r1 r2 h1 h2 _
    exact ⟨0, by simpa using h2.mono (Nat.zero_le _), by simpa using h1⟩
  | succ n ih =>
    intro r1 r2 h1 h2 hn
    by_cases hδ : n + 1 ≤ δA
    · exact ⟨0, by simpa using h2.mono hδ, by simpa using h1⟩
    · have hδ' : δA ≤ n := by omega
      have hm2 := Bd.mulMon (coeff r2 n / A2.coeff δA) (n - δA) hA2
      have hm1 := Bd.mulMon (coeff r2 n / A2.coeff δA) (n - δA) hA1
      have hr2 : Bd (r2 - C (coeff r2 n / A2.coeff δA) * X ^ (n - δA) * A2) n := by
        intro m hm
        rcases Nat.eq_or_lt_of_le hm with rfl | hlt
        · exact kill_coeff r2 hA hδ'
        · exact Bd.sub h2 (hm2.mono (by omega)) m (by omega)
      have hr1 : Bd (r1 - C (coeff r2 n / A2.coeff δA) * X ^ (n - δA) * A1) δB :=
        Bd.sub h1 (hm1.mono (by omega))
      obtain ⟨a', ha2, ha1⟩ := ih _ _ hr1 hr2 (by omega)
      refine ⟨C (coeff r2 n / A2.coeff δA) * X ^ (n - δA) + a', ?_, ?_⟩
      · have : r2 - (C (coeff r2 n / A2.coeff δA) * X ^ (n - δA) + a') * A2 =
            (r2 - C (coeff r2 n / A2.coeff δA) * X ^ (n - δA) * A2) - a' * A2 := by ring
        rw [this]; exact ha2
      · have : r1 - (C (coeff r2 n / A2.coeff δA) * X ^ (n - δA) + a') * A1 =
            (r1 - C (coeff r2 n / A2.coeff δA) * X ^ (n - δA) * A1) - a' * A1 := by ring
        rw [this]; exact ha1

lemma reduce_S4 {B1 B2 : ℚ[X]} {δA δB : ℕ} (hB : B1.coeff δB ≠ 0)
    (hB1 : Bd B1 (δB + 1)) (hB2 : Bd B2 δB) :
    ∀ n : ℕ, ∀ r1 r2 : ℚ[X], Bd r2 δA → Bd r1 n → n ≤ δA →
      ∃ b : ℚ[X], Bd (r1 - b * B1) δB ∧ Bd (r2 - b * B2) δA := by
  intro n
  induction n with
  | zero =>
    intro r1 r2 h2 h1 _
    exact ⟨0, by simpa using h1.mono (Nat.zero_le _), by simpa using h2⟩
  | succ n ih =>
    intro r1 r2 h2 h1 hn
    by_cases hδ : n + 1 ≤ δB
    · exact ⟨0, by simpa using h1.mono hδ, by simpa using h2⟩
    · have hδ' : δB ≤ n := by omega
      have hm1 := Bd.mulMon (coeff r1 n / B1.coeff δB) (n - δB) hB1
      have hm2 := Bd.mulMon (coeff r1 n / B1.coeff δB) (n - δB) hB2
      have hr1 : Bd (r1 - C (coeff r1 n / B1.coeff δB) * X ^ (n - δB) * B1) n := by
        intro m hm
        rcases Nat.eq_or_lt_of_le hm with rfl | hlt
        · exact kill_coeff r1 hB hδ'
        · exact Bd.sub h1 (hm1.mono (by omega)) m (by omega)
      have hr2 : Bd (r2 - C (coeff r1 n / B1.coeff δB) * X ^ (n - δB) * B2) δA :=
        Bd.sub h2 (hm2.mono (by omega))
      obtain ⟨b', hb1, hb2⟩ := ih _ _ hr2 hr1 (by omega)
      refine ⟨C (coeff r1 n / B1.coeff δB) * X ^ (n - δB) + b', ?_, ?_⟩
      · have : r1 - (C (coeff r1 n / B1.coeff δB) * X ^ (n - δB) + b') * B1 =
            (r1 - C (coeff r1 n / B1.coeff δB) * X ^ (n - δB) * B1) - b' * B1 := by ring
        rw [this]; exact hb1
      · have : r2 - (C (coeff r1 n / B1.coeff δB) * X ^ (n - δB) + b') * B2 =
            (r2 - C (coeff r1 n / B1.coeff δB) * X ^ (n - δB) * B2) - b' * B2 := by ring
        rw [this]; exact hb2

lemma reduceB {A1 A2 B1 B2 : ℚ[X]} {δA δB : ℕ} (hA : A2.coeff δA ≠ 0)
    (hA1 : Bd A1 (δA + 1)) (hA2 : Bd A2 (δA + 1)) (hB : B1.coeff δB ≠ 0)
    (hB1 : Bd B1 (δB + 1)) (hB2 : Bd B2 δB) :
    ∀ N : ℕ, ∀ r1 r2 : ℚ[X], Bd r1 N → Bd r2 N →
      ∃ a b : ℚ[X], Bd (r2 - a * A2 - b * B2) δA ∧ Bd (r1 - a * A1 - b * B1) δB := by
  intro N
  induction N with
  | zero =>
    intro r1 r2 h1 h2
    exact ⟨0, 0, by simpa using h2.mono (Nat.zero_le _), by simpa using h1.mono (Nat.zero_le _)⟩
  | succ N ih =>
    intro r1 r2 h1 h2
    by_cases hdA : δA ≤ N
    · by_cases hdB : δB ≤ N
      · -- both pivots reachable: kill the top coefficients
        have hmA2 := Bd.mulMon (coeff r2 N / A2.coeff δA) (N - δA) hA2
        have hmA1 := Bd.mulMon (coeff r2 N / A2.coeff δA) (N - δA) hA1
        have hr2 : Bd (r2 - C (coeff r2 N / A2.coeff δA) * X ^ (N - δA) * A2) N := by
          intro m hm
          rcases Nat.eq_or_lt_of_le hm with rfl | hlt
          · exact kill_coeff r2 hA hdA
          · exact Bd.sub h2 (hmA2.mono (by omega)) m (by omega)
        have hr1 : Bd (r1 - C (coeff r2 N / A2.coeff δA) * X ^ (N - δA) * A1) (N + 1) :=
          Bd.sub h1 (hmA1.mono (by omega))
        set r1' := r1 - C (coeff r2 N / A2.coeff δA) * X ^ (N - δA) * A1 with hr1'
        set r2' := r2 - C (coeff r2 N / A2.coeff δA) * X ^ (N - δA) * A2 with hr2'
        have hmB1 := Bd.mulMon (coeff r1' N / B1.coeff δB) (N - δB) hB1
        have hmB2 := Bd.mulMon (coeff r1' N / B1.coeff δB) (N - δB) hB2
        have hs1 : Bd (r1' - C (coeff r1' N / B1.coeff δB) * X ^ (N - δB) * B1) N := by
          intro m hm
          rcases Nat.eq_or_lt_of_le hm with rfl | hlt
          · exact kill_coeff r1' hB hdB
          · exact Bd.sub hr1 (hmB1.mono (by omega)) m (by omega)
        have hs2 : Bd (r2' - C (coeff r1' N / B1.coeff δB) * X ^ (N - δB) * B2) N :=
          Bd.sub hr2 (hmB2.mono (by omega))
        obtain ⟨a', b', ha2, ha1⟩ := ih _ _ hs1 hs2
        refine ⟨C (coeff r2 N / A2.coeff δA) * X ^ (N - δA) + a',
          C (coeff r1' N / B1.coeff δB) * X ^ (N - δB) + b', ?_, ?_⟩
        · have : r2 - (C (coeff r2 N / A2.coeff δA) * X ^ (N - δA) + a') * A2 -
              (C (coeff r1' N / B1.coeff δB) * X ^ (N - δB) + b') * B2 =
              (r2' - C (coeff r1' N / B1.coeff δB) * X ^ (N - δB) * B2) - a' * A2 - b' * B2 := by
            rw [hr2']; ring
          rw [this]; exact ha2
        · have : r1 - (C (coeff r2 N / A2.coeff δA) * X ^ (N - δA) + a') * A1 -
              (C (coeff r1' N / B1.coeff δB) * X ^ (N - δB) + b') * B1 =
              (r1' - C (coeff r1' N / B1.coeff δB) * X ^ (N - δB) * B1) - a' * A1 - b' * B1 := by
            rw [hr1']; ring
          rw [this]; exact ha1
      · obtain ⟨a, ha2, ha1⟩ :=
          reduce_S3 (δB := δB) hA hA1 hA2 (N + 1) r1 r2 (h1.mono (by omega)) h2 (by omega)
        exact ⟨a, 0, by simpa using ha2, by simpa using ha1⟩
    · by_cases hdB : δB ≤ N
      · obtain ⟨b, hb1, hb2⟩ :=
          reduce_S4 (δA := δA) hB hB1 hB2 (N + 1) r1 r2 (h2.mono (by omega)) h1 (by omega)
        exact ⟨0, b, by simpa using hb2, by simpa using hb1⟩
      · exact ⟨0, 0, by simpa using h2.mono (by omega), by simpa using h1.mono (by omega)⟩

lemma reduce_rows {R1 R2 : ℚ[X] × ℚ[X]} {δ1 δ2 : ℕ} {k1 k2 : Bool}
    (h1 : LeadC R1 δ1 k1) (h2 : LeadC R2 δ2 k2) (hk : k1 ≠ k2) (r : ℚ[X] × ℚ[X]) :
    ∃ q1 q2 : ℚ[X], Bd (comp (r - q1 • R1 - q2 • R2) k1) δ1 ∧
      Bd (comp (r - q1 • R1 - q2 • R2) k2) δ2 := by
  have hN : ∃ N, Bd r.1 N ∧ Bd r.2 N := by
    refine ⟨max (r.1.natDegree + 1) (r.2.natDegree + 1), Bd_of_natDegree ?_, Bd_of_natDegree ?_⟩
    · omega
    · omega
  obtain ⟨N, hN1, hN2⟩ := hN
  cases k1 <;> cases k2
  · exact absurd rfl hk
  · -- R1 has pivot column 0, R2 has pivot column 1
    have a1 := h2.1
    have a2 := h2.2 false
    have a3 := h2.2 true
    have b1 := h1.1
    have b2 := h1.2 false
    have b3 := h1.2 true
    simp +decide [comp] at a1 a2 a3 b1 b2 b3
    obtain ⟨a, b, ha, hb⟩ := reduceB a1 a2 a3 b1 b2 b3 N r.1 r.2 hN1 hN2
    refine ⟨b, a, ?_, ?_⟩
    · have : (r.1 - a * R2.1 - b * R1.1) = r.1 - b * R1.1 - a * R2.1 := by ring
      simpa [comp, this] using hb
    · have : (r.2 - a * R2.2 - b * R1.2) = r.2 - b * R1.2 - a * R2.2 := by ring
      simpa [comp, this] using ha
  · have a1 := h1.1
    have a2 := h1.2 false
    have a3 := h1.2 true
    have b1 := h2.1
    have b2 := h2.2 false
    have b3 := h2.2 true
    simp +decide [comp] at a1 a2 a3 b1 b2 b3
    obtain ⟨a, b, ha, hb⟩ := reduceB a1 a2 a3 b1 b2 b3 N r.1 r.2 hN1 hN2
    refine ⟨a, b, ?_, ?_⟩
    · simpa [comp] using ha
    · simpa [comp] using hb
  · exact absurd rfl hk

lemma coeff_rowV (M : ℕ) (m : ℕ) :
    ((X - C (2 : ℚ)) * X ^ M).coeff m =
      (if m = M + 1 then 1 else 0) - 2 * (if m = M then 1 else 0) := by
  have : (X - C (2 : ℚ)) * X ^ M = X ^ (M + 1) - C 2 * X ^ M := by ring
  rw [this, coeff_sub, coeff_X_pow, coeff_C_mul, coeff_X_pow]

lemma leadC_rowU (M : ℕ) (E : ℚ[X]) (zM : ℚ) (hE : Bd E M) (hz : zM ≠ 0) :
    LeadC (rowU M E zM) M true := by
  have hF : Bd (E - C zM * X ^ M) (M + 1) := by
    intro m hm
    rw [coeff_sub, hE m (by omega), coeff_C_mul, coeff_X_pow, if_neg (by omega)]; simp
  refine ⟨?_, fun j => ?_⟩
  · simp only [comp, rowU, cond_true, coeff_sub, hE M le_rfl, coeff_C_mul, coeff_X_pow_self]
    simpa using hz
  · cases j
    · simp only [comp, rowU, cond_false, Bool.false_le, if_true]
      intro m hm
      rw [coeff_one, if_neg (by omega)]
    · simpa [comp, rowU] using hF

lemma leadC_rowV (M : ℕ) : LeadC (rowV M) (M + 1) true := by
  refine ⟨?_, fun j => ?_⟩
  · simp [comp, rowV, coeff_rowV]
  · cases j
    · simp only [comp, rowV, cond_false]
      exact Bd.zero _
    · simp only [comp, rowV, cond_true, le_refl, if_true]
      intro m hm
      rw [coeff_rowV, if_neg (by omega), if_neg (by omega)]; simp

lemma det_rows (M : ℕ) (E : ℚ[X]) (zM : ℚ) :
    (rowU M E zM).1 * (rowV M).2 - (rowU M E zM).2 * (rowV M).1 =
      (X - C 2) * X ^ M := by
  simp [rowU, rowV]

lemma rowDet_ne (M : ℕ) (E : ℚ[X]) (zM : ℚ) :
    (rowU M E zM).1 * (rowV M).2 - (rowU M E zM).2 * (rowV M).1 ≠ 0 := by
  rw [det_rows]
  exact mul_ne_zero (X_sub_C_ne_zero 2) (pow_ne_zero _ X_ne_zero)

lemma reduced_exists {a b : ℤ} {M : ℕ} {x : ℕ → ℤ} {z c : ℕ → ℚ}
    (ha : a = 3 ∨ a = 5) (hp : IsShortcutPath a b M x)
    (hr : NativeRep a b x z c ∨ NormalizedRep a b x z c) :
    ∃ (R1 R2 : ℚ[X] × ℚ[X]) (δ1 δ2 : ℕ) (k1 k2 : Bool),
      Reduced (rowU M (seriesE M c) (z M)) (rowV M) R1 R2 δ1 δ2 k1 k2 := by
  obtain ⟨S1, S2, δ1, δ2, k1, k2, h1, h2, hk, s, t, u, w, e1, e2, e3⟩ :=
    reduce_exists _ (rowU M (seriesE M c) (z M)) (rowV M) M (M + 1) true true
      (leadC_rowU M _ _ (Bd_seriesE M c) (z_ne_zero ha hp hr)) (leadC_rowV M) rfl
      (rowDet_ne M _ _)
  exact ⟨S1, S2, δ1, δ2, k1, k2, ⟨s, t, u, w, e1, e2, e3⟩, isLead_iff.mpr h1,
    isLead_iff.mpr h2, hk⟩

lemma Bd.mul {f g : ℚ[X]} {a b : ℕ} (hf : Bd f a) (hg : Bd g b) :
    Bd (f * g) (a + b - 1) := by
  intro m hm
  rw [coeff_mul]
  apply Finset.sum_eq_zero
  intro ij hij
  rw [Finset.HasAntidiagonal.mem_antidiagonal] at hij
  by_cases h1 : a ≤ ij.1
  · rw [hf _ h1]; simp
  · rw [hg ij.2 (by omega)]; simp

lemma natDegree_le_of_Bd {f : ℚ[X]} {n : ℕ} (h : Bd f (n + 1)) : f.natDegree ≤ n :=
  natDegree_le_iff_coeff_eq_zero.mpr (fun N hN => h N (by omega))

/-- The determinant of two rows with pivots in columns `0` and `1`. -/
lemma det_pivot {P Q : ℚ[X] × ℚ[X]} {δP δQ : ℕ} (hP : LeadC P δP false)
    (hQ : LeadC Q δQ true) :
    (P.1 * Q.2 - P.2 * Q.1).coeff (δP + δQ) ≠ 0 ∧
      Bd (P.1 * Q.2 - P.2 * Q.1) (δP + δQ + 1) := by
  have a1 := hP.1
  have a2 := hP.2 false
  have a3 := hP.2 true
  have b1 := hQ.1
  have b2 := hQ.2 false
  have b3 := hQ.2 true
  simp +decide [comp] at a1 a2 a3 b1 b2 b3
  have h1 : Bd (P.1 * Q.2) (δP + δQ + 1) := by
    have := Bd.mul a2 b3
    exact this.mono (by omega)
  have h2 : Bd (P.2 * Q.1) (δP + δQ) := by
    have := Bd.mul a3 b2
    exact this.mono (by omega)
  refine ⟨?_, Bd.sub h1 (h2.mono (by omega))⟩
  rw [coeff_sub, h2 _ le_rfl, sub_zero,
    coeff_mul_add_eq_of_natDegree_le (natDegree_le_of_Bd a2) (natDegree_le_of_Bd b3)]
  exact mul_ne_zero a1 b1

lemma coeff_rowV_top (M : ℕ) : Bd ((X - C (2 : ℚ)) * X ^ M) (M + 2) := by
  intro m hm
  rw [coeff_rowV, if_neg (by omega), if_neg (by omega)]; simp

lemma pivot_sum {a b : ℤ} {M : ℕ} {x : ℕ → ℤ} {z c : ℕ → ℚ}
    {R1 R2 : ℚ[X] × ℚ[X]} {δ1 δ2 : ℕ} {k1 k2 : Bool}
    (hred : Reduced (rowU M (seriesE M c) (z M)) (rowV M) R1 R2 δ1 δ2 k1 k2) :
    R1.1 * R2.2 - R1.2 * R2.1 = (X - C 2) * X ^ M ∧ δ1 + δ2 = M + 1 := by
  obtain ⟨⟨s, t, u, w, e1, e2, e3⟩, hl1, hl2, hk⟩ := hred
  have hdet : R1.1 * R2.2 - R1.2 * R2.1 = (X - C 2) * X ^ M := by
    rw [← det_rows M (seriesE M c) (z M), e1, e2]
    simp only [Prod.fst_add, Prod.snd_add, Prod.smul_fst, Prod.smul_snd, smul_eq_mul]
    linear_combination (rowU M (seriesE M c) (z M)).1 * (rowV M).2 * e3 -
      (rowU M (seriesE M c) (z M)).2 * (rowV M).1 * e3
  refine ⟨hdet, ?_⟩
  have hD : ∃ N, (R1.1 * R2.2 - R1.2 * R2.1).coeff N ≠ 0 ∧
      Bd (R1.1 * R2.2 - R1.2 * R2.1) (N + 1) ∧ N = δ1 + δ2 := by
    rw [isLead_iff] at hl1 hl2
    cases k1 <;> cases k2
    · exact absurd rfl hk
    · obtain ⟨h1, h2⟩ := det_pivot hl1 hl2
      exact ⟨_, h1, h2, rfl⟩
    · obtain ⟨h1, h2⟩ := det_pivot hl2 hl1
      have e : R1.1 * R2.2 - R1.2 * R2.1 = -(R2.1 * R1.2 - R2.2 * R1.1) := by ring
      refine ⟨δ2 + δ1, ?_, ?_, by omega⟩
      · rw [e, coeff_neg]; exact neg_ne_zero.mpr h1
      · rw [e]; intro m hm; rw [coeff_neg, h2 m hm]; simp
    · exact absurd rfl hk
  obtain ⟨N, hN1, hN2, rfl⟩ := hD
  rw [hdet] at hN1 hN2
  have h3 := coeff_rowV M (M + 1)
  have h4 := coeff_rowV_top M
  by_contra hne
  rcases Nat.lt_or_gt_of_ne hne with hlt | hgt
  · have := hN2 (M + 1) (by omega)
    rw [h3] at this
    simp at this
  · have := h4 (δ1 + δ2) (by omega)
    exact hN1 this

lemma inModule_comb {M : ℕ} {x0 : ℤ} {E : ℚ[X]} {p q : ℚ[X] × ℚ[X]} (s t : ℚ[X])
    (hp : inModule M x0 E p) (hq : inModule M x0 E q) :
    inModule M x0 E (s • p + t • q) := by
  obtain ⟨⟨a, ha⟩, hsp⟩ := hp
  obtain ⟨⟨b, hb⟩, hsq⟩ := hq
  refine ⟨⟨s * a + t * b, ?_⟩, ?_⟩
  · simp only [Prod.fst_add, Prod.snd_add, Prod.smul_fst, Prod.smul_snd, smul_eq_mul]
    linear_combination s * ha + t * hb
  · simp only [Prod.fst_add, Prod.snd_add, Prod.smul_fst, Prod.smul_snd, smul_eq_mul,
      eval_add, eval_mul]
    linear_combination (s.eval 2) * hsp + (t.eval 2) * hsq

lemma reduced_inModule {a b : ℤ} {M : ℕ} {x : ℕ → ℤ} {z c : ℕ → ℚ}
    (ha : a = 3 ∨ a = 5) (hp : IsShortcutPath a b M x)
    (hr : NativeRep a b x z c ∨ NormalizedRep a b x z c)
    {R1 R2 : ℚ[X] × ℚ[X]} {δ1 δ2 : ℕ} {k1 k2 : Bool}
    (hred : Reduced (rowU M (seriesE M c) (z M)) (rowV M) R1 R2 δ1 δ2 k1 k2) :
    inModule M (x 0) (seriesE M c) R1 ∧ inModule M (x 0) (seriesE M c) R2 := by
  obtain ⟨⟨s, t, u, w, e1, e2, e3⟩, -, -, -⟩ := hred
  rw [e1, e2]
  exact ⟨inModule_comb s t (inModule_rowU ha hp hr) (inModule_rowV _ _ _),
    inModule_comb u w (inModule_rowU ha hp hr) (inModule_rowV _ _ _)⟩

lemma diff_source {M : ℕ} {x0 : ℤ} {E : ℚ[X]} {R1 R2 : ℚ[X] × ℚ[X]}
    (h1 : inModule M x0 E R1) (h2 : inModule M x0 E R2)
    (hdet : R1.1 * R2.2 - R1.2 * R2.1 = (X - C 2) * X ^ M) :
    (x0 : ℚ) * (diffC R1 R2).eval 2 + (diffD R1 R2).eval 2 = -2 ^ M := by
  have hd := congrArg (fun p => (derivative p).eval 2) hdet
  simp only [derivative_sub, derivative_mul, derivative_X, derivative_C, derivative_X_pow,
    eval_add, eval_sub, eval_mul, eval_pow, eval_X, eval_C, eval_one, eval_zero,
    one_mul, zero_mul, zero_add, sub_self, mul_zero, add_zero, eval_natCast] at hd
  have e1 := h1.2
  have e2 := h2.2
  unfold diffC diffD
  simp only [eval_sub, eval_mul]
  linear_combination (-1) * hd + (derivative R1.1).eval 2 * e2 - (derivative R2.1).eval 2 * e1

lemma diff_contact {M : ℕ} (hM : 1 ≤ M) {E : ℚ[X]} {R1 R2 : ℚ[X] × ℚ[X]}
    (h1 : X ^ M ∣ R1.1 * E - R1.2) (h2 : X ^ M ∣ R2.1 * E - R2.2) :
    X ^ (M - 1) ∣ diffC R1 R2 * E - diffD R1 R2 := by
  obtain ⟨n, rfl⟩ : ∃ n, M = n + 1 := ⟨M - 1, by omega⟩
  obtain ⟨Q1, hQ1⟩ := h1
  obtain ⟨Q2, hQ2⟩ := h2
  have d1 := congrArg derivative hQ1
  have d2 := congrArg derivative hQ2
  simp only [derivative_sub, derivative_mul, derivative_X_pow] at d1 d2
  refine ⟨R2.1 * (C ((n : ℚ) + 1) * Q1 + X * derivative Q1) -
    R1.1 * (C ((n : ℚ) + 1) * Q2 + X * derivative Q2), ?_⟩
  unfold diffC diffD
  simp only [Nat.add_sub_cancel, Nat.cast_add, Nat.cast_one] at d1 d2 ⊢
  linear_combination R2.1 * d1 - R1.1 * d2

lemma remainder_props {M : ℕ} {x0 : ℤ} {E : ℚ[X]} {R1 R2 : ℚ[X] × ℚ[X]}
    (h1 : inModule M x0 E R1) (h2 : inModule M x0 E R2) {C0 D : ℚ[X]}
    (hsrc : (x0 : ℚ) * C0.eval 2 + D.eval 2 = -2 ^ M)
    (hcon : X ^ (M - 1) ∣ C0 * E - D) {q1 q2 : ℚ[X]} :
    ∀ r : ℚ[X] × ℚ[X], r = (C0, D) - q1 • R1 - q2 • R2 →
      (x0 : ℚ) * r.1.eval 2 + r.2.eval 2 = -2 ^ M ∧ X ^ (M - 1) ∣ r.1 * E - r.2 := by
  intro r hr
  subst hr
  have hle : X ^ (M - 1) ∣ (X : ℚ[X]) ^ M := pow_dvd_pow _ (Nat.sub_le M 1)
  refine ⟨?_, ?_⟩
  · simp only [Prod.fst_sub, Prod.snd_sub, Prod.smul_fst, Prod.smul_snd, smul_eq_mul,
      eval_sub, eval_mul]
    linear_combination hsrc - (q1.eval 2) * h1.2 - (q2.eval 2) * h2.2
  · have e : (((C0, D) - q1 • R1 - q2 • R2).1 * E - ((C0, D) - q1 • R1 - q2 • R2).2) =
        (C0 * E - D) - q1 * (R1.1 * E - R1.2) - q2 * (R2.1 * E - R2.2) := by
      simp only [Prod.fst_sub, Prod.snd_sub, Prod.smul_fst, Prod.smul_snd, smul_eq_mul]
      ring
    rw [e]
    exact dvd_sub (dvd_sub hcon (Dvd.dvd.mul_left (hle.trans h1.1) _))
      (Dvd.dvd.mul_left (hle.trans h2.1) _)

lemma padicNorm_two_pow (n : ℕ) : padicNorm 2 ((2 : ℚ) ^ n) = ((2 : ℚ) ^ n)⁻¹ := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ, padicNorm.mul, ih]
    have : padicNorm 2 (2 : ℚ) = 2⁻¹ := by
      have := padicNorm.padicNorm_p_of_prime (p := 2)
      simpa using this
    rw [this, mul_inv]

lemma padic_dvd {Z : ℤ} {n : ℕ} {s : ℚ} (hs : s ∈ padicInt) (h : (Z : ℚ) = 2 ^ n * s) :
    (2 : ℤ) ^ n ∣ Z := by
  have h1 : (((2 ^ n : ℕ) : ℤ)) ∣ Z := by
    rw [padicNorm.dvd_iff_norm_le, h, padicNorm.mul, padicNorm_two_pow]
    have : ((2 : ℕ) : ℚ) ^ (-(n : ℤ)) = ((2 : ℚ) ^ n)⁻¹ := by
      push_cast
      rw [zpow_neg, zpow_natCast]
    rw [this]
    have h2 : padicNorm 2 s ≤ 1 := hs
    have h3 : (0 : ℚ) ≤ ((2 : ℚ) ^ n)⁻¹ := by positivity
    calc ((2 : ℚ) ^ n)⁻¹ * padicNorm 2 s ≤ ((2 : ℚ) ^ n)⁻¹ * 1 :=
          mul_le_mul_of_nonneg_left h2 h3
      _ = ((2 : ℚ) ^ n)⁻¹ := mul_one _
  simpa using h1

lemma two_mem_padicInt : (2 : ℚ) ∈ padicInt := by
  have := int_mem_padicInt 2
  simpa using this

lemma coeff_map_int (A : ℤ[X]) (i : ℕ) :
    (A.map (Int.castRingHom ℚ)).coeff i = ((A.coeff i : ℤ) : ℚ) := by
  simp [coeff_map]

lemma eval_map_int (A : ℤ[X]) : (A.map (Int.castRingHom ℚ)).eval 2 = ((A.eval 2 : ℤ) : ℚ) := by
  have := eval_intCast_map (Int.castRingHom ℚ) A 2
  simpa using this

lemma eval_mem_padicInt (Q : ℚ[X]) (hQ : ∀ k, Q.coeff k ∈ padicInt) : Q.eval 2 ∈ padicInt := by
  rw [eval_eq_sum_range]
  exact Subring.sum_mem _ (fun i _ => mul_mem (hQ i) (pow_mem two_mem_padicInt i))

lemma coeff_mul_mem (A' E : ℚ[X]) (hA : ∀ k, A'.coeff k ∈ padicInt)
    (hE : ∀ k, E.coeff k ∈ padicInt) (n : ℕ) : (A' * E).coeff n ∈ padicInt := by
  rw [coeff_mul]
  exact Subring.sum_mem _ (fun ij _ => mul_mem (hA _) (hE _))

lemma clearing_value {M : ℕ} (hM : 1 ≤ M) {x0 : ℤ} {E : ℚ[X]} {zM : ℚ}
    (hz : (x0 : ℚ) + E.eval 2 = 2 ^ M * zM) (hE : ∀ j, E.coeff j ∈ padicInt)
    (hzM : zM ∈ padicInt) {r : ℚ[X] × ℚ[X]}
    (hsrc : (x0 : ℚ) * r.1.eval 2 + r.2.eval 2 = -2 ^ M)
    (hcon : X ^ (M - 1) ∣ r.1 * E - r.2) {D0 g : ℕ} {A P : ℤ[X]}
    (hcl : IsCleared r D0 g A P) :
    ((x0 : ℚ) * (A.eval 2 : ℤ) + (P.eval 2 : ℤ) = -((D0 : ℚ) / g) * 2 ^ M ∧
      (x0 * A.eval 2 + P.eval 2 : ℤ) ≠ 0 ∧
      (2 : ℤ) ^ (M - 1) ∣ x0 * A.eval 2 + P.eval 2 ∧
      ∃ n : ℕ, 0 < n ∧ (n : ℚ) = 2 * ((D0 : ℚ) / g)) := by
  obtain ⟨hD0, hg, hA, hP, -⟩ := hcl
  have hD0q : (D0 : ℚ) ≠ 0 := by exact_mod_cast hD0.ne'
  have hgq : (g : ℚ) ≠ 0 := by exact_mod_cast hg.ne'
  have hpos : (0 : ℚ) < (D0 : ℚ) / g := by positivity
  set A' := A.map (Int.castRingHom ℚ) with hA'
  set P' := P.map (Int.castRingHom ℚ) with hP'
  have eA : (D0 : ℚ) * r.1.eval 2 = g * A'.eval 2 := by
    have := congrArg (eval (2 : ℚ)) hA
    simpa [eval_mul] using this
  have eP : (D0 : ℚ) * r.2.eval 2 = g * P'.eval 2 := by
    have := congrArg (eval (2 : ℚ)) hP
    simpa [eval_mul] using this
  have hZ : (x0 : ℚ) * A'.eval 2 + P'.eval 2 = -((D0 : ℚ) / g) * 2 ^ M := by
    field_simp
    linear_combination (-1 : ℚ) * (x0 * eA + eP) + (D0 : ℚ) * hsrc
  have hAev := eval_map_int A
  have hPev := eval_map_int P
  rw [← hA'] at hAev
  rw [← hP'] at hPev
  rw [hAev, hPev] at hZ
  have hZint : (((x0 * A.eval 2 + P.eval 2 : ℤ)) : ℚ) = -((D0 : ℚ) / g) * 2 ^ M := by
    push_cast; exact hZ
  have hdvd : (2 : ℤ) ^ (M - 1) ∣ x0 * A.eval 2 + P.eval 2 := by
    obtain ⟨T, hT⟩ := hcon
    have hA2 : A' = C ((D0 : ℚ) / g) * r.1 := by
      apply mul_left_cancel₀ (C_ne_zero.mpr hgq)
      rw [← mul_assoc, ← C_mul]
      have e1 : (g : ℚ) * ((D0 : ℚ) / g) = D0 := by field_simp
      rw [e1]
      have := hA
      simp only [← C_eq_natCast] at this
      rw [← this]
    have hP2 : P' = C ((D0 : ℚ) / g) * r.2 := by
      apply mul_left_cancel₀ (C_ne_zero.mpr hgq)
      rw [← mul_assoc, ← C_mul]
      have e1 : (g : ℚ) * ((D0 : ℚ) / g) = D0 := by field_simp
      rw [e1]
      have := hP
      simp only [← C_eq_natCast] at this
      rw [← this]
    have hQ : A' * E - P' = X ^ (M - 1) * (C ((D0 : ℚ) / g) * T) := by
      rw [hA2, hP2]
      linear_combination C ((D0 : ℚ) / g) * hT
    set Q := C ((D0 : ℚ) / g) * T with hQdef
    have hA'mem : ∀ k, A'.coeff k ∈ padicInt := fun k => by
      rw [hA', coeff_map_int]; exact int_mem_padicInt _
    have hQcoef : ∀ k, Q.coeff k ∈ padicInt := by
      intro k
      have : Q.coeff k = (A' * E - P').coeff (k + (M - 1)) := by
        rw [hQ, coeff_X_pow_mul]
      rw [this, coeff_sub]
      refine sub_mem (coeff_mul_mem _ _ hA'mem hE _) ?_
      rw [hP', coeff_map_int]; exact int_mem_padicInt _
    have hQev := eval_mem_padicInt Q hQcoef
    have hP3 : P'.eval 2 = A'.eval 2 * E.eval 2 - 2 ^ (M - 1) * Q.eval 2 := by
      have : P' = A' * E - X ^ (M - 1) * Q := by rw [← hQ]; ring
      rw [this]; simp
    have hM2 : (2 : ℚ) ^ M = 2 ^ (M - 1) * 2 := by
      rw [← pow_succ]; congr 1; omega
    have hs : (((x0 * A.eval 2 + P.eval 2 : ℤ)) : ℚ) =
        2 ^ (M - 1) * (2 * A'.eval 2 * zM - Q.eval 2) := by
      have e2 : (((x0 * A.eval 2 + P.eval 2 : ℤ)) : ℚ) = (x0 : ℚ) * A'.eval 2 + P'.eval 2 := by
        push_cast; rw [hAev, hPev]
      rw [e2, hP3]
      linear_combination A'.eval 2 * hz + (A'.eval 2 * zM) * hM2
    apply padic_dvd _ hs
    refine sub_mem (mul_mem (mul_mem two_mem_padicInt ?_) hzM) hQev
    rw [hAev]; exact int_mem_padicInt _

  refine ⟨hZ, ?_, hdvd, ?_⟩
  · intro h0
    rw [h0] at hZint
    have : (0 : ℚ) < (D0 : ℚ) / g * 2 ^ M := by positivity
    push_cast at hZint
    linarith
  · obtain ⟨y, hy⟩ := hdvd
    have hy' : (y : ℚ) = -2 * ((D0 : ℚ) / g) := by
      have h1 : (((2 : ℤ) ^ (M - 1) * y : ℤ) : ℚ) = -((D0 : ℚ) / g) * 2 ^ M := by
        rw [← hy]; exact hZint
      push_cast at h1
      have hM2 : (2 : ℚ) ^ M = 2 ^ (M - 1) * 2 := by
        rw [← pow_succ]; congr 1; omega
      have h2 : (2 : ℚ) ^ (M - 1) ≠ 0 := by positivity
      apply mul_left_cancel₀ h2
      rw [hM2] at h1
      linear_combination h1
    have hy0 : y < 0 := by
      have : (y : ℚ) < 0 := by rw [hy']; linarith
      exact_mod_cast this
    refine ⟨(-y).toNat, by omega, ?_⟩
    have : (((-y).toNat : ℤ) : ℚ) = -y := by
      rw [Int.toNat_of_nonneg (by omega)]; push_cast; ring
    rw [← Int.cast_natCast, this, hy']
    ring

lemma affine_content {x0 : ℤ} (hx0 : 0 < x0) {M : ℕ} {α β : ℤ} (hZ : x0 * α + β ≠ 0)
    (hd : (2 : ℤ) ^ (M - 1) ∣ x0 * α + β) (h : ℕ) (u v : ℤ) (hh : h = Int.gcd α β)
    (hu : u = α / h) (hv : v = β / h) :
    u * x0 + v ≠ 0 ∧ Int.gcd u v = 1 ∧
      (M : ℤ) - 1 - padicValNat 2 h ≤ padicValInt 2 (u * x0 + v) ∧
      |u * x0 + v| ≤ x0 * |u| + |v| ∧
      (0 ≤ (M : ℤ) - 1 - padicValNat 2 h →
        (2 : ℤ) ^ ((M : ℤ) - 1 - padicValNat 2 h).toNat ≤ |u * x0 + v| ∧
        (2 : ℤ) ^ ((M : ℤ) - 1 - padicValNat 2 h).toNat ≤ x0 * |u| + |v|) := by
  have hgpos : 0 < Int.gcd α β := by
    rcases Nat.eq_zero_or_pos (Int.gcd α β) with h0 | h0
    · exfalso
      rw [Int.gcd_eq_zero_iff] at h0
      apply hZ
      rw [h0.1, h0.2]; simp
    · exact h0
  have hhpos : (h : ℤ) ≠ 0 := by
    rw [hh]; exact_mod_cast hgpos.ne'
  obtain ⟨u', hu'⟩ : (h : ℤ) ∣ α := by rw [hh]; exact Int.gcd_dvd_left α β
  obtain ⟨v', hv'⟩ : (h : ℤ) ∣ β := by rw [hh]; exact Int.gcd_dvd_right α β
  have hu2 : u = u' := by rw [hu, hu', Int.mul_ediv_cancel_left _ hhpos]
  have hv2 : v = v' := by rw [hv, hv', Int.mul_ediv_cancel_left _ hhpos]
  subst hu2 hv2
  have hZe : x0 * α + β = h * (u * x0 + v) := by rw [hu', hv']; ring
  have hw : u * x0 + v ≠ 0 := by
    intro h0; apply hZ; rw [hZe, h0]; simp
  have hval : padicValInt 2 (x0 * α + β) = padicValNat 2 h + padicValInt 2 (u * x0 + v) := by
    rw [hZe, padicValInt.mul hhpos hw, padicValInt.of_nat]
  have hge : M - 1 ≤ padicValInt 2 (x0 * α + β) := by
    have := (padicValInt_dvd_iff (p := 2) (M - 1) (x0 * α + β)).mp (by exact_mod_cast hd)
    rcases this with h0 | h0
    · exact absurd h0 hZ
    · exact h0
  have hK : (M : ℤ) - 1 - padicValNat 2 h ≤ padicValInt 2 (u * x0 + v) := by omega
  have habs : |u * x0 + v| ≤ x0 * |u| + |v| := by
    calc |u * x0 + v| ≤ |u * x0| + |v| := abs_add_le _ _
      _ = x0 * |u| + |v| := by rw [abs_mul, abs_of_pos hx0, mul_comm]
  refine ⟨hw, ?_, hK, habs, fun hK0 => ?_⟩
  · have hg : Int.gcd α β = h := hh.symm
    have := Int.gcd_div_gcd_div_gcd (i := α) (j := β) hgpos
    rw [hg] at this
    rw [hu', hv', Int.mul_ediv_cancel_left _ hhpos, Int.mul_ediv_cancel_left _ hhpos] at this
    exact this
  · have hdvd : (2 : ℤ) ^ ((M : ℤ) - 1 - padicValNat 2 h).toNat ∣ u * x0 + v := by
      have := (padicValInt_dvd_iff (p := 2) (((M : ℤ) - 1 - padicValNat 2 h).toNat)
        (u * x0 + v)).mpr (Or.inr (by omega))
      exact_mod_cast this
    have h1 : (2 : ℤ) ^ ((M : ℤ) - 1 - padicValNat 2 h).toNat ≤ |u * x0 + v| :=
      Int.le_of_dvd (abs_pos.mpr hw) ((dvd_abs _ _).mpr hdvd)
    exact ⟨h1, h1.trans habs⟩

lemma exists_pos_clear (p : ℚ[X]) :
    ∃ (b : ℕ) (N : ℤ[X]), 0 < b ∧ N.map (Int.castRingHom ℚ) = (b : ℚ[X]) * p := by
  obtain ⟨b, hb, hN⟩ := IsLocalization.integerNormalization_spec (nonZeroDivisors ℤ) p
  have hb0 : b ≠ 0 := nonZeroDivisors.ne_zero hb
  have hN' : (IsLocalization.integerNormalization (nonZeroDivisors ℤ) p).map
      (Int.castRingHom ℚ) = (b : ℚ[X]) * p := by
    rw [show Int.castRingHom ℚ = algebraMap ℤ ℚ from rfl, hN, zsmul_eq_mul]
  rcases lt_or_gt_of_ne hb0 with hneg | hpos
  · refine ⟨(-b).toNat, -IsLocalization.integerNormalization (nonZeroDivisors ℤ) p, by omega, ?_⟩
    rw [Polynomial.map_neg, hN']
    have : (((-b).toNat : ℕ) : ℚ[X]) = -((b : ℤ) : ℚ[X]) := by
      have h1 : (((-b).toNat : ℕ) : ℤ) = -b := Int.toNat_of_nonneg (by omega)
      rw [← Int.cast_natCast ((-b).toNat) (R := ℚ[X]), h1]
      push_cast; ring
    rw [this]; ring
  · refine ⟨b.toNat, IsLocalization.integerNormalization (nonZeroDivisors ℤ) p, by omega, ?_⟩
    rw [hN']
    have h1 : ((b.toNat : ℕ) : ℤ) = b := Int.toNat_of_nonneg (by omega)
    rw [← Int.cast_natCast b.toNat (R := ℚ[X]), h1]

lemma cleared_exists (r : ℚ[X] × ℚ[X]) (hr : r ≠ 0) :
    ∃ (D0 g : ℕ) (A P : ℤ[X]), IsCleared r D0 g A P := by
  obtain ⟨b1, N1, hb1, hN1⟩ := exists_pos_clear r.1
  obtain ⟨b2, N2, hb2, hN2⟩ := exists_pos_clear r.2
  set A0 : ℤ[X] := C (b2 : ℤ) * N1 with hA0
  set P0 : ℤ[X] := C (b1 : ℤ) * N2 with hP0
  have hA0m : A0.map (Int.castRingHom ℚ) = ((b1 * b2 : ℕ) : ℚ[X]) * r.1 := by
    rw [hA0, Polynomial.map_mul, hN1, map_C]
    simp only [eq_intCast, Int.cast_natCast]
    rw [C_eq_natCast]
    push_cast; ring
  have hP0m : P0.map (Int.castRingHom ℚ) = ((b1 * b2 : ℕ) : ℚ[X]) * r.2 := by
    rw [hP0, Polynomial.map_mul, hN2, map_C]
    simp only [eq_intCast, Int.cast_natCast]
    rw [C_eq_natCast]
    push_cast; ring
  have hD0 : 0 < b1 * b2 := Nat.mul_pos hb1 hb2
  have hnz : ¬ (A0 = 0 ∧ P0 = 0) := by
    rintro ⟨h1, h2⟩
    apply hr
    have hD0q : ((b1 * b2 : ℕ) : ℚ[X]) ≠ 0 := by
      rw [← C_eq_natCast]
      exact C_ne_zero.mpr (by exact_mod_cast hD0.ne')
    rw [h1, Polynomial.map_zero] at hA0m
    rw [h2, Polynomial.map_zero] at hP0m
    exact Prod.ext ((mul_eq_zero.mp hA0m.symm).resolve_left hD0q)
      ((mul_eq_zero.mp hP0m.symm).resolve_left hD0q)
  have hgpos : 0 < Int.gcd A0.content P0.content := by
    rcases Nat.eq_zero_or_pos (Int.gcd A0.content P0.content) with h0 | h0
    · exfalso
      rw [Int.gcd_eq_zero_iff] at h0
      exact hnz ⟨content_eq_zero_iff.mp h0.1, content_eq_zero_iff.mp h0.2⟩
    · exact h0
  set g := Int.gcd A0.content P0.content with hg
  obtain ⟨A, hA⟩ : C (g : ℤ) ∣ A0 :=
    dvd_content_iff_C_dvd.mp (Int.gcd_dvd_left A0.content P0.content)
  obtain ⟨P, hP⟩ : C (g : ℤ) ∣ P0 :=
    dvd_content_iff_C_dvd.mp (Int.gcd_dvd_right A0.content P0.content)
  refine ⟨b1 * b2, g, A, P, hD0, hgpos, ?_, ?_, ?_⟩
  · rw [← hA0m, hA, Polynomial.map_mul, map_C]
    simp only [eq_intCast, Int.cast_natCast]
    rw [C_eq_natCast]
  · rw [← hP0m, hP, Polynomial.map_mul, map_C]
    simp only [eq_intCast, Int.cast_natCast]
    rw [C_eq_natCast]
  · have hcA : A0.content = g * A.content := by
      rw [hA, content_C_mul, Int.normalize_of_nonneg (by positivity)]
    have hcP : P0.content = g * P.content := by
      rw [hP, content_C_mul, Int.normalize_of_nonneg (by positivity)]
    have h1 : Int.gcd (g * A.content) (g * P.content) = g := by
      rw [← hcA, ← hcP]
    rw [Int.gcd_mul_left] at h1
    simp only [Int.natAbs_natCast] at h1
    have h2 : (g : ℕ) * Int.gcd A.content P.content = g * 1 := by rw [h1]; ring
    exact Nat.eq_of_mul_eq_mul_left hgpos h2

lemma coeff_E_mem {a b : ℤ} {x : ℕ → ℤ} {z c : ℕ → ℚ} {M : ℕ} (ha : a = 3 ∨ a = 5)
    (hr : NativeRep a b x z c ∨ NormalizedRep a b x z c) (j : ℕ) :
    (seriesE M c).coeff j ∈ padicInt := by
  rw [coeff_seriesE]
  split_ifs
  · exact c_mem ha hr j
  · exact zero_mem _

lemma degree_lt_of_Bd {f : ℚ[X]} {n : ℕ} (h : Bd f n) : f.degree < n :=
  (degree_lt_iff_coeff_zero f n).mpr h

/-- The full claim. -/
theorem claim : statement := by
  intro a b x M z c ha hb hM hp hr
  have hx0 : 0 < x 0 := hp.1 0 (Nat.zero_le _)
  refine ⟨⟨inModule_rowU ha hp hr, inModule_rowV _ _ _, module_span ha hp hr,
    fun s t h => module_indep _ _ s t h⟩, reduced_exists ha hp hr, ?_⟩
  intro R1 R2 δ1 δ2 k1 k2 hred
  obtain ⟨hdet, hsum⟩ := pivot_sum (a := a) (b := b) (x := x) (z := z) hred
  obtain ⟨hm1, hm2⟩ := reduced_inModule ha hp hr hred
  have hsrc := diff_source hm1 hm2 hdet
  have hcon := diff_contact hM hm1.1 hm2.1
  refine ⟨hsum, hsrc, hcon, ?_, ?_⟩
  · obtain ⟨-, hl1, hl2, hk⟩ := hred
    obtain ⟨q1, q2, hq1, hq2⟩ := reduce_rows (isLead_iff.mp hl1) (isLead_iff.mp hl2) hk
      (diffC R1 R2, diffD R1 R2)
    exact ⟨_, ⟨q1, q2, rfl⟩, degree_lt_of_Bd hq1, degree_lt_of_Bd hq2⟩
  · intro r hr'
    obtain ⟨⟨q1, q2, hq⟩, -, -⟩ := hr'
    obtain ⟨hs, hc⟩ := remainder_props hm1 hm2 hsrc hcon r hq
    have hr0 : r ≠ 0 := by
      rintro rfl
      simp at hs
    refine ⟨cleared_exists r hr0, fun D0 g A P hcl => ?_⟩
    obtain ⟨hv1, hv2, hv3, hv4⟩ := clearing_value hM (endpoint_E ha hp hr)
      (coeff_E_mem ha hr) (by
        have := z_mem (a := a) (b := b) (x := x) (z := z) (c := c) ha hr M
        exact this) hs hc hcl
    refine ⟨⟨hv1, hv2, hv3, hv4⟩, ?_⟩
    intro h u v
    exact affine_content hx0 hv2 hv3 h u v rfl rfl rfl

end Collatz.L11171
