/-
Collatz/G2Divergence/L918_FixedResiduePolynomialRankObstruction/Proof.lean -- proof of
claim L918.

Wiki claim: wiki/theory/g2_divergence/L918_fixed_residue_polynomial_rank_obstruction
(see Statement.lean for the statement transcription; the card's
_proof.md page carries the prose proof this module renders).

Proof route:

* The expanding `110` block (P): for `K = 2^k` and every `m ≥ 1`,
  `8Km - 5 → 12Km - 7 → 18Km - 10 → 9Km - 5` under `collatzT`, with
  odd depths two and one and an even third step, so all three steps
  are guarded for every cap `B ≥ 2` (`block_steps`, `block_guarded`).
* Residue return: both endpoints are `-5` modulo `2^k`
  (`cast_block_start`, `cast_block_end`), so every coordinate of the
  rank reads the same polynomial at both endpoints.
* Eventual growth: a nonconstant real polynomial nonnegative along an
  arithmetic progression has positive leading coefficient, so its
  values along the larger progression `9Km - 5` eventually dominate
  those along `8Km - 5` (`eventually_eval_le`); a constant polynomial
  takes equal values.
* Composition: for `m` past the threshold and past every coordinate's
  growth bound, the rank at `9Km - 5` dominates the rank at `8Km - 5`
  coordinatewise, hence lexicographically (`Pi.toLex_monotone`), while
  three strict descents along (P) give the reverse strict inequality
  (`no_rank_of_even`, for any even modulus `K`; `no_rank_beyond` at
  `K = 2^k`). The unthresholded part is the threshold form at `N = 0`.
-/
import Collatz.G2Divergence.L918_FixedResiduePolynomialRankObstruction.Statement
import Mathlib.Algebra.Polynomial.Degree.SmallDegree
import Mathlib.Analysis.Polynomial.Basic
import Mathlib.Data.ZMod.Basic
import Mathlib.NumberTheory.Padics.PadicVal.Basic

namespace Collatz.L918

open Polynomial Filter

/-! ## The expanding `110` block -/

/-- A natural number not divisible by `8` has 2-adic valuation at most `2`. -/
theorem padicValNat_two_le_two {n : ℕ} (h : n % 8 ≠ 0) : padicValNat 2 n ≤ 2 := by
  have hn : n ≠ 0 := by rintro rfl; simp at h
  by_contra hlt
  have hdvd : 2 ^ 3 ∣ n := (padicValNat_dvd_iff_le hn).2 (by omega)
  omega

/-- The three shortcut steps of the block (P), in terms of `t = K * m`. -/
theorem block_steps (t : ℕ) (ht : 1 ≤ t) :
    collatzT (8 * t - 5) = 12 * t - 7 ∧ collatzT (12 * t - 7) = 18 * t - 10 ∧
      collatzT (18 * t - 10) = 9 * t - 5 := by
  refine ⟨?_, ?_, ?_⟩
  · rw [collatzT_of_odd (by omega)]; omega
  · rw [collatzT_of_odd (by omega)]; omega
  · rw [collatzT_of_even (by omega)]; omega

/-- All three steps of the block (P) are guarded for every cap `B ≥ 2`,
with `t = K * m = 2 * s` even. -/
theorem block_guarded {B s : ℕ} (hB : 2 ≤ B) (hs : 1 ≤ s) :
    IsGuardedStep B (8 * (2 * s) - 5) ∧ IsGuardedStep B (12 * (2 * s) - 7) ∧
      IsGuardedStep B (18 * (2 * s) - 10) := by
  refine ⟨⟨by omega, ?_⟩, ⟨by omega, ?_⟩, ⟨by omega, ?_⟩⟩
  · exact (padicValNat_two_le_two (by omega)).trans hB
  · exact (padicValNat_two_le_two (by omega)).trans hB
  · rw [padicValNat.eq_zero_of_not_dvd (by omega)]; omega

/-- The block start `8Km - 5` is `-5` modulo `K`. -/
theorem cast_block_start (K m : ℕ) (hm : 1 ≤ K * m) :
    ((8 * (K * m) - 5 : ℕ) : ZMod K) = -5 := by
  have h := congrArg (Nat.cast : ℕ → ZMod K)
    (Nat.sub_add_cancel (show 5 ≤ 8 * (K * m) by omega))
  rw [Nat.cast_add, Nat.cast_mul, Nat.cast_mul, ZMod.natCast_self, zero_mul, mul_zero] at h
  simp only [Nat.cast_ofNat] at h
  exact eq_neg_of_add_eq_zero_left h

/-- The block end `9Km - 5` is `-5` modulo `K`. -/
theorem cast_block_end (K m : ℕ) (hm : 1 ≤ K * m) :
    ((9 * (K * m) - 5 : ℕ) : ZMod K) = -5 := by
  have h := congrArg (Nat.cast : ℕ → ZMod K)
    (Nat.sub_add_cancel (show 5 ≤ 9 * (K * m) by omega))
  rw [Nat.cast_add, Nat.cast_mul, Nat.cast_mul, ZMod.natCast_self, zero_mul, mul_zero] at h
  simp only [Nat.cast_ofNat] at h
  exact eq_neg_of_add_eq_zero_left h

