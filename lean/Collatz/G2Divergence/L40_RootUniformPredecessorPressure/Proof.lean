/-
Collatz/G2Divergence/L40_RootUniformPredecessorPressure/Proof.lean -- proof of
claim L40.

Wiki claim: wiki/theory/g2_divergence/b1/L40_root_uniform_predecessor_pressure
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Rays (Lemma B): halving walks a ray down, `C^k(2^k w) = w`
  (`iterate_two_pow_mul`), and reaching composes (`reaches_trans`).
* The mod-9 window (Lemmas A, B(i), D): for `3 ∤ w` and a class
  `c ∈ {1, 2}`, the exponent `childExp w c ∈ [1, 6]` puts the branch
  node `2^e w` in the residue `3c + 1 (mod 9)` (`childExp_spec`), so its
  odd preimage `child w c = (2^e w - 1)/3` is odd, lies in the fertile
  class `c (mod 3)`, satisfies `3u + 1 = 2^e w` and `3u < 64w`
  (`child_spec`), and reaches `w` (`child_reaches`). These are the two
  fertile odd children of the window, one in each nonzero class.
* Odd-parent uniqueness (Lemma C): `3u + 1 = 2^e v` with `v` odd
  determines `v` as the odd part of `3u + 1` (`oddParent_unique`), so a
  child determines its parent and its class (`child_inj`).
* The embedded binary subtree (Lemma E): the depth-`d` level
  `level r d` of designated children of a fertile odd `r` consists of
  fertile odd elements of `Pred(r)` with `3^d n ≤ 64^d r`
  (`level_spec`) and has `2^d` elements by fixed-depth injectivity
  (`level_card`).
* Certificates: `(64/3)^(9/40) ≤ 2` from `2^14 ≤ 3^9` (`cert_one`) and
  `22^(9/40) ≤ 4` from `22^9 ≤ 2^80` (`cert_two`), each through the
  40th power (`rpow_le_of_pow_le`).
* `claim` runs the theorem's three steps: the seed `r = child m 1` is
  fertile odd in `Pred(m)` with `3r < 64m`, so `r < 22m` (Step 1); for
  `x ≤ 22m` the root alone gives `P_m(x) ≥ 1` against `cert_two`
  (Step 2); for `x > 22m` the largest `d` with `r (64/3)^d ≤ x` puts
  the `2^d` level elements under `x` (`card_le_predCount`) while
  `x/m ≤ (64/3)^(d+2)`, and `cert_one` gives
  `(x/m)^(9/40) ≤ 2^(d+2) = 4 * 2^d` (Step 3).
-/
import Collatz.G2Divergence.L40_RootUniformPredecessorPressure.Statement

namespace Collatz.L40

/-! Rays (Lemma B) -/

/-- One halving step: `C(2y) = y`. -/
theorem collatzC_two_mul (y : ℕ) : collatzC (2 * y) = y := by
  simp [collatzC]

/-- Halving walks the ray down: `C^k(2^k w) = w`. -/
theorem iterate_two_pow_mul (k w : ℕ) : collatzC^[k] (2 ^ k * w) = w := by
  induction k with
  | zero => simp
  | succ k ih =>
    have h : 2 ^ (k + 1) * w = 2 * (2 ^ k * w) := by ring
    rw [Function.iterate_succ_apply, h, collatzC_two_mul, ih]

/-- Reaching composes: `C^a(n) = v` and `C^b(v) = r` give
`C^(b+a)(n) = r`. -/
theorem reaches_trans {n v r : ℕ} (h₁ : ∃ a : ℕ, collatzC^[a] n = v)
    (h₂ : ∃ b : ℕ, collatzC^[b] v = r) : ∃ k : ℕ, collatzC^[k] n = r := by
  obtain ⟨a, ha⟩ := h₁
  obtain ⟨b, hb⟩ := h₂
  exact ⟨b + a, by rw [Function.iterate_add_apply, ha, hb]⟩

/-! The mod-9 window (Lemmas A, B(i), D) -/

