/-
Collatz/G2Divergence/L581_SupercriticalCountEscape/Content.lean
-- plain kernel content for the PI core of L581.

This is deliberately a hypothesis-form fragment, not a claim surface:
`L581RatioEscape` is the single interface through which the filed
L326(iii) input enters.  All other declarations below are proved from
the positive shortcut-orbit recurrence and elementary finite-order
arithmetic.  The mechanical-word corollary on the L581 card is outside
this module's scope.
-/
import Collatz.Wall.L260_ScheduleRigidity.Proof
import Mathlib.Data.Nat.Nth
import Mathlib.Tactic

namespace Collatz

set_option maxHeartbeats 2000000

/-! ## Tail-window coordinates from the L581 card -/

/-- The parity word of the tail at `r`, read before each shortcut step. -/
def l581W (x : ℕ → ℤ) (r j : ℕ) : Bool :=
  decide (Odd (x (r + j)))

/-- `O(N)`: number of odd letters among the first `N` tail letters. -/
def l581O (x : ℕ → ℤ) (r N : ℕ) : ℕ :=
  ((Finset.range N).filter fun j => Odd (x (r + j))).card

/-- `A(N) = 3^{O(N)}/2^N`, in exact rational arithmetic. -/
def l581A (x : ℕ → ℤ) (r N : ℕ) : ℚ :=
  (3 : ℚ) ^ l581O x r N / (2 : ℚ) ^ N

/-- Membership in the positive-time tame inventory `T_W`. -/
def L581Tame (x : ℕ → ℤ) (r W N : ℕ) : Prop :=
  1 ≤ N ∧ l581A x r N ≤ (2 : ℚ) ^ W

/-- The strict supercritical inventory below the endpoint `N`. -/
def l581SupercriticalIndices (x : ℕ → ℤ) (r N : ℕ) : Finset ℕ :=
  (Finset.range N).filter fun j =>
    Odd (x (r + j)) ∧ l581A x r j < l581A x r N

/-- `ν(N)`: cardinality of the strict supercritical inventory. -/
def l581Nu (x : ℕ → ℤ) (r N : ℕ) : ℕ :=
  (l581SupercriticalIndices x r N).card

/-- The strict supercritical mass, including the filed factor `1/3`. -/
def l581S (x : ℕ → ℤ) (r N : ℕ) : ℚ :=
  (l581A x r N / 3) *
    ∑ j ∈ l581SupercriticalIndices x r N, 1 / l581A x r j

/-- The finite candidate set whose maximum defines `Ψ`; adjoining
`{0}` makes it nonempty even when no positive tame time is visible. -/
noncomputable def l581PsiCandidates
    (x : ℕ → ℤ) (r W M : ℕ) : Finset ℚ := by
  classical
  exact
    (((Finset.range (M + 1)).filter fun N => L581Tame x r W N).image
      fun N => l581S x r N) ∪ {0}

/-- `Ψ^{sc}_{r,W}(M) = max ({S(N) : N ≤ M, N ∈ T_W} ∪ {0})`. -/
noncomputable def l581Psi (x : ℕ → ℤ) (r W M : ℕ) : ℚ := by
  classical
  exact (l581PsiCandidates x r W M).max' (by
      refine ⟨0, ?_⟩
      simp [l581PsiCandidates])

/-- Cofinality rendering of "`T_W` is infinite". -/
def L581TameCofinal (x : ℕ → ℤ) (r W : ℕ) : Prop :=
  ∀ M : ℕ, ∃ N : ℕ, M ≤ N ∧ L581Tame x r W N

/-- The orbit sequence is eventually periodic when a positive period
works from some time onward. -/
def L581EventuallyPeriodic (x : ℕ → ℤ) : Prop :=
  ∃ a p : ℕ, 1 ≤ p ∧ ∀ k : ℕ, x (a + k + p) = x (a + k)

/-! ## The L325(c) factorization bridge and the L326(iii) interface -/

/-- `dt_p`: the T-clock time of the `p`-th odd point of the tail.
For positive shortcut orbits the underlying set is infinite; that fact
is proved below before any theorem uses the enumeration. -/
noncomputable def l581OddTime (x : ℕ → ℤ) (r p : ℕ) : ℕ :=
  Nat.nth (fun N => Odd (x (r + N))) p

/-- `x_p`: the `p`-th odd point of the tail. -/
noncomputable def l581OddPoint (x : ℕ → ℤ) (r p : ℕ) : ℤ :=
  x (r + l581OddTime x r p)

/-- Multiplier elapsed from the first odd point to the `p`-th odd
point.  This is the odd-point-coordinate `A(dt_p)` in L325(c). -/
noncomputable def l581OddA (x : ℕ → ℤ) (r p : ℕ) : ℚ :=
  l581A x (r + l581OddTime x r 0)
    (l581OddTime x r p - l581OddTime x r 0)

/-- The L326 odd-point product
`P_p = ∏_{j<p} (1 + 1/(3x_j))`. -/
noncomputable def l581OddP (x : ℕ → ℤ) (r p : ℕ) : ℚ :=
  (Finset.range p).prod fun j =>
    1 + 1 / (3 * (l581OddPoint x r j : ℚ))

/-- The L326 odd-point ratio `R_p = x_p/(x_0 P_p)`. -/
noncomputable def l581OddR (x : ℕ → ℤ) (r p : ℕ) : ℚ :=
  (l581OddPoint x r p : ℚ) /
    ((l581OddPoint x r 0 : ℚ) * l581OddP x r p)

/-- The finite product `P_N` on the T-clock.  Even positions contribute
the neutral factor, so this is the same product as the odd-point product
through time `N`. -/
def l581P (x : ℕ → ℤ) (r N : ℕ) : ℚ :=
  ∏ j ∈ Finset.range N,
    if Odd (x (r + j)) then
      1 + 1 / (3 * (x (r + j) : ℚ))
    else 1

