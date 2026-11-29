/-
Collatz/G2Divergence/L4314_BalancedSplitImage/Proof.lean -- proof of
claim L4314.

Wiki claim: wiki/theory/g2_divergence/L4314_balanced_split_image (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Arithmetic of the shortcut: `2 T(w) = 3 w` for even `w` and
  `2 T(w) = w + 1` for odd `w`; the minor formula
  `minor3 = (w_j - w_i)(T_k - T_i) - (w_k - w_i)(T_j - T_i)`.
* The evaluation ideal: for `c` in `K`, `Delta` divides
  `(w_j - w_i) S(c)` (Cramer-type identity on the minors), hence
  `Delta | g S(c)`; conversely every minor is `g` times the value `S` of
  an explicit element of `K` supported on three indices, so the
  generator `s0` of the ideal `S(K)` satisfies `s0 g | Delta`; the two
  divisibilities give `S(K) = (Delta/g) Z`.
* The valuation: each minor has `2 * minor = (same-parity difference) *
  (odd number)`, so `2^(h-1)` divides `Delta`, and the minor of a
  minimizing pair with an opposite-parity index has valuation exactly
  `h - 1`; `g` is odd.
* The parity mass: reduction of `sum c = sum c w = 0` modulo `2^h`
  gives `(e - o) Y_E = 0`, hence `2^h | Y_E` and the `l1` bound.
* The four-value form is explicit arithmetic with `g_*`.
* The first failure: even steps scale a prefix form by `3/2`, odd steps
  halve it and add a deposit that cancels against zero branch mass; the
  content formula is the unimodular change of coordinates
  `(l, m; -u_B, u_A)` of `Z^2`.
-/
import Collatz.G2Divergence.L4314_BalancedSplitImage.Statement

namespace Collatz.L4314

/-! The shortcut -/

theorem shortcut_even {x : ℤ} (h : Even x) : 2 * shortcut x = 3 * x := by
  obtain ⟨k, rfl⟩ := h
  have : shortcut (k + k) = 3 * k := by
    simp only [shortcut]
    simp only [show Even (k + k) from ⟨k, rfl⟩, ↓reduceIte]
    omega
  omega

theorem shortcut_odd {x : ℤ} (h : Odd x) : 2 * shortcut x = x + 1 := by
  have h' : ¬ Even x := Int.not_even_iff_odd.mpr h
  simp only [shortcut]
  simp only [h', ↓reduceIte]
  obtain ⟨k, rfl⟩ := h
  omega

theorem formValue_prefixForm (z₀ : ℤ) (t : ℕ) :
    formValue z₀ (prefixForm z₀ t) = orbit z₀ t := by
  induction t with
  | zero => simp [formValue, prefixForm, orbit]
  | succ t ih =>
    unfold formValue at ih ⊢
    by_cases h : Even (orbit z₀ t)
    · have h2 : (2 : ℚ) * (shortcut (orbit z₀ t) : ℚ) = 3 * (orbit z₀ t : ℚ) := by
        exact_mod_cast shortcut_even h
      have hp : prefixForm z₀ (t + 1) =
          (3 / 2 * (prefixForm z₀ t).1, 3 / 2 * (prefixForm z₀ t).2) := by
        simp [prefixForm, h]
      rw [hp]
      show 3 / 2 * (prefixForm z₀ t).1 * z₀ + 3 / 2 * (prefixForm z₀ t).2 = _
      have : ((orbit z₀ (t + 1) : ℤ) : ℚ) = shortcut (orbit z₀ t) := rfl
      rw [this]
      linear_combination (3 / 2) * ih - (1 / 2) * h2
    · have ho : Odd (orbit z₀ t) := Int.not_even_iff_odd.mp h
      have h2 : (2 : ℚ) * (shortcut (orbit z₀ t) : ℚ) = (orbit z₀ t : ℚ) + 1 := by
        exact_mod_cast shortcut_odd ho
      have hp : prefixForm z₀ (t + 1) =
          ((prefixForm z₀ t).1 / 2, ((prefixForm z₀ t).2 + 1) / 2) := by
        simp [prefixForm, h]
      rw [hp]
      show (prefixForm z₀ t).1 / 2 * z₀ + ((prefixForm z₀ t).2 + 1) / 2 = _
      have : ((orbit z₀ (t + 1) : ℤ) : ℚ) = shortcut (orbit z₀ t) := rfl
      rw [this]
      linear_combination (1 / 2) * ih - (1 / 2) * h2

/-! Gcd helpers -/

theorem finset_gcd_nonneg {ι : Type} (s : Finset ι) (f : ι → ℤ) : 0 ≤ s.gcd f :=
  Int.nonneg_of_normalize_eq_self Finset.normalize_gcd

/-! Part (i): the evaluation ideal -/

section Ideal

variable {n : ℕ} (w : Fin n → ℤ)

theorem minor3_eq (i j k : Fin n) :
    minor3 w i j k = (w j - w i) * (shortcut (w k) - shortcut (w i)) -
      (w k - w i) * (shortcut (w j) - shortcut (w i)) := by
  simp only [minor3, Matrix.det_fin_three]
  simp
  ring

variable [NeZero n]

theorem diffGcd_dvd (i j : Fin n) : diffGcd w ∣ w i - w j := by
  have h1 : diffGcd w ∣ w i - w 0 :=
    Finset.gcd_dvd (f := fun i => w i - w 0) (Finset.mem_univ i)
  have h2 : diffGcd w ∣ w j - w 0 :=
    Finset.gcd_dvd (f := fun i => w i - w 0) (Finset.mem_univ j)
  have := dvd_sub h1 h2
  rwa [show w i - w 0 - (w j - w 0) = w i - w j by ring] at this

theorem diffGcd_dvd_minor3 (i j k : Fin n) : diffGcd w ∣ minor3 w i j k := by
  rw [minor3_eq]
  exact dvd_sub (dvd_mul_of_dvd_left (diffGcd_dvd w j i) _)
    (dvd_mul_of_dvd_left (diffGcd_dvd w k i) _)

theorem diffGcd_dvd_minorGcd : diffGcd w ∣ minorGcd w :=
  Finset.dvd_gcd_iff.mpr fun t _ => diffGcd_dvd_minor3 w t.1 t.2.1 t.2.2

omit [NeZero n] in
theorem minorGcd_dvd_minor3 (i j k : Fin n) : minorGcd w ∣ minor3 w i j k := by
  have h := Finset.gcd_dvd (s := (Finset.univ : Finset (Fin n × Fin n × Fin n)))
    (f := fun t : Fin n × Fin n × Fin n => minor3 w t.1 t.2.1 t.2.2)
    (Finset.mem_univ (i, j, k))
  exact h

omit [NeZero n] in
theorem sum_mul_minor3 {c : Fin n → ℤ} (hc : c ∈ kernelSet w) (i j : Fin n) :
    ∑ l, c l * minor3 w i j l = (w j - w i) * splitValue w c := by
  obtain ⟨h1, h2⟩ := hc
  have : ∑ l, c l * minor3 w i j l =
      ∑ l, ((w j - w i) * (c l * shortcut (w l)) - (w j - w i) * shortcut (w i) * c l -
        (c l * w l) * (shortcut (w j) - shortcut (w i)) +
        w i * (shortcut (w j) - shortcut (w i)) * c l) := by
    apply Finset.sum_congr rfl
    intro l _
    rw [minor3_eq]
    ring
  rw [this]
  simp only [Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum,
    ← Finset.sum_mul, h1, h2]
  unfold splitValue
  ring

omit [NeZero n] in
theorem minorGcd_dvd_mul_splitValue {c : Fin n → ℤ} (hc : c ∈ kernelSet w) (i j : Fin n) :
    minorGcd w ∣ (w j - w i) * splitValue w c := by
  rw [← sum_mul_minor3 w hc i j]
  exact Finset.dvd_sum fun l _ => dvd_mul_of_dvd_right (minorGcd_dvd_minor3 w i j l) _

theorem minorGcd_dvd_diffGcd_mul {c : Fin n → ℤ} (hc : c ∈ kernelSet w) :
    minorGcd w ∣ diffGcd w * splitValue w c := by
  have h : minorGcd w ∣ Finset.univ.gcd (fun i => splitValue w c * (w i - w 0)) :=
    Finset.dvd_gcd_iff.mpr fun i _ => by
      rw [mul_comm]; exact minorGcd_dvd_mul_splitValue w hc 0 i
  rw [Finset.gcd_mul_left] at h
  have h' : minorGcd w ∣ splitValue w c * diffGcd w :=
    ((normalize_associated (splitValue w c)).mul_right (diffGcd w)).dvd_iff_dvd_right.mp h
  rwa [mul_comm] at h'

omit [NeZero n] in
theorem contactVal_le {i j : Fin n} (hij : i ≠ j) (hpar : Even (w i) ↔ Even (w j)) :
    contactVal w ≤ padicValInt 2 (w i - w j) :=
  Nat.sInf_le ⟨i, j, hij, hpar, rfl⟩

omit [NeZero n] in
theorem pow_dvd_diff (i j : Fin n) (hpar : Even (w i) ↔ Even (w j)) :
    (2 : ℤ) ^ contactVal w ∣ w i - w j := by
  by_cases hij : i = j
  · rw [hij, sub_self]; exact dvd_zero _
  · have := (padicValInt_dvd_iff (p := 2) (contactVal w) (w i - w j)).mpr
      (Or.inr (contactVal_le w hij hpar))
    simpa using this

theorem parity_iff_of_even {a b : ℤ} (ha : Even a) (hb : Even b) : (Even a ↔ Even b) :=
  iff_of_true ha hb

theorem parity_iff_of_odd {a b : ℤ} (ha : Odd a) (hb : Odd b) : (Even a ↔ Even b) :=
  iff_of_false (Int.not_even_iff_odd.mpr ha) (Int.not_even_iff_odd.mpr hb)

omit [NeZero n] in
theorem two_minor_eq (i j k : Fin n) :
    2 * minor3 w i j k = (w j - w i) * (2 * shortcut (w k) - 2 * shortcut (w i)) -
      (w k - w i) * (2 * shortcut (w j) - 2 * shortcut (w i)) := by
  rw [minor3_eq]; ring

omit [NeZero n] in
theorem two_minor_dvd (i j k : Fin n) : (2 : ℤ) ^ contactVal w ∣ 2 * minor3 w i j k := by
  rw [two_minor_eq]
  rcases Int.even_or_odd (w i) with hi | hi <;> rcases Int.even_or_odd (w j) with hj | hj <;>
    rcases Int.even_or_odd (w k) with hk | hk
  · -- even, even, even
    rw [shortcut_even hi, shortcut_even hj, shortcut_even hk]
    convert dvd_zero ((2 : ℤ) ^ contactVal w) using 1; ring
  · -- even, even, odd
    rw [shortcut_even hi, shortcut_even hj, shortcut_odd hk]
    convert (pow_dvd_diff w j i (parity_iff_of_even hj hi)).mul_right (1 - 2 * w k) using 1
    ring
  · -- even, odd, even
    rw [shortcut_even hi, shortcut_odd hj, shortcut_even hk]
    convert (pow_dvd_diff w k i (parity_iff_of_even hk hi)).mul_right (2 * w j - 1) using 1
    ring
  · -- even, odd, odd
    rw [shortcut_even hi, shortcut_odd hj, shortcut_odd hk]
    convert (pow_dvd_diff w j k (parity_iff_of_odd hj hk)).mul_right (1 - 2 * w i) using 1
    ring
  · -- odd, even, even
    rw [shortcut_odd hi, shortcut_even hj, shortcut_even hk]
    convert (pow_dvd_diff w j k (parity_iff_of_even hj hk)).mul_right (2 * w i - 1) using 1
    ring
  · -- odd, even, odd
    rw [shortcut_odd hi, shortcut_even hj, shortcut_odd hk]
    convert (pow_dvd_diff w k i (parity_iff_of_odd hk hi)).mul_right (1 - 2 * w j) using 1
    ring
  · -- odd, odd, even
    rw [shortcut_odd hi, shortcut_odd hj, shortcut_even hk]
    convert (pow_dvd_diff w j i (parity_iff_of_odd hj hi)).mul_right (2 * w k - 1) using 1
    ring
  · -- odd, odd, odd
    rw [shortcut_odd hi, shortcut_odd hj, shortcut_odd hk]
    convert dvd_zero ((2 : ℤ) ^ contactVal w) using 1; ring

theorem isCoprime_two_pow_of_odd {x : ℤ} (hx : Odd x) (k : ℕ) : IsCoprime ((2 : ℤ) ^ k) x := by
  obtain ⟨m, rfl⟩ := hx
  have : IsCoprime (2 : ℤ) (2 * m + 1) := ⟨-m, 1, by ring⟩
  exact this.pow_left

omit [NeZero n] in
theorem exists_even_index (hE : 2 ≤ (Finset.univ.filter fun i => Even (w i)).card) :
    ∃ i, Even (w i) := by
  obtain ⟨i, hi⟩ := Finset.card_pos.mp
    (by omega : 0 < (Finset.univ.filter fun i => Even (w i)).card)
  exact ⟨i, (Finset.mem_filter.mp hi).2⟩

omit [NeZero n] in
theorem exists_odd_index (hO : 2 ≤ (Finset.univ.filter fun i => Odd (w i)).card) :
    ∃ i, Odd (w i) := by
  obtain ⟨i, hi⟩ := Finset.card_pos.mp
    (by omega : 0 < (Finset.univ.filter fun i => Odd (w i)).card)
  exact ⟨i, (Finset.mem_filter.mp hi).2⟩

omit [NeZero n] in
theorem exists_two_even (hE : 2 ≤ (Finset.univ.filter fun i => Even (w i)).card) :
    ∃ i j, i ≠ j ∧ Even (w i) ∧ Even (w j) := by
  obtain ⟨i, hi, j, hj, hij⟩ := Finset.one_lt_card.mp
    (by omega : 1 < (Finset.univ.filter fun i => Even (w i)).card)
  exact ⟨i, j, hij, (Finset.mem_filter.mp hi).2, (Finset.mem_filter.mp hj).2⟩

theorem diffGcd_ne_zero (hinj : Function.Injective w)
    (hE : 2 ≤ (Finset.univ.filter fun i => Even (w i)).card) : diffGcd w ≠ 0 := by
  intro h0
  obtain ⟨i, j, hij, -, -⟩ := exists_two_even w hE
  have hz : ∀ l, w l - w 0 = 0 := fun l => by
    have := Finset.gcd_dvd (f := fun i => w i - w 0) (Finset.mem_univ l)
    have h0' : Finset.univ.gcd (fun i => w i - w 0) = 0 := h0
    rw [h0'] at this
    exact zero_dvd_iff.mp this
  have hi0 : i = 0 := hinj (by linarith [hz i])
  have hj0 : j = 0 := hinj (by linarith [hz j])
  exact hij (hi0.trans hj0.symm)

theorem diffGcd_isCoprime_two (hE : 2 ≤ (Finset.univ.filter fun i => Even (w i)).card)
    (hO : 2 ≤ (Finset.univ.filter fun i => Odd (w i)).card) :
    IsCoprime ((2 : ℤ)) (diffGcd w) := by
  obtain ⟨i, hi⟩ := exists_even_index w hE
  obtain ⟨j, hj⟩ := exists_odd_index w hO
  have hd : diffGcd w ∣ w i - w j := diffGcd_dvd w i j
  have hodd : Odd (w i - w j) := hi.sub_odd hj
  obtain ⟨m, hm⟩ := hodd
  obtain ⟨c, hc⟩ := hd
  have : (diffGcd w) * c = 2 * m + 1 := by rw [← hc, hm]
  exact ⟨-m, c, by linarith⟩

omit [NeZero n] in
theorem contactVal_spec (hE : 2 ≤ (Finset.univ.filter fun i => Even (w i)).card) :
    ∃ p q, p ≠ q ∧ (Even (w p) ↔ Even (w q)) ∧ padicValInt 2 (w p - w q) = contactVal w := by
  obtain ⟨i, j, hij, hi, hj⟩ := exists_two_even w hE
  exact Nat.sInf_mem (s := {k | ∃ i j, i ≠ j ∧ (Even (w i) ↔ Even (w j)) ∧
    padicValInt 2 (w i - w j) = k}) ⟨_, i, j, hij, parity_iff_of_even hi hj, rfl⟩

omit [NeZero n] in
theorem one_le_contactVal (hinj : Function.Injective w)
    (hE : 2 ≤ (Finset.univ.filter fun i => Even (w i)).card) : 1 ≤ contactVal w := by
  obtain ⟨p, q, hpq, hpar, hv⟩ := contactVal_spec w hE
  have h2 : (2 : ℤ) ∣ w p - w q := by
    have : Even (w p - w q) := by
      rw [Int.even_sub]; exact hpar
    exact even_iff_two_dvd.mp this
  have hne : w p - w q ≠ 0 := sub_ne_zero.mpr (hinj.ne hpq)
  have := (padicValInt_dvd_iff (p := 2) 1 (w p - w q)).mp (by simpa using h2)
  omega

theorem two_pow_dvd_iff (k : ℕ) (a : ℤ) : (2 : ℤ) ^ k ∣ a ↔ a = 0 ∨ k ≤ padicValInt 2 a := by
  simpa using padicValInt_dvd_iff (p := 2) k a

omit [NeZero n] in
theorem exists_witness_minor (hinj : Function.Injective w)
    (hE : 2 ≤ (Finset.univ.filter fun i => Even (w i)).card)
    (hO : 2 ≤ (Finset.univ.filter fun i => Odd (w i)).card) :
    ∃ m, minorGcd w ∣ m ∧ ∃ D X : ℤ, 2 * m = D * X ∧ Odd X ∧ D ≠ 0 ∧
      padicValInt 2 D = contactVal w := by
  obtain ⟨p, q, hpq, hpar, hv⟩ := contactVal_spec w hE
  have hD0 : w p - w q ≠ 0 := sub_ne_zero.mpr (hinj.ne hpq)
  rcases Int.even_or_odd (w p) with hp | hp
  · have hq : Even (w q) := hpar.mp hp
    obtain ⟨r, hr⟩ := exists_odd_index w hO
    refine ⟨minor3 w q p r, minorGcd_dvd_minor3 w q p r, w p - w q, 1 - 2 * w r, ?_,
      ⟨-w r, by ring⟩, hD0, hv⟩
    rw [two_minor_eq, shortcut_even hq, shortcut_even hp, shortcut_odd hr]
    ring
  · have hq : Odd (w q) := by
      rcases Int.even_or_odd (w q) with hq | hq
      · exact absurd (hpar.mpr hq) (Int.not_even_iff_odd.mpr hp)
      · exact hq
    obtain ⟨r, hr⟩ := exists_even_index w hE
    refine ⟨minor3 w q p r, minorGcd_dvd_minor3 w q p r, w p - w q, 2 * w r - 1, ?_,
      ⟨w r - 1, by ring⟩, hD0, hv⟩
    rw [two_minor_eq, shortcut_odd hq, shortcut_odd hp, shortcut_even hr]
    ring

theorem padicVal_quot (hinj : Function.Injective w)
    (hE : 2 ≤ (Finset.univ.filter fun i => Even (w i)).card)
    (hO : 2 ≤ (Finset.univ.filter fun i => Odd (w i)).card) :
    (padicValInt 2 (minorGcd w / diffGcd w) : ℤ) = (contactVal w : ℤ) - 1 := by
  have hh1 := one_le_contactVal w hinj hE
  obtain ⟨m, hm, D, X, h2m, hX, hD0, hDv⟩ := exists_witness_minor w hinj hE hO
  have hΔ : diffGcd w * (minorGcd w / diffGcd w) = minorGcd w :=
    Int.mul_ediv_cancel' (diffGcd_dvd_minorGcd w)
  have hpow : (2 : ℤ) ^ contactVal w = 2 * 2 ^ (contactVal w - 1) := by
    rw [← pow_succ']; congr 1; omega
  have ha : (2 : ℤ) ^ (contactVal w - 1) ∣ minorGcd w := by
    refine Finset.dvd_gcd_iff.mpr fun t _ => ?_
    have := two_minor_dvd w t.1 t.2.1 t.2.2
    rw [hpow] at this
    exact (mul_dvd_mul_iff_left (two_ne_zero)).mp this
  have hQ1 : (2 : ℤ) ^ (contactVal w - 1) ∣ minorGcd w / diffGcd w := by
    refine ((diffGcd_isCoprime_two w hE hO).pow_left).dvd_of_dvd_mul_left ?_
    rw [hΔ]; exact ha
  have hQ2 : ¬ (2 : ℤ) ^ contactVal w ∣ minorGcd w / diffGcd w := by
    intro hd
    have h1 : (2 : ℤ) ^ contactVal w ∣ minorGcd w := by
      rw [← hΔ]; exact Dvd.dvd.mul_left hd _
    have h2 : (2 : ℤ) ^ contactVal w ∣ m := h1.trans hm
    have h3 : (2 : ℤ) ^ (contactVal w + 1) ∣ D * X := by
      rw [← h2m, pow_succ', ]
      exact mul_dvd_mul_left 2 h2
    have h4 : (2 : ℤ) ^ (contactVal w + 1) ∣ D :=
      (isCoprime_two_pow_of_odd hX _).dvd_of_dvd_mul_right h3
    rcases (two_pow_dvd_iff _ _).mp h4 with h | h
    · exact hD0 h
    · omega
  have hv1 : contactVal w - 1 ≤ padicValInt 2 (minorGcd w / diffGcd w) := by
    rcases (two_pow_dvd_iff _ _).mp hQ1 with h | h
    · exact absurd (by rw [h]; exact dvd_zero _) hQ2
    · exact h
  have hv2 : padicValInt 2 (minorGcd w / diffGcd w) < contactVal w := by
    by_contra hcon
    exact hQ2 ((two_pow_dvd_iff _ _).mpr (Or.inr (by omega)))
  omega

omit [NeZero n] in
theorem splitValue_add (c c' : Fin n → ℤ) :
    splitValue w (c + c') = splitValue w c + splitValue w c' := by
  simp only [splitValue, Pi.add_apply, add_mul, Finset.sum_add_distrib]

omit [NeZero n] in
theorem splitValue_smul (a : ℤ) (c : Fin n → ℤ) :
    splitValue w (a • c) = a * splitValue w c := by
  simp only [splitValue, Pi.smul_apply, smul_eq_mul, Finset.mul_sum]
  exact Finset.sum_congr rfl fun i _ => by ring

omit [NeZero n] in
theorem kernelSet_add {c c' : Fin n → ℤ} (hc : c ∈ kernelSet w) (hc' : c' ∈ kernelSet w) :
    c + c' ∈ kernelSet w := by
  obtain ⟨h1, h2⟩ := hc
  obtain ⟨h1', h2'⟩ := hc'
  refine ⟨?_, ?_⟩
  · simp only [Pi.add_apply, Finset.sum_add_distrib, h1, h1', add_zero]
  · simp only [Pi.add_apply, add_mul, Finset.sum_add_distrib, h2, h2', add_zero]

omit [NeZero n] in
theorem kernelSet_smul (a : ℤ) {c : Fin n → ℤ} (hc : c ∈ kernelSet w) :
    a • c ∈ kernelSet w := by
  obtain ⟨h1, h2⟩ := hc
  refine ⟨?_, ?_⟩
  · simp only [Pi.smul_apply, smul_eq_mul, ← Finset.mul_sum, h1, mul_zero]
  · simp only [Pi.smul_apply, smul_eq_mul, mul_assoc, ← Finset.mul_sum, h2, mul_zero]

omit [NeZero n] in
theorem zero_mem_kernelSet : (0 : Fin n → ℤ) ∈ kernelSet w := by
  simp [kernelSet]

/-- The image `S(K)` as an ideal of `ℤ`. -/
def splitIdeal : Ideal ℤ where
  carrier := splitValue w '' kernelSet w
  add_mem' := by
    rintro _ _ ⟨c, hc, rfl⟩ ⟨c', hc', rfl⟩
    exact ⟨c + c', kernelSet_add w hc hc', splitValue_add w c c'⟩
  zero_mem' := ⟨0, zero_mem_kernelSet w, by simp [splitValue]⟩
  smul_mem' := by
    rintro a _ ⟨c, hc, rfl⟩
    exact ⟨a • c, kernelSet_smul w a hc, by rw [splitValue_smul]; rfl⟩

/-- The explicit element of `K` supported on three indices, scaled down by `g`. -/
theorem exists_kernel_three (hg0 : diffGcd w ≠ 0) (i j k : Fin n) :
    ∃ c ∈ kernelSet w, diffGcd w * splitValue w c = minor3 w i j k := by
  obtain ⟨p1, hp1⟩ := diffGcd_dvd w k j
  obtain ⟨p2, hp2⟩ := diffGcd_dvd w i k
  obtain ⟨p3, hp3⟩ := diffGcd_dvd w j i
  refine ⟨Pi.single i p1 + Pi.single j p2 + Pi.single k p3, ⟨?_, ?_⟩, ?_⟩
  · have : diffGcd w * (p1 + p2 + p3) = 0 := by
      linear_combination -hp1 - hp2 - hp3
    have h0 : p1 + p2 + p3 = 0 := (mul_eq_zero.mp this).resolve_left hg0
    simpa [Pi.single_apply, Finset.sum_add_distrib] using h0
  · have : diffGcd w * (p1 * w i + p2 * w j + p3 * w k) = 0 := by
      linear_combination (-(w i)) * hp1 + (-(w j)) * hp2 + (-(w k)) * hp3
    have h0 : p1 * w i + p2 * w j + p3 * w k = 0 := (mul_eq_zero.mp this).resolve_left hg0
    simpa [Pi.single_apply, Finset.sum_add_distrib, add_mul] using h0
  · have : splitValue w (Pi.single i p1 + Pi.single j p2 + Pi.single k p3) =
        p1 * shortcut (w i) + p2 * shortcut (w j) + p3 * shortcut (w k) := by
      simp [splitValue, Pi.single_apply, Finset.sum_add_distrib, add_mul]
    rw [this, minor3_eq]
    linear_combination (-(shortcut (w i))) * hp1 + (-(shortcut (w j))) * hp2 +
      (-(shortcut (w k))) * hp3

theorem image_splitValue_eq (hinj : Function.Injective w)
    (hE : 2 ≤ (Finset.univ.filter fun i => Even (w i)).card) :
    splitValue w '' kernelSet w =
      (AddSubgroup.zmultiples (minorGcd w / diffGcd w) : Set ℤ) := by
  have hg0 := diffGcd_ne_zero w hinj hE
  have hΔ : diffGcd w * (minorGcd w / diffGcd w) = minorGcd w :=
    Int.mul_ediv_cancel' (diffGcd_dvd_minorGcd w)
  have hmem : ∀ x, x ∈ splitValue w '' kernelSet w ↔
      Submodule.IsPrincipal.generator (splitIdeal w) ∣ x := by
    intro x
    rw [← Ideal.mem_span_singleton, Ideal.span_singleton_generator]
    rfl
  set s0 := Submodule.IsPrincipal.generator (splitIdeal w) with hs0
  have h1 : minorGcd w / diffGcd w ∣ s0 := by
    obtain ⟨c, hc, hcs⟩ := (hmem s0).mpr dvd_rfl
    have := minorGcd_dvd_diffGcd_mul w hc
    rw [hcs, ← hΔ] at this
    exact (mul_dvd_mul_iff_left hg0).mp this
  have h2 : s0 ∣ minorGcd w / diffGcd w := by
    have : diffGcd w * s0 ∣ minorGcd w := by
      refine Finset.dvd_gcd_iff.mpr fun t _ => ?_
      obtain ⟨c, hc, hcs⟩ := exists_kernel_three w hg0 t.1 t.2.1 t.2.2
      rw [← hcs]
      exact mul_dvd_mul_left _ ((hmem _).mp ⟨c, hc, rfl⟩)
    rw [← hΔ] at this
    exact (mul_dvd_mul_iff_left hg0).mp this
  ext x
  rw [hmem, SetLike.mem_coe, Int.mem_zmultiples_iff]
  exact ⟨fun h => h1.trans h, fun h => h2.trans h⟩

/-- The odd-branch mass `Y_O = sum_(w_i odd) c_i`. -/
def oddMass (c : Fin n → ℤ) : ℤ :=
  ∑ i, if Even (w i) then 0 else c i

omit [NeZero n] in
theorem sum_eq_evenMass_add_oddMass (c : Fin n → ℤ) :
    ∑ i, c i = evenMass w c + oddMass w c := by
  unfold evenMass oddMass
  rw [← Finset.sum_add_distrib]
  exact Finset.sum_congr rfl fun i _ => by split_ifs <;> simp

omit [NeZero n] in
theorem evenMass_dvd (hE : 2 ≤ (Finset.univ.filter fun i => Even (w i)).card)
    (hO : 2 ≤ (Finset.univ.filter fun i => Odd (w i)).card) {c : Fin n → ℤ}
    (hc : c ∈ kernelSet w) : (2 : ℤ) ^ contactVal w ∣ evenMass w c := by
  obtain ⟨h1, h2⟩ := hc
  obtain ⟨e, he⟩ := exists_even_index w hE
  obtain ⟨o, ho⟩ := exists_odd_index w hO
  have hdiff : ∀ i, (2 : ℤ) ^ contactVal w ∣
      w i - (if Even (w i) then w e else w o) := by
    intro i
    by_cases hi : Even (w i)
    · simp only [hi, ↓reduceIte]; exact pow_dvd_diff w i e (parity_iff_of_even hi he)
    · simp only [hi, ↓reduceIte]
      exact pow_dvd_diff w i o
        (parity_iff_of_odd (Int.not_even_iff_odd.mp hi) ho)
  have hA : (2 : ℤ) ^ contactVal w ∣
      ∑ i, c i * (w i - (if Even (w i) then w e else w o)) :=
    Finset.dvd_sum fun i _ => dvd_mul_of_dvd_right (hdiff i) _
  have hsplit : ∑ i, c i * w i =
      ∑ i, c i * (w i - (if Even (w i) then w e else w o)) +
        (w e * evenMass w c + w o * oddMass w c) := by
    unfold evenMass oddMass
    rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib, ← Finset.sum_add_distrib]
    exact Finset.sum_congr rfl fun i _ => by split_ifs <;> ring
  have hO' : oddMass w c = -evenMass w c := by
    have := sum_eq_evenMass_add_oddMass w c
    linarith
  have hprod : (2 : ℤ) ^ contactVal w ∣ (w e - w o) * evenMass w c := by
    have h0 : (w e - w o) * evenMass w c = -∑ i, c i * (w i - (if Even (w i) then w e else w o)) := by
      rw [h2, hO'] at hsplit
      linarith
    rw [h0]
    exact (dvd_neg).mpr hA
  have hodd : Odd (w e - w o) := he.sub_odd ho
  exact (isCoprime_two_pow_of_odd hodd _).dvd_of_dvd_mul_left hprod

omit [NeZero n] in
theorem two_pow_succ_le_norm (hE : 2 ≤ (Finset.univ.filter fun i => Even (w i)).card)
    (hO : 2 ≤ (Finset.univ.filter fun i => Odd (w i)).card) {c : Fin n → ℤ}
    (hc : c ∈ kernelSet w) (hY : evenMass w c ≠ 0) :
    (2 : ℤ) ^ (contactVal w + 1) ≤ ∑ i, |c i| := by
  have hd := evenMass_dvd w hE hO hc
  have hle : (2 : ℤ) ^ contactVal w ≤ |evenMass w c| :=
    Int.le_of_dvd (abs_pos.mpr hY) ((dvd_abs _ _).mpr hd)
  have hO' : oddMass w c = -evenMass w c := by
    have := sum_eq_evenMass_add_oddMass w c
    have h1 := hc.1
    linarith
  have hnorm : |evenMass w c| + |oddMass w c| ≤ ∑ i, |c i| := by
    have e1 : |evenMass w c| ≤ ∑ i, |if Even (w i) then c i else 0| :=
      Finset.abs_sum_le_sum_abs _ _
    have e2 : |oddMass w c| ≤ ∑ i, |if Even (w i) then 0 else c i| :=
      Finset.abs_sum_le_sum_abs _ _
    refine (add_le_add e1 e2).trans ?_
    rw [← Finset.sum_add_distrib]
    exact Finset.sum_le_sum fun i _ => by split_ifs <;> simp
  rw [hO', abs_neg] at hnorm
  rw [pow_succ]
  linarith

end Ideal

theorem evaluationIdeal_holds : evaluationIdeal := by
  intro n _ w hinj hE hO
  exact ⟨⟨image_splitValue_eq w hinj hE, diffGcd_dvd_minorGcd w, padicVal_quot w hinj hE hO⟩,
    fun c hc => ⟨evenMass_dvd w hE hO hc, two_pow_succ_le_norm w hE hO hc⟩⟩

/-! Part (ii): the four-value form -/

theorem fourValueForm_holds : fourValueForm := by
  intro e₁ e₂ o₁ o₂ he₁ he₂ ho₁ ho₂ hne hno
  set g : ℤ := ((Int.gcd (e₁ - e₂) (o₁ - o₂) : ℕ) : ℤ) with hgdef
  have hgpos : 0 < Int.gcd (e₁ - e₂) (o₁ - o₂) := by
    rcases Nat.eq_zero_or_pos (Int.gcd (e₁ - e₂) (o₁ - o₂)) with h0 | h0
    · exact absurd (Int.gcd_eq_zero_iff.mp h0).1 (sub_ne_zero.mpr hne)
    · exact h0
  have hg0 : g ≠ 0 := by
    rw [hgdef]; exact_mod_cast hgpos.ne'
  have hcop : Int.gcd ((e₁ - e₂) / g) ((o₁ - o₂) / g) = 1 := Int.gcd_div_gcd_div_gcd hgpos
  obtain ⟨b, hb⟩ : g ∣ e₁ - e₂ := Int.gcd_dvd_left _ _
  obtain ⟨a, ha⟩ : g ∣ o₁ - o₂ := Int.gcd_dvd_right _ _
  have hb' : (e₁ - e₂) / g = b := by rw [hb]; exact Int.mul_ediv_cancel_left _ hg0
  have ha' : (o₁ - o₂) / g = a := by rw [ha]; exact Int.mul_ediv_cancel_left _ hg0
  have hκ : splitVector e₁ e₂ o₁ o₂ = ![a, -a, -b, b] := by
    show ![(o₁ - o₂) / g, -((o₁ - o₂) / g), -((e₁ - e₂) / g), (e₁ - e₂) / g] = _
    rw [ha', hb']
  rw [hb', ha'] at hcop
  have hq : (e₁ - e₂) * (o₁ - o₂) / g = g * a * b := by
    rw [hb, ha, show g * b * (g * a) = g * (g * a * b) by ring]
    exact Int.mul_ediv_cancel_left _ hg0
  have ha0 : a ≠ 0 := by
    rintro rfl
    exact sub_ne_zero.mpr hno (by simpa using ha)
  have hb0 : b ≠ 0 := by
    rintro rfl
    exact sub_ne_zero.mpr hne (by simpa using hb)
  have hs1 := shortcut_even he₁
  have hs2 := shortcut_even he₂
  have hs3 := shortcut_odd ho₁
  have hs4 := shortcut_odd ho₂
  have hS : splitValue ![e₁, e₂, o₁, o₂] (splitVector e₁ e₂ o₁ o₂) = g * a * b := by
    rw [hκ]
    simp only [splitValue, Fin.sum_univ_four]
    simp
    have : 2 * (a * shortcut e₁ + -a * shortcut e₂ + -b * shortcut o₁ + b * shortcut o₂) =
        2 * (g * a * b) := by
      linear_combination a * hs1 - a * hs2 - b * hs3 + b * hs4 + (3 * a - 0) * hb - b * ha
    linarith
  refine ⟨⟨?_, ?_, ?_, ?_⟩, ?_, ?_, ?_⟩
  · rw [hκ]
    have hd : Finset.univ.gcd (![a, -a, -b, b] : Fin 4 → ℤ) ∣ 1 := by
      have h1 : Finset.univ.gcd (![a, -a, -b, b] : Fin 4 → ℤ) ∣ a :=
        Finset.gcd_dvd (f := (![a, -a, -b, b] : Fin 4 → ℤ)) (Finset.mem_univ 0)
      have h2 : Finset.univ.gcd (![a, -a, -b, b] : Fin 4 → ℤ) ∣ b :=
        Finset.gcd_dvd (f := (![a, -a, -b, b] : Fin 4 → ℤ)) (Finset.mem_univ 3)
      have := Int.dvd_coe_gcd h2 h1
      rwa [hcop] at this
    exact Int.eq_one_of_dvd_one (finset_gcd_nonneg _ _) hd
  · rw [hκ]; simp
  · rw [hκ]; simp
  · rw [hκ]
    simp only [Fin.sum_univ_four]
    simp
    linear_combination a * hb - b * ha
  · rw [hS, hq]
  · rw [hq]
    exact mul_ne_zero (mul_ne_zero hg0 ha0) hb0
  · rw [hq, hb, ha, padicValInt.mul (mul_ne_zero hg0 ha0) hb0, padicValInt.mul hg0 ha0,
      padicValInt.mul hg0 hb0]
    by_cases h2a : ((2 : ℕ) : ℤ) ∣ a
    · have h2b : ¬ ((2 : ℕ) : ℤ) ∣ b := by
        intro h2b
        have := Int.dvd_coe_gcd h2b h2a
        rw [hcop] at this
        omega
      rw [padicValInt.eq_zero_of_not_dvd h2b]
      omega
    · rw [padicValInt.eq_zero_of_not_dvd h2a]
      omega

/-! Part (iii): the first-failure pair and its content -/

theorem gcd_transform (F₁ F₂ l m u₁ u₂ : ℤ) (h : l * u₁ + m * u₂ = 1) :
    Int.gcd F₁ F₂ = Int.gcd (l * F₁ + m * F₂) (-u₂ * F₁ + u₁ * F₂) := by
  apply Nat.dvd_antisymm
  · have h1 : (Int.gcd F₁ F₂ : ℤ) ∣ F₁ := Int.gcd_dvd_left F₁ F₂
    have h2 : (Int.gcd F₁ F₂ : ℤ) ∣ F₂ := Int.gcd_dvd_right F₁ F₂
    exact_mod_cast Int.dvd_coe_gcd
      (dvd_add (dvd_mul_of_dvd_right h1 _) (dvd_mul_of_dvd_right h2 _))
      (dvd_add (dvd_mul_of_dvd_right h1 _) (dvd_mul_of_dvd_right h2 _))
  · have h1 : (Int.gcd (l * F₁ + m * F₂) (-u₂ * F₁ + u₁ * F₂) : ℤ) ∣ l * F₁ + m * F₂ :=
      Int.gcd_dvd_left _ _
    have h2 : (Int.gcd (l * F₁ + m * F₂) (-u₂ * F₁ + u₁ * F₂) : ℤ) ∣
        -u₂ * F₁ + u₁ * F₂ := Int.gcd_dvd_right _ _
    have e1 : F₁ = u₁ * (l * F₁ + m * F₂) - m * (-u₂ * F₁ + u₁ * F₂) := by
      linear_combination (-F₁) * h
    have e2 : F₂ = u₂ * (l * F₁ + m * F₂) + l * (-u₂ * F₁ + u₁ * F₂) := by
      linear_combination (-F₂) * h
    refine Int.natCast_dvd_natCast.mp ?_
    refine Int.dvd_coe_gcd ?_ ?_
    · have h3 := dvd_sub (dvd_mul_of_dvd_right h1 u₁) (dvd_mul_of_dvd_right h2 m)
      rwa [← e1] at h3
    · have h3 := dvd_add (dvd_mul_of_dvd_right h1 u₂) (dvd_mul_of_dvd_right h2 l)
      rwa [← e2] at h3

theorem prefixForm_succ_even {z₀ : ℤ} {s : ℕ} (h : Even (orbit z₀ s)) :
    prefixForm z₀ (s + 1) = (3 / 2 * (prefixForm z₀ s).1, 3 / 2 * (prefixForm z₀ s).2) := by
  simp [prefixForm, h]

theorem prefixForm_succ_odd {z₀ : ℤ} {s : ℕ} (h : Odd (orbit z₀ s)) :
    prefixForm z₀ (s + 1) = ((prefixForm z₀ s).1 / 2, ((prefixForm z₀ s).2 + 1) / 2) := by
  have h' : ¬ Even (orbit z₀ s) := Int.not_even_iff_odd.mpr h
  simp [prefixForm, h']

theorem firstFailureContent_holds : firstFailureContent := by
  intro z₀ M t hE0 hE1 hO2 hO3 hne1 hne2 U V hU hV δE δO g F
  have hg0 : g ≠ 0 := by
    have : Int.gcd δE δO ≠ 0 := by
      intro h0
      exact sub_ne_zero.mpr hne1 (Int.gcd_eq_zero_iff.mp h0).1
    show ((Int.gcd δE δO : ℕ) : ℤ) ≠ 0
    exact_mod_cast this
  have hgE : g ∣ δE := Int.gcd_dvd_left _ _
  have hgO : g ∣ δO := Int.gcd_dvd_right _ _
  obtain ⟨b, hb⟩ := hgE
  obtain ⟨a, ha⟩ := hgO
  have hb' : δE / g = b := by rw [hb]; exact Int.mul_ediv_cancel_left _ hg0
  have ha' : δO / g = a := by rw [ha]; exact Int.mul_ediv_cancel_left _ hg0
  have hκ : splitVector (orbit z₀ (t 0)) (orbit z₀ (t 1)) (orbit z₀ (t 2))
      (orbit z₀ (t 3)) = ![a, -a, -b, b] := by
    show ![δO / g, -(δO / g), -(δE / g), δE / g] = _
    rw [ha', hb']
  have hF : F = (3 * a * U.1 - b * V.1, 3 * a * U.2 - b * V.2) := by
    show (3 * (δO / g) * U.1 - (δE / g) * V.1, 3 * (δO / g) * U.2 - (δE / g) * V.2) = _
    rw [ha', hb']
  have hFF : firstFailure z₀ M t ![a, -a, -b, b] = ((F.1 : ℚ), (F.2 : ℚ)) := by
    rw [hF]
    unfold firstFailure
    simp only [Fin.sum_univ_four]
    rw [prefixForm_succ_even hE0, prefixForm_succ_even hE1, prefixForm_succ_odd hO2,
      prefixForm_succ_odd hO3]
    apply Prod.ext
    · simp only [Prod.fst_add, Prod.smul_fst, smul_eq_mul]
      push_cast
      rw [pow_succ]
      linear_combination (-3 * (a : ℚ)) * hU.1 + (b : ℚ) * hV.1
    · simp only [Prod.snd_add, Prod.smul_snd, smul_eq_mul]
      push_cast
      rw [pow_succ]
      linear_combination (-3 * (a : ℚ)) * hU.2 + (b : ℚ) * hV.2
  have hq : δE * δO / g = g * a * b := by
    rw [hb, ha, show g * b * (g * a) = g * (g * a * b) by ring]
    exact Int.mul_ediv_cancel_left _ hg0
  have hP0 : (prefixForm z₀ (t 0)).1 * z₀ + (prefixForm z₀ (t 0)).2 =
      ((orbit z₀ (t 0) : ℤ) : ℚ) := formValue_prefixForm z₀ (t 0)
  have hP1 : (prefixForm z₀ (t 1)).1 * z₀ + (prefixForm z₀ (t 1)).2 =
      ((orbit z₀ (t 1) : ℤ) : ℚ) := formValue_prefixForm z₀ (t 1)
  have hP2 : (prefixForm z₀ (t 2)).1 * z₀ + (prefixForm z₀ (t 2)).2 =
      ((orbit z₀ (t 2) : ℤ) : ℚ) := formValue_prefixForm z₀ (t 2)
  have hP3 : (prefixForm z₀ (t 3)).1 * z₀ + (prefixForm z₀ (t 3)).2 =
      ((orbit z₀ (t 3) : ℤ) : ℚ) := formValue_prefixForm z₀ (t 3)
  have hbq : (δE : ℚ) = (g : ℚ) * b := by exact_mod_cast hb
  have haq : (δO : ℚ) = (g : ℚ) * a := by exact_mod_cast ha
  have hδE : (δE : ℚ) = (orbit z₀ (t 0) : ℚ) - (orbit z₀ (t 1) : ℚ) := by
    show (((orbit z₀ (t 0) - orbit z₀ (t 1) : ℤ)) : ℚ) = _
    push_cast; rfl
  have hδO : (δO : ℚ) = (orbit z₀ (t 2) : ℚ) - (orbit z₀ (t 3) : ℚ) := by
    show (((orbit z₀ (t 2) - orbit z₀ (t 3) : ℤ)) : ℚ) = _
    push_cast; rfl
  have hUv : (U.1 : ℚ) * z₀ + U.2 = 2 ^ M * ((g : ℚ) * b) := by
    rw [hU.1, hU.2, ← hbq, hδE, ← hP0, ← hP1]; ring
  have hVv : (V.1 : ℚ) * z₀ + V.2 = 2 ^ M * ((g : ℚ) * a) := by
    rw [hV.1, hV.2, ← haq, hδO, ← hP2, ← hP3]; ring
  refine ⟨⟨hκ ▸ hFF, ?_⟩, ?_⟩
  · rw [hκ, hFF, hF, hq]
    unfold formValue
    simp only []
    push_cast
    rw [pow_succ]
    linear_combination (3 * (a : ℚ)) * hUv - (b : ℚ) * hVv
  · intro gU gV u v hu hv hUu hVu l m hl
    have hU1 : U.1 = gU * u.1 := congrArg Prod.fst hUu
    have hU2 : U.2 = gU * u.2 := congrArg Prod.snd hUu
    have hV1 : V.1 = gV * v.1 := congrArg Prod.fst hVu
    have hV2 : V.2 = gV * v.2 := congrArg Prod.snd hVu
    rw [ha', hb', hF]
    simp only []
    rw [gcd_transform _ _ l m u.1 u.2 hl, hU1, hU2, hV1, hV2]
    congr 1
    · linear_combination (3 * a * gU) * hl
    · ring

theorem claim : statement :=
  ⟨evaluationIdeal_holds, fourValueForm_holds, firstFailureContent_holds⟩

end Collatz.L4314
