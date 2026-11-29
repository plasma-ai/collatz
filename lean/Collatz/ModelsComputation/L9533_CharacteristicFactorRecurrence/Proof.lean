/-
Collatz/ModelsComputation/L9533_CharacteristicFactorRecurrence/Proof.lean
-- proof of claim L9533.

Wiki claim: wiki/theory/models_computation/L9533_characteristic_factor_recurrence
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Index arithmetic: `fr α m = fract (m α)` for integers `m`, with the
  carry law `fr_add` and the positivity `fr_pos` from irrationality.
* Gap calculus on the index set `{0, ..., k}`: a gap `(a, b)` of
  `{j α}` in successor form `SGap` (`b` is the nearest point after `a`)
  and predecessor form `RGap`, equivalent by `rgap_sgap`.
* The new point `(k + 1) α` lies in a longest gap (`exists_longest_new`):
  by contradiction, a longest gap not containing it descends, by the
  backward translation of the card's proof (`no_longest_of_ne`), to a
  longest gap starting at `0`, which is impossible.
* Reflection `j -> k - j` turns the gap containing `(k + 1) α` into the
  gap of `{-j α}` containing `α` (`cell_data`).
* Cell identification: the first `k` letters of a lower or upper
  mechanical word equal those of the phase `α` exactly when no cut
  `-j α` separates the two phases (`letters_iff`, `floor_eq_iff`,
  `ceil_eq_iff`); the arc `[X, X + ℓ)` / `(X, X + ℓ]` around `α` is
  therefore the phase cell (`lowerCell_iff`, `upperCell_iff`).
* Covering: if the translates of the cell missed a phase, the point set
  `{w + j α}` would have a gap longer than the longest one (`cover`);
  the upper cell uses the reversed arc and the same covering.
-/
import Collatz.ModelsComputation.L9533_CharacteristicFactorRecurrence.Statement

namespace Collatz.L9533

/-- The fractional part `fract (m α)` of an integer multiple of `α`. -/
noncomputable def fr (α : ℝ) (m : ℤ) : ℝ := Int.fract ((m : ℝ) * α)

section Arith

variable {α : ℝ}

lemma fr_nonneg (m : ℤ) : 0 ≤ fr α m := Int.fract_nonneg _

lemma fr_lt_one (m : ℤ) : fr α m < 1 := Int.fract_lt_one _

lemma fr_pos (hα : Irrational α) {m : ℤ} (hm : m ≠ 0) : 0 < fr α m := by
  rcases (fr_nonneg (α := α) m).lt_or_eq with h | h
  · exact h
  · exfalso
    have h2 := Int.fract_add_floor ((m : ℝ) * α)
    have h3 : (m : ℝ) * α = ((⌊(m : ℝ) * α⌋ : ℤ) : ℝ) := by
      unfold fr at h
      linarith
    exact (hα.intCast_mul hm).ne_int _ h3

lemma fr_add (m n : ℤ) :
    fr α (m + n) = fr α m + fr α n ∨ fr α (m + n) = fr α m + fr α n - 1 := by
  obtain ⟨z, hz⟩ := Int.fract_add ((m : ℝ) * α) ((n : ℝ) * α)
  have e : (((m + n : ℤ) : ℝ)) * α = (m : ℝ) * α + (n : ℝ) * α := by push_cast; ring
  have h1 := fr_nonneg (α := α) (m + n)
  have h2 := fr_lt_one (α := α) (m + n)
  have h3 := fr_nonneg (α := α) m
  have h4 := fr_lt_one (α := α) m
  have h5 := fr_nonneg (α := α) n
  have h6 := fr_lt_one (α := α) n
  have hfm : fr α (m + n) = Int.fract ((m : ℝ) * α + (n : ℝ) * α) := by
    unfold fr; rw [e]
  have hz1 : (z : ℝ) < 1 := by unfold fr at *; linarith
  have hz2 : (-2 : ℝ) < z := by unfold fr at *; linarith
  have hz3 : z < 1 := by exact_mod_cast hz1
  have hz4 : -2 < z := by exact_mod_cast hz2
  have hz5 : z = 0 ∨ z = -1 := by omega
  rcases hz5 with rfl | rfl
  · left; unfold fr at *; simp at hz; linarith
  · right; unfold fr at *; simp at hz; linarith

lemma fr_neg (hα : Irrational α) {m : ℤ} (hm : m ≠ 0) : fr α (-m) = 1 - fr α m := by
  have h : Int.fract ((m : ℝ) * α) ≠ 0 := (fr_pos hα hm).ne'
  unfold fr
  have : (((-m : ℤ) : ℝ)) * α = -((m : ℝ) * α) := by push_cast; ring
  rw [this, Int.fract_neg h]

end Arith

section Gaps

variable {α : ℝ}

/-- Successor form of a gap of `{j α : j ≤ k}`: `b` is the nearest point
after `a`. -/
def SGap (α : ℝ) (k a b : ℕ) : Prop :=
  a ≤ k ∧ b ≤ k ∧ a ≠ b ∧
    ∀ i : ℕ, i ≤ k → i ≠ a → fr α ((b : ℤ) - a) ≤ fr α ((i : ℤ) - a)

/-- Predecessor form of a gap: `a` is the nearest point before `b`. -/
def RGap (α : ℝ) (k a b : ℕ) : Prop :=
  a ≤ k ∧ b ≤ k ∧ a ≠ b ∧
    ∀ i : ℕ, i ≤ k → i ≠ b → fr α ((b : ℤ) - a) ≤ fr α ((b : ℤ) - i)