/-- The ratio written on the T-clock and based at the tail value `x_r`.
The bridge below relates it to the filed odd-point ratio. -/
def l581R (x : ℕ → ℤ) (r N : ℕ) : ℚ :=
  (x (r + N) : ℚ) / ((x r : ℚ) * l581P x r N)

/-- Hypothesis-form rendering of the one L326(iii) consumption.
Pairwise distinct odd-point values are supplied explicitly; the
conclusion is cofinal unboundedness in the odd-point index. -/
def L581RatioEscape (x : ℕ → ℤ) (r : ℕ) : Prop :=
  Function.Injective (l581OddPoint x r) →
    ∀ (B : ℚ) (q : ℕ), ∃ N : ℕ,
      q ≤ N ∧ B ≤ l581OddR x r N

/-! ## Elementary recurrences and positivity -/

@[simp] theorem l581W_eq_true_iff (x : ℕ → ℤ) (r j : ℕ) :
    l581W x r j = true ↔ Odd (x (r + j)) := by
  simp [l581W]

@[simp] theorem l581O_zero (x : ℕ → ℤ) (r : ℕ) :
    l581O x r 0 = 0 := by
  simp [l581O]

theorem l581O_succ_odd {x : ℕ → ℤ} {r N : ℕ}
    (hodd : Odd (x (r + N))) :
    l581O x r (N + 1) = l581O x r N + 1 := by
  rw [l581O, l581O, Finset.range_add_one, Finset.filter_insert]
  simp [hodd]

theorem l581O_succ_even {x : ℕ → ℤ} {r N : ℕ}
    (heven : ¬ Odd (x (r + N))) :
    l581O x r (N + 1) = l581O x r N := by
  rw [l581O, l581O, Finset.range_add_one, Finset.filter_insert]
  simp [heven]

