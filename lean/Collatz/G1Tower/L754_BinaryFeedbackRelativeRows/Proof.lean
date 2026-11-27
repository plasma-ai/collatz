/-
Collatz/G1Tower/L754_BinaryFeedbackRelativeRows/Proof.lean -- proof of
claim L754.

Wiki claim: wiki/theory/g1_tower/L754_binary_feedback_relative_rows (see
Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Parameters: `params` records the arithmetic of `h`, `p`, `L`, `M`
  (`h ≥ 49`, `p < h`, `M ≤ 6h - 1`, `deg Q + L < M`, `deg Q ≤ L`).
* The substitution `t = 2z^2`: `spread` (`aeval` at `2X^2`) and its
  even/odd coefficient laws `coeff_even`, `coeff_odd`; `P` and `Q` are
  written through the `t`-polynomials `B`, `D = 1 - t^h B`, the odd part
  `D + t^(h-1)(1-t)` and `(1-t) D` (`pPoly_eq`, `qPoly_eq`), whose
  coefficient values give the constant terms, the exact degrees
  (`p_natDegree`, `q_natDegree`) and the joint height `2^(h+p+1)`
  (`p_height`, `q_height`, `q_height_attained`). Section 2 of the proof.
* Exact identity (Section 1): with the truncated geometric series
  `sPoly` and `aPoly = t^(h-1) + t^(2h-1) B + t^(3h-1) B^2`, the
  polynomial `gPoly` satisfies `Q G - P = t^(4h-1) W` (`key_identity`),
  so `z^(8h-2) ∣ Q G - P` (`g_contact`). Its coefficients are
  `2^n` and `2^n (1 + a_(n+1))` (`g_even`, `g_odd`), with
  `a_m = 1_(m ∈ S)` below `3h` (`a_low`); `coefSeq_vals` reads the
  same values off the transition bits, giving contact `M` (`contact`).
* Taylor ratios: `taylor_eq` identifies the coefficients of `P/Q` with
  those of `G` below `8h - 2`; the coefficients of `B^2` through `j_0`
  (`bsq_lt`, `bsq_top`) give binary `a_m` before `T = 3h + j_0` and
  `a_T = 2` (`a_bin`, `a_top`), hence `taylor_ratio` and `taylor_last`.
* Relative estimates (Section 4): `q_eval_low` gives `Q(q) ≥ 55/64` on
  `0 < q ≤ 1/4`; `q_weighted_le` bounds the weighted absolute sums
  through the `t`-coefficients (`|(1-t)D|_k ≤ 1`, vanishing at `k = 2`),
  giving `N(Q) < 2` (`normN_q`), the radius-`1/7` cone (`tail7_q`) and
  the strict escape bound (`escape`).
* Coprimality (Section 3): no complex common root (`coprime_pq`), from
  `P = (1+z)(1 - B(1))` at `t = 1` and `P = z t^(h-1)(1-t)` at a root of
  `D`, with `B(1) ≥ 2` (`count_ge_two`).
* Rigidity: `contact_cross` (a contact pair of degree `≤ L` has
  `C Q = E P` by the degree count), `q_dvd` (coprimality gives `Q ∣ E`);
  common-factor cancellation preserves `C' Q = E' P`.
* The pole (Section 5): `exists_theta` (intermediate value theorem on
  `D` over `[0,1]`), `theta_integral` (`θ` is a root of the monic
  `t^h B(t) - 1`), and `no_dyadic_power` (a rational algebraic integer is
  an integer, so `θ^r ≠ 2^(-k)`); `exists_rho` gives `ρ = sqrt(θ/2) > 0`,
  a root of `Q` off every `1 - 2^s z^r`, and `not_binomial` excludes the
  binomial-divisor class.
* `claim` composes these.
-/
import Collatz.G1Tower.L754_BinaryFeedbackRelativeRows.Statement

namespace Collatz.L754

open Polynomial

theorem params (M p : ℕ) (hM : 288 ≤ M) (hp1 : 1 ≤ p) (hp : p ≤ pMax M) :
    49 ≤ blockLen M ∧ p < blockLen M ∧ M + 1 ≤ 6 * blockLen M ∧
      2 * (blockLen M + p + 1) + degBound M + 1 ≤ M ∧
      2 * (blockLen M + p + 1) ≤ degBound M := by
  unfold pMax degBound blockLen at *; omega

/-! The substitution `t = 2z^2` -/

/-- The substitution `t ↦ 2z^2` on polynomials in `t`. -/
noncomputable def spread (u : ℤ[X]) : ℤ[X] := aeval tz u

theorem coeff_spread (u : ℤ[X]) (n : ℕ) :
    (spread u).coeff n = if n % 2 = 0 then 2 ^ (n / 2) * u.coeff (n / 2) else 0 := by
  induction u using Polynomial.induction_on' with
  | add p q hp hq =>
    simp only [spread, map_add, coeff_add] at hp hq ⊢
    rw [hp, hq]; split_ifs <;> ring
  | monomial k a =>
    have : spread (monomial k a) = C (a * 2 ^ k) * X ^ (2 * k) := by
      simp only [spread, aeval_monomial, tz, mul_pow, ← pow_mul, eq_intCast]
      simp [mul_comm]; ring
    rw [this, coeff_C_mul_X_pow, coeff_monomial]
    by_cases hn : n = 2 * k
    · subst hn; simp; ring
    · simp only [hn, ↓reduceIte]
      split_ifs with h1 h2 <;> first | rfl | omega

theorem coeff_even (u v : ℤ[X]) (k : ℕ) :
    (spread u + X * spread v).coeff (2 * k) = 2 ^ k * u.coeff k := by
  have hX : (X * spread v).coeff (2 * k) = 0 := by
    rcases k with _ | k
    · simp
    · rw [show 2 * (k + 1) = (2 * k + 1) + 1 by ring, coeff_X_mul, coeff_spread]
      simp only [show ¬ (2 * k + 1) % 2 = 0 by omega, ↓reduceIte]
  rw [coeff_add, hX, add_zero, coeff_spread, show 2 * k % 2 = 0 by omega,
    show 2 * k / 2 = k by omega]
  rfl

theorem coeff_odd (u v : ℤ[X]) (k : ℕ) :
    (spread u + X * spread v).coeff (2 * k + 1) = 2 ^ k * v.coeff k := by
  rw [coeff_add, coeff_X_mul, coeff_spread, coeff_spread]
  have h1 : (2 * k + 1) % 2 = 1 := by omega
  have h2 : 2 * k % 2 = 0 := by omega
  have h3 : 2 * k / 2 = k := by omega
  simp [h1, h2, h3]

/-! Polynomials in `t` -/

/-- `B(t) = ∑_{j ≤ p} e_j t^j` as a polynomial in `t`. -/
noncomputable def bPoly (p : ℕ) (e : ℕ → Bool) : ℤ[X] :=
  ∑ j ∈ Finset.range (p + 1), if e j then X ^ j else 0

/-- `D(t) = 1 - t^h B(t)`. -/
noncomputable def dPoly (h p : ℕ) (e : ℕ → Bool) : ℤ[X] := 1 - X ^ h * bPoly p e

/-- The odd part `D(t) + t^(h-1)(1-t)` of `P`. -/
noncomputable def oPoly (h p : ℕ) (e : ℕ → Bool) : ℤ[X] :=
  dPoly h p e + X ^ (h - 1) * (1 - X)

theorem bAt_eq (p : ℕ) (e : ℕ → Bool) : bAt p e = spread (bPoly p e) := by
  simp [bAt, bPoly, spread, map_sum, apply_ite]

theorem spread_dPoly (h p : ℕ) (e : ℕ → Bool) :
    spread (dPoly h p e) = 1 - tz ^ h * bAt p e := by
  rw [bAt_eq]; simp [spread, dPoly]

theorem qPoly_eq (h p : ℕ) (e : ℕ → Bool) :
    qPoly h p e = spread ((1 - X) * dPoly h p e) + X * spread 0 := by
  have : spread ((1 - X) * dPoly h p e) = (1 - tz) * spread (dPoly h p e) := by
    simp [spread]
  rw [this, spread_dPoly, qPoly]; simp [spread]

theorem pPoly_eq (h p : ℕ) (e : ℕ → Bool) :
    pPoly h p e = spread (dPoly h p e) + X * spread (oPoly h p e) := by
  have : spread (oPoly h p e) = spread (dPoly h p e) + tz ^ (h - 1) * (1 - tz) := by
    simp [spread, oPoly]
  rw [this, spread_dPoly, pPoly]; ring

theorem bPoly_coeff (p : ℕ) (e : ℕ → Bool) (j : ℕ) :
    (bPoly p e).coeff j = if j ≤ p then (if e j = true then 1 else 0) else 0 := by
  simp only [bPoly, finsetSum_coeff]
  have hx : ∀ x, (if e x = true then (X : ℤ[X]) ^ x else 0).coeff j =
      if x = j then (if e j = true then 1 else 0) else 0 := by
    intro x
    by_cases hx : x = j
    · subst hx; by_cases he : e x = true <;> simp [he]
    · simp only [hx, ↓reduceIte]
      split_ifs <;> simp [coeff_X_pow, Ne.symm hx]
  simp only [hx, Finset.sum_ite_eq', Finset.mem_range]
  by_cases hj : j ≤ p <;> simp [hj]

theorem dPoly_coeff (h p : ℕ) (e : ℕ → Bool) (hh : 1 ≤ h) (k : ℕ) :
    (dPoly h p e).coeff k =
      if k = 0 then 1 else
        if h ≤ k ∧ k - h ≤ p then (if e (k - h) = true then -1 else 0) else 0 := by
  rw [dPoly, coeff_sub, coeff_one, coeff_X_pow_mul', bPoly_coeff]
  split_ifs <;> omega

theorem oPoly_coeff (h p : ℕ) (e : ℕ → Bool) (hh : 1 ≤ h) (k : ℕ) :
    (oPoly h p e).coeff k =
      (dPoly h p e).coeff k + (if k = h - 1 then 1 else 0) - (if k = h then 1 else 0) := by
  have : (X ^ (h - 1) * (1 - X) : ℤ[X]) = X ^ (h - 1) - X ^ h := by
    obtain ⟨h', rfl⟩ : ∃ h', h = h' + 1 := ⟨h - 1, by omega⟩
    simp only [Nat.add_sub_cancel]; ring
  rw [oPoly, this, coeff_add, coeff_sub, coeff_X_pow, coeff_X_pow]
  ring

theorem qtPoly_coeff (h p : ℕ) (e : ℕ → Bool) (k : ℕ) :
    ((1 - X) * dPoly h p e).coeff k =
      (dPoly h p e).coeff k - (if k = 0 then 0 else (dPoly h p e).coeff (k - 1)) := by
  rw [sub_mul, one_mul, coeff_sub]
  rcases k with _ | k
  · simp
  · rw [coeff_X_mul]; simp

/-! Coefficient values of the `t`-polynomials -/

section values

variable {h p : ℕ} {e : ℕ → Bool}

theorem d_zero (hh : 1 ≤ h) : (dPoly h p e).coeff 0 = 1 := by
  rw [dPoly_coeff h p e hh]; simp

theorem d_low (hh : 1 ≤ h) {k : ℕ} (hk0 : 0 < k) (hkh : k < h) : (dPoly h p e).coeff k = 0 := by
  rw [dPoly_coeff h p e hh]; split_ifs <;> first | rfl | omega

theorem d_high (hh : 1 ≤ h) {k : ℕ} (hk : h + p < k) : (dPoly h p e).coeff k = 0 := by
  rw [dPoly_coeff h p e hh]; split_ifs <;> first | rfl | omega

theorem d_top (hh : 1 ≤ h) (hep : e p = true) : (dPoly h p e).coeff (h + p) = -1 := by
  rw [dPoly_coeff h p e hh]
  simp [hep]; omega

theorem d_range (hh : 1 ≤ h) {k : ℕ} (hk : 1 ≤ k) :
    -1 ≤ (dPoly h p e).coeff k ∧ (dPoly h p e).coeff k ≤ 0 := by
  rw [dPoly_coeff h p e hh]; split_ifs <;> omega

theorem d_abs (hh : 1 ≤ h) (k : ℕ) : |(dPoly h p e).coeff k| ≤ 1 := by
  rw [dPoly_coeff h p e hh]; split_ifs <;> norm_num

theorem o_abs (hh : 1 ≤ h) (k : ℕ) : |(oPoly h p e).coeff k| ≤ 2 := by
  rw [oPoly_coeff h p e hh]
  have := d_abs (p := p) (e := e) hh k
  rw [abs_le] at this ⊢
  split_ifs <;> constructor <;> omega

theorem o_high (hh : 1 ≤ h) {k : ℕ} (hk : h + p < k) : (oPoly h p e).coeff k = 0 := by
  rw [oPoly_coeff h p e hh, d_high hh hk]
  split_ifs <;> omega

theorem o_top (hh : 1 ≤ h) (hp1 : 1 ≤ p) (hep : e p = true) :
    (oPoly h p e).coeff (h + p) = -1 := by
  rw [oPoly_coeff h p e hh, d_top hh hep]
  split_ifs <;> omega

theorem qt_zero (hh : 1 ≤ h) : ((1 - X) * dPoly h p e).coeff 0 = 1 := by
  rw [qtPoly_coeff, d_zero hh]; simp

theorem qt_one (hh : 2 ≤ h) : ((1 - X) * dPoly h p e).coeff 1 = -1 := by
  rw [qtPoly_coeff, d_low (by omega) (by omega) (by omega)]
  simp [d_zero (p := p) (e := e) (by omega : 1 ≤ h)]

theorem qt_two (hh : 3 ≤ h) : ((1 - X) * dPoly h p e).coeff 2 = 0 := by
  rw [qtPoly_coeff, d_low (by omega) (by omega) (by omega)]
  simp [d_low (p := p) (e := e) (by omega : 1 ≤ h) (by omega : 0 < 1) (by omega : 1 < h)]

theorem qt_abs (hh : 2 ≤ h) (k : ℕ) : |((1 - X) * dPoly h p e).coeff k| ≤ 1 := by
  rcases k with _ | _ | k
  · rw [qt_zero (by omega)]; norm_num
  · rw [qt_one hh]; norm_num
  · rw [qtPoly_coeff]
    have h1 := d_range (p := p) (e := e) (by omega : 1 ≤ h) (by omega : 1 ≤ k + 1 + 1)
    have h2 := d_range (p := p) (e := e) (by omega : 1 ≤ h) (by omega : 1 ≤ k + 1)
    simp only [show k + 1 + 1 - 1 = k + 1 by omega, show ¬ (k + 1 + 1 = 0) by omega,
      ↓reduceIte]
    rw [abs_le]; constructor <;> omega

theorem qt_high (hh : 1 ≤ h) {k : ℕ} (hk : h + p + 1 < k) :
    ((1 - X) * dPoly h p e).coeff k = 0 := by
  rw [qtPoly_coeff, d_high hh (by omega), d_high hh (by omega : h + p < k - 1)]
  simp

theorem qt_top (hh : 1 ≤ h) (hep : e p = true) :
    ((1 - X) * dPoly h p e).coeff (h + p + 1) = 1 := by
  rw [qtPoly_coeff, d_high hh (by omega), Nat.add_sub_cancel, d_top hh hep]
  simp

end values

/-! The row in `z`: coefficients, degrees, height -/

section row

variable {h p : ℕ} {e : ℕ → Bool}

theorem p_even (k : ℕ) : (pPoly h p e).coeff (2 * k) = 2 ^ k * (dPoly h p e).coeff k := by
  rw [pPoly_eq, coeff_even]

theorem p_odd (k : ℕ) : (pPoly h p e).coeff (2 * k + 1) = 2 ^ k * (oPoly h p e).coeff k := by
  rw [pPoly_eq, coeff_odd]

theorem q_even (k : ℕ) :
    (qPoly h p e).coeff (2 * k) = 2 ^ k * ((1 - X) * dPoly h p e).coeff k := by
  rw [qPoly_eq, coeff_even]

theorem q_odd (k : ℕ) : (qPoly h p e).coeff (2 * k + 1) = 0 := by
  rw [qPoly_eq, coeff_odd]; simp

theorem p_coeff_zero (hh : 1 ≤ h) : (pPoly h p e).coeff 0 = 1 := by
  have := p_even (h := h) (p := p) (e := e) 0
  rw [mul_zero] at this
  rw [this, d_zero hh]; simp

theorem q_coeff_zero (hh : 1 ≤ h) : (qPoly h p e).coeff 0 = 1 := by
  have := q_even (h := h) (p := p) (e := e) 0
  rw [mul_zero] at this
  rw [this, qt_zero hh]; simp

theorem p_natDegree (hh : 1 ≤ h) (hp1 : 1 ≤ p) (hep : e p = true) :
    (pPoly h p e).natDegree = 2 * (h + p) + 1 := by
  apply natDegree_eq_of_le_of_coeff_ne_zero
  · rw [natDegree_le_iff_coeff_eq_zero]
    intro N hN
    obtain ⟨k, rfl | rfl⟩ := Nat.even_or_odd' N
    · rw [p_even, d_high hh (by omega), mul_zero]
    · rw [p_odd, o_high hh (by omega), mul_zero]
  · rw [p_odd, o_top hh hp1 hep]; simp

theorem q_natDegree (hh : 1 ≤ h) (hep : e p = true) :
    (qPoly h p e).natDegree = 2 * (h + p + 1) := by
  apply natDegree_eq_of_le_of_coeff_ne_zero
  · rw [natDegree_le_iff_coeff_eq_zero]
    intro N hN
    obtain ⟨k, rfl | rfl⟩ := Nat.even_or_odd' N
    · rw [q_even, qt_high hh (by omega), mul_zero]
    · rw [q_odd]
  · rw [q_even, qt_top hh hep]; simp

theorem pow_mul_abs_le {k m : ℕ} {c a : ℤ} (hc : |c| ≤ a) (hk : c ≠ 0 → k ≤ m) :
    |2 ^ k * c| ≤ 2 ^ m * a := by
  have ha : 0 ≤ a := le_trans (abs_nonneg _) hc
  by_cases h0 : c = 0
  · simp only [h0, mul_zero, abs_zero]; positivity
  · rw [abs_mul, abs_pow, abs_two]
    have := pow_le_pow_right₀ (by norm_num : (1 : ℤ) ≤ 2) (hk h0)
    exact mul_le_mul this hc (abs_nonneg _) (by positivity)

theorem p_height (hh : 1 ≤ h) (k : ℕ) : |(pPoly h p e).coeff k| ≤ 2 ^ (h + p + 1) := by
  obtain ⟨k, rfl | rfl⟩ := Nat.even_or_odd' k
  · rw [p_even]
    have := pow_mul_abs_le (k := k) (m := h + p + 1) (d_abs (p := p) (e := e) hh k) (fun hc => by
      by_contra hk; exact hc (d_high hh (by omega)))
    simpa using this
  · rw [p_odd]
    have := pow_mul_abs_le (k := k) (m := h + p) (o_abs (p := p) (e := e) hh k) (fun hc => by
      by_contra hk; exact hc (o_high hh (by omega)))
    rwa [← pow_succ] at this

theorem q_height (hh : 2 ≤ h) (k : ℕ) : |(qPoly h p e).coeff k| ≤ 2 ^ (h + p + 1) := by
  obtain ⟨k, rfl | rfl⟩ := Nat.even_or_odd' k
  · rw [q_even]
    have := pow_mul_abs_le (k := k) (m := h + p + 1) (qt_abs (p := p) (e := e) hh k) (fun hc => by
      by_contra hk; exact hc (qt_high (by omega) (by omega)))
    simpa using this
  · rw [q_odd]; simp

theorem q_height_attained (hh : 1 ≤ h) (hep : e p = true) :
    |(qPoly h p e).coeff (2 * (h + p + 1))| = 2 ^ (h + p + 1) := by
  rw [q_even, qt_top hh hep]; simp

end row

/-! The truncated feedback series and the exact identity -/

/-- `∑_{n<4h} t^n`. -/
noncomputable def sPoly (h : ℕ) : ℤ[X] := ∑ n ∈ Finset.range (4 * h), X ^ n

/-- `t^(h-1) + t^(2h-1) B + t^(3h-1) B^2`, the truncation of `A(t)/t`. -/
noncomputable def aPoly (h p : ℕ) (e : ℕ → Bool) : ℤ[X] :=
  X ^ (h - 1) + X ^ (2 * h - 1) * bPoly p e + X ^ (3 * h - 1) * bPoly p e ^ 2

/-- The truncated series `F = (1+z)/(1-t) + (z/t) A(t)`. -/
noncomputable def gPoly (h p : ℕ) (e : ℕ → Bool) : ℤ[X] :=
  spread (sPoly h) + X * spread (sPoly h + aPoly h p e)

section series

variable {h p : ℕ} {e : ℕ → Bool}

theorem key_identity (hh : 1 ≤ h) :
    qPoly h p e * gPoly h p e - pPoly h p e =
      tz ^ (4 * h - 1) *
        (-((1 + X) * (1 - tz ^ h * bAt p e) * tz) - X * (1 - tz) * bAt p e ^ 3) := by
  have hS : (1 - tz) * spread (sPoly h) = 1 - tz ^ (4 * h) := by
    have : spread (sPoly h) = ∑ n ∈ Finset.range (4 * h), tz ^ n := by
      simp [spread, sPoly, map_sum]
    rw [this, mul_neg_geom_sum]
  have hA : spread (aPoly h p e) =
      tz ^ (h - 1) + tz ^ (2 * h - 1) * bAt p e + tz ^ (3 * h - 1) * bAt p e ^ 2 := by
    rw [bAt_eq]; simp [spread, aPoly]
  have hG : gPoly h p e = (1 + X) * spread (sPoly h) + X * spread (aPoly h p e) := by
    simp only [gPoly, spread, map_add]; ring
  rw [hG, hA, qPoly, pPoly]
  generalize spread (sPoly h) = S at hS ⊢
  obtain ⟨h', rfl⟩ : ∃ h', h = h' + 1 := ⟨h - 1, by omega⟩
  simp only [show h' + 1 - 1 = h' by omega, show 2 * (h' + 1) - 1 = 2 * h' + 1 by omega,
    show 3 * (h' + 1) - 1 = 3 * h' + 2 by omega, show 4 * (h' + 1) - 1 = 4 * h' + 3 by omega]
  linear_combination (1 + X) * (1 - tz ^ (h' + 1) * bAt p e) * hS

theorem g_contact (hh : 1 ≤ h) :
    X ^ (8 * h - 2) ∣ qPoly h p e * gPoly h p e - pPoly h p e := by
  rw [key_identity hh]
  have : tz ^ (4 * h - 1) = 2 ^ (4 * h - 1) * X ^ (8 * h - 2) := by
    rw [tz, mul_pow, ← pow_mul]; congr 2; omega
  rw [this]
  exact dvd_mul_of_dvd_left (dvd_mul_left _ _) _

theorem sPoly_coeff (k : ℕ) : (sPoly h).coeff k = if k < 4 * h then 1 else 0 := by
  simp [sPoly, finsetSum_coeff, coeff_X_pow]

theorem aPoly_coeff (k : ℕ) :
    (aPoly h p e).coeff k =
      (if k = h - 1 then 1 else 0) +
        (if 2 * h - 1 ≤ k then (bPoly p e).coeff (k - (2 * h - 1)) else 0) +
        (if 3 * h - 1 ≤ k then (bPoly p e ^ 2).coeff (k - (3 * h - 1)) else 0) := by
  rw [aPoly, coeff_add, coeff_add, coeff_X_pow, coeff_X_pow_mul', coeff_X_pow_mul']

theorem g_even (k : ℕ) : (gPoly h p e).coeff (2 * k) = 2 ^ k * (sPoly h).coeff k := by
  rw [gPoly, coeff_even]

theorem g_odd (k : ℕ) :
    (gPoly h p e).coeff (2 * k + 1) = 2 ^ k * ((sPoly h).coeff k + (aPoly h p e).coeff k) := by
  rw [gPoly, coeff_odd, coeff_add]

theorem mem_setS {m : ℕ} (hm : m ≠ h) :
    m ∈ setS h p e ↔ 2 * h ≤ m ∧ m - 2 * h ≤ p ∧ e (m - 2 * h) = true := by
  simp only [setS, Set.mem_union, Set.mem_singleton_iff, hm, false_or, Set.mem_ofPred_eq]
  constructor
  · rintro ⟨j, hj, hej, rfl⟩
    refine ⟨by omega, by omega, ?_⟩
    rwa [show 2 * h + j - 2 * h = j by omega]
  · rintro ⟨h1, h2, h3⟩
    exact ⟨m - 2 * h, h2, h3, by omega⟩

theorem indS_eq (m : ℕ) :
    (indS h p e m : ℤ) =
      if m = h then 1 else
        if 2 * h ≤ m ∧ m - 2 * h ≤ p then (if e (m - 2 * h) = true then 1 else 0) else 0 := by
  unfold indS
  by_cases hm : m = h
  · subst hm
    have : m ∈ setS m p e := by simp [setS]
    simp [this]
  · simp only [mem_setS hm, hm, ↓reduceIte]
    split_ifs <;> simp_all

theorem indS_le (m : ℕ) : indS h p e m ≤ 1 := by
  unfold indS; split_ifs <;> omega

theorem a_low (hh : 2 ≤ h) {k : ℕ} (hk : k + 1 < 3 * h) :
    (aPoly h p e).coeff k = indS h p e (k + 1) := by
  rw [aPoly_coeff, bPoly_coeff, indS_eq,
    show k - (2 * h - 1) = k + 1 - 2 * h by omega]
  split_ifs <;> omega

theorem two_pow_bit (b : ℕ) (hb : b ≤ 1) :
    (2 : ℤ) ^ b = 1 + b ∧ (2 : ℤ) ^ (1 - b) * (1 + b) = 2 := by
  interval_cases b <;> norm_num

theorem coefSeq_vals (n : ℕ) :
    coefSeq h p e (2 * n) = 2 ^ n ∧
      coefSeq h p e (2 * n + 1) = 2 ^ n * (1 + indS h p e (n + 1)) := by
  have hodd : ∀ m,
      coefSeq h p e (2 * m + 1) = 2 ^ indS h p e (m + 1) * coefSeq h p e (2 * m) := by
    intro m
    simp only [coefSeq, bit, show 2 * m % 2 = 0 by omega, show 2 * m / 2 = m by omega,
      ↓reduceIte]
  have hbit := fun m => two_pow_bit (indS h p e m) (indS_le m)
  induction n with
  | zero =>
    refine ⟨rfl, ?_⟩
    rw [hodd, (hbit 1).1]; simp [coefSeq]
  | succ n ih =>
    have heven : coefSeq h p e (2 * (n + 1)) = 2 ^ n * 2 := by
      have e1 : coefSeq h p e ((2 * n + 1) + 1) =
          2 ^ bit h p e (2 * n + 1) * coefSeq h p e (2 * n + 1) := rfl
      rw [show 2 * (n + 1) = (2 * n + 1) + 1 by ring, e1, ih.2]
      simp only [bit, show (2 * n + 1) % 2 = 1 by omega,
        show (2 * n + 1) / 2 = n by omega, one_ne_zero, ↓reduceIte]
      rw [mul_left_comm, (hbit (n + 1)).2]
    refine ⟨by rw [heven, pow_succ], ?_⟩
    rw [hodd, heven, (hbit (n + 1 + 1)).1, pow_succ]
    ring

theorem hPoly_coeff (M d : ℕ) :
    (hPoly M h p e).coeff d = if d < M then coefSeq h p e d else 0 := by
  simp [hPoly, finsetSum_coeff]

theorem h_contact (hh : 2 ≤ h) {M : ℕ} (hM : M + 1 ≤ 6 * h) :
    X ^ M ∣ hPoly M h p e - gPoly h p e := by
  rw [X_pow_dvd_iff]
  intro d hd
  rw [coeff_sub, hPoly_coeff, sub_eq_zero]
  simp only [hd, ↓reduceIte]
  obtain ⟨k, rfl | rfl⟩ := Nat.even_or_odd' d
  · rw [(coefSeq_vals k).1, g_even, sPoly_coeff]
    simp only [show k < 4 * h by omega, ↓reduceIte, mul_one]
  · rw [(coefSeq_vals k).2, g_odd, sPoly_coeff, a_low hh (by omega)]
    simp only [show k < 4 * h by omega, ↓reduceIte]

theorem contact (hh : 2 ≤ h) {M : ℕ} (hM : M + 1 ≤ 6 * h) :
    X ^ M ∣ qPoly h p e * hPoly M h p e - pPoly h p e := by
  have : qPoly h p e * hPoly M h p e - pPoly h p e =
      qPoly h p e * (hPoly M h p e - gPoly h p e) + (qPoly h p e * gPoly h p e - pPoly h p e) := by
    ring
  rw [this]
  exact dvd_add (dvd_mul_of_dvd_right (h_contact hh hM) _)
    ((pow_dvd_pow X (by omega : M ≤ 8 * h - 2)).trans (g_contact (by omega)))

theorem taylor_eq (hh : 2 ≤ h) {n : ℕ} (hn : n < 8 * h - 2) :
    taylorCoeff (pPoly h p e) (qPoly h p e) n = (gPoly h p e).coeff n := by
  obtain ⟨R, hR⟩ := g_contact (h := h) (p := p) (e := e) (by omega)
  have hq0 :
      PowerSeries.constantCoeff ((ratPoly (qPoly h p e) : ℚ[X]) : PowerSeries ℚ) ≠ 0 := by
    rw [← PowerSeries.coeff_zero_eq_constantCoeff_apply, Polynomial.coeff_coe]
    simp [ratPoly, coeff_map, q_coeff_zero (p := p) (e := e) (by omega : 1 ≤ h)]
  have hinv := PowerSeries.mul_inv_cancel _ hq0
  have hP : ((ratPoly (pPoly h p e) : ℚ[X]) : PowerSeries ℚ) =
      ((ratPoly (qPoly h p e) : ℚ[X]) : PowerSeries ℚ) *
          ((ratPoly (gPoly h p e) : ℚ[X]) : PowerSeries ℚ) -
        PowerSeries.X ^ (8 * h - 2) * ((ratPoly R : ℚ[X]) : PowerSeries ℚ) := by
    have : pPoly h p e = qPoly h p e * gPoly h p e - X ^ (8 * h - 2) * R := by
      rw [← hR]; ring
    rw [this]
    simp [ratPoly, Polynomial.map_sub, Polynomial.map_mul, Polynomial.coe_sub,
      Polynomial.coe_mul]
  unfold taylorCoeff
  rw [hP, sub_mul, mul_comm ((ratPoly (qPoly h p e) : ℚ[X]) : PowerSeries ℚ), mul_assoc, hinv,
    mul_one, mul_assoc, map_sub, PowerSeries.coeff_X_pow_mul', Polynomial.coeff_coe]
  simp [ratPoly, coeff_map, show ¬ 8 * h - 2 ≤ n by omega]

end series

/-! The feedback block and the first nonbinary coefficient -/

section feedback

variable {h p : ℕ} {e : ℕ → Bool} {j₀ : ℕ}

theorem b_coeff_le (he0 : e 0 = true) (hej : e j₀ = true)
    (hlow : ∀ j, 0 < j → j < j₀ → e j = false) (hjp : j₀ ≤ p) {k : ℕ}
    (hk : k ≤ j₀) :
    (bPoly p e).coeff k = if k = 0 ∨ k = j₀ then 1 else 0 := by
  rw [bPoly_coeff]
  rcases Nat.eq_zero_or_pos k with rfl | hk0
  · simp [he0]
  · rcases lt_or_eq_of_le hk with hlt | rfl
    · simp [show k ≤ p by omega, hlow k hk0 hlt, show k ≠ 0 by omega, show k ≠ j₀ by omega]
    · simp [hjp, hej]

theorem bsq_lt (he0 : e 0 = true) (hej : e j₀ = true)
    (hlow : ∀ j, 0 < j → j < j₀ → e j = false) (hjp : j₀ ≤ p) {i : ℕ}
    (hi : i < j₀) :
    (bPoly p e ^ 2).coeff i = if i = 0 then 1 else 0 := by
  have hb := fun k (hk : k ≤ j₀) => b_coeff_le he0 hej hlow hjp hk
  rw [pow_two, coeff_mul, Finset.Nat.sum_antidiagonal_eq_sum_range_succ_mk]
  rcases Nat.eq_zero_or_pos i with rfl | hi0
  · simp [hb 0 (by omega)]
  · simp only [show i ≠ 0 by omega, ↓reduceIte]
    apply Finset.sum_eq_zero
    intro k hk
    simp only [Finset.mem_range] at hk
    rw [hb k (by omega), hb (i - k) (by omega)]
    split_ifs <;> omega

theorem bsq_top (he0 : e 0 = true) (hj0 : 0 < j₀) (hej : e j₀ = true)
    (hlow : ∀ j, 0 < j → j < j₀ → e j = false) (hjp : j₀ ≤ p) :
    (bPoly p e ^ 2).coeff j₀ = 2 := by
  have hb := fun k (hk : k ≤ j₀) => b_coeff_le he0 hej hlow hjp hk
  rw [pow_two, coeff_mul, Finset.Nat.sum_antidiagonal_eq_sum_range_succ_mk]
  obtain ⟨m, rfl⟩ : ∃ m, j₀ = m + 1 := ⟨j₀ - 1, by omega⟩
  rw [Finset.sum_range_succ, Finset.sum_range_succ']
  have hmid : ∑ k ∈ Finset.range m,
      (bPoly p e).coeff (k + 1) * (bPoly p e).coeff (m + 1 - (k + 1)) = 0 := by
    apply Finset.sum_eq_zero
    intro k hk
    simp only [Finset.mem_range] at hk
    rw [hb (k + 1) (by omega)]
    simp [show k ≠ m by omega]
  rw [hmid, hb 0 (by omega), hb (m + 1) le_rfl, Nat.sub_zero, Nat.sub_self, hb 0 (by omega),
    hb (m + 1) le_rfl]
  simp

theorem a_mid (hph : p < h) {k : ℕ} (hk1 : 3 * h ≤ k + 1) :
    (aPoly h p e).coeff k = (bPoly p e ^ 2).coeff (k + 1 - 3 * h) := by
  rw [aPoly_coeff, bPoly_coeff, show k - (3 * h - 1) = k + 1 - 3 * h by omega]
  simp only [show k ≠ h - 1 by omega, show 3 * h - 1 ≤ k by omega,
    show ¬ (k - (2 * h - 1) ≤ p) by omega, ↓reduceIte, ite_self]
  ring

theorem a_bin (hh : 2 ≤ h) (hph : p < h) (he0 : e 0 = true) (hej : e j₀ = true)
    (hlow : ∀ j, 0 < j → j < j₀ → e j = false) (hjp : j₀ ≤ p) {k : ℕ}
    (hk : k + 1 < 3 * h + j₀) :
    (aPoly h p e).coeff k = 0 ∨ (aPoly h p e).coeff k = 1 := by
  by_cases hk3 : k + 1 < 3 * h
  · rw [a_low hh hk3]
    have := indS_le (h := h) (p := p) (e := e) (k + 1)
    omega
  · rw [a_mid hph (by omega), bsq_lt he0 hej hlow hjp (by omega)]
    split_ifs <;> simp

theorem a_top (hph : p < h) (he0 : e 0 = true) (hj0 : 0 < j₀) (hej : e j₀ = true)
    (hlow : ∀ j, 0 < j → j < j₀ → e j = false) (hjp : j₀ ≤ p) :
    (aPoly h p e).coeff (3 * h + j₀ - 1) = 2 := by
  rw [a_mid hph (by omega), show 3 * h + j₀ - 1 + 1 - 3 * h = j₀ by omega,
    bsq_top he0 hj0 hej hlow hjp]

theorem taylor_even (hh : 2 ≤ h) {k : ℕ} (hk : k < 4 * h - 1) :
    taylorCoeff (pPoly h p e) (qPoly h p e) (2 * k) = 2 ^ k := by
  rw [taylor_eq hh (by omega), g_even, sPoly_coeff]
  simp [show k < 4 * h by omega]

theorem taylor_odd (hh : 2 ≤ h) {k : ℕ} (hk : k < 4 * h - 1) :
    taylorCoeff (pPoly h p e) (qPoly h p e) (2 * k + 1) =
      2 ^ k * (1 + ((aPoly h p e).coeff k : ℚ)) := by
  rw [taylor_eq hh (by omega), g_odd, sPoly_coeff]
  simp [show k < 4 * h by omega]

theorem taylor_ratio (hh : 2 ≤ h) (hph : p < h) (he0 : e 0 = true) (hej : e j₀ = true)
    (hlow : ∀ j, 0 < j → j < j₀ → e j = false) (hjp : j₀ ≤ p) {n : ℕ}
    (hn : n + 1 < 6 * h + 2 * j₀ - 1) :
    taylorCoeff (pPoly h p e) (qPoly h p e) (n + 1) /
          taylorCoeff (pPoly h p e) (qPoly h p e) n = 1 ∨
      taylorCoeff (pPoly h p e) (qPoly h p e) (n + 1) /
          taylorCoeff (pPoly h p e) (qPoly h p e) n = 2 := by
  obtain ⟨k, rfl | rfl⟩ := Nat.even_or_odd' n
  · rw [taylor_odd hh (by omega), taylor_even hh (by omega)]
    have hpk : (2 : ℚ) ^ k ≠ 0 := by positivity
    rcases a_bin hh hph he0 hej hlow hjp (k := k) (by omega) with ha | ha <;> rw [ha]
    · left; field_simp; norm_num
    · right; field_simp; norm_num
  · rw [show 2 * k + 1 + 1 = 2 * (k + 1) by ring, taylor_even hh (by omega),
      taylor_odd hh (by omega)]
    have hpk : (2 : ℚ) ^ k ≠ 0 := by positivity
    rcases a_bin hh hph he0 hej hlow hjp (k := k) (by omega) with ha | ha <;> rw [ha]
    · right; field_simp; ring
    · left; field_simp; ring

theorem taylor_last (hh : 2 ≤ h) (hph : p < h) (he0 : e 0 = true) (hj0 : 0 < j₀)
    (hej : e j₀ = true) (hlow : ∀ j, 0 < j → j < j₀ → e j = false) (hjp : j₀ ≤ p) :
    taylorCoeff (pPoly h p e) (qPoly h p e) (6 * h + 2 * j₀ - 1) /
        taylorCoeff (pPoly h p e) (qPoly h p e) (6 * h + 2 * j₀ - 1 - 1) = 3 := by
  rw [show 6 * h + 2 * j₀ - 1 = 2 * (3 * h + j₀ - 1) + 1 by omega, Nat.add_sub_cancel,
    taylor_odd hh (by omega), taylor_even hh (by omega), a_top hph he0 hj0 hej hlow hjp]
  have hpk : (2 : ℚ) ^ (3 * h + j₀ - 1) ≠ 0 := by positivity
  field_simp; norm_num

end feedback

/-! Evaluations and the relative estimates -/

/-- `B(s) = ∑_{j ≤ p} e_j s^j` evaluated in a commutative ring. -/
def bval {R : Type*} [CommRing R] (p : ℕ) (e : ℕ → Bool) (s : R) : R :=
  ∑ j ∈ Finset.range (p + 1), if e j then s ^ j else 0

section analytic

variable {h p : ℕ} {e : ℕ → Bool}

theorem eval₂_q {R : Type*} [CommRing R] (φ : ℤ →+* R) (x : R) :
    (qPoly h p e).eval₂ φ x =
      (1 - 2 * x ^ 2) * (1 - (2 * x ^ 2) ^ h * bval p e (2 * x ^ 2)) := by
  simp [qPoly, bAt, tz, bval, eval₂_finsetSum, apply_ite, eval₂_pow, eval₂_mul, eval₂_X]

theorem eval₂_p {R : Type*} [CommRing R] (φ : ℤ →+* R) (x : R) :
    (pPoly h p e).eval₂ φ x =
      (1 + x) * (1 - (2 * x ^ 2) ^ h * bval p e (2 * x ^ 2)) +
        x * (2 * x ^ 2) ^ (h - 1) * (1 - 2 * x ^ 2) := by
  simp [pPoly, bAt, tz, bval, eval₂_finsetSum, apply_ite, eval₂_pow, eval₂_mul, eval₂_X]

theorem bval_bounds {s : ℝ} (hs0 : 0 ≤ s) (hs1 : s < 1) :
    0 ≤ bval p e s ∧ (1 - s) * bval p e s ≤ 1 := by
  have h0 : 0 ≤ bval p e s := Finset.sum_nonneg (fun j _ => by split_ifs <;> positivity)
  have h1 : bval p e s ≤ ∑ j ∈ Finset.range (p + 1), s ^ j :=
    Finset.sum_le_sum (fun j _ => by split_ifs <;> first | exact le_rfl | positivity)
  refine ⟨h0, ?_⟩
  calc (1 - s) * bval p e s ≤ (1 - s) * ∑ j ∈ Finset.range (p + 1), s ^ j :=
        mul_le_mul_of_nonneg_left h1 (by linarith)
    _ = 1 - s ^ (p + 1) := mul_neg_geom_sum s (p + 1)
    _ ≤ 1 := by have := pow_nonneg hs0 (p + 1); linarith

theorem q_eval_low (hh : 2 ≤ h) {q : ℝ} (hq0 : 0 < q) (hq : q ≤ 1 / 4) :
    55 / 64 ≤ (realPoly (qPoly h p e)).eval q := by
  rw [realPoly, eval_map, eval₂_q]
  have ht0 : 0 < 2 * q ^ 2 := by positivity
  have ht1 : 2 * q ^ 2 ≤ 1 / 8 := by nlinarith
  generalize 2 * q ^ 2 = t at ht0 ht1 ⊢
  obtain ⟨hb0, hb1⟩ := bval_bounds (p := p) (e := e) ht0.le (by linarith)
  have hth : t ^ h ≤ 1 / 64 := by
    calc t ^ h ≤ t ^ 2 := pow_le_pow_of_le_one ht0.le (by linarith) hh
      _ ≤ (1 / 8) ^ 2 := pow_le_pow_left₀ ht0.le ht1 2
      _ = 1 / 64 := by norm_num
  have hth0 : 0 ≤ t ^ h := pow_nonneg ht0.le h
  have hprod : t ^ h * ((1 - t) * bval p e t) ≤ t ^ h := mul_le_of_le_one_right hth0 hb1
  have e1 : (1 - t) * (1 - t ^ h * bval p e t) = (1 - t) - t ^ h * ((1 - t) * bval p e t) := by
    ring
  rw [e1]; linarith

theorem sum_range_even (f : ℕ → ℝ) (hf : ∀ k, f (2 * k + 1) = 0) (m : ℕ) :
    ∑ n ∈ Finset.range (2 * m + 1), f n = ∑ k ∈ Finset.range (m + 1), f (2 * k) := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [show 2 * (m + 1) + 1 = 2 * m + 1 + 1 + 1 by ring, Finset.sum_range_succ,
      Finset.sum_range_succ, ih, hf m, Finset.sum_range_succ _ (m + 1),
      show 2 * m + 1 + 1 = 2 * (m + 1) by ring]
    ring

theorem tail_bound {y : ℝ} (hy0 : 0 ≤ y) (hy1 : y < 1) (g : ℕ → ℝ)
    (hg : ∀ k, 3 ≤ k → g k ≤ y ^ k) (m : ℕ) :
    ∑ k ∈ Finset.range (m + 3), g k ≤ g 0 + g 1 + g 2 + y ^ 3 / (1 - y) := by
  rw [Finset.sum_range_succ', Finset.sum_range_succ', Finset.sum_range_succ']
  have h1 :
      ∑ k ∈ Finset.range m, g (k + 1 + 1 + 1) ≤ ∑ k ∈ Finset.range m, y ^ 3 * y ^ k :=
    Finset.sum_le_sum (fun k _ => by
      calc g (k + 1 + 1 + 1) ≤ y ^ (k + 1 + 1 + 1) := hg _ (by omega)
        _ = y ^ 3 * y ^ k := by ring)
  have h2 : (1 - y) * ∑ k ∈ Finset.range m, y ^ k = 1 - y ^ m := mul_neg_geom_sum y m
  have h3 : ∑ k ∈ Finset.range m, y ^ k ≤ 1 / (1 - y) := by
    rw [le_div_iff₀ (by linarith)]; nlinarith [pow_nonneg hy0 m]
  rw [← Finset.mul_sum] at h1
  have h4 : y ^ 3 * ∑ k ∈ Finset.range m, y ^ k ≤ y ^ 3 / (1 - y) := by
    calc y ^ 3 * ∑ k ∈ Finset.range m, y ^ k ≤ y ^ 3 * (1 / (1 - y)) :=
          mul_le_mul_of_nonneg_left h3 (pow_nonneg hy0 3)
      _ = y ^ 3 / (1 - y) := by ring
  linarith

theorem realPoly_natDegree (V : ℤ[X]) : (realPoly V).natDegree = V.natDegree :=
  natDegree_map_eq_of_injective (RingHom.injective_int (Int.castRingHom ℝ)) _

/-- The weighted absolute sum of `Q` at radius `1/x` is that of the `t`-coefficients
at `2/x^2`. -/
theorem q_weighted (hh : 1 ≤ h) (hep : e p = true) {x : ℝ} (hx : 0 < x) :
    ∑ j ∈ Finset.range ((realPoly (qPoly h p e)).natDegree + 1),
        |(realPoly (qPoly h p e)).coeff j| / x ^ j =
      ∑ k ∈ Finset.range (h + p + 1 + 1),
        |(((1 - X) * dPoly h p e).coeff k : ℝ)| * (2 / x ^ 2) ^ k := by
  rw [realPoly_natDegree, q_natDegree hh hep,
    sum_range_even _ (fun k => by simp [realPoly, coeff_map, q_odd])]
  apply Finset.sum_congr rfl
  intro k _
  rw [realPoly, coeff_map, q_even, eq_intCast]
  push_cast
  rw [abs_mul, abs_pow, abs_two, div_pow, pow_mul]
  field_simp

theorem q_weighted_le (hh : 3 ≤ h) (hep : e p = true) {x : ℝ} (hx : 0 < x)
    (hy : 2 / x ^ 2 < 1) :
    ∑ j ∈ Finset.range ((realPoly (qPoly h p e)).natDegree + 1),
        |(realPoly (qPoly h p e)).coeff j| / x ^ j ≤
      1 + 2 / x ^ 2 + (2 / x ^ 2) ^ 3 / (1 - 2 / x ^ 2) := by
  rw [q_weighted (by omega) hep hx, show h + p + 1 + 1 = (h + p - 1) + 3 by omega]
  have hy0 : 0 ≤ 2 / x ^ 2 := by positivity
  refine (tail_bound hy0 hy _ (fun k _ => ?_) _).trans (le_of_eq ?_)
  · have := qt_abs (p := p) (e := e) (by omega : 2 ≤ h) k
    have h1 : |(((1 - X) * dPoly h p e).coeff k : ℝ)| ≤ 1 := by exact_mod_cast this
    calc |(((1 - X) * dPoly h p e).coeff k : ℝ)| * (2 / x ^ 2) ^ k ≤ 1 * (2 / x ^ 2) ^ k :=
          mul_le_mul_of_nonneg_right h1 (pow_nonneg hy0 k)
      _ = _ := one_mul _
  · rw [qt_zero (by omega), qt_one (by omega), qt_two hh]
    simp

theorem normN_q (hh : 3 ≤ h) (hep : e p = true) : normN (realPoly (qPoly h p e)) < 2 := by
  have := q_weighted_le (p := p) (e := e) hh hep (by norm_num : (0 : ℝ) < 2) (by norm_num)
  unfold normN
  norm_num at this ⊢
  linarith

theorem tailMass7_eq (V : ℝ[X]) :
    tailMass7 V = ∑ j ∈ Finset.range (V.natDegree + 1), |V.coeff j| / 7 ^ j - |V.coeff 0| := by
  unfold tailMass7
  have : Finset.Icc 1 V.natDegree = Finset.Ico 1 (V.natDegree + 1) := by
    ext x; simp only [Finset.mem_Icc, Finset.mem_Ico]; omega
  rw [this, Finset.sum_Ico_eq_sub _ (by omega : 1 ≤ V.natDegree + 1)]
  simp

theorem tail7_q (hh : 3 ≤ h) (hep : e p = true) :
    tailMass7 (realPoly (qPoly h p e)) < (realPoly (qPoly h p e)).coeff 0 := by
  have := q_weighted_le (p := p) (e := e) hh hep (by norm_num : (0 : ℝ) < 7) (by norm_num)
  have h0 : (realPoly (qPoly h p e)).coeff 0 = 1 := by
    simp [realPoly, coeff_map, q_coeff_zero (p := p) (e := e) (by omega : 1 ≤ h)]
  rw [tailMass7_eq, h0]
  norm_num at this ⊢
  linarith

theorem escape (hh : 3 ≤ h) (hep : e p = true) {M : ℕ} (hM : 4 ≤ M) {q : ℝ} (hq0 : 0 < q)
    (hq : q ≤ 1 / 4) :
    normN (realPoly (qPoly h p e)) * (2 * q) ^ M / (1 - 2 * q) <
      |(realPoly (qPoly h p e)).eval q| := by
  have hQ := q_eval_low (h := h) (p := p) (e := e) (by omega) hq0 hq
  have hN := normN_q (p := p) (e := e) hh hep
  have hN0 : 0 ≤ normN (realPoly (qPoly h p e)) :=
    Finset.sum_nonneg (fun j _ => by positivity)
  have hp0 : 0 ≤ (2 * q) ^ M := by positivity
  have hp1 : (2 * q) ^ M ≤ 1 / 16 := by
    calc (2 * q) ^ M ≤ (2 * q) ^ 4 := pow_le_pow_of_le_one (by positivity) (by linarith) hM
      _ ≤ (1 / 2) ^ 4 := pow_le_pow_left₀ (by positivity) (by linarith) 4
      _ = 1 / 16 := by norm_num
  rw [abs_of_pos (by linarith), div_lt_iff₀ (by linarith)]
  have e1 : normN (realPoly (qPoly h p e)) * (2 * q) ^ M ≤ 2 * (1 / 16) :=
    mul_le_mul hN.le hp1 hp0 (by norm_num)
  have e2 : 55 / 64 * (1 / 2) ≤ (realPoly (qPoly h p e)).eval q * (1 - 2 * q) :=
    mul_le_mul hQ (by linarith) (by norm_num) (by linarith)
  linarith

end analytic

/-! Coprimality -/

section coprime

variable {h p : ℕ} {e : ℕ → Bool}

theorem count_ge_two (hp1 : 1 ≤ p) (he0 : e 0 = true) (hep : e p = true) :
    2 ≤ ∑ j ∈ Finset.range (p + 1), (if e j then 1 else 0 : ℕ) := by
  rw [Finset.sum_range_succ, hep]
  have : (if e 0 then 1 else 0 : ℕ) ≤ ∑ j ∈ Finset.range p, (if e j then 1 else 0 : ℕ) :=
    Finset.single_le_sum (f := fun j => (if e j then 1 else 0 : ℕ)) (fun _ _ => Nat.zero_le _)
      (Finset.mem_range.mpr (by omega))
  rw [he0] at this
  simp only [↓reduceIte] at this ⊢
  omega

theorem bval_one {R : Type*} [CommRing R] :
    bval p e (1 : R) =
      ((∑ j ∈ Finset.range (p + 1), (if e j then 1 else 0 : ℕ) : ℕ) : R) := by
  simp only [bval, one_pow, Nat.cast_sum]
  apply Finset.sum_congr rfl
  intro j _
  split_ifs <;> simp

theorem bval_one_ne (hp1 : 1 ≤ p) (he0 : e 0 = true) (hep : e p = true) :
    bval p e (1 : ℂ) ≠ 1 := by
  rw [bval_one]
  have := count_ge_two hp1 he0 hep
  intro h1
  have : (∑ j ∈ Finset.range (p + 1), (if e j then 1 else 0 : ℕ) : ℕ) = 1 := by
    exact_mod_cast h1
  omega

theorem aeval_ratPoly (V : ℤ[X]) (a : ℂ) :
    aeval a (ratPoly V) = V.eval₂ (Int.castRingHom ℂ) a := by
  rw [ratPoly, aeval_def, eval₂_map]
  congr 1

theorem coprime_pq (hh : 1 ≤ h) (hp1 : 1 ≤ p) (he0 : e 0 = true) (hep : e p = true) :
    IsCoprime (ratPoly (pPoly h p e)) (ratPoly (qPoly h p e)) := by
  rw [Polynomial.isCoprime_iff_aeval_ne_zero_of_isAlgClosed ℚ ℂ]
  intro a
  rw [aeval_ratPoly, aeval_ratPoly, eval₂_p, eval₂_q]
  have hB1 := bval_one_ne hp1 he0 hep
  by_contra hcon
  push Not at hcon
  obtain ⟨hp0, hq0⟩ := hcon
  rcases mul_eq_zero.mp hq0 with h1 | h1
  · have hs : 2 * a ^ 2 = 1 := by linear_combination -h1
    rw [hs, one_pow, one_pow, one_mul, sub_self, mul_zero, add_zero] at hp0
    rcases mul_eq_zero.mp hp0 with h2 | h2
    · have ha : a = -1 := by linear_combination h2
      rw [ha] at hs; norm_num at hs
    · exact hB1 (by linear_combination -h2)
  · rw [h1, mul_zero, zero_add] at hp0
    have hD0 : 2 * a ^ 2 ≠ 0 := by
      intro h0
      rw [h0] at h1
      simp [show h ≠ 0 by omega] at h1
    have hD1 : 2 * a ^ 2 ≠ 1 := by
      intro h0
      rw [h0, one_pow, one_mul] at h1
      exact hB1 (by linear_combination -h1)
    have ha : a ≠ 0 := by rintro rfl; exact hD0 (by norm_num)
    rcases mul_eq_zero.mp hp0 with h2 | h2
    · rcases mul_eq_zero.mp h2 with h3 | h3
      · exact ha h3
      · exact hD0 (pow_eq_zero_iff'.mp h3).1
    · exact hD1 (by linear_combination -h2)

end coprime

/-! The surviving pole -/

section pole

variable {h p : ℕ} {e : ℕ → Bool}

theorem dPoly_eval (t : ℝ) :
    (realPoly (dPoly h p e)).eval t = 1 - t ^ h * bval p e t := by
  rw [realPoly, eval_map]
  simp [dPoly, bPoly, bval, eval₂_finsetSum, apply_ite]

theorem exists_theta (hh : 1 ≤ h) (hp1 : 1 ≤ p) (he0 : e 0 = true) (hep : e p = true) :
    ∃ θ : ℝ, 0 < θ ∧ θ < 1 ∧ 1 - θ ^ h * bval p e θ = 0 := by
  have hcont : ContinuousOn (fun t : ℝ => (realPoly (dPoly h p e)).eval t) (Set.Icc 0 1) :=
    (realPoly (dPoly h p e)).continuous.continuousOn
  have h0 : (realPoly (dPoly h p e)).eval 0 = 1 := by
    rw [dPoly_eval]; simp [show h ≠ 0 by omega]
  have h1 : (realPoly (dPoly h p e)).eval 1 ≤ -1 := by
    rw [dPoly_eval, one_pow, one_mul, bval_one]
    have := count_ge_two hp1 he0 hep
    have :
        (2 : ℝ) ≤ ((∑ j ∈ Finset.range (p + 1), (if e j then 1 else 0 : ℕ) : ℕ) : ℝ) := by
      exact_mod_cast this
    linarith
  obtain ⟨θ, ⟨hθ0, hθ1⟩, hθ⟩ :=
    intermediate_value_Icc' (zero_le_one' ℝ) hcont
      (show (0 : ℝ) ∈ Set.Icc _ _ from ⟨by linarith, by linarith⟩)
  simp only at hθ
  refine ⟨θ, lt_of_le_of_ne hθ0 ?_, lt_of_le_of_ne hθ1 ?_, by rw [← dPoly_eval]; exact hθ⟩
  · rintro rfl; rw [h0] at hθ; norm_num at hθ
  · rintro rfl; rw [hθ] at h1; norm_num at h1

theorem bPoly_monic (hep : e p = true) : (bPoly p e).Monic := by
  rw [bPoly, Finset.sum_range_succ]
  simp only [hep, ↓reduceIte]
  rw [add_comm]
  apply monic_X_pow_add
  rw [degree_lt_iff_coeff_zero]
  intro m hm
  rw [finsetSum_coeff]
  apply Finset.sum_eq_zero
  intro j hj
  simp only [Finset.mem_range] at hj
  split_ifs
  · rw [coeff_X_pow]; simp only [ite_eq_right_iff, one_ne_zero, imp_false]; omega
  · rfl

theorem theta_integral (hh : 1 ≤ h) (hep : e p = true) {θ : ℝ}
    (hθ : 1 - θ ^ h * bval p e θ = 0) : IsIntegral ℤ θ := by
  have hm : (X ^ h * bPoly p e).Monic := (monic_X_pow h).mul (bPoly_monic hep)
  have hdeg : 0 < (X ^ h * bPoly p e).degree := by
    rw [← natDegree_pos_iff_degree_pos, (monic_X_pow h).natDegree_mul (bPoly_monic hep),
      natDegree_X_pow]
    omega
  refine ⟨X ^ h * bPoly p e - 1, hm.sub_of_left (by rw [degree_one]; exact hdeg), ?_⟩
  rw [← aeval_def]
  have : aeval θ (bPoly p e) = bval p e θ := by
    simp [bPoly, bval, map_sum, apply_ite]
  rw [map_sub, map_mul, this, map_pow, aeval_X, map_one]
  linarith

/-- A positive real algebraic integer below one has no power equal to a
reciprocal power of two. -/
theorem no_dyadic_power {θ : ℝ} (hint : IsIntegral ℤ θ) {r k : ℕ} (hk : 1 ≤ k)
    (h1 : θ ^ r * 2 ^ k = 1) : False := by
  have hint' : IsIntegral ℤ ((algebraMap ℚ ℝ).toIntAlgHom ((1 : ℚ) / 2 ^ k)) := by
    have e1 : (algebraMap ℚ ℝ).toIntAlgHom ((1 : ℚ) / 2 ^ k) = θ ^ r := by
      simp only [one_div, map_inv₀, map_pow, map_ofNat]
      field_simp
      linarith
    rw [e1]; exact hint.pow r
  have hq := (isIntegral_algHom_iff _ (algebraMap ℚ ℝ).injective).mp hint'
  obtain ⟨y, hy⟩ := IsIntegrallyClosed.isIntegral_iff.mp hq
  have hy' : (y : ℚ) = 1 / 2 ^ k := by simpa using hy
  have hpos : (0 : ℚ) < y := by rw [hy']; positivity
  have hlt : (y : ℚ) < 1 := by
    rw [hy', div_lt_one (by positivity)]
    exact one_lt_pow₀ (by norm_num) (by omega)
  have : (0 : ℤ) < y := by exact_mod_cast hpos
  have : y < (1 : ℤ) := by exact_mod_cast hlt
  omega

theorem exists_rho (hh : 1 ≤ h) (hp1 : 1 ≤ p) (he0 : e 0 = true) (hep : e p = true) :
    ∃ ρ : ℝ, 0 < ρ ∧ (realPoly (qPoly h p e)).eval ρ = 0 ∧
      ∀ r s : ℕ, 1 ≤ r → s ≤ r → 1 - 2 ^ s * ρ ^ r ≠ 0 := by
  obtain ⟨θ, hθ0, hθ1, hθ⟩ := exists_theta hh hp1 he0 hep
  have hint := theta_integral hh hep hθ
  have hsq : 2 * Real.sqrt (θ / 2) ^ 2 = θ := by
    rw [Real.sq_sqrt (by positivity)]; ring
  refine ⟨Real.sqrt (θ / 2), Real.sqrt_pos.mpr (by positivity), ?_, ?_⟩
  · rw [realPoly, eval_map, eval₂_q, hsq, hθ, mul_zero]
  · intro r s hr _ h0
    generalize Real.sqrt (θ / 2) = ρ at hsq h0
    have h1 : 2 ^ s * ρ ^ r = 1 := by linarith
    have h2 : θ ^ r * 2 ^ (2 * s) = 2 ^ r := by
      calc θ ^ r * 2 ^ (2 * s) = 2 ^ r * (2 ^ s * ρ ^ r) ^ 2 := by rw [← hsq]; ring
        _ = 2 ^ r := by rw [h1]; ring
    have hθr : θ ^ r < 1 := pow_lt_one₀ hθ0.le hθ1 (by omega)
    have h3 : (2 : ℝ) ^ r < 2 ^ (2 * s) := by
      rw [← h2]
      have : (0 : ℝ) < 2 ^ (2 * s) := by positivity
      nlinarith
    have h4 : r < 2 * s := (pow_lt_pow_iff_right₀ (by norm_num : (1 : ℝ) < 2)).mp h3
    apply no_dyadic_power hint (r := r) (k := 2 * s - r) (by omega)
    have h5 : (2 : ℝ) ^ (2 * s) = 2 ^ r * 2 ^ (2 * s - r) := by
      rw [← pow_add]; congr 1; omega
    rw [h5] at h2
    have : (0 : ℝ) < 2 ^ r := by positivity
    have h6 : (θ ^ r * 2 ^ (2 * s - r)) * 2 ^ r = 1 * 2 ^ r := by linear_combination h2
    exact mul_right_cancel₀ this.ne' h6

theorem not_binomial {ρ : ℝ} (hρ0 : 0 < ρ)
    (hρ : ∀ r s : ℕ, 1 ≤ r → s ≤ r → 1 - 2 ^ s * ρ ^ r ≠ 0) (V : ℝ[X])
    (hV : V.eval ρ = 0) :
    ¬ IsBinomialDivisor V := by
  rintro ⟨c, k, D, fs, hc, hfs, hD, rfl⟩
  have hDρ : (D.map (algebraMap ℚ ℝ)).eval ρ = 0 := by
    simp only [eval_mul, eval_C, eval_pow, eval_X] at hV
    rcases mul_eq_zero.mp hV with h | h
    · exact absurd h (mul_ne_zero hc (pow_ne_zero _ hρ0.ne'))
    · exact h
  have hdvd := Polynomial.eval_dvd (x := ρ) (Polynomial.map_dvd (algebraMap ℚ ℝ) hD)
  rw [hDρ, zero_dvd_iff, Polynomial.map_list_prod, eval_list_prod, List.map_map,
    List.map_map, List.prod_eq_zero_iff, List.mem_map] at hdvd
  obtain ⟨f, hf, h0⟩ := hdvd
  exact hρ f.1 f.2 (hfs f hf).1 (hfs f hf).2 (by simpa using h0)

end pole

/-! Contact rigidity -/

section rigidity

variable {h p : ℕ} {e : ℕ → Bool}

theorem realPoly_eq_map (V : ℤ[X]) : realPoly V = (ratPoly V).map (algebraMap ℚ ℝ) := by
  rw [realPoly, ratPoly, Polynomial.map_map]
  congr 1

theorem coprime_real (hh : 1 ≤ h) (hp1 : 1 ≤ p) (he0 : e 0 = true) (hep : e p = true) :
    IsCoprime (realPoly (qPoly h p e)) (realPoly (pPoly h p e)) := by
  rw [realPoly_eq_map, realPoly_eq_map]
  exact ((coprime_pq hh hp1 he0 hep).map (Polynomial.mapRingHom (algebraMap ℚ ℝ))).symm

theorem q_real_ne_zero (hh : 1 ≤ h) : realPoly (qPoly h p e) ≠ 0 := by
  intro h0
  have := congrArg (fun V : ℝ[X] => V.coeff 0) h0
  simp [realPoly, coeff_map, q_coeff_zero (p := p) (e := e) hh] at this

/-- A pair `(U, V)` with `U Q = V P` has `Q ∣ V`. -/
theorem q_dvd (hh : 1 ≤ h) (hp1 : 1 ≤ p) (he0 : e 0 = true) (hep : e p = true) {U V : ℝ[X]}
    (hx : U * realPoly (qPoly h p e) = V * realPoly (pPoly h p e)) :
    ∃ J : ℝ[X], V = realPoly (qPoly h p e) * J :=
  (coprime_real hh hp1 he0 hep).dvd_of_dvd_mul_right ⟨U, by rw [← hx]; ring⟩

/-- A contact pair of degrees at most `L` satisfies `C Q = E P`. -/
theorem contact_cross (M p : ℕ) (e : ℕ → Bool) (hM : 288 ≤ M) (hp1 : 1 ≤ p)
    (hp : p ≤ pMax M) (hep : e p = true) (C E : ℝ[X]) (hC : C.natDegree ≤ degBound M)
    (hE : E.natDegree ≤ degBound M) (hc : Contact M (hPoly M (blockLen M) p e) C E) :
    C * realPoly (qPoly (blockLen M) p e) = E * realPoly (pPoly (blockLen M) p e) := by
  obtain ⟨h49, -, hM6, hdeg, -⟩ := params M p hM hp1 hp
  have hcon : X ^ M ∣ realPoly (qPoly (blockLen M) p e) * realPoly (hPoly M (blockLen M) p e) -
      realPoly (pPoly (blockLen M) p e) := by
    have := Polynomial.map_dvd (Int.castRingHom ℝ)
      (contact (p := p) (e := e) (by omega : 2 ≤ blockLen M) hM6)
    simpa [realPoly, Polynomial.map_sub, Polynomial.map_mul] using this
  have h1 := realPoly_natDegree (pPoly (blockLen M) p e)
  have h2 := realPoly_natDegree (qPoly (blockLen M) p e)
  rw [p_natDegree (by omega) hp1 hep] at h1
  rw [q_natDegree (by omega) hep] at h2
  have hd : X ^ M ∣
      C * realPoly (qPoly (blockLen M) p e) - E * realPoly (pPoly (blockLen M) p e) := by
    have e1 : C * realPoly (qPoly (blockLen M) p e) - E * realPoly (pPoly (blockLen M) p e) =
        -(realPoly (qPoly (blockLen M) p e) * (E * realPoly (hPoly M (blockLen M) p e) - C)) +
          E * (realPoly (qPoly (blockLen M) p e) * realPoly (hPoly M (blockLen M) p e) -
            realPoly (pPoly (blockLen M) p e)) := by ring
    rw [e1]
    exact dvd_add (dvd_neg.mpr (dvd_mul_of_dvd_right hc _)) (dvd_mul_of_dvd_right hcon _)
  have hz := eq_zero_of_dvd_of_natDegree_lt hd (by
    rw [natDegree_X_pow]
    calc _ ≤ max (C * realPoly (qPoly (blockLen M) p e)).natDegree
          (E * realPoly (pPoly (blockLen M) p e)).natDegree := natDegree_sub_le _ _
      _ < M := by
        have e1 : (C * realPoly (qPoly (blockLen M) p e)).natDegree ≤
            C.natDegree + (realPoly (qPoly (blockLen M) p e)).natDegree := natDegree_mul_le
        have e2 : (E * realPoly (pPoly (blockLen M) p e)).natDegree ≤
            E.natDegree + (realPoly (pPoly (blockLen M) p e)).natDegree := natDegree_mul_le
        apply max_lt <;> omega)
  exact sub_eq_zero.mp hz

end rigidity

theorem claim : statement := by
  intro M hM p hp1 hp e he0 hep
  obtain ⟨h49, hph, hM6, hdeg, hL⟩ := params M p hM hp1 hp
  refine ⟨coprime_pq (by omega) hp1 he0 hep, ?_, p_coeff_zero (by omega),
    q_coeff_zero (by omega), p_natDegree (by omega) hp1 hep, q_natDegree (by omega) hep, hL,
    fun k => ⟨p_height (by omega) k, q_height (by omega) k⟩,
    ⟨_, Or.inr (q_height_attained (by omega) hep)⟩, contact (by omega) hM6, ?_, ?_,
    tail7_q (by omega) hep, ?_⟩
  · intro d hdP _
    exact isUnit_of_dvd_one
      (by rw [← p_coeff_zero (p := p) (e := e) (by omega : 1 ≤ blockLen M)]; exact hdP 0)
  · intro j₀ hj0 hej hlow
    have hjp : j₀ ≤ p := by
      by_contra hc
      have := hlow p (by omega) (by omega)
      rw [hep] at this
      exact Bool.noConfusion this
    exact ⟨fun n hn => taylor_ratio (by omega) hph he0 hej hlow hjp hn,
      taylor_last (by omega) hph he0 hj0 hej hlow hjp⟩
  · intro q hq0 hq
    have hQ := q_eval_low (h := blockLen M) (p := p) (e := e) (by omega) hq0 hq
    exact ⟨normN_q (by omega) hep, hQ, by linarith, escape (by omega) hep (by omega) hq0 hq⟩
  · intro C E hC hE hE0 hc
    have hcross := contact_cross M p e hM hp1 hp hep C E hC hE hc
    have hQ0 := q_real_ne_zero (p := p) (e := e) (by omega : 1 ≤ blockLen M)
    obtain ⟨J, hJ⟩ := q_dvd (by omega) hp1 he0 hep hcross
    refine ⟨hcross, ⟨J, ?_, by rw [hJ]; ring⟩, ?_⟩
    · apply mul_right_cancel₀ hQ0
      rw [hcross, hJ]; ring
    · intro G C' E' hCG hEG
      have hG : G ≠ 0 := by rintro rfl; rw [zero_mul] at hEG; exact hE0 hEG
      have hcross' : C' * realPoly (qPoly (blockLen M) p e) =
          E' * realPoly (pPoly (blockLen M) p e) := by
        apply mul_left_cancel₀ hG
        rw [← mul_assoc, ← hCG, ← mul_assoc, ← hEG]
        exact hcross
      obtain ⟨J', hJ'⟩ := q_dvd (by omega) hp1 he0 hep hcross'
      obtain ⟨ρ, hρ0, hρQ, hρ⟩ := exists_rho (h := blockLen M) (by omega) hp1 he0 hep
      have hE'ρ : E'.eval ρ = 0 := by rw [hJ', eval_mul, hρQ, zero_mul]
      exact ⟨⟨ρ, hρ0, hE'ρ, hρ⟩, not_binomial hρ0 hρ E' hE'ρ⟩

end Collatz.L754