/-- A longest gap, in successor form. -/
def Longest (α : ℝ) (k a b : ℕ) : Prop :=
  SGap α k a b ∧
    ∀ a' b' : ℕ, SGap α k a' b' → fr α ((b' : ℤ) - a') ≤ fr α ((b : ℤ) - a)

lemma rgap_sgap (hα : Irrational α) {k a b : ℕ} (h : RGap α k a b) : SGap α k a b := by
  obtain ⟨ha, hb, hab, h⟩ := h
  refine ⟨ha, hb, hab, fun i hi hia => ?_⟩
  by_cases hib : i = b
  · subst hib; exact le_refl _
  · have hp := fr_pos hα (m := (i : ℤ) - a) (by omega)
    have hq := fr_pos hα (m := (b : ℤ) - i) (by omega)
    have hq1 := fr_lt_one (α := α) ((b : ℤ) - i)
    have hq2 := h i hi hib
    have hs := fr_add (α := α) ((i : ℤ) - a) ((b : ℤ) - i)
    have e : ((i : ℤ) - a) + ((b : ℤ) - i) = (b : ℤ) - a := by ring
    rw [e] at hs
    rcases hs with hs | hs <;> linarith

lemma exists_succ {k : ℕ} (hk : 1 ≤ k) {a : ℕ} (_ha : a ≤ k) :
    ∃ b : ℕ, b ≤ k ∧ b ≠ a ∧
      ∀ i : ℕ, i ≤ k → i ≠ a → fr α ((b : ℤ) - a) ≤ fr α ((i : ℤ) - a) := by
  have hne : ((Finset.range (k + 1)).erase a).Nonempty := by
    by_cases h0 : a = 0
    · exact ⟨1, by simp [Finset.mem_erase]; omega⟩
    · exact ⟨0, by simp [Finset.mem_erase]; omega⟩
  obtain ⟨b, hb, hmin⟩ := Finset.exists_min_image ((Finset.range (k + 1)).erase a)
    (fun i : ℕ => fr α ((i : ℤ) - a)) hne
  simp only [Finset.mem_erase, Finset.mem_range] at hb hmin
  exact ⟨b, by omega, hb.1, fun i hi hia => hmin i ⟨hia, by omega⟩⟩

lemma exists_pred {k : ℕ} (hk : 1 ≤ k) {q : ℕ} (_hq : q ≤ k) :
    ∃ j : ℕ, j ≤ k ∧ j ≠ q ∧
      ∀ i : ℕ, i ≤ k → i ≠ q → fr α ((q : ℤ) - j) ≤ fr α ((q : ℤ) - i) := by
  have hne : ((Finset.range (k + 1)).erase q).Nonempty := by
    by_cases h0 : q = 0
    · exact ⟨1, by simp [Finset.mem_erase]; omega⟩
    · exact ⟨0, by simp [Finset.mem_erase]; omega⟩
  obtain ⟨j, hj, hmin⟩ := Finset.exists_min_image ((Finset.range (k + 1)).erase q)
    (fun i : ℕ => fr α ((q : ℤ) - i)) hne
  simp only [Finset.mem_erase, Finset.mem_range] at hj hmin
  exact ⟨j, by omega, hj.1, fun i hi hiq => hmin i ⟨hiq, by omega⟩⟩

/-- A longest gap not containing the new point `(k + 1) α` leads to a
contradiction: it descends by backward translation to a gap starting at `0`. -/
lemma no_longest_of_ne (hα : Irrational α) {k : ℕ} (hk : 1 ≤ k)
    (key : ∀ a b : ℕ, Longest α k a b →
      fr α ((b : ℤ) - a) ≤ fr α (((k : ℤ) + 1) - a)) :
    ∀ a b : ℕ, Longest α k a b → False := by
  intro a
  induction a with
  | zero =>
    intro b hL
    obtain ⟨⟨_, hbk, hb0, hmin⟩, hmax⟩ := hL
    have hkey := key 0 b ⟨⟨by omega, hbk, hb0, hmin⟩, hmax⟩
    obtain ⟨q, rfl⟩ : ∃ q, b = q + 1 := ⟨b - 1, by omega⟩
    obtain ⟨j, hjk, hjq, hjmin⟩ := exists_pred (α := α) hk (q := q) (by omega)
    have hg := fr_pos hα (m := (q : ℤ) - j) (by omega)
    have hlt : fr α (((q + 1 : ℕ) : ℤ) - ((0 : ℕ) : ℤ))
        < fr α ((q : ℤ) - j) := by
      have hs := fr_add (α := α) ((j : ℤ) + 1) ((q : ℤ) - j)
      have e : ((j : ℤ) + 1) + ((q : ℤ) - j) = ((q + 1 : ℕ) : ℤ) - ((0 : ℕ) : ℤ) := by
        push_cast; ring
      rw [e] at hs
      have h1 := fr_lt_one (α := α) ((j : ℤ) + 1)
      have h1p := fr_pos hα (m := (j : ℤ) + 1) (by omega)
      rcases hs with hs | hs
      · exfalso
        by_cases hj : j + 1 ≤ k
        · have := hmin (j + 1) hj (by omega)
          have e2 : (((j + 1 : ℕ) : ℤ) - ((0 : ℕ) : ℤ)) = (j : ℤ) + 1 := by
            push_cast; ring
          rw [e2] at this
          linarith
        · have hjk' : j = k := by omega
          subst hjk'
          have e2 : (((j : ℤ) + 1) - ((0 : ℕ) : ℤ)) = (j : ℤ) + 1 := by
            push_cast; ring
          rw [e2] at hkey
          linarith
      · linarith
    have hrg : RGap α k j q := ⟨hjk, by omega, hjq, hjmin⟩
    have hsg := rgap_sgap hα hrg
    have := hmax j q hsg
    linarith
  | succ a ih =>
    intro b hL
    obtain ⟨⟨hak, hbk, hab, hmin⟩, hmax⟩ := hL
    have hkey := key (a + 1) b ⟨⟨hak, hbk, hab, hmin⟩, hmax⟩
    have hd : ∀ i : ℕ, i ≤ k → i ≠ a →
        fr α ((b : ℤ) - ((a + 1 : ℕ) : ℤ)) ≤ fr α ((i : ℤ) - a) := by
      intro i hi hia
      by_contra hlt
      push Not at hlt
      by_cases hik : i + 1 ≤ k
      · have := hmin (i + 1) hik (by omega)
        have e : ((i + 1 : ℕ) : ℤ) - ((a + 1 : ℕ) : ℤ) = (i : ℤ) - a := by
          push_cast; ring
        rw [e] at this
        linarith
      · have hik' : i = k := by omega
        subst hik'
        have e : ((i : ℤ) + 1) - ((a + 1 : ℕ) : ℤ) = (i : ℤ) - a := by
          push_cast; ring
        rw [e] at hkey
        linarith
    obtain ⟨b', hb'k, hb'a, hb'min⟩ := exists_succ (α := α) hk (a := a) (by omega)
    refine ih b' ⟨⟨by omega, hb'k, hb'a.symm, hb'min⟩, fun a'' b'' hg => ?_⟩
    have h1 := hmax a'' b'' hg
    have h2 := hd b' hb'k hb'a
    linarith

/-- The new point `(k + 1) α` lies in a longest gap. -/
lemma exists_longest_new (hα : Irrational α) {k : ℕ} (hk : 1 ≤ k) :
    ∃ u v : ℕ, SGap α k u v ∧
      fr α (((k : ℤ) + 1) - u) < fr α ((v : ℤ) - u) ∧
      ∀ a b : ℕ, SGap α k a b → fr α ((b : ℤ) - a) ≤ fr α ((v : ℤ) - u) := by
  by_contra hK
  have key : ∀ a b : ℕ, Longest α k a b →
      fr α ((b : ℤ) - a) ≤ fr α (((k : ℤ) + 1) - a) := by
    intro a b hL
    by_contra hlt
    push Not at hlt
    exact hK ⟨a, b, hL.1, hlt, hL.2⟩
  have hfin : {p : ℕ × ℕ | SGap α k p.1 p.2}.Finite :=
    ((Set.finite_Iic k).prod (Set.finite_Iic k)).subset (fun p hp => ⟨hp.1, hp.2.1⟩)
  obtain ⟨b0, hb0k, hb0a, hb0min⟩ := exists_succ (α := α) hk (a := 0) (by omega)
  have hne : {p : ℕ × ℕ | SGap α k p.1 p.2}.Nonempty :=
    ⟨(0, b0), by omega, hb0k, hb0a.symm, hb0min⟩
  obtain ⟨⟨a0, b1⟩, hmem, hmax⟩ := Set.exists_max_image _
    (fun p : ℕ × ℕ => fr α ((p.2 : ℤ) - p.1)) hfin hne
  exact no_longest_of_ne hα hk key a0 b1 ⟨hmem, fun a' b' h => hmax (a', b') h⟩

end Gaps

section Cover

variable {α : ℝ}

lemma fract_eq_add_one {x : ℝ} (h1 : -1 < x) (h2 : x < 0) : Int.fract x = x + 1 := by
  rw [Int.fract_eq_iff]
  refine ⟨by linarith, by linarith, -1, by push_cast; ring⟩

lemma fract_ne_of_ne (hα : Irrational α) (w : ℝ) {i j : ℕ} (hij : i ≠ j) :
    Int.fract (w + (i : ℝ) * α) ≠ Int.fract (w + (j : ℝ) * α) := by
  intro h
  rw [Int.fract_eq_fract] at h
  obtain ⟨z, hz⟩ := h
  have hne : ((i : ℤ) - j) ≠ 0 := by omega
  have h3 : ((i : ℤ) - j : ℤ) * α = (z : ℝ) := by push_cast; linarith
  exact ((hα.intCast_mul hne).ne_int z) h3

/-- Covering: if every gap of `{j α}` has length at most `M`, every shift
`{w + j α}` has a point in `[0, M)` (mod 1). -/
lemma cover (hα : Irrational α) {k : ℕ} (hk : 1 ≤ k) (M : ℝ)
    (hM : ∀ a b : ℕ, SGap α k a b → fr α ((b : ℤ) - a) ≤ M) (w : ℝ) :
    ∃ j : ℕ, j ≤ k ∧ Int.fract (w + (j : ℝ) * α) < M := by
  by_contra hcon
  push Not at hcon
  have hne : (Finset.range (k + 1)).Nonempty := ⟨0, by simp⟩
  obtain ⟨p, hp, hpmax⟩ := Finset.exists_max_image (Finset.range (k + 1))
    (fun i : ℕ => Int.fract (w + (i : ℝ) * α)) hne
  obtain ⟨q, hq, hqmin⟩ := Finset.exists_min_image (Finset.range (k + 1))
    (fun i : ℕ => Int.fract (w + (i : ℝ) * α)) hne
  simp only [Finset.mem_range] at hp hq hpmax hqmin
  have hpq : p ≠ q := by
    intro hpq
    subst hpq
    have h0 := hpmax 0 (by omega)
    have h1 := hpmax 1 (by omega)
    have h0' := hqmin 0 (by omega)
    have h1' := hqmin 1 (by omega)
    exact fract_ne_of_ne hα w (show (0 : ℕ) ≠ 1 by omega) (by linarith)
  have hfr : ∀ i : ℕ, i ≤ k → i ≠ p →
      fr α ((i : ℤ) - p) = Int.fract (w + (i : ℝ) * α) - Int.fract (w + (p : ℝ) * α) + 1 := by
    intro i hi hip
    have hlt : Int.fract (w + (i : ℝ) * α) < Int.fract (w + (p : ℝ) * α) :=
      lt_of_le_of_ne (hpmax i (by omega)) (fract_ne_of_ne hα w hip)
    have e : (((i : ℤ) - p : ℤ) : ℝ) * α = (w + (i : ℝ) * α) - (w + (p : ℝ) * α) := by
      push_cast; ring
    unfold fr
    rw [e, ← Int.fract_fract_sub_fract]
    have b1 := Int.fract_nonneg (w + (p : ℝ) * α)
    have b2 := Int.fract_lt_one (w + (i : ℝ) * α)
    have b3 := Int.fract_nonneg (w + (i : ℝ) * α)
    have b4 := Int.fract_lt_one (w + (p : ℝ) * α)
    exact fract_eq_add_one (by linarith) (by linarith)
  have hsg : SGap α k p q := by
    refine ⟨by omega, by omega, hpq, fun i hi hip => ?_⟩
    rw [hfr q (by omega) hpq.symm, hfr i hi hip]
    linarith [hqmin i (by omega)]
  have h1 := hM p q hsg
  rw [hfr q (by omega) hpq.symm] at h1
  have h2 := hcon q (by omega)
  have h3 := Int.fract_lt_one (w + (p : ℝ) * α)
  linarith

end Cover

section Coding

variable {α : ℝ}

/-- The cut `-m α mod 1`. -/
noncomputable def cut (α : ℝ) (m : ℕ) : ℝ := Int.fract (-(m : ℝ) * α)

lemma letters_iff (fl : ℝ → ℤ) (α ρ ρ' : ℝ) (k : ℕ) :
    (∀ n : ℕ, n < k → fl (((n : ℝ) + 1) * α + ρ) - fl ((n : ℝ) * α + ρ) =
        fl (((n : ℝ) + 1) * α + ρ') - fl ((n : ℝ) * α + ρ')) ↔
      ∀ m : ℕ, m ≤ k → fl ((m : ℝ) * α + ρ) - fl ρ =
        fl ((m : ℝ) * α + ρ') - fl ρ' := by
  constructor
  · intro h m
    induction m with
    | zero => intro _; simp
    | succ m ih =>
      intro hm
      have h1 := h m (by omega)
      have h2 := ih (by omega)
      have e : (((m + 1 : ℕ) : ℝ)) = (m : ℝ) + 1 := by push_cast; ring
      rw [e]
      linarith
  · intro h n hn
    have h1 := h n (by omega)
    have h2 := h (n + 1) (by omega)
    have e : (((n + 1 : ℕ) : ℝ)) = (n : ℝ) + 1 := by push_cast; ring
    rw [e] at h2
    linarith

lemma floor_sub_lt {s t : ℝ} (hs0 : 0 ≤ s) (_hs1 : s < 1) (_ht0 : 0 ≤ t) (ht1 : t < 1)
    (h : s < t) : ⌊s - t⌋ = -1 := by
  rw [Int.floor_eq_iff]; constructor <;> push_cast <;> linarith

lemma floor_sub_ge {s t : ℝ} (_hs0 : 0 ≤ s) (hs1 : s < 1) (ht0 : 0 ≤ t) (_ht1 : t < 1)
    (h : t ≤ s) : ⌊s - t⌋ = 0 := by
  rw [Int.floor_eq_iff]; constructor <;> push_cast <;> linarith

lemma ceil_sub_lt {s t : ℝ} (_hs0 : 0 < s) (hs1 : s ≤ 1) (ht0 : 0 ≤ t) (_ht1 : t < 1)
    (h : t < s) : ⌈s - t⌉ = 1 := by
  rw [Int.ceil_eq_iff]; constructor <;> push_cast <;> linarith

lemma ceil_sub_ge {s t : ℝ} (hs0 : 0 < s) (_hs1 : s ≤ 1) (_ht0 : 0 ≤ t) (ht1 : t < 1)
    (h : s ≤ t) : ⌈s - t⌉ = 0 := by
  rw [Int.ceil_eq_iff]; constructor <;> push_cast <;> linarith

lemma shift_repr (z r : ℝ) : z + r = (r - Int.fract (-z)) + ((-⌊-z⌋ : ℤ) : ℝ) := by
  have := Int.self_sub_floor (-z)
  push_cast
  linarith

lemma floor_eq_iff (z r r' : ℝ) (hr : 0 ≤ r) (hr' : r' < 1) (hrr : r ≤ r') :
    ⌊z + r⌋ = ⌊z + r'⌋ ↔ ¬ (r < Int.fract (-z) ∧ Int.fract (-z) ≤ r') := by
  have ht0 := Int.fract_nonneg (-z)
  have ht1 := Int.fract_lt_one (-z)
  rw [shift_repr z r, shift_repr z r', Int.floor_add_intCast, Int.floor_add_intCast]
  by_cases h1 : r < Int.fract (-z)
  · by_cases h2 : r' < Int.fract (-z)
    · rw [floor_sub_lt hr (by linarith) ht0 ht1 h1, floor_sub_lt (by linarith) hr' ht0 ht1 h2]
      constructor
      · intro _ ⟨_, h3⟩; linarith
      · intro _; rfl
    · push Not at h2
      rw [floor_sub_lt hr (by linarith) ht0 ht1 h1, floor_sub_ge (by linarith) hr' ht0 ht1 h2]
      constructor
      · intro h; omega
      · intro h; exact absurd ⟨h1, h2⟩ h
  · push Not at h1
    have h2 : ¬ r' < Int.fract (-z) := by push Not; linarith
    rw [floor_sub_ge hr (by linarith) ht0 ht1 h1, floor_sub_ge (by linarith) hr' ht0 ht1 (by linarith)]
    constructor
    · intro _ ⟨h3, _⟩; linarith
    · intro _; rfl

lemma ceil_eq_iff (z r r' : ℝ) (hr : 0 < r) (hr' : r' ≤ 1) (hrr : r ≤ r') :
    ⌈z + r⌉ = ⌈z + r'⌉ ↔ ¬ (r ≤ Int.fract (-z) ∧ Int.fract (-z) < r') := by
  have ht0 := Int.fract_nonneg (-z)
  have ht1 := Int.fract_lt_one (-z)
  rw [shift_repr z r, shift_repr z r', Int.ceil_add_intCast, Int.ceil_add_intCast]
  by_cases h1 : Int.fract (-z) < r
  · have h2 : Int.fract (-z) < r' := by linarith
    rw [ceil_sub_lt hr (by linarith) ht0 ht1 h1, ceil_sub_lt (by linarith) hr' ht0 ht1 h2]
    constructor
    · intro _ ⟨h3, _⟩; linarith
    · intro _; rfl
  · push Not at h1
    by_cases h2 : Int.fract (-z) < r'
    · rw [ceil_sub_ge hr (by linarith) ht0 ht1 h1, ceil_sub_lt (by linarith) hr' ht0 ht1 h2]
      constructor
      · intro h; omega
      · intro h; exact absurd ⟨h1, h2⟩ h
    · push Not at h2
      rw [ceil_sub_ge hr (by linarith) ht0 ht1 h1, ceil_sub_ge (by linarith) hr' ht0 ht1 h2]
      constructor
      · intro _ ⟨_, h3⟩; linarith
      · intro _; rfl

lemma cut_eq (m : ℕ) : cut α m = Int.fract (-((m : ℝ) * α)) := by
  unfold cut; rw [neg_mul]

lemma lowerWord_intCast (α ρ : ℝ) (z : ℤ) (n : ℕ) :
    lowerWord α (ρ + z) n = lowerWord α ρ n := by
  unfold lowerWord
  have e1 : ((n : ℝ) + 1) * α + (ρ + z) = (((n : ℝ) + 1) * α + ρ) + z := by ring
  have e2 : (n : ℝ) * α + (ρ + z) = ((n : ℝ) * α + ρ) + z := by ring
  rw [e1, e2, Int.floor_add_intCast, Int.floor_add_intCast]
  ring

lemma upperWord_intCast (α ρ : ℝ) (z : ℤ) (n : ℕ) :
    upperWord α (ρ + z) n = upperWord α ρ n := by
  unfold upperWord
  have e1 : ((n : ℝ) + 1) * α + (ρ + z) = (((n : ℝ) + 1) * α + ρ) + z := by ring
  have e2 : (n : ℝ) * α + (ρ + z) = ((n : ℝ) * α + ρ) + z := by ring
  rw [e1, e2, Int.ceil_add_intCast, Int.ceil_add_intCast]
  ring

lemma lowerWord_shift (α ρ : ℝ) (i n : ℕ) :
    lowerWord α ρ (i + n) = lowerWord α (ρ + (i : ℝ) * α) n := by
  unfold lowerWord
  push_cast
  have e1 : ((i : ℝ) + n + 1) * α + ρ = ((n : ℝ) + 1) * α + (ρ + (i : ℝ) * α) := by ring
  have e2 : ((i : ℝ) + n) * α + ρ = (n : ℝ) * α + (ρ + (i : ℝ) * α) := by ring
  rw [e1, e2]

lemma upperWord_shift (α ρ : ℝ) (i n : ℕ) :
    upperWord α ρ (i + n) = upperWord α (ρ + (i : ℝ) * α) n := by
  unfold upperWord
  push_cast
  have e1 : ((i : ℝ) + n + 1) * α + ρ = ((n : ℝ) + 1) * α + (ρ + (i : ℝ) * α) := by ring
  have e2 : ((i : ℝ) + n) * α + ρ = (n : ℝ) * α + (ρ + (i : ℝ) * α) := by ring
  rw [e1, e2]

lemma charWord_eq_lower (α : ℝ) (n : ℕ) : charWord α n = lowerWord α α n := by
  unfold charWord lowerWord
  have e1 : ((n : ℝ) + 1) * α + α = ((n : ℝ) + 2) * α := by ring
  have e2 : (n : ℝ) * α + α = ((n : ℝ) + 1) * α := by ring
  rw [e1, e2]

lemma ceil_eq_floor_add_one (hα : Irrational α) {m : ℤ} (hm : m ≠ 0) :
    ⌈(m : ℝ) * α⌉ = ⌊(m : ℝ) * α⌋ + 1 := by
  have hp := fr_pos hα hm
  unfold fr at hp
  rw [Int.ceil_eq_iff]
  have h1 := Int.fract_add_floor ((m : ℝ) * α)
  have h2 := Int.fract_lt_one ((m : ℝ) * α)
  constructor <;> push_cast <;> linarith

lemma charWord_eq_upper (hα : Irrational α) (n : ℕ) : charWord α n = upperWord α α n := by
  unfold charWord upperWord
  have e1 : ((n : ℝ) + 1) * α + α = (((n + 2 : ℕ) : ℤ) : ℝ) * α := by push_cast; ring
  have e2 : (n : ℝ) * α + α = (((n + 1 : ℕ) : ℤ) : ℝ) * α := by push_cast; ring
  have e3 : ((n : ℝ) + 2) * α = (((n + 2 : ℕ) : ℤ) : ℝ) * α := by push_cast; ring
  have e4 : ((n : ℝ) + 1) * α = (((n + 1 : ℕ) : ℤ) : ℝ) * α := by push_cast; ring
  rw [e1, e2, e3, e4, ceil_eq_floor_add_one hα (by omega), ceil_eq_floor_add_one hα (by omega)]
  ring

end Coding

section Cells

variable {α : ℝ}

lemma lowerCell_iff (k : ℕ) (h0 : 0 < α) (h1 : α < 1) (X ℓ : ℝ)
    (hX0 : 0 ≤ X) (hXk : ∃ m : ℕ, m ≤ k ∧ cut α m = X) (hl : X + ℓ ≤ 1)
    (hXα : X < α) (hαY : α < X + ℓ)
    (hno : ∀ m : ℕ, m ≤ k → ¬ (X < cut α m ∧ cut α m < X + ℓ))
    (hY : X + ℓ < 1 → ∃ m : ℕ, m ≤ k ∧ cut α m = X + ℓ) (ρ : ℝ) :
    ρ ∈ lowerPhaseCell α k ↔ Int.fract (ρ - X) < ℓ := by
  have hr0 := Int.fract_nonneg ρ
  have hr1 := Int.fract_lt_one ρ
  have hrd : ρ = Int.fract ρ + ((⌊ρ⌋ : ℤ) : ℝ) := by
    have := Int.fract_add_floor ρ; linarith
  -- the cell condition in terms of `r = fract ρ`
  have hA : ρ ∈ lowerPhaseCell α k ↔
      ∀ n : ℕ, n < k → lowerWord α (Int.fract ρ) n = lowerWord α α n := by
    unfold lowerPhaseCell
    simp only [Set.mem_ofPred_eq]
    have e : ∀ n : ℕ, lowerWord α ρ n = lowerWord α (Int.fract ρ) n := by
      intro n
      conv_lhs => rw [hrd]
      exact lowerWord_intCast _ _ _ _
    constructor
    · intro h n hn; rw [← e, ← charWord_eq_lower]; exact h n hn
    · intro h n hn; rw [e, charWord_eq_lower]; exact h n hn
  have hfl_r : ⌊Int.fract ρ⌋ = 0 := Int.floor_eq_zero_iff.mpr ⟨hr0, hr1⟩
  have hfl_a : ⌊α⌋ = 0 := Int.floor_eq_zero_iff.mpr ⟨h0.le, h1⟩
  have hB : (∀ n : ℕ, n < k → lowerWord α (Int.fract ρ) n = lowerWord α α n) ↔
      ∀ m : ℕ, m ≤ k → ⌊(m : ℝ) * α + Int.fract ρ⌋ = ⌊(m : ℝ) * α + α⌋ := by
    have := letters_iff Int.floor α (Int.fract ρ) α k
    unfold lowerWord
    rw [this]
    simp only [hfl_r, hfl_a, sub_zero]
  have hC : (∀ m : ℕ, m ≤ k → ⌊(m : ℝ) * α + Int.fract ρ⌋ = ⌊(m : ℝ) * α + α⌋) ↔
      X ≤ Int.fract ρ ∧ Int.fract ρ < X + ℓ := by
    set r := Int.fract ρ with hr
    constructor
    · intro h
      by_cases hra : r ≤ α
      · have hcut : ∀ m : ℕ, m ≤ k → ¬ (r < cut α m ∧ cut α m ≤ α) := by
          intro m hm
          have := (floor_eq_iff ((m : ℝ) * α) r α hr0 h1 hra).mp (h m hm)
          rwa [← cut_eq] at this
        refine ⟨?_, by linarith⟩
        by_contra hlt
        push Not at hlt
        obtain ⟨m, hm, hmX⟩ := hXk
        exact hcut m hm ⟨by rw [hmX]; exact hlt, by rw [hmX]; exact hXα.le⟩
      · push Not at hra
        have hcut : ∀ m : ℕ, m ≤ k → ¬ (α < cut α m ∧ cut α m ≤ r) := by
          intro m hm
          have := (floor_eq_iff ((m : ℝ) * α) α r h0.le hr1 hra.le).mp (h m hm).symm
          rwa [← cut_eq] at this
        refine ⟨by linarith, ?_⟩
        by_contra hge
        push Not at hge
        obtain ⟨m, hm, hmY⟩ := hY (by linarith)
        exact hcut m hm ⟨by rw [hmY]; exact hαY, by rw [hmY]; exact hge⟩
    · rintro ⟨hXr, hrY⟩ m hm
      by_cases hra : r ≤ α
      · rw [floor_eq_iff ((m : ℝ) * α) r α hr0 h1 hra, ← cut_eq]
        rintro ⟨ha, hb⟩
        exact hno m hm ⟨by linarith, by linarith⟩
      · push Not at hra
        symm
        rw [floor_eq_iff ((m : ℝ) * α) α r h0.le hr1 hra.le, ← cut_eq]
        rintro ⟨ha, hb⟩
        exact hno m hm ⟨by linarith, by linarith⟩
  have hD : Int.fract (ρ - X) < ℓ ↔ X ≤ Int.fract ρ ∧ Int.fract ρ < X + ℓ := by
    have e : ρ - X = (Int.fract ρ - X) + ((⌊ρ⌋ : ℤ) : ℝ) := by linarith
    rw [e, Int.fract_add_intCast]
    set r := Int.fract ρ
    by_cases hrX : X ≤ r
    · have : Int.fract (r - X) = r - X := Int.fract_eq_self.mpr ⟨by linarith, by linarith⟩
      rw [this]
      constructor
      · intro h; exact ⟨hrX, by linarith⟩
      · intro h; linarith [h.2]
    · push Not at hrX
      have : Int.fract (r - X) = r - X + 1 := fract_eq_add_one (by linarith) (by linarith)
      rw [this]
      constructor
      · intro h; linarith
      · intro h; exact absurd h.1 (not_le.mpr hrX)
  rw [hA, hB, hC, hD]


lemma cut_ne_alpha (hα : Irrational α) (m : ℕ) : cut α m ≠ α := by
  intro h
  unfold cut at h
  rw [Int.fract_eq_iff] at h
  obtain ⟨_, _, z, hz⟩ := h
  have hne : ((m : ℤ) + 1) ≠ 0 := by omega
  have h3 : (((m : ℤ) + 1 : ℤ) : ℝ) * α = -(z : ℝ) := by push_cast; linarith
  have h4 : (((m : ℤ) + 1 : ℤ) : ℝ) * α = ((-z : ℤ) : ℝ) := by rw [h3]; push_cast; ring
  exact ((hα.intCast_mul hne).ne_int (-z)) h4

lemma upperCell_iff (hα : Irrational α) (k : ℕ) (h0 : 0 < α) (h1 : α < 1) (X ℓ : ℝ)
    (hX0 : 0 ≤ X) (hXk : ∃ m : ℕ, m ≤ k ∧ cut α m = X) (hl : X + ℓ ≤ 1) (hl1 : ℓ < 1)
    (hXα : X < α) (hαY : α < X + ℓ)
    (hno : ∀ m : ℕ, m ≤ k → ¬ (X < cut α m ∧ cut α m < X + ℓ))
    (hY : X + ℓ < 1 → ∃ m : ℕ, m ≤ k ∧ cut α m = X + ℓ) (ρ : ℝ) :
    ρ ∈ upperPhaseCell α k ↔ 0 < Int.fract (ρ - X) ∧ Int.fract (ρ - X) ≤ ℓ := by
  have hs0 : 0 < ρ - (⌈ρ⌉ : ℝ) + 1 := by linarith [Int.ceil_lt_add_one ρ]
  have hs1 : ρ - (⌈ρ⌉ : ℝ) + 1 ≤ 1 := by linarith [Int.le_ceil ρ]
  set s := ρ - (⌈ρ⌉ : ℝ) + 1 with hs
  have hrd : ρ = s + ((⌈ρ⌉ - 1 : ℤ) : ℝ) := by rw [hs]; push_cast; ring
  have hA : ρ ∈ upperPhaseCell α k ↔
      ∀ n : ℕ, n < k → upperWord α s n = upperWord α α n := by
    unfold upperPhaseCell
    simp only [Set.mem_ofPred_eq]
    have e : ∀ n : ℕ, upperWord α ρ n = upperWord α s n := by
      intro n
      conv_lhs => rw [hrd]
      exact upperWord_intCast _ _ _ _
    constructor
    · intro h n hn; rw [← e, ← charWord_eq_upper hα]; exact h n hn
    · intro h n hn; rw [e, charWord_eq_upper hα]; exact h n hn
  have hce_s : ⌈s⌉ = 1 := by
    rw [Int.ceil_eq_iff]; constructor <;> push_cast <;> linarith
  have hce_a : ⌈α⌉ = 1 := by
    rw [Int.ceil_eq_iff]; constructor <;> push_cast <;> linarith
  have hB : (∀ n : ℕ, n < k → upperWord α s n = upperWord α α n) ↔
      ∀ m : ℕ, m ≤ k → ⌈(m : ℝ) * α + s⌉ = ⌈(m : ℝ) * α + α⌉ := by
    have := letters_iff Int.ceil α s α k
    unfold upperWord
    rw [this]
    simp only [hce_s, hce_a]
    refine forall_congr' fun m => imp_congr_right fun hm => by omega
  have hC : (∀ m : ℕ, m ≤ k → ⌈(m : ℝ) * α + s⌉ = ⌈(m : ℝ) * α + α⌉) ↔
      X < s ∧ s ≤ X + ℓ := by
    constructor
    · intro h
      by_cases hsa : s ≤ α
      · have hcut : ∀ m : ℕ, m ≤ k → ¬ (s ≤ cut α m ∧ cut α m < α) := by
          intro m hm
          have := (ceil_eq_iff ((m : ℝ) * α) s α hs0 h1.le hsa).mp (h m hm)
          rwa [← cut_eq] at this
        refine ⟨?_, by linarith⟩
        by_contra hlt
        push Not at hlt
        obtain ⟨m, hm, hmX⟩ := hXk
        exact hcut m hm ⟨by rw [hmX]; exact hlt, by rw [hmX]; exact hXα⟩
      · push Not at hsa
        have hcut : ∀ m : ℕ, m ≤ k → ¬ (α ≤ cut α m ∧ cut α m < s) := by
          intro m hm
          have := (ceil_eq_iff ((m : ℝ) * α) α s h0 hs1 hsa.le).mp (h m hm).symm
          rwa [← cut_eq] at this
        refine ⟨by linarith, ?_⟩
        by_contra hge
        push Not at hge
        obtain ⟨m, hm, hmY⟩ := hY (by linarith)
        exact hcut m hm ⟨by rw [hmY]; exact hαY.le, by rw [hmY]; exact hge⟩
    · rintro ⟨hXs, hsY⟩ m hm
      by_cases hsa : s ≤ α
      · rw [ceil_eq_iff ((m : ℝ) * α) s α hs0 h1.le hsa, ← cut_eq]
        rintro ⟨ha, hb⟩
        exact hno m hm ⟨by linarith, by linarith⟩
      · push Not at hsa
        symm
        rw [ceil_eq_iff ((m : ℝ) * α) α s h0 hs1 hsa.le, ← cut_eq]
        rintro ⟨ha, hb⟩
        have hne := cut_ne_alpha hα m
        have : α < cut α m := lt_of_le_of_ne ha (Ne.symm hne)
        exact hno m hm ⟨by linarith, by linarith⟩
  have hD : (0 < Int.fract (ρ - X) ∧ Int.fract (ρ - X) ≤ ℓ) ↔ X < s ∧ s ≤ X + ℓ := by
    have e : ρ - X = (s - X) + ((⌈ρ⌉ - 1 : ℤ) : ℝ) := by push_cast; linarith
    rw [e, Int.fract_add_intCast]
    by_cases hXs : X < s
    · have hsX1 : s - X ≤ 1 := by linarith
      by_cases hsY : s ≤ X + ℓ
      · have : Int.fract (s - X) = s - X := Int.fract_eq_self.mpr ⟨by linarith, by linarith⟩
        rw [this]
        exact ⟨fun _ => ⟨hXs, hsY⟩, fun _ => ⟨by linarith, by linarith⟩⟩
      · push Not at hsY
        constructor
        · rintro ⟨hp, hq⟩
          exfalso
          rcases hsX1.lt_or_eq with hlt | heq
          · rw [Int.fract_eq_self.mpr ⟨by linarith, hlt⟩] at hq
            linarith
          · rw [heq, Int.fract_one] at hp
            exact lt_irrefl _ hp
        · intro h; exact absurd h.2 (not_le.mpr hsY)
    · push Not at hXs
      constructor
      · rintro ⟨hp, hq⟩
        exfalso
        rcases hXs.lt_or_eq with hlt | heq
        · rw [fract_eq_add_one (by linarith) (by linarith)] at hq
          linarith
        · rw [heq, sub_self, Int.fract_zero] at hp
          exact lt_irrefl _ hp
      · intro h; exact absurd h.1 (not_lt.mpr hXs)
  rw [hA, hB, hC, hD]

end Cells

section Final

variable {α : ℝ}

lemma cut_sub_cut (α : ℝ) (m a : ℕ) :
    Int.fract (cut α m - cut α a) = fr α ((a : ℤ) - m) := by
  unfold cut fr
  rw [Int.fract_fract_sub_fract]
  congr 1
  push_cast
  ring

lemma cut_eq_fr (α : ℝ) (m : ℕ) : cut α m = fr α (-(m : ℤ)) := by
  unfold cut fr
  push_cast
  ring_nf

lemma fr_one (hα0 : 0 < α) (hα1 : α < 1) : fr α 1 = α := by
  unfold fr
  rw [Int.cast_one, one_mul]
  exact Int.fract_eq_self.mpr ⟨hα0.le, hα1⟩

lemma upper_aux (x y σ : ℝ) (h : Int.fract (y - σ) < Int.fract (y - x)) :
    0 < Int.fract (σ - x) ∧ Int.fract (σ - x) ≤ Int.fract (y - x) := by
  have e : Int.fract (y - σ) = Int.fract (Int.fract (y - x) - Int.fract (σ - x)) := by
    rw [Int.fract_fract_sub_fract]; congr 1; ring
  rw [e] at h
  have hl0 := Int.fract_nonneg (y - x)
  have hl1 := Int.fract_lt_one (y - x)
  have hs0 := Int.fract_nonneg (σ - x)
  have hs1 := Int.fract_lt_one (σ - x)
  set ℓ := Int.fract (y - x)
  set s := Int.fract (σ - x)
  by_cases hsℓ : s ≤ ℓ
  · rcases hs0.lt_or_eq with hp | hp
    · exact ⟨hp, hsℓ⟩
    · exfalso
      rw [← hp, sub_zero, Int.fract_eq_self.mpr ⟨hl0, hl1⟩] at h
      exact lt_irrefl _ h
  · exfalso
    push Not at hsℓ
    rw [fract_eq_add_one (by linarith) (by linarith)] at h
    linarith


/-- Reflection `j -> k - j` carries the longest gap containing `(k + 1) α`
to a longest gap of the cuts `-j α` containing `α`. -/
lemma cell_data (hα : Irrational α) {k : ℕ} (hk : 1 ≤ k) :
    ∃ a b : ℕ, a ≤ k ∧ b ≤ k ∧ a ≠ b ∧
      (∀ m : ℕ, m ≤ k → m ≠ a → fr α ((a : ℤ) - b) ≤ fr α ((a : ℤ) - m)) ∧
      fr α ((a : ℤ) + 1) < fr α ((a : ℤ) - b) ∧
      ∀ a1 b1 : ℕ, SGap α k a1 b1 → fr α ((b1 : ℤ) - a1) ≤ fr α ((a : ℤ) - b) := by
  obtain ⟨u, v, hS, hin, hmax⟩ := exists_longest_new hα hk
  obtain ⟨huk, hvk, huv, hmin⟩ := hS
  refine ⟨k - u, k - v, by omega, by omega, by omega, ?_, ?_, ?_⟩
  · intro m hm hma
    have h := hmin (k - m) (by omega) (by omega)
    have e2 : ((k - u : ℕ) : ℤ) - ((k - v : ℕ) : ℤ) = (v : ℤ) - u := by omega
    have e3 : ((k - m : ℕ) : ℤ) - u = ((k - u : ℕ) : ℤ) - m := by omega
    rw [e2]
    rw [e3] at h
    exact h
  · have e : (((k - u : ℕ) : ℤ) + 1) = ((k : ℤ) + 1) - u := by omega
    have e2 : ((k - u : ℕ) : ℤ) - ((k - v : ℕ) : ℤ) = (v : ℤ) - u := by omega
    rw [e, e2]
    exact hin
  · intro a1 b1 h
    have e2 : ((k - u : ℕ) : ℤ) - ((k - v : ℕ) : ℤ) = (v : ℤ) - u := by omega
    rw [e2]
    exact hmax a1 b1 h


end Final

/-- Claim L9533. -/
theorem claim : statement := by
  intro α hα h0 h1 k hk
  obtain ⟨a, b, hak, hbk, hab, hR, hin, hmax⟩ := cell_data hα hk
  obtain ⟨ℓ, hℓ⟩ : ∃ ℓ, fr α ((a : ℤ) - b) = ℓ := ⟨_, rfl⟩
  rw [hℓ] at hR hin hmax
  have hℓ0 : 0 < ℓ := hℓ ▸ fr_pos hα (by omega)
  have hℓ1 : ℓ < 1 := hℓ ▸ fr_lt_one _
  obtain ⟨X, hX⟩ : ∃ X, cut α a = X := ⟨_, rfl⟩
  obtain ⟨y, hy⟩ : ∃ y, cut α b = y := ⟨_, rfl⟩
  have hXnn : 0 ≤ X := hX ▸ Int.fract_nonneg _
  have hyℓ : Int.fract (y - X) = ℓ := by
    rw [← hy, ← hX, cut_sub_cut, hℓ]
  have hXfr : X = fr α (-(a : ℤ)) := by rw [← hX, cut_eq_fr]
  have hfa0 : ∀ _ : a ≠ 0, ℓ ≤ fr α (a : ℤ) := by
    intro ha0
    have := hR 0 (by omega) (Ne.symm ha0)
    simpa using this
  have hl : X + ℓ ≤ 1 := by
    by_cases ha0 : a = 0
    · have : X = 0 := by rw [← hX, ha0]; simp [cut]
      linarith
    · have hneg := fr_neg hα (m := (a : ℤ)) (by omega)
      have := hfa0 ha0
      rw [hXfr, hneg]
      linarith
  have hαY : X < α ∧ α < X + ℓ := by
    by_cases ha0 : a = 0
    · have hX0 : X = 0 := by rw [← hX, ha0]; simp [cut]
      have hin' : α < ℓ := by
        rw [ha0] at hin
        have := fr_one h0 h1
        simpa [this] using hin
      exact ⟨by linarith, by linarith⟩
    · have hneg := fr_neg hα (m := (a : ℤ)) (by omega)
      have hA := hfa0 ha0
      have hAp := fr_pos hα (m := (a : ℤ)) (by omega)
      have hs := fr_add (α := α) (a : ℤ) 1
      rw [fr_one h0 h1] at hs
      have hp1 := fr_pos hα (m := (a : ℤ) + 1) (by omega)
      have hXa : X = 1 - fr α (a : ℤ) := by rw [hXfr, hneg]
      rcases hs with hs | hs
      · exfalso; linarith
      · constructor <;> linarith
  obtain ⟨hXα, hαY⟩ := hαY
  have hno : ∀ m : ℕ, m ≤ k → ¬ (X < cut α m ∧ cut α m < X + ℓ) := by
    intro m hm ⟨hm1, hm2⟩
    by_cases hma : m = a
    · rw [hma, hX] at hm1; exact lt_irrefl _ hm1
    · have h := hR m hm hma
      rw [← cut_sub_cut α m a, hX, Int.fract_eq_self.mpr ⟨by linarith, by linarith⟩] at h
      linarith
  have hY : X + ℓ < 1 → ∃ m : ℕ, m ≤ k ∧ cut α m = X + ℓ := by
    intro hlt
    refine ⟨b, hbk, ?_⟩
    have hd := hyℓ
    rw [Int.fract_eq_iff] at hd
    obtain ⟨_, _, z, hz⟩ := hd
    have hy0 : 0 ≤ y := hy ▸ Int.fract_nonneg _
    have hy1 : y < 1 := hy ▸ Int.fract_lt_one _
    have hz1 : (z : ℝ) < 1 := by linarith
    have hz2 : (-2 : ℝ) < z := by linarith
    have hz3 : z < 1 := by exact_mod_cast hz1
    have hz4 : -2 < z := by exact_mod_cast hz2
    have hz5 : z = 0 ∨ z = -1 := by
      have : z ≠ -2 := by omega
      omega
    rcases hz5 with rfl | rfl
    · rw [hy]; simp at hz; linarith
    · exfalso; simp at hz; linarith
  have hXk : ∃ m : ℕ, m ≤ k ∧ cut α m = X := ⟨a, hak, hX⟩
  have hlow : lowerPhaseCell α k = {ρ | Int.fract (ρ - X) < Int.fract (y - X)} := by
    ext ρ
    rw [Set.mem_ofPred_eq, hyℓ]
    exact lowerCell_iff k h0 h1 X ℓ hXnn hXk hl hXα hαY hno hY ρ
  have hup : upperPhaseCell α k =
      {ρ | 0 < Int.fract (ρ - X) ∧ Int.fract (ρ - X) ≤ Int.fract (y - X)} := by
    ext ρ
    rw [Set.mem_ofPred_eq, hyℓ]
    exact upperCell_iff hα k h0 h1 X ℓ hXnn hXk hl hℓ1 hXα hαY hno hY ρ
  have hcell : IsCellOf (cutPoints α k) X y := by
    refine ⟨⟨a, hak, by rw [← hX]; rfl⟩, ⟨b, hbk, by rw [← hy]; rfl⟩, ?_, ?_⟩
    · intro hxy
      have : Int.fract (y - X) = 0 := by rw [← hxy, sub_self, Int.fract_zero]
      linarith
    · rintro z ⟨j, hj, hz⟩ ⟨hp, hq⟩
      have hzj : z = cut α j := hz
      have hsub := cut_sub_cut α j a
      rw [hX] at hsub
      rw [hzj, hsub] at hp hq
      rw [hyℓ] at hq
      by_cases hja : j = a
      · rw [hja, sub_self] at hp
        have h00 : fr α 0 = 0 := by simp [fr]
        simp [h00] at hp
      · have := hR j hj hja
        linarith
  have hmaxcell : ∀ x' y' : ℝ, IsCellOf (cutPoints α k) x' y' →
      Int.fract (y' - x') ≤ Int.fract (y - X) := by
    rintro x' y' ⟨⟨a1, ha1, hx'⟩, ⟨b1, hb1, hy'⟩, hne, hcond⟩
    have hx'c : x' = cut α a1 := hx'
    have hy'c : y' = cut α b1 := hy'
    have hab1 : a1 ≠ b1 := by
      intro h; apply hne; rw [hx'c, hy'c, h]
    have hrg : RGap α k b1 a1 := by
      refine ⟨hb1, ha1, hab1.symm, fun i hi hia => ?_⟩
      have hc := hcond (cut α i) ⟨i, hi, rfl⟩
      rw [hx'c, hy'c, cut_sub_cut α i a1, cut_sub_cut α b1 a1] at hc
      have hpos := fr_pos hα (m := (a1 : ℤ) - i) (by omega)
      by_contra hlt
      push Not at hlt
      exact hc ⟨hpos, hlt⟩
    have hsg := rgap_sgap hα hrg
    have := hmax b1 a1 hsg
    rw [hyℓ, hx'c, hy'c, cut_sub_cut α b1 a1]
    exact this
  refine ⟨⟨X, y, hcell, hlow, hup, hmaxcell⟩, ?_, ?_⟩
  · intro ρ m
    obtain ⟨j, hj, hfj⟩ := cover hα hk ℓ (fun a1 b1 h => hmax a1 b1 h)
      (ρ + (m : ℝ) * α - X)
    refine ⟨m + j, by omega, by omega, fun n hn => ?_⟩
    rw [lowerWord_shift]
    have hmem : ρ + ((m + j : ℕ) : ℝ) * α ∈ lowerPhaseCell α k := by
      rw [hlow, Set.mem_ofPred_eq, hyℓ]
      have e : ρ + ((m + j : ℕ) : ℝ) * α - X = ρ + (m : ℝ) * α - X + (j : ℝ) * α := by
        push_cast; ring
      rw [e]
      exact hfj
    exact hmem n hn
  · intro ρ m
    obtain ⟨j, hj, hfj⟩ := cover hα hk ℓ (fun a1 b1 h => hmax a1 b1 h)
      (y - ρ - (m : ℝ) * α - (k : ℝ) * α)
    refine ⟨m + (k - j), by omega, by omega, fun n hn => ?_⟩
    rw [upperWord_shift]
    have hmem : ρ + ((m + (k - j) : ℕ) : ℝ) * α ∈ upperPhaseCell α k := by
      rw [hup, Set.mem_ofPred_eq]
      apply upper_aux X y
      rw [hyℓ]
      have e : y - (ρ + ((m + (k - j) : ℕ) : ℝ) * α) =
          y - ρ - (m : ℝ) * α - (k : ℝ) * α + (j : ℝ) * α := by
        rw [Nat.cast_add, Nat.cast_sub hj]; ring
      rw [e]
      exact hfj
    exact hmem n hn

end Collatz.L9533
