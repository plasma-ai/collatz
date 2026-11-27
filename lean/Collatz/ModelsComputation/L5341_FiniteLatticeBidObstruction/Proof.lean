/-
Collatz/ModelsComputation/L5341_FiniteLatticeBidObstruction/Proof.lean --
proof of claim L5341.

Wiki claim: wiki/theory/models_computation/weak_proper_interpretations/L5341_finite_lattice_bid_obstruction
(see Statement.lean for the statement transcription; the card's _proof.md
page carries the prose proof this module renders).

Proof route:

* Bounded increment dependence is the defect form `Defect` of claim L5340
  (`bid_defect`); the topical values satisfy it because a topical map is
  nonexpansive and commutes with constants (`topical_bid`). Block
  decompositions of a word cost one defect per concatenation
  (`blocks_est`, `offset_est`, `blocks_pow`, `three_part_upper`).
* Fair rates `lam` and the positive fair lattice rate come from claim
  L5340; the rate `rho` of the ones comes from its Fekete lemma
  (`ones_rate`). The averaging over the `H` block offsets turns the
  window sums of a periodic word into period sums
  (`window_est`, `periodic_sum`), and the period measure of claim L5334
  gives the block frequencies of one period (`period_freq`), so a
  periodic word with near-fair block frequencies has rate `lam`
  (`periodic_rate`). A second moment bound over the aligned blocks of a
  uniform word (`bsum_var`) gives the concentration of every scalar value
  around its fair rate (`uniform_concentration`).
* The pump inequality (`pump_ineq`): a fair word followed by a quarter
  of ones is pumped by the inverse sources of claim L5334; the
  inverse source has a periodic middle of near-fair frequencies, and
  weakness along its odd and even steps compares the two values, giving
  `Phi(3/4 lam + 1/4 rho) <= Phi(lam)`.
* The odd stretch (`stretch_ineq`): `x = 2^K a - 1` has `b(x) = b(a-1) 1^K`
  and reaches `y = 3^K a - 1` in `K` odd steps; a counting argument
  over the integers `a` in a dyadic range (`count_bad`, `stretch_exists`,
  `bad_high_count`, `fiber_card`) finds `a` for which the words of
  `a - 1`, of the high part and of the low part of `y` are all fair, and
  weakness gives `(9/8) Phi(lam) <= Phi(3/4 lam + 1/4 rho)`.
* The two inequalities contradict the positivity of `Phi(lam)`
  (`claim`).
-/
import Mathlib
import Collatz.Core
import Collatz.ModelsComputation.L5341_FiniteLatticeBidObstruction.Statement
import Collatz.ModelsComputation.L5340_ZeroRateBoundedWord.Proof
import Collatz.ModelsComputation.L5334_IntegralInverseNormalPeriods.Proof

namespace Collatz.L5341

open Filter Topology MeasureTheory
open L5334 (wordValue numeratorWord periodDigit periodLength leadCoeff inverseSource binTail)

/-- The defect form of bounded increment dependence. -/
def Defect (U : List Bool → ℝ) (D : ℝ) : Prop :=
  ∀ u v : List Bool, |U (u ++ v) - U u - U v + U []| ≤ D

theorem bid_defect {U : List Bool → ℝ} (h : BoundedIncrementDependence U) :
    ∃ D : ℝ, 0 ≤ D ∧ Defect U D := by
  obtain ⟨D, hD⟩ := h
  refine ⟨D, le_trans (abs_nonneg _) (hD [] [] []), fun u v => ?_⟩
  have h1 := hD u [] v
  rw [List.nil_append] at h1
  have e : (U (u ++ v) - U u) - (U v - U []) = U (u ++ v) - U u - U v + U [] := by ring
  rwa [e] at h1

/-- The centered value `U w - U []`. -/
def Ut (U : List Bool → ℝ) (w : List Bool) : ℝ := U w - U []

theorem Ut_nil (U : List Bool → ℝ) : Ut U [] = 0 := by simp [Ut]

theorem Ut_append {U : List Bool → ℝ} {D : ℝ} (hU : Defect U D) (u v : List Bool) :
    |Ut U (u ++ v) - Ut U u - Ut U v| ≤ D := by
  have := hU u v
  have e : Ut U (u ++ v) - Ut U u - Ut U v = U (u ++ v) - U u - U v + U [] := by
    simp only [Ut]; ring
  rwa [e]

theorem abs_Ut_le {U : List Bool → ℝ} {D : ℝ} (hU : Defect U D) (hD : 0 ≤ D) :
    ∃ c : ℝ, 0 ≤ c ∧ ∀ w : List Bool, |Ut U w| ≤ c * w.length := by
  set c : ℝ := D + |Ut U [false]| + |Ut U [true]| with hc
  have ha := abs_nonneg (Ut U [false])
  have hb := abs_nonneg (Ut U [true])
  refine ⟨c, by positivity, fun w => ?_⟩
  induction w with
  | nil => simp [Ut_nil]
  | cons b w ih =>
    have h1 := Ut_append hU [b] w
    have hb' : |Ut U [b]| + D ≤ c := by
      cases b <;> simp only [hc] <;> linarith
    rw [List.singleton_append] at h1
    obtain ⟨h1a, h1b⟩ := abs_le.mp h1
    obtain ⟨iha, ihb⟩ := abs_le.mp ih
    have h3 := neg_abs_le (Ut U [b])
    have h4 := le_abs_self (Ut U [b])
    rw [abs_le, List.length_cons]
    push_cast
    constructor <;> nlinarith

/-- The segment `σ s, σ (s+1), ..., σ (s+m-1)` of a sequence. -/
def seg (σ : ℕ → Bool) (s m : ℕ) : List Bool := (List.range m).map fun i => σ (s + i)

theorem seg_add (σ : ℕ → Bool) (s a b : ℕ) :
    seg σ s (a + b) = seg σ s a ++ seg σ (s + a) b := by
  simp [seg, List.range_add, List.map_map, Function.comp_def, add_assoc]

theorem length_seg (σ : ℕ → Bool) (s m : ℕ) : (seg σ s m).length = m := by
  simp [seg]

theorem seg_zero (σ : ℕ → Bool) (s : ℕ) : seg σ s 0 = [] := by simp [seg]

theorem blocks_est {U : List Bool → ℝ} {D : ℝ} (hU : Defect U D) (σ : ℕ → Bool) (s H : ℕ) :
    ∀ q : ℕ, |Ut U (seg σ s (q * H)) - ∑ j ∈ Finset.range q, Ut U (seg σ (s + j * H) H)| ≤ q * D := by
  intro q
  induction q with
  | zero => simp [seg_zero, Ut_nil]
  | succ q ih =>
    have e : (q + 1) * H = q * H + H := by ring
    rw [e, seg_add, Finset.sum_range_succ]
    have h1 := Ut_append hU (seg σ s (q * H)) (seg σ (s + q * H) H)
    obtain ⟨a1, a2⟩ := abs_le.mp ih
    obtain ⟨b1, b2⟩ := abs_le.mp h1
    push_cast
    rw [abs_le]
    constructor <;> linarith

theorem offset_est {U : List Bool → ℝ} {D : ℝ} (hU : Defect U D) (σ : ℕ → Bool)
    (s H o q r : ℕ) :
    |Ut U (seg σ s (o + (q * H + r))) - Ut U (seg σ s o) -
      ∑ j ∈ Finset.range q, Ut U (seg σ (s + o + j * H) H) -
      Ut U (seg σ (s + o + q * H) r)| ≤ (q + 2) * D := by
  have h1 := Ut_append hU (seg σ s o) (seg σ (s + o) (q * H + r))
  have h2 := Ut_append hU (seg σ (s + o) (q * H)) (seg σ (s + o + q * H) r)
  have h3 := blocks_est hU σ (s + o) H q
  rw [seg_add σ s o, seg_add σ (s + o) (q * H)]
  rw [seg_add σ (s + o) (q * H)] at h1
  obtain ⟨a1, a2⟩ := abs_le.mp h1
  obtain ⟨b1, b2⟩ := abs_le.mp h2
  obtain ⟨c1, c2⟩ := abs_le.mp h3
  rw [abs_le]
  constructor <;> linarith

/-- The window sum of centered values over all windows of length `H`
inside the segment of length `N`. -/
def wsum (U : List Bool → ℝ) (σ : ℕ → Bool) (s H N : ℕ) : ℝ :=
  ∑ p ∈ Finset.range (N + 1 - H), Ut U (seg σ (s + p) H)

