/-
Collatz/G2Divergence/L581_SupercriticalCountEscape/Clause326iii.lean
-- plain kernel content: the filed L326(iii) clause implies the L581-PI
-- fragment's qualitative H326 interface.

`Content.lean` exposes the single divergence consumption of the L581 PI core as
`L581RatioEscape` -- qualitative cofinal escape of the odd-point ratio.  The
step from the filed L326(iii) *quantitative* clause to that qualitative
interface was prose in the correspondence note; this module makes it kernel
content, so the fragment's exposed hypothesis is a rendering of the cited clause
itself rather than an interface a reader must accept on argument.

Still a hypothesis-form fragment, not a claim surface: L326 has no kernel
declaration, so `L581Clause326iii` is exposed, not discharged.
-/
import Collatz.G2Divergence.L581_SupercriticalCountEscape.Content

namespace Collatz

/-! ## Positivity of the odd-point coordinates -/

theorem l581OddPoint_pos {x : ℕ → ℤ} (hpos : ∀ n, 1 ≤ x n) (r p : ℕ) :
    (0 : ℚ) < (l581OddPoint x r p : ℚ) := by
  have h := hpos (r + l581OddTime x r p)
  simp only [l581OddPoint]
  exact_mod_cast (show (0 : ℤ) < x (r + l581OddTime x r p) by omega)

theorem l581OddP_pos {x : ℕ → ℤ}
    (hpos : ∀ n, 1 ≤ x n)
    (hT : ∀ n, x (n + 1) = TInt 3 1 (x n))
    (r p : ℕ) :
    0 < l581OddP x r p := by
  have hinf := l581_tail_odd_times_infinite hpos hT r
  rw [← l581P_at_oddTime_eq_oddP hinf p]
  exact l581P_pos hpos r _

theorem l581OddR_pos {x : ℕ → ℤ}
    (hpos : ∀ n, 1 ≤ x n)
    (hT : ∀ n, x (n + 1) = TInt 3 1 (x n))
    (r p : ℕ) :
    0 < l581OddR x r p := by
  unfold l581OddR
  exact div_pos (l581OddPoint_pos hpos r p)
    (mul_pos (l581OddPoint_pos hpos r 0) (l581OddP_pos hpos hT r p))

/-- Finitely many odd-point ratios are bounded.  This is the step that buys the
cofinality in `L581RatioEscape`: L326(iii) asserts largeness at *some* index
below `p`, which by itself need not land past a prescribed cutoff. -/
theorem l581OddR_bounded_below_cutoff (x : ℕ → ℤ) (r q : ℕ) :
    ∃ K : ℚ, ∀ j : ℕ, j < q → l581OddR x r j ≤ K := by
  induction q with
  | zero => exact ⟨0, fun j hj => absurd hj (by omega)⟩
  | succ q ih =>
      obtain ⟨K, hK⟩ := ih
      refine ⟨max K (l581OddR x r q), fun j hj => ?_⟩
      rcases Nat.lt_succ_iff_lt_or_eq.mp hj with h | h
      · exact (hK j h).trans (le_max_left _ _)
      · exact h ▸ le_max_right _ _

/-! ## The filed L326(iii) clause, rendered -/

/-- **L326(iii) as filed**, in exact rational arithmetic.

The card
(`collatz/theory/g2_divergence/div/L326_mod3_sieved_packing_cap/_index.md`, statement
clause (iii)) reads: on the odd points of a positive T-orbit with pairwise
distinct values, "for `p >= 2`, `max_{j<p} x_j >= 3p-5`, and at that argmax time
`R_j = x_j/y_j >= (3p-5) / (x_0 (10/9) e^{1/3} (3p-2)^{1/9})`", with L325's
`y_p = x_0 P_p` making `R_j = x_j/(x_0 P_j) = l581OddR x r j`.

Two deliberate weakenings, both in the safe direction -- a weaker hypothesis
makes the conditional it feeds stronger -- and both disclosed rather than
silently taken:

