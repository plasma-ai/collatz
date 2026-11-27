/-
Collatz/SpinePotential/L93_EntrySequenceRealizer/Proof.lean -- proof of claim L93.

Wiki claim: wiki/theory/spine_potential/L93_entry_sequence_realizer (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Exact chains over any commutative ring (`Chain`): concatenation
  (`chain_append`), oddness of the iterates (`chain_odd`), the affine
  window form `2^{e(w)} y = a^{|w|} x + rho(w)` (`chain_affine`, the
  general-(a, b) form of L26's (B2), derived here) and (V2) transport
  (`chain_transport`); odd `a` is coprime to every `2^k`
  (`isCoprime_two_pow`).
* One-block algebra: two odd realizers of a word agree mod `2^{e+1}`
  (`chain_congr`, the uniqueness half of (V1)); `2^{e+1} ∣ y - x`
  copies `x`'s word onto `y` (`chain_force`, (V4)); a valuation `A`
  against one at least `A + 1` gives depth exactly `e + A`
  (`chain_exact`, (V3)), in any domain where `2 ≠ 0` and `2 ∤ 1`.
* The 2-adic integers: odd elements are exactly the units
  (`isUnit_iff_odd`), `val2` reads divisibility by powers of 2
  (`le_val2_iff`, `val2_eq_iff`), and `syr2` is the exact step
  (`step2`, `step2_of`), so `Realizes2` and `Chain` agree
  (`chain_of_realizes2`, `realizes2_of_chain`). The integer map is
  bridged the same way (`stepZ`, `chainZ_of_realizes`,
  `realizes_of_chainZ`) and into `ℤ_[2]` (`cast_step`,
  `realizes_of_realizes2_cast`, `realizes2_cast_of_realizes`).
* Lemma V: existence of an odd realizer by the (V1) induction step, the
  next letter solved by Bezout (`exists_odd_chain`); `classRes` finds a
  realizer below `2^{e+1}` (`classRes_spec`); the class is exactly the
  residue class of `classRes` (`v1_iff`); (V2)-(V4) read off the chain
  lemmas, (V3) by `v3_core` on the smaller of `A`, `B`.
* The periodic point: `x_W (2^sigma - a^P) = rho(V)` (`xW_mul_den`),
  `x_W` odd (`xW_odd`); an odd integer realizer of `V` is congruent to
  `x_W` mod `2^{sigma+1}`, so `x_W` realizes `V` and returns to itself
  (`chain_xW`, `chain_xW_wpow`); the sign from `rho(V) = b rho_1(V)`
  with `rho_1(V) > 0` for `a > 0` (`wordRho_eq_mul`,
  `wordRho_one_pos`).
* The realizer: `U` splits at each V-run (`realizerWord_split`,
  `chain_block`); a run `V^m` puts the point at depth at least
  `m sigma + 1` (`entry_depth`), and a run followed by the connector
  `v_1 + 1` at depth exactly `m sigma + v_1` (`connector_depth`, with
  `m = 0` at the exits); `d_i < m_i sigma + 1` (`lt_mCeil`); positivity
  (`iterate_syr_pos`); the least positive member (`classRes_le`).
* The dual contract: the prefix residues are Cauchy in `ℤ_[2]`
  (`le_sum_schedWord`, `norm_le_of_dvd`), their limit realizes every
  prefix (`dvd_of_norm_le`, `chain_force`), it is unique by
  `chain_congr`, and an integer limit enters at depth `> d_i` at every
  V-run by `entry_depth`.
* `claim` assembles the seven parts.
-/
import Collatz.SpinePotential.L93_EntrySequenceRealizer.Statement
import Mathlib.RingTheory.Coprime.Lemmas
import Mathlib.Tactic.LinearCombination
import Mathlib.Analysis.SpecificLimits.Basic
import Mathlib.NumberTheory.Padics.RingHoms
import Mathlib.Data.List.GetD

namespace Collatz.L93

/-! ### Exact chains over a commutative ring -/

section Generic

variable {R : Type*} [CommRing R]

/-- `Chain a b w x y`: the exact dynamics `x ↦ (a x + b)/2^e` steps
through the letters of `w` from `x` to `y`, each quotient odd. -/
def Chain (a b : ℤ) : List ℕ → R → R → Prop
  | [], x, y => y = x
  | u :: t, x, y => ∃ x₁ : R, 2 ^ u * x₁ = (a : R) * x + b ∧ Odd x₁ ∧ Chain a b t x₁ y

theorem chain_append {a b : ℤ} : ∀ (w₁ w₂ : List ℕ) (x z : R),
    Chain a b (w₁ ++ w₂) x z ↔ ∃ y, Chain a b w₁ x y ∧ Chain a b w₂ y z
  | [], w₂, x, z => by simp [Chain]
  | u :: t, w₂, x, z => by
    simp only [List.cons_append, Chain]
    constructor
    · rintro ⟨x₁, h1, h2, h3⟩
      obtain ⟨y, hy1, hy2⟩ := (chain_append t w₂ x₁ z).1 h3
      exact ⟨y, ⟨x₁, h1, h2, hy1⟩, hy2⟩
    · rintro ⟨y, ⟨x₁, h1, h2, hy1⟩, hy2⟩
      exact ⟨x₁, h1, h2, (chain_append t w₂ x₁ z).2 ⟨y, hy1, hy2⟩⟩

theorem chain_odd {a b : ℤ} : ∀ (w : List ℕ) {x y : R}, Odd x → Chain a b w x y → Odd y
  | [], x, y, hx, h => by
    have h' : y = x := h
    rw [h']; exact hx
  | _ :: t, _, _, _, ⟨_, _, h2, h3⟩ => chain_odd t h2 h3

/-- The affine window form: `2^{e(w)} y = a^{|w|} x + rho(w)`. -/
theorem chain_affine {a b : ℤ} : ∀ (w : List ℕ) {x y : R}, Chain a b w x y →
    2 ^ w.sum * y = (a : R) ^ w.length * x + (wordRho a b w : R)
  | [], x, y, h => by
    have h' : y = x := h
    simp [h', wordRho]
  | u :: t, x, y, ⟨x₁, h1, _, h3⟩ => by
    have ih := chain_affine t h3
    simp only [List.sum_cons, List.length_cons, wordRho]
    push_cast
    linear_combination (2 : R) ^ u * ih + (a : R) ^ t.length * h1

/-- (V2) transport: `2^e (y' - x') = a^j (y - x)`. -/
theorem chain_transport {a b : ℤ} {w : List ℕ} {y y' x x' : R}
    (hy : Chain a b w y y') (hx : Chain a b w x x') :
    2 ^ w.sum * (y' - x') = (a : R) ^ w.length * (y - x) := by
  linear_combination chain_affine w hy - chain_affine w hx

theorem isCoprime_two_pow {a : ℤ} (ha : Odd a) (L k : ℕ) :
    IsCoprime ((2 : R) ^ k) ((a : R) ^ L) := by
  obtain ⟨c, rfl⟩ := ha
  have h : IsCoprime (2 : R) ((2 * c + 1 : ℤ) : R) :=
    ⟨-(c : R), 1, by push_cast; ring⟩
  exact h.pow

theorem two_dvd_sub_of_odd {y x : R} (hy : Odd y) (hx : Odd x) : 2 ∣ y - x := by
  obtain ⟨k, rfl⟩ := hy
  obtain ⟨l, rfl⟩ := hx
  exact ⟨k - l, by ring⟩

theorem odd_add_two_dvd {x y : R} (hx : Odd x) (h : 2 ∣ y - x) : Odd y := by
  obtain ⟨k, rfl⟩ := hx
  obtain ⟨t, ht⟩ := h
  exact ⟨k + t, by linear_combination ht⟩

/-- Two odd points realizing the same word are congruent mod
`2^{e+1}`. -/
theorem chain_congr {a b : ℤ} (ha : Odd a) {w : List ℕ} {y y' x x' : R}
    (hy0 : Odd y) (hx0 : Odd x) (hy : Chain a b w y y') (hx : Chain a b w x x') :
    2 ^ (w.sum + 1) ∣ y - x := by
  obtain ⟨t, ht⟩ := two_dvd_sub_of_odd (chain_odd w hy0 hy) (chain_odd w hx0 hx)
  have hT := chain_transport hy hx
  have hd : (2 : R) ^ (w.sum + 1) ∣ (a : R) ^ w.length * (y - x) :=
    ⟨t, by rw [← hT, ht]; ring⟩
  exact (isCoprime_two_pow ha w.length (w.sum + 1)).dvd_of_dvd_mul_left hd

/-- (V4) forcing: `2^{e+1} ∣ y - x` copies `x`'s word onto `y`. -/
theorem chain_force {a b : ℤ} : ∀ (w : List ℕ) {x x' : R} (y : R), Chain a b w x x' →
    2 ^ (w.sum + 1) ∣ y - x → ∃ y', Chain a b w y y'
  | [], _, _, y, _, _ => ⟨y, rfl⟩
  | u :: t, x, x', y, ⟨x₁, h1, h2, h3⟩, ⟨s, hs⟩ => by
    obtain ⟨y', hy'⟩ := chain_force t (x₁ + 2 ^ (t.sum + 1) * ((a : R) * s)) h3
      ⟨(a : R) * s, by ring⟩
    refine ⟨y', x₁ + 2 ^ (t.sum + 1) * ((a : R) * s), ?_, ?_, hy'⟩
    · simp only [List.sum_cons] at hs
      linear_combination h1 - (a : R) * hs
    · exact odd_add_two_dvd h2 ⟨2 ^ t.sum * ((a : R) * s), by ring⟩

/-- (V3) exact divergence: if `y'` steps with valuation exactly `A` and
`2^{A+1} ∣ a x' + b`, then `v2(y - x) = e + A` exactly. -/
theorem chain_exact [IsDomain R] (h20 : (2 : R) ≠ 0) (h21 : ¬ (2 : R) ∣ 1) {a b : ℤ}
    (ha : Odd a) {w : List ℕ} {y y' x x' y₁ : R} {A : ℕ}
    (hy : Chain a b w y y') (hx : Chain a b w x x')
    (h1 : 2 ^ A * y₁ = (a : R) * y' + b) (hy₁ : Odd y₁)
    (hxA : 2 ^ (A + 1) ∣ (a : R) * x' + b) :
    2 ^ (w.sum + A) ∣ y - x ∧ ¬ 2 ^ (w.sum + A + 1) ∣ y - x := by
  obtain ⟨t, ht⟩ := hxA
  have hT := chain_transport hy hx
  have hid : (a : R) ^ (w.length + 1) * (y - x) = 2 ^ (w.sum + A) * (y₁ - 2 * t) := by
    linear_combination (-(a : R)) * hT - (2 : R) ^ w.sum * h1 - (2 : R) ^ w.sum * ht
  have hW : Odd (y₁ - 2 * t) := odd_add_two_dvd hy₁ ⟨-t, by ring⟩
  refine ⟨?_, ?_⟩
  · exact (isCoprime_two_pow ha (w.length + 1) (w.sum + A)).dvd_of_dvd_mul_left
      ⟨y₁ - 2 * t, hid⟩
  · rintro ⟨s, hs⟩
    have h2k : (2 : R) ^ (w.sum + A) ≠ 0 := pow_ne_zero _ h20
    have hc : y₁ - 2 * t = 2 * ((a : R) ^ (w.length + 1) * s) := by
      apply mul_left_cancel₀ h2k
      rw [← hid, hs]; ring
    obtain ⟨k, hk⟩ := hW
    exact h21 ⟨(a : R) ^ (w.length + 1) * s - k, by linear_combination hk.symm + hc⟩

/-- Casting a chain along a ring hom. -/
theorem chain_map {S : Type*} [CommRing S] (f : R →+* S) {a b : ℤ} :
    ∀ (w : List ℕ) {x y : R}, Chain a b w x y → Chain a b w (f x) (f y)
  | [], x, y, h => by
    have h' : y = x := h
    show f y = f x
    rw [h']
  | u :: t, x, y, ⟨x₁, h1, h2, h3⟩ => ⟨f x₁, by
      have := congrArg f h1
      simpa [map_mul, map_add, map_pow, map_intCast, map_ofNat] using this,
    h2.map f, chain_map f t h3⟩

end Generic

/-! ### The 2-adic integers: parity, units, valuation -/

section TwoAdic

theorem two_ne_zero_Z2 : (2 : ℤ_[2]) ≠ 0 := two_ne_zero

theorem not_two_dvd_one_Z2 : ¬ (2 : ℤ_[2]) ∣ 1 := by
  intro h
  have hu : IsUnit (2 : ℤ_[2]) := isUnit_of_dvd_one h
  rw [PadicInt.isUnit_iff] at hu
  have h2 := PadicInt.norm_p (p := 2)
  simp only [Nat.cast_ofNat] at h2
  rw [h2] at hu
  norm_num at hu

theorem isUnit_iff_not_two_dvd {z : ℤ_[2]} : IsUnit z ↔ ¬ (2 : ℤ_[2]) ∣ z := by
  rw [← not_iff_not, not_not, PadicInt.not_isUnit_iff]
  have := PadicInt.norm_lt_one_iff_dvd (p := 2) z
  simpa using this

theorem odd_iff_not_two_dvd {z : ℤ_[2]} : Odd z ↔ ¬ (2 : ℤ_[2]) ∣ z := by
  constructor
  · rintro ⟨k, rfl⟩ ⟨t, ht⟩
    exact not_two_dvd_one_Z2 ⟨t - k, by linear_combination ht⟩
  · intro h
    obtain ⟨n, hn, hmem⟩ := PadicInt.exists_mem_range (p := 2) (x := z)
    rw [PadicInt.maximalIdeal_eq_span_p, Ideal.mem_span_singleton] at hmem
    simp only [Nat.cast_ofNat] at hmem
    interval_cases n
    · exact absurd (by simpa using hmem) h
    · obtain ⟨t, ht⟩ := hmem
      exact ⟨t, by push_cast at ht; linear_combination ht⟩

theorem isUnit_iff_odd {z : ℤ_[2]} : IsUnit z ↔ Odd z := by
  rw [isUnit_iff_not_two_dvd, odd_iff_not_two_dvd]

theorem two_pow_dvd_iff_le {z : ℤ_[2]} (hz : z ≠ 0) (n : ℕ) :
    (2 : ℤ_[2]) ^ n ∣ z ↔ n ≤ z.valuation := by
  have := PadicInt.mem_span_pow_iff_le_valuation (p := 2) z hz n
  rw [Ideal.mem_span_singleton] at this
  simpa using this

theorem le_val2_iff {z : ℤ_[2]} (n : ℕ) :
    (n : ℕ∞) ≤ val2 z ↔ (2 : ℤ_[2]) ^ n ∣ z := by
  by_cases hz : z = 0
  · simp [val2, hz]
  · simp only [val2, hz, ite_false, Nat.cast_le]
    exact (two_pow_dvd_iff_le hz n).symm

theorem val2_eq_iff {z : ℤ_[2]} (n : ℕ) :
    val2 z = n ↔ (2 : ℤ_[2]) ^ n ∣ z ∧ ¬ (2 : ℤ_[2]) ^ (n + 1) ∣ z := by
  by_cases hz : z = 0
  · simp [val2, hz]
  · simp only [val2, hz, ite_false, Nat.cast_inj, two_pow_dvd_iff_le hz]
    omega

theorem val2_eq_top_iff {z : ℤ_[2]} : val2 z = ⊤ ↔ z = 0 := by
  by_cases hz : z = 0 <;> simp [val2, hz]

theorem val2_neg (z : ℤ_[2]) : val2 (-z) = val2 z := by
  by_cases hz : z = 0
  · simp [hz]
  · have hz' : -z ≠ 0 := neg_ne_zero.mpr hz
    simp only [val2, hz, hz', ite_false, Nat.cast_inj]
    apply le_antisymm
    · rw [← two_pow_dvd_iff_le hz]
      exact (dvd_neg.mp ((two_pow_dvd_iff_le hz' _).2 le_rfl))
    · rw [← two_pow_dvd_iff_le hz']
      exact dvd_neg.mpr ((two_pow_dvd_iff_le hz _).2 le_rfl)

theorem val2_sub_comm (y x : ℤ_[2]) : val2 (y - x) = val2 (x - y) := by
  rw [← neg_sub, val2_neg]

/-- One 2-adic block: a finite valuation `k` gives the exact step
`2^k Syr(z) = a z + b` with odd quotient. -/
theorem step2 {a b : ℤ} {z : ℤ_[2]} {k : ℕ} (h : vval2 a b z = k) :
    2 ^ k * syr2 a b z = (a : ℤ_[2]) * z + b ∧ Odd (syr2 a b z) := by
  have hne : (a : ℤ_[2]) * z + b ≠ 0 := by
    intro h0
    simp [vval2, val2, h0] at h
  have hv : ((a : ℤ_[2]) * z + b).valuation = k := by
    simpa [vval2, val2, hne] using h
  have hs : syr2 a b z = (PadicInt.unitCoeff hne : ℤ_[2]) := by simp [syr2, hne]
  refine ⟨?_, ?_⟩
  · rw [hs]
    conv_rhs => rw [PadicInt.unitCoeff_spec hne]
    rw [hv]
    push_cast
    ring
  · rw [hs]
    exact isUnit_iff_odd.1 (Units.isUnit _)

/-- Conversely an exact step with odd quotient is the 2-adic block. -/
theorem step2_of {a b : ℤ} {z y₁ : ℤ_[2]} {k : ℕ}
    (h : 2 ^ k * y₁ = (a : ℤ_[2]) * z + b) (hy : Odd y₁) :
    vval2 a b z = k ∧ syr2 a b z = y₁ := by
  have hval : vval2 a b z = k := by
    rw [vval2, ← h, val2_eq_iff]
    refine ⟨dvd_mul_right _ _, ?_⟩
    rintro ⟨t, ht⟩
    apply odd_iff_not_two_dvd.1 hy
    refine ⟨t, mul_left_cancel₀ (pow_ne_zero k two_ne_zero_Z2) ?_⟩
    rw [ht]; ring
  refine ⟨hval, ?_⟩
  obtain ⟨hs, _⟩ := step2 hval
  exact mul_left_cancel₀ (pow_ne_zero k two_ne_zero_Z2) (hs.trans h.symm)

theorem realizes2_cons {a b : ℤ} {k : ℕ} {t : List ℕ} {z : ℤ_[2]} :
    Realizes2 a b (k :: t) z ↔ vval2 a b z = k ∧ Realizes2 a b t (syr2 a b z) := by
  constructor
  · intro h
    refine ⟨h 0 (by simp), fun j hj => ?_⟩
    have := h (j + 1) (by simp; omega)
    simpa [Function.iterate_succ_apply] using this
  · rintro ⟨h0, ht⟩ j hj
    cases j with
    | zero => simpa using h0
    | succ j => simpa [Function.iterate_succ_apply] using ht j (by simp at hj; omega)

theorem chain_of_realizes2 {a b : ℤ} : ∀ (w : List ℕ) {z : ℤ_[2]}, Realizes2 a b w z →
    Chain a b w z ((syr2 a b)^[w.length] z)
  | [], _, _ => rfl
  | _ :: t, z, h => by
    obtain ⟨h0, ht⟩ := realizes2_cons.1 h
    obtain ⟨hs, ho⟩ := step2 h0
    exact ⟨syr2 a b z, hs, ho, by
      simpa [Function.iterate_succ_apply] using chain_of_realizes2 t ht⟩

theorem realizes2_of_chain {a b : ℤ} : ∀ (w : List ℕ) {z z' : ℤ_[2]}, Chain a b w z z' →
    Realizes2 a b w z ∧ (syr2 a b)^[w.length] z = z'
  | [], _, _, h => ⟨fun _ hk => absurd hk (by simp), h.symm⟩
  | _ :: t, _, _, ⟨_, h1, h2, h3⟩ => by
    obtain ⟨hv, hs⟩ := step2_of h1 h2
    obtain ⟨ih1, ih2⟩ := realizes2_of_chain t h3
    refine ⟨realizes2_cons.2 ⟨hv, hs ▸ ih1⟩, ?_⟩
    simp [Function.iterate_succ_apply, hs, ih2]

end TwoAdic

/-! ### The integer map -/

section Integer

theorem padicValInt_two_eq {z : ℤ} {k : ℕ} (hz : z ≠ 0) (h1 : (2 : ℤ) ^ k ∣ z)
    (h2 : ¬ (2 : ℤ) ^ (k + 1) ∣ z) : padicValInt 2 z = k := by
  have e1 := (padicValInt_dvd_iff (p := 2) k z).1 (by exact_mod_cast h1)
  have e2 : ¬ (k + 1 ≤ padicValInt 2 z) := fun h =>
    h2 (by exact_mod_cast (padicValInt_dvd_iff (p := 2) (k + 1) z).2 (Or.inr h))
  rcases e1 with e1 | e1
  · exact absurd e1 hz
  · omega

theorem stepZ {a b n : ℤ} (hne : a * n + b ≠ 0) :
    2 ^ vval a b n * syr a b n = a * n + b ∧ Odd (syr a b n) := by
  have hd : (2 : ℤ) ^ vval a b n ∣ a * n + b := by
    have := padicValInt_dvd (p := 2) (a * n + b)
    simpa [vval] using this
  have h1 : 2 ^ vval a b n * syr a b n = a * n + b := by
    rw [syr]; exact Int.mul_ediv_cancel' hd
  refine ⟨h1, ?_⟩
  rcases Int.even_or_odd (syr a b n) with ⟨t, ht⟩ | h
  · exfalso
    have hdv : (2 : ℤ) ^ (vval a b n + 1) ∣ a * n + b := ⟨t, by rw [← h1, ht]; ring⟩
    rcases (padicValInt_dvd_iff (p := 2) _ _).1 (by exact_mod_cast hdv) with h | h
    · exact hne h
    · simp [vval] at h
  · exact h

theorem stepZ_of {a b n m : ℤ} {k : ℕ} (h : 2 ^ k * m = a * n + b) (hm : Odd m) :
    vval a b n = k ∧ syr a b n = m := by
  have hm0 : m ≠ 0 := by rintro rfl; simp at hm
  have h2k : (2 : ℤ) ^ k ≠ 0 := pow_ne_zero _ two_ne_zero
  have hne : a * n + b ≠ 0 := by rw [← h]; exact mul_ne_zero h2k hm0
  have hv : vval a b n = k := by
    rw [vval, ← h]
    refine padicValInt_two_eq (mul_ne_zero h2k hm0) (dvd_mul_right _ _) ?_
    rintro ⟨t, ht⟩
    have : m = 2 * t := mul_left_cancel₀ h2k (by rw [ht]; ring)
    exact (Int.not_even_iff_odd.2 hm) ⟨t, by omega⟩
  refine ⟨hv, ?_⟩
  rw [syr, hv, ← h]
  exact Int.mul_ediv_cancel_left _ h2k

theorem realizes_cons {a b : ℤ} {k : ℕ} {t : List ℕ} {n : ℤ} :
    Realizes a b (k :: t) n ↔ vval a b n = k ∧ Realizes a b t (syr a b n) := by
  constructor
  · intro h
    refine ⟨h 0 (by simp), fun j hj => ?_⟩
    have := h (j + 1) (by simp; omega)
    simpa [Function.iterate_succ_apply] using this
  · rintro ⟨h0, ht⟩ j hj
    cases j with
    | zero => simpa using h0
    | succ j => simpa [Function.iterate_succ_apply] using ht j (by simp at hj; omega)

theorem chainZ_of_realizes {a b : ℤ} : ∀ (w : List ℕ) {n : ℤ}, (∀ x ∈ w, 1 ≤ x) →
    Realizes a b w n → Chain a b w n ((syr a b)^[w.length] n)
  | [], _, _, _ => rfl
  | k :: t, n, hpos, h => by
    obtain ⟨h0, ht⟩ := realizes_cons.1 h
    have hne : a * n + b ≠ 0 := by
      intro h0'
      have hk := hpos k (by simp)
      simp [vval, h0'] at h0
      omega
    obtain ⟨hs, ho⟩ := stepZ hne
    rw [h0] at hs
    exact ⟨syr a b n, hs, ho, by
      simpa [Function.iterate_succ_apply] using
        chainZ_of_realizes t (fun x hx => hpos x (by simp [hx])) ht⟩

theorem realizes_of_chainZ {a b : ℤ} : ∀ (w : List ℕ) {n n' : ℤ}, Chain a b w n n' →
    Realizes a b w n ∧ (syr a b)^[w.length] n = n'
  | [], _, _, h => ⟨fun _ hk => absurd hk (by simp), h.symm⟩
  | _ :: t, _, _, ⟨_, h1, h2, h3⟩ => by
    simp only [Int.cast_id] at h1
    obtain ⟨hv, hs⟩ := stepZ_of h1 h2
    obtain ⟨ih1, ih2⟩ := realizes_of_chainZ t h3
    refine ⟨realizes_cons.2 ⟨hv, hs ▸ ih1⟩, ?_⟩
    simp [Function.iterate_succ_apply, hs, ih2]

/-- The integer block, read in `ℤ_[2]`. -/
theorem cast_step {a b n : ℤ} (hne : a * n + b ≠ 0) :
    vval2 a b (n : ℤ_[2]) = vval a b n ∧ syr2 a b (n : ℤ_[2]) = (syr a b n : ℤ_[2]) := by
  obtain ⟨h1, h2⟩ := stepZ hne
  have h1' : (2 : ℤ_[2]) ^ vval a b n * (syr a b n : ℤ_[2]) = (a : ℤ_[2]) * n + b := by
    exact_mod_cast congrArg (Int.cast : ℤ → ℤ_[2]) h1
  exact step2_of h1' (h2.map (Int.castRingHom ℤ_[2]))

theorem realizes_of_realizes2_cast {a b : ℤ} : ∀ (u : List ℕ) {n : ℤ},
    Realizes2 a b u (n : ℤ_[2]) →
    Realizes a b u n ∧
      ∀ k ≤ u.length, (syr2 a b)^[k] (n : ℤ_[2]) = ((syr a b)^[k] n : ℤ_[2])
  | [], _, _ => ⟨fun _ hk => absurd hk (by simp), fun k hk => by
      simp at hk; subst hk; rfl⟩
  | k :: t, n, h => by
    obtain ⟨h0, ht⟩ := realizes2_cons.1 h
    have hne : a * n + b ≠ 0 := by
      intro h0'
      have : (a : ℤ_[2]) * n + b = 0 := by
        exact_mod_cast congrArg (Int.cast : ℤ → ℤ_[2]) h0'
      simp [vval2, val2, this] at h0
    obtain ⟨c1, c2⟩ := cast_step hne
    rw [c2] at ht
    obtain ⟨ih1, ih2⟩ := realizes_of_realizes2_cast t ht
    refine ⟨realizes_cons.2 ⟨by exact_mod_cast c1.symm.trans h0, ih1⟩, fun j hj => ?_⟩
    cases j with
    | zero => rfl
    | succ j =>
      simp only [Function.iterate_succ_apply, c2]
      exact ih2 j (by simp at hj; omega)

theorem realizes2_cast_of_realizes {a b : ℤ} :
    ∀ (u : List ℕ) {n : ℤ}, (∀ x ∈ u, 1 ≤ x) → Realizes a b u n →
      Realizes2 a b u (n : ℤ_[2])
  | [], _, _, _ => fun _ hk => absurd hk (by simp)
  | k :: t, n, hpos, h => by
    obtain ⟨h0, ht⟩ := realizes_cons.1 h
    have hne : a * n + b ≠ 0 := by
      intro h0'
      have hk := hpos k (by simp)
      simp [vval, h0'] at h0
      omega
    obtain ⟨c1, c2⟩ := cast_step hne
    refine realizes2_cons.2 ⟨by rw [c1, h0], ?_⟩
    rw [c2]
    exact realizes2_cast_of_realizes t (fun x hx => hpos x (by simp [hx])) ht

end Integer

/-! ### Lemma V -/

section LemmaV

/-- Every word of positive letters is realized by an odd integer: the
(V1) induction step solves `a n + b ≡ 2^k m (mod 2^{k+e(t)+1})` for a
realizer `m` of the tail by Bezout. -/
theorem exists_odd_chain {a b : ℤ} (ha : Odd a) (hb : Odd b) :
    ∀ (u : List ℕ), (∀ x ∈ u, 1 ≤ x) → ∃ n : ℤ, Odd n ∧ ∃ y, Chain a b u n y
  | [], _ => ⟨1, odd_one, 1, rfl⟩
  | k :: t, hpos => by
    have hk : 1 ≤ k := hpos k (by simp)
    obtain ⟨m, hm, y, hy⟩ := exists_odd_chain ha hb t (fun x hx => hpos x (by simp [hx]))
    obtain ⟨α, β, hαβ⟩ := isCoprime_two_pow (R := ℤ) ha 1 (k + t.sum + 1)
    simp only [pow_one, Int.cast_id] at hαβ
    have hstep : 2 ^ k * (m - 2 ^ (t.sum + 1) * (α * (2 ^ k * m - b))) =
        a * (β * (2 ^ k * m - b)) + b := by
      linear_combination (-(2 ^ k * m - b)) * hαβ
    have hm₁ : Odd (m - 2 ^ (t.sum + 1) * (α * (2 ^ k * m - b))) :=
      odd_add_two_dvd hm ⟨-(2 ^ t.sum * (α * (2 ^ k * m - b))), by ring⟩
    obtain ⟨y', hy'⟩ := chain_force t (m - 2 ^ (t.sum + 1) * (α * (2 ^ k * m - b))) hy
      ⟨-(α * (2 ^ k * m - b)), by ring⟩
    have hn : Odd (β * (2 ^ k * m - b)) := by
      rcases Int.even_or_odd (β * (2 ^ k * m - b)) with he | ho
      · exfalso
        have h1 : Even (a * (β * (2 ^ k * m - b))) := he.mul_left a
        have h2 : Odd (a * (β * (2 ^ k * m - b))) := by
          have hev : Even ((2 : ℤ) ^ k * (m - 2 ^ (t.sum + 1) * (α * (2 ^ k * m - b)))) :=
            ((Int.even_pow.2 ⟨even_two, by omega⟩).mul_right _)
          have := hev.sub_odd hb
          rwa [hstep, add_sub_cancel_right] at this
        exact (Int.not_even_iff_odd.2 h2) h1
      · exact ho
    exact ⟨β * (2 ^ k * m - b), hn, y', m - 2 ^ (t.sum + 1) * (α * (2 ^ k * m - b)),
      by simpa using hstep, hm₁, hy'⟩

/-- The residue `classRes a b u` is an odd realizer of `u` in
`[0, 2^{e(u)+1})`. -/
theorem classRes_spec {a b : ℤ} (ha : Odd a) (hb : Odd b) {u : List ℕ}
    (hpos : ∀ x ∈ u, 1 ≤ x) :
    0 ≤ classRes a b u ∧ classRes a b u < 2 ^ (u.sum + 1) ∧ Odd (classRes a b u) ∧
      Realizes a b u (classRes a b u) := by
  obtain ⟨n, hn, y, hy⟩ := exists_odd_chain ha hb u hpos
  have hM : (0 : ℤ) < 2 ^ (u.sum + 1) := by positivity
  have hr0 : (((n % 2 ^ (u.sum + 1)).toNat : ℕ) : ℤ) = n % 2 ^ (u.sum + 1) :=
    Int.toNat_of_nonneg (Int.emod_nonneg _ hM.ne')
  have hlt : n % 2 ^ (u.sum + 1) < 2 ^ (u.sum + 1) := Int.emod_lt_of_pos _ hM
  have hr0M : (n % 2 ^ (u.sum + 1)).toNat < 2 ^ (u.sum + 1) := by
    have : ((n % 2 ^ (u.sum + 1)).toNat : ℤ) < ((2 ^ (u.sum + 1) : ℕ) : ℤ) := by
      rw [hr0]; push_cast; exact hlt
    exact_mod_cast this
  have hdvd : (2 : ℤ) ^ (u.sum + 1) ∣ (((n % 2 ^ (u.sum + 1)).toNat : ℕ) : ℤ) - n := by
    rw [hr0]
    exact ⟨-(n / 2 ^ (u.sum + 1)), by
      have := Int.emod_add_mul_ediv n (2 ^ (u.sum + 1)); linear_combination this⟩
  obtain ⟨y', hy'⟩ := chain_force u (((n % 2 ^ (u.sum + 1)).toNat : ℕ) : ℤ) hy hdvd
  have hodd : Odd ((((n % 2 ^ (u.sum + 1)).toNat : ℕ) : ℤ)) :=
    odd_add_two_dvd hn (dvd_trans (dvd_pow_self 2 (Nat.succ_ne_zero _)) hdvd)
  have hreal := (realizes_of_chainZ u hy').1
  let p : ℕ → Bool := fun r : ℕ => decide ((r : ℤ) % 2 = 1 ∧
    ∀ k (hk : k < u.length), vval a b ((syr a b)^[k] (r : ℤ)) = u[k])
  have hcls : classRes a b u = ((((List.range (2 ^ (u.sum + 1))).find? p).getD 0 : ℕ) : ℤ) :=
    rfl
  have hp0 : p (n % 2 ^ (u.sum + 1)).toNat = true :=
    decide_eq_true ⟨Int.odd_iff.1 hodd, hreal⟩
  obtain ⟨r, hr⟩ := Option.isSome_iff_exists.1 (List.find?_isSome.2
    ⟨(n % 2 ^ (u.sum + 1)).toNat, List.mem_range.2 hr0M, hp0⟩)
  have hpr : (r : ℤ) % 2 = 1 ∧
      ∀ k (hk : k < u.length), vval a b ((syr a b)^[k] (r : ℤ)) = u[k] :=
    have h' : p r = true := List.find?_some hr
    of_decide_eq_true h'
  have hmem := List.mem_range.1 (List.mem_of_find?_eq_some hr)
  have hcr : classRes a b u = (r : ℤ) := by
    rw [hcls, hr, Option.getD_some]
  rw [hcr]
  refine ⟨by positivity, by exact_mod_cast hmem, Int.odd_iff.2 hpr.1, hpr.2⟩

theorem v1_iff {a b : ℤ} (ha : Odd a) (hb : Odd b) {u : List ℕ} (hpos : ∀ x ∈ u, 1 ≤ x)
    (n : ℤ) : (Odd n ∧ Realizes a b u n) ↔ n ≡ classRes a b u [ZMOD 2 ^ (u.sum + 1)] := by
  obtain ⟨_, _, hro, hrr⟩ := classRes_spec ha hb hpos
  have hrc := chainZ_of_realizes u hpos hrr
  rw [Int.modEq_iff_dvd]
  constructor
  · rintro ⟨hn, hreal⟩
    exact chain_congr ha hro hn hrc (chainZ_of_realizes u hpos hreal)
  · intro h
    have h' : (2 : ℤ) ^ (u.sum + 1) ∣ n - classRes a b u := by
      rw [← neg_sub]; exact h.neg_right
    obtain ⟨y', hy'⟩ := chain_force u n hrc h'
    exact ⟨odd_add_two_dvd hro (dvd_trans (dvd_pow_self 2 (Nat.succ_ne_zero _)) h'),
      (realizes_of_chainZ u hy').1⟩

theorem lemmaV1_proof : lemmaV1 := by
  intro a b ha hb u hpos
  obtain ⟨_, _, hro, hrr⟩ := classRes_spec ha hb hpos
  exact ⟨⟨_, hro, hrr⟩, v1_iff ha hb hpos⟩

theorem lemmaV2_proof : lemmaV2 := by
  intro a b _ _ w y x _ _ hy hx
  exact chain_transport (chain_of_realizes2 w hy) (chain_of_realizes2 w hx)

/-- The finite case of (V3): `y'` has valuation `A` and `x'` a larger
one (possibly infinite). -/
theorem v3_core {a b : ℤ} (ha : Odd a) {w : List ℕ} {y x y' x' : ℤ_[2]} {A : ℕ} {B : ℕ∞}
    (hy : Chain a b w y y') (hx : Chain a b w x x') (hA : vval2 a b y' = A)
    (hB : vval2 a b x' = B) (hlt : (A : ℕ∞) < B) :
    val2 (y - x) = ((w.sum + A : ℕ) : ℕ∞) := by
  obtain ⟨h1, h2⟩ := step2 hA
  have hxA : (2 : ℤ_[2]) ^ (A + 1) ∣ (a : ℤ_[2]) * x' + b := by
    rw [← le_val2_iff]
    rw [vval2] at hB
    rw [hB]
    push_cast
    exact Order.add_one_le_of_lt hlt
  obtain ⟨d1, d2⟩ := chain_exact two_ne_zero_Z2 not_two_dvd_one_Z2 ha hy hx h1 h2 hxA
  exact (val2_eq_iff _).2 ⟨d1, d2⟩

theorem lemmaV3_proof : lemmaV3 := by
  intro a b ha _ w y x _ _ hyR hxR A B hA hB hAB
  have hy := chain_of_realizes2 w hyR
  have hx := chain_of_realizes2 w hxR
  rcases lt_or_gt_of_ne hAB with h | h
  · obtain ⟨A', rfl⟩ := WithTop.ne_top_iff_exists.1 (ne_top_of_lt h)
    rw [v3_core ha hy hx hA hB h, min_eq_left h.le]
    push_cast; rfl
  · obtain ⟨B', rfl⟩ := WithTop.ne_top_iff_exists.1 (ne_top_of_lt h)
    rw [val2_sub_comm, v3_core ha hx hy hB hA h, min_eq_right h.le]
    push_cast; rfl

theorem lemmaV4_proof : lemmaV4 := by
  intro a b _ _ w y x _ _ hxR hv
  have hx := chain_of_realizes2 w hxR
  obtain ⟨y', hy'⟩ := chain_force w y hx ((le_val2_iff _).1 hv)
  exact (realizes2_of_chain w hy').1

end LemmaV

/-! ### The periodic point -/

section Periodic

theorem odd_cast_Z2 {n : ℤ} (h : Odd n) : Odd (n : ℤ_[2]) := h.map (Int.castRingHom ℤ_[2])

theorem int_ne_zero_of_odd {n : ℤ} (h : Odd n) : n ≠ 0 := by
  rintro rfl
  exact absurd (Int.odd_iff.1 h) (by norm_num)

theorem one_le_sum {V : List ℕ} (hV : V ≠ []) (hpos : ∀ v ∈ V, 1 ≤ v) : 1 ≤ V.sum := by
  obtain ⟨v, t, rfl⟩ := List.exists_cons_of_ne_nil hV
  have := hpos v (by simp)
  simp only [List.sum_cons]
  omega

theorem wordRho_odd {a b : ℤ} (ha : Odd a) (hb : Odd b) :
    ∀ {w : List ℕ}, w ≠ [] → (∀ v ∈ w, 1 ≤ v) → Odd (wordRho a b w)
  | [], h, _ => absurd rfl h
  | v :: t, _, hpos => by
    have hv := hpos v (by simp)
    simp only [wordRho]
    exact ((ha.pow).mul hb).add_even ((Int.even_pow.2 ⟨even_two, by omega⟩).mul_right _)

theorem perDen_odd {a : ℤ} (ha : Odd a) {V : List ℕ} (hσ : 1 ≤ V.sum) : Odd (perDen a V) :=
  (Int.even_pow.2 ⟨even_two, by omega⟩).sub_odd ha.pow

theorem perDen_isUnit {a : ℤ} (ha : Odd a) {V : List ℕ} (hσ : 1 ≤ V.sum) :
    IsUnit (perDen a V : ℤ_[2]) :=
  isUnit_iff_odd.2 (odd_cast_Z2 (perDen_odd ha hσ))

theorem xW_mul_den {a b : ℤ} (ha : Odd a) {V : List ℕ} (hσ : 1 ≤ V.sum) :
    xW a b V * (perDen a V : ℤ_[2]) = wordRho a b V := by
  rw [xW, mul_assoc, Ring.inverse_mul_cancel _ (perDen_isUnit ha hσ), mul_one]

theorem xW_odd {a b : ℤ} (ha : Odd a) (hb : Odd b) {V : List ℕ} (hV : V ≠ [])
    (hpos : ∀ v ∈ V, 1 ≤ v) : Odd (xW a b V) := by
  have h1 : Odd (Ring.inverse (perDen a V : ℤ_[2])) :=
    isUnit_iff_odd.1 (perDen_isUnit ha (one_le_sum hV hpos)).ringInverse
  exact (odd_cast_Z2 (wordRho_odd ha hb hV hpos)).mul h1

/-- `x_W` steps through `V` back to itself. -/
theorem chain_xW {a b : ℤ} (ha : Odd a) (hb : Odd b) {V : List ℕ} (hV : V ≠ [])
    (hpos : ∀ v ∈ V, 1 ≤ v) : Chain a b V (xW a b V) (xW a b V) := by
  have hσ := one_le_sum hV hpos
  obtain ⟨n, hn, y, hy⟩ := exists_odd_chain ha hb V hpos
  have hc : Chain a b V (n : ℤ_[2]) (y : ℤ_[2]) := by
    simpa using chain_map (Int.castRingHom ℤ_[2]) V hy
  have haff := chain_affine V hc
  have hx : (2 : ℤ_[2]) ^ V.sum * xW a b V =
      (a : ℤ_[2]) ^ V.length * xW a b V + wordRho a b V := by
    have := xW_mul_den (b := b) ha hσ
    simp only [perDen] at this
    push_cast at this
    linear_combination this
  have hxo := xW_odd ha hb hV hpos
  obtain ⟨t, ht⟩ := two_dvd_sub_of_odd (chain_odd V (odd_cast_Z2 hn) hc) hxo
  have hd : (2 : ℤ_[2]) ^ (V.sum + 1) ∣ (a : ℤ_[2]) ^ V.length * ((n : ℤ_[2]) - xW a b V) :=
    ⟨t, by linear_combination -haff + hx + (2 : ℤ_[2]) ^ V.sum * ht⟩
  have hd' := (isCoprime_two_pow ha V.length (V.sum + 1)).dvd_of_dvd_mul_left hd
  obtain ⟨y', hy'⟩ := chain_force V (xW a b V) hc (by rw [← neg_sub]; exact hd'.neg_right)
  have haff' := chain_affine V hy'
  have hyx : y' = xW a b V :=
    mul_left_cancel₀ (pow_ne_zero _ two_ne_zero_Z2) (haff'.trans hx.symm)
  rw [hyx] at hy'
  exact hy'

theorem wpow_succ (V : List ℕ) (m : ℕ) : wpow V (m + 1) = V ++ wpow V m := by
  simp [wpow, List.replicate_succ]

theorem chain_xW_wpow {a b : ℤ} (ha : Odd a) (hb : Odd b) {V : List ℕ} (hV : V ≠ [])
    (hpos : ∀ v ∈ V, 1 ≤ v) : ∀ m : ℕ, Chain a b (wpow V m) (xW a b V) (xW a b V)
  | 0 => rfl
  | m + 1 => by
    rw [wpow_succ]
    exact (chain_append _ _ _ _).2 ⟨_, chain_xW ha hb hV hpos, chain_xW_wpow ha hb hV hpos m⟩

theorem wordRho_eq_mul (a b : ℤ) : ∀ w : List ℕ, wordRho a b w = b * wordRho a 1 w
  | [] => by simp [wordRho]
  | v :: t => by
    simp only [wordRho]
    rw [wordRho_eq_mul a b t]
    ring

theorem wordRho_one_nonneg {a : ℤ} (ha : 0 < a) : ∀ w : List ℕ, 0 ≤ wordRho a 1 w
  | [] => by simp [wordRho]
  | v :: t => by
    simp only [wordRho]
    have := wordRho_one_nonneg ha t
    positivity

theorem wordRho_one_pos {a : ℤ} (ha : 0 < a) : ∀ {w : List ℕ}, w ≠ [] → 0 < wordRho a 1 w
  | [], h => absurd rfl h
  | v :: t, _ => by
    simp only [wordRho]
    have := wordRho_one_nonneg ha t
    positivity

theorem periodicPoint_proof : periodicPoint := by
  intro a b ha hb V hV hpos hexp
  have hσ := one_le_sum hV hpos
  have hxo := xW_odd ha hb hV hpos
  refine ⟨isUnit_iff_odd.2 hxo, hxo,
    fun m => (realizes2_of_chain _ (chain_xW_wpow ha hb hV hpos m)).1,
    (realizes2_of_chain _ (chain_xW ha hb hV hpos)).2, ?_, ?_⟩
  · have h := congrArg (fun z : ℤ_[2] => (z : ℚ_[2])) (xW_mul_den (b := b) ha hσ)
    simp only [PadicInt.coe_mul, PadicInt.coe_intCast] at h
    have hden0 : (perDen a V : ℚ_[2]) ≠ 0 :=
      Int.cast_ne_zero.2 (int_ne_zero_of_odd (perDen_odd ha hσ))
    rw [xWrat]
    push_cast
    rw [eq_div_iff hden0]
    exact h
  · intro hapos
    have hden : (perDen a V : ℚ) < 0 := by
      have : perDen a V < 0 := by simp only [perDen]; linarith
      exact_mod_cast this
    have hrho := wordRho_one_pos hapos hV
    rw [xWrat, wordRho_eq_mul a b V]
    push_cast
    rcases lt_or_gt_of_ne (int_ne_zero_of_odd hb) with hbn | hbp
    swap
    · refine ⟨fun _ => hbp, fun _ => div_neg_of_pos_of_neg ?_ hden⟩
      have : (0 : ℚ) < b := by exact_mod_cast hbp
      have : (0 : ℚ) < wordRho a 1 V := by exact_mod_cast hrho
      positivity
    · have hb' : (b : ℚ) < 0 := by exact_mod_cast hbn
      have hr' : (0 : ℚ) < wordRho a 1 V := by exact_mod_cast hrho
      refine ⟨fun h => absurd h (not_lt.2 (div_nonneg_of_nonpos ?_ hden.le)),
        fun h => absurd h (by omega)⟩
      exact (mul_neg_of_neg_of_pos hb' hr').le

end Periodic

/-! ### The stage-1 realizer -/

section Realizer

theorem wpow_length (V : List ℕ) : ∀ m : ℕ, (wpow V m).length = m * V.length
  | 0 => by simp [wpow]
  | m + 1 => by rw [wpow_succ, List.length_append, wpow_length V m]; ring

theorem wpow_sum (V : List ℕ) : ∀ m : ℕ, (wpow V m).sum = m * V.sum
  | 0 => by simp [wpow]
  | m + 1 => by rw [wpow_succ, List.sum_append, wpow_sum V m]; ring

theorem mem_wpow {V : List ℕ} : ∀ {m : ℕ} {x : ℕ}, x ∈ wpow V m → x ∈ V
  | 0, _, h => absurd h (by simp [wpow])
  | m + 1, x, h => by
    rw [wpow_succ, List.mem_append] at h
    rcases h with h | h
    · exact h
    · exact mem_wpow h

theorem mem_realizerWord {V : List ℕ} {c : ℕ} :
    ∀ {ms : List ℕ} {x : ℕ}, x ∈ realizerWord V c ms → x ∈ V ∨ x = c
  | [], _, h => absurd h (by simp [realizerWord])
  | [_], _, h => Or.inl (mem_wpow h)
  | _ :: _ :: _, _, h => by
    simp only [realizerWord, List.mem_append, List.mem_cons] at h
    rcases h with h | h | h
    · exact Or.inl (mem_wpow h)
    · exact Or.inr h
    · exact mem_realizerWord h

/-- `U` splits at its `i`-th V-run: a prefix of length `p_i`, the run
`V^{m_i}`, and, for an interior run, the connector next. -/
theorem realizerWord_split (V : List ℕ) (c : ℕ) :
    ∀ (ms : List ℕ) (i : ℕ) (hi : i < ms.length),
    ∃ pre rest, realizerWord V c ms = pre ++ (wpow V ms[i] ++ rest) ∧
      pre.length = entryBlock V.length ms i ∧
      (i + 1 < ms.length → ∃ rest', rest = c :: rest')
  | [], _, hi => absurd hi (by simp)
  | [m], 0, _ => ⟨[], [], by simp [realizerWord], by simp [entryBlock],
      fun h => absurd h (by simp)⟩
  | [_], _ + 1, hi => absurd hi (by simp)
  | m :: m' :: ms, 0, _ => ⟨[], c :: realizerWord V c (m' :: ms), by simp [realizerWord],
      by simp [entryBlock], fun _ => ⟨_, rfl⟩⟩
  | m :: m' :: ms, i + 1, hi => by
    obtain ⟨pre, rest, h1, h2, h3⟩ :=
      realizerWord_split V c (m' :: ms) i (by simp at hi ⊢; omega)
    refine ⟨wpow V m ++ c :: pre, rest, ?_, ?_, ?_⟩
    · simp [realizerWord, h1]
    · simp only [List.length_append, List.length_cons, wpow_length, h2, entryBlock,
        List.take_succ_cons, List.sum_cons]
      ring
    · intro h
      exact h3 (by simp at h ⊢; omega)

/-- A block of a 2-adic chain: after `pre`, the orbit point runs
through `w`. -/
theorem chain_block {a b : ℤ} {pre w rest : List ℕ} {z z' : ℤ_[2]}
    (h : Chain a b (pre ++ (w ++ rest)) z z') :
    Chain a b pre z ((syr2 a b)^[pre.length] z) ∧
      Chain a b w ((syr2 a b)^[pre.length] z) ((syr2 a b)^[pre.length + w.length] z) ∧
      Chain a b rest ((syr2 a b)^[pre.length + w.length] z) z' := by
  obtain ⟨Y, h1, h2⟩ := (chain_append _ _ _ _).1 h
  obtain ⟨Y', h3, h4⟩ := (chain_append _ _ _ _).1 h2
  have e1 := (realizes2_of_chain pre h1).2
  have e2 := (realizes2_of_chain w h3).2
  have e3 : (syr2 a b)^[pre.length + w.length] z = Y' := by
    rw [add_comm, Function.iterate_add_apply, e1, e2]
  rw [e1, e3]
  exact ⟨e1 ▸ h1, h3, h4⟩

/-- ENTRY: a point running through `V^m` sits at depth at least
`m sigma + 1` from `x_W`. -/
theorem entry_depth {a b : ℤ} (ha : Odd a) (hb : Odd b) {V : List ℕ} (hV : V ≠ [])
    (hpos : ∀ v ∈ V, 1 ≤ v) {Y Y' : ℤ_[2]} {m : ℕ} (hY : Odd Y)
    (h : Chain a b (wpow V m) Y Y') :
    ((m * V.sum + 1 : ℕ) : ℕ∞) ≤ val2 (Y - xW a b V) := by
  rw [le_val2_iff]
  have := chain_congr ha hY (xW_odd ha hb hV hpos) h (chain_xW_wpow ha hb hV hpos m)
  rwa [wpow_sum] at this

/-- Interior entries and exits: a point running through `V^m` and then
the connector `v_1 + 1` sits at depth exactly `m sigma + v_1`. -/
theorem connector_depth {a b : ℤ} (ha : Odd a) (hb : Odd b) {V : List ℕ} (hV : V ≠ [])
    (hpos : ∀ v ∈ V, 1 ≤ v) {Y Y' Y₁ : ℤ_[2]} {m : ℕ}
    (h : Chain a b (wpow V m) Y Y') (hstep : 2 ^ (V.headI + 1) * Y₁ = (a : ℤ_[2]) * Y' + b) :
    val2 (Y - xW a b V) = ((m * V.sum + V.headI : ℕ) : ℕ∞) := by
  have hx := chain_xW ha hb hV hpos
  have hxm := chain_xW_wpow ha hb hV hpos m
  obtain ⟨v, t, rfl⟩ := List.exists_cons_of_ne_nil hV
  obtain ⟨x₁, h1, h2, _⟩ := hx
  simp only [List.headI_cons] at hstep ⊢
  obtain ⟨d1, d2⟩ := chain_exact two_ne_zero_Z2 not_two_dvd_one_Z2 ha hxm h h1 h2
    ⟨Y₁, by rw [← hstep]⟩
  rw [val2_sub_comm, val2_eq_iff]
  rw [wpow_sum] at d1 d2
  exact ⟨d1, d2⟩

theorem lt_mCeil {σ : ℕ} (hσ : 1 ≤ σ) (d : ℕ) : d < mCeil σ d * σ + 1 := by
  have h1 : (d : ℚ) / σ ≤ mCeil σ d := Nat.le_ceil _
  have hσq : (0 : ℚ) < σ := by exact_mod_cast hσ
  have h2 : (d : ℚ) ≤ mCeil σ d * σ := by rwa [div_le_iff₀ hσq] at h1
  have h3 : d ≤ mCeil σ d * σ := by exact_mod_cast h2
  omega

theorem syr_pos {a b n : ℤ} (ha : 0 < a) (hab : 0 < a + b) (hn : 0 < n) : 0 < syr a b n := by
  have hz : 0 < a * n + b := by nlinarith
  obtain ⟨h1, _⟩ := stepZ hz.ne'
  have h2 : (0 : ℤ) < 2 ^ vval a b n := by positivity
  rw [← h1] at hz
  exact pos_of_mul_pos_right hz h2.le

theorem iterate_syr_pos {a b n : ℤ} (ha : 0 < a) (hab : 0 < a + b) (hn : 0 < n) :
    ∀ k : ℕ, 0 < (syr a b)^[k] n
  | 0 => hn
  | k + 1 => by
    rw [Function.iterate_succ_apply']
    exact syr_pos ha hab (iterate_syr_pos ha hab hn k)

theorem classRes_le {r n M : ℤ} (hr0 : 0 ≤ r) (hrM : r < M) (hn : 0 < n)
    (h : n ≡ r [ZMOD M]) : r ≤ n := by
  have hM : 0 < M := lt_of_le_of_lt hr0 hrM
  have h1 : n % M = r := by rw [h]; exact Int.emod_eq_of_lt hr0 hrM
  have h2 := Int.emod_add_mul_ediv n M
  have h3 : 0 ≤ M * (n / M) := mul_nonneg hM.le (Int.ediv_nonneg hn.le hM.le)
  linarith

theorem realizer_proof : realizer := by
  intro a b ha hb V hV hpos hexp d hd hdinc
  unfold stageWord runCounts depthAt
  have hσ := one_le_sum hV hpos
  have hv1 : 1 ≤ V.headI := by
    obtain ⟨v, t, rfl⟩ := List.exists_cons_of_ne_nil hV
    exact hpos v (by simp)
  have hUpos : ∀ x ∈ realizerWord V (V.headI + 1) (d.map (mCeil V.sum)), 1 ≤ x := by
    intro x hx
    rcases mem_realizerWord hx with h | h
    · exact hpos x h
    · omega
  obtain ⟨hr0, hrM, hro, hrr⟩ := classRes_spec (b := b) ha hb hUpos
  have hlen : (d.map (mCeil V.sum)).length = d.length := List.length_map _
  refine ⟨⟨⟨_, hro, hrr⟩, v1_iff ha hb hUpos⟩,
    ⟨lt_of_le_of_ne hr0 (fun h => by rw [← h] at hro; simp at hro), hrM,
      fun n hn hc => classRes_le hr0 hrM hn hc⟩, ?_, ?_, ?_⟩
  · -- ordering
    intro i hi
    have hi' : i < (d.map (mCeil V.sum)).length := by rw [hlen]; omega
    have hsum := List.sum_take_succ (d.map (mCeil V.sum)) i hi'
    simp only [entryBlock, exitBlock, List.getD_eq_getElem _ _ hi', hsum]
    constructor
    · omega
    · ring
  · -- genuine re-entries
    intro h x hx
    obtain ⟨d0, ds, rfl⟩ := List.exists_cons_of_ne_nil hd
    simp only [List.headI_cons] at h
    rcases List.mem_cons.1 hx with rfl | hx
    · exact h
    · exact lt_trans h ((List.pairwise_cons.1 hdinc).1 x hx)
  · intro n₀ hn₀ hcong
    obtain ⟨hno, hnr⟩ := (v1_iff ha hb hUpos n₀).2 hcong
    have hR2 := realizes2_cast_of_realizes _ hUpos hnr
    have hiter := (realizes_of_realizes2_cast _ hR2).2
    have hC := chain_of_realizes2 _ hR2
    have hn2 : Odd (n₀ : ℤ_[2]) := odd_cast_Z2 hno
    -- the block decomposition at run i
    have hblock : ∀ i (hi : i < d.length),
        ∃ (rest : List ℕ) (Z : ℤ_[2]), Chain a b (wpow V (mCeil V.sum d[i]))
            ((((syr a b)^[entryBlock V.length (d.map (mCeil V.sum)) i] n₀ : ℤ) : ℤ_[2]))
            ((((syr a b)^[exitBlock V.length (d.map (mCeil V.sum)) i] n₀ : ℤ) : ℤ_[2])) ∧
          Chain a b rest ((((syr a b)^[exitBlock V.length (d.map (mCeil V.sum)) i] n₀ : ℤ) :
            ℤ_[2])) Z ∧
          (i + 1 < d.length → ∃ rest', rest = (V.headI + 1) :: rest') ∧
          Odd ((((syr a b)^[entryBlock V.length (d.map (mCeil V.sum)) i] n₀ : ℤ) :
            ℤ_[2])) := by
      intro i hi
      have hi' : i < (d.map (mCeil V.sum)).length := by rw [hlen]; exact hi
      obtain ⟨pre, rest, h1, h2, h3⟩ := realizerWord_split V (V.headI + 1) _ i hi'
      have hmi : (d.map (mCeil V.sum))[i] = mCeil V.sum d[i] := List.getElem_map _
      have hUl : (realizerWord V (V.headI + 1) (d.map (mCeil V.sum))).length =
          pre.length + (wpow V (mCeil V.sum d[i])).length + rest.length := by
        rw [h1, hmi]; simp only [List.length_append]; ring
      obtain ⟨Z, hZ⟩ : ∃ Z, Chain a b (realizerWord V (V.headI + 1) (d.map (mCeil V.sum)))
          (n₀ : ℤ_[2]) Z := ⟨_, hC⟩
      rw [h1, hmi] at hZ
      obtain ⟨c0, c1, c2⟩ := chain_block hZ
      have c0o := chain_odd pre hn2 c0
      have hq : exitBlock V.length (d.map (mCeil V.sum)) i =
          pre.length + (wpow V (mCeil V.sum d[i])).length := by
        rw [exitBlock, List.getD_eq_getElem _ _ hi', h2, wpow_length, hmi]
      have e1 := hiter pre.length (by omega)
      have e2 := hiter (pre.length + (wpow V (mCeil V.sum d[i])).length) (by omega)
      rw [e1, e2] at c1
      rw [e2] at c2
      rw [e1] at c0o
      refine ⟨rest, Z, ?_, ?_, fun h => h3 (by rw [hlen]; exact h), ?_⟩
      · rw [← h2, hq]; exact c1
      · rw [hq]; exact c2
      · rw [← h2]; exact c0o
    refine ⟨fun i hi => ?_, fun i hi => ?_, fun i hi => ?_, fun hne => ?_, fun heq m => ?_,
      fun hapos hab k => iterate_syr_pos hapos hab hn₀ k⟩
    · obtain ⟨_, _, c1, -, -, hodd⟩ := hblock i hi
      exact ⟨lt_mCeil hσ _, entry_depth ha hb hV hpos hodd c1⟩
    · obtain ⟨_, _, c1, c2, h3, -⟩ := hblock i (by omega)
      obtain ⟨_, rfl⟩ := h3 hi
      obtain ⟨_, hs, -, -⟩ := c2
      exact connector_depth ha hb hV hpos c1 hs
    · obtain ⟨_, _, -, c2, h3, -⟩ := hblock i (by omega)
      obtain ⟨_, rfl⟩ := h3 hi
      obtain ⟨_, hs, -, -⟩ := c2
      have := connector_depth (m := 0) ha hb hV hpos rfl hs
      simpa using this
    · rw [Ne, val2_eq_top_iff, sub_eq_zero]
      exact hne
    · have hx := (periodicPoint_proof a b ha hb V hV hpos hexp).2.2.1 m
      rw [← heq] at hx
      exact (realizes_of_realizes2_cast _ hx).1

end Realizer

/-! ### The dual contract, infinite side -/

section Dual

open Filter Topology

theorem schedWord_prefix (V : List ℕ) (ms : ℕ → ℕ) (g : ℕ → List ℕ) {K K' : ℕ}
    (h : K ≤ K') : ∃ rest, schedWord V ms g K' = schedWord V ms g K ++ rest := by
  induction K', h using Nat.le_induction with
  | base => exact ⟨[], by simp⟩
  | succ K' _ ih =>
    obtain ⟨rest, hr⟩ := ih
    exact ⟨rest ++ (wpow V (ms K') ++ g K'), by rw [schedWord, hr, List.append_assoc]⟩

theorem mem_schedWord {V : List ℕ} {ms : ℕ → ℕ} {g : ℕ → List ℕ} :
    ∀ {K : ℕ} {x : ℕ}, x ∈ schedWord V ms g K → x ∈ V ∨ ∃ i, x ∈ g i
  | 0, _, h => absurd h (by simp [schedWord])
  | K + 1, x, h => by
    rw [schedWord, List.mem_append, List.mem_append] at h
    rcases h with h | h | h
    · exact mem_schedWord h
    · exact Or.inl (mem_wpow h)
    · exact Or.inr ⟨K, h⟩

theorem le_sum_schedWord {V : List ℕ} {ms : ℕ → ℕ} (g : ℕ → List ℕ)
    (hσ : 1 ≤ V.sum) (hms : ∀ i, 1 ≤ i → 1 ≤ ms i) :
    ∀ K : ℕ, K ≤ (schedWord V ms g K).sum + 1
  | 0 => by simp
  | K + 1 => by
    have ih := le_sum_schedWord g hσ hms K
    rw [schedWord, List.sum_append, List.sum_append, wpow_sum]
    rcases Nat.eq_zero_or_pos K with rfl | hK
    · omega
    · have := Nat.mul_le_mul (hms K hK) hσ
      omega

theorem norm_le_of_dvd {x : ℤ_[2]} {n : ℕ} (h : (2 : ℤ_[2]) ^ n ∣ x) :
    ‖x‖ ≤ (2 : ℝ) ^ (-(n : ℤ)) := by
  have := (PadicInt.norm_le_pow_iff_mem_span_pow (p := 2) x n).2
    (Ideal.mem_span_singleton.2 (by simpa using h))
  simpa using this

theorem dvd_of_norm_le {x : ℤ_[2]} {n : ℕ} (h : ‖x‖ ≤ (2 : ℝ) ^ (-(n : ℤ))) :
    (2 : ℤ_[2]) ^ n ∣ x := by
  have := Ideal.mem_span_singleton.1
    ((PadicInt.norm_le_pow_iff_mem_span_pow (p := 2) x n).1 (by simpa using h))
  simpa using this

theorem dualContract_proof : dualContract := by
  intro a b ha hb V hV hpos _hexp d hd g hg
  unfold depthAt
  have hσ := one_le_sum hV hpos
  have hms : ∀ i, 1 ≤ i → 1 ≤ mCeil V.sum (d i) := by
    intro i hi
    have hdi : 0 < d i := lt_of_le_of_lt (Nat.zero_le _) (hd (by omega : 0 < i))
    have hσq : (0 : ℚ) < V.sum := by exact_mod_cast hσ
    have : (0 : ℚ) < (d i : ℚ) / V.sum := div_pos (by exact_mod_cast hdi) hσq
    exact Nat.ceil_pos.2 this
  have hSpos : ∀ K, ∀ x ∈ schedWord V (fun i => mCeil V.sum (d i)) g K, 1 ≤ x := by
    intro K x hx
    rcases mem_schedWord hx with h | ⟨i, h⟩
    · exact hpos x h
    · exact hg i x h
  have hle := le_sum_schedWord (ms := fun i => mCeil V.sum (d i)) g hσ hms
  -- the integer class residues of the prefixes, read in ℤ_[2]
  have hr : ∀ K,
      Odd ((classRes a b (schedWord V (fun i => mCeil V.sum (d i)) g K) : ℤ) : ℤ_[2]) ∧
      Chain a b (schedWord V (fun i => mCeil V.sum (d i)) g K)
        ((classRes a b (schedWord V (fun i => mCeil V.sum (d i)) g K) : ℤ) : ℤ_[2])
        ((syr2 a b)^[(schedWord V (fun i => mCeil V.sum (d i)) g K).length]
          ((classRes a b (schedWord V (fun i => mCeil V.sum (d i)) g K) : ℤ) : ℤ_[2])) := by
    intro K
    obtain ⟨_, _, hro, hrr⟩ := classRes_spec (b := b) ha hb (hSpos K)
    exact ⟨odd_cast_Z2 hro, chain_of_realizes2 _ (realizes2_cast_of_realizes _ (hSpos K) hrr)⟩
  have hcong : ∀ K K', K ≤ K' →
      (2 : ℤ_[2]) ^ ((schedWord V (fun i => mCeil V.sum (d i)) g K).sum + 1) ∣
        ((classRes a b (schedWord V (fun i => mCeil V.sum (d i)) g K') : ℤ) : ℤ_[2]) -
          ((classRes a b (schedWord V (fun i => mCeil V.sum (d i)) g K) : ℤ) : ℤ_[2]) := by
    intro K K' h
    obtain ⟨rest, hrest⟩ := schedWord_prefix V (fun i => mCeil V.sum (d i)) g h
    have hc := (hr K').2
    have ho := (hr K').1
    generalize ((classRes a b (schedWord V (fun i => mCeil V.sum (d i)) g K') : ℤ) : ℤ_[2]) = R'
      at hc ho ⊢
    rw [hrest] at hc
    obtain ⟨y, hy, -⟩ := (chain_append _ _ _ _).1 hc
    exact chain_congr ha ho (hr K).1 hy (hr K).2
  have hdist : ∀ K, dist (((classRes a b (schedWord V (fun i => mCeil V.sum (d i)) g K) : ℤ) :
      ℤ_[2])) (((classRes a b (schedWord V (fun i => mCeil V.sum (d i)) g (K + 1)) : ℤ) :
      ℤ_[2])) ≤ 2 / 2 / 2 ^ K := by
    intro K
    rw [dist_comm, dist_eq_norm]
    have h1 := norm_le_of_dvd (hcong K (K + 1) (Nat.le_succ K))
    have h2 : (2 : ℝ) ^ (-(((schedWord V (fun i => mCeil V.sum (d i)) g K).sum + 1 : ℕ) : ℤ))
        ≤ 2 / 2 / 2 ^ K := by
      rw [show (2 : ℝ) / 2 / 2 ^ K = (2 : ℝ) ^ (-(K : ℤ)) by
        rw [zpow_neg, zpow_natCast]; ring]
      apply zpow_le_zpow_right₀ (by norm_num)
      have := hle K
      omega
    linarith
  obtain ⟨z, hz⟩ := cauchySeq_tendsto_of_complete (cauchySeq_of_le_geometric_two hdist)
  have hzK : ∀ K, (2 : ℤ_[2]) ^ ((schedWord V (fun i => mCeil V.sum (d i)) g K).sum + 1) ∣
      z - ((classRes a b (schedWord V (fun i => mCeil V.sum (d i)) g K) : ℤ) : ℤ_[2]) := by
    intro K
    apply dvd_of_norm_le
    have ht := (hz.sub_const
      (((classRes a b (schedWord V (fun i => mCeil V.sum (d i)) g K) : ℤ) : ℤ_[2]))).norm
    exact le_of_tendsto ht (Filter.eventually_atTop.2
      ⟨K, fun K' hK' => norm_le_of_dvd (hcong K K' hK')⟩)
  have hzodd : Odd z :=
    odd_add_two_dvd (hr 0).1 (dvd_trans (dvd_pow_self 2 (Nat.succ_ne_zero _)) (hzK 0))
  have hzR : ∀ K, Realizes2 a b (schedWord V (fun i => mCeil V.sum (d i)) g K) z := by
    intro K
    obtain ⟨y', hy'⟩ := chain_force _ z (hr K).2 (hzK K)
    exact (realizes2_of_chain _ hy').1
  refine ⟨z, ⟨hzodd, hzR⟩, ?_, ?_⟩
  · intro z' hz'o hz'R
    by_contra hne
    have hne' : z' - z ≠ 0 := sub_ne_zero.2 hne
    have h1 := chain_congr ha hz'o hzodd (chain_of_realizes2 _ (hz'R ((z' - z).valuation + 1)))
      (chain_of_realizes2 _ (hzR ((z' - z).valuation + 1)))
    have hdv : (2 : ℤ_[2]) ^ ((z' - z).valuation + 1) ∣ z' - z :=
      dvd_trans (pow_dvd_pow 2 (by have := hle ((z' - z).valuation + 1); omega)) h1
    have := (two_pow_dvd_iff_le hne' _).1 hdv
    omega
  · intro n hn
    rw [← hn] at hzR hzodd
    have hentry : ∀ i : ℕ, d i < mCeil V.sum (d i) * V.sum + 1 ∧
        ((mCeil V.sum (d i) * V.sum + 1 : ℕ) : ℕ∞) ≤
          val2 ((((syr a b)^[(schedWord V (fun i => mCeil V.sum (d i)) g i).length] n : ℤ) :
            ℤ_[2]) - xW a b V) := by
      intro i
      refine ⟨lt_mCeil hσ _, ?_⟩
      have hR := hzR (i + 1)
      have hit := (realizes_of_realizes2_cast _ hR).2
        (schedWord V (fun i => mCeil V.sum (d i)) g i).length (by simp [schedWord])
      have hc := chain_of_realizes2 _ hR
      rw [schedWord] at hc
      obtain ⟨c0, c1, -⟩ := chain_block hc
      rw [← hit]
      exact entry_depth ha hb hV hpos (chain_odd _ hzodd c0) c1
    refine ⟨hentry, fun D => ⟨(schedWord V (fun i => mCeil V.sum (d i)) g D).length, ?_⟩⟩
    have h1 := (hentry D).2
    have h2 : D ≤ d D := hd.id_le D
    have h3 := (hentry D).1
    exact le_trans (by exact_mod_cast (by omega : D ≤ mCeil V.sum (d D) * V.sum + 1)) h1

end Dual

theorem claim : statement :=
  ⟨lemmaV1_proof, lemmaV2_proof, lemmaV3_proof, lemmaV4_proof, periodicPoint_proof,
    realizer_proof, dualContract_proof⟩

end Collatz.L93
