/-
Collatz/G0Cycles/L2_CycleEquationAdmissibility/Proof.lean -- the
proof of claim L2 (cycle equation + admissibility).

The argument is the wiki proof page's
(collatz/theory/g0_cycles/L2_cycle_equation_admissibility/_proof.md): Lemma A
(the orbit formula `2^j x_j = 3^{a_j} x_0 + ρ_j`, division-free) by
induction on the step count; the cycle equation by closing the loop
at `j = n`; each consequence a short argument on top. The
sorted-positions bridge (`cycleRhoZ_eq_cycleRho`) reindexes the
traversal-form ρ sum over the increasing enumeration of the odd
positions, matching Core's `cycleRho`.

Decl map (statement part <- step theorems):
  exactCycleEquation    <- `admissiblePositions_oddPosEmb`,
                           `cycleEquation_oddPosEmb` (via Lemma A
                           `orbit_formula`, `cycle_equation_of_periodic`,
                           and the bridge `cycleRhoZ_eq_cycleRho`)
  oddStepsPositive      <- `oddStepsZ_pos_of_periodic`         (a)
  positiveCycleBracket  <- `two_pow_gt_three_pow_of_pos_periodic` (b)
  negativeCycleBracket  <- `two_pow_lt_three_pow_of_neg_periodic` (b)
  rhoBounds             <- `cycleRho_lower`, `cycleRho_upper`,
                           `cycleRho_eq_lower_iff`,
                           `cycleRho_eq_upper_iff`               (c)
  minNormalization      <- `min_normalization` (via
                           `min_odd_of_periodic`, `oddPosEmb_zero`) (d)
-/
import Collatz.G0Cycles.L2_CycleEquationAdmissibility.Statement
import Mathlib.Algebra.BigOperators.Intervals
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Order.Interval.Finset.Fin
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

namespace Collatz

/-! ### Value lemmas for the ℤ-side map and the parity indicator -/

/-- Value lemma: `T(x) = x/2` on even `x` (the even branch of
`collatzTZ`). -/
theorem collatzTZ_of_even {x : ℤ} (h : x % 2 = 0) :
    collatzTZ x = x / 2 := by
  simp [collatzTZ, h]

/-- Value lemma: `T(x) = (3x+1)/2` on odd `x` (the odd branch of
`collatzTZ`). -/
theorem collatzTZ_of_odd {x : ℤ} (h : x % 2 = 1) :
    collatzTZ x = (3 * x + 1) / 2 := by
  rw [collatzTZ, if_neg (by omega)]

/-- Value lemma: the parity indicator is `0` on even `x`. -/
theorem parityZ_of_even {x : ℤ} (h : x % 2 = 0) : parityZ x = 0 := by
  simp [parityZ, h]

/-- Value lemma: the parity indicator is `1` on odd `x`. -/
theorem parityZ_of_odd {x : ℤ} (h : x % 2 = 1) : parityZ x = 1 := by
  rw [parityZ, if_neg (by omega)]

/-- The unified step identity `T(x) = (3^{v(x)} x + v(x))/2`,
multiplied out (division-free). -/
theorem two_mul_collatzTZ (x : ℤ) :
    2 * collatzTZ x = 3 ^ parityZ x * x + (parityZ x : ℤ) := by
  rcases Int.emod_two_eq_zero_or_one x with h | h
  · rw [collatzTZ_of_even h, parityZ_of_even h]
    simp only [pow_zero, one_mul, Nat.cast_zero, add_zero]
    omega
  · rw [collatzTZ_of_odd h, parityZ_of_odd h]
    simp only [pow_one, Nat.cast_one]
    omega

/-! ### Lemma A: the orbit formula

`ρ_j` is defined by the proof page's own indexed sum (the second
displayed form of ρ, with the exponent "#odd steps strictly after i,
before j" written division-free as a sum over `Ico (i+1) j`). -/