/-- The exponent `e ∈ [1, 6]` of the branch node `2^e w` on the ray of
`w` whose residue mod 9 is `3c + 1`: the first `e` that hits it, with
`6` the last candidate. -/
def childExp (w c : ℕ) : ℕ :=
  if 2 * w % 9 = 3 * c + 1 then 1 else
  if 4 * w % 9 = 3 * c + 1 then 2 else
  if 8 * w % 9 = 3 * c + 1 then 3 else
  if 16 * w % 9 = 3 * c + 1 then 4 else
  if 32 * w % 9 = 3 * c + 1 then 5 else 6

/-- The window: for `3 ∤ w` and `c ∈ {1, 2}`, `2` generates the units
mod 9 and `w` is a unit, so some `e ∈ [1, 6]` puts `2^e w` in the class
`3c + 1 (mod 9)`. -/
theorem childExp_spec {w c : ℕ} (hw : w % 3 ≠ 0) (hc : c = 1 ∨ c = 2) :
    1 ≤ childExp w c ∧ childExp w c ≤ 6 ∧ 2 ^ childExp w c * w % 9 = 3 * c + 1 := by
  have hw9 : w % 9 = 1 ∨ w % 9 = 2 ∨ w % 9 = 4 ∨ w % 9 = 5 ∨ w % 9 = 7 ∨ w % 9 = 8 := by
    omega
  unfold childExp
  rcases hw9 with h | h | h | h | h | h <;> split_ifs <;> norm_num <;> omega

/-- The designated child of class `c`: the odd preimage
`(2^e w - 1)/3` of the branch node `2^e w`, `e = childExp w c`. -/
def child (w c : ℕ) : ℕ :=
  (2 ^ childExp w c * w - 1) / 3

/-- The designated child `u` of class `c` satisfies `3u + 1 = 2^e w`
exactly, lies in the class `c (mod 3)`, is odd, and has `3u < 64w`. -/
theorem child_spec {w c : ℕ} (hw : w % 3 ≠ 0) (hc : c = 1 ∨ c = 2) :
    3 * child w c + 1 = 2 ^ childExp w c * w ∧ child w c % 3 = c ∧
      child w c % 2 = 1 ∧ 3 * child w c < 64 * w := by
  obtain ⟨h1, h6, h9⟩ := childExp_spec hw hc
  have hev : 2 ^ childExp w c * w % 2 = 0 :=
    Nat.mod_eq_zero_of_dvd (dvd_mul_of_dvd_left (dvd_pow_self 2 (by omega)) w)
  have hle : 2 ^ childExp w c * w ≤ 64 * w :=
    Nat.mul_le_mul_right w
      (calc 2 ^ childExp w c ≤ 2 ^ 6 := Nat.pow_le_pow_right (by norm_num) h6
        _ = 64 := by norm_num)
  unfold child
  generalize 2 ^ childExp w c * w = N at *
  omega

/-- The designated child reaches its parent:
`C^(e+1)(u) = C^e(2^e w) = w`. -/
theorem child_reaches {w c : ℕ} (hw : w % 3 ≠ 0) (hc : c = 1 ∨ c = 2) :
    collatzC^[childExp w c + 1] (child w c) = w := by
  obtain ⟨h3, -, hodd, -⟩ := child_spec hw hc
  rw [Function.iterate_succ_apply, collatzC_of_odd hodd, h3, iterate_two_pow_mul]

/-! Odd-parent uniqueness (Lemma C) -/