theorem sum_offsets (f : ℕ → ℝ) {H : ℕ} (hH : 0 < H) (N : ℕ) :
    ∑ o ∈ Finset.range H, ∑ j ∈ Finset.range ((N - o) / H), f (o + j * H) =
      ∑ p ∈ Finset.range (N + 1 - H), f p := by
  rw [Finset.sum_sigma']
  refine Finset.sum_bij' (fun x _ => x.1 + x.2 * H) (fun p _ => ⟨p % H, p / H⟩) ?_ ?_ ?_ ?_ ?_
  · rintro ⟨o, j⟩ hx
    simp only [Finset.mem_sigma, Finset.mem_range] at hx ⊢
    obtain ⟨ho, hj⟩ := hx
    have h1 : (j + 1) * H ≤ N - o := (Nat.le_div_iff_mul_le hH).mp hj
    have h2 : (j + 1) * H = j * H + H := by ring
    omega
  · intro p hp
    simp only [Finset.mem_sigma, Finset.mem_range] at hp ⊢
    refine ⟨Nat.mod_lt _ hH, ?_⟩
    refine Nat.lt_of_succ_le ((Nat.le_div_iff_mul_le hH).mpr ?_)
    have h1 := Nat.mod_add_div' p H
    have h2 : (p / H).succ * H = p / H * H + H := by rw [Nat.succ_mul]
    omega
  · rintro ⟨o, j⟩ hx
    simp only [Finset.mem_sigma, Finset.mem_range] at hx
    obtain ⟨ho, hj⟩ := hx
    simp only [Sigma.mk.injEq, heq_eq_eq]
    constructor
    · rw [Nat.add_mul_mod_self_right, Nat.mod_eq_of_lt ho]
    · rw [Nat.add_mul_div_right _ _ hH, Nat.div_eq_of_lt ho, zero_add]
  · intro p hp
    simp only
    have := Nat.mod_add_div' p H
    omega
  · rintro ⟨o, j⟩ hx
    rfl


theorem window_est {U : List Bool → ℝ} {D : ℝ} (hU : Defect U D) (hD : 0 ≤ D) {c : ℝ}
    (hc0 : 0 ≤ c) (hc : ∀ w : List Bool, |Ut U w| ≤ c * w.length) (σ : ℕ → Bool) (s : ℕ)
    {H N : ℕ} (hH : 0 < H) (hHN : H ≤ N) :
    |(H : ℝ) * Ut U (seg σ s N) - wsum U σ s H N| ≤ (N + 2 * H) * D + 2 * c * H * H := by
  have hper : ∀ o ∈ Finset.range H,
      |Ut U (seg σ s N) - ∑ j ∈ Finset.range ((N - o) / H),
          Ut U (seg σ (s + (o + j * H)) H)| ≤ (((N / H : ℕ) : ℝ) + 2) * D + 2 * c * H := by
    intro o ho
    have hoH : o < H := Finset.mem_range.mp ho
    obtain ⟨q, hq⟩ : ∃ q, q = (N - o) / H := ⟨_, rfl⟩
    obtain ⟨r, hr⟩ : ∃ r, r = (N - o) % H := ⟨_, rfl⟩
    have hdm := Nat.div_add_mod' (N - o) H
    rw [← hq, ← hr] at hdm
    have hN : N = o + (q * H + r) := by omega
    have hrH : r < H := hr ▸ Nat.mod_lt _ hH
    have hqN : q ≤ N / H := by
      refine (Nat.le_div_iff_mul_le hH).mpr ?_
      omega
    have key := offset_est hU σ s H o q r
    rw [← hN] at key
    have hP := hc (seg σ s o)
    have hT := hc (seg σ (s + o + q * H) r)
    rw [length_seg] at hP hT
    have hoR : (o : ℝ) ≤ H := by exact_mod_cast hoH.le
    have hrR : (r : ℝ) ≤ H := by exact_mod_cast hrH.le
    have hqR : (q : ℝ) ≤ ((N / H : ℕ) : ℝ) := by exact_mod_cast hqN
    simp only [add_assoc] at key hT
    obtain ⟨k1, k2⟩ := abs_le.mp key
    obtain ⟨p1, p2⟩ := abs_le.mp hP
    obtain ⟨t1, t2⟩ := abs_le.mp hT
    rw [← hq, abs_le]
    have e1 : c * o ≤ c * H := mul_le_mul_of_nonneg_left hoR hc0
    have e2 : c * r ≤ c * H := mul_le_mul_of_nonneg_left hrR hc0
    have e3 : ((q : ℝ) + 2) * D ≤ (((N / H : ℕ) : ℝ) + 2) * D :=
      mul_le_mul_of_nonneg_right (by linarith) hD
    constructor <;> nlinarith
  have hsum : (H : ℝ) * Ut U (seg σ s N) - wsum U σ s H N =
      ∑ o ∈ Finset.range H, (Ut U (seg σ s N) - ∑ j ∈ Finset.range ((N - o) / H),
        Ut U (seg σ (s + (o + j * H)) H)) := by
    rw [Finset.sum_sub_distrib, Finset.sum_const, Finset.card_range, nsmul_eq_mul]
    unfold wsum
    rw [← sum_offsets (fun p => Ut U (seg σ (s + p) H)) hH N]
  rw [hsum]
  refine (Finset.abs_sum_le_sum_abs _ _).trans ?_
  refine (Finset.sum_le_sum hper).trans ?_
  rw [Finset.sum_const, Finset.card_range, nsmul_eq_mul]
  have hNH : (H : ℝ) * ((N / H : ℕ) : ℝ) ≤ N := by exact_mod_cast Nat.mul_div_le N H
  nlinarith

theorem sum_window_invariant {Ψ : ℕ → ℝ} {h : ℕ} (hΨ : ∀ n, Ψ (n + h) = Ψ n) (s : ℕ) :
    ∑ p ∈ Finset.range h, Ψ (s + p) = ∑ i ∈ Finset.range h, Ψ i := by
  induction s with
  | zero => simp
  | succ s ih =>
    rw [← ih]
    have h1 := Finset.sum_range_succ (fun p => Ψ (s + p)) h
    have h2 := Finset.sum_range_succ' (fun p => Ψ (s + p)) h
    have h3 : Ψ (s + h) = Ψ s := hΨ s
    have e : ∀ p, s + 1 + p = s + (p + 1) := fun p => by ring
    simp only [e]
    simp only [add_zero] at h2
    linarith

theorem periodic_sum {Ψ : ℕ → ℝ} {h : ℕ} (hh : 0 < h) (hΨ : ∀ n, Ψ (n + h) = Ψ n) {B : ℝ}
    (hB : ∀ n, |Ψ n| ≤ B) (s m : ℕ) :
    |∑ p ∈ Finset.range m, Ψ (s + p) - (m : ℝ) / h * ∑ i ∈ Finset.range h, Ψ i| ≤ 2 * h * B := by
  set S := ∑ i ∈ Finset.range h, Ψ i with hS
  have hB0 : 0 ≤ B := le_trans (abs_nonneg _) (hB 0)
  have hfull : ∀ q : ℕ, ∑ p ∈ Finset.range (q * h), Ψ (s + p) = q * S := by
    intro q
    induction q with
    | zero => simp
    | succ q ih =>
      rw [Nat.succ_mul, Finset.sum_range_add, ih]
      have : ∀ p, s + (q * h + p) = (s + q * h) + p := fun p => by ring
      simp only [this, sum_window_invariant hΨ]
      push_cast; ring
  have hSB : |S| ≤ h * B := by
    refine (Finset.abs_sum_le_sum_abs _ _).trans ?_
    refine (Finset.sum_le_sum fun i _ => hB i).trans ?_
    simp
  set q := m / h
  set r := m % h
  have hm : m = q * h + r := (Nat.div_add_mod' m h).symm
  have hrh : r < h := Nat.mod_lt _ hh
  have hrR : (r : ℝ) ≤ h := by exact_mod_cast hrh.le
  have hrest : |∑ p ∈ Finset.range r, Ψ (s + (q * h + p))| ≤ r * B := by
    refine (Finset.abs_sum_le_sum_abs _ _).trans ?_
    refine (Finset.sum_le_sum fun i _ => hB _).trans ?_
    simp
  have hmR : (m : ℝ) = q * h + r := by exact_mod_cast hm
  have hhR : (0 : ℝ) < h := by exact_mod_cast hh
  have e : ∑ p ∈ Finset.range m, Ψ (s + p) = q * S + ∑ p ∈ Finset.range r, Ψ (s + (q * h + p)) := by
    conv_lhs => rw [hm, Finset.sum_range_add, hfull]
  rw [e, hmR]
  have e2 : ((q : ℝ) * h + r) / h * S = q * S + r / h * S := by field_simp
  rw [e2]
  have h5 : |(r : ℝ) / h * S| ≤ r * B := by
    rw [abs_mul, abs_of_nonneg (by positivity : (0 : ℝ) ≤ r / h)]
    calc (r : ℝ) / h * |S| ≤ r / h * (h * B) := by gcongr
      _ = r * B := by field_simp
  have h6 : |∑ p ∈ Finset.range r, Ψ (s + (q * h + p)) - (r : ℝ) / h * S| ≤ 2 * h * B := by
    refine (abs_sub _ _).trans ?_
    have : (r : ℝ) * B ≤ h * B := mul_le_mul_of_nonneg_right hrR hB0
    nlinarith
  have e3 : (q : ℝ) * S + ∑ p ∈ Finset.range r, Ψ (s + (q * h + p)) - (q * S + r / h * S) =
      ∑ p ∈ Finset.range r, Ψ (s + (q * h + p)) - (r : ℝ) / h * S := by ring
  rw [e3]
  exact h6

theorem seg_eq_ofFn (σ : ℕ → Bool) (s H : ℕ) :
    seg σ s H = List.ofFn (fun j : Fin H => σ (s + j)) := by
  apply List.ext_getElem
  · simp [length_seg]
  · intro n h1 h2
    simp [seg]

theorem avg_Ut (U : List Bool → ℝ) (N : ℕ) :
    L5340.avg N (Ut U) = L5340.fairMean U N - U [] := by
  have h := L5340.avg_sub N U (fun _ => U [])
  rw [L5340.avg_const] at h
  have e : Ut U = fun w => U w - U [] := rfl
  rw [e, h, L5340.fairMean_eq_avg]

theorem mu_rate {U : List Bool → ℝ} {lam : ℝ}
    (hlam : Tendsto (fun N : ℕ => L5340.fairMean U N / N) atTop (𝓝 lam)) :
    Tendsto (fun N : ℕ => L5340.avg N (Ut U) / N) atTop (𝓝 lam) := by
  have h2 : Tendsto (fun N : ℕ => U [] / (N : ℝ)) atTop (𝓝 0) :=
    tendsto_const_div_atTop_nhds_zero_nat _
  have := hlam.sub h2
  rw [sub_zero] at this
  refine this.congr (fun N => ?_)
  rw [avg_Ut, sub_div]

theorem periodic_rate {U : List Bool → ℝ} {D : ℝ} (hU : Defect U D) (hD : 0 ≤ D) {lam : ℝ}
    (hlam : Tendsto (fun N : ℕ => L5340.fairMean U N / N) atTop (𝓝 lam)) {ε : ℝ}
    (hε : 0 < ε) :
    ∃ (H : ℕ) (τ : ℝ), 0 < H ∧ 0 < τ ∧ ∀ (σ : ℕ → Bool) (h : ℕ), 0 < h →
      (∀ n, σ (n + h) = σ n) →
      (∀ f : Fin H → Bool,
        |(((Finset.range h).filter (fun i => (fun j : Fin H => σ (i + j)) = f)).card : ℝ) / h
          - (1 / 2) ^ H| ≤ τ) →
      ∃ C : ℝ, ∀ s N : ℕ, |Ut U (seg σ s N) - lam * N| ≤ ε * N + C := by
  obtain ⟨c, hc0, hc⟩ := abs_Ut_le hU hD
  obtain ⟨H₀, hH₀⟩ := Filter.eventually_atTop.mp
    ((mu_rate hlam).eventually (Metric.ball_mem_nhds lam (by linarith : (0 : ℝ) < ε / 8)))
  obtain ⟨H, hHa, hHb⟩ : ∃ H : ℕ, max H₀ 1 ≤ H ∧ 4 * D / ε ≤ H := by
    obtain ⟨K, hK⟩ := exists_nat_ge (4 * D / ε)
    exact ⟨max (max H₀ 1) K, le_max_left _ _, hK.trans (by exact_mod_cast le_max_right _ _)⟩
  have hH0 : 0 < H := lt_of_lt_of_le (by omega) hHa
  have hHR : (0 : ℝ) < H := by exact_mod_cast hH0
  have hμ := hH₀ H (le_trans (le_max_left _ _) hHa)
  rw [Real.dist_eq, abs_lt] at hμ
  set μ := L5340.avg H (Ut U) with hμdef
  set G : ℝ := ∑ f : Fin H → Bool, |Ut U (List.ofFn f)| with hG
  have hG0 : 0 ≤ G := Finset.sum_nonneg fun _ _ => abs_nonneg _
  refine ⟨H, ε * H / (4 * (G + 1)), hH0, by positivity, ?_⟩
  intro σ h hh hper hfreq
  set τ := ε * H / (4 * (G + 1)) with hτ
  have hhR : (0 : ℝ) < h := by exact_mod_cast hh
  -- the periodic window function
  set Ψ : ℕ → ℝ := fun n => Ut U (seg σ n H) with hΨ
  have hΨper : ∀ n, Ψ (n + h) = Ψ n := by
    intro n
    simp only [hΨ]
    congr 1
    unfold seg
    congr 1
    funext i
    rw [add_right_comm]
    rw [hper]
  have hΨB : ∀ n, |Ψ n| ≤ c * H := fun n => by
    have := hc (seg σ n H)
    rwa [length_seg] at this
  -- the period sum in terms of cylinder counts
  have hSfib : ∑ i ∈ Finset.range h, Ψ i =
      ∑ f : Fin H → Bool, (((Finset.range h).filter
        (fun i => (fun j : Fin H => σ (i + j)) = f)).card : ℝ) * Ut U (List.ofFn f) := by
    have hΨg : ∀ i, Ψ i = Ut U (List.ofFn (fun j : Fin H => σ (i + j))) := by
      intro i; simp only [hΨ]; rw [seg_eq_ofFn]
    rw [← Finset.sum_fiberwise_of_maps_to (s := Finset.range h) (t := Finset.univ)
      (g := fun i => fun j : Fin H => σ (i + j)) (fun _ _ => Finset.mem_univ _)]
    refine Finset.sum_congr rfl fun f _ => ?_
    rw [Finset.sum_congr rfl (g := fun _ => Ut U (List.ofFn f))]
    · simp
    · intro i hi
      rw [Finset.mem_filter] at hi
      rw [hΨg, hi.2]
  have hmu : μ = ∑ f : Fin H → Bool, (1 / 2 : ℝ) ^ H * Ut U (List.ofFn f) := by
    rw [hμdef, ← L5340.fairMean_eq_avg]
    simp only [L5340.fairMean, smul_eq_mul, ← Finset.mul_sum]
    simp
  have hdev : |(∑ i ∈ Finset.range h, Ψ i) / h - μ| ≤ τ * G := by
    rw [hSfib, hmu, Finset.sum_div, ← Finset.sum_sub_distrib]
    refine (Finset.abs_sum_le_sum_abs _ _).trans ?_
    rw [hG, Finset.mul_sum]
    refine Finset.sum_le_sum fun f _ => ?_
    have := hfreq f
    have e : (((Finset.range h).filter (fun i => (fun j : Fin H => σ (i + j)) = f)).card : ℝ) *
        Ut U (List.ofFn f) / h - (1 / 2 : ℝ) ^ H * Ut U (List.ofFn f) =
        ((((Finset.range h).filter (fun i => (fun j : Fin H => σ (i + j)) = f)).card : ℝ) / h
          - (1 / 2) ^ H) * Ut U (List.ofFn f) := by ring
    rw [e, abs_mul]
    exact mul_le_mul_of_nonneg_right this (abs_nonneg _)
  have hτG : τ * G ≤ ε * H / 4 := by
    rw [hτ]
    have : G / (G + 1) ≤ 1 := by rw [div_le_one (by linarith)]; linarith
    calc ε * H / (4 * (G + 1)) * G = ε * H / 4 * (G / (G + 1)) := by field_simp
      _ ≤ ε * H / 4 * 1 := by gcongr
      _ = ε * H / 4 := by ring
  have hDε : D ≤ ε * H / 4 := by
    rw [div_le_iff₀ hε] at hHb
    linarith
  have hμ' : |μ - lam * H| ≤ ε * H / 8 := by
    obtain ⟨m1, m2⟩ := hμ
    rw [abs_le]
    have e1 : μ - lam * H = (μ / H - lam) * H := by field_simp
    rw [e1]
    constructor <;> nlinarith
  set X := (∑ i ∈ Finset.range h, Ψ i) / h with hX
  have hXμ : |X - μ| ≤ ε * H / 4 := hdev.trans hτG
  refine ⟨c * H + |lam| * H + 2 * D + 2 * c * H + 2 * h * c + |lam| * H, fun s N => ?_⟩
  have hlamN : lam * N ≤ |lam| * N := by
    have := le_abs_self lam
    nlinarith [Nat.cast_nonneg (α := ℝ) N]
  by_cases hHN : H ≤ N
  · have w1 := window_est hU hD hc0 hc σ s hH0 hHN
    have w2 := periodic_sum hh hΨper hΨB s (N + 1 - H)
    have hW : wsum U σ s H N = ∑ p ∈ Finset.range (N + 1 - H), Ψ (s + p) := rfl
    rw [hW] at w1
    have mR : ((N + 1 - H : ℕ) : ℝ) = N + 1 - H := by
      push_cast [Nat.cast_sub (by omega : H ≤ N + 1)]; ring
    have hmN : ((N + 1 - H : ℕ) : ℝ) ≤ N := by
      rw [mR]; have : (1 : ℝ) ≤ H := by exact_mod_cast hH0
      linarith
    have hm0 : (0 : ℝ) ≤ ((N + 1 - H : ℕ) : ℝ) := Nat.cast_nonneg _
    set m : ℝ := ((N + 1 - H : ℕ) : ℝ) with hm
    set W := ∑ p ∈ Finset.range (N + 1 - H), Ψ (s + p) with hWdef
    have e2 : m / h * ∑ i ∈ Finset.range h, Ψ i = m * X := by rw [hX]; field_simp
    rw [e2] at w2
    set A := Ut U (seg σ s N) with hA
    have idn : (H : ℝ) * (A - lam * N) = ((H : ℝ) * A - W) + (W - m * X) + m * (X - μ) +
        m * (μ - lam * H) + lam * H * (m - N) := by ring
    have t3 : |m * (X - μ)| ≤ N * (ε * H / 4) := by
      rw [abs_mul, abs_of_nonneg hm0]
      calc m * |X - μ| ≤ N * |X - μ| := by gcongr
        _ ≤ N * (ε * H / 4) := by gcongr
    have t4 : |m * (μ - lam * H)| ≤ N * (ε * H / 8) := by
      rw [abs_mul, abs_of_nonneg hm0]
      calc m * |μ - lam * H| ≤ N * |μ - lam * H| := by gcongr
        _ ≤ N * (ε * H / 8) := by gcongr
    have t5 : |lam * H * (m - N)| ≤ |lam| * H * H := by
      rw [abs_mul, abs_mul, abs_of_nonneg hHR.le]
      have : |m - N| ≤ H := by
        rw [mR, abs_le]; constructor <;> linarith [(by exact_mod_cast hH0 : (1 : ℝ) ≤ H)]
      exact mul_le_mul_of_nonneg_left this (by positivity)
    have htot : |(H : ℝ) * (A - lam * N)| ≤ (N + 2 * H) * D + 2 * c * H * H +
        2 * h * (c * H) + N * (ε * H / 4) + N * (ε * H / 8) + |lam| * H * H := by
      rw [idn]
      refine (abs_add_le _ _).trans ?_
      refine add_le_add ?_ t5
      refine (abs_add_le _ _).trans ?_
      refine add_le_add ?_ t4
      refine (abs_add_le _ _).trans ?_
      refine add_le_add ?_ t3
      refine (abs_add_le _ _).trans ?_
      exact add_le_add w1 w2
    rw [abs_mul, abs_of_pos hHR] at htot
    have hN0 : (0 : ℝ) ≤ N := Nat.cast_nonneg _
    have hND : (N : ℝ) * D ≤ N * (ε * H / 4) := by gcongr
    have hcc : 0 ≤ c * H + |lam| * H + 2 * D + 2 * c * H + 2 * h * c + |lam| * H := by
      positivity
    have hfin : (H : ℝ) * |A - lam * N| ≤
        H * (ε * N + (c * H + |lam| * H + 2 * D + 2 * c * H + 2 * h * c + |lam| * H)) := by
      have n1 : 0 ≤ (N : ℝ) * (ε * H) := by positivity
      have n2 : 0 ≤ c * H * H := by positivity
      have n3 : 0 ≤ |lam| * H * H := by positivity
      have n4 : 0 ≤ D * H := by positivity
      have n5 : 0 ≤ (h : ℝ) * c * H := by positivity
      linarith [hND, htot, n1, n2, n3, n4, n5]
    exact le_of_mul_le_mul_left hfin hHR
  · push Not at hHN
    have hNR : (N : ℝ) ≤ H := by exact_mod_cast hHN.le
    have h1 := hc (seg σ s N)
    rw [length_seg] at h1
    have hN0 : (0 : ℝ) ≤ N := Nat.cast_nonneg _
    have : |lam * N| ≤ |lam| * H := by
      rw [abs_mul, abs_of_nonneg hN0]; gcongr
    have h2 : c * N ≤ c * H := by gcongr
    have : |Ut U (seg σ s N) - lam * N| ≤ |Ut U (seg σ s N)| + |lam * N| := abs_sub _ _
    have hcc : 0 ≤ 2 * D + 2 * c * H + 2 * h * c + |lam| * H := by positivity
    nlinarith [mul_nonneg hε.le hN0]

/-- The sum of `Ut U` over the aligned `H`-blocks of a word. -/
noncomputable def bsum (U : List Bool → ℝ) (H : ℕ) : ℕ → List Bool → ℝ
  | 0, _ => 0
  | q + 1, w => Ut U (w.take H) + bsum U H q (w.drop H)

theorem bsum_est {U : List Bool → ℝ} {D : ℝ} (hU : Defect U D) (H : ℕ) :
    ∀ (q : ℕ) (w : List Bool), w.length = q * H → |Ut U w - bsum U H q w| ≤ q * D := by
  intro q
  induction q with
  | zero =>
    intro w hw
    have : w = [] := List.length_eq_zero_iff.mp (by simpa using hw)
    subst this
    simp [bsum, Ut_nil]
  | succ q ih =>
    intro w hw
    have hlen : H ≤ w.length := by rw [hw]; exact Nat.le_mul_of_pos_left _ (Nat.succ_pos q)
    have h1 := Ut_append hU (w.take H) (w.drop H)
    rw [List.take_append_drop] at h1
    have h2 := ih (w.drop H) (by rw [List.length_drop, hw]; rw [Nat.succ_mul]; omega)
    simp only [bsum]
    obtain ⟨a1, a2⟩ := abs_le.mp h1
    obtain ⟨b1, b2⟩ := abs_le.mp h2
    rw [abs_le]
    push_cast
    constructor <;> linarith

theorem avg_split_le {n₁ n₂ : ℕ} {F : List Bool → ℝ} {G : List Bool → ℝ}
    (h : ∀ u v : List Bool, u.length = n₁ → v.length = n₂ → F (u ++ v) ≤ G u) :
    L5340.avg (n₁ + n₂) F ≤ L5340.avg n₁ G := by
  rw [L5340.avg_append]
  refine L5340.avg_mono n₁ fun u hu => ?_
  have := L5340.avg_mono n₂ (F := fun v => F (u ++ v)) (G := fun _ => G u)
    (fun v hv => h u v hu hv)
  rwa [L5340.avg_const] at this

theorem avg_indicator_le {n : ℕ} {F : List Bool → ℝ} {m t V : ℝ} (ht : 0 < t)
    (hV : L5340.avg n (fun w => (F w - m) ^ 2) ≤ V) :
    L5340.avg n (fun w => if t < |F w - m| then (1 : ℝ) else 0) ≤ V / t ^ 2 := by
  have h1 : L5340.avg n (fun w => if t < |F w - m| then (1 : ℝ) else 0) ≤
      L5340.avg n (fun w => (1 / t ^ 2) * (F w - m) ^ 2) := by
    refine L5340.avg_mono n fun w _ => ?_
    have ht2 : 0 < t ^ 2 := by positivity
    split_ifs with hc
    · rw [one_div, inv_mul_eq_div, le_div_iff₀ ht2, one_mul]
      have h3 : t ^ 2 < (F w - m) ^ 2 := by
        have : t ^ 2 < |F w - m| ^ 2 := by gcongr
        rwa [sq_abs] at this
      exact h3.le
    · positivity
  rw [L5340.avg_mul_left] at h1
  refine h1.trans ?_
  rw [one_div, inv_mul_eq_div]
  gcongr

theorem bsum_var {U : List Bool → ℝ} {H : ℕ} {μ : ℝ} (hμ : μ = L5340.avg H (Ut U)) {B : ℝ}
    (hB : ∀ w : List Bool, w.length = H → |Ut U w - μ| ≤ B) :
    ∀ q : ℕ, L5340.avg (q * H) (fun w => (bsum U H q w - q * μ) ^ 2) ≤ q * B ^ 2 := by
  intro q
  induction q with
  | zero => simp [L5340.avg, bsum]
  | succ q ih =>
    have e : (q + 1) * H = H + q * H := by ring
    rw [e, L5340.avg_append]
    set E1 := L5340.avg (q * H) (fun v => bsum U H q v - q * μ) with hE1
    set E2 := L5340.avg (q * H) (fun v => (bsum U H q v - q * μ) ^ 2) with hE2
    have hinner : ∀ u : List Bool, u.length = H →
        L5340.avg (q * H) (fun v => (bsum U H (q + 1) (u ++ v) - ((q + 1 : ℕ) : ℝ) * μ) ^ 2) =
          (Ut U u - μ) ^ 2 + 2 * (Ut U u - μ) * E1 + E2 := by
      intro u hu
      have h1 : L5340.avg (q * H) (fun v => (bsum U H (q + 1) (u ++ v) - ((q + 1 : ℕ) : ℝ) * μ) ^ 2) =
          L5340.avg (q * H) (fun v => (Ut U u - μ) ^ 2 + (2 * (Ut U u - μ)) *
            (bsum U H q v - q * μ) + (bsum U H q v - q * μ) ^ 2) := by
        refine L5340.avg_congr _ fun v hv => ?_
        simp only [bsum]
        rw [List.take_left' hu, List.drop_left' hu]
        push_cast
        ring
      rw [h1, L5340.avg_add, L5340.avg_add, L5340.avg_const, L5340.avg_mul_left]
    have h2 : L5340.avg H (fun u => (Ut U u - μ) ^ 2 + 2 * E1 * (Ut U u - μ) + E2) =
        L5340.avg H (fun u => (Ut U u - μ) ^ 2) + 2 * E1 * 0 + E2 := by
      rw [L5340.avg_add, L5340.avg_add, L5340.avg_const, L5340.avg_mul_left]
      have h3 : L5340.avg H (fun u => Ut U u - μ) = 0 := by
        rw [L5340.avg_sub, L5340.avg_const, ← hμ]; ring
      rw [h3]
    have h4 : L5340.avg H (fun u => (Ut U u - μ) ^ 2) ≤ B ^ 2 := by
      have := L5340.avg_mono H (F := fun u => (Ut U u - μ) ^ 2) (G := fun _ => B ^ 2)
        (fun u hu => by
          have := hB u hu
          have h0 : 0 ≤ B := le_trans (abs_nonneg _) this
          calc (Ut U u - μ) ^ 2 = |Ut U u - μ| ^ 2 := (sq_abs _).symm
            _ ≤ B ^ 2 := by gcongr)
      rwa [L5340.avg_const] at this
    calc L5340.avg H (fun u => L5340.avg (q * H)
          (fun v => (bsum U H (q + 1) (u ++ v) - ((q + 1 : ℕ) : ℝ) * μ) ^ 2))
        = L5340.avg H (fun u => (Ut U u - μ) ^ 2 + 2 * E1 * (Ut U u - μ) + E2) := by
          refine L5340.avg_congr _ fun u hu => ?_
          rw [hinner u hu]; ring
      _ ≤ ((q + 1 : ℕ) : ℝ) * B ^ 2 := by
          rw [h2]
          push_cast
          linarith [ih]


theorem uniform_concentration {U : List Bool → ℝ} {D : ℝ} (hU : Defect U D) (hD : 0 ≤ D)
    {lam : ℝ} (hlam : Tendsto (fun N : ℕ => L5340.fairMean U N / N) atTop (𝓝 lam)) {ε : ℝ}
    (hε : 0 < ε) :
    ∃ N₀ : ℕ, ∀ N : ℕ, N₀ ≤ N →
      L5340.avg N (fun w => if ε * N < |Ut U w - lam * N| then (1 : ℝ) else 0) ≤ ε := by
  obtain ⟨c, hc0, hc⟩ := abs_Ut_le hU hD
  obtain ⟨H₀, hH₀⟩ := Filter.eventually_atTop.mp
    ((mu_rate hlam).eventually (Metric.ball_mem_nhds lam (by linarith : (0 : ℝ) < ε / 8)))
  obtain ⟨H, hHa, hHb⟩ : ∃ H : ℕ, max H₀ 1 ≤ H ∧ 8 * D / ε ≤ H := by
    obtain ⟨K, hK⟩ := exists_nat_ge (8 * D / ε)
    exact ⟨max (max H₀ 1) K, le_max_left _ _, hK.trans (by exact_mod_cast le_max_right _ _)⟩
  have hH0 : 0 < H := lt_of_lt_of_le (by omega) hHa
  have hHR : (0 : ℝ) < H := by exact_mod_cast hH0
  have hμ := hH₀ H (le_trans (le_max_left _ _) hHa)
  rw [Real.dist_eq, abs_lt] at hμ
  obtain ⟨μ, hμdef⟩ : ∃ μ, μ = L5340.avg H (Ut U) := ⟨_, rfl⟩
  rw [← hμdef] at hμ
  have hDε : D ≤ ε * H / 8 := by
    rw [div_le_iff₀ hε] at hHb
    linarith
  have hμ' : |μ - lam * H| ≤ ε * H / 8 := by
    obtain ⟨m1, m2⟩ := hμ
    rw [abs_le]
    have e1 : μ - lam * H = (μ / H - lam) * H := by field_simp
    rw [e1]
    constructor <;> nlinarith
  have hUH : ∀ w : List Bool, w.length = H → |Ut U w| ≤ c * H := fun w hw => by
    have := hc w; rwa [hw] at this
  have hμc : |μ| ≤ c * H := by
    rw [abs_le]
    constructor
    · have := L5340.avg_mono H (F := fun _ => -(c * H)) (G := Ut U)
        (fun w hw => (abs_le.mp (hUH w hw)).1)
      rw [L5340.avg_const, ← hμdef] at this
      exact this
    · have := L5340.avg_mono H (F := Ut U) (G := fun _ => c * H)
        (fun w hw => (abs_le.mp (hUH w hw)).2)
      rw [L5340.avg_const, ← hμdef] at this
      exact this
  set B : ℝ := 2 * c * H with hBdef
  have hB : ∀ w : List Bool, w.length = H → |Ut U w - μ| ≤ B := by
    intro w hw
    have := hUH w hw
    refine (abs_sub _ _).trans ?_
    rw [hBdef]; linarith
  have hB0 : 0 ≤ B := by positivity
  have hvar := bsum_var hμdef hB
  obtain ⟨N₀, hN₀a, hN₀b, hN₀c⟩ : ∃ N₀ : ℕ, (D + c * H + |lam| * H) * 8 / (5 * ε) ≤ N₀ ∧
      64 * B ^ 2 / (H * ε ^ 3) ≤ N₀ ∧ H ≤ N₀ := by
    obtain ⟨K1, hK1⟩ := exists_nat_ge ((D + c * H + |lam| * H) * 8 / (5 * ε))
    obtain ⟨K2, hK2⟩ := exists_nat_ge (64 * B ^ 2 / (H * ε ^ 3))
    refine ⟨max (max K1 K2) H, hK1.trans ?_, hK2.trans ?_, le_max_right _ _⟩ <;>
      exact_mod_cast (by omega : _ ≤ max (max K1 K2) H)
  refine ⟨N₀, fun N hN => ?_⟩
  obtain ⟨q, hq⟩ : ∃ q, q = N / H := ⟨_, rfl⟩
  obtain ⟨r, hr⟩ : ∃ r, r = N % H := ⟨_, rfl⟩
  have hdm := Nat.div_add_mod' N H
  rw [← hq, ← hr] at hdm
  have hrH : r < H := hr ▸ Nat.mod_lt _ hH0
  have hNR : (H : ℝ) ≤ N := by exact_mod_cast hN₀c.trans hN
  have hN0 : (0 : ℝ) < N := lt_of_lt_of_le hHR hNR
  have hQ0 : (0 : ℝ) ≤ q := Nat.cast_nonneg _
  have hQH : (q : ℝ) * H ≤ N := by exact_mod_cast (by omega : q * H ≤ N)
  have hrR : (r : ℝ) ≤ H := by exact_mod_cast hrH.le
  have hNe : (N : ℝ) = q * H + r := by exact_mod_cast hdm.symm
  have hNN : (D + c * H + |lam| * H) * 8 / (5 * ε) ≤ N := hN₀a.trans (by exact_mod_cast hN)
  have hNN' : D + c * H + |lam| * H ≤ 5 * ε * N / 8 := by
    rw [div_le_iff₀ (by positivity)] at hNN; linarith
  have ht : 0 < ε * N / 8 := by positivity
  have hmain : L5340.avg (q * H + r) (fun w => if ε * N < |Ut U w - lam * N| then (1 : ℝ) else 0)
      ≤ L5340.avg (q * H) (fun u => if ε * N / 8 < |bsum U H q u - q * μ| then (1 : ℝ) else 0) := by
    refine avg_split_le fun u v hu hv => ?_
    split_ifs with h1 h2
    · exact le_rfl
    · exfalso
      have hh2 : |bsum U H q u - q * μ| ≤ ε * N / 8 := not_lt.mp h2
      have f1 := Ut_append hU u v
      have f2 := bsum_est hU H q u hu
      have f4 := hc v
      rw [hv] at f4
      have hcr : c * (r : ℝ) ≤ c * H := mul_le_mul_of_nonneg_left hrR hc0
      have a1 : (q : ℝ) * D ≤ ε * N / 8 := by
        calc (q : ℝ) * D ≤ q * (ε * H / 8) := mul_le_mul_of_nonneg_left hDε hQ0
          _ = ε * (q * H) / 8 := by ring
          _ ≤ ε * N / 8 := by gcongr
      have a2 : (q : ℝ) * |μ - lam * H| ≤ ε * N / 8 := by
        calc (q : ℝ) * |μ - lam * H| ≤ q * (ε * H / 8) := mul_le_mul_of_nonneg_left hμ' hQ0
          _ = ε * (q * H) / 8 := by ring
          _ ≤ ε * N / 8 := by gcongr
      have a3 : |(q : ℝ) * μ - lam * N| ≤ ε * N / 8 + |lam| * H := by
        have e3 : (q : ℝ) * μ - lam * N = q * (μ - lam * H) - lam * r := by rw [hNe]; ring
        rw [e3]
        refine (abs_sub _ _).trans ?_
        rw [abs_mul, abs_mul, abs_of_nonneg hQ0]
        have : |lam| * |(r : ℝ)| ≤ |lam| * H := by
          rw [abs_of_nonneg (Nat.cast_nonneg r : (0 : ℝ) ≤ r)]; gcongr
        linarith
      obtain ⟨g1, g2⟩ := abs_le.mp f1
      obtain ⟨g3, g4⟩ := abs_le.mp f2
      obtain ⟨g5, g6⟩ := abs_le.mp f4
      obtain ⟨g7, g8⟩ := abs_le.mp hh2
      obtain ⟨g9, g10⟩ := abs_le.mp a3
      have h1' := lt_abs.mp h1
      rcases h1' with h1' | h1' <;> linarith
    · exact zero_le_one
    · exact le_rfl
  have hcheb := avg_indicator_le (F := bsum U H q) (m := q * μ) ht (hvar q)
  have hfinal : (q : ℝ) * B ^ 2 / (ε * N / 8) ^ 2 ≤ ε := by
    rw [div_le_iff₀ (by positivity)]
    have k1 : 64 * B ^ 2 ≤ N * (H * ε ^ 3) := by
      have := hN₀b.trans (by exact_mod_cast hN : (N₀ : ℝ) ≤ N)
      rwa [div_le_iff₀ (by positivity)] at this
    have k2 : (H : ℝ) * (q * B ^ 2) ≤ H * (ε * (ε * N / 8) ^ 2) := by
      calc (H : ℝ) * (q * B ^ 2) = (q * H) * B ^ 2 := by ring
        _ ≤ N * B ^ 2 := by gcongr
        _ ≤ N * (N * (H * ε ^ 3) / 64) := by gcongr; linarith
        _ = H * (ε * (ε * N / 8) ^ 2) := by ring
    exact le_of_mul_le_mul_left k2 hHR
  have e : L5340.avg N (fun w => if ε * N < |Ut U w - lam * N| then (1 : ℝ) else 0) =
      L5340.avg (q * H + r) (fun w => if ε * N < |Ut U w - lam * N| then (1 : ℝ) else 0) := by
    rw [← hdm]
  rw [e]
  exact hmain.trans (hcheb.trans hfinal)

/-- The indicator of the cylinder of sequences beginning with the block `f`. -/
noncomputable def cylF {H : ℕ} (f : Fin H → Bool) : BoundedContinuousFunction (ℕ → Bool) ℝ :=
  BoundedContinuousFunction.mkOfCompact
    ⟨fun ω => if ∀ i : Fin H, ω i = f i then 1 else 0, by
      have h : Continuous (fun ω : ℕ → Bool => fun i : Fin H => ω i) :=
        continuous_pi fun i => continuous_apply _
      exact (continuous_of_discreteTopology
        (f := fun y : Fin H → Bool => if ∀ i, y i = f i then (1 : ℝ) else 0)).comp h⟩

theorem cylF_apply {H : ℕ} (f : Fin H → Bool) (ω : ℕ → Bool) :
    cylF f ω = if ∀ i : Fin H, ω i = f i then 1 else 0 := rfl

theorem integral_cylF_fairBernoulli {H : ℕ} (f : Fin H → Bool) :
    (2⁻¹ : ℝ) ^ H ≤ ∫ ω, cylF f ω ∂L5334.fairBernoulli := by
  have htr : ∀ ω, cylF f (L5334.truncate H ω) = cylF f ω := by
    intro ω
    simp only [cylF_apply]
    congr 1
    apply propext
    refine forall_congr' fun i => ?_
    rw [L5334.truncate_apply_of_lt _ i.isLt]
  have h1 : ∫ ω, cylF f ω ∂L5334.fairBernoulli =
      ∫ ω, (fun ω => cylF f ω) (L5334.truncate H ω) ∂L5334.fairBernoulli := by
    congr 1
    funext ω
    exact (htr ω).symm
  rw [h1, L5334.integral_truncate_fairBernoulli]
  set x₀ : Finset.range H → Bool := fun i => if h : i.1 < H then f ⟨i.1, h⟩ else false
  have hx₀ : cylF f (L5334.extendBlock H x₀) = 1 := by
    rw [cylF_apply]
    split_ifs with hc
    · rfl
    · refine absurd (fun i => ?_) hc
      have hi : (i : ℕ) < H := i.isLt
      simp [L5334.extendBlock, x₀, hi]
  calc (2⁻¹ : ℝ) ^ H = (2⁻¹ : ℝ) ^ H * cylF f (L5334.extendBlock H x₀) := by rw [hx₀, mul_one]
    _ ≤ ∑ x : Finset.range H → Bool, (2⁻¹ : ℝ) ^ H * cylF f (L5334.extendBlock H x) := by
      refine Finset.single_le_sum
        (f := fun x => (2⁻¹ : ℝ) ^ H * cylF f (L5334.extendBlock H x))
        (fun x _ => ?_) (Finset.mem_univ x₀)
      rw [cylF_apply]
      split_ifs <;> positivity

theorem periodLength_pos (q : ℚ) : 0 < L5334.periodLength q := by
  set Q := oddPart q.den with hQ
  have hQ0 : 0 < Q := L5334.oddPart_den_pos q
  have hodd : ¬ 2 ∣ Q := L5334.not_two_dvd_oddPart q.den_nz
  have hcop : Nat.Coprime 2 Q := (Nat.Prime.coprime_iff_not_dvd Nat.prime_two).mpr hodd
  have hmod : 2 ^ Nat.totient Q ≡ 1 [MOD Q] := Nat.ModEq.pow_totient hcop
  have h1 : (2 : ZMod Q) ^ Nat.totient Q = 1 := by
    have := (ZMod.natCast_eq_natCast_iff _ _ Q).mpr hmod
    push_cast at this
    exact this
  exact orderOf_pos_iff.mpr (isOfFinOrder_iff_pow_eq_one.mpr ⟨_, Nat.totient_pos.mpr hQ0, h1⟩)

theorem periodDigit_add_period (q : ℚ) (i : ℕ) :
    L5334.periodDigit q (i + L5334.periodLength q) = L5334.periodDigit q i := by
  set Q := oddPart q.den
  set N₀ := (q.num % (Q : ℤ)).toNat
  have hpow : (2 : ZMod Q) ^ L5334.periodLength q = 1 := pow_orderOf_eq_one _
  have hmod : N₀ * 2 ^ i % Q = N₀ * 2 ^ (i + L5334.periodLength q) % Q := by
    rw [← ZMod.natCast_eq_natCast_iff']
    push_cast
    rw [pow_add, hpow, mul_one]
  have := congrFun (L5334.shift_eq_of_mod_eq q hmod) 0
  simpa using this.symm


/-- The frequency of the block `f` among the windows of one period. -/
theorem integral_cylF_period (q : ℚ) {H : ℕ} (f : Fin H → Bool) :
    ∫ ω, cylF f ω ∂(L5334.periodMeasure q) =
      (((Finset.range (L5334.periodLength q)).filter
        (fun i => (fun jj : Fin H => L5334.periodDigit q (i + jj)) = f)).card : ℝ) /
        L5334.periodLength q := by
  rw [L5334.integral_periodMeasure]
  simp only [cylF_apply]
  rw [Finset.sum_boole, inv_mul_eq_div]
  congr 3
  ext i
  simp only [Finset.mem_filter]
  exact and_congr_right fun _ => funext_iff.symm

theorem period_freq {A : ℚ} {j : ℕ → ℕ} (hnorm : L5334.NormalPeriods A j) (H : ℕ) {τ : ℝ}
    (hτ : 0 < τ) :
    ∃ t₁ : ℕ, ∀ t, t₁ ≤ t → ∀ f : Fin H → Bool,
      |(((Finset.range (L5334.periodLength (L5334.leadCoeff A t (j t)))).filter
          (fun i => (fun jj : Fin H => L5334.periodDigit (L5334.leadCoeff A t (j t)) (i + jj)) = f)).card
          : ℝ) / (L5334.periodLength (L5334.leadCoeff A t (j t)) : ℝ) - (1 / 2) ^ H| ≤ τ := by
  have h2H : (0 : ℝ) < 2 ^ H := by positivity
  have hε' : 0 < τ / 2 ^ H := by positivity
  have hT : ∀ f : Fin H → Bool, ∃ t₁ : ℕ, ∀ t, t₁ ≤ t →
      |∫ ω, cylF f ω ∂(L5334.periodMeasure (L5334.leadCoeff A t (j t))) -
        ∫ ω, cylF f ω ∂L5334.fairBernoulli| < τ / 2 ^ H := fun f => by
    obtain ⟨t₀, h⟩ := hnorm (cylF f) (τ / 2 ^ H) hε'
    exact ⟨t₀, fun t ht => h t ht _ rfl⟩
  choose T hT using hT
  refine ⟨Finset.univ.sup T, fun t ht f => ?_⟩
  set q := L5334.leadCoeff A t (j t) with hq
  set h := L5334.periodLength q with hh
  have hh0 : 0 < h := periodLength_pos q
  have hhR : (0 : ℝ) < h := by exact_mod_cast hh0
  set P : (Fin H → Bool) → ℝ := fun g =>
    (((Finset.range h).filter (fun i => (fun jj : Fin H => L5334.periodDigit q (i + jj)) = g)).card
      : ℝ) / h with hP
  have hlow : ∀ g, (1 / 2 : ℝ) ^ H - τ / 2 ^ H ≤ P g := by
    intro g
    have h1 := hT g t (le_trans (Finset.le_sup (Finset.mem_univ g)) ht)
    have h2 := integral_cylF_fairBernoulli g
    have h3 := integral_cylF_period q g
    rw [abs_lt] at h1
    have : (2⁻¹ : ℝ) ^ H = (1 / 2) ^ H := by rw [one_div]
    simp only [hP]
    rw [← h3]
    linarith [h1.1]
  have hsum : ∑ g : Fin H → Bool, P g = 1 := by
    simp only [hP]
    rw [← Finset.sum_div]
    have := Finset.card_eq_sum_card_fiberwise (s := Finset.range h) (t := (Finset.univ : Finset (Fin H → Bool)))
      (f := fun i => fun jj : Fin H => L5334.periodDigit q (i + jj)) (fun _ _ => Finset.mem_univ _)
    rw [Finset.card_range] at this
    rw [div_eq_one_iff_eq hhR.ne']
    exact_mod_cast this.symm
  have hcard : ((Finset.univ : Finset (Fin H → Bool)).card : ℝ) = 2 ^ H := by simp
  have hrest : ((Finset.univ.erase f).card : ℝ) * ((1 / 2 : ℝ) ^ H - τ / 2 ^ H) ≤
      ∑ g ∈ Finset.univ.erase f, P g := by
    have := Finset.card_nsmul_le_sum (Finset.univ.erase f) P ((1 / 2 : ℝ) ^ H - τ / 2 ^ H)
      (fun g _ => hlow g)
    simpa using this
  have hcard' : ((Finset.univ.erase f).card : ℝ) = 2 ^ H - 1 := by
    have hpos : 1 ≤ (Finset.univ : Finset (Fin H → Bool)).card :=
      Finset.card_pos.mpr Finset.univ_nonempty
    rw [Finset.card_erase_of_mem (Finset.mem_univ f), Nat.cast_sub hpos]
    simp
  have hsplit := Finset.add_sum_erase Finset.univ P (Finset.mem_univ f)
  rw [hsum] at hsplit
  have ha : (1 / 2 : ℝ) ^ H * 2 ^ H = 1 := by
    rw [← mul_pow]; norm_num
  rw [abs_le]
  have hb : (2 ^ H - 1) * (τ / 2 ^ H) ≤ τ := by
    calc (2 ^ H - 1) * (τ / 2 ^ H) ≤ 2 ^ H * (τ / 2 ^ H) := by gcongr; linarith
      _ = τ := by field_simp
  have hc : τ / 2 ^ H ≤ τ := by
    rw [div_le_iff₀ h2H]
    have : (1 : ℝ) ≤ 2 ^ H := one_le_pow₀ (by norm_num)
    nlinarith
  rw [hcard'] at hrest
  show -τ ≤ P f - (1 / 2) ^ H ∧ P f - (1 / 2) ^ H ≤ τ
  have := hlow f
  constructor
  · linarith
  · nlinarith

/-- Reading `w` from the accumulator `a` gives `a 2^|w| + value(w)`. -/
theorem foldl_value (w : List Bool) (a : ℕ) :
    w.foldl (fun acc d => 2 * acc + d.toNat) a = a * 2 ^ w.length + wordValue w := by
  induction w generalizing a with
  | nil => simp [wordValue]
  | cons d w ih =>
    have h : wordValue (d :: w) = w.foldl (fun acc d => 2 * acc + d.toNat) (2 * 0 + d.toNat) := rfl
    rw [h, List.foldl_cons, ih, ih, List.length_cons, pow_succ]
    ring

theorem wordValue_append (u w : List Bool) :
    wordValue (u ++ w) = wordValue u * 2 ^ w.length + wordValue w := by
  rw [wordValue, List.foldl_append, foldl_value]
  rfl

theorem wordValue_cons_true (w : List Bool) : wordValue (true :: w) = 2 ^ w.length + wordValue w := by
  rw [show true :: w = [true] ++ w from rfl, wordValue_append]
  simp [wordValue]

theorem wordValue_lt (w : List Bool) : wordValue w < 2 ^ w.length := by
  induction w with
  | nil => simp [wordValue]
  | cons d w ih =>
    rw [show d :: w = [d] ++ w from rfl, wordValue_append, List.length_append, pow_add]
    have : wordValue [d] ≤ 1 := by cases d <;> simp [wordValue]
    simp only [List.length_singleton, pow_one]
    nlinarith

theorem binTail_double_add (m : ℕ) (hm : 1 ≤ m) (c : Bool) :
    binTail (2 * m + c.toNat) = binTail m ++ [c] := by
  have hbits : (2 * m + c.toNat).bits = c :: m.bits := by
    cases c
    · simpa using Nat.bit0_bits m (by omega)
    · simp
  have hne : m.bits ≠ [] := by
    obtain ⟨k, hk | hk⟩ := Nat.even_or_odd' m
    · subst hk; rw [Nat.bit0_bits k (by omega)]; simp
    · subst hk; rw [Nat.bit1_bits k]; simp
  unfold binTail
  rw [hbits, List.reverse_cons]
  obtain ⟨x, l, hl⟩ : ∃ x l, m.bits.reverse = x :: l := by
    cases h : m.bits.reverse with
    | nil => exact absurd (List.reverse_eq_nil_iff.mp h) hne
    | cons x l => exact ⟨x, l, rfl⟩
  rw [hl]
  rfl

theorem wordValue_snoc (w : List Bool) (c : Bool) :
    wordValue (w ++ [c]) = 2 * wordValue w + c.toNat := by
  rw [wordValue_append]
  cases c <;> simp [wordValue] <;> ring

/-- `b(value(1 w)) = w`. -/
theorem binTail_wordValue (w : List Bool) : binTail (wordValue (true :: w)) = w := by
  induction w using List.reverseRecOn with
  | nil => rfl
  | append_singleton w c ih =>
    rw [← List.cons_append, wordValue_snoc, binTail_double_add _ (by
      rw [wordValue_cons_true]; have := Nat.one_le_two_pow (n := w.length); omega), ih]

/-- `value(1 b(n)) = n` for `n ≥ 1`. -/
theorem wordValue_binTail {n : ℕ} (hn : 1 ≤ n) : wordValue (true :: binTail n) = n := by
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    rcases Nat.even_or_odd' n with ⟨m, hm | hm⟩
    · have hm1 : 1 ≤ m := by omega
      have : n = 2 * m + false.toNat := by simp [hm]
      rw [this, binTail_double_add m hm1, ← List.cons_append, wordValue_snoc, ih m (by omega) hm1]
    · rcases Nat.eq_zero_or_pos m with h0 | hpos
      · subst h0; simp at hm; subst hm; rfl
      · have : n = 2 * m + true.toNat := by simp [hm]
        rw [this, binTail_double_add m hpos, ← List.cons_append, wordValue_snoc,
          ih m (by omega) hpos]

/-- `2^|b(n)| ≤ n < 2^(|b(n)|+1)` for `n ≥ 1`. -/
theorem pow_binTail_le {n : ℕ} (hn : 1 ≤ n) :
    2 ^ (binTail n).length ≤ n ∧ n < 2 ^ ((binTail n).length + 1) := by
  have h := wordValue_binTail hn
  rw [wordValue_cons_true] at h
  have := wordValue_lt (binTail n)
  constructor
  · omega
  · rw [pow_succ]; omega


/-- `n_k = value(1 p v^k s)` is affine in `2^(lk)`. -/
theorem numeratorWord_affine (p v s : List Bool) (hl : 0 < v.length) :
    ∃ A B : ℚ, ∀ k : ℕ, (numeratorWord p v s k : ℚ) = A * 2 ^ (v.length * k) + B := by
  set a : ℚ := ((wordValue (true :: p) : ℕ) : ℚ)
  set b : ℚ := ((wordValue v : ℕ) : ℚ)
  set c : ℚ := ((wordValue s : ℕ) : ℚ)
  set l := v.length
  set e := s.length
  have hD : (2 : ℚ) ^ l - 1 ≠ 0 := by
    have : (2 : ℚ) ≤ 2 ^ l := by
      calc (2 : ℚ) = 2 ^ 1 := by norm_num
        _ ≤ 2 ^ l := pow_le_pow_right₀ (by norm_num) hl
    linarith
  have hy : ∀ k : ℕ, (wordValue (true :: (p ++ (List.replicate k v).flatten)) : ℚ) =
      (a + b / (2 ^ l - 1)) * 2 ^ (l * k) - b / (2 ^ l - 1) := by
    intro k
    induction k with
    | zero => simp [a]
    | succ k ih =>
      rw [List.replicate_succ', List.flatten_append, List.flatten_cons, List.flatten_nil,
        List.append_nil, ← List.append_assoc, ← List.cons_append, wordValue_append]
      push_cast
      rw [ih, mul_add, mul_one, pow_add]
      field_simp
      ring
  refine ⟨(a + b / (2 ^ l - 1)) * 2 ^ e, c - b / (2 ^ l - 1) * 2 ^ e, fun k => ?_⟩
  rw [numeratorWord, ← List.cons_append, wordValue_append]
  push_cast
  rw [hy]
  ring

/-- The inverse source in integers: `3^t (x+1) = 2^t (2^j n + 1)`. -/
theorem inverse_eq {t j n x : ℕ} (hx : (x : ℚ) = inverseSource t j n) :
    3 ^ t * (x + 1) = 2 ^ t * (2 ^ j * n + 1) := by
  rw [inverseSource] at hx
  have h3 : (3 : ℚ) ^ t ≠ 0 := by positivity
  have : (3 : ℚ) ^ t * ((x : ℚ) + 1) = 2 ^ t * (2 ^ j * n + 1) := by
    rw [hx]; field_simp; ring
  exact_mod_cast this

/-- The inverse source is at most `t + j + 1` digits longer. -/
theorem len_upper {t j n x : ℕ} (h : 3 ^ t * (x + 1) = 2 ^ t * (2 ^ j * n + 1)) (hn : 1 ≤ n)
    (hx : 1 ≤ x) : (binTail x).length ≤ (binTail n).length + t + j + 1 := by
  obtain ⟨hx1, -⟩ := pow_binTail_le hx
  obtain ⟨-, hn2⟩ := pow_binTail_le hn
  have h3 : 1 ≤ 3 ^ t := Nat.one_le_pow _ _ (by norm_num)
  have hjn : 1 ≤ 2 ^ j * n := Nat.one_le_iff_ne_zero.mpr (by positivity)
  have : 2 ^ (binTail x).length < 2 ^ ((binTail n).length + t + j + 2) := by
    calc 2 ^ (binTail x).length ≤ x := hx1
      _ < 3 ^ t * (x + 1) := by nlinarith
      _ = 2 ^ t * (2 ^ j * n + 1) := h
      _ ≤ 2 ^ t * (2 * (2 ^ j * n)) := by gcongr; omega
      _ < 2 ^ t * (2 * (2 ^ j * 2 ^ ((binTail n).length + 1))) := by gcongr
      _ = 2 ^ ((binTail n).length + t + j + 2) := by ring
  have := (Nat.pow_lt_pow_iff_right (by norm_num)).mp this
  omega

/-- The inverse source is at most `2t` digits shorter. -/
theorem len_lower {t j n x : ℕ} (h : 3 ^ t * (x + 1) = 2 ^ t * (2 ^ j * n + 1)) (hn : 1 ≤ n)
    (hx : 1 ≤ x) : (binTail n).length ≤ (binTail x).length + 2 * t := by
  obtain ⟨-, hx2⟩ := pow_binTail_le hx
  obtain ⟨hn1, -⟩ := pow_binTail_le hn
  have h2t : 1 ≤ 2 ^ t := Nat.one_le_two_pow
  have h2j : 1 ≤ 2 ^ j := Nat.one_le_two_pow
  have : 2 ^ (binTail n).length < 2 ^ (2 * t + (binTail x).length + 1) := by
    calc 2 ^ (binTail n).length ≤ n := hn1
      _ ≤ 2 ^ j * n := Nat.le_mul_of_pos_left _ (by positivity)
      _ < 2 ^ j * n + 1 := Nat.lt_succ_self _
      _ ≤ 2 ^ t * (2 ^ j * n + 1) := Nat.le_mul_of_pos_left _ (by positivity)
      _ = 3 ^ t * (x + 1) := h.symm
      _ ≤ 4 ^ t * 2 ^ ((binTail x).length + 1) := by
        gcongr
        · norm_num
        · omega
      _ = 2 ^ (2 * t + (binTail x).length + 1) := by
        rw [show (4 : ℕ) = 2 ^ 2 by norm_num, ← pow_mul, ← pow_add]; ring_nf
  have := (Nat.pow_lt_pow_iff_right (by norm_num)).mp this
  omega

theorem length_binTail_numeratorWord (p v s : List Bool) (k : ℕ) :
    (binTail (numeratorWord p v s k)).length = p.length + v.length * k + s.length := by
  rw [numeratorWord, binTail_wordValue]
  simp only [List.length_append, List.length_flatten, List.map_replicate, List.sum_replicate,
    smul_eq_mul]
  ring

theorem eval_mono {r : ℕ} (e : L5340.LatticeExpr r) {x y : Fin r → ℝ} (h : ∀ i, x i ≤ y i) :
    e.eval x ≤ e.eval y := by
  induction e with
  | var i => exact h i
  | min a b iha ihb => exact min_le_min iha ihb
  | max a b iha ihb => exact max_le_max iha ihb
  | addConst a c iha => simp only [L5340.LatticeExpr.eval]; linarith

theorem weak_step {W : ℕ → ℝ} (hW : Weak W) {n : ℕ} (hn : 2 ≤ n) :
    W (Collatz.collatzT n) ≤ W n := by
  rcases Nat.even_or_odd' n with ⟨m, rfl | rfl⟩
  · rw [Collatz.collatzT_of_even (by omega)]
    have : 2 * m / 2 = m := by omega
    rw [this]
    exact (hW m (by omega)).1
  · rw [Collatz.collatzT_of_odd (by omega)]
    have : (3 * (2 * m + 1) + 1) / 2 = 3 * m + 2 := by omega
    rw [this]
    exact (hW m (by omega)).2

theorem collatzT_le_two {n : ℕ} (h : n ≤ 2) : Collatz.collatzT n ≤ 2 := by
  interval_cases n <;> decide

theorem iterate_le_two {n : ℕ} (h : n ≤ 2) : ∀ i, Collatz.collatzT^[i] n ≤ 2 := by
  intro i
  induction i with
  | zero => exact h
  | succ i ih => rw [Function.iterate_succ_apply']; exact collatzT_le_two ih

theorem weak_iterate {W : ℕ → ℝ} (hW : Weak W) :
    ∀ i x, 3 ≤ Collatz.collatzT^[i] x → W (Collatz.collatzT^[i] x) ≤ W x := by
  intro i
  induction i with
  | zero => intros; exact le_rfl
  | succ i ih =>
    intro x hx
    rw [Function.iterate_succ_apply] at hx ⊢
    have hx2 : 2 ≤ x := by
      by_contra h
      have := iterate_le_two (n := Collatz.collatzT x) (collatzT_le_two (by omega)) i
      omega
    exact le_trans (ih _ hx) (weak_step hW hx2)

theorem avg_finset_sum {ι : Type} (s : Finset ι) (n : ℕ) (F : ι → List Bool → ℝ) :
    L5340.avg n (fun w => ∑ i ∈ s, F i w) = ∑ i ∈ s, L5340.avg n (F i) := by
  classical
  induction s using Finset.induction_on with
  | empty => simpa using L5340.avg_const n 0
  | insert a s ha ih =>
    simp only [Finset.sum_insert ha]
    rw [L5340.avg_add, ih]

theorem blocks_pow {U : List Bool → ℝ} {D : ℝ} (hU : Defect U D) (v : List Bool) :
    ∀ k : ℕ, |Ut U (List.replicate k v).flatten - k * Ut U v| ≤ k * D := by
  intro k
  induction k with
  | zero => simp [Ut_nil]
  | succ k ih =>
    rw [List.replicate_succ, List.flatten_cons]
    have h1 := Ut_append hU v (List.replicate k v).flatten
    obtain ⟨a1, a2⟩ := abs_le.mp ih
    obtain ⟨b1, b2⟩ := abs_le.mp h1
    push_cast
    rw [abs_le]
    constructor <;> linarith

theorem ones_rate {U : List Bool → ℝ} {D : ℝ} (hU : Defect U D) :
    ∃ ρ : ℝ, Tendsto (fun a : ℕ => Ut U (List.replicate a true) / a) atTop (𝓝 ρ) := by
  set V : List Bool → ℝ := fun w => U (List.replicate w.length true) with hV
  have hVD : ∀ u v : List Bool, |V (u ++ v) - V u - V v + V []| ≤ D := by
    intro u v
    have := hU (List.replicate u.length true) (List.replicate v.length true)
    simp only [hV, List.length_append, List.replicate_add, List.length_nil, List.replicate_zero]
    exact this
  obtain ⟨ρ, hρ⟩ := L5340.exists_rate V D hVD
  refine ⟨ρ, ?_⟩
  have hfm : ∀ N : ℕ, L5340.fairMean V N = U (List.replicate N true) := by
    intro N
    rw [L5340.fairMean_eq_avg]
    rw [L5340.avg_congr N (G := fun _ => U (List.replicate N true))
      (fun w hw => by simp [hV, hw]), L5340.avg_const]
  have h2 : Tendsto (fun N : ℕ => U [] / (N : ℝ)) atTop (𝓝 0) :=
    tendsto_const_div_atTop_nhds_zero_nat _
  have h3 := hρ.sub h2
  rw [sub_zero] at h3
  refine h3.congr (fun N => ?_)
  rw [hfm, Ut, sub_div]

theorem exists_good_word {r : ℕ} {U : Fin r → List Bool → ℝ} {lam : Fin r → ℝ}
    (hconc : ∀ i, ∀ ε : ℝ, 0 < ε → ∃ N₀ : ℕ, ∀ N : ℕ, N₀ ≤ N →
      L5340.avg N (fun w => if ε * N < |Ut (U i) w - lam i * N| then (1 : ℝ) else 0) ≤ ε)
    {ε : ℝ} (hε : 0 < ε) :
    ∃ N₀ : ℕ, ∀ N : ℕ, N₀ ≤ N → ∃ w : List Bool, w.length = N ∧
      ∀ i, |Ut (U i) w - lam i * N| ≤ ε * N := by
  set ε₀ := min ε (1 / ((r : ℝ) + 1)) with hε₀
  have hε₀pos : 0 < ε₀ := lt_min hε (by positivity)
  choose N₀ hN₀ using fun i => hconc i ε₀ hε₀pos
  refine ⟨Finset.univ.sup N₀, fun N hN => ?_⟩
  set F : List Bool → ℝ := fun w => ∑ i : Fin r,
    if ε₀ * N < |Ut (U i) w - lam i * N| then (1 : ℝ) else 0 with hF
  have havg : L5340.avg N F ≤ r * ε₀ := by
    rw [hF, avg_finset_sum]
    calc ∑ i : Fin r, L5340.avg N (fun w => if ε₀ * N < |Ut (U i) w - lam i * N| then (1 : ℝ) else 0)
        ≤ ∑ _i : Fin r, ε₀ := Finset.sum_le_sum fun i _ =>
          hN₀ i N (le_trans (Finset.le_sup (Finset.mem_univ i)) hN)
      _ = r * ε₀ := by simp
  have hlt : (r : ℝ) * ε₀ < 1 := by
    calc (r : ℝ) * ε₀ ≤ r * (1 / ((r : ℝ) + 1)) := by
          gcongr; exact min_le_right _ _
      _ < 1 := by
          rw [mul_one_div, div_lt_one (by positivity)]; linarith
  by_contra hno
  push Not at hno
  have hall : ∀ w : List Bool, w.length = N → (1 : ℝ) ≤ F w := by
    intro w hw
    obtain ⟨i, hi⟩ := hno w hw
    have h1 : ε₀ * N < |Ut (U i) w - lam i * N| := lt_of_le_of_lt
      (mul_le_mul_of_nonneg_right (min_le_left _ _) (Nat.cast_nonneg N)) hi
    rw [hF]
    calc (1 : ℝ) = if ε₀ * N < |Ut (U i) w - lam i * N| then (1 : ℝ) else 0 := by simp [h1]
      _ ≤ ∑ j : Fin r, if ε₀ * N < |Ut (U j) w - lam j * N| then (1 : ℝ) else 0 :=
        Finset.single_le_sum (f := fun j => if ε₀ * N < |Ut (U j) w - lam j * N| then (1 : ℝ) else 0)
          (fun j _ => by split_ifs <;> norm_num) (Finset.mem_univ i)
  have := L5340.avg_mono N (F := fun _ => (1 : ℝ)) (G := F) hall
  rw [L5340.avg_const] at this
  linarith


theorem exists_infinite_s (v : List Bool) :
    ∃ s : List Bool, {k : ℕ | ¬ 3 ∣ L5334.numeratorWord [] v s k}.Infinite := by
  by_cases hinf : {k : ℕ | ¬ 3 ∣ L5334.numeratorWord [] v [] k}.Infinite
  · exact ⟨[], hinf⟩
  · refine ⟨[true], ?_⟩
    rw [Set.not_infinite] at hinf
    obtain ⟨K, hK⟩ := hinf.bddAbove
    have hsub : Set.Ici (K + 1) ⊆ {k : ℕ | ¬ 3 ∣ L5334.numeratorWord [] v [true] k} := by
      intro k hk
      have hk' : K + 1 ≤ k := hk
      have h3 : 3 ∣ L5334.numeratorWord [] v [] k := by
        by_contra hn
        have := hK hn
        omega
      have e : L5334.numeratorWord [] v [true] k = 2 * L5334.numeratorWord [] v [] k + 1 := by
        unfold L5334.numeratorWord
        have := wordValue_snoc (true :: ([] ++ (List.replicate k v).flatten ++ [])) true
        simpa [List.append_assoc] using this
      show ¬ 3 ∣ L5334.numeratorWord [] v [true] k
      rw [e]
      omega
    exact Set.Infinite.mono hsub (Set.Ici_infinite _)

theorem numeratorWord_binTail (v s : List Bool) (k : ℕ) :
    binTail (numeratorWord [] v s k) = (List.replicate k v).flatten ++ s := by
  unfold numeratorWord
  rw [binTail_wordValue]
  simp

theorem three_le_numeratorWord {v s : List Bool} {k : ℕ} (hk : 1 ≤ k) (hv : 2 ≤ v.length) :
    3 ≤ numeratorWord [] v s k := by
  unfold numeratorWord
  rw [wordValue_cons_true]
  have h1 : 2 ≤ ([] ++ (List.replicate k v).flatten ++ s).length := by
    simp only [List.nil_append, List.length_append, List.length_flatten, List.map_replicate,
      List.sum_replicate, smul_eq_mul]
    nlinarith
  have h2 : 2 ^ 2 ≤ 2 ^ ([] ++ (List.replicate k v).flatten ++ s).length :=
    Nat.pow_le_pow_right (by norm_num) h1
  omega

theorem three_part_upper {U : List Bool → ℝ} {D : ℝ} (hU : Defect U D) {c : ℝ}
    (hc : ∀ w : List Bool, |Ut U w| ≤ c * w.length) (P M S : List Bool) :
    Ut U (P ++ M ++ S) ≤ Ut U M + c * P.length + c * S.length + 2 * D := by
  have h1 := Ut_append hU (P ++ M) S
  have h2 := Ut_append hU P M
  have hP := hc P
  have hS := hc S
  obtain ⟨a1, a2⟩ := abs_le.mp h1
  obtain ⟨b1, b2⟩ := abs_le.mp h2
  obtain ⟨c1, c2⟩ := abs_le.mp hP
  obtain ⟨d1, d2⟩ := abs_le.mp hS
  linarith


theorem evalHom_affine {r : ℕ} (Phi : L5340.LatticeExpr r) (x B : Fin r → ℝ) {κ δ : ℝ}
    (hκ : 0 < κ) (hB : ∀ i, |B i| ≤ δ * κ) :
    |Phi.evalHom (fun i => κ * x i + B i) - κ * Phi.evalHom x| ≤ δ * κ := by
  have e : (fun i => κ * x i + B i) = fun i => κ * (x i + B i / κ) := by
    funext i; field_simp
  rw [e, L5340.evalHom_smul Phi κ hκ.le]
  have h := L5340.evalHom_lip Phi (fun i => x i + B i / κ) x δ (fun i => by
    have : x i + B i / κ - x i = B i / κ := by ring
    rw [this, abs_div, abs_of_pos hκ, div_le_iff₀ hκ]
    exact hB i)
  have : κ * Phi.evalHom (fun i => x i + B i / κ) - κ * Phi.evalHom x =
      κ * (Phi.evalHom (fun i => x i + B i / κ) - Phi.evalHom x) := by ring
  rw [this, abs_mul, abs_of_pos hκ, mul_comm]
  exact mul_le_mul_of_nonneg_right h hκ.le

set_option maxHeartbeats 800000 in
theorem pump_ineq {r : ℕ} {U : Fin r → List Bool → ℝ} {Phi : L5340.LatticeExpr r}
    {D : ℝ} (hD : 0 ≤ D) (hU : ∀ i, Defect (U i) D) {lam : Fin r → ℝ}
    (hlam : ∀ i, Tendsto (fun N : ℕ => L5340.fairMean (U i) N / N) atTop (𝓝 (lam i)))
    {rho : Fin r → ℝ}
    (hrho : ∀ i, Tendsto (fun a : ℕ => Ut (U i) (List.replicate a true) / a) atTop (𝓝 (rho i)))
    (hweak : Weak (latticeValue U Phi)) :
    Phi.evalHom (fun i => 3 / 4 * lam i + 1 / 4 * rho i) ≤ Phi.evalHom lam := by
  refine le_of_forall_pos_le_add fun ε' hε' => ?_
  obtain ⟨ε, hε0, hεdef⟩ : ∃ ε : ℝ, 0 < ε ∧ ε' = 6 * ε := ⟨ε' / 6, by positivity, by ring⟩
  -- the block lengths and tolerances of the periodic estimates
  choose H τ hH0 hτ0 hper using fun i => periodic_rate (hU i) hD (hlam i) hε0
  -- a fair word and the rate of the ones
  obtain ⟨N₀, hN₀⟩ := exists_good_word (U := U) (lam := lam)
    (fun i ε hε => uniform_concentration (hU i) hD (hlam i) hε) hε0
  have hones : ∀ i, ∃ a₀ : ℕ, ∀ a : ℕ, a₀ ≤ a →
      |Ut (U i) (List.replicate a true) - rho i * a| ≤ ε * a := by
    intro i
    obtain ⟨N, hN⟩ := Metric.tendsto_atTop.mp (hrho i) ε hε0
    refine ⟨N + 1, fun a ha => ?_⟩
    have ha1 : (0 : ℝ) < a := by exact_mod_cast (by omega : 0 < a)
    have h := hN a (by omega)
    rw [Real.dist_eq] at h
    have e : Ut (U i) (List.replicate a true) - rho i * a =
        (Ut (U i) (List.replicate a true) / a - rho i) * a := by field_simp
    rw [e, abs_mul, abs_of_pos ha1]
    exact mul_le_mul_of_nonneg_right h.le ha1.le
  choose a₀ ha₀ using hones
  obtain ⟨a, haN, ha₀', haD, ha1⟩ :
      ∃ a : ℕ, N₀ ≤ a ∧ (∀ i, a₀ i ≤ a) ∧ D ≤ 2 * ε * a ∧ 1 ≤ a := by
    refine ⟨N₀ + Finset.univ.sup a₀ + ⌈D / (2 * ε)⌉₊ + 1, by omega, fun i => ?_, ?_, by omega⟩
    · have := Finset.le_sup (f := a₀) (Finset.mem_univ i); omega
    · have h1 := Nat.le_ceil (D / (2 * ε))
      have h2 : ((⌈D / (2 * ε)⌉₊ : ℕ) : ℝ) ≤
          ((N₀ + Finset.univ.sup a₀ + ⌈D / (2 * ε)⌉₊ + 1 : ℕ) : ℝ) := by
        exact_mod_cast (by omega)
      rw [div_le_iff₀ (by positivity)] at h1
      nlinarith
  obtain ⟨π, hπlen, hπ⟩ := hN₀ (3 * a) (by omega)
  obtain ⟨v, hv⟩ : ∃ v : List Bool, v = π ++ List.replicate a true := ⟨_, rfl⟩
  have hvlen : v.length = 4 * a := by simp [hv, hπlen]; ring
  have hl : 0 < v.length := by omega
  have haR : (1 : ℝ) ≤ a := by exact_mod_cast ha1
  have hvlow : ∀ i, (4 * a : ℝ) * (3 / 4 * lam i + 1 / 4 * rho i) - ε * (4 * a) - D ≤ Ut (U i) v := by
    intro i
    have h1 := Ut_append (hU i) π (List.replicate a true)
    have h2 := hπ i
    have h3 := ha₀ i a (ha₀' i)
    push_cast at h2
    obtain ⟨a1, a2⟩ := abs_le.mp h1
    obtain ⟨b1, b2⟩ := abs_le.mp h2
    obtain ⟨c1, c2⟩ := abs_le.mp h3
    rw [← hv] at a1
    linarith
  -- the pumped words
  obtain ⟨s, hs⟩ := exists_infinite_s v
  obtain ⟨A, B, hAB⟩ := numeratorWord_affine [] v s hl
  obtain ⟨j, E', hseg, ⟨t₀, hpieces⟩, hnorm⟩ :=
    L5334.claim [] v s hl A B hAB _ hs (fun k hk => hk)
  -- a deep enough inverse depth
  choose t₁ ht₁ using fun i => period_freq hnorm (H i) (hτ0 i)
  obtain ⟨t, htt₀, htt₁⟩ : ∃ t : ℕ, t₀ ≤ t ∧ ∀ i, t₁ i ≤ t :=
    ⟨t₀ + Finset.univ.sup t₁, by omega, fun i => by
      have := Finset.le_sup (f := t₁) (Finset.mem_univ i); omega⟩
  have hh0 : 0 < periodLength (leadCoeff A t (j t)) := periodLength_pos _
  have hσper : ∀ n, periodDigit (leadCoeff A t (j t)) (n + periodLength (leadCoeff A t (j t))) =
      periodDigit (leadCoeff A t (j t)) n := fun n => periodDigit_add_period _ n
  have hC : ∀ i, ∃ C : ℝ, ∀ s N : ℕ,
      |Ut (U i) (seg (periodDigit (leadCoeff A t (j t))) s N) - lam i * N| ≤ ε * N + C :=
    fun i => hper i _ _ hh0 hσper (ht₁ i t (htt₁ i))
  choose C hC using hC
  obtain ⟨-, hE'inf, K, hK⟩ := hseg t
  obtain ⟨L, K', hpc⟩ := hpieces t htt₀
  choose c hc0 hc using fun i => abs_Ut_le (hU i) hD
  obtain ⟨Kc, hKc0, hKc⟩ := L5340.eval_close Phi
  -- the constants independent of the pump parameter `k`
  obtain ⟨c3, hc3⟩ : ∃ c3 : ℝ, c3 = 2 * (L : ℝ) + s.length + 2 * t + j t + 1 := ⟨_, rfl⟩
  obtain ⟨Cup, hCup⟩ : ∃ Cup : Fin r → ℝ, Cup = fun i =>
      U i [] + |lam i + ε| * c3 + C i + 2 * c i * L + 2 * D := ⟨_, rfl⟩
  obtain ⟨Clow, hClow⟩ : ∃ Clow : Fin r → ℝ, Clow = fun i =>
      |Ut (U i) s| + D + |U i []| := ⟨_, rfl⟩
  obtain ⟨Csum, hCsum⟩ : ∃ Csum : ℝ, Csum = ∑ i, (|Cup i| + Clow i) + 2 * Kc + 1 :=
    ⟨_, rfl⟩
  have hClow0 : ∀ i, 0 ≤ Clow i := fun i => by rw [hClow]; positivity
  have hsumnn : 0 ≤ ∑ i, (|Cup i| + Clow i) :=
    Finset.sum_nonneg fun i _ => add_nonneg (abs_nonneg _) (hClow0 i)
  have hCupS : ∀ i, |Cup i| ≤ Csum := fun i => by
    have h1 : |Cup i| + Clow i ≤ ∑ i, (|Cup i| + Clow i) :=
      Finset.single_le_sum (f := fun i => |Cup i| + Clow i)
        (fun i _ => add_nonneg (abs_nonneg _) (hClow0 i)) (Finset.mem_univ i)
    linarith [hClow0 i, hCsum, hKc0]
  have hClowS : ∀ i, Clow i ≤ Csum := fun i => by
    have h1 : |Cup i| + Clow i ≤ ∑ i, (|Cup i| + Clow i) :=
      Finset.single_le_sum (f := fun i => |Cup i| + Clow i)
        (fun i _ => add_nonneg (abs_nonneg _) (hClow0 i)) (Finset.mem_univ i)
    linarith [abs_nonneg (Cup i), hCsum, hKc0]
  have hKcS : 2 * Kc ≤ Csum := by linarith
  have hCsum0 : 0 ≤ Csum := by linarith
  -- a large pump parameter
  obtain ⟨k, hkE', hkgt⟩ := hE'inf.exists_gt (max (max K K') ⌈Csum / ε⌉₊ + 1)
  have hkK : K ≤ k := by omega
  have hkK' : K' ≤ k := by omega
  have hk1 : 1 ≤ k := by omega
  have hkC : Csum / ε ≤ k := by
    have := Nat.le_ceil (Csum / ε)
    have h2 : (⌈Csum / ε⌉₊ : ℝ) ≤ k := by exact_mod_cast (by omega : ⌈Csum / ε⌉₊ ≤ k)
    linarith
  obtain ⟨x, hxq, hx0, hx3, -, -, hxT⟩ := hK k hkE' hkK
  obtain ⟨P, S, s₀, m, hP, hS, hxb⟩ := hpc k hkE' hkK' x hxq
  have hvge : 2 ≤ v.length := by omega
  have hn3 := three_le_numeratorWord (v := v) (s := s) hk1 hvge
  have hW : latticeValue U Phi (numeratorWord [] v s k) ≤ latticeValue U Phi x := by
    have := weak_iterate hweak (t + j t) x (by rw [hxT]; exact hn3)
    rwa [hxT] at this
  -- the lengths
  have hnlen : (binTail (numeratorWord [] v s k)).length = v.length * k + s.length := by
    rw [length_binTail_numeratorWord]; simp
  have hn1 : 1 ≤ numeratorWord [] v s k := by omega
  have hxe := inverse_eq hxq
  have hup := len_upper hxe hn1 hx0
  have hlo := len_lower hxe hn1 hx0
  have hxlen : (binTail x).length = P.length + m + S.length := by rw [hxb]; simp [add_assoc]
  have e1 : m + P.length + S.length ≤ v.length * k + s.length + t + j t + 1 := by omega
  have e2 : v.length * k + s.length ≤ m + P.length + S.length + 2 * t := by omega
  have e1' : (m : ℝ) + P.length + S.length ≤ (v.length : ℝ) * k + s.length + t + j t + 1 := by
    exact_mod_cast e1
  have e2' : (v.length : ℝ) * k + s.length ≤ (m : ℝ) + P.length + S.length + 2 * t := by
    exact_mod_cast e2
  have hPR : (P.length : ℝ) ≤ L := by exact_mod_cast hP
  have hSR : (S.length : ℝ) ≤ L := by exact_mod_cast hS
  have hPnn : (0 : ℝ) ≤ P.length := Nat.cast_nonneg _
  have hSnn : (0 : ℝ) ≤ S.length := Nat.cast_nonneg _
  have hsnn : (0 : ℝ) ≤ s.length := Nat.cast_nonneg _
  have htnn : (0 : ℝ) ≤ t := Nat.cast_nonneg _
  have hjnn : (0 : ℝ) ≤ j t := Nat.cast_nonneg _
  obtain ⟨κ, hκ⟩ : ∃ κ : ℝ, κ = (v.length : ℝ) * k := ⟨_, rfl⟩
  rw [← hκ] at e1' e2'
  have hmκ : |(m : ℝ) - κ| ≤ c3 := by
    rw [abs_le]; constructor <;> linarith
  have hvlenR : (v.length : ℝ) = 4 * a := by exact_mod_cast hvlen
  have hℓD : 2 * D ≤ ε * (v.length : ℝ) := by rw [hvlenR]; nlinarith [haD]
  have hvlow' : ∀ i, (v.length : ℝ) * (3 / 4 * lam i + 1 / 4 * rho i) - ε * (v.length : ℝ) - D ≤
      Ut (U i) v := fun i => by rw [hvlenR]; exact hvlow i
  have hUx : ∀ i, U i (binTail x) ≤ (lam i + ε) * κ + Cup i := by
    intro i
    have hxb' : binTail x = P ++ seg (periodDigit (leadCoeff A t (j t))) s₀ m ++ S := hxb
    have h1 := three_part_upper (hU i) (hc i) P (seg (periodDigit (leadCoeff A t (j t))) s₀ m) S
    rw [← hxb'] at h1
    obtain ⟨h2a, h2b⟩ := abs_le.mp (hC i s₀ m)
    have h3 : c i * P.length ≤ c i * L := mul_le_mul_of_nonneg_left hPR (hc0 i)
    have h4 : c i * S.length ≤ c i * L := mul_le_mul_of_nonneg_left hSR (hc0 i)
    have h5 : (lam i + ε) * ((m : ℝ) - κ) ≤ |lam i + ε| * c3 := by
      calc (lam i + ε) * ((m : ℝ) - κ) ≤ |(lam i + ε) * ((m : ℝ) - κ)| := le_abs_self _
        _ = |lam i + ε| * |(m : ℝ) - κ| := abs_mul _ _
        _ ≤ |lam i + ε| * c3 := by gcongr
    have h6 : Ut (U i) (binTail x) = U i (binTail x) - U i [] := rfl
    rw [hCup]
    simp only
    linarith
  have hLn : ∀ i, κ * (3 / 4 * lam i + 1 / 4 * rho i) + (-(2 * ε * κ + Clow i)) ≤
      U i (binTail (numeratorWord [] v s k)) := by
    intro i
    rw [numeratorWord_binTail]
    have h1 := Ut_append (hU i) (List.replicate k v).flatten s
    obtain ⟨h1a, h1b⟩ := abs_le.mp h1
    obtain ⟨h2a, h2b⟩ := abs_le.mp (blocks_pow (hU i) v k)
    have h4 : (k : ℝ) * ((v.length : ℝ) * (3 / 4 * lam i + 1 / 4 * rho i) - ε * (v.length : ℝ) - D) ≤
        k * Ut (U i) v := mul_le_mul_of_nonneg_left (hvlow' i) (Nat.cast_nonneg k)
    have h5 : (k : ℝ) * (2 * D) ≤ k * (ε * (v.length : ℝ)) :=
      mul_le_mul_of_nonneg_left hℓD (Nat.cast_nonneg k)
    have h6 := neg_abs_le (Ut (U i) s)
    have h7 := neg_abs_le (U i [])
    have h9 : Ut (U i) ((List.replicate k v).flatten ++ s) =
        U i ((List.replicate k v).flatten ++ s) - U i [] := rfl
    rw [hClow, hκ]
    simp only
    linarith
  have hκpos : 0 < κ := by
    rw [hκ]
    have h1 : (0 : ℝ) < v.length := by exact_mod_cast hl
    have h2 : (1 : ℝ) ≤ k := by exact_mod_cast hk1
    positivity
  have hκk : (k : ℝ) ≤ κ := by
    rw [hκ]
    have h1 : (1 : ℝ) ≤ v.length := by exact_mod_cast hl
    have hk0 : (0 : ℝ) ≤ k := Nat.cast_nonneg k
    nlinarith
  have hCε : Csum ≤ ε * κ := by
    have h1 : Csum / ε ≤ κ := hkC.trans hκk
    rw [div_le_iff₀ hε0] at h1
    linarith
  have hchain : Phi.eval (fun i => κ * (3 / 4 * lam i + 1 / 4 * rho i) + (-(2 * ε * κ + Clow i))) ≤
      Phi.eval (fun i => κ * lam i + (ε * κ + Cup i)) := by
    calc _ ≤ Phi.eval (fun i => U i (binTail (numeratorWord [] v s k))) := eval_mono Phi hLn
      _ = latticeValue U Phi (numeratorWord [] v s k) := rfl
      _ ≤ latticeValue U Phi x := hW
      _ = Phi.eval (fun i => U i (binTail x)) := rfl
      _ ≤ _ := eval_mono Phi (fun i => by have := hUx i; linarith)
  have hlowhom := evalHom_affine Phi (fun i => 3 / 4 * lam i + 1 / 4 * rho i)
    (fun i => -(2 * ε * κ + Clow i)) (δ := 3 * ε) hκpos (fun i => by
      have h0 := hClow0 i
      rw [abs_neg, abs_of_nonneg (by positivity)]
      have := hClowS i
      linarith)
  have huphom := evalHom_affine Phi lam (fun i => ε * κ + Cup i) (δ := 2 * ε) hκpos (fun i => by
      have h1 := abs_add_le (ε * κ) (Cup i)
      have h2 : |ε * κ| = ε * κ := abs_of_nonneg (by positivity)
      have := hCupS i
      linarith)
  have hK1 := hKc (fun i => κ * (3 / 4 * lam i + 1 / 4 * rho i) + (-(2 * ε * κ + Clow i)))
  have hK2 := hKc (fun i => κ * lam i + (ε * κ + Cup i))
  rw [abs_le] at hK1 hK2 hlowhom huphom
  have key : κ * Phi.evalHom (fun i => 3 / 4 * lam i + 1 / 4 * rho i) ≤
      κ * (Phi.evalHom lam + ε') := by
    rw [hεdef]
    nlinarith [hlowhom.1, hlowhom.2, huphom.1, huphom.2, hK1.1, hK1.2, hK2.1, hK2.2]
  exact le_of_mul_le_mul_left key hκpos

open Classical in
theorem count_bad (L : ℕ) (P : List Bool → Prop) :
    ((Finset.Ico (2 ^ L) (2 ^ (L + 1))).filter (fun n => P (binTail n))).card ≤
      (Finset.univ.filter (fun f : Fin L → Bool => P (List.ofFn f))).card := by
  have hlen : ∀ n, 2 ^ L ≤ n → n < 2 ^ (L + 1) → (binTail n).length = L := by
    intro n h1 h2
    have hn : 1 ≤ n := le_trans Nat.one_le_two_pow h1
    obtain ⟨a1, a2⟩ := pow_binTail_le hn
    have b1 := (Nat.pow_lt_pow_iff_right (by norm_num : 1 < 2)).mp (lt_of_le_of_lt a1 h2)
    have b2 := (Nat.pow_lt_pow_iff_right (by norm_num : 1 < 2)).mp (lt_of_le_of_lt h1 a2)
    omega
  have hofFn : ∀ n, 2 ^ L ≤ n → n < 2 ^ (L + 1) →
      List.ofFn (fun i : Fin L => (binTail n).getD i false) = binTail n := by
    intro n h1 h2
    have hl := hlen n h1 h2
    apply List.ext_getElem
    · simp [hl]
    · intro i hi1 hi2
      simp only [List.getElem_ofFn]
      rw [List.getD_eq_getElem _ _ (by omega)]
  refine Finset.card_le_card_of_injOn (fun n => fun i : Fin L => (binTail n).getD i false) ?_ ?_
  · intro n hn
    simp only [Finset.coe_filter, Finset.mem_Ico, Set.mem_ofPred_eq, Finset.mem_univ, true_and] at hn ⊢
    rw [hofFn n hn.1.1 hn.1.2]
    exact hn.2
  · intro n hn n' hn' h
    simp only [Finset.coe_filter, Finset.mem_Ico, Set.mem_ofPred_eq] at hn hn'
    have h1 : binTail n = binTail n' := by
      rw [← hofFn n hn.1.1 hn.1.2, ← hofFn n' hn'.1.1 hn'.1.2]
      exact congrArg List.ofFn h
    have hn1 : 1 ≤ n := le_trans Nat.one_le_two_pow hn.1.1
    have hn1' : 1 ≤ n' := le_trans Nat.one_le_two_pow hn'.1.1
    rw [← wordValue_binTail hn1, ← wordValue_binTail hn1', h1]

open Classical in
theorem avg_indicator_eq (N : ℕ) (P : List Bool → Prop) :
    L5340.avg N (fun w => if P w then (1 : ℝ) else 0) =
      ((Finset.univ.filter (fun f : Fin N → Bool => P (List.ofFn f))).card : ℝ) / 2 ^ N := by
  rw [← L5340.fairMean_eq_avg]
  simp only [L5340.fairMean, smul_eq_mul]
  rw [Finset.sum_boole]
  field_simp

/-- The word `w` has some coordinate far from the fair rate. -/
def BadWord {r : ℕ} (U : Fin r → List Bool → ℝ) (lam : Fin r → ℝ) (ε : ℝ) (w : List Bool) : Prop :=
  ∃ i, ε * w.length < |Ut (U i) w - lam i * w.length|

open Classical in
theorem bad_avg_le {r : ℕ} {U : Fin r → List Bool → ℝ} {lam : Fin r → ℝ}
    (hconc : ∀ i, ∀ ε : ℝ, 0 < ε → ∃ N₀ : ℕ, ∀ N : ℕ, N₀ ≤ N →
      L5340.avg N (fun w => if ε * N < |Ut (U i) w - lam i * N| then (1 : ℝ) else 0) ≤ ε)
    {ε η : ℝ} (hε : 0 < ε) (hη : 0 < η) :
    ∃ N₀ : ℕ, ∀ N : ℕ, N₀ ≤ N →
      ((Finset.univ.filter (fun f : Fin N → Bool => BadWord U lam ε (List.ofFn f))).card : ℝ) ≤
        η * 2 ^ N := by
  set ε₀ := min ε (η / ((r : ℝ) + 1)) with hε₀
  have hε₀pos : 0 < ε₀ := lt_min hε (by positivity)
  choose N₀ hN₀ using fun i => hconc i ε₀ hε₀pos
  refine ⟨Finset.univ.sup N₀, fun N hN => ?_⟩
  rw [← div_le_iff₀ (by positivity : (0 : ℝ) < 2 ^ N)] 
  rw [← avg_indicator_eq N (BadWord U lam ε)]
  have h1 : L5340.avg N (fun w => if BadWord U lam ε w then (1 : ℝ) else 0) ≤
      L5340.avg N (fun w => ∑ i : Fin r,
        if ε₀ * N < |Ut (U i) w - lam i * N| then (1 : ℝ) else 0) := by
    refine L5340.avg_mono N fun w hw => ?_
    split_ifs with hb
    · obtain ⟨i, hi⟩ := hb
      rw [hw] at hi
      have h2 : ε₀ * N < |Ut (U i) w - lam i * N| := lt_of_le_of_lt
        (mul_le_mul_of_nonneg_right (min_le_left _ _) (Nat.cast_nonneg N)) hi
      calc (1 : ℝ) = if ε₀ * N < |Ut (U i) w - lam i * N| then (1 : ℝ) else 0 := by simp [h2]
        _ ≤ ∑ j : Fin r, if ε₀ * N < |Ut (U j) w - lam j * N| then (1 : ℝ) else 0 :=
          Finset.single_le_sum
            (f := fun j => if ε₀ * N < |Ut (U j) w - lam j * N| then (1 : ℝ) else 0)
            (fun j _ => by split_ifs <;> norm_num) (Finset.mem_univ i)
    · exact Finset.sum_nonneg fun j _ => by split_ifs <;> norm_num
  refine h1.trans ?_
  rw [avg_finset_sum]
  calc ∑ i : Fin r, L5340.avg N (fun w => if ε₀ * N < |Ut (U i) w - lam i * N| then (1 : ℝ) else 0)
      ≤ ∑ _i : Fin r, ε₀ := Finset.sum_le_sum fun i _ =>
        hN₀ i N (le_trans (Finset.le_sup (Finset.mem_univ i)) hN)
    _ = r * ε₀ := by simp
    _ ≤ r * (η / ((r : ℝ) + 1)) := by gcongr; exact min_le_right _ _
    _ ≤ η := by
        rw [mul_div_assoc', div_le_iff₀ (by positivity)]
        nlinarith [Nat.cast_nonneg (α := ℝ) r]

theorem binTail_length_eq {L n : ℕ} (h1 : 2 ^ L ≤ n) (h2 : n < 2 ^ (L + 1)) :
    (binTail n).length = L := by
  have hn : 1 ≤ n := le_trans Nat.one_le_two_pow h1
  obtain ⟨a1, a2⟩ := pow_binTail_le hn
  have b1 := (Nat.pow_lt_pow_iff_right (by norm_num : 1 < 2)).mp (lt_of_le_of_lt a1 h2)
  have b2 := (Nat.pow_lt_pow_iff_right (by norm_num : 1 < 2)).mp (lt_of_le_of_lt h1 a2)
  omega

/-- The canonical word of `q 2^M + r` is that of `q` followed by the `M`
low digits `b(2^M + r)` of `r`. -/
theorem binTail_decomp {M q r : ℕ} (hq : 1 ≤ q) (hr : r < 2 ^ M) :
    binTail (q * 2 ^ M + r) = binTail q ++ binTail (2 ^ M + r) := by
  have hlen : (binTail (2 ^ M + r)).length = M :=
    binTail_length_eq (by omega) (by rw [pow_succ]; omega)
  have hv : wordValue (binTail (2 ^ M + r)) = r := by
    have h := wordValue_binTail (n := 2 ^ M + r) (by have := Nat.one_le_two_pow (n := M); omega)
    rw [wordValue_cons_true, hlen] at h
    omega
  have hval : wordValue (true :: (binTail q ++ binTail (2 ^ M + r))) = q * 2 ^ M + r := by
    rw [← List.cons_append, wordValue_append, wordValue_binTail hq, hlen, hv]
  rw [← hval, binTail_wordValue]

theorem y_bounds {K a : ℕ} (ha1 : 2 ^ (3 * K) < a) (ha2 : a < 2 ^ (3 * K + 1)) :
    3 ^ K ≤ (3 ^ K * a - 1) / 2 ^ (3 * K) ∧ (3 ^ K * a - 1) / 2 ^ (3 * K) < 2 * 3 ^ K := by
  have hT : 1 ≤ 3 ^ K := Nat.one_le_pow _ _ (by norm_num)
  have hP : 0 < 2 ^ (3 * K) := by positivity
  rw [pow_succ] at ha2
  obtain ⟨T, hTd⟩ : ∃ T, T = 3 ^ K := ⟨_, rfl⟩
  obtain ⟨P, hPd⟩ : ∃ P, P = 2 ^ (3 * K) := ⟨_, rfl⟩
  rw [← hTd] at hT ⊢
  rw [← hPd] at hP ha1 ha2 ⊢
  constructor
  · rw [Nat.le_div_iff_mul_le hP]
    have h1 : T * (P + 1) ≤ T * a := Nat.mul_le_mul_left _ ha1
    have h2 : T * (P + 1) = T * P + T := by ring
    omega
  · rw [Nat.div_lt_iff_lt_mul hP]
    have h1 : T * (a + 1) ≤ T * (P * 2) := Nat.mul_le_mul_left _ ha2
    have h2 : T * (a + 1) = T * a + T := by ring
    have h3 : T * (P * 2) = 2 * T * P := by ring
    omega


theorem fiber_close {K M a a' q : ℕ} (ha : 1 ≤ a) (haa : a ≤ a')
    (h1 : (3 ^ K * a - 1) / 2 ^ M = q) (h2 : (3 ^ K * a' - 1) / 2 ^ M = q) :
    3 ^ K * (a' - a) < 2 ^ M := by
  have hP : 0 < 2 ^ M := by positivity
  have hT : 1 ≤ 3 ^ K := Nat.one_le_pow _ _ (by norm_num)
  have e1 := Nat.div_mul_le_self (3 ^ K * a - 1) (2 ^ M)
  have e2 := Nat.lt_div_mul_add hP (a := 3 ^ K * a - 1)
  have e3 := Nat.div_mul_le_self (3 ^ K * a' - 1) (2 ^ M)
  have e4 := Nat.lt_div_mul_add hP (a := 3 ^ K * a' - 1)
  rw [h1] at e1 e2
  rw [h2] at e3 e4
  have e5 : 3 ^ K * (a' - a) = 3 ^ K * a' - 3 ^ K * a := Nat.mul_sub _ _ _
  have e6 : 3 ^ K * 1 ≤ 3 ^ K * a := Nat.mul_le_mul_left _ ha
  have e7 : 3 ^ K * a ≤ 3 ^ K * a' := Nat.mul_le_mul_left _ haa
  omega

theorem fiber_card {K M : ℕ} (B : ℕ → Prop) [DecidablePred B] (q : ℕ) :
    (((Finset.Ioo (2 ^ M) (2 ^ (M + 1))).filter (fun a => B a)).filter
      (fun a => (3 ^ K * a - 1) / 2 ^ M = q)).card ≤ 2 ^ M / 3 ^ K + 1 := by
  have hT : 0 < 3 ^ K := by positivity
  have hP : 0 < 2 ^ M := by positivity
  have hclose : ∀ a a' : ℕ, 2 ^ M < a → a ≤ a' → (3 ^ K * a - 1) / 2 ^ M = q →
      (3 ^ K * a' - 1) / 2 ^ M = q → a' - a < 2 ^ M / 3 ^ K + 1 := by
    intro a a' ha haa h1 h2
    have := fiber_close (K := K) (M := M) (by omega) haa h1 h2
    have h3 : a' - a ≤ 2 ^ M / 3 ^ K := (Nat.le_div_iff_mul_le hT).mpr (by nlinarith)
    omega
  calc _ ≤ (Finset.range (2 ^ M / 3 ^ K + 1)).card := by
        refine Finset.card_le_card_of_injOn (fun a => a % (2 ^ M / 3 ^ K + 1)) ?_ ?_
        · intro a _; simp [Nat.mod_lt _ (Nat.succ_pos _)]
        · intro a ha a' ha' h
          rw [Finset.mem_coe, Finset.mem_filter, Finset.mem_filter, Finset.mem_Ioo] at ha ha'
          have hmod : a ≡ a' [MOD (2 ^ M / 3 ^ K + 1)] := h
          rcases le_total a a' with hle | hle
          · have hd := (Nat.modEq_iff_dvd' hle).mp hmod
            have := hclose a a' ha.1.1.1 hle ha.2 ha'.2
            have h0 : a' - a = 0 := Nat.eq_zero_of_dvd_of_lt hd this
            omega
          · have hd := (Nat.modEq_iff_dvd' hle).mp hmod.symm
            have := hclose a' a ha'.1.1.1 hle ha'.2 ha.2
            have h0 : a - a' = 0 := Nat.eq_zero_of_dvd_of_lt hd this
            omega
    _ = _ := Finset.card_range _


open Classical in
theorem bad_high_count {K : ℕ} (B : ℕ → Prop) {η : ℝ} (hη : 0 ≤ η)
    (hdy : ∀ L : ℕ, K ≤ L →
      (((Finset.Ico (2 ^ L) (2 ^ (L + 1))).filter (fun n => B n)).card : ℝ) ≤ η * 2 ^ L) :
    (((Finset.Ioo (2 ^ (3 * K)) (2 ^ (3 * K + 1))).filter
      (fun a => B ((3 ^ K * a - 1) / 2 ^ (3 * K)))).card : ℝ) ≤ 6 * η * 2 ^ (3 * K) := by
  have hKM : 3 ^ K ≤ 2 ^ (3 * K) := by
    rw [pow_mul]; exact Nat.pow_le_pow_left (by norm_num) K
  have hT : 0 < 3 ^ K := by positivity
  set f : ℕ → ℕ := fun a => (3 ^ K * a - 1) / 2 ^ (3 * K) with hf
  set S := (Finset.Ioo (2 ^ (3 * K)) (2 ^ (3 * K + 1))).filter (fun a => B (f a)) with hS
  have h1 : S.card ≤ (2 ^ (3 * K) / 3 ^ K + 1) * (S.image f).card := by
    refine Finset.card_le_mul_card_image S _ fun q _ => ?_
    have := fiber_card (K := K) (M := 3 * K) (fun a => B (f a)) q
    exact this
  have h2 : S.image f ⊆ (Finset.Ico (3 ^ K) (2 * 3 ^ K)).filter (fun n => B n) := by
    intro q hq
    rw [Finset.mem_image] at hq
    obtain ⟨a, ha, rfl⟩ := hq
    rw [hS, Finset.mem_filter, Finset.mem_Ioo] at ha
    have := y_bounds (K := K) ha.1.1 ha.1.2
    rw [Finset.mem_filter, Finset.mem_Ico]
    exact ⟨⟨this.1, this.2⟩, ha.2⟩
  obtain ⟨L₁, hL₁⟩ : ∃ L₁, L₁ = Nat.log 2 (3 ^ K) := ⟨_, rfl⟩
  have hL1a : 2 ^ L₁ ≤ 3 ^ K := hL₁ ▸ Nat.pow_log_le_self 2 (by positivity)
  have hL1b : 3 ^ K < 2 ^ (L₁ + 1) := hL₁ ▸ Nat.lt_pow_succ_log_self (by norm_num) _
  have hL1c : K ≤ L₁ := hL₁ ▸ Nat.le_log_of_pow_le (by norm_num)
    (Nat.pow_le_pow_left (by norm_num) K)
  have h3 : ((Finset.Ico (3 ^ K) (2 * 3 ^ K)).filter (fun n => B n)) ⊆
      ((Finset.Ico (2 ^ L₁) (2 ^ (L₁ + 1))).filter (fun n => B n)) ∪
      ((Finset.Ico (2 ^ (L₁ + 1)) (2 ^ (L₁ + 2))).filter (fun n => B n)) := by
    intro n hn
    rw [Finset.mem_filter, Finset.mem_Ico] at hn
    rw [Finset.mem_union, Finset.mem_filter, Finset.mem_filter, Finset.mem_Ico, Finset.mem_Ico]
    by_cases hlt : n < 2 ^ (L₁ + 1)
    · exact Or.inl ⟨⟨by omega, hlt⟩, hn.2⟩
    · refine Or.inr ⟨⟨by omega, ?_⟩, hn.2⟩
      rw [pow_succ 2 (L₁ + 1)]
      omega
  have h4 : ((S.image f).card : ℝ) ≤ η * 2 ^ L₁ + η * 2 ^ (L₁ + 1) := by
    have h5 := Finset.card_le_card (h2.trans h3)
    have h6 := Finset.card_union_le ((Finset.Ico (2 ^ L₁) (2 ^ (L₁ + 1))).filter (fun n => B n))
      ((Finset.Ico (2 ^ (L₁ + 1)) (2 ^ (L₁ + 2))).filter (fun n => B n))
    have h7 := hdy L₁ hL1c
    have h8 := hdy (L₁ + 1) (by omega)
    have h9 : (((S.image f).card : ℕ) : ℝ) ≤ ((((Finset.Ico (2 ^ L₁) (2 ^ (L₁ + 1))).filter
        (fun n => B n)).card + ((Finset.Ico (2 ^ (L₁ + 1)) (2 ^ (L₁ + 2))).filter
        (fun n => B n)).card : ℕ) : ℝ) := by exact_mod_cast h5.trans h6
    push_cast at h9
    linarith
  have h10 : (2 : ℝ) ^ (L₁ + 1) = 2 * 2 ^ L₁ := by ring
  have hL1R : (2 : ℝ) ^ L₁ ≤ 3 ^ K := by exact_mod_cast hL1a
  have hc : ((2 ^ (3 * K) / 3 ^ K + 1 : ℕ) : ℝ) * 3 ^ K ≤ 2 * 2 ^ (3 * K) := by
    have : (2 ^ (3 * K) / 3 ^ K + 1) * 3 ^ K ≤ 2 * 2 ^ (3 * K) := by
      have := Nat.div_mul_le_self (2 ^ (3 * K)) (3 ^ K)
      nlinarith
    exact_mod_cast this
  have hSR : (S.card : ℝ) ≤ ((2 ^ (3 * K) / 3 ^ K + 1 : ℕ) : ℝ) * (S.image f).card := by
    exact_mod_cast h1
  have hcnn : (0 : ℝ) ≤ ((2 ^ (3 * K) / 3 ^ K + 1 : ℕ) : ℝ) := Nat.cast_nonneg _
  calc (S.card : ℝ) ≤ ((2 ^ (3 * K) / 3 ^ K + 1 : ℕ) : ℝ) * (S.image f).card := hSR
    _ ≤ ((2 ^ (3 * K) / 3 ^ K + 1 : ℕ) : ℝ) * (3 * η * 3 ^ K) := by
        gcongr
        rw [h10] at h4
        nlinarith
    _ = 3 * η * (((2 ^ (3 * K) / 3 ^ K + 1 : ℕ) : ℝ) * 3 ^ K) := by ring
    _ ≤ 3 * η * (2 * 2 ^ (3 * K)) := by gcongr
    _ = 6 * η * 2 ^ (3 * K) := by ring


theorem y_mod_injOn {K M a a' : ℕ} (ha1 : 2 ^ M < a) (ha2 : a < 2 ^ (M + 1))
    (hb1 : 2 ^ M < a') (hb2 : a' < 2 ^ (M + 1))
    (h : (3 ^ K * a - 1) % 2 ^ M = (3 ^ K * a' - 1) % 2 ^ M) : a = a' := by
  have hT : 1 ≤ 3 ^ K := Nat.one_le_pow _ _ (by norm_num)
  have h1 : 3 ^ K * 1 ≤ 3 ^ K * a := Nat.mul_le_mul_left _ (by omega)
  have h2 : 3 ^ K * 1 ≤ 3 ^ K * a' := Nat.mul_le_mul_left _ (by omega)
  have hm : (3 ^ K * a - 1) ≡ (3 ^ K * a' - 1) [MOD 2 ^ M] := h
  have hm2 := Nat.ModEq.add_right 1 hm
  rw [Nat.sub_add_cancel (by omega), Nat.sub_add_cancel (by omega)] at hm2
  have hcop : Nat.gcd (2 ^ M) (3 ^ K) = 1 :=
    Nat.Coprime.pow M K (by norm_num : Nat.Coprime 2 3)
  have hm3 : a ≡ a' [MOD 2 ^ M] := Nat.ModEq.cancel_left_of_coprime hcop hm2
  rw [pow_succ] at ha2 hb2
  rcases le_total a a' with hle | hle
  · have hd := (Nat.modEq_iff_dvd' hle).mp hm3
    have h0 : a' - a = 0 := Nat.eq_zero_of_dvd_of_lt hd (by omega)
    omega
  · have hd := (Nat.modEq_iff_dvd' hle).mp hm3.symm
    have h0 : a - a' = 0 := Nat.eq_zero_of_dvd_of_lt hd (by omega)
    omega

open Classical in
theorem stretch_exists {r : ℕ} {U : Fin r → List Bool → ℝ} {lam : Fin r → ℝ}
    (hbad : ∀ ε η : ℝ, 0 < ε → 0 < η → ∃ N₀ : ℕ, ∀ N : ℕ, N₀ ≤ N →
      ((Finset.univ.filter (fun f : Fin N → Bool => BadWord U lam ε (List.ofFn f))).card : ℝ) ≤
        η * 2 ^ N)
    {ε : ℝ} (hε : 0 < ε) :
    ∃ K₀ : ℕ, ∀ K : ℕ, K₀ ≤ K → ∃ a : ℕ, 2 ^ (3 * K) < a ∧ a < 2 ^ (3 * K + 1) ∧
      ¬ BadWord U lam ε (binTail (a - 1)) ∧
      ¬ BadWord U lam ε (binTail ((3 ^ K * a - 1) / 2 ^ (3 * K))) ∧
      ¬ BadWord U lam ε (binTail (2 ^ (3 * K) + (3 ^ K * a - 1) % 2 ^ (3 * K))) := by
  obtain ⟨N₀, hN₀⟩ := hbad ε (1 / 16) hε (by norm_num)
  refine ⟨N₀ + 2, fun K hK => ?_⟩
  have hdy : ∀ L : ℕ, N₀ ≤ L →
      (((Finset.Ico (2 ^ L) (2 ^ (L + 1))).filter
        (fun n => BadWord U lam ε (binTail n))).card : ℝ) ≤ 1 / 16 * 2 ^ L := fun L hL =>
    le_trans (by exact_mod_cast count_bad L (BadWord U lam ε)) (hN₀ L hL)
  have hM6 : 6 ≤ 3 * K := by omega
  have h2M : (4 : ℝ) ≤ 2 ^ (3 * K) := by
    calc (4 : ℝ) = 2 ^ 2 := by norm_num
      _ ≤ 2 ^ (3 * K) := pow_le_pow_right₀ (by norm_num) (by omega)
  by_contra hno
  set A := Finset.Ioo (2 ^ (3 * K)) (2 ^ (3 * K + 1)) with hA
  set F1 := A.filter (fun a => BadWord U lam ε (binTail (a - 1))) with hF1
  set F2 := A.filter (fun a => BadWord U lam ε
    (binTail (2 ^ (3 * K) + (3 ^ K * a - 1) % 2 ^ (3 * K)))) with hF2
  set F3 := A.filter (fun a => BadWord U lam ε (binTail ((3 ^ K * a - 1) / 2 ^ (3 * K)))) with hF3
  have hcover : A ⊆ F1 ∪ F2 ∪ F3 := by
    intro a ha
    have ha0 := ha
    rw [Finset.mem_union, Finset.mem_union, hF1, hF2, hF3, Finset.mem_filter, Finset.mem_filter,
      Finset.mem_filter]
    by_contra hc
    push Not at hc
    rw [hA, Finset.mem_Ioo] at ha
    exact hno ⟨a, ha.1, ha.2, fun h => hc.1.1 ha0 h, fun h => hc.2 ha0 h, fun h => hc.1.2 ha0 h⟩
  have hAcard : A.card = 2 ^ (3 * K) - 1 := by
    rw [hA, Nat.card_Ioo, pow_succ]; omega
  have hb1 : (F1.card : ℝ) ≤ 1 / 16 * 2 ^ (3 * K) := by
    refine le_trans ?_ (hdy (3 * K) (by omega))
    have : F1.card ≤ ((Finset.Ico (2 ^ (3 * K)) (2 ^ (3 * K + 1))).filter
        (fun n => BadWord U lam ε (binTail n))).card := by
      refine Finset.card_le_card_of_injOn (fun a => a - 1) ?_ ?_
      · intro a ha
        rw [Finset.mem_coe, hF1, Finset.mem_filter, hA, Finset.mem_Ioo] at ha
        rw [Finset.mem_coe, Finset.mem_filter, Finset.mem_Ico]
        dsimp only
        exact ⟨⟨by omega, by omega⟩, ha.2⟩
      · intro a ha a' ha' h
        rw [Finset.mem_coe, hF1, Finset.mem_filter, hA, Finset.mem_Ioo] at ha ha'
        simp only at h
        omega
    exact_mod_cast this
  have hb2 : (F2.card : ℝ) ≤ 1 / 16 * 2 ^ (3 * K) := by
    refine le_trans ?_ (hdy (3 * K) (by omega))
    have : F2.card ≤ ((Finset.Ico (2 ^ (3 * K)) (2 ^ (3 * K + 1))).filter
        (fun n => BadWord U lam ε (binTail n))).card := by
      refine Finset.card_le_card_of_injOn
        (fun a => 2 ^ (3 * K) + (3 ^ K * a - 1) % 2 ^ (3 * K)) ?_ ?_
      · intro a ha
        rw [Finset.mem_coe, hF2, Finset.mem_filter] at ha
        rw [Finset.mem_coe, Finset.mem_filter, Finset.mem_Ico]
        dsimp only
        have hP : 0 < 2 ^ (3 * K) := by positivity
        have := Nat.mod_lt (3 ^ K * a - 1) hP
        refine ⟨⟨by omega, ?_⟩, ha.2⟩
        rw [pow_succ]; omega
      · intro a ha a' ha' h
        rw [Finset.mem_coe, hF2, Finset.mem_filter, hA, Finset.mem_Ioo] at ha ha'
        simp only at h
        exact y_mod_injOn (K := K) ha.1.1 ha.1.2 ha'.1.1 ha'.1.2 (by omega)
    exact_mod_cast this
  have hb3 : (F3.card : ℝ) ≤ 6 * (1 / 16) * 2 ^ (3 * K) :=
    bad_high_count (K := K) (fun n => BadWord U lam ε (binTail n)) (by norm_num)
      (fun L hL => hdy L (by omega))
  have hcard := Finset.card_le_card hcover
  have hc2 := Finset.card_union_le (F1 ∪ F2) F3
  have hc3 := Finset.card_union_le F1 F2
  have hcR : (A.card : ℝ) ≤ F1.card + F2.card + F3.card := by
    exact_mod_cast hcard.trans (hc2.trans (Nat.add_le_add_right hc3 _))
  rw [hAcard] at hcR
  have hpos : 1 ≤ 2 ^ (3 * K) := Nat.one_le_two_pow
  push_cast [Nat.cast_sub hpos] at hcR
  linarith

theorem odd_stretch {a : ℕ} (ha : 1 ≤ a) (K : ℕ) :
    ∀ i, i ≤ K → Collatz.collatzT^[i] (2 ^ K * a - 1) = 3 ^ i * 2 ^ (K - i) * a - 1 := by
  intro i
  induction i with
  | zero => intro _; simp
  | succ i ih =>
    intro hi
    rw [Function.iterate_succ_apply', ih (by omega)]
    have ha0 : 0 < a := ha
    obtain ⟨d, hd⟩ : ∃ d, K - i = d + 1 := ⟨K - i - 1, by omega⟩
    obtain ⟨z, hz⟩ : ∃ z, z = 3 ^ i * 2 ^ d * a := ⟨_, rfl⟩
    have hz1 : 1 ≤ z := by
      have : 0 < z := by rw [hz]; positivity
      omega
    have e1 : 3 ^ i * 2 ^ (K - i) * a = 2 * z := by
      rw [hz, hd, pow_succ]; ring
    have e2 : 3 ^ (i + 1) * 2 ^ (K - (i + 1)) * a = 3 * z := by
      rw [hz, show K - (i + 1) = d by omega, pow_succ]; ring
    rw [e1, e2, Collatz.collatzT_of_odd (by omega)]
    omega

theorem wordValue_replicate_true (K : ℕ) : wordValue (List.replicate K true) + 1 = 2 ^ K := by
  induction K with
  | zero => simp [wordValue]
  | succ K ih =>
    rw [List.replicate_succ', wordValue_snoc, pow_succ]
    simp
    omega

theorem binTail_stretch {a K : ℕ} (ha : 2 ≤ a) :
    binTail (2 ^ K * a - 1) = binTail (a - 1) ++ List.replicate K true := by
  have h1 : 1 ≤ a - 1 := by omega
  have hones := wordValue_replicate_true K
  have hval : wordValue (true :: (binTail (a - 1) ++ List.replicate K true)) = 2 ^ K * a - 1 := by
    rw [← List.cons_append, wordValue_append, wordValue_binTail h1, List.length_replicate]
    have : (a - 1) * 2 ^ K + wordValue (List.replicate K true) + 1 = 2 ^ K * a := by
      have : (a - 1) * 2 ^ K + 2 ^ K = 2 ^ K * a := by
        rw [← Nat.succ_mul]; rw [Nat.succ_eq_add_one, Nat.sub_add_cancel (by omega), mul_comm]
      omega
    omega
  rw [← hval, binTail_wordValue]


set_option maxHeartbeats 800000 in
theorem stretch_ineq {r : ℕ} {U : Fin r → List Bool → ℝ} {Phi : L5340.LatticeExpr r}
    {D : ℝ} (hD : 0 ≤ D) (hU : ∀ i, Defect (U i) D) {lam : Fin r → ℝ}
    (hconc : ∀ i, ∀ ε : ℝ, 0 < ε → ∃ N₀ : ℕ, ∀ N : ℕ, N₀ ≤ N →
      L5340.avg N (fun w => if ε * N < |Ut (U i) w - lam i * N| then (1 : ℝ) else 0) ≤ ε)
    {rho : Fin r → ℝ}
    (hrho : ∀ i, Tendsto (fun a : ℕ => Ut (U i) (List.replicate a true) / a) atTop (𝓝 (rho i)))
    (hweak : Weak (latticeValue U Phi)) (hΛ : 0 < Phi.evalHom lam) :
    9 / 8 * Phi.evalHom lam ≤ Phi.evalHom (fun i => 3 / 4 * lam i + 1 / 4 * rho i) := by
  refine le_of_forall_pos_le_add fun ε' hε' => ?_
  obtain ⟨ε, hε0, hεdef⟩ : ∃ ε : ℝ, 0 < ε ∧ ε' = 4 * ε := ⟨ε' / 4, by positivity, by ring⟩
  obtain ⟨K₀, hK₀⟩ := stretch_exists (U := U) (lam := lam)
    (fun ε η hε hη => bad_avg_le hconc hε hη) hε0
  have hones : ∀ i, ∃ a₀ : ℕ, ∀ a : ℕ, a₀ ≤ a →
      |Ut (U i) (List.replicate a true) - rho i * a| ≤ ε * a := by
    intro i
    obtain ⟨N, hN⟩ := Metric.tendsto_atTop.mp (hrho i) ε hε0
    refine ⟨N + 1, fun a ha => ?_⟩
    have ha1 : (0 : ℝ) < a := by exact_mod_cast (by omega : 0 < a)
    have h := hN a (by omega)
    rw [Real.dist_eq] at h
    have e : Ut (U i) (List.replicate a true) - rho i * a =
        (Ut (U i) (List.replicate a true) / a - rho i) * a := by field_simp
    rw [e, abs_mul, abs_of_pos ha1]
    exact mul_le_mul_of_nonneg_right h.le ha1.le
  choose a₀ ha₀ using hones
  obtain ⟨Kc, hKc0, hKev⟩ := L5340.eval_close Phi
  obtain ⟨c, hc⟩ : ∃ c : Fin r → ℝ, c = fun i => D + |U i []| := ⟨_, rfl⟩
  have hc0 : ∀ i, 0 ≤ c i := fun i => by rw [hc]; positivity
  obtain ⟨Csum, hCsum⟩ : ∃ Csum : ℝ, Csum = ∑ i, c i + 2 * Kc + 1 := ⟨_, rfl⟩
  have hcS : ∀ i, c i ≤ Csum := fun i => by
    have h1 : c i ≤ ∑ i, c i :=
      Finset.single_le_sum (f := c) (fun i _ => hc0 i) (Finset.mem_univ i)
    linarith
  have hKcS : 2 * Kc ≤ Csum := by
    have : 0 ≤ ∑ i, c i := Finset.sum_nonneg fun i _ => hc0 i
    linarith
  have hCsum0 : 0 ≤ Csum := by linarith
  -- a large even depth `K = 2 K'`
  obtain ⟨K', hK'a, hK'b, hK'c⟩ : ∃ K' : ℕ, K₀ ≤ 2 * K' ∧ (∀ i, a₀ i ≤ 2 * K') ∧
      Csum / ε ≤ 2 * K' ∧ 1 ≤ K' := by
    obtain ⟨n, hn⟩ := exists_nat_ge (Csum / ε)
    refine ⟨K₀ + Finset.univ.sup a₀ + n + 1, by omega, fun i => ?_, ?_, by omega⟩
    · have := Finset.le_sup (f := a₀) (Finset.mem_univ i); omega
    · have : (n : ℝ) ≤ ((K₀ + Finset.univ.sup a₀ + n + 1 : ℕ) : ℝ) := by exact_mod_cast (by omega)
      push_cast at this ⊢
      linarith
  obtain ⟨K, hKdef⟩ : ∃ K : ℕ, K = 2 * K' := ⟨_, rfl⟩
  have hKa : K₀ ≤ K := by omega
  have hKb : ∀ i, a₀ i ≤ K := fun i => by have := hK'b i; omega
  have hKR' : (K : ℝ) = 2 * K' := by rw [hKdef]; push_cast; ring
  have hKc : Csum / ε ≤ K := by linarith
  have hK2 : 2 ≤ K := by omega
  obtain ⟨a, ha1, ha2, hx, hq, hlow⟩ := hK₀ K hKa
  have hKR : (2 : ℝ) ≤ K := by exact_mod_cast hK2
  have hεK : Csum ≤ ε * K := by
    rw [div_le_iff₀ hε0] at hKc
    linarith
  have h1M : 1 ≤ 2 ^ (3 * K) := Nat.one_le_two_pow
  have ha2' : 2 ≤ a := by omega
  obtain ⟨q, hqdef⟩ : ∃ q, q = (3 ^ K * a - 1) / 2 ^ (3 * K) := ⟨_, rfl⟩
  obtain ⟨rr, hrrdef⟩ : ∃ rr, rr = (3 ^ K * a - 1) % 2 ^ (3 * K) := ⟨_, rfl⟩
  have hyqr : 3 ^ K * a - 1 = q * 2 ^ (3 * K) + rr := by
    rw [hqdef, hrrdef]; exact (Nat.div_add_mod' _ _).symm
  have hrr : rr < 2 ^ (3 * K) := hrrdef ▸ Nat.mod_lt _ (by positivity)
  obtain ⟨hqa, hqb⟩ := y_bounds ha1 ha2
  rw [← hqdef] at hqa hqb
  have hT1 : 1 ≤ 3 ^ K := Nat.one_le_pow _ _ (by norm_num)
  have hq1 : 1 ≤ q := by omega
  rw [← hqdef] at hq
  rw [← hrrdef] at hlow
  have hdecomp : binTail (3 ^ K * a - 1) = binTail q ++ binTail (2 ^ (3 * K) + rr) := by
    rw [hyqr]; exact binTail_decomp hq1 hrr
  have hlowlen : (binTail (2 ^ (3 * K) + rr)).length = 3 * K :=
    binTail_length_eq (by omega) (by rw [pow_succ]; omega)
  have hxlen : (binTail (a - 1)).length = 3 * K :=
    binTail_length_eq (by omega) (by rw [pow_succ] at ha2 ⊢; omega)
  -- the length of `b(q)`
  obtain ⟨L, hL⟩ : ∃ L, L = (binTail q).length := ⟨_, rfl⟩
  obtain ⟨hLa, hLb⟩ := pow_binTail_le hq1
  rw [← hL] at hLa hLb
  have h3a : 2 ^ (3 * K') ≤ 3 ^ K := by
    rw [hKdef, pow_mul 3 2 K', pow_mul 2 3 K']
    exact Nat.pow_le_pow_left (by norm_num) K'
  have h3b : 3 ^ K ≤ 2 ^ (2 * K) := by
    rw [pow_mul 2 2 K]
    exact Nat.pow_le_pow_left (by norm_num) K
  have hL1 : 3 * K' ≤ L := by
    by_contra hlt
    push Not at hlt
    have : 2 ^ (L + 1) ≤ 2 ^ (3 * K') := Nat.pow_le_pow_right (by norm_num) (by omega)
    omega
  have hL2 : L ≤ 2 * K := by
    by_contra hlt
    push Not at hlt
    have : 2 ^ (2 * K + 1) ≤ 2 ^ L := Nat.pow_le_pow_right (by norm_num) (by omega)
    rw [pow_succ] at this
    omega
  -- the weak comparison along the odd stretch
  have hit := odd_stretch (a := a) (by omega) K K le_rfl
  rw [Nat.sub_self, pow_zero, mul_one] at hit
  have h9 : 9 ≤ 3 ^ K := by
    calc 9 = 3 ^ 2 := by norm_num
      _ ≤ 3 ^ K := Nat.pow_le_pow_right (by norm_num) hK2
  have h18 : 9 * 2 ≤ 3 ^ K * a := Nat.mul_le_mul h9 ha2'
  have hW : latticeValue U Phi (3 ^ K * a - 1) ≤ latticeValue U Phi (2 ^ K * a - 1) := by
    have := weak_iterate hweak K (2 ^ K * a - 1) (by rw [hit]; omega)
    rwa [hit] at this
  -- the fair estimates of the three pieces
  have hxg : ∀ i, |Ut (U i) (binTail (a - 1)) - lam i * (3 * K)| ≤ ε * (3 * K) := by
    intro i
    have := not_lt.mp (not_exists.mp hx i)
    rw [hxlen] at this
    push_cast at this
    exact this
  have hqg : ∀ i, |Ut (U i) (binTail q) - lam i * L| ≤ ε * L := by
    intro i
    have := not_lt.mp (not_exists.mp hq i)
    rwa [← hL] at this
  have hlg : ∀ i, |Ut (U i) (binTail (2 ^ (3 * K) + rr)) - lam i * (3 * K)| ≤ ε * (3 * K) := by
    intro i
    have := not_lt.mp (not_exists.mp hlow i)
    rw [hlowlen] at this
    push_cast at this
    exact this
  have hKR : (2 : ℝ) ≤ K := by exact_mod_cast hK2
  have hLR : (3 : ℝ) * K' ≤ L := by exact_mod_cast hL1
  have hLR2 : (L : ℝ) ≤ 2 * K := by exact_mod_cast hL2
  have hxu : ∀ i, U i (binTail (2 ^ K * a - 1)) ≤
      (4 * K) * (3 / 4 * lam i + 1 / 4 * rho i) + (4 * ε * K + c i) := by
    intro i
    rw [binTail_stretch ha2']
    obtain ⟨a1, a2⟩ := abs_le.mp (Ut_append (hU i) (binTail (a - 1)) (List.replicate K true))
    obtain ⟨b1, b2⟩ := abs_le.mp (hxg i)
    obtain ⟨c1, c2⟩ := abs_le.mp (ha₀ i K (hKb i))
    have h6 := le_abs_self (U i [])
    have h7 : Ut (U i) (binTail (a - 1) ++ List.replicate K true) =
        U i (binTail (a - 1) ++ List.replicate K true) - U i [] := rfl
    rw [hc]
    simp only
    linarith
  have hyl : ∀ i, ((L : ℝ) + 3 * K) * lam i + (-(ε * ((L : ℝ) + 3 * K) + c i)) ≤
      U i (binTail (3 ^ K * a - 1)) := by
    intro i
    rw [hdecomp]
    obtain ⟨a1, a2⟩ := abs_le.mp (Ut_append (hU i) (binTail q) (binTail (2 ^ (3 * K) + rr)))
    obtain ⟨b1, b2⟩ := abs_le.mp (hqg i)
    obtain ⟨c1, c2⟩ := abs_le.mp (hlg i)
    have h6 := neg_abs_le (U i [])
    have h7 : Ut (U i) (binTail q ++ binTail (2 ^ (3 * K) + rr)) =
        U i (binTail q ++ binTail (2 ^ (3 * K) + rr)) - U i [] := rfl
    rw [hc]
    simp only
    linarith
  -- the comparison of the lattice values
  have hchain : Phi.eval (fun i => ((L : ℝ) + 3 * K) * lam i + (-(ε * ((L : ℝ) + 3 * K) + c i))) ≤
      Phi.eval (fun i => (4 * K) * (3 / 4 * lam i + 1 / 4 * rho i) + (4 * ε * K + c i)) := by
    calc _ ≤ Phi.eval (fun i => U i (binTail (3 ^ K * a - 1))) := eval_mono Phi hyl
      _ = latticeValue U Phi (3 ^ K * a - 1) := rfl
      _ ≤ latticeValue U Phi (2 ^ K * a - 1) := hW
      _ = Phi.eval (fun i => U i (binTail (2 ^ K * a - 1))) := rfl
      _ ≤ _ := eval_mono Phi hxu
  have hℓpos : 0 < (L : ℝ) + 3 * K := by linarith
  have hℓK : (K : ℝ) ≤ (L : ℝ) + 3 * K := by linarith
  have h4K : (0 : ℝ) < 4 * K := by linarith
  have hlowhom := evalHom_affine Phi lam (fun i => -(ε * ((L : ℝ) + 3 * K) + c i))
    (δ := 2 * ε) hℓpos (fun i => by
      have h0 := hc0 i
      have hh := hcS i
      rw [abs_neg, abs_of_nonneg (by positivity)]
      nlinarith)
  have huphom := evalHom_affine Phi (fun i => 3 / 4 * lam i + 1 / 4 * rho i)
    (fun i => 4 * ε * K + c i) (δ := 5 / 4 * ε) h4K (fun i => by
      have h0 := hc0 i
      have hh := hcS i
      rw [abs_of_nonneg (by positivity)]
      nlinarith)
  have hK1 := hKev (fun i => ((L : ℝ) + 3 * K) * lam i + (-(ε * ((L : ℝ) + 3 * K) + c i)))
  have hK2' := hKev (fun i => (4 * K) * (3 / 4 * lam i + 1 / 4 * rho i) + (4 * ε * K + c i))
  rw [abs_le] at hK1 hK2' hlowhom huphom
  have hΛK : (9 / 2 * K : ℝ) * Phi.evalHom lam ≤ ((L : ℝ) + 3 * K) * Phi.evalHom lam := by
    apply mul_le_mul_of_nonneg_right _ hΛ.le
    linarith
  have key : (4 * K : ℝ) * (9 / 8 * Phi.evalHom lam) ≤
      (4 * K) * (Phi.evalHom (fun i => 3 / 4 * lam i + 1 / 4 * rho i) + ε') := by
    rw [hεdef]
    nlinarith [hlowhom.1, hlowhom.2, huphom.1, huphom.2, hK1.1, hK1.2, hK2'.1, hK2'.2]
  exact le_of_mul_le_mul_left key h4K

theorem topical_comp {d : ℕ} {F G : (Fin d → ℝ) → (Fin d → ℝ)} (hF : IsTopical F)
    (hG : IsTopical G) : IsTopical (fun x => F (G x)) := by
  refine ⟨hF.1.comp hG.1, fun x c => ?_⟩
  show F (G fun i => x i + c) = fun i => F (G x) i + c
  rw [hG.2, hF.2]

theorem topical_foldl {d : ℕ} {A : Bool → (Fin d → ℝ) → (Fin d → ℝ)} (hA : ∀ c, IsTopical (A c))
    (w : List Bool) : IsTopical (fun x => w.foldl (fun x c => A c x) x) := by
  induction w with
  | nil => exact ⟨monotone_id, fun _ _ => rfl⟩
  | cons c w ih =>
    have := topical_comp ih (hA c)
    simpa [List.foldl_cons] using this

theorem topical_nonexpansive {d : ℕ} {F : (Fin d → ℝ) → (Fin d → ℝ)} (hF : IsTopical F)
    {x y : Fin d → ℝ} {s : ℝ} (h : ∀ i, |x i - y i| ≤ s) (i : Fin d) :
    |F x i - F y i| ≤ s := by
  have h1 : y ≤ fun i => x i + s := fun i => by have := (abs_le.mp (h i)).1; simp only; linarith
  have h2 : x ≤ fun i => y i + s := fun i => by have := (abs_le.mp (h i)).2; simp only; linarith
  have h3 := hF.1 h1 i
  have h4 := hF.1 h2 i
  rw [hF.2] at h3 h4
  simp only at h3 h4
  rw [abs_le]
  constructor <;> linarith

theorem readout_nonexpansive {d : ℕ} {φ : (Fin d → ℝ) → ℝ} (hφ : IsTopicalReadout φ)
    {x y : Fin d → ℝ} {s : ℝ} (h : ∀ i, |x i - y i| ≤ s) : |φ x - φ y| ≤ s := by
  have h1 : y ≤ fun i => x i + s := fun i => by have := (abs_le.mp (h i)).1; simp only; linarith
  have h2 : x ≤ fun i => y i + s := fun i => by have := (abs_le.mp (h i)).2; simp only; linarith
  have h3 := hφ.1 h1
  have h4 := hφ.1 h2
  rw [hφ.2] at h3 h4
  rw [abs_le]
  constructor <;> linarith

theorem topical_bid {U : List Bool → ℝ} (h : IsTopicalValue U) : BoundedIncrementDependence U := by
  obtain ⟨d, A, x₀, φ, R, hA, hφ, hR, hU⟩ := h
  rcases Nat.eq_zero_or_pos d with hd | hd
  · subst hd
    refine ⟨0, fun u v w => ?_⟩
    have e : ∀ z : List Bool, U z = U [] := fun z => by
      rw [hU z, hU []]; congr 1; exact Subsingleton.elim _ _
    rw [e (u ++ w), e u, e (v ++ w), e v]
    simp
  · set i₀ : Fin d := ⟨0, hd⟩ with hi₀
    have hR0 : 0 ≤ R := by have := hR [] i₀ i₀; simpa using this
    refine ⟨4 * R, fun u v w => ?_⟩
    -- the normalised states
    have hstep : ∀ z : List Bool, U (z ++ w) - U z =
        φ (fun i => (w.foldl (fun x c => A c x) (fun i => digitState A x₀ z i - digitState A x₀ z i₀)) i) -
        φ (fun i => digitState A x₀ z i - digitState A x₀ z i₀) := by
      intro z
      have hF := topical_foldl hA w
      obtain ⟨x, hx⟩ : ∃ x, x = digitState A x₀ z := ⟨_, rfl⟩
      obtain ⟨c, hc⟩ : ∃ c, c = x i₀ := ⟨_, rfl⟩
      have hfold : digitState A x₀ (z ++ w) = w.foldl (fun x c => A c x) x := by
        rw [hx]; simp [digitState, List.foldl_append]
      have e1 : (fun i => x i) = fun i => (x i - c) + c := by funext i; ring
      have e2 : w.foldl (fun x c => A c x) x =
          fun i => w.foldl (fun x c => A c x) (fun i => x i - c) i + c := by
        have := hF.2 (fun i => x i - c) c
        simp only at this
        rw [← this]
        congr 1
      rw [hU (z ++ w), hU z, hfold, ← hx]
      rw [e2]
      have e3 := hφ.2 (fun i => w.foldl (fun x c => A c x) (fun i => x i - c) i) c
      have e4 := hφ.2 (fun i => x i - c) c
      have e5 : (fun i => x i - c + c) = x := by funext i; ring
      rw [e5] at e4
      rw [e3, ← hc, e4]
      ring
    have hhat : ∀ z : List Bool, ∀ i, |(digitState A x₀ z i - digitState A x₀ z i₀)| ≤ R := by
      intro z i
      rw [abs_le]
      have h1 := hR z i i₀
      have h2 := hR z i₀ i
      constructor <;> linarith
    rw [hstep u, hstep v]
    set xu : Fin d → ℝ := fun i => digitState A x₀ u i - digitState A x₀ u i₀
    set xv : Fin d → ℝ := fun i => digitState A x₀ v i - digitState A x₀ v i₀
    have hxx : ∀ i, |xu i - xv i| ≤ 2 * R := fun i => by
      have := hhat u i; have := hhat v i
      have h3 := abs_sub (xu i) (xv i)
      simp only [xu, xv] at h3 ⊢
      linarith
    have hF := topical_foldl hA w
    have hFx : ∀ i, |w.foldl (fun x c => A c x) xu i - w.foldl (fun x c => A c x) xv i| ≤ 2 * R :=
      topical_nonexpansive hF hxx
    have h5 := readout_nonexpansive hφ hFx
    have h6 := readout_nonexpansive hφ hxx
    obtain ⟨a1, a2⟩ := abs_le.mp h5
    obtain ⟨b1, b2⟩ := abs_le.mp h6
    rw [abs_le]
    constructor <;> linarith

theorem claim : statement := by
  intro r U Phi hU ⟨hproper, hweak⟩
  have hbid : ∀ i, BoundedIncrementDependence (U i) := fun i => (hU i).elim id topical_bid
  choose D hD0 hDef using fun i => bid_defect (hbid i)
  have hDm0 : 0 ≤ ∑ i, D i := Finset.sum_nonneg fun i _ => hD0 i
  have hDefm : ∀ i, Defect (U i) (∑ j, D j) := fun i u v =>
    (hDef i u v).trans (Finset.single_le_sum (f := D) (fun j _ => hD0 j) (Finset.mem_univ i))
  have hprop : L5340.UniformlyProper (fun w => Phi.eval fun i => U i w) := by
    intro B
    obtain ⟨L, hL⟩ := hproper B
    refine ⟨L, fun w hw => ?_⟩
    have h1 : 1 ≤ wordValue (true :: w) := by
      rw [wordValue_cons_true]
      have := Nat.one_le_two_pow (n := w.length)
      omega
    have := hL (wordValue (true :: w)) h1 (by rw [binTail_wordValue]; exact hw)
    simpa [latticeValue, binTail_wordValue] using this
  obtain ⟨lam, hlam, hΛ⟩ := (L5340.claim : L5340.boundedWord ∧ L5340.positiveLatticeRate).2
    r U Phi (fun i => ⟨_, hDefm i⟩) hprop
  choose rho hrho using fun i => ones_rate (hDefm i)
  have hconc : ∀ i, ∀ ε : ℝ, 0 < ε → ∃ N₀ : ℕ, ∀ N : ℕ, N₀ ≤ N →
      L5340.avg N (fun w => if ε * N < |Ut (U i) w - lam i * N| then (1 : ℝ) else 0) ≤ ε :=
    fun i ε hε => uniform_concentration (hDefm i) hDm0 (hlam i) hε
  have h1 := pump_ineq hDm0 hDefm hlam hrho hweak
  have h2 := stretch_ineq hDm0 hDefm hconc hrho hweak hΛ
  linarith

end Collatz.L5341