1. the conjunct `max_{j<p} x_j >= 3p-5` is dropped; only the ratio bound at the
   prefix argmax is used, and the argmax is existentially quantified rather than
   named;
2. the irrational `(10/9) e^{1/3}` is replaced by the card's own certified
   rational bound `1552/1000` (the card writes
   `P_k <= (10/9) e^{1/3} (3k-2)^{1/9} < (1552/1000)(3k-2)^{1/9}`), and the
   ninth root is cleared by raising both positive sides to the ninth power.

The `Function.Injective (l581OddPoint x r)` guard is L326's own
pairwise-distinct-odd-points hypothesis, matched exactly. -/
def L581Clause326iii (x : ℕ → ℤ) (r : ℕ) : Prop :=
  Function.Injective (l581OddPoint x r) →
    ∀ p : ℕ, 2 ≤ p → ∃ j : ℕ, j < p ∧
      (3 * (p : ℚ) - 5) ^ 9 ≤
        (3 * (p : ℚ) - 2) *
          (((1552 : ℚ) / 1000) * (l581OddPoint x r 0 : ℚ) *
            l581OddR x r j) ^ 9

/-- The corridor is deep enough: for every positive `E` some `p >= 3` has
`(3p-5)^9 > (3p-2) E`.  This is the card's "corridor exponent 8/9" in the
elementary form the escape argument needs. -/
theorem l581_corridor_exceeds (E : ℚ) (hE : 0 < E) :
    ∃ p : ℕ, 3 ≤ p ∧
      (3 * (p : ℚ) - 2) * E < (3 * (p : ℚ) - 5) ^ 9 := by
  obtain ⟨m, hm⟩ : ∃ m : ℕ, 3 * E ≤ (m : ℚ) := ⟨⌈3 * E⌉₊, Nat.le_ceil _⟩
  refine ⟨max 3 (m + 1), le_max_left _ _, ?_⟩
  have hp3 : 3 ≤ max 3 (m + 1) := le_max_left _ _
  have hpm : m + 1 ≤ max 3 (m + 1) := le_max_right _ _
  set q : ℚ := ((max 3 (m + 1) : ℕ) : ℚ) with hqdef
  have hq3 : (3 : ℚ) ≤ q := by rw [hqdef]; exact_mod_cast hp3
  have hqm : (m : ℚ) + 1 ≤ q := by
    rw [hqdef]
    exact_mod_cast hpm
  -- `q` outruns `3E`, hence so does `q ^ 8`
  have hgt : 3 * E < q := by linarith
  have hq8 : q ≤ q ^ 8 := le_self_pow₀ (by linarith) (by norm_num)
  have h8 : 3 * E < q ^ 8 := lt_of_lt_of_le hgt hq8
  -- `q ^ 9 = q * q ^ 8 > 3 q E ≥ (3q - 2) E`
  have step1 : 3 * q * E < q ^ 9 := by nlinarith [h8, hq3]
  have step2 : (3 * q - 2) * E ≤ 3 * q * E := by nlinarith [hE]
  -- and `3q - 5 ≥ q`, so `(3q - 5) ^ 9 ≥ q ^ 9`
  have hmono : q ^ 9 ≤ (3 * q - 5) ^ 9 := by
    gcongr
    linarith
  linarith

/-! ## The implication -/

/-- **The filed L326(iii) clause implies the fragment's H326 interface.**