/-- `3u + 1 = 2^e v = 2^e' v'` with `v`, `v'` odd forces `v = v'`: both
are the odd part of `3u + 1`. -/
theorem oddParent_unique {u v v' e e' : ℕ} (hv : v % 2 = 1) (hv' : v' % 2 = 1)
    (h : 3 * u + 1 = 2 ^ e * v) (h' : 3 * u + 1 = 2 ^ e' * v') : v = v' :=
  calc v = oddPart (2 ^ e * v) := (oddPart_two_pow_mul (Nat.odd_iff.mpr hv)).symm
    _ = oddPart (2 ^ e' * v') := by rw [← h, ← h']
    _ = v' := oddPart_two_pow_mul (Nat.odd_iff.mpr hv')

/-- A designated child determines its odd parent and its class. -/
theorem child_inj {w w' c c' : ℕ} (hw : w % 2 = 1) (hw3 : w % 3 ≠ 0)
    (hw' : w' % 2 = 1) (hw3' : w' % 3 ≠ 0) (hc : c = 1 ∨ c = 2)
    (hc' : c' = 1 ∨ c' = 2) (h : child w c = child w' c') : w = w' ∧ c = c' := by
  obtain ⟨h3, hm3, -, -⟩ := child_spec hw3 hc
  obtain ⟨h3', hm3', -, -⟩ := child_spec hw3' hc'
  rw [h] at h3 hm3
  exact ⟨oddParent_unique hw hw' h3 h3', hm3.symm.trans hm3'⟩

/-! The embedded binary subtree (Lemma E) -/

/-- The depth-`d` level of the embedded binary subtree below `r`: the
designated children of both classes of every depth-`(d-1)` element. -/
def level (r : ℕ) : ℕ → Finset ℕ
  | 0 => {r}
  | d + 1 => (level r d ×ˢ ({1, 2} : Finset ℕ)).image fun p => child p.1 p.2

/-- Every depth-`d` element below a fertile odd `r` is fertile odd,
reaches `r`, and has `3^d n ≤ 64^d r`. -/
theorem level_spec {r : ℕ} (hr : r % 2 = 1) (hr3 : r % 3 ≠ 0) (d : ℕ) :
    ∀ n ∈ level r d, n % 2 = 1 ∧ n % 3 ≠ 0 ∧ (∃ k : ℕ, collatzC^[k] n = r) ∧
      3 ^ d * n ≤ 64 ^ d * r := by
  induction d with
  | zero =>
    intro n hn
    rw [level, Finset.mem_singleton] at hn
    subst hn
    exact ⟨hr, hr3, ⟨0, rfl⟩, by simp⟩
  | succ d ih =>
    intro n hn
    rw [level, Finset.mem_image] at hn
    obtain ⟨⟨v, c⟩, hp, rfl⟩ := hn
    rw [Finset.mem_product] at hp
    obtain ⟨hv, hc⟩ := hp
    have hc' : c = 1 ∨ c = 2 := by simpa using hc
    obtain ⟨hvodd, hv3, hvr, hvle⟩ := ih v hv
    obtain ⟨-, hu3, hu2, hult⟩ := child_spec hv3 hc'
    dsimp only
    refine ⟨hu2, by omega, reaches_trans ⟨_, child_reaches hv3 hc'⟩ hvr, ?_⟩
    calc 3 ^ (d + 1) * child v c = 3 ^ d * (3 * child v c) := by ring
      _ ≤ 3 ^ d * (64 * v) := Nat.mul_le_mul_left _ hult.le
      _ = 64 * (3 ^ d * v) := by ring
      _ ≤ 64 * (64 ^ d * r) := Nat.mul_le_mul_left _ hvle
      _ = 64 ^ (d + 1) * r := by ring

/-- Fixed-depth injectivity: the depth-`d` level has `2^d` elements. -/
theorem level_card {r : ℕ} (hr : r % 2 = 1) (hr3 : r % 3 ≠ 0) (d : ℕ) :
    (level r d).card = 2 ^ d := by
  induction d with
  | zero => simp [level]
  | succ d ih =>
    rw [level, Finset.card_image_of_injOn, Finset.card_product, ih, pow_succ]
    · rfl
    intro p hp q hq h
    rw [Finset.mem_coe, Finset.mem_product] at hp hq
    obtain ⟨hp1, hp2, -, -⟩ := level_spec hr hr3 d p.1 hp.1
    obtain ⟨hq1, hq2, -, -⟩ := level_spec hr hr3 d q.1 hq.1
    have hpc : p.2 = 1 ∨ p.2 = 2 := by simpa using hp.2
    have hqc : q.2 = 1 ∨ q.2 = 2 := by simpa using hq.2
    obtain ⟨h1, h2⟩ := child_inj hp1 hp2 hq1 hq2 hpc hqc h
    exact Prod.ext h1 h2

/-! Counting -/

/-- The counted set `Pred(m) ∩ [1, x]` is finite. -/
theorem counted_finite (m : ℕ) (x : ℝ) :
    (Pred m ∩ {n : ℕ | 1 ≤ (n : ℝ) ∧ (n : ℝ) ≤ x}).Finite :=
  (Set.finite_Iic ⌊x⌋₊).subset fun _ hn => Nat.le_floor hn.2.2

/-- A finite set of elements of `Pred(m) ∩ [1, x]` bounds `P_m(x)`
below. -/
theorem card_le_predCount {m : ℕ} {x : ℝ} {S : Finset ℕ}
    (h : ∀ n ∈ S, n ∈ Pred m ∧ 1 ≤ (n : ℝ) ∧ (n : ℝ) ≤ x) :
    S.card ≤ predCount m x := by
  rw [← Set.ncard_coe_finset]
  exact Set.ncard_le_ncard (fun n hn => ⟨(h n hn).1, (h n hn).2⟩) (counted_finite m x)

/-! Certificates -/

/-- A `9/40` power is bounded through the 40th power:
`a^9 ≤ b^40` gives `a^(9/40) ≤ b`. -/
theorem rpow_le_of_pow_le {a b : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) (h : a ^ 9 ≤ b ^ 40) :
    a ^ ((9 : ℝ) / 40) ≤ b := by
  have hpow : (a ^ ((9 : ℝ) / 40)) ^ (40 : ℕ) = a ^ 9 := by
    rw [← Real.rpow_mul_natCast ha]
    norm_num
  exact le_of_pow_le_pow_left₀ (by norm_num) hb (hpow ▸ h)

/-- (Cert-1) `(64/3)^(9/40) ≤ 2`, i.e. `2^14 ≤ 3^9`. -/
theorem cert_one : (64 / 3 : ℝ) ^ ((9 : ℝ) / 40) ≤ 2 :=
  rpow_le_of_pow_le (by norm_num) (by norm_num) (by norm_num)

/-- (Cert-2) `22^(9/40) ≤ 4`, i.e. `22^9 ≤ 2^80`. -/
theorem cert_two : (22 : ℝ) ^ ((9 : ℝ) / 40) ≤ 4 :=
  rpow_le_of_pow_le (by norm_num) (by norm_num) (by norm_num)

/-! The theorem -/

/-- Root-uniform predecessor pressure. -/
theorem claim : statement := by
  intro m hm hm3 x hx
  have hm3' : m % 3 ≠ 0 := fun h => hm3 (Nat.dvd_of_mod_eq_zero h)
  have hmR : (0 : ℝ) < m := by exact_mod_cast hm
  have hexp : (0 : ℝ) ≤ 9 / 40 := by norm_num
  -- Step 1: a fertile seed `r < 22m`.
  obtain ⟨-, hr3, hr2, hrlt⟩ := child_spec hm3' (Or.inl rfl)
  set r := child m 1 with hr_def
  have hrm : ∃ k : ℕ, collatzC^[k] r = m := ⟨_, child_reaches hm3' (Or.inl rfl)⟩
  have hr3' : r % 3 ≠ 0 := by omega
  have hrltR : (3 : ℝ) * r < 64 * m := by exact_mod_cast hrlt
  rcases le_or_gt x (22 * m) with hsmall | hlarge
  · -- Step 2: the range `m ≤ x ≤ 22m` is trivial.
    have hP : ({m} : Finset ℕ).card ≤ predCount m x := by
      refine card_le_predCount fun n hn => ?_
      rw [Finset.mem_singleton] at hn
      subst hn
      exact ⟨⟨hm, 0, rfl⟩, by exact_mod_cast hm, hx⟩
    have hP' : (1 : ℝ) ≤ predCount m x := by
      rw [Finset.card_singleton] at hP
      exact_mod_cast hP
    have h22 : x / m ≤ 22 := by
      rw [div_le_iff₀ hmR]
      linarith
    have hy : 0 ≤ x / m := div_nonneg (by linarith) hmR.le
    have := Real.rpow_le_rpow hy h22 hexp
    linarith [cert_two]
  · -- Step 3: the range `x > 22m` via the tree.
    have hrx : (r : ℝ) ≤ x := by linarith
    have hex : ∃ d : ℕ, (3 : ℝ) ^ (d + 1) * x < 64 ^ (d + 1) * r := by
      obtain ⟨n, hn⟩ := pow_unbounded_of_one_lt x (by norm_num : (1 : ℝ) < 64 / 3)
      refine ⟨n, ?_⟩
      have hr1 : (1 : ℝ) ≤ r := by exact_mod_cast (show 1 ≤ r by omega)
      have h3 : (0 : ℝ) < 3 ^ (n + 1) := by positivity
      calc (3 : ℝ) ^ (n + 1) * x < 3 ^ (n + 1) * (64 / 3) ^ n := by gcongr
        _ = 3 * 64 ^ n := by rw [div_pow, pow_succ]; field_simp
        _ ≤ 64 ^ (n + 1) * 1 := by rw [pow_succ]; nlinarith [pow_pos (by norm_num : (0 : ℝ) < 64) n]
        _ ≤ 64 ^ (n + 1) * r := by gcongr
    classical
    obtain ⟨d, hd1, hd0⟩ : ∃ d : ℕ, (3 : ℝ) ^ (d + 1) * x < 64 ^ (d + 1) * r ∧
        (64 : ℝ) ^ d * r ≤ 3 ^ d * x := by
      refine ⟨Nat.find hex, Nat.find_spec hex, ?_⟩
      rcases h : Nat.find hex with _ | k
      · simpa using hrx
      · have hmin := not_lt.mp (Nat.find_min hex (show k < Nat.find hex by omega))
        linarith
    -- The `2^d` level elements lie in `Pred(m) ∩ [1, x]`.
    have hcount : 2 ^ d ≤ predCount m x := by
      rw [← level_card hr2 hr3' d]
      refine card_le_predCount fun n hn => ?_
      obtain ⟨hn2, -, hnr, hnle⟩ := level_spec hr2 hr3' d n hn
      have hn1 : 1 ≤ n := by omega
      refine ⟨⟨hn1, reaches_trans hnr hrm⟩, by exact_mod_cast hn1, ?_⟩
      have hnleR : (3 : ℝ) ^ d * n ≤ 64 ^ d * r := by exact_mod_cast hnle
      have h3 : (0 : ℝ) < 3 ^ d := by positivity
      exact le_of_mul_le_mul_left (hnleR.trans hd0) h3
    have hcountR : (2 : ℝ) ^ d ≤ predCount m x := by exact_mod_cast hcount
    -- `x/m ≤ (64/3)^(d+2)`: the depth truncation and the seed dilation.
    have key : (3 : ℝ) ^ (d + 2) * x ≤ 64 ^ (d + 2) * m := by
      have h64 : (0 : ℝ) < 64 ^ (d + 1) := by positivity
      calc (3 : ℝ) ^ (d + 2) * x = 3 * (3 ^ (d + 1) * x) := by ring
        _ ≤ 3 * (64 ^ (d + 1) * r) := by linarith
        _ = 64 ^ (d + 1) * (3 * r) := by ring
        _ ≤ 64 ^ (d + 1) * (64 * m) := by gcongr
        _ = 64 ^ (d + 2) * m := by ring
    have hy : x / m ≤ (64 / 3) ^ (d + 2) := by
      rw [div_pow, div_le_iff₀ hmR, div_mul_eq_mul_div, le_div_iff₀ (by positivity)]
      linarith
    have hy0 : 0 ≤ x / m := div_nonneg (by linarith) hmR.le
    have hq : (0 : ℝ) ≤ 64 / 3 := by norm_num
    have hpow : ((64 / 3 : ℝ) ^ (d + 2)) ^ ((9 : ℝ) / 40) =
        ((64 / 3 : ℝ) ^ ((9 : ℝ) / 40)) ^ (d + 2) := by
      rw [← Real.rpow_natCast, ← Real.rpow_natCast, ← Real.rpow_mul hq, ← Real.rpow_mul hq,
        mul_comm]
    have h1 := Real.rpow_le_rpow hy0 hy hexp
    have h2 : ((64 / 3 : ℝ) ^ ((9 : ℝ) / 40)) ^ (d + 2) ≤ 2 ^ (d + 2) :=
      pow_le_pow_left₀ (Real.rpow_nonneg hq _) cert_one _
    have h4 : (2 : ℝ) ^ (d + 2) = 4 * 2 ^ d := by ring
    rw [hpow] at h1
    linarith

end Collatz.L40
