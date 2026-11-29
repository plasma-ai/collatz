/-
Collatz/G0Cycles/L1143_DecoratedDenominatorFamily/Proof.lean -- proof of
claim L1143.

Wiki claim: wiki/theory/g0_cycles/L1143_decorated_denominator_family (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* Binary calculus: `rhoBin` is bilinear under concatenation
  (`rhoBin_append`), the orbit along a word is the affine map
  `(3^k x + rho)/2^n` (`runW_eq`), and the gap encoding preserves
  length, odd count and `rho` (`gapWord_*`).
* Block calculus: `W` is the concatenation of the `d` decorated blocks,
  each of odd count `b`, length `a + beta_(j+1) - beta_j` and the same
  `rho = c` (`decWord_eq`, `blk_*`); this gives the displayed formula (1)
  as the integer identity `two_mul_rhoBin` with the marker sums
  `markerSum_eq`.
* Arithmetic: `gcd(F_(2p), F_(2s)) = F_2`, hence `G` divides `rho(W)`,
  `q_W` divides `L`, the `G` bound, and nonintegrality `1 < q_W`
  (`F_(2p)/F_2 > X^2 > c`).
* Dynamics: the cycle value closes the orbit, the parity of `q_W` times
  the orbit follows the letters, the block entrances obey the weighted
  recurrence and are bounded by `2c/(X-Y)`, and all states by a constant
  depending only on the base.
* Primitivity: a binary power is a gap-word power (`gapWord` is
  injective), a gap period of `W` is a multiple of `b`, hence a period of
  the marker differences, hence of the markers, which has no such period.
-/
import Collatz.G0Cycles.L1143_DecoratedDenominatorFamily.Statement

namespace Collatz.L1143

/-! ## Binary calculus -/

theorem rhoBin_append (u v : List Bool) :
    rhoBin (u ++ v) = 3 ^ v.count true * rhoBin u + 2 ^ u.length * rhoBin v := by
  induction u with
  | nil => simp [rhoBin]
  | cons a t ih =>
    cases a <;> simp [rhoBin, ih, List.count_append, pow_add, pow_succ] <;> ring

theorem rhoBin_replicate_false (n : ℕ) : rhoBin (List.replicate n false) = 0 := by
  induction n with
  | zero => rfl
  | succ n ih => simp [List.replicate_succ, rhoBin, ih]

theorem rhoBin_lt (w : List Bool) : rhoBin w < 3 ^ w.count true * 2 ^ w.length := by
  induction w with
  | nil => simp [rhoBin]
  | cons a t ih =>
    have h1 : (1 : ℤ) ≤ 2 ^ t.length := one_le_pow₀ (by norm_num)
    have h2 : (1 : ℤ) ≤ 3 ^ t.count true := one_le_pow₀ (by norm_num)
    cases a
    · simp only [rhoBin, List.count_cons, List.length_cons]
      simp [pow_succ]
      nlinarith
    · simp only [rhoBin, List.count_cons, List.length_cons]
      simp [pow_succ]
      nlinarith

theorem rhoBin_nonneg (w : List Bool) : 0 ≤ rhoBin w := by
  induction w with
  | nil => simp [rhoBin]
  | cons a t ih => cases a <;> simp [rhoBin] <;> positivity

/-- One step of the shortcut map along a letter. -/
def step (a : Bool) (x : ℚ) : ℚ :=
  if a then (3 * x + 1) / 2 else x / 2

/-- The orbit of `x` through a whole word. -/
def runW : List Bool → ℚ → ℚ
  | [], x => x
  | a :: t, x => runW t (step a x)

theorem runW_append (u v : List Bool) (x : ℚ) : runW (u ++ v) x = runW v (runW u x) := by
  induction u generalizing x with
  | nil => rfl
  | cons a t ih => simp [runW, ih]

theorem runW_eq (u : List Bool) (x : ℚ) :
    runW u x = (3 ^ u.count true * x + rhoBin u) / 2 ^ u.length := by
  induction u generalizing x with
  | nil => simp [runW, rhoBin]
  | cons a t ih =>
    cases a
    · simp only [runW, step, ih, rhoBin, List.count_cons, List.length_cons]
      simp [pow_succ]
      field_simp
    · simp only [runW, step, ih, rhoBin, List.count_cons, List.length_cons]
      simp [pow_succ]
      field_simp
      ring

theorem ratOrbit_eq (W : List Bool) (x : ℚ) :
    ∀ i, i ≤ W.length → ratOrbit W x i = runW (W.take i) x := by
  intro i
  induction i with
  | zero => intro _; simp [ratOrbit, runW]
  | succ i ih =>
    intro hi
    have hlt : i < W.length := hi
    rw [List.take_add_one, List.getElem?_eq_getElem hlt, runW_append]
    simp only [ratOrbit, ih hlt.le, Option.toList_some, runW, List.getD_eq_getElem _ _ hlt, step]

/-! ## Gap encoding -/

theorem gapWord_append (u v : List ℕ) : gapWord (u ++ v) = gapWord u ++ gapWord v := by
  induction u with
  | nil => rfl
  | cons g t ih => simp [gapWord, ih]

theorem gapWord_flatMap {α : Type} (L : List α) (g : α → List ℕ) :
    gapWord (L.flatMap g) = L.flatMap fun a => gapWord (g a) := by
  induction L with
  | nil => rfl
  | cons a t ih => simp [List.flatMap_cons, gapWord_append, ih]

theorem count_gapWord (g : List ℕ) : (gapWord g).count true = g.length := by
  induction g with
  | nil => rfl
  | cons a t ih => simp [gapWord, List.count_append, ih, List.count_replicate]

theorem length_gapWord (g : List ℕ) (hg : ∀ x ∈ g, 0 < x) : (gapWord g).length = g.sum := by
  induction g with
  | nil => rfl
  | cons a t ih =>
    have ha := hg a (by simp)
    simp only [gapWord, List.length_append, List.length_cons, List.length_replicate, List.sum_cons]
    rw [ih (fun x hx => hg x (by simp [hx]))]
    omega


/-! ## Blocks -/

theorem marker_le (p s n : ℕ) : marker p s n ≤ 1 := by
  unfold marker; split_ifs <;> omega

theorem marker_zero (p s : ℕ) : marker p s 0 = 1 := by simp [marker]

theorem marker_two_mul (p s h : ℕ) : marker p s (2 * h) = if p ∣ h then 1 else 0 := by
  have h1 : (2 * h) % 2 = 0 := by omega
  have h2 : (2 * h) / 2 = h := by omega
  simp [marker, h1, h2]

theorem marker_two_mul_add_one (p s h : ℕ) :
    marker p s (2 * h + 1) = if s ∣ h then 1 else 0 := by
  have h1 : (2 * h + 1) % 2 = 1 := by omega
  have h2 : (2 * h + 1) / 2 = h := by omega
  simp [marker, h1, h2]

theorem marker_d (p s : ℕ) : marker p s (2 * p * s) = 1 := by
  have := marker_two_mul p s (p * s)
  rw [show 2 * p * s = 2 * (p * s) by ring, this]
  simp

/-- The decorated block `j`. -/
def blk (f : List ℕ) (l p s j : ℕ) : List Bool :=
  gapWord (f ++ [l + marker p s (j + 1) - marker p s j])

/-- The first `j` decorated blocks. -/
def prefW (f : List ℕ) (l p s j : ℕ) : List Bool :=
  (List.range j).flatMap (blk f l p s)

/-- The numerator `c` of the base word, `rho` of every decorated block. -/
def cc (f : List ℕ) : ℤ :=
  3 * rhoBin (gapWord f) + 2 ^ f.sum

theorem decWord_eq (f : List ℕ) (l p s : ℕ) : decWord f l p s = prefW f l p s (2 * p * s) := by
  unfold decWord decGaps prefW blk
  rw [gapWord_flatMap]

theorem prefW_zero (f : List ℕ) (l p s : ℕ) : prefW f l p s 0 = [] := by simp [prefW]

theorem prefW_succ (f : List ℕ) (l p s j : ℕ) :
    prefW f l p s (j + 1) = prefW f l p s j ++ blk f l p s j := by
  simp [prefW, List.range_succ, List.flatMap_append]

theorem baseSum_eq (f : List ℕ) (l : ℕ) : baseSum f l = f.sum + l := by simp [baseSum]

theorem baseLen_eq (f : List ℕ) (l : ℕ) : baseLen f l = f.length + 1 := by simp [baseLen]

theorem cc_pos (f : List ℕ) : 0 < cc f := by
  unfold cc
  have := rhoBin_nonneg (gapWord f)
  positivity

theorem rhoBin_true_replicate (n : ℕ) : rhoBin (true :: List.replicate n false) = 1 := by
  simp [rhoBin, rhoBin_replicate_false, List.count_replicate]

theorem rhoBin_gapWord_snoc (f : List ℕ) (hf : ∀ g ∈ f, 0 < g) (g : ℕ) :
    rhoBin (gapWord (f ++ [g])) = cc f := by
  rw [gapWord_append, rhoBin_append, length_gapWord f hf]
  simp [gapWord, rhoBin_true_replicate, cc, List.count_replicate]

theorem blk_length (f : List ℕ) (hf : ∀ g ∈ f, 0 < g) (l p s j : ℕ) (hl : 2 ≤ l) :
    (blk f l p s j).length + marker p s j = baseSum f l + marker p s (j + 1) := by
  have h1 := marker_le p s j
  have h2 := marker_le p s (j + 1)
  unfold blk
  rw [length_gapWord _ (by
    intro x hx
    simp only [List.mem_append, List.mem_singleton] at hx
    rcases hx with hx | hx
    · exact hf x hx
    · omega), baseSum_eq]
  simp
  omega

theorem blk_count (f : List ℕ) (l p s j : ℕ) : (blk f l p s j).count true = baseLen f l := by
  simp [blk, count_gapWord, baseLen_eq]

theorem blk_rho (f : List ℕ) (hf : ∀ g ∈ f, 0 < g) (l p s j : ℕ) :
    rhoBin (blk f l p s j) = cc f := rhoBin_gapWord_snoc f hf _

theorem prefW_length (f : List ℕ) (hf : ∀ g ∈ f, 0 < g) (l p s : ℕ) (hl : 2 ≤ l) (j : ℕ) :
    (prefW f l p s j).length + 1 = baseSum f l * j + marker p s j := by
  induction j with
  | zero => simp [prefW_zero, marker_zero]
  | succ j ih =>
    have := blk_length f hf l p s j hl
    rw [prefW_succ, List.length_append]
    nlinarith

theorem prefW_count (f : List ℕ) (l p s j : ℕ) :
    (prefW f l p s j).count true = baseLen f l * j := by
  induction j with
  | zero => simp [prefW_zero]
  | succ j ih => rw [prefW_succ, List.count_append, ih, blk_count]; ring

theorem two_mul_prefW_rho (f : List ℕ) (hf : ∀ g ∈ f, 0 < g) (l p s : ℕ) (hl : 2 ≤ l) (j : ℕ) :
    2 * rhoBin (prefW f l p s j) =
      cc f * ∑ i ∈ Finset.range j,
        ((2 : ℤ) ^ baseSum f l) ^ i * ((3 : ℤ) ^ baseLen f l) ^ (j - 1 - i) *
          (1 + (marker p s i : ℤ)) := by
  induction j with
  | zero => simp [prefW_zero, rhoBin]
  | succ j ih =>
    have hlen := prefW_length f hf l p s hl j
    have hm := marker_le p s j
    rw [prefW_succ, rhoBin_append, blk_count, blk_rho f hf, Finset.sum_range_succ]
    have e1 : (2 : ℤ) ^ (prefW f l p s j).length * 2 =
        ((2 : ℤ) ^ baseSum f l) ^ j * (1 + (marker p s j : ℤ)) := by
      have : (2 : ℤ) ^ ((prefW f l p s j).length + 1) = 2 ^ (baseSum f l * j + marker p s j) := by
        rw [hlen]
      rw [pow_succ, pow_add, pow_mul] at this
      rw [this]
      interval_cases h : marker p s j <;> simp
    have e2 : ∀ i ∈ Finset.range j,
        ((2 : ℤ) ^ baseSum f l) ^ i * ((3 : ℤ) ^ baseLen f l) ^ (j + 1 - 1 - i) *
            (1 + (marker p s i : ℤ)) =
          (3 : ℤ) ^ baseLen f l * (((2 : ℤ) ^ baseSum f l) ^ i *
            ((3 : ℤ) ^ baseLen f l) ^ (j - 1 - i) * (1 + (marker p s i : ℤ))) := by
      intro i hi
      have : j + 1 - 1 - i = (j - 1 - i) + 1 := by have := Finset.mem_range.mp hi; omega
      rw [this, pow_succ]; ring
    rw [Finset.sum_congr rfl e2, ← Finset.mul_sum]
    simp only [Nat.add_sub_cancel, Nat.sub_self, pow_zero, mul_one]
    linear_combination (3 ^ baseLen f l) * ih + cc f * e1


/-! ## The marker sums -/

theorem sum_range_two_mul (g : ℕ → ℤ) (n : ℕ) :
    ∑ i ∈ Finset.range (2 * n), g i = ∑ h ∈ Finset.range n, (g (2 * h) + g (2 * h + 1)) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [show 2 * (n + 1) = 2 * n + 1 + 1 by ring, Finset.sum_range_succ, Finset.sum_range_succ,
      Finset.sum_range_succ, ih]
    ring

theorem sum_range_mul_dvd (p s : ℕ) (hp : 0 < p) (u : ℕ → ℤ) :
    ∑ h ∈ Finset.range (p * s), (if p ∣ h then u h else 0) = ∑ m ∈ Finset.range s, u (p * m) := by
  induction s with
  | zero => simp
  | succ s ih =>
    rw [Finset.sum_range_succ, ← ih, mul_add, mul_one, Finset.sum_range_add]
    congr 1
    rw [Finset.sum_eq_single 0]
    · simp
    · intro x hx hx0
      have hx' := Finset.mem_range.mp hx
      have : ¬ p ∣ p * s + x := by
        intro h
        have h2 : p ∣ x := (Nat.dvd_add_right (dvd_mul_right p s)).mp h
        have := Nat.le_of_dvd (by omega) h2
        omega
      simp [this]
    · intro h; simp at h; omega

theorem markerSum_eq (X Y : ℤ) (p s : ℕ) (hp : 0 < p) (hs : 0 < s) :
    ∑ i ∈ Finset.range (2 * p * s),
        (marker p s i : ℤ) * (X ^ i * Y ^ (2 * p * s - 1 - i)) =
      Y ^ (2 * p - 1) * ∑ m ∈ Finset.range s, (X ^ (2 * p)) ^ m * (Y ^ (2 * p)) ^ (s - 1 - m) +
      X * Y ^ (2 * s - 2) *
        ∑ m ∈ Finset.range p, (X ^ (2 * s)) ^ m * (Y ^ (2 * s)) ^ (p - 1 - m) := by
  rw [show 2 * p * s = 2 * (p * s) by ring, sum_range_two_mul]
  simp only [marker_two_mul, marker_two_mul_add_one, Finset.sum_add_distrib]
  have e1 : ∀ h : ℕ, ((if p ∣ h then 1 else 0 : ℕ) : ℤ) * (X ^ (2 * h) * Y ^ (2 * (p * s) - 1 - 2 * h))
      = if p ∣ h then X ^ (2 * h) * Y ^ (2 * (p * s) - 1 - 2 * h) else 0 := by
    intro h; split_ifs <;> simp
  have e2 : ∀ h : ℕ, ((if s ∣ h then 1 else 0 : ℕ) : ℤ) *
      (X ^ (2 * h + 1) * Y ^ (2 * (p * s) - 1 - (2 * h + 1)))
      = if s ∣ h then X ^ (2 * h + 1) * Y ^ (2 * (p * s) - 1 - (2 * h + 1)) else 0 := by
    intro h; split_ifs <;> simp
  simp only [e1, e2]
  rw [sum_range_mul_dvd p s hp (fun h => X ^ (2 * h) * Y ^ (2 * (p * s) - 1 - 2 * h)),
    mul_comm p s, sum_range_mul_dvd s p hs (fun h => X ^ (2 * h + 1) *
      Y ^ (2 * (s * p) - 1 - (2 * h + 1))), mul_comm s p, Finset.mul_sum, Finset.mul_sum]
  congr 1
  · refine Finset.sum_congr rfl fun m hm => ?_
    have hm' := Finset.mem_range.mp hm
    obtain ⟨t, rfl⟩ := Nat.exists_eq_add_of_lt hm'
    have h2 : 2 * (p * (m + t + 1)) - 1 - 2 * (p * m) = (2 * p - 1) + 2 * p * t := by
      have h1 : 2 * (p * (m + t + 1)) = 2 * (p * m) + 2 * p + 2 * (p * t) := by ring
      have : 2 * p * t = 2 * (p * t) := by ring
      omega
    have h3 : m + t + 1 - 1 - m = t := by omega
    rw [h2, h3, pow_add, pow_mul, pow_mul, pow_mul]
    ring
  · refine Finset.sum_congr rfl fun m hm => ?_
    have hm' := Finset.mem_range.mp hm
    obtain ⟨t, rfl⟩ := Nat.exists_eq_add_of_lt hm'
    have h2 : 2 * ((m + t + 1) * s) - 1 - (2 * (s * m) + 1) = (2 * s - 2) + 2 * s * t := by
      have h1 : 2 * ((m + t + 1) * s) = 2 * (s * m) + 2 * s + 2 * (s * t) := by ring
      have : 2 * s * t = 2 * (s * t) := by ring
      omega
    have h3 : m + t + 1 - 1 - m = t := by omega
    rw [h2, h3, pow_succ, pow_add, pow_mul, pow_mul, pow_mul]
    ring


/-! ## Arithmetic of the differences `F_j = X^j - Y^j` -/

theorem coprime_sub_pow (X Y : ℕ) (hXY : Y < X) (hc : Nat.Coprime X Y) (n : ℕ) (hn : 0 < n) :
    Nat.Coprime (X ^ n - Y ^ n) Y := by
  apply Nat.coprime_of_dvd
  intro r hr hrA hrY
  have hle : Y ^ n ≤ X ^ n := Nat.pow_le_pow_left hXY.le n
  have h1 : r ∣ Y ^ n := dvd_pow hrY hn.ne'
  have h2 : r ∣ X ^ n := by
    have : X ^ n = (X ^ n - Y ^ n) + Y ^ n := by omega
    rw [this]; exact dvd_add hrA h1
  have h3 : r ∣ X := hr.dvd_of_dvd_pow h2
  have : r ∣ Nat.gcd X Y := Nat.dvd_gcd h3 hrY
  rw [hc] at this
  exact hr.one_lt.ne' (Nat.dvd_one.mp this)

theorem gcd_powDiff (X Y p s : ℕ) (hXY : Y < X) (hc : Nat.Coprime X Y)
    (hps : Nat.Coprime p s) (hp : 0 < p) :
    Nat.gcd (X ^ (2 * p) - Y ^ (2 * p)) (X ^ (2 * s) - Y ^ (2 * s)) = X ^ 2 - Y ^ 2 := by
  have hdA : X ^ 2 - Y ^ 2 ∣ X ^ (2 * p) - Y ^ (2 * p) := by
    have := Nat.sub_dvd_pow_sub_pow (X ^ 2) (Y ^ 2) p
    rwa [← pow_mul, ← pow_mul] at this
  have hdB : X ^ 2 - Y ^ 2 ∣ X ^ (2 * s) - Y ^ (2 * s) := by
    have := Nat.sub_dvd_pow_sub_pow (X ^ 2) (Y ^ 2) s
    rwa [← pow_mul, ← pow_mul] at this
  refine Nat.dvd_antisymm ?_ (Nat.dvd_gcd hdA hdB)
  set g := Nat.gcd (X ^ (2 * p) - Y ^ (2 * p)) (X ^ (2 * s) - Y ^ (2 * s)) with hg
  have hgA : g ∣ X ^ (2 * p) - Y ^ (2 * p) := Nat.gcd_dvd_left _ _
  have hgB : g ∣ X ^ (2 * s) - Y ^ (2 * s) := Nat.gcd_dvd_right _ _
  have hgY : Nat.Coprime Y g :=
    ((coprime_sub_pow X Y hXY hc (2 * p) (by omega)).coprime_dvd_left hgA).symm
  have hA0 : ((X : ZMod g)) ^ (2 * p) = (Y : ZMod g) ^ (2 * p) := by
    have := (ZMod.natCast_eq_zero_iff _ g).mpr hgA
    rw [Nat.cast_sub (Nat.pow_le_pow_left hXY.le _)] at this
    push_cast at this
    exact sub_eq_zero.mp this
  have hB0 : ((X : ZMod g)) ^ (2 * s) = (Y : ZMod g) ^ (2 * s) := by
    have := (ZMod.natCast_eq_zero_iff _ g).mpr hgB
    rw [Nat.cast_sub (Nat.pow_le_pow_left hXY.le _)] at this
    push_cast at this
    exact sub_eq_zero.mp this
  set u : (ZMod g)ˣ := ZMod.unitOfCoprime Y hgY with hu
  have hY : (Y : ZMod g) * ((u⁻¹ : (ZMod g)ˣ) : ZMod g) = 1 := by
    have : ((u : (ZMod g)ˣ) : ZMod g) = (Y : ZMod g) := ZMod.coe_unitOfCoprime Y hgY
    rw [← this]; exact Units.mul_inv u
  have ht : ∀ n : ℕ, (X : ZMod g) ^ n = (Y : ZMod g) ^ n →
      ((X : ZMod g) * ((u⁻¹ : (ZMod g)ˣ) : ZMod g)) ^ n = 1 := by
    intro n hn
    rw [mul_pow, hn, ← mul_pow, hY, one_pow]
  have h2 : ((X : ZMod g) * ((u⁻¹ : (ZMod g)ˣ) : ZMod g)) ^ 2 = 1 := by
    have hg2 : Nat.gcd (2 * p) (2 * s) = 2 := by
      rw [Nat.gcd_mul_left, hps, mul_one]
    have := (pow_gcd_eq_one (a := (X : ZMod g) * ((u⁻¹ : (ZMod g)ˣ) : ZMod g))
      (m := 2 * p) (n := 2 * s)).mpr ⟨ht _ hA0, ht _ hB0⟩
    rwa [hg2] at this
  have h3 : (X : ZMod g) ^ 2 = (Y : ZMod g) ^ 2 := by
    rw [mul_pow] at h2
    linear_combination (-(X : ZMod g) ^ 2 * (1 + Y * ((u⁻¹ : (ZMod g)ˣ) : ZMod g))) * hY +
      (Y : ZMod g) ^ 2 * h2
  apply (ZMod.natCast_eq_zero_iff _ g).mp
  rw [Nat.cast_sub (Nat.pow_le_pow_left hXY.le _)]
  push_cast
  exact sub_eq_zero.mpr h3

theorem powDiff_ratio (x y : ℤ) (hy : 0 < y) (hxy : y < x) (p : ℕ) (hp : 2 ≤ p) :
    x * (x - y) < x ^ p - y ^ p := by
  induction p, hp using Nat.le_induction with
  | base => nlinarith
  | succ p hp ih =>
    have h1 : y ^ p ≤ x ^ p := pow_le_pow_left₀ hy.le hxy.le p
    have h2 : 0 < y ^ p := pow_pos hy p
    rw [pow_succ, pow_succ]
    nlinarith


/-- `X^j - Y^j` in `ℕ`. -/
def dif (X Y j : ℕ) : ℕ := X ^ j - Y ^ j

/-- `∑_{i<n} X^i Y^(n-1-i)`, the quotient `(X^n - Y^n)/(X - Y)`. -/
def geomV (X Y : ℤ) (n : ℕ) : ℤ := ∑ i ∈ Finset.range n, X ^ i * Y ^ (n - 1 - i)

/-- `∑_{m<k} (X^e)^m (Y^e)^(k-1-m)`, the quotient `(X^(ek) - Y^(ek))/(X^e - Y^e)`. -/
def geomU (X Y : ℤ) (e k : ℕ) : ℤ := ∑ m ∈ Finset.range k, (X ^ e) ^ m * (Y ^ e) ^ (k - 1 - m)

theorem geomV_mul (X Y : ℤ) (n : ℕ) : geomV X Y n * (X - Y) = X ^ n - Y ^ n := geom_sum₂_mul X Y n

theorem geomU_mul (X Y : ℤ) (e k : ℕ) :
    geomU X Y e k * (X ^ e - Y ^ e) = X ^ (e * k) - Y ^ (e * k) := by
  rw [pow_mul, pow_mul]; exact geom_sum₂_mul (X ^ e) (Y ^ e) k

theorem dif_cast (X Y j : ℕ) (hXY : Y < X) : ((dif X Y j : ℕ) : ℤ) = (X : ℤ) ^ j - (Y : ℤ) ^ j := by
  unfold dif
  rw [Nat.cast_sub (Nat.pow_le_pow_left hXY.le j)]; push_cast; rfl

theorem dif_pos' (X Y j : ℕ) (hXY : Y < X) (hj : 0 < j) : 0 < dif X Y j := by
  unfold dif
  have := Nat.pow_lt_pow_left hXY hj.ne'
  omega

theorem dif_dvd (X Y m k : ℕ) : dif X Y m ∣ dif X Y (m * k) := by
  unfold dif
  have := Nat.sub_dvd_pow_sub_pow (X ^ m) (Y ^ m) k
  rwa [← pow_mul, ← pow_mul] at this


set_option maxHeartbeats 1600000 in
/-- The arithmetic core: from the displayed formula (1), in the integer form
`2 rho = c (V + Y^(2p-1) U_p + X Y^(2s-2) U_s)`. -/
theorem arith_main (X Y p s : ℕ) (hXY : Y < X) (hc : Nat.Coprime X Y) (hX : Even X)
    (hY : Odd Y) (hps : Nat.Coprime p s) (hp : 2 ≤ p) (hs : 2 ≤ s) (c ρ : ℤ) (hc0 : 0 < c)
    (hcX : c < (X : ℤ) ^ 2)
    (hρ : 2 * ρ = c * (geomV X Y (2 * p * s) + (Y : ℤ) ^ (2 * p - 1) * geomU X Y (2 * p) s +
      (X : ℤ) * (Y : ℤ) ^ (2 * s - 2) * geomU X Y (2 * s) p)) :
    Nat.lcm (dif X Y (2 * p)) (dif X Y (2 * s)) ∣ dif X Y (2 * p * s) ∧
    ((dif X Y (2 * p * s) / Nat.lcm (dif X Y (2 * p)) (dif X Y (2 * s)) : ℕ) : ℤ) ∣ ρ ∧
    ((dif X Y (2 * p * s) : ℕ) : ℚ) * ((X : ℚ) ^ (2 * p + 2 * s))⁻¹ <
      ((dif X Y (2 * p * s) / Nat.lcm (dif X Y (2 * p)) (dif X Y (2 * s)) : ℕ) : ℚ) ∧
    ((ρ : ℚ) / (dif X Y (2 * p * s) : ℚ)).den ∣ Nat.lcm (dif X Y (2 * p)) (dif X Y (2 * s)) ∧
    1 < ((ρ : ℚ) / (dif X Y (2 * p * s) : ℚ)).den := by
  have hYpos : 0 < Y := hY.pos
  have hp0 : 0 < p := by omega
  have hs0 : 0 < s := by omega
  set A := dif X Y (2 * p) with hA
  set B := dif X Y (2 * s) with hB
  set F := dif X Y (2 * p * s) with hF
  set L := Nat.lcm A B with hL
  have hApos : 0 < A := dif_pos' X Y _ hXY (by omega)
  have hBpos : 0 < B := dif_pos' X Y _ hXY (by omega)
  have hFpos : 0 < F := dif_pos' X Y _ hXY (by positivity)
  have hLpos : 0 < L := Nat.lcm_pos hApos hBpos
  have hAF : A ∣ F := dif_dvd X Y (2 * p) s
  have hBF : B ∣ F := by
    have := dif_dvd X Y (2 * s) p
    rwa [show 2 * s * p = 2 * p * s by ring] at this
  have hLF : L ∣ F := Nat.lcm_dvd hAF hBF
  obtain ⟨G, hG⟩ := hLF
  have hGdef : F / L = G := by rw [hG, Nat.mul_div_cancel_left _ hLpos]
  have hGpos : 0 < G := by
    rcases Nat.eq_zero_or_pos G with h | h
    · rw [h] at hG; omega
    · exact h
  have hFodd : Odd F := by
    have hd : 0 < 2 * p * s := by positivity
    have hle : Y ^ (2 * p * s) ≤ X ^ (2 * p * s) := Nat.pow_le_pow_left hXY.le _
    have : Odd (X ^ (2 * p * s) - Y ^ (2 * p * s)) := by
      rw [Nat.odd_sub hle]
      constructor
      · intro h
        exact absurd (hX.pow_of_ne_zero hd.ne') (Nat.not_even_iff_odd.mpr h)
      · intro h
        exact absurd (hY.pow) (Nat.not_odd_iff_even.mpr h)
    exact this
  have hGodd : Odd G := by
    have : Odd (L * G) := hG ▸ hFodd
    exact (Nat.odd_mul.mp this).2
  obtain ⟨La, hLa⟩ : A ∣ L := Nat.dvd_lcm_left A B
  obtain ⟨Lb, hLb⟩ : B ∣ L := Nat.dvd_lcm_right A B
  have hXYd : X - Y ∣ A := by
    have := Nat.sub_dvd_pow_sub_pow X Y (2 * p)
    exact this
  obtain ⟨Lv, hLv⟩ : X - Y ∣ L := hXYd.trans (Nat.dvd_lcm_left A B)
  have hXYz : ((X - Y : ℕ) : ℤ) = (X : ℤ) - Y := by push_cast [Nat.cast_sub hXY.le]; ring
  have hXYne : (X : ℤ) - Y ≠ 0 := by
    have : (Y : ℤ) < X := by exact_mod_cast hXY
    omega
  have hFz : (F : ℤ) = (X : ℤ) ^ (2 * p * s) - (Y : ℤ) ^ (2 * p * s) := dif_cast X Y _ hXY
  have hAz : (A : ℤ) = (X : ℤ) ^ (2 * p) - (Y : ℤ) ^ (2 * p) := dif_cast X Y _ hXY
  have hBz : (B : ℤ) = (X : ℤ) ^ (2 * s) - (Y : ℤ) ^ (2 * s) := dif_cast X Y _ hXY
  have hVG : geomV X Y (2 * p * s) = (G : ℤ) * Lv := by
    have h1 := geomV_mul (X : ℤ) (Y : ℤ) (2 * p * s)
    rw [← hFz] at h1
    have h2 : (F : ℤ) = (G : ℤ) * Lv * ((X : ℤ) - Y) := by
      rw [hG, hLv]; push_cast [Nat.cast_sub hXY.le]; ring
    exact mul_right_cancel₀ hXYne (by rw [h1, h2])
  have hUpG : geomU X Y (2 * p) s = (G : ℤ) * La := by
    have h1 := geomU_mul (X : ℤ) (Y : ℤ) (2 * p) s
    rw [← hAz, ← hFz] at h1
    have h2 : (F : ℤ) = (G : ℤ) * La * A := by rw [hG, hLa]; push_cast; ring
    exact mul_right_cancel₀ (show (A : ℤ) ≠ 0 by exact_mod_cast hApos.ne') (by rw [h1, h2])
  have hUsG : geomU X Y (2 * s) p = (G : ℤ) * Lb := by
    have h1 := geomU_mul (X : ℤ) (Y : ℤ) (2 * s) p
    rw [← hBz, show 2 * s * p = 2 * p * s by ring, ← hFz] at h1
    have h2 : (F : ℤ) = (G : ℤ) * Lb * B := by rw [hG, hLb]; push_cast; ring
    exact mul_right_cancel₀ (show (B : ℤ) ≠ 0 by exact_mod_cast hBpos.ne') (by rw [h1, h2])
  have hρG : 2 * ρ = (G : ℤ) * (c * ((Lv : ℤ) + (Y : ℤ) ^ (2 * p - 1) * La +
      (X : ℤ) * (Y : ℤ) ^ (2 * s - 2) * Lb)) := by
    rw [hρ, hVG, hUpG, hUsG]; ring
  have hGρ : (G : ℤ) ∣ ρ := by
    have h2 : (G : ℤ) ∣ 2 * ρ := ⟨_, hρG⟩
    have hcop : IsCoprime (G : ℤ) 2 := by
      have h2' : Nat.Coprime G 2 := Nat.coprime_comm.mp
        ((Nat.Prime.coprime_iff_not_dvd Nat.prime_two).mpr (by
          rintro ⟨k, hk⟩; obtain ⟨j, hj⟩ := hGodd; omega))
      exact_mod_cast Nat.isCoprime_iff_coprime.mpr h2'
    exact hcop.dvd_of_dvd_mul_left h2
  obtain ⟨m, hm⟩ := hGρ
  have hGne : (G : ℚ) ≠ 0 := by exact_mod_cast hGpos.ne'
  have hLne : (L : ℚ) ≠ 0 := by exact_mod_cast hLpos.ne'
  have hFq : (F : ℚ) = L * G := by exact_mod_cast hG
  have hx0 : (ρ : ℚ) / (F : ℚ) = (m : ℚ) / (L : ℚ) := by
    rw [hm, hFq]; push_cast; field_simp
  refine ⟨⟨G, hG⟩, by rw [hGdef]; exact ⟨m, hm⟩, ?_, ?_, ?_⟩
  · -- the lower bound for `G`
    rw [hGdef]
    have hLlt : L < X ^ (2 * p + 2 * s) := by
      have h1 : L ≤ A * B := Nat.le_of_dvd (Nat.mul_pos hApos hBpos)
        (Nat.lcm_dvd (dvd_mul_right A B) (dvd_mul_left B A))
      have h2 : A < X ^ (2 * p) := by
        have := Nat.pow_pos (n := 2 * p) hYpos
        unfold dif at hA; omega
      have h3 : B < X ^ (2 * s) := by
        have := Nat.pow_pos (n := 2 * s) hYpos
        unfold dif at hB; omega
      calc L ≤ A * B := h1
        _ < X ^ (2 * p) * X ^ (2 * s) := Nat.mul_lt_mul'' h2 h3
        _ = X ^ (2 * p + 2 * s) := (pow_add _ _ _).symm
    have hXpos : (0 : ℚ) < (X : ℚ) ^ (2 * p + 2 * s) := by
      have : 0 < X := by omega
      positivity
    rw [← div_eq_mul_inv, div_lt_iff₀ hXpos, hFq]
    have : (L : ℚ) < (X : ℚ) ^ (2 * p + 2 * s) := by exact_mod_cast hLlt
    have hGq : (0 : ℚ) < G := by exact_mod_cast hGpos
    nlinarith
  · -- `q_W` divides `L`
    rw [hx0]
    have := Rat.den_dvd m (L : ℤ)
    rw [Rat.divInt_eq_div] at this
    push_cast at this
    exact_mod_cast this
  · -- `1 < q_W`
    by_contra hle
    have hden : ((ρ : ℚ) / (F : ℚ)).den = 1 := by
      have := Rat.den_pos ((ρ : ℚ) / (F : ℚ))
      omega
    obtain ⟨N, hN⟩ : ∃ N : ℤ, ρ = N * F := by
      refine ⟨((ρ : ℚ) / (F : ℚ)).num, ?_⟩
      have h1 := (Rat.den_eq_one_iff _).mp hden
      have hFne : (F : ℚ) ≠ 0 := by exact_mod_cast hFpos.ne'
      have : (ρ : ℚ) = (((ρ : ℚ) / (F : ℚ)).num : ℚ) * F := by rw [h1]; field_simp
      exact_mod_cast this
    have hgcd : Nat.gcd A B = X ^ 2 - Y ^ 2 := gcd_powDiff X Y p s hXY hc hps hp0
    have hgpos : 0 < X ^ 2 - Y ^ 2 := dif_pos' X Y 2 hXY (by norm_num)
    obtain ⟨A₁, hA₁⟩ : X ^ 2 - Y ^ 2 ∣ A := dif_dvd X Y 2 p
    obtain ⟨B₁, hB₁⟩ : X ^ 2 - Y ^ 2 ∣ B := dif_dvd X Y 2 s
    have hA₁pos : 0 < A₁ := by
      rcases Nat.eq_zero_or_pos A₁ with h | h
      · rw [h] at hA₁; omega
      · exact h
    have hB₁pos : 0 < B₁ := by
      rcases Nat.eq_zero_or_pos B₁ with h | h
      · rw [h] at hB₁; omega
      · exact h
    have hcop1 : Nat.Coprime A₁ B₁ := by
      have h1 : Nat.gcd A B = (X ^ 2 - Y ^ 2) * Nat.gcd A₁ B₁ := by
        rw [hA₁, hB₁, Nat.gcd_mul_left]
      rw [hgcd] at h1
      have : (X ^ 2 - Y ^ 2) * Nat.gcd A₁ B₁ = (X ^ 2 - Y ^ 2) * 1 := by omega
      exact Nat.eq_of_mul_eq_mul_left hgpos this
    have hLg : L = (X ^ 2 - Y ^ 2) * (A₁ * B₁) := by
      have h1 : Nat.gcd A B * L = A * B := Nat.gcd_mul_lcm A B
      rw [hgcd, hA₁, hB₁] at h1
      apply Nat.eq_of_mul_eq_mul_left hgpos
      rw [h1]; ring
    have hLaB : La = B₁ := by
      have : (X ^ 2 - Y ^ 2) * A₁ * La = (X ^ 2 - Y ^ 2) * A₁ * B₁ := by
        have h := hLa
        rw [hLg, hA₁] at h
        linarith
      exact Nat.eq_of_mul_eq_mul_left (Nat.mul_pos hgpos hA₁pos) this
    have hLbA : Lb = A₁ := by
      have : (X ^ 2 - Y ^ 2) * B₁ * Lb = (X ^ 2 - Y ^ 2) * B₁ * A₁ := by
        have h := hLb
        rw [hLg, hB₁] at h
        linarith
      exact Nat.eq_of_mul_eq_mul_left (Nat.mul_pos hgpos hB₁pos) this
    have hg2 : X ^ 2 - Y ^ 2 = (X - Y) * (X + Y) := by
      zify [hXY.le, Nat.pow_le_pow_left hXY.le 2]; ring
    have hLvA : Lv = (X + Y) * (A₁ * B₁) := by
      have hXYpos : 0 < X - Y := by omega
      apply Nat.eq_of_mul_eq_mul_left hXYpos
      rw [← hLv, hLg, hg2]; ring
    -- the integer relation `2 N L = c T`
    have hrel : 2 * N * (L : ℤ) = c * ((Lv : ℤ) + (Y : ℤ) ^ (2 * p - 1) * La +
        (X : ℤ) * (Y : ℤ) ^ (2 * s - 2) * Lb) := by
      have h1 : 2 * (N * ((L : ℤ) * G)) = (G : ℤ) * (c * ((Lv : ℤ) + (Y : ℤ) ^ (2 * p - 1) * La +
          (X : ℤ) * (Y : ℤ) ^ (2 * s - 2) * Lb)) := by
        rw [← hρG, hN, hG]; push_cast; ring
      have hGz : (G : ℤ) ≠ 0 := by exact_mod_cast hGpos.ne'
      apply mul_right_cancel₀ hGz
      linear_combination h1
    rw [hLaB, hLbA, hLvA] at hrel
    have hdvd : (A₁ : ℤ) ∣ c * ((Y : ℤ) ^ (2 * p - 1) * B₁) := by
      have hgz : ((X ^ 2 - Y ^ 2 : ℕ) : ℤ) = (X : ℤ) ^ 2 - (Y : ℤ) ^ 2 := by
        push_cast [Nat.cast_sub (Nat.pow_le_pow_left hXY.le 2)]; ring
      have hLz : (L : ℤ) = ((X : ℤ) ^ 2 - Y ^ 2) * (A₁ * B₁) := by
        rw [hLg]; push_cast [Nat.cast_sub (Nat.pow_le_pow_left hXY.le 2)]; ring
      refine ⟨2 * N * ((X : ℤ) ^ 2 - Y ^ 2) * B₁ - c * (X + Y) * B₁ -
        c * X * (Y : ℤ) ^ (2 * s - 2), ?_⟩
      rw [hLz] at hrel
      push_cast at hrel
      linear_combination -hrel
    have hAY : Nat.Coprime A₁ Y :=
      (coprime_sub_pow X Y hXY hc (2 * p) (by omega)).coprime_dvd_left
        (Dvd.intro_left _ hA₁.symm : A₁ ∣ A)
    have hcopZ : IsCoprime (A₁ : ℤ) ((Y : ℤ) ^ (2 * p - 1) * B₁) := by
      have : Nat.Coprime A₁ (Y ^ (2 * p - 1) * B₁) := Nat.Coprime.mul_right (hAY.pow_right _) hcop1
      exact_mod_cast Nat.isCoprime_iff_coprime.mpr this
    have hA₁c : (A₁ : ℤ) ∣ c := hcopZ.dvd_of_dvd_mul_right hdvd
    have hle1 : (A₁ : ℤ) ≤ c := Int.le_of_dvd hc0 hA₁c
    have hbig : (X : ℤ) ^ 2 < A₁ := by
      have hYz : (0 : ℤ) < Y := by exact_mod_cast hYpos
      have hYXz : (Y : ℤ) < X := by exact_mod_cast hXY
      have hr := powDiff_ratio ((X : ℤ) ^ 2) ((Y : ℤ) ^ 2) (by positivity)
        (by nlinarith) p hp
      have hAz' : (A : ℤ) = ((X : ℤ) ^ 2 - Y ^ 2) * A₁ := by
        rw [hA₁]; push_cast [Nat.cast_sub (Nat.pow_le_pow_left hXY.le 2)]; ring
      have hgz : (0 : ℤ) < (X : ℤ) ^ 2 - Y ^ 2 := by
        have : ((X ^ 2 - Y ^ 2 : ℕ) : ℤ) = (X : ℤ) ^ 2 - (Y : ℤ) ^ 2 := by
          push_cast [Nat.cast_sub (Nat.pow_le_pow_left hXY.le 2)]; ring
        rw [← this]; exact_mod_cast hgpos
      rw [← pow_mul, ← pow_mul, ← hAz, hAz'] at hr
      by_contra hnot
      push_neg at hnot
      nlinarith
    omega


/-! ## Orbits along a binary word -/

theorem runW_pos (u : List Bool) (x : ℚ) (hx : 0 < x) : 0 < runW u x := by
  induction u generalizing x with
  | nil => exact hx
  | cons a t ih =>
    apply ih
    cases a <;> simp only [step] <;> simp <;> positivity

theorem runW_le (u : List Bool) (x : ℚ) (hx : 0 ≤ x) :
    runW u x ≤ 3 ^ u.count true * (x + 1) := by
  rw [runW_eq]
  have h1 : (0 : ℚ) < 2 ^ u.length := by positivity
  rw [div_le_iff₀ h1]
  have h2 : rhoBin u < 3 ^ u.count true * 2 ^ u.length := rhoBin_lt u
  have h3 : (rhoBin u : ℚ) < 3 ^ u.count true * 2 ^ u.length := by exact_mod_cast h2
  have h4 : (1 : ℚ) ≤ 2 ^ u.length := one_le_pow₀ (by norm_num)
  have h5 : (0 : ℚ) ≤ 3 ^ u.count true := by positivity
  nlinarith [mul_nonneg (mul_nonneg h5 hx) (sub_nonneg.2 h4)]

theorem rhoBin_pos (w : List Bool) (hw : 0 < w.count true) : 0 < rhoBin w := by
  induction w with
  | nil => simp at hw
  | cons a t ih =>
    cases a
    · simp only [rhoBin]
      have : 0 < t.count true := by simpa using hw
      have := ih this
      omega
    · simp only [rhoBin]
      have := rhoBin_nonneg t
      positivity

theorem rhoBin_odd_iff (a : Bool) (t : List Bool) : Odd (rhoBin (a :: t)) ↔ a = true := by
  cases a
  · simp only [rhoBin]
    simp
  · simp only [rhoBin, iff_true]
    exact (Odd.pow (by decide : Odd (3 : ℤ))).add_even (even_two_mul _)

/-- The cyclic rotation of a word by `i` letters. -/
def rotW (W : List Bool) (i : ℕ) : List Bool := W.drop i ++ W.take i

theorem rotW_zero (W : List Bool) : rotW W 0 = W := by simp [rotW]

theorem rotW_eq_cons (W : List Bool) (i : ℕ) (hi : i < W.length) :
    rotW W i = W[i] :: (W.drop (i + 1) ++ W.take i) := by
  rw [rotW, List.drop_eq_getElem_cons hi, List.cons_append]

theorem rotW_succ (W : List Bool) (i : ℕ) (hi : i < W.length) :
    rotW W (i + 1) = (W.drop (i + 1) ++ W.take i) ++ [W[i]] := by
  rw [rotW, List.take_add_one, List.getElem?_eq_getElem hi]
  simp

theorem length_rotW (W : List Bool) (i : ℕ) (hi : i ≤ W.length) : (rotW W i).length = W.length := by
  simp [rotW]; omega

theorem count_rotW (W : List Bool) (i : ℕ) :
    (rotW W i).count true = W.count true := by
  rw [rotW, List.count_append, add_comm, ← List.count_append, List.take_append_drop]

theorem rot_step (w : Bool) (t : List Bool) (F : ℚ)
    (hF : F = 2 ^ (t.length + 1) - 3 ^ (w :: t).count true) (hF0 : F ≠ 0) :
    (rhoBin (t ++ [w]) : ℚ) / F = step w ((rhoBin (w :: t) : ℚ) / F) := by
  rw [rhoBin_append]
  cases w
  · simp only [step, rhoBin, List.count_cons]
    simp
    field_simp
  · simp only [step, rhoBin, List.count_cons] at hF ⊢
    simp at hF ⊢
    field_simp
    rw [hF]
    ring

theorem ratOrbit_succ (W : List Bool) (x : ℚ) (i : ℕ) :
    ratOrbit W x (i + 1) = step (W.getD i false) (ratOrbit W x i) := rfl

theorem ratOrbit_rot (W : List Bool) (F : ℚ) (hF : F = 2 ^ W.length - 3 ^ W.count true)
    (hF0 : F ≠ 0) (x0 : ℚ) (hx0 : x0 = (rhoBin W : ℚ) / F) :
    ∀ i ≤ W.length, ratOrbit W x0 i = (rhoBin (rotW W i) : ℚ) / F := by
  intro i
  induction i with
  | zero => intro _; simp [ratOrbit, rotW_zero, hx0]
  | succ i ih =>
    intro hi
    have hlt : i < W.length := hi
    rw [ratOrbit_succ, ih hlt.le, List.getD_eq_getElem _ _ hlt, rotW_succ W i hlt]
    have h1 := rotW_eq_cons W i hlt
    rw [h1]
    have hlen : (W.drop (i + 1) ++ W.take i).length + 1 = W.length := by simp; omega
    have hcnt : (W[i] :: (W.drop (i + 1) ++ W.take i)).count true = W.count true := by
      rw [← h1, count_rotW]
    have := rot_step W[i] (W.drop (i + 1) ++ W.take i) F (by rw [hlen, hcnt]; exact hF) hF0
    rw [this]


theorem ratOrbit_closes (W : List Bool) (F : ℚ) (hF : F = 2 ^ W.length - 3 ^ W.count true)
    (hF0 : F ≠ 0) (x0 : ℚ) (hx0 : x0 = (rhoBin W : ℚ) / F) :
    ratOrbit W x0 W.length = x0 := by
  rw [ratOrbit_rot W F hF hF0 x0 hx0 W.length le_rfl, hx0]
  simp [rotW]

section IntCycle

variable (W : List Bool) (F : ℕ) (hF : (F : ℚ) = 2 ^ W.length - 3 ^ W.count true)
  (hFpos : 0 < F) (hFodd : Odd F)

include hF hFpos hFodd

theorem denom_odd : Odd (((rhoBin W : ℚ) / (F : ℚ)).den) := by
  have h := Rat.den_dvd (rhoBin W) (F : ℤ)
  rw [Rat.divInt_eq_div] at h
  push_cast at h
  have h2 : ((rhoBin W : ℚ) / (F : ℚ)).den ∣ F := by exact_mod_cast h
  exact Odd.of_dvd_nat hFodd h2

theorem zex :
    ∀ i ≤ W.length, ∃ z : ℤ, (z : ℚ) = (((rhoBin W : ℚ) / (F : ℚ)).den : ℚ) *
      ratOrbit W ((rhoBin W : ℚ) / (F : ℚ)) i := by
  set x0 : ℚ := (rhoBin W : ℚ) / (F : ℚ) with hx0
  have hF0 : (F : ℚ) ≠ 0 := by exact_mod_cast hFpos.ne'
  have hqodd : Odd x0.den := denom_odd W F hF hFpos hFodd
  intro i
  induction i with
  | zero =>
    intro _
    refine ⟨x0.num, ?_⟩
    have := Rat.mul_den_eq_num x0
    rw [ratOrbit, ← this, mul_comm]
  | succ i ih =>
    intro hi
    have hlt : i < W.length := hi
    obtain ⟨z, hz⟩ := ih hlt.le
    have hpar : Odd z ↔ W[i] = true := by
      have hrot := ratOrbit_rot W F hF hF0 x0 hx0 i hlt.le
      have hzF : (z : ℚ) * F = x0.den * rhoBin (rotW W i) := by
        rw [hz, hrot]; field_simp
      have hzF' : z * (F : ℤ) = (x0.den : ℤ) * rhoBin (rotW W i) := by exact_mod_cast hzF
      have hFo : Odd (F : ℤ) := by exact_mod_cast hFodd
      have hqo : Odd (x0.den : ℤ) := by exact_mod_cast hqodd
      have h1 : Odd (z * (F : ℤ)) ↔ Odd z := by simp [Int.odd_mul, hFo]
      have h2 : Odd ((x0.den : ℤ) * rhoBin (rotW W i)) ↔ Odd (rhoBin (rotW W i)) := by
        simp [Int.odd_mul, hqo]
      rw [← h1, hzF', h2, rotW_eq_cons W i hlt, rhoBin_odd_iff]
    have hstep : ratOrbit W x0 (i + 1) = step W[i] (ratOrbit W x0 i) := by
      rw [ratOrbit_succ, List.getD_eq_getElem _ _ hlt]
    rw [hstep]
    by_cases hw : W[i] = true
    · have hzo : Odd z := hpar.mpr hw
      have hqo : Odd (x0.den : ℤ) := by exact_mod_cast hqodd
      obtain ⟨a, ha⟩ := hzo
      obtain ⟨b, hb⟩ := hqo
      refine ⟨3 * a + b + 2, ?_⟩
      have hk : (3 * (z : ℚ) + x0.den) = 2 * ((3 * a + b + 2 : ℤ) : ℚ) := by
        exact_mod_cast (by omega : 3 * z + (x0.den : ℤ) = 2 * (3 * a + b + 2))
      simp only [step, hw, if_true]
      linear_combination (-1 / 2 : ℚ) * hk + (3 / 2 : ℚ) * hz
    · have hzo : ¬ Odd z := fun h => hw (hpar.mp h)
      obtain ⟨a, ha⟩ : Even z := by simpa using hzo
      refine ⟨a, ?_⟩
      have hk : (z : ℚ) = 2 * (a : ℚ) := by
        exact_mod_cast (by omega : z = 2 * a)
      have hw' : W[i] = false := by simpa using hw
      simp only [step, hw', Bool.false_eq_true, if_false]
      linear_combination (-1 / 2 : ℚ) * hk + (1 / 2 : ℚ) * hz

theorem zpar (i : ℕ) (hi : i < W.length) (z : ℤ)
    (hz : (z : ℚ) = (((rhoBin W : ℚ) / (F : ℚ)).den : ℚ) *
      ratOrbit W ((rhoBin W : ℚ) / (F : ℚ)) i) :
    Odd z ↔ W.getD i false = true := by
  set x0 : ℚ := (rhoBin W : ℚ) / (F : ℚ) with hx0
  have hF0 : (F : ℚ) ≠ 0 := by exact_mod_cast hFpos.ne'
  have hqodd : Odd x0.den := denom_odd W F hF hFpos hFodd
  have hrot := ratOrbit_rot W F hF hF0 x0 hx0 i hi.le
  have hzF : (z : ℚ) * F = x0.den * rhoBin (rotW W i) := by
    rw [hz, hrot]; field_simp
  have hzF' : z * (F : ℤ) = (x0.den : ℤ) * rhoBin (rotW W i) := by exact_mod_cast hzF
  have hFo : Odd (F : ℤ) := by exact_mod_cast hFodd
  have hqo : Odd (x0.den : ℤ) := by exact_mod_cast hqodd
  have h1 : Odd (z * (F : ℤ)) ↔ Odd z := by simp [Int.odd_mul, hFo]
  have h2 : Odd ((x0.den : ℤ) * rhoBin (rotW W i)) ↔ Odd (rhoBin (rotW W i)) := by
    simp [Int.odd_mul, hqo]
  rw [← h1, hzF', h2, rotW_eq_cons W i hi, rhoBin_odd_iff, List.getD_eq_getElem _ _ hi]

end IntCycle


/-! ## The block entrances are bounded -/

theorem entrance_bound (X Y c : ℚ) (a d : ℕ) (hX : X = 2 ^ a) (hXY : Y < X) (hY : 0 < Y)
    (hd : 0 < d) (hc : 0 < c) (e : ℕ → ℚ) (m len : ℕ → ℕ) (hm : ∀ j, m j ≤ 1)
    (hrec : ∀ j < d, e (j + 1) * 2 ^ len j = Y * e j + c)
    (hlen : ∀ j < d, len j + m j = a + m (j + 1))
    (hm0 : m 0 = 1) (hmd : m d = 1) (hed : e d = e 0) :
    ∀ j ≤ d, 2 ^ m j * e j ≤ 2 * c / (X - Y) := by
  have hXpos : 0 < X := by linarith
  have hXY' : 0 < X - Y := by linarith
  set B := 2 * c / (X - Y) with hBdef
  have hB : X * B = Y * B + 2 * c := by
    rw [hBdef]; field_simp; ring
  set y : ℕ → ℚ := fun j => 2 ^ m j * e j with hy
  have hyrec : ∀ j < d, X * y (j + 1) = Y * y j + c * 2 ^ m j := by
    intro j hj
    have h1 : (2 : ℚ) ^ a * 2 ^ m (j + 1) = 2 ^ len j * 2 ^ m j := by
      rw [← pow_add, ← pow_add, hlen j hj]
    simp only [hy]
    rw [hX]
    calc 2 ^ a * (2 ^ m (j + 1) * e (j + 1)) = (2 ^ a * 2 ^ m (j + 1)) * e (j + 1) := by ring
      _ = 2 ^ m j * (e (j + 1) * 2 ^ len j) := by rw [h1]; ring
      _ = _ := by rw [hrec j hj]; ring
  set r : ℚ := Y / X with hr
  have hr0 : 0 ≤ r := by positivity
  have hr1 : r < 1 := by rw [hr, div_lt_one hXpos]; exact hXY
  have hA : ∀ j < d, y (j + 1) - B ≤ r * (y j - B) := by
    intro j hj
    have h2 : (2 : ℚ) ^ m j ≤ 2 := by
      calc (2 : ℚ) ^ m j ≤ 2 ^ 1 := pow_le_pow_right₀ (by norm_num) (hm j)
        _ = 2 := by norm_num
    have h3 := hyrec j hj
    have h4 : X * (y (j + 1) - B) ≤ Y * (y j - B) := by nlinarith
    rw [hr, div_mul_eq_mul_div, le_div_iff₀ hXpos]
    nlinarith
  have hpow : ∀ j ≤ d, y j - B ≤ r ^ j * (y 0 - B) := by
    intro j
    induction j with
    | zero => intro _; simp
    | succ j ih =>
      intro hj
      have := hA j hj
      have := ih (by omega)
      calc y (j + 1) - B ≤ r * (y j - B) := hA j hj
        _ ≤ r * (r ^ j * (y 0 - B)) := mul_le_mul_of_nonneg_left (ih (by omega)) hr0
        _ = r ^ (j + 1) * (y 0 - B) := by ring
  have hyd : y d = y 0 := by simp only [hy, hmd, hm0, hed]
  have h0 : y 0 - B ≤ 0 := by
    have h1 := hpow d le_rfl
    rw [hyd] at h1
    have h2 : r ^ d < 1 := pow_lt_one₀ hr0 hr1 hd.ne'
    by_contra hpos
    push_neg at hpos
    nlinarith
  intro j hj
  have h1 := hpow j hj
  have h2 : 0 ≤ r ^ j := by positivity
  have h3 : r ^ j * (y 0 - B) ≤ 0 := mul_nonpos_of_nonneg_of_nonpos h2 h0
  have : y j ≤ B := by linarith
  exact this


/-! ## The gap encoding is injective and lifts powers -/

theorem gapWord_cons (a : ℕ) (t : List ℕ) :
    gapWord (a :: t) = true :: (List.replicate (a - 1) false ++ gapWord t) := by
  simp [gapWord]

theorem gapWord_head (a : ℕ) (t : List ℕ) : (gapWord (a :: t)).head? = some true := by
  simp [gapWord]

theorem exists_split (u : List Bool) :
    ∃ (r : ℕ) (u' : List Bool), u = List.replicate r false ++ u' ∧
      (u' = [] ∨ u'.head? = some true) := by
  induction u with
  | nil => exact ⟨0, [], by simp, Or.inl rfl⟩
  | cons a t ih =>
    obtain ⟨r, u', h1, h2⟩ := ih
    cases a
    · exact ⟨r + 1, u', by rw [h1]; simp [List.replicate_succ], h2⟩
    · exact ⟨0, true :: t, by simp, Or.inr rfl⟩

theorem gapWord_surj (n : ℕ) : ∀ u : List Bool, u.length ≤ n → (u = [] ∨ u.head? = some true) →
    ∃ v : List ℕ, (∀ x ∈ v, 0 < x) ∧ gapWord v = u := by
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    intro u hn hu
    rcases hu with rfl | hu
    · exact ⟨[], by simp, rfl⟩
    · obtain _ | ⟨a, t⟩ := u
      · exact ⟨[], by simp, rfl⟩
      · have ha : a = true := by simpa using hu
        subst ha
        obtain ⟨r, u', h1, h2⟩ := exists_split t
        have hlen : u'.length < n := by
          have : t.length = r + u'.length := by rw [h1]; simp
          simp at hn; omega
        obtain ⟨v, hv, hv'⟩ := ih u'.length hlen u' le_rfl h2
        refine ⟨(r + 1) :: v, ?_, ?_⟩
        · intro x hx
          rcases List.mem_cons.mp hx with rfl | hx
          · omega
          · exact hv x hx
        · rw [gapWord_cons, hv', h1]; simp

theorem rep_false_inj : ∀ (r r' : ℕ) (u u' : List Bool), (u = [] ∨ u.head? = some true) →
    (u' = [] ∨ u'.head? = some true) →
    List.replicate r false ++ u = List.replicate r' false ++ u' → r = r' ∧ u = u' := by
  intro r
  induction r with
  | zero =>
    intro r' u u' hu hu' h
    cases r' with
    | zero => simpa using h
    | succ r' =>
      rcases hu with rfl | hu
      · simp [List.replicate_succ] at h
      · obtain _ | ⟨a, t⟩ := u
        · simp [List.replicate_succ] at h
        · simp [List.replicate_succ] at h hu
          simp [hu] at h
  | succ r ih =>
    intro r' u u' hu hu' h
    cases r' with
    | zero =>
      rcases hu' with rfl | hu'
      · simp [List.replicate_succ] at h
      · obtain _ | ⟨a, t⟩ := u'
        · simp [List.replicate_succ] at h
        · simp [List.replicate_succ] at h hu'
          simp [hu'] at h
    | succ r' =>
      simp only [List.replicate_succ, List.cons_append, List.cons.injEq, true_and] at h
      have := ih r' u u' hu hu' h
      exact ⟨by omega, this.2⟩

theorem gapWord_inj : ∀ (v v' : List ℕ), (∀ x ∈ v, 0 < x) → (∀ x ∈ v', 0 < x) →
    gapWord v = gapWord v' → v = v' := by
  intro v
  induction v with
  | nil =>
    intro v' _ _ h
    cases v' with
    | nil => rfl
    | cons a t => simp [gapWord] at h
  | cons a t ih =>
    intro v' hv hv' h
    cases v' with
    | nil => simp [gapWord] at h
    | cons a' t' =>
      rw [gapWord_cons, gapWord_cons] at h
      have h1 : List.replicate (a - 1) false ++ gapWord t =
          List.replicate (a' - 1) false ++ gapWord t' := by simpa using h
      have hh : ∀ w : List ℕ, gapWord w = [] ∨ (gapWord w).head? = some true := by
        intro w
        cases w with
        | nil => exact Or.inl rfl
        | cons b w => exact Or.inr (gapWord_head b w)
      obtain ⟨h2, h3⟩ := rep_false_inj _ _ _ _ (hh t) (hh t') h1
      have ha := hv a (by simp)
      have ha' := hv' a' (by simp)
      have : a = a' := by omega
      subst this
      rw [ih t' (fun x hx => hv x (by simp [hx])) (fun x hx => hv' x (by simp [hx])) h3]

theorem gapWord_flatten_replicate (v : List ℕ) (k : ℕ) :
    gapWord (List.replicate k v).flatten = (List.replicate k (gapWord v)).flatten := by
  induction k with
  | zero => rfl
  | succ k ih => simp [List.replicate_succ, gapWord_append, ih]

theorem power_lift (E : List ℕ) (hE : ∀ x ∈ E, 0 < x) (hne : E ≠ []) (u : List Bool) (k : ℕ)
    (hk : 1 ≤ k) (h : (List.replicate k u).flatten = gapWord E) :
    ∃ v : List ℕ, (∀ x ∈ v, 0 < x) ∧ (List.replicate k v).flatten = E := by
  obtain ⟨e, t, rfl⟩ := List.exists_cons_of_ne_nil hne
  obtain ⟨k', rfl⟩ : ∃ k', k = k' + 1 := ⟨k - 1, by omega⟩
  have hhead := gapWord_head e t
  rw [← h] at hhead
  simp only [List.replicate_succ, List.flatten_cons] at hhead
  have hu : u = [] ∨ u.head? = some true := by
    rcases u with _ | ⟨a, t⟩
    · exact Or.inl rfl
    · right; simpa using hhead
  obtain ⟨v, hv, hv'⟩ := gapWord_surj u.length u le_rfl hu
  refine ⟨v, hv, ?_⟩
  apply gapWord_inj _ _ _ hE
  · rw [gapWord_flatten_replicate, hv']; exact h
  · intro x hx
    obtain ⟨l, hl, hxl⟩ := List.mem_flatten.mp hx
    rw [List.mem_replicate] at hl
    rw [hl.2] at hxl
    exact hv x hxl


/-! ## Primitivity of the decorated gap word -/

theorem marker_add_period (p s n : ℕ) : marker p s (n + 2 * p * s) = marker p s n := by
  have h1 : (n + 2 * p * s) % 2 = n % 2 := by
    rw [show 2 * p * s = 2 * (p * s) by ring]; omega
  have h2 : (n + 2 * p * s) / 2 = n / 2 + p * s := by
    rw [show 2 * p * s = 2 * (p * s) by ring]; omega
  unfold marker
  rw [h1, h2]
  by_cases hn : n % 2 = 0
  · simp only [hn, if_true]
    have : p ∣ n / 2 + p * s ↔ p ∣ n / 2 := Nat.dvd_add_left (dvd_mul_right p s)
    simp only [this]
  · simp only [hn, if_false]
    have : s ∣ n / 2 + p * s ↔ s ∣ n / 2 := Nat.dvd_add_left (dvd_mul_left s p)
    simp only [this]

theorem marker_add_mul_period (p s n t : ℕ) : marker p s (n + t * (2 * p * s)) = marker p s n := by
  induction t with
  | zero => simp
  | succ t ih =>
    rw [show n + (t + 1) * (2 * p * s) = (n + t * (2 * p * s)) + 2 * p * s by ring,
      marker_add_period, ih]

/-- The `i`-th decorated gap, as a function of the index. -/
def Efun (f : List ℕ) (l p s i : ℕ) : ℕ :=
  (f ++ [l + marker p s (i / (f.length + 1) + 1) - marker p s (i / (f.length + 1))]).getD
    (i % (f.length + 1)) 0

theorem getD_flatMap_range {α : Type} (F : ℕ → List α) (b : ℕ) (hb : ∀ j, (F j).length = b)
    (dflt : α) (d : ℕ) :
    ∀ i < d * b, ((List.range d).flatMap F).getD i dflt = (F (i / b)).getD (i % b) dflt := by
  induction d with
  | zero => intro i hi; omega
  | succ d ih =>
    intro i hi
    have hb0 : 0 < b := by
      rcases Nat.eq_zero_or_pos b with h | h
      · subst h; simp at hi
      · exact h
    rw [List.range_succ, List.flatMap_append, List.flatMap_singleton]
    have hlen : ((List.range d).flatMap F).length = d * b := by
      clear ih hi
      induction d with
      | zero => simp
      | succ d ih' =>
        rw [List.range_succ, List.flatMap_append, List.flatMap_singleton, List.length_append,
          ih', hb, Nat.succ_mul]
    by_cases hid : i < d * b
    · rw [List.getD_append _ _ _ _ (by rw [hlen]; exact hid), ih i hid]
    · have hid := Nat.le_of_not_lt hid
      rw [List.getD_append_right _ _ _ _ (by rw [hlen]; exact hid), hlen]
      have h1 : i / b = d := by
        apply Nat.div_eq_of_lt_le
        · nlinarith
        · nlinarith
      have h2 : i % b = i - d * b := by
        have := Nat.mod_add_div i b
        rw [h1] at this
        have hc : b * d = d * b := Nat.mul_comm b d
        omega
      rw [h1, h2]

theorem length_decGaps (f : List ℕ) (l p s : ℕ) :
    (decGaps f l p s).length = (2 * p * s) * (f.length + 1) := by
  unfold decGaps
  generalize 2 * p * s = d
  induction d with
  | zero => simp
  | succ d ih =>
    rw [List.range_succ, List.flatMap_append, List.flatMap_singleton, List.length_append, ih]
    simp [Nat.succ_mul]

theorem getD_decGaps (f : List ℕ) (l p s : ℕ) (i : ℕ) (hi : i < (2 * p * s) * (f.length + 1)) :
    (decGaps f l p s).getD i 0 = Efun f l p s i := by
  unfold decGaps Efun
  exact getD_flatMap_range (fun j => f ++ [l + marker p s (j + 1) - marker p s j]) (f.length + 1)
    (by intro j; simp) 0 (2 * p * s) i hi

theorem getD_flatten_replicate (v : List ℕ) (k : ℕ) :
    ∀ i < k * v.length, ((List.replicate k v).flatten).getD i 0 = v.getD (i % v.length) 0 := by
  induction k with
  | zero => intro i hi; simp at hi
  | succ k ih =>
    intro i hi
    rw [List.replicate_succ, List.flatten_cons]
    by_cases hiv : i < v.length
    · rw [List.getD_append _ _ _ _ hiv, Nat.mod_eq_of_lt hiv]
    · have hiv := Nat.le_of_not_lt hiv
      rw [List.getD_append_right _ _ _ _ hiv]
      have h1 : i - v.length < k * v.length := by rw [Nat.succ_mul] at hi; omega
      rw [ih _ h1]
      congr 1
      have : i = (i - v.length) + v.length := by omega
      conv_rhs => rw [this, Nat.add_mod_right]

theorem Efun_add_period (f : List ℕ) (l p s i : ℕ) (t : ℕ) :
    Efun f l p s (i + t * ((2 * p * s) * (f.length + 1))) = Efun f l p s i := by
  unfold Efun
  have hb : 0 < f.length + 1 := Nat.succ_pos _
  have h1 : (i + t * ((2 * p * s) * (f.length + 1))) / (f.length + 1) = i / (f.length + 1) + t * (2 * p * s) := by
    rw [show t * ((2 * p * s) * (f.length + 1)) = (f.length + 1) * (t * (2 * p * s)) by ring,
      Nat.add_mul_div_left _ _ hb]
  have h2 : (i + t * ((2 * p * s) * (f.length + 1))) % (f.length + 1) = i % (f.length + 1) := by
    rw [show t * ((2 * p * s) * (f.length + 1)) = (f.length + 1) * (t * (2 * p * s)) by ring,
      Nat.add_mul_mod_self_left]
  rw [h1, h2, show i / (f.length + 1) + t * (2 * p * s) + 1 = (i / (f.length + 1) + 1) + t * (2 * p * s) by ring,
    marker_add_mul_period, marker_add_mul_period]

theorem Efun_eq_of_power (f : List ℕ) (l p s : ℕ) (hp : 0 < p) (hs : 0 < s) (v : List ℕ) (k : ℕ)
    (h : (List.replicate k v).flatten = decGaps f l p s) :
    ∀ i, Efun f l p s i = v.getD (i % v.length) 0 := by
  have hlen : (decGaps f l p s).length = k * v.length := by
    rw [← h]; simp [List.length_flatten, List.map_replicate, List.sum_replicate]
  have hN := length_decGaps f l p s
  have hNpos : 0 < (2 * p * s) * (f.length + 1) := by positivity
  have hdvd : v.length ∣ (2 * p * s) * (f.length + 1) := by
    rw [← hN, hlen]; exact dvd_mul_left _ _
  intro i
  have h1 : Efun f l p s i = Efun f l p s (i % ((2 * p * s) * (f.length + 1))) := by
    conv_lhs => rw [← Nat.mod_add_div i ((2 * p * s) * (f.length + 1))]
    rw [mul_comm ((2 * p * s) * (f.length + 1)) (i / ((2 * p * s) * (f.length + 1))), Efun_add_period]
  have h2 : i % ((2 * p * s) * (f.length + 1)) < (2 * p * s) * (f.length + 1) :=
    Nat.mod_lt _ hNpos
  rw [h1, ← getD_decGaps f l p s _ h2, ← h, getD_flatten_replicate v k _ (by rw [← hlen, hN]; exact h2),
    Nat.mod_mod_of_dvd _ hdvd]


theorem Efun_last (f : List ℕ) (l p s j : ℕ) :
    Efun f l p s ((f.length + 1) * j + f.length) = l + marker p s (j + 1) - marker p s j := by
  have hb : 0 < f.length + 1 := Nat.succ_pos _
  have h1 : ((f.length + 1) * j + f.length) / (f.length + 1) = j := by
    rw [Nat.mul_add_div hb, Nat.div_eq_of_lt (Nat.lt_succ_self _), add_zero]
  have h2 : ((f.length + 1) * j + f.length) % (f.length + 1) = f.length := by
    rw [Nat.mul_add_mod, Nat.mod_eq_of_lt (Nat.lt_succ_self _)]
  unfold Efun
  rw [h1, h2, List.getD_append_right _ _ _ _ le_rfl]
  simp

theorem Efun_of_lt (f : List ℕ) (l p s i : ℕ) (hi : i % (f.length + 1) < f.length) :
    Efun f l p s i = f.getD (i % (f.length + 1)) 0 := by
  unfold Efun
  rw [List.getD_append _ _ _ _ hi]

theorem decGaps_primitive (f : List ℕ) (l p s : ℕ) (hl : 2 ≤ l) (hp : 2 ≤ p) (hs : 2 ≤ s)
    (hps : Nat.Coprime p s) :
    ∀ (v : List ℕ) (k : ℕ), 2 ≤ k → (List.replicate k v).flatten ≠ decGaps f l p s := by
  intro v k hk h
  have hE := Efun_eq_of_power f l p s (by omega) (by omega) v k h
  have hN := length_decGaps f l p s
  have hlen : (decGaps f l p s).length = k * v.length := by
    rw [← h]; simp [List.length_flatten, List.map_replicate, List.sum_replicate]
  set m := v.length with hm
  set b := f.length + 1 with hb
  have hb0 : 0 < b := Nat.succ_pos _
  have hNpos : 0 < (2 * p * s) * b := by positivity
  have hmpos : 0 < m := by
    rcases Nat.eq_zero_or_pos m with h0 | h0
    · rw [h0] at hlen; omega
    · exact h0
  have hper : ∀ i, Efun f l p s (i + m) = Efun f l p s i := by
    intro i; rw [hE, hE, Nat.add_mod_right]
  have m1 : marker p s 1 = 1 := by
    have := marker_two_mul_add_one p s 0; simpa using this
  have m2 : marker p s 2 = 0 := by
    have := marker_two_mul p s 1
    have hnd : ¬ p ∣ 1 := fun h => by have := Nat.le_of_dvd one_pos h; omega
    simpa [hnd] using this
  have hv0 : Efun f l p s f.length = l := by
    have := Efun_last f l p s 0
    rw [mul_zero, zero_add] at this
    rw [this, marker_zero, m1]; omega
  have hv1 : Efun f l p s (b + f.length) = l - 1 := by
    have := Efun_last f l p s 1
    rw [mul_one] at this
    rw [this, m1, m2]; omega
  -- a period of the gap word is a multiple of `b`
  have hbm : b ∣ m := by
    have e1 : Efun f l p s (f.length + m) = l := by rw [hper, hv0]
    have e2 : Efun f l p s (f.length + m + b) = l - 1 := by
      rw [show f.length + m + b = (b + f.length) + m by omega, hper, hv1]
    by_cases hr : (f.length + m) % b < f.length
    · exfalso
      have h3 := Efun_of_lt f l p s (f.length + m) hr
      have h4 : (f.length + m + b) % b = (f.length + m) % b := Nat.add_mod_right _ _
      have h5 := Efun_of_lt f l p s (f.length + m + b) (by rw [h4]; exact hr)
      rw [h4, ← h3, e2] at h5
      omega
    · have hr' : (f.length + m) % b = f.length := by
        have := Nat.mod_lt (f.length + m) hb0
        omega
      have : (f.length + m + 1) % b = 0 := by
        rw [Nat.add_mod, hr']
        simp [hb]
      have h6 : b ∣ f.length + m + 1 := Nat.dvd_of_mod_eq_zero this
      have h7 : b ∣ b + m := by rw [hb] at h6 ⊢; rw [show f.length + 1 + m = f.length + m + 1 by ring]; exact h6
      exact (Nat.dvd_add_right (dvd_refl b)).mp h7
  obtain ⟨m', hm'⟩ := hbm
  have hm'pos : 0 < m' := by
    rcases Nat.eq_zero_or_pos m' with h0 | h0
    · rw [h0] at hm'; omega
    · exact h0
  have hdk : 2 * p * s = k * m' := by
    have : (2 * p * s) * b = (k * m') * b := by
      rw [hN] at hlen
      rw [hlen, hm']; ring
    exact Nat.eq_of_mul_eq_mul_right hb0 this
  -- the last gaps are `m'`-periodic
  have hgap : ∀ j, l + marker p s (j + m' + 1) - marker p s (j + m') =
      l + marker p s (j + 1) - marker p s j := by
    intro j
    have e1 := Efun_last f l p s j
    have e2 := Efun_last f l p s (j + m')
    have e3 : Efun f l p s (b * (j + m') + f.length) = Efun f l p s (b * j + f.length) := by
      have := hper (b * j + f.length)
      rw [show b * j + f.length + m = b * (j + m') + f.length by rw [hm']; ring] at this
      exact this
    rw [← e2, ← e1, e3]
  have hmark := fun n => marker_le p s n
  have hD : ∀ j, (marker p s (j + m') : ℤ) - marker p s j = (marker p s m' : ℤ) - marker p s 0 := by
    intro j
    induction j with
    | zero => simp
    | succ j ih =>
      have := hgap j
      have h1 := hmark (j + m' + 1)
      have h2 := hmark (j + m')
      have h3 := hmark (j + 1)
      have h4 := hmark j
      rw [show j + 1 + m' = j + m' + 1 by ring]
      omega
  have hiter : ∀ t j, (marker p s (j + t * m') : ℤ) =
      marker p s j + t * ((marker p s m' : ℤ) - marker p s 0) := by
    intro t
    induction t with
    | zero => intro j; simp
    | succ t ih =>
      intro j
      have := hD (j + t * m')
      rw [show j + (t + 1) * m' = j + t * m' + m' by ring]
      push_cast
      rw [ih j] at this
      linarith
  have hκ : (marker p s m' : ℤ) = marker p s 0 := by
    have := hiter k 0
    rw [← hdk, marker_add_period] at this
    have hk0 : (k : ℤ) ≠ 0 := by exact_mod_cast (by omega : k ≠ 0)
    have h2 : (k : ℤ) * ((marker p s m' : ℤ) - marker p s 0) = 0 := by linarith
    rcases mul_eq_zero.mp h2 with h | h
    · exact absurd h hk0
    · linarith
  have hperM : ∀ j, marker p s (j + m') = marker p s j := by
    intro j
    have := hD j
    rw [hκ] at this
    omega
  have hm'lt : m' < 2 * p * s := by rw [hdk]; nlinarith
  obtain ⟨h', hh' | hh'⟩ := Nat.even_or_odd' m'
  · -- even period
    have a1 := hperM 0
    have a2 := hperM 1
    rw [zero_add, hh', marker_zero, marker_two_mul] at a1
    rw [show 1 + m' = 2 * h' + 1 by omega, marker_two_mul_add_one,
      show marker p s 1 = 1 from m1] at a2
    have hph : p ∣ h' := by
      by_contra hn; simp [hn] at a1
    have hsh : s ∣ h' := by
      by_contra hn; simp [hn] at a2
    have hpsh : p * s ∣ h' := Nat.Coprime.mul_dvd_of_dvd_of_dvd hps hph hsh
    have hh'pos : 0 < h' := by omega
    have := Nat.le_of_dvd hh'pos hpsh
    have h2ps : 2 * p * s = 2 * (p * s) := by ring
    omega
  · -- odd period
    have a1 := hperM 0
    have a2 := hperM (2 * p)
    rw [zero_add, hh', marker_zero, marker_two_mul_add_one] at a1
    rw [show 2 * p + m' = 2 * (p + h') + 1 by omega, marker_two_mul_add_one,
      marker_two_mul] at a2
    have hsh : s ∣ h' := by
      by_contra hn; simp [hn] at a1
    have hsph : s ∣ p + h' := by
      by_contra hn; simp [hn] at a2
    have hsp : s ∣ p := (Nat.dvd_add_left hsh).mp hsph
    have : s ∣ Nat.gcd p s := Nat.dvd_gcd hsp (dvd_refl s)
    rw [hps] at this
    have := Nat.le_of_dvd one_pos this
    omega


/-! ## Assembly -/

theorem decGaps_pos (f : List ℕ) (hf : ∀ g ∈ f, 0 < g) (l p s : ℕ) (hl : 2 ≤ l) :
    ∀ x ∈ decGaps f l p s, 0 < x := by
  intro x hx
  unfold decGaps at hx
  obtain ⟨j, -, hj⟩ := List.mem_flatMap.mp hx
  have h1 := marker_le p s j
  have h2 := marker_le p s (j + 1)
  rcases List.mem_append.mp hj with h | h
  · exact hf x h
  · rw [List.mem_singleton] at h
    omega

theorem decWord_primitive (f : List ℕ) (hf : ∀ g ∈ f, 0 < g) (l p s : ℕ) (hl : 2 ≤ l)
    (hp : 2 ≤ p) (hs : 2 ≤ s) (hps : Nat.Coprime p s) : Primitive (decWord f l p s) := by
  intro u k hk h
  have hne : decGaps f l p s ≠ [] := by
    intro h0
    have := length_decGaps f l p s
    rw [h0] at this
    simp at this
    omega
  obtain ⟨v, -, hv⟩ := power_lift (decGaps f l p s) (decGaps_pos f hf l p s hl) hne u k (by omega) h
  exact decGaps_primitive f l p s hl hp hs hps v k hk hv

theorem two_mul_rho_W (f : List ℕ) (hf : ∀ g ∈ f, 0 < g) (l p s : ℕ) (hl : 2 ≤ l)
    (hp : 0 < p) (hs : 0 < s) :
    2 * rhoBin (decWord f l p s) =
      cc f * (geomV ((2 : ℤ) ^ baseSum f l) ((3 : ℤ) ^ baseLen f l) (2 * p * s) +
        ((3 : ℤ) ^ baseLen f l) ^ (2 * p - 1) *
          geomU ((2 : ℤ) ^ baseSum f l) ((3 : ℤ) ^ baseLen f l) (2 * p) s +
        (2 : ℤ) ^ baseSum f l * ((3 : ℤ) ^ baseLen f l) ^ (2 * s - 2) *
          geomU ((2 : ℤ) ^ baseSum f l) ((3 : ℤ) ^ baseLen f l) (2 * s) p) := by
  rw [decWord_eq, two_mul_prefW_rho f hf l p s hl]
  congr 1
  have h1 := markerSum_eq ((2 : ℤ) ^ baseSum f l) ((3 : ℤ) ^ baseLen f l) p s hp hs
  unfold geomV geomU
  rw [add_assoc, ← h1, ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun i _ => ?_
  ring

theorem cc_lt (f : List ℕ) (hf : ∀ g ∈ f, 0 < g) (l : ℕ) (hl : 2 ≤ l) :
    cc f < 3 ^ baseLen f l * 2 ^ baseSum f l := by
  have hpos : ∀ x ∈ f ++ [l], 0 < x := by
    intro x hx
    simp only [List.mem_append, List.mem_singleton] at hx
    rcases hx with hx | hx
    · exact hf x hx
    · omega
  have h := rhoBin_lt (gapWord (f ++ [l]))
  rw [rhoBin_gapWord_snoc f hf l, count_gapWord, length_gapWord _ hpos] at h
  exact h

theorem lcm_lt_pow (X Y p s : ℕ) (hXY : Y < X) (hYpos : 0 < Y) (hp : 0 < p) (hs : 0 < s) :
    Nat.lcm (dif X Y (2 * p)) (dif X Y (2 * s)) < X ^ (2 * p + 2 * s) := by
  have hApos : 0 < dif X Y (2 * p) := dif_pos' X Y _ hXY (by omega)
  have hBpos : 0 < dif X Y (2 * s) := dif_pos' X Y _ hXY (by omega)
  have h1 : Nat.lcm (dif X Y (2 * p)) (dif X Y (2 * s)) ≤ dif X Y (2 * p) * dif X Y (2 * s) :=
    Nat.le_of_dvd (Nat.mul_pos hApos hBpos)
      (Nat.lcm_dvd (dvd_mul_right _ _) (dvd_mul_left _ _))
  have h2 : dif X Y (2 * p) < X ^ (2 * p) := by
    have := Nat.pow_pos (n := 2 * p) hYpos
    have := Nat.pow_pos (n := 2 * p) (by omega : 0 < X)
    unfold dif; omega
  have h3 : dif X Y (2 * s) < X ^ (2 * s) := by
    have := Nat.pow_pos (n := 2 * s) hYpos
    have := Nat.pow_pos (n := 2 * s) (by omega : 0 < X)
    unfold dif; omega
  calc _ ≤ _ := h1
    _ < X ^ (2 * p) * X ^ (2 * s) := Nat.mul_lt_mul'' h2 h3
    _ = X ^ (2 * p + 2 * s) := (pow_add _ _ _).symm


theorem count_take_le (u : List Bool) (t : ℕ) : (u.take t).count true ≤ u.count true := by
  conv_rhs => rw [← List.take_append_drop t u]
  rw [List.count_append]
  omega

theorem prefix_bound (f : List ℕ) (l p s : ℕ) (x0 M : ℚ) (hx0pos : 0 < x0) (hM0 : 0 ≤ M)
    (d : ℕ) (hM : ∀ j ≤ d, runW (prefW f l p s j) x0 ≤ M) :
    ∀ j ≤ d, ∀ i ≤ (prefW f l p s j).length,
      runW ((prefW f l p s j).take i) x0 ≤ 3 ^ baseLen f l * (M + 1) := by
  have h3 : (1 : ℚ) ≤ 3 ^ baseLen f l := one_le_pow₀ (by norm_num)
  intro j
  induction j with
  | zero =>
    intro _ i hi
    rw [prefW_zero] at hi ⊢
    have : i = 0 := by simpa using hi
    subst this
    have := hM 0 (Nat.zero_le _)
    rw [prefW_zero] at this
    simp only [List.take_nil, runW] at this ⊢
    nlinarith
  | succ j ih =>
    intro hj i hi
    rw [prefW_succ] at hi ⊢
    rw [List.length_append] at hi
    by_cases hij : i ≤ (prefW f l p s j).length
    · rw [List.take_append_of_le_length hij]
      exact ih (by omega) i hij
    · have hij' : (prefW f l p s j).length ≤ i := by omega
      rw [List.take_append, List.take_of_length_le hij', runW_append]
      have hej := hM j (by omega)
      have hejpos : 0 < runW (prefW f l p s j) x0 := runW_pos _ _ hx0pos
      have h4 := runW_le ((blk f l p s j).take (i - (prefW f l p s j).length))
        (runW (prefW f l p s j) x0) hejpos.le
      have h5 := count_take_le (blk f l p s j) (i - (prefW f l p s j).length)
      rw [blk_count] at h5
      have h6 : (3 : ℚ) ^ ((blk f l p s j).take (i - (prefW f l p s j).length)).count true ≤
          3 ^ baseLen f l := pow_le_pow_right₀ (by norm_num) h5
      calc _ ≤ _ := h4
        _ ≤ 3 ^ baseLen f l * (M + 1) := by
          apply mul_le_mul h6 (by linarith) (by linarith) (by positivity)


theorem dif_odd (X Y d : ℕ) (hXY : Y < X) (hX : Even X) (hY : Odd Y) (hd : d ≠ 0) :
    Odd (dif X Y d) := by
  have hle : Y ^ d ≤ X ^ d := Nat.pow_le_pow_left hXY.le _
  unfold dif
  rw [Nat.odd_sub hle]
  constructor
  · intro h
    exact absurd (hX.pow_of_ne_zero hd) (Nat.not_even_iff_odd.mpr h)
  · intro h
    exact absurd (hY.pow) (Nat.not_odd_iff_even.mpr h)

set_option maxHeartbeats 1600000 in
theorem family_holds (f : List ℕ) (hf : ∀ g ∈ f, 0 < g) (l : ℕ) (hl : 2 ≤ l)
    (hXY : 3 ^ baseLen f l < 2 ^ baseSum f l) (p s : ℕ) (hp : 2 ≤ p) (hs : 2 ≤ s)
    (hps : Nat.Coprime p s) :
    family f l p s (3 ^ baseLen f l * (2 * (cc f).toNat + 1)) := by
  have hapos : 2 ≤ baseSum f l := by rw [baseSum_eq]; omega
  have hd0 : 0 < 2 * p * s := by positivity
  have hX : Even (2 ^ baseSum f l) := (Nat.even_pow.mpr ⟨even_two, by omega⟩)
  have hY : Odd (3 ^ baseLen f l) := Odd.pow (by decide)
  have hcop : Nat.Coprime (2 ^ baseSum f l) (3 ^ baseLen f l) :=
    Nat.Coprime.pow _ _ (by norm_num)
  have hYpos : 0 < 3 ^ baseLen f l := hY.pos
  have hWlen : (decWord f l p s).length = baseSum f l * (2 * p * s) := by
    have := prefW_length f hf l p s hl (2 * p * s)
    rw [marker_d, ← decWord_eq] at this
    omega
  have hWcnt : (decWord f l p s).count true = baseLen f l * (2 * p * s) := by
    rw [decWord_eq, prefW_count]
  have hcpos := cc_pos f
  have hcX : cc f < ((2 ^ baseSum f l : ℕ) : ℤ) ^ 2 := by
    have h1 := cc_lt f hf l hl
    have h2 : (3 : ℤ) ^ baseLen f l < 2 ^ baseSum f l := by exact_mod_cast hXY
    have h3 : (0 : ℤ) < 2 ^ baseSum f l := by positivity
    push_cast
    nlinarith
  obtain ⟨hLF, hGρ, hbd, hqL, hq1⟩ := arith_main (2 ^ baseSum f l) (3 ^ baseLen f l) p s hXY hcop hX hY
    hps hp hs (cc f) (rhoBin (decWord f l p s)) hcpos hcX
    (by have := two_mul_rho_W f hf l p s hl (by omega) (by omega); push_cast; exact this)
  have hFpos : 0 < powDiff f l (2 * p * s) := dif_pos' _ _ _ hXY hd0
  have hFodd : Odd (powDiff f l (2 * p * s)) := dif_odd _ _ _ hXY hX hY hd0.ne'
  have hF : ((powDiff f l (2 * p * s) : ℕ) : ℚ) =
      2 ^ (decWord f l p s).length - 3 ^ (decWord f l p s).count true := by
    rw [hWlen, hWcnt]
    unfold powDiff
    rw [Nat.cast_sub (Nat.pow_le_pow_left hXY.le _)]
    push_cast
    rw [← pow_mul, ← pow_mul]
  have hF0 : ((powDiff f l (2 * p * s) : ℕ) : ℚ) ≠ 0 := by exact_mod_cast hFpos.ne'
  have hx0 : cycleStart f l p s =
      (rhoBin (decWord f l p s) : ℚ) / (powDiff f l (2 * p * s) : ℚ) := rfl
  have hclose := ratOrbit_closes (decWord f l p s) _ hF hF0 _ hx0
  have hρpos : 0 < rhoBin (decWord f l p s) := rhoBin_pos _ (by rw [hWcnt, baseLen_eq]; positivity)
  have hx0pos : 0 < cycleStart f l p s := by
    rw [hx0]
    exact div_pos (by exact_mod_cast hρpos) (by exact_mod_cast hFpos)
  have hcq : (0 : ℚ) < (cc f : ℚ) := by exact_mod_cast hcpos
  have hWp : decWord f l p s = prefW f l p s (2 * p * s) := decWord_eq f l p s
  have hentr := entrance_bound ((2 : ℚ) ^ baseSum f l) ((3 : ℚ) ^ baseLen f l) (cc f : ℚ)
    (baseSum f l) (2 * p * s) rfl (by exact_mod_cast hXY) (by positivity) hd0 hcq
    (fun j => runW (prefW f l p s j) (cycleStart f l p s)) (marker p s)
    (fun j => (blk f l p s j).length) (marker_le p s)
    (by
      intro j _
      rw [prefW_succ, runW_append, runW_eq, blk_count, blk_rho f hf]
      exact div_mul_cancel₀ _ (by positivity))
    (fun j _ => blk_length f hf l p s j hl) (marker_zero p s) (marker_d p s)
    (by
      rw [prefW_zero, ← hWp]
      have h1 := ratOrbit_eq (decWord f l p s) (cycleStart f l p s) _ le_rfl
      rw [List.take_length] at h1
      rw [← h1, hclose]
      rfl)
  have hM : ∀ j ≤ 2 * p * s, runW (prefW f l p s j) (cycleStart f l p s) ≤ 2 * (cc f : ℚ) := by
    intro j hj
    have h1 := hentr j hj
    have hpos := runW_pos (prefW f l p s j) _ hx0pos
    have h2 : runW (prefW f l p s j) (cycleStart f l p s) ≤
        2 ^ marker p s j * runW (prefW f l p s j) (cycleStart f l p s) :=
      le_mul_of_one_le_left hpos.le (one_le_pow₀ (by norm_num))
    have h3 : 2 * (cc f : ℚ) / ((2 : ℚ) ^ baseSum f l - 3 ^ baseLen f l) ≤ 2 * cc f :=
      div_le_self (by positivity) (by
        have : (3 : ℚ) ^ baseLen f l + 1 ≤ 2 ^ baseSum f l := by exact_mod_cast hXY
        linarith)
    linarith
  have hpb := prefix_bound f l p s (cycleStart f l p s) (2 * (cc f : ℚ)) hx0pos (by positivity)
    (2 * p * s) hM (2 * p * s) le_rfl
  have hstates : ∀ i ≤ (decWord f l p s).length, 0 < ratOrbit (decWord f l p s) (cycleStart f l p s) i ∧
      ratOrbit (decWord f l p s) (cycleStart f l p s) i ≤ 3 ^ baseLen f l * (2 * (cc f : ℚ) + 1) := by
    intro i hi
    rw [ratOrbit_eq _ _ i hi]
    refine ⟨runW_pos _ _ hx0pos, ?_⟩
    rw [hWp] at hi ⊢
    exact hpb i hi
  have hz := zex (decWord f l p s) (powDiff f l (2 * p * s)) hF hFpos hFodd
  have hz' : ∀ i, ∃ z : ℤ, i ≤ (decWord f l p s).length →
      (z : ℚ) = (denomW f l p s : ℚ) * ratOrbit (decWord f l p s) (cycleStart f l p s) i := by
    intro i
    by_cases h : i ≤ (decWord f l p s).length
    · obtain ⟨z, hz⟩ := hz i h
      exact ⟨z, fun _ => hz⟩
    · exact ⟨0, fun h' => absurd h' h⟩
  choose z hzz using hz'
  have hq1' : (1 : ℚ) ≤ (denomW f l p s : ℚ) := by
    have : 1 ≤ denomW f l p s := Rat.den_pos _
    exact_mod_cast this
  have hqlt : (denomW f l p s : ℚ) < (((2 ^ baseSum f l : ℕ) : ℚ)) ^ (2 * p + 2 * s) := by
    have hLpos : 0 < Nat.lcm (dif (2 ^ baseSum f l) (3 ^ baseLen f l) (2 * p))
        (dif (2 ^ baseSum f l) (3 ^ baseLen f l) (2 * s)) :=
      Nat.lcm_pos (dif_pos' _ _ _ hXY (by omega)) (dif_pos' _ _ _ hXY (by omega))
    have h1 := Nat.le_of_dvd hLpos hqL
    have h2 := lcm_lt_pow (2 ^ baseSum f l) (3 ^ baseLen f l) p s hXY hYpos (by omega) (by omega)
    have : denomW f l p s < (2 ^ baseSum f l) ^ (2 * p + 2 * s) := lt_of_le_of_lt h1 h2
    exact_mod_cast this
  have hK : (((3 ^ baseLen f l * (2 * (cc f).toNat + 1) : ℕ)) : ℚ) =
      3 ^ baseLen f l * (2 * (cc f : ℚ) + 1) := by
    have : (((cc f).toNat : ℤ) : ℚ) = (cc f : ℚ) := by rw [Int.toNat_of_nonneg hcpos.le]
    push_cast
    push_cast at this
    rw [this]
  refine ⟨hWlen, hWcnt, decWord_primitive f hf l p s hl hp hs hps, hWcnt.trans (by ring), hq1, hqL,
    hLF, hGρ, hbd, hclose, z, fun i hi => hzz i hi, ?_, ?_⟩
  · intro i hi
    have hpar := zpar (decWord f l p s) (powDiff f l (2 * p * s)) hF hFpos hFodd i hi (z i)
      (hzz i hi.le)
    refine ⟨hpar.symm, ?_⟩
    have h1 := hzz i hi.le
    have h2 := hzz (i + 1) hi
    rw [ratOrbit_succ] at h2
    by_cases ho : Odd (z i)
    · have hw := hpar.mp ho
      rw [if_pos ho]
      rw [hw] at h2
      simp only [step, if_true] at h2
      have : (2 * z (i + 1) : ℚ) = 3 * z i + denomW f l p s := by rw [h2, h1]; ring
      exact_mod_cast this
    · have hw : (decWord f l p s).getD i false = false := by
        cases hh : (decWord f l p s).getD i false
        · rfl
        · exact absurd (hpar.mpr hh) ho
      rw [if_neg ho]
      rw [hw] at h2
      simp only [step, Bool.false_eq_true, if_false] at h2
      have : (2 * z (i + 1) : ℚ) = z i := by rw [h2, h1]; ring
      exact_mod_cast this
  · intro i hi
    obtain ⟨hr0, hr1⟩ := hstates i hi
    have hzi := hzz i hi
    have hzpos : (0 : ℚ) < z i := by rw [hzi]; positivity
    refine ⟨by exact_mod_cast hzpos, ?_⟩
    set K := 3 ^ baseLen f l * (2 * (cc f).toNat + 1) with hKdef
    have hKlt : (K : ℚ) < 2 ^ K := by exact_mod_cast Nat.lt_two_pow_self
    have hXP : (((2 ^ baseSum f l : ℕ) : ℚ)) ^ (2 * p + 2 * s) = 2 ^ (2 * baseSum f l * (p + s)) := by
      push_cast
      rw [← pow_mul]
      congr 1
      ring
    have hXPpos : (0 : ℚ) < (((2 ^ baseSum f l : ℕ) : ℚ)) ^ (2 * p + 2 * s) := by positivity
    have : (z i : ℚ) < 2 ^ (2 * baseSum f l * (p + s) + K) := by
      calc (z i : ℚ) = denomW f l p s * ratOrbit (decWord f l p s) (cycleStart f l p s) i := hzi
        _ < (((2 ^ baseSum f l : ℕ) : ℚ)) ^ (2 * p + 2 * s) *
            ratOrbit (decWord f l p s) (cycleStart f l p s) i := by
          exact mul_lt_mul_of_pos_right hqlt hr0
        _ ≤ (((2 ^ baseSum f l : ℕ) : ℚ)) ^ (2 * p + 2 * s) * (K : ℚ) := by
          rw [hK]
          exact mul_le_mul_of_nonneg_left hr1 hXPpos.le
        _ ≤ (((2 ^ baseSum f l : ℕ) : ℚ)) ^ (2 * p + 2 * s) * 2 ^ K :=
          mul_le_mul_of_nonneg_left hKlt.le hXPpos.le
        _ = 2 ^ (2 * baseSum f l * (p + s) + K) := by rw [hXP, pow_add]
    exact_mod_cast this

/-- The claim `L1143`. -/
theorem claim : statement := by
  intro f l hf hl hXY
  exact ⟨3 ^ baseLen f l * (2 * (cc f).toNat + 1), fun p s hp hs hps =>
    family_holds f hf l hl hXY p s hp hs hps⟩

end Collatz.L1143