/-- `ρ_j` of Lemma A, in the proof page's defining sum form
`ρ_j = Σ_{0 ≤ i < j} v_i · 3^{#odd steps strictly after i} · 2^i`.
This is the traversal form; `cycleRhoZ_eq_cycleRho` below is the
bridge to the sorted-positions form (Core's `cycleRho`). -/
def cycleRhoZ (x : ℤ) (j : ℕ) : ℤ :=
  ∑ i ∈ Finset.range j,
    (parityZ (collatzTZ^[i] x) : ℤ) *
      3 ^ (∑ m ∈ Finset.Ico (i + 1) j, parityZ (collatzTZ^[m] x)) * 2 ^ i

/-- The recursion `a_{j+1} = a_j + v_j`: one more shortcut step adds
its parity to the odd-step count. -/
theorem oddStepsZ_succ (x : ℤ) (j : ℕ) :
    oddStepsZ x (j + 1) = oddStepsZ x j + parityZ (collatzTZ^[j] x) :=
  Finset.sum_range_succ _ j

/-- The recursion `ρ_{j+1} = 3^{v_j} ρ_j + 2^j v_j` (the induction
step, read off the defining sum: existing terms' exponents grow by
`v_j`, the new index contributes `2^j` iff `v_j = 1`). -/
theorem cycleRhoZ_succ (x : ℤ) (j : ℕ) :
    cycleRhoZ x (j + 1) =
      3 ^ parityZ (collatzTZ^[j] x) * cycleRhoZ x j
        + 2 ^ j * (parityZ (collatzTZ^[j] x) : ℤ) := by
  unfold cycleRhoZ
  rw [Finset.sum_range_succ, Finset.Ico_self, Finset.sum_empty, pow_zero,
    Finset.mul_sum]
  congr 1
  · refine Finset.sum_congr rfl fun i hi => ?_
    rw [Finset.sum_Ico_succ_top (Finset.mem_range.1 hi), pow_add]
    ring
  · ring

/-- **Lemma A (orbit formula)**, multiplied out:
`2^j x_j = 3^{a_j} x_0 + ρ_j` for the shortcut traversal
`x_j = T^[j](x_0)` on ℤ (the proof page's
`x_j = (3^{a_j} x_0 + ρ_j)/2^j`, division-free). -/
theorem orbit_formula (x : ℤ) (j : ℕ) :
    2 ^ j * collatzTZ^[j] x = 3 ^ oddStepsZ x j * x + cycleRhoZ x j := by
  induction j with
  | zero => simp [oddStepsZ, cycleRhoZ]
  | succ j ih =>
    calc 2 ^ (j + 1) * collatzTZ^[j + 1] x
        = 2 ^ j * (2 * collatzTZ (collatzTZ^[j] x)) := by
          rw [Function.iterate_succ_apply']; ring
      _ = 2 ^ j * (3 ^ parityZ (collatzTZ^[j] x) * collatzTZ^[j] x
            + (parityZ (collatzTZ^[j] x) : ℤ)) := by
          rw [two_mul_collatzTZ]
      _ = 3 ^ parityZ (collatzTZ^[j] x) * (2 ^ j * collatzTZ^[j] x)
            + 2 ^ j * (parityZ (collatzTZ^[j] x) : ℤ) := by
          ring
      _ = 3 ^ parityZ (collatzTZ^[j] x)
              * (3 ^ oddStepsZ x j * x + cycleRhoZ x j)
            + 2 ^ j * (parityZ (collatzTZ^[j] x) : ℤ) := by
          rw [ih]
      _ = 3 ^ (oddStepsZ x j + parityZ (collatzTZ^[j] x)) * x
            + (3 ^ parityZ (collatzTZ^[j] x) * cycleRhoZ x j
                + 2 ^ j * (parityZ (collatzTZ^[j] x) : ℤ)) := by
          rw [pow_add]; ring
      _ = 3 ^ oddStepsZ x (j + 1) * x + cycleRhoZ x (j + 1) := by
          rw [oddStepsZ_succ, cycleRhoZ_succ]

/-! ### The cycle equation, traversal form -/

/-- **The cycle equation**, traversal form: a period-`n` shortcut
traversal on ℤ (`T^[n] x = x`, period not necessarily minimal) with
`k = a_n` odd steps satisfies `x (2^n − 3^k) = ρ_n`. The
sorted-positions right-hand side `Σ_{i=1}^k 3^{k−i} 2^{q_i}` (Core's
`cycleRho`) is `cycleEquation_oddPosEmb` below. -/
theorem cycle_equation_of_periodic {x : ℤ} {n : ℕ}
    (hper : collatzTZ^[n] x = x) :
    x * (2 ^ n - 3 ^ oddStepsZ x n) = cycleRhoZ x n := by
  have h := orbit_formula x n
  rw [hper] at h
  linarith [h]

/-! ### Consequences (a) and (b) -/

/-- Each ρ-term is nonnegative. -/
private theorem cycleRhoZ_term_nonneg (x : ℤ) (j i : ℕ) :
    0 ≤ (parityZ (collatzTZ^[i] x) : ℤ) *
        3 ^ (∑ m ∈ Finset.Ico (i + 1) j, parityZ (collatzTZ^[m] x)) *
        2 ^ i := by
  positivity

/-- `ρ_n > 0` as soon as an odd step exists among the first `n`
(all terms are nonnegative and the odd step's term is positive). -/
theorem cycleRhoZ_pos {x : ℤ} {n : ℕ} (hk : 0 < oddStepsZ x n) :
    0 < cycleRhoZ x n := by
  obtain ⟨i, hi, hvi⟩ : ∃ i ∈ Finset.range n, parityZ (collatzTZ^[i] x) ≠ 0 := by
    by_contra hall
    have hz : oddStepsZ x n = 0 :=
      Finset.sum_eq_zero fun i hi => by
        by_contra hne
        exact hall ⟨i, hi, hne⟩
    omega
  have hvi1 : parityZ (collatzTZ^[i] x) = 1 := by
    have := parityZ_le_one (collatzTZ^[i] x)
    omega
  refine Finset.sum_pos' (fun i _ => cycleRhoZ_term_nonneg x n i) ⟨i, hi, ?_⟩
  rw [hvi1]
  positivity

/-- **Consequence (a)**: on the nonzero integers, a positive-period
traversal has at least one odd step: with `k = 0` the cycle equation
reads `x (2^n − 1) = 0`, forcing `n = 0`. (The prose's "n ≥ 1" half
is definitional here: a cycle has positive length by construction,
so only `k ≥ 1` carries content.) -/
theorem oddStepsZ_pos_of_periodic {x : ℤ} {n : ℕ} (hx : x ≠ 0)
    (hn : 0 < n) (hper : collatzTZ^[n] x = x) : 0 < oddStepsZ x n := by
  by_contra h
  have hk : oddStepsZ x n = 0 := by omega
  have hrho : cycleRhoZ x n = 0 := by
    refine Finset.sum_eq_zero fun i hi => ?_
    have hvi : parityZ (collatzTZ^[i] x) = 0 :=
      Finset.sum_eq_zero_iff.1 hk i hi
    rw [hvi]
    simp
  have heq := cycle_equation_of_periodic hper
  rw [hk, hrho, pow_zero] at heq
  rcases mul_eq_zero.1 heq with h0 | h0
  · exact hx h0
  · have h2 : (2 : ℤ) ^ 1 ≤ 2 ^ n := pow_le_pow_right₀ (by norm_num) hn
    norm_num at h2
    linarith [h2]

/-- **Consequence (b), positive half**: positive cycles force
`2^n > 3^k` -- `ρ_n > 0` (consequence (a) supplies the odd step),
and `x > 0` in `x (2^n − 3^k) = ρ_n` forces the bracket positive. -/
theorem two_pow_gt_three_pow_of_pos_periodic {x : ℤ} {n : ℕ}
    (hx : 0 < x) (hn : 0 < n) (hper : collatzTZ^[n] x = x) :
    3 ^ oddStepsZ x n < 2 ^ n := by
  have hk := oddStepsZ_pos_of_periodic (by omega) hn hper
  have hrho := cycleRhoZ_pos hk
  have heq := cycle_equation_of_periodic hper
  nlinarith [heq, hrho, hx]

/-- **Consequence (b), negative half**: all-negative cycles force
`2^n < 3^k` -- the same equation with `x < 0` forces the bracket
negative (`x < 0` renders "all elements negative": `x` is itself an
element, and `T` preserves sign, pinned in the fidelity file). -/
theorem two_pow_lt_three_pow_of_neg_periodic {x : ℤ} {n : ℕ}
    (hx : x < 0) (hn : 0 < n) (hper : collatzTZ^[n] x = x) :
    2 ^ n < 3 ^ oddStepsZ x n := by
  have hk := oddStepsZ_pos_of_periodic (by omega) hn hper
  have hrho := cycleRhoZ_pos hk
  have heq := cycle_equation_of_periodic hper
  nlinarith [heq, hrho, hx]

/-! ### The sorted-positions bridge (Core's `cycleRho`)

The prose's `q_1 < ⋯ < q_k` is the increasing enumeration of the
odd-step positions `{0 ≤ i < n : v_i = 1}`; Core states the cycle
equation over such an enumeration (`cycleRho`/`AdmissiblePositions`/
`CycleEquation`). The bridge: enumerate `oddPositions` by
`Finset.orderEmbOfFin` (Statement.lean's `oddPosEmb`), then reindex
`cycleRhoZ`'s defining sum. -/

/-- Summing the 0/1 parity indicator over any position set counts
its odd positions. -/
private theorem sum_parityZ_eq_card (x : ℤ) (s : Finset ℕ) :
    ∑ i ∈ s, parityZ (collatzTZ^[i] x) =
      (s.filter fun i => parityZ (collatzTZ^[i] x) = 1).card := by
  rw [← Finset.sum_filter_add_sum_filter_not s
    (fun i => parityZ (collatzTZ^[i] x) = 1)]
  have h1 : ∑ i ∈ s.filter (fun i => parityZ (collatzTZ^[i] x) = 1),
      parityZ (collatzTZ^[i] x) =
      (s.filter fun i => parityZ (collatzTZ^[i] x) = 1).card := by
    rw [Finset.card_eq_sum_ones]
    exact Finset.sum_congr rfl fun i hi => (Finset.mem_filter.1 hi).2
  have h2 : ∑ i ∈ s.filter (fun i => ¬parityZ (collatzTZ^[i] x) = 1),
      parityZ (collatzTZ^[i] x) = 0 := by
    refine Finset.sum_eq_zero fun i hi => ?_
    have hne := (Finset.mem_filter.1 hi).2
    have := parityZ_le_one (collatzTZ^[i] x)
    omega
  omega

/-- Each enumerated position lies in the odd-position set. -/
theorem oddPosEmb_mem (x : ℤ) (n : ℕ) (j : Fin (oddStepsZ x n)) :
    oddPosEmb x n j ∈ oddPositions x n :=
  Finset.orderEmbOfFin_mem _ _ j

/-- The enumeration `oddPosEmb` covers the odd-position set exactly. -/
theorem image_oddPosEmb_univ (x : ℤ) (n : ℕ) :
    Finset.image (oddPosEmb x n) Finset.univ = oddPositions x n :=
  Finset.image_orderEmbOfFin_univ _ _

/-- Enumerated positions lie below the traversal length: `q_j < n`. -/
theorem oddPosEmb_lt (x : ℤ) (n : ℕ) (j : Fin (oddStepsZ x n)) :
    oddPosEmb x n j < n := by
  have h := oddPosEmb_mem x n j
  simp only [oddPositions, Finset.mem_filter, Finset.mem_range] at h
  exact h.1

/-- The parity indicator is `1` at every enumerated odd position. -/
theorem parityZ_oddPosEmb (x : ℤ) (n : ℕ) (j : Fin (oddStepsZ x n)) :
    parityZ (collatzTZ^[oddPosEmb x n j] x) = 1 := by
  have h := oddPosEmb_mem x n j
  simp only [oddPositions, Finset.mem_filter, Finset.mem_range] at h
  exact h.2

/-- **The admissibility half**: the odd-step positions of a
traversal, increasingly enumerated, are admissible in Core's sense
(`0 ≤ q_1 < ⋯ < q_k ≤ n − 1`). -/
theorem admissiblePositions_oddPosEmb (x : ℤ) (n : ℕ) :
    AdmissiblePositions n (oddStepsZ x n) (oddPosEmb x n) :=
  ⟨(oddPosEmb x n).strictMono, fun j => oddPosEmb_lt x n j⟩

/-- Counting fact for the increasing enumeration: strictly after the
`j`-th odd position there are exactly `k − 1 − j` odd positions
(0-indexed; this is why `ρ`'s traversal exponent at `q_j` is Core's
`3^{k−1−j}`). -/
theorem sum_parityZ_Ico_oddPosEmb (x : ℤ) (n : ℕ)
    (j : Fin (oddStepsZ x n)) :
    ∑ m ∈ Finset.Ico (oddPosEmb x n j + 1) n, parityZ (collatzTZ^[m] x)
      = oddStepsZ x n - 1 - j.val := by
  rw [sum_parityZ_eq_card]
  have himg : (Finset.Ico (oddPosEmb x n j + 1) n).filter
        (fun i => parityZ (collatzTZ^[i] x) = 1) =
      (Finset.Ioi j).image (oddPosEmb x n) := by
    ext m
    simp only [Finset.mem_filter, Finset.mem_Ico, Finset.mem_image,
      Finset.mem_Ioi]
    constructor
    · rintro ⟨⟨h1, h2⟩, hpar⟩
      have hm : m ∈ Finset.image (oddPosEmb x n) Finset.univ := by
        rw [image_oddPosEmb_univ]
        simp only [oddPositions, Finset.mem_filter, Finset.mem_range]
        exact ⟨h2, hpar⟩
      obtain ⟨j', -, hj'⟩ := Finset.mem_image.1 hm
      refine ⟨j', ?_, hj'⟩
      have hlt : oddPosEmb x n j < oddPosEmb x n j' := by omega
      exact (oddPosEmb x n).lt_iff_lt.1 hlt
    · rintro ⟨j', hjj', rfl⟩
      have hlt : oddPosEmb x n j < oddPosEmb x n j' :=
        (oddPosEmb x n).strictMono hjj'
      exact ⟨⟨by omega, oddPosEmb_lt x n j'⟩, parityZ_oddPosEmb x n j'⟩
  rw [himg,
    Finset.card_image_of_injective _ (oddPosEmb x n).injective,
    Fin.card_Ioi]

/-- **The sorted-positions bridge**: the traversal-form `ρ_n` equals
Core's `cycleRho` over the increasing enumeration of the odd-step
positions -- the statement's displayed sum
`Σ_{i=1}^{k} 3^{k−i} 2^{q_i}`. -/
theorem cycleRhoZ_eq_cycleRho (x : ℤ) (n : ℕ) :
    cycleRhoZ x n = cycleRho (oddStepsZ x n) (oddPosEmb x n) := by
  have hp : ∀ i ∈ Finset.range n,
      (parityZ (collatzTZ^[i] x) : ℤ) *
          3 ^ (∑ m ∈ Finset.Ico (i + 1) n, parityZ (collatzTZ^[m] x)) *
          2 ^ i ≠ 0 →
      parityZ (collatzTZ^[i] x) = 1 := by
    intro i _ hne
    have hle := parityZ_le_one (collatzTZ^[i] x)
    by_contra hne1
    have h0 : parityZ (collatzTZ^[i] x) = 0 := by omega
    rw [h0] at hne
    simp at hne
  calc cycleRhoZ x n
      = ∑ i ∈ oddPositions x n,
          (parityZ (collatzTZ^[i] x) : ℤ) *
            3 ^ (∑ m ∈ Finset.Ico (i + 1) n, parityZ (collatzTZ^[m] x)) *
            2 ^ i := (Finset.sum_filter_of_ne hp).symm
    _ = ∑ j ∈ Finset.image (oddPosEmb x n) Finset.univ,
          (parityZ (collatzTZ^[j] x) : ℤ) *
            3 ^ (∑ m ∈ Finset.Ico (j + 1) n, parityZ (collatzTZ^[m] x)) *
            2 ^ j := by rw [image_oddPosEmb_univ]
    _ = ∑ j : Fin (oddStepsZ x n),
          (parityZ (collatzTZ^[oddPosEmb x n j] x) : ℤ) *
            3 ^ (∑ m ∈ Finset.Ico (oddPosEmb x n j + 1) n,
                  parityZ (collatzTZ^[m] x)) *
            2 ^ (oddPosEmb x n j) :=
        Finset.sum_image fun a _ b _ h => (oddPosEmb x n).injective h
    _ = cycleRho (oddStepsZ x n) (oddPosEmb x n) := by
        refine Finset.sum_congr rfl fun j _ => ?_
        rw [parityZ_oddPosEmb x n j, sum_parityZ_Ico_oddPosEmb x n j]
        simp

/-- **The exact T-cycle equation with admissible positions** (Core's
statement shape): a period-`n` shortcut traversal on ℤ satisfies
`x (2^n − 3^k) = Σ_{i=1}^{k} 3^{k−i} 2^{q_i}` with `k = a_n` and `q`
the increasing enumeration of its odd-step positions. -/
theorem cycleEquation_oddPosEmb {x : ℤ} {n : ℕ}
    (hper : collatzTZ^[n] x = x) :
    CycleEquation x n (oddStepsZ x n) (oddPosEmb x n) := by
  show x * (2 ^ n - 3 ^ oddStepsZ x n)
      = cycleRho (oddStepsZ x n) (oddPosEmb x n)
  rw [← cycleRhoZ_eq_cycleRho]
  exact cycle_equation_of_periodic hper

/-- Existential form (statement-audit convenience): some admissible
position set witnesses the exact cycle equation. -/
theorem exists_admissible_cycleEquation {x : ℤ} {n : ℕ}
    (hper : collatzTZ^[n] x = x) :
    ∃ q : Fin (oddStepsZ x n) → ℕ,
      AdmissiblePositions n (oddStepsZ x n) q ∧
        CycleEquation x n (oddStepsZ x n) q :=
  ⟨oddPosEmb x n, admissiblePositions_oddPosEmb x n,
    cycleEquation_oddPosEmb hper⟩

/-! ### Consequence (c): sharp ρ bounds

For ANY admissible position set (not only the constructed
enumeration): `q_i ≥ i − 1` and `q_i ≤ n − k + i − 1` (prose,
1-indexed; here 0-indexed `i ≤ q i ≤ n − k + i`), hence via the
factorization `Σ_{i=1}^{k} 3^{k−i} 2^{i−1} = 3^k − 2^k` the sharp
bounds `3^k − 2^k ≤ ρ ≤ 2^{n−k} (3^k − 2^k)`, with equality on the
left iff all odd steps come first and on the right iff they all
come last. -/

/-- A strictly monotone `Fin k → ℕ` grows at least like the
identity: `i ≤ q i` (the prose's `q_i ≥ i − 1`). -/
private theorem strictMono_le_apply {k : ℕ} {q : Fin k → ℕ}
    (hmono : StrictMono q) (i : Fin k) : i.val ≤ q i := by
  have H : ∀ m : ℕ, ∀ i : Fin k, i.val = m → i.val ≤ q i := by
    intro m
    induction m with
    | zero => intro i h; omega
    | succ m ih =>
      intro i h
      have hm : m < k := by omega
      have hlt : q ⟨m, hm⟩ < q i := hmono (by
        rw [Fin.lt_def]
        show m < i.val
        omega)
      have hle : m ≤ q ⟨m, hm⟩ := ih ⟨m, hm⟩ rfl
      omega
  exact H i.val i rfl

/-- Admissible positions leave room for the later ones:
`q i + (k − 1 − i) < n` (the prose's `q_i ≤ n − k + i − 1`,
division-free). -/
private theorem admissible_apply_add_lt {n k : ℕ} {q : Fin k → ℕ}
    (hq : AdmissiblePositions n k q) (i : Fin k) :
    q i + (k - 1 - i.val) < n := by
  obtain ⟨hmono, hlt⟩ := hq
  have H : ∀ d : ℕ, ∀ i : Fin k, k - 1 - i.val = d → q i + d < n := by
    intro d
    induction d with
    | zero => intro i h; simpa using hlt i
    | succ d ih =>
      intro i h
      have hi1 : i.val + 1 < k := by omega
      have hlt' : q i < q ⟨i.val + 1, hi1⟩ := hmono (by
        rw [Fin.lt_def]
        show i.val < i.val + 1
        omega)
      have hrec : q ⟨i.val + 1, hi1⟩ + d < n := ih ⟨i.val + 1, hi1⟩ (by
        show k - 1 - (i.val + 1) = d
        omega)
      omega
  exact H _ i rfl

/-- The prose's factorization identity
`Σ_{i=1}^{k} 3^{k−i} 2^{i−1} = (3^k − 2^k)/(3 − 2) = 3^k − 2^k`
(0-indexed: `Σ_{i<k} 3^{k−1−i} 2^i`). -/
theorem sum_three_pow_mul_two_pow (k : ℕ) :
    ∑ i : Fin k, (3 : ℤ) ^ (k - 1 - i.val) * 2 ^ i.val
      = 3 ^ k - 2 ^ k := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [Fin.sum_univ_castSucc]
    have hsum : ∑ i : Fin k,
        (3 : ℤ) ^ (k + 1 - 1 - (i.castSucc).val) * 2 ^ (i.castSucc).val
        = 3 * ∑ i : Fin k, (3 : ℤ) ^ (k - 1 - i.val) * 2 ^ i.val := by
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun i _ => ?_
      simp only [Fin.val_castSucc]
      have h1 : k + 1 - 1 - i.val = (k - 1 - i.val) + 1 := by
        have := i.isLt
        omega
      rw [h1, pow_succ]
      ring
    rw [hsum, ih]
    simp only [Fin.val_last, Nat.add_sub_cancel, Nat.sub_self, pow_zero,
      one_mul]
    rw [pow_succ, pow_succ]
    ring

/-- The shifted factorization: the all-odd-steps-last position set
sums to the upper bound `2^{n−k} (3^k − 2^k)`. -/
private theorem sum_three_pow_mul_two_pow_shifted (n k : ℕ) :
    ∑ i : Fin k, (3 : ℤ) ^ (k - 1 - i.val) * 2 ^ (n - k + i.val)
      = 2 ^ (n - k) * (3 ^ k - 2 ^ k) := by
  rw [← sum_three_pow_mul_two_pow k, Finset.mul_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [pow_add]
  ring

/-- **Consequence (c), lower bound**: `3^k − 2^k ≤ ρ` for any
admissible position set. -/
theorem cycleRho_lower {n k : ℕ} {q : Fin k → ℕ}
    (hq : AdmissiblePositions n k q) :
    (3 : ℤ) ^ k - 2 ^ k ≤ cycleRho k q := by
  rw [← sum_three_pow_mul_two_pow k]
  refine Finset.sum_le_sum fun i _ => ?_
  exact mul_le_mul_of_nonneg_left
    (pow_le_pow_right₀ (by norm_num)
      (strictMono_le_apply hq.1 i))
    (by positivity)

/-- **Consequence (c), upper bound**: `ρ ≤ 2^{n−k} (3^k − 2^k)` for
any admissible position set. -/
theorem cycleRho_upper {n k : ℕ} {q : Fin k → ℕ}
    (hq : AdmissiblePositions n k q) :
    cycleRho k q ≤ 2 ^ (n - k) * (3 ^ k - 2 ^ k) := by
  rw [← sum_three_pow_mul_two_pow_shifted n k]
  refine Finset.sum_le_sum fun i _ => ?_
  have h1 := admissible_apply_add_lt hq i
  have h2 := strictMono_le_apply hq.1 i
  have h3 := i.isLt
  exact mul_le_mul_of_nonneg_left
    (pow_le_pow_right₀ (by norm_num) (by omega))
    (by positivity)

/-- **Consequence (c), sharpness (left)**: `ρ = 3^k − 2^k` iff all
odd steps come first (prose `q_i = i − 1`; 0-indexed `q i = i`). -/
theorem cycleRho_eq_lower_iff {n k : ℕ} {q : Fin k → ℕ}
    (hq : AdmissiblePositions n k q) :
    cycleRho k q = 3 ^ k - 2 ^ k ↔ ∀ i : Fin k, q i = i.val := by
  rw [← sum_three_pow_mul_two_pow k]
  unfold cycleRho
  rw [eq_comm, Finset.sum_eq_sum_iff_of_le fun i _ =>
    mul_le_mul_of_nonneg_left
      (pow_le_pow_right₀ (by norm_num) (strictMono_le_apply hq.1 i))
      (by positivity)]
  constructor
  · intro h i
    have hterm := h i (Finset.mem_univ i)
    have h3 : ((3 : ℤ) ^ (k - 1 - i.val)) ≠ 0 := by positivity
    have h2 : (2 : ℤ) ^ i.val = 2 ^ (q i) := mul_left_cancel₀ h3 hterm
    have := Int.pow_right_injective (by norm_num) h2
    omega
  · intro h i _
    rw [h i]

/-- **Consequence (c), sharpness (right)**: `ρ = 2^{n−k} (3^k − 2^k)`
iff all odd steps come last (prose `q_i = n − k + i − 1`; 0-indexed
`q i = n − k + i`). -/
theorem cycleRho_eq_upper_iff {n k : ℕ} {q : Fin k → ℕ}
    (hq : AdmissiblePositions n k q) :
    cycleRho k q = 2 ^ (n - k) * (3 ^ k - 2 ^ k) ↔
      ∀ i : Fin k, q i = n - k + i.val := by
  rw [← sum_three_pow_mul_two_pow_shifted n k]
  unfold cycleRho
  rw [Finset.sum_eq_sum_iff_of_le fun i _ =>
    mul_le_mul_of_nonneg_left
      (pow_le_pow_right₀ (by norm_num) (by
        have h1 := admissible_apply_add_lt hq i
        have h2 := strictMono_le_apply hq.1 i
        have h3 := i.isLt
        omega))
      (by positivity)]
  constructor
  · intro h i
    have hterm := h i (Finset.mem_univ i)
    have h3 : ((3 : ℤ) ^ (k - 1 - i.val)) ≠ 0 := by positivity
    have h2 : (2 : ℤ) ^ (q i) = 2 ^ (n - k + i.val) :=
      mul_left_cancel₀ h3 hterm
    exact Int.pow_right_injective (by norm_num) h2
  · intro h i _
    rw [h i]

/-! ### Consequence (d): minimum normalization

Rotating a minimal-period cycle on ℤ+ to start at its least element
`x_min`: `x_min` is odd (an even minimum would halve strictly below
itself), hence `q_1 = 0`, and `x_min = ρ_n/(2^n − 3^k)` with the
transported bounds -- stated division-free through the cycle
equation, with the bracket's positivity (consequence (b)) recorded
alongside. "Rotation" is hypothesis-level: the statement takes the
cycle at its minimum (`x ≤ T^[j] x` for `j < n`); that some rotation
of any positive cycle starts at its minimum is the trivial
observation that the orbit is finite and its minimum is a cycle
element of the same period. -/

/-- `T` preserves strict positivity on ℤ (so a positive cycle stays
positive: the prose's "cycle on Z+"). -/
theorem collatzTZ_pos {x : ℤ} (hx : 0 < x) : 0 < collatzTZ x := by
  rcases Int.emod_two_eq_zero_or_one x with h | h
  · rw [collatzTZ_of_even h]
    omega
  · rw [collatzTZ_of_odd h]
    omega

/-- The whole traversal of a positive start is positive. -/
theorem iterate_collatzTZ_pos {x : ℤ} (hx : 0 < x) (j : ℕ) :
    0 < collatzTZ^[j] x := by
  induction j with
  | zero => simpa using hx
  | succ j ih =>
    rw [Function.iterate_succ_apply']
    exact collatzTZ_pos ih

/-- `T` preserves strict negativity on ℤ (so `x < 0` renders the
statement's "all elements negative", pinned in the fidelity file). -/
theorem collatzTZ_neg {x : ℤ} (hx : x < 0) : collatzTZ x < 0 := by
  rcases Int.emod_two_eq_zero_or_one x with h | h
  · rw [collatzTZ_of_even h]
    omega
  · rw [collatzTZ_of_odd h]
    omega

/-- The whole traversal of a negative start is negative. -/
theorem iterate_collatzTZ_neg {x : ℤ} (hx : x < 0) (j : ℕ) :
    collatzTZ^[j] x < 0 := by
  induction j with
  | zero => simpa using hx
  | succ j ih =>
    rw [Function.iterate_succ_apply']
    exact collatzTZ_neg ih

/-- **Consequence (d), oddness**: the least element of a positive
cycle is odd (an even minimum halves strictly below itself). -/
theorem min_odd_of_periodic {x : ℤ} {n : ℕ} (hx : 0 < x) (hn : 0 < n)
    (hper : collatzTZ^[n] x = x)
    (hmin : ∀ j < n, x ≤ collatzTZ^[j] x) : x % 2 = 1 := by
  rcases Int.emod_two_eq_zero_or_one x with h | h
  · exfalso
    have hlt : collatzTZ x < x := by
      rw [collatzTZ_of_even h]
      omega
    by_cases h1 : 1 < n
    · have hle := hmin 1 h1
      rw [Function.iterate_one] at hle
      linarith
    · have hn1 : n = 1 := by omega
      subst hn1
      rw [Function.iterate_one] at hper
      linarith [hper.ge]
  · exact h

/-- **Consequence (d), `q_1 = 0`**: for an odd starting point the
first odd-step position is `0`. -/
theorem oddPosEmb_zero {x : ℤ} {n : ℕ} (hodd : x % 2 = 1) (hn : 0 < n)
    (hk : 0 < oddStepsZ x n) :
    oddPosEmb x n ⟨0, hk⟩ = 0 := by
  have h0 : (0 : ℕ) ∈ oddPositions x n := by
    simp only [oddPositions, Finset.mem_filter, Finset.mem_range]
    exact ⟨hn, by simpa using parityZ_of_odd hodd⟩
  have h0img : (0 : ℕ) ∈ Finset.image (oddPosEmb x n) Finset.univ := by
    rw [image_oddPosEmb_univ]
    exact h0
  obtain ⟨j', -, hj'⟩ := Finset.mem_image.1 h0img
  have hle : oddPosEmb x n ⟨0, hk⟩ ≤ oddPosEmb x n j' :=
    (oddPosEmb x n).monotone (by
      rw [Fin.le_def]
      show 0 ≤ j'.val
      omega)
  exact Nat.le_antisymm (hle.trans hj'.le) (Nat.zero_le _)

/-- **Consequence (d), minimum normalization**, division-free: the
minimum `x` of a positive period-`n` cycle is odd, its first odd
position is `q_1 = 0`, the bracket `2^n − 3^k` is positive
(consequence (b)), and the cycle equation plus consequence (c) pin
`x` to `ρ/(2^n − 3^k)` within the sharp bounds -- all through the
equation `x (2^n − 3^k) = ρ`, so no division appears. -/
theorem min_normalization {x : ℤ} {n : ℕ} (hx : 0 < x) (hn : 0 < n)
    (hper : collatzTZ^[n] x = x)
    (hmin : ∀ j < n, x ≤ collatzTZ^[j] x) :
    x % 2 = 1 ∧
    (∀ hk : 0 < oddStepsZ x n, oddPosEmb x n ⟨0, hk⟩ = 0) ∧
    0 < 2 ^ n - (3 : ℤ) ^ oddStepsZ x n ∧
    (3 : ℤ) ^ oddStepsZ x n - 2 ^ oddStepsZ x n
        ≤ x * (2 ^ n - 3 ^ oddStepsZ x n) ∧
    x * (2 ^ n - 3 ^ oddStepsZ x n)
        ≤ 2 ^ (n - oddStepsZ x n)
            * ((3 : ℤ) ^ oddStepsZ x n - 2 ^ oddStepsZ x n) := by
  have hodd := min_odd_of_periodic hx hn hper hmin
  have heq : x * (2 ^ n - 3 ^ oddStepsZ x n)
      = cycleRho (oddStepsZ x n) (oddPosEmb x n) :=
    cycleEquation_oddPosEmb hper
  have hadm := admissiblePositions_oddPosEmb x n
  have hbr : (0 : ℤ) < 2 ^ n - 3 ^ oddStepsZ x n := by
    have := two_pow_gt_three_pow_of_pos_periodic hx hn hper
    linarith
  refine ⟨hodd, fun hk => oddPosEmb_zero hodd hn hk, hbr, ?_, ?_⟩
  · rw [heq]
    exact cycleRho_lower hadm
  · rw [heq]
    exact cycleRho_upper hadm

end Collatz

namespace Collatz.L2

theorem claim : L2.statement :=
  ⟨fun x n hper =>
     ⟨admissiblePositions_oddPosEmb x n, cycleEquation_oddPosEmb hper⟩,
   fun _ _ hx hn hper => oddStepsZ_pos_of_periodic hx hn hper,
   fun _ _ hx hn hper => two_pow_gt_three_pow_of_pos_periodic hx hn hper,
   fun _ _ hx hn hper => two_pow_lt_three_pow_of_neg_periodic hx hn hper,
   fun _ _ _ hq =>
     ⟨⟨cycleRho_lower hq, cycleRho_upper hq⟩,
      cycleRho_eq_lower_iff hq, cycleRho_eq_upper_iff hq⟩,
   fun _ _ hx hn hper hmin => min_normalization hx hn hper hmin⟩

end Collatz.L2