This is the last step of the L581-PI correspondence chain that was prose: the
qualitative cofinal interface `Content.lean` exposes is a consequence of the
cited quantitative clause.  Note where the cofinality comes from -- the clause
alone gives largeness at some index below `p`; bounding the finitely many
earlier ratios is what pushes the witness past the cutoff. -/
theorem l581_ratioEscape_of_clause326iii {x : ℕ → ℤ}
    (hpos : ∀ n, 1 ≤ x n)
    (hT : ∀ n, x (n + 1) = TInt 3 1 (x n))
    {r : ℕ}
    (h326 : L581Clause326iii x r) :
    L581RatioEscape x r := by
  intro hinj B q
  obtain ⟨K, hK⟩ := l581OddR_bounded_below_cutoff x r q
  -- the threshold to beat: past `B`, past every early ratio, and positive
  set B' : ℚ := max (max B (K + 1)) 1 with hB'def
  have hB'B : B ≤ B' := (le_max_left B (K + 1)).trans (le_max_left _ _)
  have hB'K : K < B' := lt_of_lt_of_le (by linarith [le_refl K])
    ((le_max_right B (K + 1)).trans (le_max_left _ _))
  have hB'pos : (0 : ℚ) < B' := lt_of_lt_of_le zero_lt_one (le_max_right _ _)
  set D : ℚ := ((1552 : ℚ) / 1000) * (l581OddPoint x r 0 : ℚ) with hDdef
  have hDpos : 0 < D := by
    have := l581OddPoint_pos hpos r 0
    positivity
  have hEpos : 0 < (D * B') ^ 9 := by positivity
  obtain ⟨p, hp3, hcorr⟩ := l581_corridor_exceeds ((D * B') ^ 9) hEpos
  obtain ⟨j, hjp, hj⟩ := h326 hinj p (by omega)
  -- the clause's bound forces the witness's ratio past `B'`
  have hRj : B' ≤ l581OddR x r j := by
    by_contra hlt
    push Not at hlt
    have hRpos := l581OddR_pos hpos hT r j
    have hmul : D * l581OddR x r j < D * B' := by
      nlinarith [hlt, hDpos]
    have hpow : (D * l581OddR x r j) ^ 9 < (D * B') ^ 9 :=
      pow_lt_pow_left₀ hmul (by positivity) (by norm_num)
    have h3p2 : (0 : ℚ) < 3 * (p : ℚ) - 2 := by
      have : (3 : ℚ) ≤ (p : ℚ) := by exact_mod_cast hp3
      linarith
    have hchain :
        (3 * (p : ℚ) - 2) * (D * l581OddR x r j) ^ 9 <
          (3 * (p : ℚ) - 2) * (D * B') ^ 9 := by
      nlinarith [hpow, h3p2]
    have hj' :
        (3 * (p : ℚ) - 5) ^ 9 ≤
          (3 * (p : ℚ) - 2) * (D * l581OddR x r j) ^ 9 := by
      simpa [hDdef, mul_assoc] using hj
    linarith
  -- and past the cutoff, because every earlier ratio is at most `K < B'`
  refine ⟨j, ?_, hB'B.trans hRj⟩
  by_contra hjq
  push Not at hjq
  have := hK j hjq
  linarith

/-- The L581 PI core, conditional on the filed L326(iii) clause itself rather
than on the qualitative interface.  Hypotheses and conclusions are otherwise
`Content.lean`'s named PI theorem verbatim. -/
theorem l581_pi_of_clause326iii {x : ℕ → ℤ}
    (hpos : ∀ n, 1 ≤ x n)
    (hT : ∀ n, x (n + 1) = TInt 3 1 (x n))
    (haper : ¬ L581EventuallyPeriodic x)
    {r W : ℕ}
    (htame : L581TameCofinal x r W)
    (h326 : L581Clause326iii x r) :
    (∀ (B M : ℕ), ∃ N : ℕ,
        M ≤ N ∧ L581Tame x r (W + 1) N ∧ B ≤ l581Nu x r N) ∧
    (∀ (B M : ℕ), ∃ N : ℕ,
        M ≤ N ∧ L581Tame x r (W + 1) N ∧
          (B : ℚ) ≤ l581S x r N) ∧
    (∀ B : ℕ, ∃ M₀ : ℕ, ∀ M ≥ M₀,
        (B : ℚ) ≤ l581Psi x r (W + 1) M) :=
  l581_pi_supercritical_count_escape hpos hT haper htame
    (l581_ratioEscape_of_clause326iii hpos hT h326)

end Collatz
