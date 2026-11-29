/-
Collatz/G2Divergence/L4931_OriginalCompletionDivergenceEquivalence/Proof.lean
-- proof of claim L4931.

Wiki claim: wiki/theory/g2_divergence/L4931_original_completion_divergence_equivalence
(see Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* One-step laws: the odd/even step of the coordinate `Y = x + 1` and of the
  gain `Q`, hence the completion `Y/Q` is unchanged at an odd step and is
  multiplied by `1 + 1/Y` at an even step (`completion_succ_odd`,
  `completion_succ_even`); it is positive and nondecreasing
  (`completion_mono`).
* Nonrepetition gives boundedness: the finite-prefix reciprocal bound of L6000
  with `M = 1` bounds `sum 1/x_i`, and `1 + u <= exp u` bounds the completion
  (`completion_le_of_injective`, `bddAbove_of_injective`).
* A repeated state makes the orbit periodic (`periodic_of_eq`); a circuit
  multiplies the completion by `2^p / 3^o`, which exceeds `1` because the
  circuit has an even step (a circuit of odd steps strictly increases `x`)
  (`one_lt_ratio`), so the completion is unbounded (`not_bddAbove_of_not_injective`).
  A periodic orbit does not tend to infinity (`injective_of_tendsto`), and an
  injective orbit does (Mathlib's `Function.Injective.nat_tendsto_atTop`).
* Coupled criterion: with `rho + 1 = (Y/Q) / (a0 X/P)` (`relCarry_eq`), a
  divergent input gives a two-sided positive bound on `X/P` (injectivity bound
  and monotonicity), so a bound on `rho` along cofinal clocks is a bound on the
  source completion, which is nondecreasing (`bddAbove_relCarry_iff`).
-/
import Collatz.G2Divergence.L4931_OriginalCompletionDivergenceEquivalence.Statement
import Collatz.ModelsComputation.L6000_FinitePrefixReciprocalBound.Statement
import Collatz.ModelsComputation.L6000_FinitePrefixReciprocalBound.Proof
import Mathlib

namespace Collatz.L4931

open Filter

/-! One-step laws -/

theorem oddBefore_succ (x : ℕ → ℕ) (s : ℕ) :
    oddBefore x (s + 1) = oddBefore x s + if x s % 2 = 1 then 1 else 0 := by
  unfold oddBefore
  rw [Finset.range_add_one, Finset.filter_insert]
  by_cases h : x s % 2 = 1 <;> simp [h]

theorem oddBefore_add (x : ℕ → ℕ) (n m : ℕ) :
    oddBefore x (n + m) = oddBefore x n + oddBefore (fun j => x (n + j)) m := by
  induction m with
  | zero => simp [oddBefore]
  | succ m ih =>
    rw [← Nat.add_assoc, oddBefore_succ, oddBefore_succ, ih]
    ring

theorem gain_pos (x : ℕ → ℕ) (s : ℕ) : 0 < gain x s := by
  unfold gain; positivity

theorem coord_pos (x : ℕ → ℕ) (s : ℕ) : 0 < coord x s := by
  unfold coord; positivity

theorem completion_pos (x : ℕ → ℕ) (s : ℕ) : 0 < completion x s :=
  div_pos (coord_pos x s) (gain_pos x s)

theorem gain_succ_odd (x : ℕ → ℕ) (s : ℕ) (h : x s % 2 = 1) :
    gain x (s + 1) = gain x s * (3 / 2) := by
  unfold gain
  rw [oddBefore_succ]
  simp only [h, ↓reduceIte, pow_succ]
  field_simp

theorem gain_succ_even (x : ℕ → ℕ) (s : ℕ) (h : x s % 2 ≠ 1) :
    gain x (s + 1) = gain x s / 2 := by
  unfold gain
  rw [oddBefore_succ]
  simp only [h, ↓reduceIte, add_zero, pow_succ]
  field_simp

theorem coord_succ_odd {x : ℕ → ℕ} (hx : IsTrajectory x) (s : ℕ) (h : x s % 2 = 1) :
    coord x (s + 1) = coord x s * (3 / 2) := by
  have h2 : 2 * x (s + 1) = 3 * x s + 1 := by
    rw [hx.2 s, collatzT_of_odd h]; omega
  have h3 : (2 : ℝ) * x (s + 1) = 3 * x s + 1 := by exact_mod_cast h2
  unfold coord
  linarith

theorem coord_succ_even {x : ℕ → ℕ} (hx : IsTrajectory x) (s : ℕ) (h : x s % 2 ≠ 1) :
    coord x (s + 1) = (coord x s + 1) / 2 := by
  have h2 : 2 * x (s + 1) = x s := by
    rw [hx.2 s, collatzT_of_even (by omega)]; omega
  have h3 : (2 : ℝ) * x (s + 1) = x s := by exact_mod_cast h2
  unfold coord
  linarith

theorem completion_succ_odd {x : ℕ → ℕ} (hx : IsTrajectory x) (s : ℕ) (h : x s % 2 = 1) :
    completion x (s + 1) = completion x s := by
  unfold completion
  rw [coord_succ_odd hx s h, gain_succ_odd x s h]
  have := gain_pos x s
  field_simp

theorem completion_succ_even {x : ℕ → ℕ} (hx : IsTrajectory x) (s : ℕ) (h : x s % 2 ≠ 1) :
    completion x (s + 1) = completion x s * (1 + 1 / coord x s) := by
  unfold completion
  rw [coord_succ_even hx s h, gain_succ_even x s h]
  have := gain_pos x s
  have := coord_pos x s
  field_simp

theorem completion_le_succ {x : ℕ → ℕ} (hx : IsTrajectory x) (s : ℕ) :
    completion x s ≤ completion x (s + 1) := by
  by_cases h : x s % 2 = 1
  · rw [completion_succ_odd hx s h]
  · rw [completion_succ_even hx s h]
    have := completion_pos x s
    have := coord_pos x s
    have : 0 ≤ 1 / coord x s := by positivity
    nlinarith

theorem completion_lt_succ_of_even {x : ℕ → ℕ} (hx : IsTrajectory x) (s : ℕ)
    (h : x s % 2 ≠ 1) : completion x s < completion x (s + 1) := by
  rw [completion_succ_even hx s h]
  have := completion_pos x s
  have := coord_pos x s
  have : 0 < 1 / coord x s := by positivity
  nlinarith

theorem completion_mono {x : ℕ → ℕ} (hx : IsTrajectory x) : Monotone (completion x) :=
  monotone_nat_of_le_succ (completion_le_succ hx)

/-! Nonrepetition gives boundedness -/

theorem completion_le_exp {x : ℕ → ℕ} (hx : IsTrajectory x) (s : ℕ) :
    completion x s ≤
      completion x 0 * Real.exp (∑ i ∈ Finset.range s, 1 / (x i : ℝ)) := by
  induction s with
  | zero => simp
  | succ s ih =>
    have hxs : (0 : ℝ) < x s := by exact_mod_cast hx.1 s
    have hexp : 1 / (x s : ℝ) ≥ 0 := by positivity
    have hc := completion_pos x s
    rw [Finset.sum_range_succ, Real.exp_add]
    have hc0 : 0 < completion x 0 := completion_pos x 0
    have hE : 0 < Real.exp (∑ i ∈ Finset.range s, 1 / (x i : ℝ)) := Real.exp_pos _
    by_cases h : x s % 2 = 1
    · rw [completion_succ_odd hx s h]
      have h1 : 1 ≤ Real.exp (1 / (x s : ℝ)) := Real.one_le_exp hexp
      calc completion x s ≤ completion x 0 * Real.exp (∑ i ∈ Finset.range s, 1 / (x i : ℝ)) := ih
        _ ≤ _ := by nlinarith [mul_pos hc0 hE]
    · rw [completion_succ_even hx s h]
      have h1 : 1 + 1 / coord x s ≤ Real.exp (1 / (x s : ℝ)) := by
        have hle : 1 / coord x s ≤ 1 / (x s : ℝ) := by
          unfold coord
          exact one_div_le_one_div_of_le hxs (by linarith)
        have := Real.add_one_le_exp (1 / (x s : ℝ))
        linarith
      calc completion x s * (1 + 1 / coord x s)
          ≤ (completion x 0 * Real.exp (∑ i ∈ Finset.range s, 1 / (x i : ℝ))) *
              Real.exp (1 / (x s : ℝ)) := by
            have hcs := coord_pos x s
            apply mul_le_mul ih h1 (by positivity) (by positivity)
        _ = _ := by ring

theorem sum_recip_le {x : ℕ → ℕ} (hx : IsTrajectory x) (hinj : Function.Injective x) (s : ℕ) :
    ∑ i ∈ Finset.range s, 1 / (x i : ℝ) ≤ L6000.reciprocalConst := by
  have hpre : L6000.IsDistinctPrefix s x :=
    ⟨fun i _ => hx.1 i, fun i _ j _ h => hinj h, fun i _ => hx.2 i⟩
  have hb := L6000.claim.2.1 s x hpre 1 le_rfl (fun i _ => by
    have := hx.1 i
    exact_mod_cast this)
  rw [Real.one_rpow, mul_one] at hb
  calc ∑ i ∈ Finset.range s, 1 / (x i : ℝ)
      ≤ ∑ i ∈ Finset.range (s + 1), 1 / (x i : ℝ) :=
        Finset.sum_le_sum_of_subset_of_nonneg (Finset.range_subset_range.2 (Nat.le_succ s))
          (fun i _ _ => by positivity)
    _ ≤ _ := hb

theorem bddAbove_of_injective {x : ℕ → ℕ} (hx : IsTrajectory x) (hinj : Function.Injective x) :
    BddAbove (Set.range (completion x)) := by
  refine ⟨completion x 0 * Real.exp L6000.reciprocalConst, ?_⟩
  rintro _ ⟨s, rfl⟩
  calc completion x s ≤ completion x 0 * Real.exp (∑ i ∈ Finset.range s, 1 / (x i : ℝ)) :=
        completion_le_exp hx s
    _ ≤ _ := by
        have := completion_pos x 0
        gcongr
        exact sum_recip_le hx hinj s

/-! A repeated state makes the orbit periodic -/

theorem periodic_add {x : ℕ → ℕ} (hx : IsTrajectory x) {i p : ℕ} (h : x (i + p) = x i) :
    ∀ k m, x (i + k * p + m) = x (i + m) := by
  have h1 : ∀ m, x (i + p + m) = x (i + m) := by
    intro m
    induction m with
    | zero => simpa using h
    | succ m ih =>
      rw [← Nat.add_assoc, hx.2, ih, ← hx.2]; rfl
  intro k
  induction k with
  | zero => intro m; simp
  | succ k ih =>
    intro m
    have : i + (k + 1) * p + m = i + p + (k * p + m) := by ring
    rw [this, h1, ← Nat.add_assoc, ih]

theorem exists_period {x : ℕ → ℕ} (hinj : ¬ Function.Injective x) :
    ∃ i p, 0 < p ∧ x (i + p) = x i := by
  simp only [Function.Injective, not_forall] at hinj
  obtain ⟨a, b, hab, hne⟩ := hinj
  rcases lt_or_gt_of_ne hne with h | h
  · exact ⟨a, b - a, by omega, by rw [Nat.add_sub_cancel' h.le]; exact hab.symm⟩
  · exact ⟨b, a - b, by omega, by rw [Nat.add_sub_cancel' h.le]; exact hab⟩

theorem not_tendsto_of_not_injective {x : ℕ → ℕ} (hx : IsTrajectory x)
    (hinj : ¬ Function.Injective x) : ¬ Tendsto x atTop atTop := by
  obtain ⟨i, p, hp, h⟩ := exists_period hinj
  intro ht
  have hk : Tendsto (fun k : ℕ => i + k * p) atTop atTop := by
    apply tendsto_atTop_mono (f := fun k : ℕ => k) _ tendsto_id
    intro k; nlinarith
  have := (ht.comp hk).eventually_ge_atTop (x i + 1)
  obtain ⟨k, hk⟩ := this.exists
  have := periodic_add hx h k 0
  simp only [Function.comp, Nat.add_zero] at hk this
  omega

/-! A circuit multiplies the completion by `2^p / 3^o > 1` -/

theorem one_lt_ratio {x : ℕ → ℕ} (hx : IsTrajectory x) {i p : ℕ} (hp : 0 < p)
    (h : x (i + p) = x i) :
    completion x i < completion x (i + p) := by
  by_cases hev : ∃ n, i ≤ n ∧ n < i + p ∧ x n % 2 ≠ 1
  · obtain ⟨n, hin, hnp, hn⟩ := hev
    calc completion x i ≤ completion x n := completion_mono hx hin
      _ < completion x (n + 1) := completion_lt_succ_of_even hx n hn
      _ ≤ completion x (i + p) := completion_mono hx (by omega)
  · exfalso
    push Not at hev
    have key : ∀ m, 0 < m → m ≤ p → x i < x (i + m) := by
      intro m hm hmp
      induction m with
      | zero => omega
      | succ m ih =>
        have hodd := hev (i + m) (by omega) (by omega)
        have h3 : x (i + (m + 1)) = (3 * x (i + m) + 1) / 2 := by
          rw [← Nat.add_assoc, hx.2, collatzT_of_odd hodd]
        have := hx.1 (i + m)
        rcases Nat.eq_zero_or_pos m with hm0 | hm0
        · subst hm0
          have : x (i + 0) = x i := by simp
          omega
        · have := ih hm0 (by omega)
          omega
    have := key p hp le_rfl
    omega

theorem completion_period_mul {x : ℕ → ℕ} (hx : IsTrajectory x) {i p : ℕ} (h : x (i + p) = x i)
    (k : ℕ) :
    completion x (i + (k + 1) * p) =
      completion x (i + k * p) *
        ((2 : ℝ) ^ p / 3 ^ oddBefore (fun j => x (i + j)) p) := by
  have hc : coord x (i + (k + 1) * p) = coord x (i + k * p) := by
    unfold coord
    have h1 := periodic_add hx h (k + 1) 0
    have h2 := periodic_add hx h k 0
    simp only [Nat.add_zero] at h1 h2
    rw [h1, h2]
  have hshift : (fun j => x (i + k * p + j)) = fun j => x (i + j) :=
    funext fun j => periodic_add hx h k j
  have hg : gain x (i + (k + 1) * p) =
      gain x (i + k * p) * (3 ^ oddBefore (fun j => x (i + j)) p / 2 ^ p) := by
    have e : i + (k + 1) * p = i + k * p + p := by ring
    rw [e]
    unfold gain
    rw [oddBefore_add, hshift]
    rw [pow_add, pow_add]
    field_simp
  unfold completion
  rw [hc, hg]
  have := gain_pos x (i + k * p)
  have := coord_pos x (i + k * p)
  field_simp

theorem not_bddAbove_of_not_injective {x : ℕ → ℕ} (hx : IsTrajectory x)
    (hinj : ¬ Function.Injective x) : ¬ BddAbove (Set.range (completion x)) := by
  obtain ⟨i, p, hp, h⟩ := exists_period hinj
  set r : ℝ := (2 : ℝ) ^ p / 3 ^ oddBefore (fun j => x (i + j)) p with hr
  have hmul : ∀ k, completion x (i + k * p) = completion x i * r ^ k := by
    intro k
    induction k with
    | zero => simp
    | succ k ih => rw [completion_period_mul hx h, ih]; ring
  have hr1 : 1 < r := by
    have h1 := one_lt_ratio hx hp h
    have h2 := completion_period_mul hx h 0
    have h3 := completion_pos x i
    simp only [zero_add, one_mul, Nat.zero_mul, Nat.add_zero] at h2
    rw [h2] at h1
    by_contra hcon
    push Not at hcon
    nlinarith
  rintro ⟨B, hB⟩
  obtain ⟨k, hk⟩ := pow_unbounded_of_one_lt (B / completion x i) hr1
  have h3 := completion_pos x i
  have : B < completion x i * r ^ k := by
    rw [div_lt_iff₀ h3] at hk; linarith
  rw [← hmul k] at this
  exact absurd (hB ⟨_, rfl⟩) (not_le.2 this)

/-! Part 1 -/

theorem part1 {x : ℕ → ℕ} (hx : IsTrajectory x) :
    (BddAbove (Set.range (completion x)) ↔ Tendsto x atTop atTop) ∧
      (Tendsto x atTop atTop ↔ Function.Injective x) := by
  have hT : Tendsto x atTop atTop ↔ Function.Injective x :=
    ⟨fun ht => by_contra fun hn => not_tendsto_of_not_injective hx hn ht,
      fun hi => hi.nat_tendsto_atTop⟩
  refine ⟨?_, hT⟩
  rw [hT]
  exact ⟨fun hb => by_contra fun hn => not_bddAbove_of_not_injective hx hn hb,
    fun hi => bddAbove_of_injective hx hi⟩

/-! The coupled criterion -/

theorem relCarry_eq (a0 : ℝ) (ha : 0 < a0) (x y : ℕ → ℕ) (s t : ℕ) :
    relCarry a0 x y s t + 1 = completion x s / (a0 * completion y t) := by
  unfold relCarry slope completion
  have h1 := gain_pos x s
  have h2 := gain_pos y t
  have h3 := coord_pos x s
  have h4 := coord_pos y t
  field_simp
  ring

theorem bddAbove_relCarry_iff {x y : ℕ → ℕ} (hx : IsTrajectory x) (hy : IsTrajectory y)
    (hyt : Tendsto y atTop atTop) {a0 : ℝ} (ha : 0 < a0) {s t : ℕ → ℕ} (hs : Cofinal s) :
    BddAbove (Set.range (fun k => relCarry a0 x y (s k) (t k))) ↔
      BddAbove (Set.range (completion x)) := by
  obtain ⟨C, hC⟩ := bddAbove_of_injective hy ((part1 hy).2.1 hyt)
  have hCy : ∀ t, completion y t ≤ C := fun t => hC ⟨t, rfl⟩
  have hy0 : ∀ t, completion y 0 ≤ completion y t := fun t => completion_mono hy (Nat.zero_le t)
  have hy0p := completion_pos y 0
  constructor
  · rintro ⟨R, hR⟩
    refine ⟨(R + 1) * (a0 * C), ?_⟩
    rintro _ ⟨n, rfl⟩
    obtain ⟨k, hk⟩ := hs n
    have hrel := hR ⟨k, rfl⟩
    have heq := relCarry_eq a0 ha x y (s k) (t k)
    have hcy := completion_pos y (t k)
    have hpos : 0 < a0 * completion y (t k) := mul_pos ha hcy
    have hx1 : completion x (s k) = (relCarry a0 x y (s k) (t k) + 1) * (a0 * completion y (t k)) := by
      rw [heq]; field_simp
    have hrp : 0 < relCarry a0 x y (s k) (t k) + 1 := by
      rw [heq]; exact div_pos (completion_pos x _) hpos
    calc completion x n ≤ completion x (s k) := completion_mono hx hk
      _ = (relCarry a0 x y (s k) (t k) + 1) * (a0 * completion y (t k)) := hx1
      _ ≤ (R + 1) * (a0 * C) := by
        apply mul_le_mul (by linarith) (by gcongr; exact hCy _) hpos.le (by linarith)
  · rintro ⟨B, hB⟩
    refine ⟨B / (a0 * completion y 0) - 1, ?_⟩
    rintro _ ⟨k, rfl⟩
    have heq := relCarry_eq a0 ha x y (s k) (t k)
    have hcy := completion_pos y (t k)
    have hBx : completion x (s k) ≤ B := hB ⟨_, rfl⟩
    have hpos : 0 < a0 * completion y 0 := mul_pos ha hy0p
    have : relCarry a0 x y (s k) (t k) + 1 ≤ B / (a0 * completion y 0) := by
      rw [heq]
      calc completion x (s k) / (a0 * completion y (t k))
          ≤ completion x (s k) / (a0 * completion y 0) := by
            apply div_le_div_of_nonneg_left (completion_pos x _).le hpos
            exact mul_le_mul_of_nonneg_left (hy0 _) ha.le
        _ ≤ B / (a0 * completion y 0) := by gcongr
    linarith

/-! The claim -/

theorem claim : statement :=
  ⟨fun _ hx => part1 hx, fun _ _ hx hy hyt _ ha _ _ hs _ =>
    (bddAbove_relCarry_iff hx hy hyt ha hs).trans (part1 hx).1⟩

end Collatz.L4931