/-- Odd-letter counts concatenate across adjacent tail windows. -/
theorem l581O_add (x : ℕ → ℤ) (r m n : ℕ) :
    l581O x r (m + n) =
      l581O x r m + l581O x (r + m) n := by
  induction n with
  | zero => simp
  | succ n ih =>
      by_cases hodd : Odd (x (r + (m + n)))
      · have hodd' : Odd (x ((r + m) + n)) := by
          simpa [Nat.add_assoc] using hodd
        rw [show m + (n + 1) = (m + n) + 1 by omega,
          l581O_succ_odd hodd, ih, l581O_succ_odd hodd']
        omega
      · have heven' : ¬ Odd (x ((r + m) + n)) := by
          simpa [Nat.add_assoc] using hodd
        rw [show m + (n + 1) = (m + n) + 1 by omega,
          l581O_succ_even hodd, ih, l581O_succ_even heven']

theorem l581A_pos (x : ℕ → ℤ) (r N : ℕ) :
    0 < l581A x r N := by
  simp [l581A]

/-- Multipliers concatenate across adjacent tail windows. -/
theorem l581A_add (x : ℕ → ℤ) (r m n : ℕ) :
    l581A x r (m + n) =
      l581A x r m * l581A x (r + m) n := by
  simp only [l581A, l581O_add, pow_add]
  ring

theorem l581A_succ_odd {x : ℕ → ℤ} {r N : ℕ}
    (hodd : Odd (x (r + N))) :
    l581A x r (N + 1) = (3 / 2 : ℚ) * l581A x r N := by
  rw [l581A, l581A, l581O_succ_odd hodd, pow_succ, pow_succ]
  ring

theorem l581A_succ_even {x : ℕ → ℤ} {r N : ℕ}
    (heven : ¬ Odd (x (r + N))) :
    l581A x r (N + 1) = (1 / 2 : ℚ) * l581A x r N := by
  rw [l581A, l581A, l581O_succ_even heven, pow_succ]
  ring

theorem l581P_zero (x : ℕ → ℤ) (r : ℕ) :
    l581P x r 0 = 1 := by
  simp [l581P]

theorem l581P_succ_odd {x : ℕ → ℤ} {r N : ℕ}
    (hodd : Odd (x (r + N))) :
    l581P x r (N + 1) =
      l581P x r N * (1 + 1 / (3 * (x (r + N) : ℚ))) := by
  simp [l581P, Finset.prod_range_succ, hodd]

theorem l581P_succ_even {x : ℕ → ℤ} {r N : ℕ}
    (heven : ¬ Odd (x (r + N))) :
    l581P x r (N + 1) = l581P x r N := by
  simp [l581P, Finset.prod_range_succ, heven]

theorem l581P_pos {x : ℕ → ℤ} (hpos : ∀ n, 1 ≤ x n) (r N : ℕ) :
    0 < l581P x r N := by
  unfold l581P
  apply Finset.prod_pos
  intro j hj
  split
  · have hx := hpos (r + j)
    have hxq : (0 : ℚ) < (x (r + j) : ℚ) := by
      exact_mod_cast (show (0 : ℤ) < x (r + j) by omega)
    positivity
  · norm_num

theorem l581_tail_step {x : ℕ → ℤ}
    (hT : ∀ n, x (n + 1) = TInt 3 1 (x n)) (r N : ℕ) :
    x (r + (N + 1)) = TInt 3 1 (x (r + N)) := by
  simpa [Nat.add_assoc] using hT (r + N)

theorem l581_tail_step_odd_q {x : ℕ → ℤ}
    (hpos : ∀ n, 1 ≤ x n)
    (hT : ∀ n, x (n + 1) = TInt 3 1 (x n))
    {r N : ℕ} (hodd : Odd (x (r + N))) :
    (x (r + (N + 1)) : ℚ) =
      (3 / 2 : ℚ) * (x (r + N) : ℚ) *
        (1 + 1 / (3 * (x (r + N) : ℚ))) := by
  have hstep :=
    TInt_of_odd (q := (3 : ℤ)) (c := (1 : ℤ))
      ⟨1, by norm_num⟩ ⟨0, by norm_num⟩ hodd
  rw [← l581_tail_step hT r N] at hstep
  have hstepq :
      (2 : ℚ) * (x (r + (N + 1)) : ℚ) =
        3 * (x (r + N) : ℚ) + 1 := by
    exact_mod_cast hstep
  have hx0 : (x (r + N) : ℚ) ≠ 0 := by
    have hx := hpos (r + N)
    exact_mod_cast (show x (r + N) ≠ 0 by omega)
  calc
    (x (r + (N + 1)) : ℚ) =
        (3 * (x (r + N) : ℚ) + 1) / 2 := by linarith
    _ = (3 / 2 : ℚ) * (x (r + N) : ℚ) *
          (1 + 1 / (3 * (x (r + N) : ℚ))) := by
      field_simp [hx0]

theorem l581_tail_step_even_q {x : ℕ → ℤ}
    (hT : ∀ n, x (n + 1) = TInt 3 1 (x n))
    {r N : ℕ} (heven : ¬ Odd (x (r + N))) :
    (x (r + (N + 1)) : ℚ) =
      (1 / 2 : ℚ) * (x (r + N) : ℚ) := by
  have hstep := TInt_of_even (q := (3 : ℤ)) (c := (1 : ℤ)) heven
  rw [← l581_tail_step hT r N] at hstep
  have hstepq :
      (2 : ℚ) * (x (r + (N + 1)) : ℚ) = (x (r + N) : ℚ) := by
    exact_mod_cast hstep
  linarith

/-- Inline L325(c) bridge: the exact multiplier/product
factorization on every tail prefix. -/
theorem l581_l325c_factorization {x : ℕ → ℤ}
    (hpos : ∀ n, 1 ≤ x n)
    (hT : ∀ n, x (n + 1) = TInt 3 1 (x n))
    (r : ℕ) :
    ∀ N : ℕ,
      (x (r + N) : ℚ) =
        (x r : ℚ) * l581A x r N * l581P x r N
  | 0 => by simp [l581A, l581P]
  | N + 1 => by
      by_cases hodd : Odd (x (r + N))
      · rw [l581A_succ_odd hodd, l581P_succ_odd hodd,
          l581_tail_step_odd_q hpos hT hodd,
          l581_l325c_factorization hpos hT r N]
        ring
      · rw [l581A_succ_even hodd, l581P_succ_even hodd,
          l581_tail_step_even_q hT hodd,
          l581_l325c_factorization hpos hT r N]
        ring

/-- At every (hence at every odd-point) time the ratio is exactly the
tail multiplier. -/
theorem l581R_eq_A {x : ℕ → ℤ}
    (hpos : ∀ n, 1 ≤ x n)
    (hT : ∀ n, x (n + 1) = TInt 3 1 (x n))
    (r N : ℕ) :
    l581R x r N = l581A x r N := by
  rw [l581R, l581_l325c_factorization hpos hT r N]
  have hx0 : (x r : ℚ) ≠ 0 := by
    have hx := hpos r
    exact_mod_cast (show x r ≠ 0 by omega)
  have hp0 : l581P x r N ≠ 0 := ne_of_gt (l581P_pos hpos r N)
  field_simp [hx0, hp0]

/-! ## Nonperiodicity and the cofinal odd tame inventory -/

/-- Equal values on a deterministic T-orbit have equal futures. -/
theorem l581_future_eq_of_eq {x : ℕ → ℤ}
    (hT : ∀ n, x (n + 1) = TInt 3 1 (x n))
    {i j : ℕ} (hij : x i = x j) :
    ∀ k : ℕ, x (i + k) = x (j + k)
  | 0 => by simpa using hij
  | k + 1 => by
      rw [show i + (k + 1) = (i + k) + 1 by omega,
        show j + (k + 1) = (j + k) + 1 by omega,
        hT, hT, l581_future_eq_of_eq hT hij k]

/-- A non-eventually-periodic deterministic orbit has pairwise
distinct values.  This is the filed repeated-value-closes-a-cycle
argument, with all quantifiers exposed. -/
theorem l581_injective_of_not_eventually_periodic {x : ℕ → ℤ}
    (hT : ∀ n, x (n + 1) = TInt 3 1 (x n))
    (haper : ¬ L581EventuallyPeriodic x) :
    Function.Injective x := by
  intro i j hij
  by_contra hne
  rcases lt_or_gt_of_ne hne with hijlt | hjilt
  · apply haper
    refine ⟨i, j - i, by omega, ?_⟩
    intro k
    have hf := l581_future_eq_of_eq hT hij k
    have hidx : i + k + (j - i) = j + k := by omega
    rw [hidx]
    exact hf.symm
  · apply haper
    refine ⟨j, i - j, by omega, ?_⟩
    intro k
    have hf := l581_future_eq_of_eq hT hij.symm k
    have hidx : j + k + (i - j) = i + k := by omega
    rw [hidx]
    exact hf.symm

/-- Every positive shortcut orbit has an odd point at or after every
time.  An all-even tail would be a strictly decreasing infinite
sequence of positive integers. -/
theorem l581_exists_odd_ge {x : ℕ → ℤ}
    (hpos : ∀ n, 1 ≤ x n)
    (hT : ∀ n, x (n + 1) = TInt 3 1 (x n))
    (q : ℕ) :
    ∃ j : ℕ, q ≤ j ∧ Odd (x j) := by
  by_contra hnone
  push Not at hnone
  have heven : ∀ k : ℕ, ¬ Odd (x (q + k)) := by
    intro k
    exact hnone (q + k) (by omega)
  have hdesc : ∀ k : ℕ, x (q + (k + 1)) < x (q + k) := by
    intro k
    have hs := TInt_of_even (q := (3 : ℤ)) (c := (1 : ℤ)) (heven k)
    have ht := hT (q + k)
    have heq : 2 * x (q + (k + 1)) = x (q + k) := by
      rw [show q + (k + 1) = (q + k) + 1 by omega, ht]
      exact hs
    have hp := hpos (q + (k + 1))
    omega
  have hbound : ∀ k : ℕ, x (q + k) + (k : ℤ) ≤ x q := by
    intro k
    induction k with
    | zero => simp
    | succ k ih =>
        have hd := hdesc k
        push_cast
        omega
  let K : ℕ := (x q).toNat + 1
  have hb := hbound K
  have hx := hpos q
  have hxcast : ((x q).toNat : ℤ) = x q :=
    Int.toNat_of_nonneg (by omega)
  have hpK := hpos (q + K)
  have hKcast : (K : ℤ) = x q + 1 := by
    dsimp [K]
    rw [hxcast]
  omega

/-- The set of odd T-clock times of every positive shortcut tail is
infinite.  This licenses the canonical `Nat.nth` enumeration used in
the H326 interface. -/
theorem l581_tail_odd_times_infinite {x : ℕ → ℤ}
    (hpos : ∀ n, 1 ≤ x n)
    (hT : ∀ n, x (n + 1) = TInt 3 1 (x n))
    (r : ℕ) :
    {N : ℕ | Odd (x (r + N))}.Infinite := by
  apply Set.infinite_of_forall_exists_gt
  intro a
  obtain ⟨J, hJ, hodd⟩ :=
    l581_exists_odd_ge hpos hT (r + a + 1)
  have hrJ : r ≤ J := by omega
  refine ⟨J - r, ?_, by omega⟩
  simpa [Nat.add_sub_of_le hrJ] using hodd

/-- Whole-orbit injectivity restricts to injectivity of the canonical
odd-point sequence. -/
theorem l581OddPoint_injective {x : ℕ → ℤ}
    (hpos : ∀ n, 1 ≤ x n)
    (hT : ∀ n, x (n + 1) = TInt 3 1 (x n))
    (hinj : Function.Injective x)
    (r : ℕ) :
    Function.Injective (l581OddPoint x r) := by
  have hinf := l581_tail_odd_times_infinite hpos hT r
  intro p q hpq
  have hglobal :
      r + l581OddTime x r p = r + l581OddTime x r q := by
    apply hinj
    simpa [l581OddPoint] using hpq
  have htime :
      l581OddTime x r p = l581OddTime x r q :=
    Nat.add_left_cancel hglobal
  apply Nat.nth_injective hinf
  simpa [l581OddTime] using htime

/-- Before the `p`-th member of an infinite decidable subset of `ℕ`,
the filtered product is exactly the product over its first `p`
enumerated members. -/
theorem l581_prod_before_nth_of_infinite
    {pred : ℕ → Prop} [DecidablePred pred]
    (hinf : (setOf pred).Infinite) (f : ℕ → ℚ) :
    ∀ p : ℕ,
      (∏ j ∈ (Finset.range (Nat.nth pred p)).filter pred, f j) =
        ∏ k ∈ Finset.range p, f (Nat.nth pred k)
  | 0 => by
      have hcard :
          ((Finset.range (Nat.nth pred 0)).filter pred).card = 0 := by
        rw [← Nat.count_eq_card_filter_range]
        exact Nat.count_nth_zero pred
      have hempty :
          (Finset.range (Nat.nth pred 0)).filter pred = ∅ :=
        Finset.card_eq_zero.mp hcard
      simp [hempty]
  | p + 1 => by
      have hnot :
          Nat.nth pred p ∉
            (Finset.range (Nat.nth pred p)).filter pred := by
        simp
      rw [Nat.filter_range_nth_eq_insert_of_infinite hinf p,
        Finset.prod_insert hnot,
        l581_prod_before_nth_of_infinite hinf f p,
        Finset.prod_range_succ]
      ac_rfl

/-- The T-clock product at the `p`-th odd time is literally the filed
odd-point product over the preceding `p` odd points. -/
theorem l581P_at_oddTime_eq_oddP {x : ℕ → ℤ} {r : ℕ}
    (hinf : {N : ℕ | Odd (x (r + N))}.Infinite) (p : ℕ) :
    l581P x r (l581OddTime x r p) = l581OddP x r p := by
  classical
  let pred : ℕ → Prop := fun N => Odd (x (r + N))
  let f : ℕ → ℚ :=
    fun N => 1 + 1 / (3 * (x (r + N) : ℚ))
  have hinf' : (Set.ofPred pred).Infinite := by
    simpa [pred] using hinf
  rw [l581P, ← Finset.prod_filter]
  simpa [l581OddP, l581OddPoint, l581OddTime, pred, f] using
    l581_prod_before_nth_of_infinite hinf' f p

/-- Exact bridge from the filed odd-point ratio to the tail multiplier.
The fixed factor is the first odd point divided by the tail base. -/
theorem l581A_oddTime_eq_oddR_mul {x : ℕ → ℤ}
    (hpos : ∀ n, 1 ≤ x n)
    (hT : ∀ n, x (n + 1) = TInt 3 1 (x n))
    (r p : ℕ) :
    l581A x r (l581OddTime x r p) =
      l581OddR x r p *
        ((l581OddPoint x r 0 : ℚ) / (x r : ℚ)) := by
  have hinf := l581_tail_odd_times_infinite hpos hT r
  have hP := l581P_at_oddTime_eq_oddP (x := x) (r := r) hinf p
  have hxr0 : (x r : ℚ) ≠ 0 := by
    have hx := hpos r
    exact_mod_cast (show x r ≠ 0 by omega)
  have hxfirst0 : (l581OddPoint x r 0 : ℚ) ≠ 0 := by
    have hx := hpos (r + l581OddTime x r 0)
    exact_mod_cast (show l581OddPoint x r 0 ≠ 0 by
      simpa [l581OddPoint] using (show x (r + l581OddTime x r 0) ≠ 0 by omega))
  have hp0 : l581OddP x r p ≠ 0 := by
    rw [← hP]
    exact ne_of_gt (l581P_pos hpos r (l581OddTime x r p))
  rw [← l581R_eq_A hpos hT r (l581OddTime x r p)]
  unfold l581R l581OddR l581OddPoint
  rw [hP]
  field_simp [hxr0, hxfirst0, hp0]
  have hxfirst0' :
      (x (r + l581OddTime x r 0) : ℚ) ≠ 0 := by
    simpa [l581OddPoint] using hxfirst0
  exact (mul_div_cancel_right₀
    (x (r + l581OddTime x r p) : ℚ) hxfirst0').symm

/-- The ratio at the first odd point is one. -/
theorem l581OddR_zero {x : ℕ → ℤ}
    (hpos : ∀ n, 1 ≤ x n) (r : ℕ) :
    l581OddR x r 0 = 1 := by
  have hx0 : (l581OddPoint x r 0 : ℚ) ≠ 0 := by
    exact_mod_cast (show l581OddPoint x r 0 ≠ 0 by
      simpa [l581OddPoint] using
        (show x (r + l581OddTime x r 0) ≠ 0 by
          have := hpos (r + l581OddTime x r 0)
          omega))
  simp [l581OddR, l581OddP, hx0]

/-- Exact odd-point form of the inline L325(c) bridge:
`R_p = A(dt_p)` when the multiplier clock is based at the first odd
point. -/
theorem l581OddR_eq_oddA {x : ℕ → ℤ}
    (hpos : ∀ n, 1 ≤ x n)
    (hT : ∀ n, x (n + 1) = TInt 3 1 (x n))
    (r p : ℕ) :
    l581OddR x r p = l581OddA x r p := by
  have hinf := l581_tail_odd_times_infinite hpos hT r
  have ht0p :
      l581OddTime x r 0 ≤ l581OddTime x r p := by
    unfold l581OddTime
    exact Nat.nth_monotone hinf (Nat.zero_le p)
  have hsplit :=
    l581A_add x r (l581OddTime x r 0)
      (l581OddTime x r p - l581OddTime x r 0)
  have hsum :
      l581OddTime x r 0 +
          (l581OddTime x r p - l581OddTime x r 0) =
        l581OddTime x r p := by
    omega
  rw [hsum] at hsplit
  change
    l581A x r (l581OddTime x r p) =
      l581A x r (l581OddTime x r 0) * l581OddA x r p at hsplit
  have hfull := l581A_oddTime_eq_oddR_mul hpos hT r p
  have hbase := l581A_oddTime_eq_oddR_mul hpos hT r 0
  rw [l581OddR_zero hpos r, one_mul] at hbase
  rw [hfull, hbase] at hsplit
  have hCpos :
      (0 : ℚ) <
        (l581OddPoint x r 0 : ℚ) / (x r : ℚ) := by
    apply div_pos
    · exact_mod_cast (show (0 : ℤ) < l581OddPoint x r 0 by
        simpa [l581OddPoint] using
          (show (0 : ℤ) < x (r + l581OddTime x r 0) by
            have := hpos (r + l581OddTime x r 0)
            omega))
    · exact_mod_cast (show (0 : ℤ) < x r by
        have := hpos r
        omega)
  nlinarith

/-- If all tail letters from `N` through `N+d-1` are even, then the
multiplier at `N+d` is no larger than the multiplier at `N`. -/
theorem l581A_le_of_even_interval {x : ℕ → ℤ} {r N d : ℕ}
    (heven : ∀ e < d, ¬ Odd (x (r + (N + e)))) :
    l581A x r (N + d) ≤ l581A x r N := by
  induction d with
  | zero => simp
  | succ d ih =>
      have hprev : l581A x r (N + d) ≤ l581A x r N :=
        ih (fun e he => heven e (by omega))
      have hed : ¬ Odd (x (r + (N + d))) := heven d (by omega)
      rw [show N + (d + 1) = (N + d) + 1 by omega,
        l581A_succ_even hed]
      have hp := l581A_pos x r (N + d)
      linarith

/-- Lemma 0 in cofinal form: from every cutoff there is an odd time
whose multiplier is at most `2^W`. -/
theorem l581_odd_tame_cofinal {x : ℕ → ℤ}
    (hpos : ∀ n, 1 ≤ x n)
    (hT : ∀ n, x (n + 1) = TInt 3 1 (x n))
    {r W : ℕ} (htame : L581TameCofinal x r W) :
    ∀ q : ℕ, ∃ j : ℕ,
      q ≤ j ∧ Odd (x (r + j)) ∧ l581A x r j ≤ (2 : ℚ) ^ W := by
  intro q
  obtain ⟨N, hqN, hNtame⟩ := htame q
  obtain ⟨J, hNJ, hJodd⟩ := l581_exists_odd_ge hpos hT (r + N)
  have hex : ∃ d : ℕ, Odd (x (r + (N + d))) := by
    refine ⟨J - (r + N), ?_⟩
    have hidx : r + (N + (J - (r + N))) = J := by omega
    rw [hidx]
    exact hJodd
  let d := Nat.find hex
  have hdodd : Odd (x (r + (N + d))) := Nat.find_spec hex
  have hdeven : ∀ e < d, ¬ Odd (x (r + (N + e))) := by
    intro e he
    exact Nat.find_min hex he
  refine ⟨N + d, by omega, hdodd, ?_⟩
  exact (l581A_le_of_even_interval hdeven).trans hNtame.2

/-- Finite set of odd tail times below `K` with multiplier at most the
width-`W` floor. -/
def l581OddTameIndices (x : ℕ → ℤ) (r W K : ℕ) : Finset ℕ :=
  (Finset.range K).filter fun j =>
    Odd (x (r + j)) ∧ l581A x r j ≤ (2 : ℚ) ^ W

def l581OddTameCount (x : ℕ → ℤ) (r W K : ℕ) : ℕ :=
  (l581OddTameIndices x r W K).card

theorem l581OddTameCount_mono {x : ℕ → ℤ} {r W K L : ℕ}
    (hKL : K ≤ L) :
    l581OddTameCount x r W K ≤ l581OddTameCount x r W L := by
  unfold l581OddTameCount
  apply Finset.card_le_card
  intro j hj
  simp only [l581OddTameIndices, Finset.mem_filter, Finset.mem_range] at hj ⊢
  exact ⟨lt_of_lt_of_le hj.1 hKL, hj.2⟩

theorem l581OddTameCount_succ {x : ℕ → ℤ} {r W j : ℕ}
    (hodd : Odd (x (r + j)))
    (hsmall : l581A x r j ≤ (2 : ℚ) ^ W) :
    l581OddTameCount x r W (j + 1) =
      l581OddTameCount x r W j + 1 := by
  unfold l581OddTameCount l581OddTameIndices
  rw [Finset.range_add_one, Finset.filter_insert]
  simp [hodd, hsmall]

/-- Lemma 0, counted: arbitrarily many odd tame indices occur before
some finite cutoff. -/
theorem l581_odd_tame_count_unbounded {x : ℕ → ℤ}
    (hpos : ∀ n, 1 ≤ x n)
    (hT : ∀ n, x (n + 1) = TInt 3 1 (x n))
    {r W : ℕ} (htame : L581TameCofinal x r W) :
    ∀ B : ℕ, ∃ K : ℕ, B ≤ l581OddTameCount x r W K := by
  intro B
  induction B with
  | zero => exact ⟨0, Nat.zero_le _⟩
  | succ B ih =>
      obtain ⟨K, hBK⟩ := ih
      obtain ⟨j, hKj, hodd, hsmall⟩ :=
        l581_odd_tame_cofinal hpos hT htame K
      refine ⟨j + 1, ?_⟩
      have hmono := l581OddTameCount_mono (x := x) (r := r) (W := W) hKj
      rw [l581OddTameCount_succ hodd hsmall]
      omega

/-- H326 plus the proved L325(c) bridge makes `A` cofinally
unbounded. -/
theorem l581A_cofinally_unbounded {x : ℕ → ℤ}
    (hpos : ∀ n, 1 ≤ x n)
    (hT : ∀ n, x (n + 1) = TInt 3 1 (x n))
    (haper : ¬ L581EventuallyPeriodic x)
    {r : ℕ} (h326 : L581RatioEscape x r) :
    ∀ (B : ℚ) (q : ℕ), ∃ N : ℕ,
      q ≤ N ∧ B ≤ l581A x r N := by
  intro B q
  have hinj := l581_injective_of_not_eventually_periodic hT haper
  have hoddinj := l581OddPoint_injective hpos hT hinj r
  have hinf := l581_tail_odd_times_infinite hpos hT r
  have hxrpos : (0 : ℚ) < (x r : ℚ) := by
    exact_mod_cast (show (0 : ℤ) < x r by have := hpos r; omega)
  have hxfirstpos : (0 : ℚ) < (l581OddPoint x r 0 : ℚ) := by
    exact_mod_cast (show (0 : ℤ) < l581OddPoint x r 0 by
      simpa [l581OddPoint] using
        (show (0 : ℤ) < x (r + l581OddTime x r 0) by
          have := hpos (r + l581OddTime x r 0)
          omega))
  obtain ⟨p, hqp, hBR⟩ :=
    h326 hoddinj
      (B * (x r : ℚ) / (l581OddPoint x r 0 : ℚ)) q
  let N := l581OddTime x r p
  have hpN : p ≤ N := by
    dsimp [N, l581OddTime]
    exact (Nat.nth_strictMono hinf).id_le p
  refine ⟨N, hqp.trans hpN, ?_⟩
  rw [show l581A x r N =
      l581OddR x r p *
        ((l581OddPoint x r 0 : ℚ) / (x r : ℚ)) by
        dsimp [N]
        exact l581A_oddTime_eq_oddR_mul hpos hT r p]
  calc
    B =
        (B * (x r : ℚ) / (l581OddPoint x r 0 : ℚ)) *
          ((l581OddPoint x r 0 : ℚ) / (x r : ℚ)) := by
            field_simp [ne_of_gt hxrpos, ne_of_gt hxfirstpos]
    _ ≤ l581OddR x r p *
          ((l581OddPoint x r 0 : ℚ) / (x r : ℚ)) :=
      mul_le_mul_of_nonneg_right hBR
        (div_nonneg (le_of_lt hxfirstpos) (le_of_lt hxrpos))

/-! ## The band crossing and count escape -/

/-- Lemma 1: a path from above `2^(W+1)` to at-or-below `2^W`
has a first entry into the closed upper band.  At that first entry the
preceding letter cannot be odd, because odd letters multiply `A` by
`3/2`; it is even and halves `A`. -/
theorem l581_crossing {x : ℕ → ℤ} {r W i j : ℕ}
    (hij : i < j)
    (hi : (2 : ℚ) ^ (W + 1) < l581A x r i)
    (hj : l581A x r j ≤ (2 : ℚ) ^ W) :
    ∃ N : ℕ, i < N ∧ N ≤ j ∧
      (2 : ℚ) ^ W < l581A x r N ∧
      l581A x r N ≤ (2 : ℚ) ^ (W + 1) := by
  let U : ℚ := (2 : ℚ) ^ (W + 1)
  let L : ℚ := (2 : ℚ) ^ W
  have hUL : U = 2 * L := by
    dsimp [U, L]
    rw [pow_succ]
    ring
  have hLpos : 0 < L := by
    dsimp [L]
    positivity
  have hex : ∃ d : ℕ, l581A x r (i + d) ≤ U := by
    refine ⟨j - i, ?_⟩
    have hidx : i + (j - i) = j := by omega
    rw [hidx]
    exact hj.trans (by rw [hUL]; linarith)
  let d := Nat.find hex
  have hspec : l581A x r (i + d) ≤ U := Nat.find_spec hex
  have hdpos : 0 < d := by
    by_contra hd
    have hd0 : d = 0 := by omega
    rw [hd0] at hspec
    simp only [Nat.add_zero] at hspec
    exact (not_lt_of_ge hspec) hi
  have hcandidate : l581A x r (i + (j - i)) ≤ U := by
    have hidx : i + (j - i) = j := by omega
    rw [hidx]
    exact hj.trans (by rw [hUL]; linarith)
  have hdle : d ≤ j - i := Nat.find_min' hex hcandidate
  have hnotprev :
      ¬ l581A x r (i + (d - 1)) ≤ U :=
    Nat.find_min hex (by omega)
  have hprev : U < l581A x r (i + (d - 1)) := lt_of_not_ge hnotprev
  have hidxsucc : i + d = (i + (d - 1)) + 1 := by omega
  have heven : ¬ Odd (x (r + (i + (d - 1)))) := by
    intro hodd
    have hs := l581A_succ_odd (x := x) (r := r) hodd
    rw [← hidxsucc] at hs
    have hUpos : 0 < U := by
      dsimp [U]
      positivity
    linarith
  have hs := l581A_succ_even (x := x) (r := r) heven
  rw [← hidxsucc] at hs
  refine ⟨i + d, by omega, by omega, ?_, hspec⟩
  rw [hs]
  rw [hUL] at hprev
  linarith

/-- The PI core's first conclusion, in the filed arbitrarily-large and
arbitrarily-late rendering of
`limsup_{N ∈ T_(W+1)} ν(N) = ∞`.

The proof is a direct strengthening of the filed trichotomy: the
L326/L325 bridge makes `A` cofinally unbounded outright.  First bank
`B` odd tame indices, then take a later high point and a still later
width-`W` tame point.  Lemma 1 supplies a width-`W+1` crossing endpoint
strictly above every banked multiplier. -/
theorem l581_nu_escape {x : ℕ → ℤ}
    (hpos : ∀ n, 1 ≤ x n)
    (hT : ∀ n, x (n + 1) = TInt 3 1 (x n))
    (haper : ¬ L581EventuallyPeriodic x)
    {r W : ℕ}
    (htame : L581TameCofinal x r W)
    (h326 : L581RatioEscape x r) :
    ∀ (B M : ℕ), ∃ N : ℕ,
      M ≤ N ∧ L581Tame x r (W + 1) N ∧ B ≤ l581Nu x r N := by
  intro B M
  obtain ⟨K₀, hBK₀⟩ :=
    l581_odd_tame_count_unbounded hpos hT htame B
  let K := max K₀ M
  have hK₀K : K₀ ≤ K := le_max_left _ _
  have hMK : M ≤ K := le_max_right _ _
  have hBK : B ≤ l581OddTameCount x r W K :=
    hBK₀.trans (l581OddTameCount_mono hK₀K)
  obtain ⟨i, hKi, hi⟩ :=
    l581A_cofinally_unbounded hpos hT haper h326
      ((2 : ℚ) ^ (W + 1) + 1) K
  have hihigh : (2 : ℚ) ^ (W + 1) < l581A x r i := by
    linarith
  obtain ⟨j, hij, hjtame⟩ := htame (i + 1)
  have hij' : i < j := by omega
  obtain ⟨N, hiN, hNj, hNlow, hNhigh⟩ :=
    l581_crossing hij' hihigh hjtame.2
  have hsub :
      l581OddTameIndices x r W K ⊆
        l581SupercriticalIndices x r N := by
    intro t ht
    simp only [l581OddTameIndices, Finset.mem_filter, Finset.mem_range] at ht
    simp only [l581SupercriticalIndices, Finset.mem_filter, Finset.mem_range]
    exact ⟨by omega, ht.2.1, lt_of_le_of_lt ht.2.2 hNlow⟩
  have hcount :
      l581OddTameCount x r W K ≤ l581Nu x r N := by
    unfold l581OddTameCount l581Nu
    exact Finset.card_le_card hsub
  refine ⟨N, by omega, ?_, hBK.trans hcount⟩
  exact ⟨by omega, hNhigh⟩

/-! ## From count escape to mass and candidate escape -/

/-- Preamble inequality from the filed proof:
`S(N) ≥ ν(N)/3`, including the empty inventory. -/
theorem l581S_ge_nu_div_three (x : ℕ → ℤ) (r N : ℕ) :
    (l581Nu x r N : ℚ) / 3 ≤ l581S x r N := by
  let F := l581SupercriticalIndices x r N
  have hterm : ∀ j ∈ F,
      (1 / 3 : ℚ) ≤
        (l581A x r N / 3) * (1 / l581A x r j) := by
    intro j hj
    have hjmem := hj
    simp only [F, l581SupercriticalIndices, Finset.mem_filter,
      Finset.mem_range] at hjmem
    have hjpos := l581A_pos x r j
    have hNpos := l581A_pos x r N
    have hinv :
        1 / l581A x r N ≤ 1 / l581A x r j :=
      one_div_le_one_div_of_le hjpos hjmem.2.2.le
    have hmul := mul_le_mul_of_nonneg_left hinv
      (show 0 ≤ l581A x r N / 3 by positivity)
    calc
      (1 / 3 : ℚ) =
          (l581A x r N / 3) * (1 / l581A x r N) := by
            field_simp [ne_of_gt hNpos]
      _ ≤ (l581A x r N / 3) * (1 / l581A x r j) := hmul
  have hsum :
      ∑ _j ∈ F, (1 / 3 : ℚ) ≤
        ∑ j ∈ F, (l581A x r N / 3) * (1 / l581A x r j) :=
    Finset.sum_le_sum hterm
  change (F.card : ℚ) / 3 ≤
    (l581A x r N / 3) * ∑ j ∈ F, 1 / l581A x r j
  calc
    (F.card : ℚ) / 3 = ∑ _j ∈ F, (1 / 3 : ℚ) := by
      simp
      ring
    _ ≤ ∑ j ∈ F, (l581A x r N / 3) * (1 / l581A x r j) := hsum
    _ = (l581A x r N / 3) * ∑ j ∈ F, 1 / l581A x r j := by
      rw [Finset.mul_sum]

/-- The inequality is strict exactly on the nonempty side needed by
the card: if `ν(N)>0`, every summand strictly exceeds `1/3`. -/
theorem l581S_gt_nu_div_three_of_pos {x : ℕ → ℤ} {r N : ℕ}
    (hnu : 0 < l581Nu x r N) :
    (l581Nu x r N : ℚ) / 3 < l581S x r N := by
  let F := l581SupercriticalIndices x r N
  have hF : F.Nonempty := by
    rw [Finset.nonempty_iff_ne_empty]
    intro hempty
    have : l581Nu x r N = 0 := by
      simp [l581Nu, F, hempty]
    omega
  have hterm : ∀ j ∈ F,
      (1 / 3 : ℚ) <
        (l581A x r N / 3) * (1 / l581A x r j) := by
    intro j hj
    have hjmem := hj
    simp only [F, l581SupercriticalIndices, Finset.mem_filter,
      Finset.mem_range] at hjmem
    have hjpos := l581A_pos x r j
    have hNpos := l581A_pos x r N
    have hinv :
        1 / l581A x r N < 1 / l581A x r j :=
      one_div_lt_one_div_of_lt hjpos hjmem.2.2
    have hmul := mul_lt_mul_of_pos_left hinv
      (show 0 < l581A x r N / 3 by positivity)
    calc
      (1 / 3 : ℚ) =
          (l581A x r N / 3) * (1 / l581A x r N) := by
            field_simp [ne_of_gt hNpos]
      _ < (l581A x r N / 3) * (1 / l581A x r j) := hmul
  have hsum :
      ∑ _j ∈ F, (1 / 3 : ℚ) <
        ∑ j ∈ F, (l581A x r N / 3) * (1 / l581A x r j) :=
    Finset.sum_lt_sum_of_nonempty hF hterm
  change (F.card : ℚ) / 3 <
    (l581A x r N / 3) * ∑ j ∈ F, 1 / l581A x r j
  calc
    (F.card : ℚ) / 3 = ∑ _j ∈ F, (1 / 3 : ℚ) := by
      simp
      ring
    _ < ∑ j ∈ F, (l581A x r N / 3) * (1 / l581A x r j) := hsum
    _ = (l581A x r N / 3) * ∑ j ∈ F, 1 / l581A x r j := by
      rw [Finset.mul_sum]

/-- Filed second conclusion:
`limsup_{N ∈ T_(W+1)} S(N) = ∞`. -/
theorem l581_s_escape {x : ℕ → ℤ}
    (hpos : ∀ n, 1 ≤ x n)
    (hT : ∀ n, x (n + 1) = TInt 3 1 (x n))
    (haper : ¬ L581EventuallyPeriodic x)
    {r W : ℕ}
    (htame : L581TameCofinal x r W)
    (h326 : L581RatioEscape x r) :
    ∀ (B M : ℕ), ∃ N : ℕ,
      M ≤ N ∧ L581Tame x r (W + 1) N ∧
        (B : ℚ) ≤ l581S x r N := by
  intro B M
  obtain ⟨N, hMN, hNtame, hnu⟩ :=
    l581_nu_escape hpos hT haper htame h326 (3 * B) M
  refine ⟨N, hMN, hNtame, ?_⟩
  have hnuq : ((3 * B : ℕ) : ℚ) ≤ (l581Nu x r N : ℚ) := by
    exact_mod_cast hnu
  have hs := l581S_ge_nu_div_three x r N
  norm_num at hnuq ⊢
  linarith

/-- Every visible tame mass is bounded by the finite candidate
maximum; this is the load-bearing `{0}`/`max` semantics of `Ψ`. -/
theorem l581S_le_Psi {x : ℕ → ℤ} {r W N M : ℕ}
    (hNM : N ≤ M) (hNtame : L581Tame x r W N) :
    l581S x r N ≤ l581Psi x r W M := by
  classical
  unfold l581Psi
  apply Finset.le_max'
  simp only [l581PsiCandidates, Finset.mem_union, Finset.mem_image,
    Finset.mem_filter, Finset.mem_range, Finset.mem_singleton]
  left
  exact ⟨N, ⟨by omega, hNtame⟩, rfl⟩

/-- Filed third conclusion:
`Ψ^{sc}_{r,W+1}(M) → ∞`, in eventual-threshold form. -/
theorem l581_psi_escape {x : ℕ → ℤ}
    (hpos : ∀ n, 1 ≤ x n)
    (hT : ∀ n, x (n + 1) = TInt 3 1 (x n))
    (haper : ¬ L581EventuallyPeriodic x)
    {r W : ℕ}
    (htame : L581TameCofinal x r W)
    (h326 : L581RatioEscape x r) :
    ∀ B : ℕ, ∃ M₀ : ℕ, ∀ M ≥ M₀,
      (B : ℚ) ≤ l581Psi x r (W + 1) M := by
  intro B
  obtain ⟨N, _hN0, hNtame, hBS⟩ :=
    l581_s_escape hpos hT haper htame h326 B 0
  refine ⟨N, ?_⟩
  intro M hNM
  exact hBS.trans (l581S_le_Psi hNM hNtame)

/-- Named PI theorem.  This is precisely the CLAIM sentence's three
conclusions, with the unique divergence consumption exposed as the
`L581RatioEscape` hypothesis. -/
theorem l581_pi_supercritical_count_escape {x : ℕ → ℤ}
    (hpos : ∀ n, 1 ≤ x n)
    (hT : ∀ n, x (n + 1) = TInt 3 1 (x n))
    (haper : ¬ L581EventuallyPeriodic x)
    {r W : ℕ}
    (htame : L581TameCofinal x r W)
    (h326 : L581RatioEscape x r) :
    (∀ (B M : ℕ), ∃ N : ℕ,
        M ≤ N ∧ L581Tame x r (W + 1) N ∧ B ≤ l581Nu x r N) ∧
    (∀ (B M : ℕ), ∃ N : ℕ,
        M ≤ N ∧ L581Tame x r (W + 1) N ∧
          (B : ℚ) ≤ l581S x r N) ∧
    (∀ B : ℕ, ∃ M₀ : ℕ, ∀ M ≥ M₀,
        (B : ℚ) ≤ l581Psi x r (W + 1) M) := by
  exact ⟨l581_nu_escape hpos hT haper htame h326,
    l581_s_escape hpos hT haper htame h326,
    l581_psi_escape hpos hT haper htame h326⟩

end Collatz