/-! ## Eventual growth of a polynomial along two progressions -/

/-- A real polynomial nonnegative along the progression `a m + c`
(`m ≥ 1`, `a > 0`) is eventually no larger there than along the
steeper progression `b m + c` (`b > a`). -/
theorem eventually_eval_le (p : ℝ[X]) {a b c : ℝ} (ha : 0 < a) (hab : a < b)
    (hnn : ∀ m : ℕ, 1 ≤ m → 0 ≤ p.eval (a * m + c)) :
    ∃ M : ℕ, ∀ m : ℕ, M ≤ m → p.eval (a * m + c) ≤ p.eval (b * m + c) := by
  rcases Nat.eq_zero_or_pos p.natDegree with hd | hd
  · refine ⟨0, fun m _ => ?_⟩
    rw [eq_C_of_natDegree_eq_zero hd]
    simp
  set n := p.natDegree with hn
  have hb : 0 < b := ha.trans hab
  set A := p.comp (C a * X + C c) with hA
  set Bp := p.comp (C b * X + C c) with hBp
  have hevA : ∀ x : ℝ, A.eval x = p.eval (a * x + c) := by
    intro x; simp [hA, eval_comp]
  have hevB : ∀ x : ℝ, Bp.eval x = p.eval (b * x + c) := by
    intro x; simp [hBp, eval_comp]
  have hdA : A.natDegree = n := by
    rw [hA, natDegree_comp, natDegree_linear ha.ne', mul_one]
  have hdB : Bp.natDegree = n := by
    rw [hBp, natDegree_comp, natDegree_linear hb.ne', mul_one]
  have hlA : A.leadingCoeff = p.leadingCoeff * a ^ n := by
    rw [hA, leadingCoeff_comp (by rw [natDegree_linear ha.ne']; omega), leadingCoeff_linear ha.ne']
  have hlB : Bp.leadingCoeff = p.leadingCoeff * b ^ n := by
    rw [hBp, leadingCoeff_comp (by rw [natDegree_linear hb.ne']; omega),
      leadingCoeff_linear hb.ne']
  have hp0 : p ≠ 0 := by rintro rfl; simp [hn] at hd
  -- the leading coefficient is positive
  have hlc : 0 < p.leadingCoeff := by
    rcases lt_or_gt_of_ne (leadingCoeff_ne_zero.2 hp0) with hneg | hpos
    · exfalso
      have hdegA : 0 < A.degree := natDegree_pos_iff_degree_pos.1 (by omega)
      have hlAneg : A.leadingCoeff ≤ 0 := by
        rw [hlA]; exact (mul_neg_of_neg_of_pos hneg (pow_pos ha n)).le
      have ht := (tendsto_atBot_of_leadingCoeff_nonpos A hdegA hlAneg).comp
        tendsto_natCast_atTop_atTop
      obtain ⟨M, hM⟩ := eventually_atTop.1 (ht.eventually (eventually_lt_atBot 0))
      have h1 := hM (M + 1) (by omega)
      have h2 := hnn (M + 1) (by omega)
      simp only [Function.comp, hevA] at h1
      linarith
    · exact hpos
  -- the difference polynomial has degree `n` and positive leading coefficient
  set Q := Bp - A with hQ
  have hcoeff : Q.coeff n = p.leadingCoeff * (b ^ n - a ^ n) := by
    rw [hQ, coeff_sub, ← hdA, coeff_natDegree, hdA, ← hdB, coeff_natDegree, hlA, hlB, hdB]
    ring
  have hpow : a ^ n < b ^ n := pow_lt_pow_left₀ hab ha.le (by omega)
  have hcpos : 0 < Q.coeff n := by
    rw [hcoeff]; exact mul_pos hlc (by linarith)
  have hQd : Q.natDegree = n := by
    refine le_antisymm ?_ (le_natDegree_of_ne_zero hcpos.ne')
    exact (natDegree_sub_le _ _).trans (by rw [hdA, hdB, max_self])
  have hdegQ : 0 < Q.degree := natDegree_pos_iff_degree_pos.1 (by omega)
  have hlQ : 0 ≤ Q.leadingCoeff := by
    rw [leadingCoeff, hQd]; exact hcpos.le
  have ht := (tendsto_atTop_of_leadingCoeff_nonneg Q hdegQ hlQ).comp
    tendsto_natCast_atTop_atTop
  obtain ⟨M, hM⟩ := eventually_atTop.1 (ht.eventually (eventually_ge_atTop 0))
  refine ⟨M, fun m hm => ?_⟩
  have h := hM m hm
  simp only [Function.comp, hQ, eval_sub, hevA, hevB] at h
  linarith

/-! ## The obstruction -/

/-- The obstruction for any even modulus `K`: no rank whose coordinates
are polynomials selected by the residue modulo `K` descends on every
guarded step beyond the threshold `N`. -/
theorem no_rank_of_even {d B N K : ℕ} (hB : 2 ≤ B) (hK0 : 0 < K) (hK : 2 ∣ K)
    (R : ℕ → Fin d → ℕ) (P : Fin d → ZMod K → ℝ[X])
    (hR : ∀ x : ℕ, 1 ≤ x → ∀ j : Fin d, ((R x j : ℕ) : ℝ) = (P j (x : ZMod K)).eval (x : ℝ))
    (hD : DescendsBeyond B N d R) : False := by
  obtain ⟨c, hc⟩ := hK
  have hKr : (0 : ℝ) < K := by exact_mod_cast hK0
  -- every coordinate eventually grows from the block start to the block end
  have hgrow : ∀ j : Fin d, ∃ M : ℕ, ∀ m : ℕ, M ≤ m →
      (P j (-5)).eval (8 * (K : ℝ) * m + -5) ≤ (P j (-5)).eval (9 * (K : ℝ) * m + -5) := by
    intro j
    refine eventually_eval_le (P j (-5)) (by positivity) (by linarith) fun m hm => ?_
    have hKm : 1 ≤ K * m := Nat.one_le_iff_ne_zero.2 (by positivity)
    have h := hR (8 * (K * m) - 5) (by omega) j
    rw [cast_block_start K m hKm] at h
    have hcast : ((8 * (K * m) - 5 : ℕ) : ℝ) = 8 * (K : ℝ) * m + -5 := by
      rw [Nat.cast_sub (by omega)]; push_cast; ring
    rw [hcast] at h
    rw [← h]
    positivity
  choose M hM using hgrow
  set m := N + 1 + ∑ j, M j with hm
  have hmK : m ≤ K * m := Nat.le_mul_of_pos_left m hK0
  have hKm : 1 ≤ K * m := by omega
  -- the block (P) at `t = K * m`
  obtain ⟨s1, s2, s3⟩ := block_steps (K * m) hKm
  have hcm : K * m = 2 * (c * m) := by rw [hc]; ring
  obtain ⟨g1, g2, g3⟩ := block_guarded (s := c * m) hB (by rw [hcm] at hKm; omega)
  rw [← hcm] at g1 g2 g3
  have d1 := hD _ (by omega) g1
  have d2 := hD _ (by omega) g2
  have d3 := hD _ (by omega) g3
  rw [s1] at d1
  rw [s2] at d2
  rw [s3] at d3
  -- coordinatewise domination of the block end over the block start
  have hle : R (8 * (K * m) - 5) ≤ R (9 * (K * m) - 5) := by
    intro j
    have hx := hR (8 * (K * m) - 5) (by omega) j
    have hw := hR (9 * (K * m) - 5) (by omega) j
    rw [cast_block_start K m hKm] at hx
    rw [cast_block_end K m hKm] at hw
    have hxc : ((8 * (K * m) - 5 : ℕ) : ℝ) = 8 * (K : ℝ) * m + -5 := by
      rw [Nat.cast_sub (by omega)]; push_cast; ring
    have hwc : ((9 * (K * m) - 5 : ℕ) : ℝ) = 9 * (K : ℝ) * m + -5 := by
      rw [Nat.cast_sub (by omega)]; push_cast; ring
    rw [hxc] at hx
    rw [hwc] at hw
    have hMj : M j ≤ m := by
      have := Finset.single_le_sum (f := M) (fun i _ => Nat.zero_le _) (Finset.mem_univ j)
      omega
    have h := hM j m hMj
    rw [← hx, ← hw] at h
    exact_mod_cast h
  have hlex := Pi.toLex_monotone hle
  exact absurd (d3.trans (d2.trans d1)) (not_lt.2 hlex)

/-- No fixed-residue polynomial rank modulo `2^k` descends on every
guarded step beyond the threshold `N`. -/
theorem no_rank_beyond (k d B N : ℕ) (hk : 3 ≤ k) (hB : 2 ≤ B) :
    ¬ ∃ (R : ℕ → Fin d → ℕ) (P : Fin d → ZMod (2 ^ k) → ℝ[X]),
      IsResiduePolyRank k d R P ∧ DescendsBeyond B N d R := by
  rintro ⟨R, P, hR, hD⟩
  exact no_rank_of_even hB (by positivity) (dvd_pow_self 2 (by omega)) R P hR hD

theorem claim : statement := by
  intro k d B hk _hd hB
  refine ⟨?_, fun N => no_rank_beyond k d B N hk hB⟩
  rintro ⟨R, P, hR, hD⟩
  exact no_rank_beyond k d B 0 hk hB ⟨R, P, hR, fun x _ hx => hD x hx⟩

end Collatz.L918
