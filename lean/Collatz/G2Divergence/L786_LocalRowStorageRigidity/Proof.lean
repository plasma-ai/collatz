/-
Collatz/G2Divergence/L786_LocalRowStorageRigidity/Proof.lean -- proof of claim L786.

Wiki claim: wiki/theory/g2_divergence/L786_local_row_storage_rigidity (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* One-row reduction: on `2 z` with `2^(2r+1) ∣ z` the second row is `z`
  and all carries vanish, so the two-row energy is a fixed bottom
  constant plus a one-row energy `rowEnergy` of the bit windows of
  length `2r + 2` of `z`, with affine bulk weights and a top term of
  height times a top-window weight (`colPattern_bot`, `colPattern_int`,
  `colPattern_top`, `energy_two_mul`).
* Segments: halving `2^(2r+2) x'` down to `x' = 4^t W - 1` and then
  `2t` odd steps reach `3^(2t) W - 1 = 2^(2r+2) Y`, with odd-reciprocal
  sum at most 1 (`iter_even`, `iter_odd`); this is the comparison law
  `ExpandLaw`. The halving segment from `2^(2r+2) x` to `x` has no odd
  terms.
* Hitting residues: `repunit Q k` meets every residue mod `3^M` for
  `Q ≡ 1 mod 3` (`padicValNat_repunit`, `repunit_surj`), so suitable low
  bits make `2^(2r+2) Y + 1` divisible by `9^t` for repetend families
  `fam` of arbitrarily many periods (`three_pow_dvd_fam`); the matching
  `x'` is about `t` bits shorter than `Y` (`expand`).
* Cyclic means: windows of a periodic word or of a family have sums
  close to length times the cyclic mean (`sum_per_bound`, `fam_tail`,
  `perext_upper`), and the maximal cyclic mean is attained
  (`cycsum_max`).
* Quadratic round: the lower bound makes every cycle sum of the slope
  weight nonnegative, and the comparison law on a family realizing the
  maximal mean makes that mean nonpositive, so all cycle sums vanish
  (`cycsum_bh_eq_zero`).
* Potentials: vanishing cycle sums make segment sums depend only on the
  end windows (`segment_sum`, `joinSum_cocycle`); summation by parts
  turns the energy into a constant-weight sum plus height times a
  top-window slope (`rowEnergy_pot`).
* Linear round: the energy is at most `(ν + γ) h + C`, with `ν` the
  maximal cyclic mean and `γ` the maximal top slope; a family with that
  top and that repetend, compared through the law, forces `ν + γ ≤ 0`
  (`rowEnergy_bounded`).
* The claim: the halving segment bounds `E x` above by the bounded
  one-row energy, the lower bound bounds it below, and finitely many
  small `x` remain.
-/
import Collatz.G2Divergence.L786_LocalRowStorageRigidity.Statement
import Mathlib

namespace Collatz.L786

open Finset


/-! ## Windows and cyclic words -/

/-- The window of length `ℓ` of a bit sequence at position `n`. -/
def win (ℓ : ℕ) (f : ℕ → Bool) (n : ℕ) : Fin ℓ → Bool := fun t => f (n + t)

/-- Periodicity of a bit sequence. -/
def Per (u : ℕ → Bool) (P : ℕ) : Prop := ∀ i, u (i + P) = u i

/-- The cyclic sum of `φ` over the windows of a periodic word. -/
noncomputable def cycsum {ℓ : ℕ} (φ : (Fin ℓ → Bool) → ℝ) (u : ℕ → Bool) (P : ℕ) : ℝ :=
  ∑ k ∈ range P, φ (win ℓ u k)

theorem Per.add_mul {u : ℕ → Bool} {P : ℕ} (h : Per u P) (i k : ℕ) :
    u (i + k * P) = u i := by
  induction k with
  | zero => simp
  | succ k ih =>
    have : i + (k + 1) * P = (i + k * P) + P := by ring
    rw [this, h, ih]

theorem Per.mod {u : ℕ → Bool} {P : ℕ} (h : Per u P) (i : ℕ) : u (i % P) = u i := by
  conv_rhs => rw [← Nat.mod_add_div i P]
  rw [mul_comm, h.add_mul]

theorem Per.win_add {ℓ : ℕ} {u : ℕ → Bool} {P : ℕ} (h : Per u P) (k : ℕ) :
    win ℓ u (k + P) = win ℓ u k := by
  funext t
  simp only [win]
  have : k + P + t = (k + t) + P := by ring
  rw [this, h]

/-- Rotation invariance of sums of periodic sequences. -/
theorem sum_rot (g : ℕ → ℝ) (P : ℕ) (hg : ∀ k, g (k + P) = g k) (c : ℕ) :
    ∑ k ∈ range P, g (c + k) = ∑ k ∈ range P, g k := by
  induction c with
  | zero => simp
  | succ c ih =>
    have h1 : ∑ k ∈ range (P + 1), g (c + k) =
        ∑ k ∈ range P, g (c + 1 + k) + g c := by
      rw [Finset.sum_range_succ']
      congr 1
      · apply Finset.sum_congr rfl; intro k _; congr 1; ring
    have h2 : ∑ k ∈ range (P + 1), g (c + k) = ∑ k ∈ range P, g (c + k) + g c := by
      rw [Finset.sum_range_succ, hg]
    linarith

theorem cycsum_rot {ℓ : ℕ} (φ : (Fin ℓ → Bool) → ℝ) {u : ℕ → Bool} {P : ℕ} (h : Per u P)
    (c : ℕ) : ∑ k ∈ range P, φ (win ℓ u (c + k)) = cycsum φ u P := by
  unfold cycsum
  exact sum_rot (fun k => φ (win ℓ u k)) P (fun k => by simp [h.win_add]) c

/-- Local periodicity. -/
theorem local_per {ℓ : ℕ} (u : ℕ → Bool) (a d : ℕ) (hd : 0 < d)
    (h : ∀ s < ℓ, u (a + s) = u (a + d + s)) :
    ∀ x, x < d + ℓ → u (a + x % d) = u (a + x) := by
  intro x
  induction x using Nat.strong_induction_on with
  | _ x ih =>
    intro hx
    by_cases hxd : x < d
    · rw [Nat.mod_eq_of_lt hxd]
    · push Not at hxd
      obtain ⟨y, rfl⟩ : ∃ y, x = d + y := ⟨x - d, by omega⟩
      have hy : y < ℓ := by omega
      have e1 : (d + y) % d = y % d := by simp
      rw [e1, ih y (by omega) (by omega)]
      rw [h y hy]; congr 1; ring

theorem split_cyc {ℓ : ℕ} (φ : (Fin ℓ → Bool) → ℝ) {u : ℕ → Bool} {P : ℕ} (hP : Per u P)
    {i j : ℕ} (hij : i < j) (hjP : j < P) (hw : win ℓ u i = win ℓ u j) :
    cycsum φ u P = cycsum φ (fun x => u (i + x % (j - i))) (j - i) +
      cycsum φ (fun x => u (j + x % (P - (j - i)))) (P - (j - i)) := by
  have hwin : ∀ s < ℓ, u (i + s) = u (j + s) := by
    intro s hs
    have := congrFun hw ⟨s, hs⟩
    simpa [win] using this
  set d := j - i with hd
  have hd0 : 0 < d := by omega
  have hdj : j = i + d := by omega
  -- first piece
  have h1 : ∀ k < d, win ℓ (fun x => u (i + x % d)) k = win ℓ u (i + k) := by
    intro k hk
    funext t
    simp only [win]
    have := local_per u i d hd0 (fun s hs => by rw [hwin s hs, hdj]) (k + t) (by omega)
    rw [this]; congr 1; ring
  -- second piece
  have hd2 : 0 < P - d := by omega
  have h2 : ∀ k < P - d, win ℓ (fun x => u (j + x % (P - d))) k = win ℓ u (j + k) := by
    intro k hk
    funext t
    simp only [win]
    have hloc : ∀ s < ℓ, u (j + s) = u (j + (P - d) + s) := by
      intro s hs
      have e : j + (P - d) + s = (i + s) + P := by omega
      rw [e, hP, hwin s hs]
    have := local_per u j (P - d) hd2 hloc (k + t) (by omega)
    rw [this]; congr 1; ring
  rw [← cycsum_rot φ hP i]
  have hsplit : P = d + (P - d) := by omega
  rw [hsplit, Finset.sum_range_add]
  unfold cycsum
  congr 1
  · apply Finset.sum_congr rfl; intro k hk
    rw [h1 k (Finset.mem_range.mp hk)]
  · rw [← hsplit]
    apply Finset.sum_congr rfl; intro k hk
    rw [h2 k (Finset.mem_range.mp hk)]; congr 2; omega

theorem per_mod (u : ℕ → Bool) (a d : ℕ) : Per (fun x => u (a + x % d)) d := by
  intro i; simp [Nat.add_mod_right]

/-- The maximal cyclic mean exists and is attained. -/
theorem cycsum_max {ℓ : ℕ} (φ : (Fin ℓ → Bool) → ℝ) : ∃ μ : ℝ,
    (∀ P u, 0 < P → Per u P → cycsum φ u P ≤ μ * P) ∧
    ∃ P u, 0 < P ∧ Per u P ∧ cycsum φ u P = μ * P := by
  classical
  set B := Fintype.card (Fin ℓ → Bool) with hB
  have hB0 : 0 < B := Fintype.card_pos
  let U : Fin B × (Fin B → Bool) → ℕ → Bool :=
    fun pg x => pg.2 ⟨x % (pg.1.val + 1),
      lt_of_lt_of_le (Nat.mod_lt _ (Nat.succ_pos _)) (Nat.succ_le_of_lt pg.1.isLt)⟩
  let val : Fin B × (Fin B → Bool) → ℝ :=
    fun pg => cycsum φ (U pg) (pg.1.val + 1) / (pg.1.val + 1)
  have hne : (Finset.univ : Finset (Fin B × (Fin B → Bool))).Nonempty :=
    ⟨(⟨0, hB0⟩, fun _ => false), Finset.mem_univ _⟩
  obtain ⟨pg0, -, hmax⟩ := Finset.exists_max_image Finset.univ val hne
  have hUper : ∀ pg, Per (U pg) (pg.1.val + 1) := by
    intro pg i
    simp only [U]
    congr 2
    simp
  refine ⟨val pg0, ?_, ?_⟩
  · intro P
    induction P using Nat.strong_induction_on with
    | _ P ih =>
      intro u hP hu
      by_cases hPB : P ≤ B
      · -- short word
        let g : Fin B → Bool := fun i => u i
        let pg : Fin B × (Fin B → Bool) := (⟨P - 1, by omega⟩, g)
        have hPeq : pg.1.val + 1 = P := by simp [pg]; omega
        have hUeq : ∀ x, U pg x = u x := by
          intro x
          simp only [U, g]
          have : x % (pg.1.val + 1) = x % P := by rw [hPeq]
          simp only [this]
          exact hu.mod x
        have hcs : cycsum φ (U pg) (pg.1.val + 1) = cycsum φ u P := by
          rw [hPeq]
          unfold cycsum
          apply Finset.sum_congr rfl; intro k _
          congr 1; funext t; simp [win, hUeq]
        have hv := hmax pg (Finset.mem_univ _)
        have hPpos : (0 : ℝ) < P := by exact_mod_cast hP
        have : val pg = cycsum φ u P / P := by
          simp only [val]; rw [hcs]; congr 1; exact_mod_cast hPeq
        rw [this, div_le_iff₀ hPpos] at hv
        exact hv
      · push Not at hPB
        -- pigeonhole
        have hcard : Fintype.card (Fin ℓ → Bool) < Fintype.card (Fin P) := by
          simp only [Fintype.card_fin]; omega
        obtain ⟨x, y, hxy, hxy'⟩ :=
          Fintype.exists_ne_map_eq_of_card_lt (fun k : Fin P => win ℓ u k) hcard
        have hxy2 : x.val ≠ y.val := fun h => hxy (Fin.ext h)
        rcases lt_or_gt_of_ne hxy2 with hlt | hlt
        · have hs := split_cyc φ hu hlt y.isLt hxy'
          have e1 := ih (y.val - x.val) (by omega) (fun z => u (x.val + z % (y.val - x.val)))
            (by omega) (per_mod u x.val _)
          have e2 := ih (P - (y.val - x.val)) (by omega)
            (fun z => u (y.val + z % (P - (y.val - x.val)))) (by omega) (per_mod u y.val _)
          rw [hs]
          have : ((y.val - x.val : ℕ) : ℝ) + ((P - (y.val - x.val) : ℕ) : ℝ) = P := by
            rw [← Nat.cast_add]; congr 1; omega
          rw [← this, mul_add]
          linarith
        · have hs := split_cyc φ hu hlt x.isLt hxy'.symm
          have e1 := ih (x.val - y.val) (by omega) (fun z => u (y.val + z % (x.val - y.val)))
            (by omega) (per_mod u y.val _)
          have e2 := ih (P - (x.val - y.val)) (by omega)
            (fun z => u (x.val + z % (P - (x.val - y.val)))) (by omega) (per_mod u x.val _)
          rw [hs]
          have : ((x.val - y.val : ℕ) : ℝ) + ((P - (x.val - y.val) : ℕ) : ℝ) = P := by
            rw [← Nat.cast_add]; congr 1; omega
          rw [← this, mul_add]
          linarith
  · refine ⟨pg0.1.val + 1, U pg0, Nat.succ_pos _, hUper pg0, ?_⟩
    simp only [val]
    have : ((pg0.1.val : ℝ) + 1) ≠ 0 := by positivity
    push_cast
    rw [div_mul_cancel₀ _ this]


/-! ## Sums -/

theorem sum_per_mul (g : ℕ → ℝ) (P : ℕ) (hg : ∀ k, g (k + P) = g k) (t q : ℕ) :
    ∑ k ∈ range (q * P), g (t + k) = q * ∑ k ∈ range P, g k := by
  induction q with
  | zero => simp
  | succ q ih =>
    rw [show (q + 1) * P = q * P + P by ring, Finset.sum_range_add, ih]
    have : ∑ k ∈ range P, g (t + (q * P + k)) = ∑ k ∈ range P, g k := by
      rw [← sum_rot g P hg (t + q * P)]
      apply Finset.sum_congr rfl; intro k _; congr 1; ring
    rw [this]; push_cast; ring

theorem sum_per_bound (g : ℕ → ℝ) (P : ℕ) (hP : 0 < P) (hg : ∀ k, g (k + P) = g k) (G : ℝ)
    (hG : ∀ k, |g k| ≤ G) (t L : ℕ) :
    |∑ k ∈ range L, g (t + k) - L * ((∑ k ∈ range P, g k) / P)| ≤ 2 * P * G := by
  set q := L / P
  set ρ := L % P
  have hL : L = q * P + ρ := by simp [q, ρ, Nat.div_add_mod']
  have hρ : ρ < P := Nat.mod_lt _ hP
  have hPr : (0 : ℝ) < P := by exact_mod_cast hP
  set cs := ∑ k ∈ range P, g k
  have hsum : ∑ k ∈ range L, g (t + k) = q * cs + ∑ k ∈ range ρ, g (t + (q * P + k)) := by
    rw [hL, Finset.sum_range_add, sum_per_mul g P hg]
  have hcs : |cs| ≤ P * G := by
    calc |cs| ≤ ∑ k ∈ range P, |g k| := Finset.abs_sum_le_sum_abs _ _
      _ ≤ ∑ k ∈ range P, G := Finset.sum_le_sum (fun k _ => hG k)
      _ = P * G := by simp
  have hrem : |∑ k ∈ range ρ, g (t + (q * P + k))| ≤ ρ * G := by
    calc |∑ k ∈ range ρ, g (t + (q * P + k))| ≤ ∑ k ∈ range ρ, |g (t + (q * P + k))| :=
          Finset.abs_sum_le_sum_abs _ _
      _ ≤ ∑ k ∈ range ρ, G := Finset.sum_le_sum (fun k _ => hG _)
      _ = ρ * G := by simp
  have hG0 : 0 ≤ G := le_trans (abs_nonneg _) (hG 0)
  have hρr : (ρ : ℝ) ≤ P := by exact_mod_cast hρ.le
  have hLr : (L : ℝ) = q * P + ρ := by exact_mod_cast hL
  have key : ∑ k ∈ range L, g (t + k) - L * (cs / P) =
      ∑ k ∈ range ρ, g (t + (q * P + k)) - ρ * (cs / P) := by
    rw [hsum, hLr]; field_simp; ring
  rw [key]
  have h2 : |ρ * (cs / P)| ≤ ρ * G := by
    rw [abs_mul, abs_div, abs_of_nonneg (by positivity : (0:ℝ) ≤ ρ),
      abs_of_pos hPr]
    have : |cs| / P ≤ G := by rw [div_le_iff₀ hPr]; linarith
    exact mul_le_mul_of_nonneg_left this (by positivity)
  calc _ ≤ |∑ k ∈ range ρ, g (t + (q * P + k))| + |ρ * (cs / P)| := abs_sub _ _
    _ ≤ ρ * G + ρ * G := add_le_add hrem h2
    _ ≤ 2 * P * G := by nlinarith

theorem sum_mul_eq_tails (g : ℕ → ℝ) (N : ℕ) :
    ∑ n ∈ range (N + 1), (n : ℝ) * g n =
      ∑ t ∈ range N, ∑ k ∈ range (N - t), g (t + 1 + k) := by
  induction N with
  | zero => simp
  | succ N ih =>
    rw [Finset.sum_range_succ, ih, Finset.sum_range_succ]
    have h1 : ∀ t ∈ range N, ∑ k ∈ range (N + 1 - t), g (t + 1 + k) =
        ∑ k ∈ range (N - t), g (t + 1 + k) + g (N + 1) := by
      intro t ht
      have ht' := Finset.mem_range.mp ht
      rw [show N + 1 - t = (N - t) + 1 by omega, Finset.sum_range_succ]
      congr 2; omega
    rw [Finset.sum_congr rfl h1, Finset.sum_add_distrib]
    simp only [Nat.sub_self, show N + 1 - N = 1 by omega, Finset.sum_range_one, add_zero,
      Finset.sum_const, Finset.card_range, nsmul_eq_mul]
    push_cast; ring

theorem sum_range_sub_cast (N : ℕ) : ∑ t ∈ range N, (((N - t : ℕ) : ℕ) : ℝ) = N * (N + 1) / 2 := by
  induction N with
  | zero => simp
  | succ N ih =>
    rw [Finset.sum_range_succ]
    have h1 : ∀ t ∈ range N, (((N + 1 - t : ℕ) : ℕ) : ℝ) = (((N - t : ℕ) : ℕ) : ℝ) + 1 := by
      intro t ht
      have := Finset.mem_range.mp ht
      rw [show N + 1 - t = (N - t) + 1 by omega]; push_cast; ring
    rw [Finset.sum_congr rfl h1, Finset.sum_add_distrib, ih]
    simp; ring

theorem tail_upper (g : ℕ → ℝ) (N : ℕ) (μ C : ℝ)
    (h : ∀ t < N, ∑ k ∈ range (N - t), g (t + 1 + k) ≤ μ * ((N - t : ℕ) : ℝ) + C) :
    ∑ n ∈ range (N + 1), (n : ℝ) * g n ≤ μ * (N * (N + 1) / 2) + C * N := by
  rw [sum_mul_eq_tails]
  calc ∑ t ∈ range N, ∑ k ∈ range (N - t), g (t + 1 + k)
      ≤ ∑ t ∈ range N, (μ * ((N - t : ℕ) : ℝ) + C) :=
        Finset.sum_le_sum (fun t ht => h t (Finset.mem_range.mp ht))
    _ = μ * (N * (N + 1) / 2) + C * N := by
        rw [Finset.sum_add_distrib, ← Finset.mul_sum, sum_range_sub_cast]; simp; ring

theorem tail_lower (g : ℕ → ℝ) (N : ℕ) (μ C : ℝ)
    (h : ∀ t < N, μ * ((N - t : ℕ) : ℝ) - C ≤ ∑ k ∈ range (N - t), g (t + 1 + k)) :
    μ * (N * (N + 1) / 2) - C * N ≤ ∑ n ∈ range (N + 1), (n : ℝ) * g n := by
  have := tail_upper (fun n => - g n) N (-μ) C (fun t ht => by
    have := h t ht
    simp only [Finset.sum_neg_distrib]; linarith)
  simp only [mul_neg, Finset.sum_neg_distrib] at this
  linarith

theorem abs_le_sum_abs {ℓ : ℕ} (φ : (Fin ℓ → Bool) → ℝ) (w : Fin ℓ → Bool) :
    |φ w| ≤ ∑ v, |φ v| :=
  Finset.single_le_sum (f := fun v => |φ v|) (fun v _ => abs_nonneg _) (Finset.mem_univ w)

/-- Periodic extension: windows of any finite stretch are bounded by the max cyclic mean. -/
theorem perext_upper {ℓ : ℕ} (hℓ : 1 ≤ ℓ) (φ : (Fin ℓ → Bool) → ℝ) (μ G : ℝ)
    (hμ : ∀ P u, 0 < P → Per u P → cycsum φ u P ≤ μ * P) (hG : ∀ w, |φ w| ≤ G)
    (f : ℕ → Bool) (a L : ℕ) (hL : ℓ ≤ L) :
    ∑ k ∈ range (L - ℓ + 1), φ (win ℓ f (a + k)) ≤ μ * L + ((ℓ - 1 : ℕ) : ℝ) * G := by
  have hc := hμ L (fun x => f (a + x % L)) (by omega) (per_mod f a L)
  unfold cycsum at hc
  rw [show L = (L - ℓ + 1) + (ℓ - 1) by omega, Finset.sum_range_add] at hc
  rw [show (L - ℓ + 1) + (ℓ - 1) = L by omega] at hc
  have e1 : ∀ k ∈ range (L - ℓ + 1), φ (win ℓ (fun x => f (a + x % L)) k) =
      φ (win ℓ f (a + k)) := by
    intro k hk
    have hk' := Finset.mem_range.mp hk
    congr 1; funext t; simp only [win]
    rw [Nat.mod_eq_of_lt (by omega)]; congr 1; ring
  rw [Finset.sum_congr rfl e1] at hc
  have e2 : -(((ℓ - 1 : ℕ) : ℝ) * G) ≤
      ∑ k ∈ range (ℓ - 1), φ (win ℓ (fun x => f (a + x % L)) (L - ℓ + 1 + k)) := by
    have : ∑ k ∈ range (ℓ - 1), (-G) ≤
        ∑ k ∈ range (ℓ - 1), φ (win ℓ (fun x => f (a + x % L)) (L - ℓ + 1 + k)) :=
      Finset.sum_le_sum (fun k _ => by have := hG (win ℓ (fun x => f (a + x % L)) (L - ℓ + 1 + k)); rw [abs_le] at this; linarith)
    simpa using this
  linarith


/-! ## Binary length and bits -/

theorem lt_two_pow_h {z : ℕ} : z < 2 ^ h z := by
  unfold h; exact Nat.lt_pow_succ_log_self (by norm_num) z

theorem two_pow_h_le {z : ℕ} (hz : 0 < z) : 2 ^ (h z - 1) ≤ z := by
  unfold h; simpa using Nat.pow_log_le_self 2 (by omega : z ≠ 0)

theorem h_eq_of {z L : ℕ} (h1 : 2 ^ L ≤ z) (h2 : z < 2 ^ (L + 1)) : h z = L + 1 := by
  unfold h; rw [Nat.log_eq_of_pow_le_of_lt_pow h1 h2]

theorem h_le_of_lt {z e : ℕ} (hz : 0 < z) (hze : z < 2 ^ e) : h z ≤ e := by
  unfold h
  have := Nat.log_lt_of_lt_pow (by omega : z ≠ 0) hze
  omega

theorem h_pos (z : ℕ) : 1 ≤ h z := by unfold h; omega

theorem testBit_of_h_le {z p : ℕ} (hp : h z ≤ p) : z.testBit p = false :=
  Nat.testBit_lt_two_pow (lt_of_lt_of_le lt_two_pow_h (Nat.pow_le_pow_right (by norm_num) hp))

theorem testBit_top {z : ℕ} (hz : 0 < z) : z.testBit (h z - 1) = true := by
  apply Nat.testBit_of_two_pow_le_and_two_pow_add_one_gt (two_pow_h_le hz)
  have := @lt_two_pow_h z
  have h1 := h_pos z
  rwa [show h z - 1 + 1 = h z by omega]

theorem h_two_pow_mul {y : ℕ} (hy : 0 < y) (k : ℕ) : h (2 ^ k * y) = k + h y := by
  have h1 := two_pow_h_le hy
  have h2 := @lt_two_pow_h y
  have h3 := h_pos y
  rw [h_eq_of (L := k + (h y - 1))]
  · omega
  · rw [pow_add]; exact Nat.mul_le_mul_left _ h1
  · rw [show k + (h y - 1) + 1 = k + h y by omega, pow_add]
    exact Nat.mul_lt_mul_of_pos_left h2 (by positivity)

theorem h_two_pow_mul_add {c K L : ℕ} (hc : 0 < c) (hL : L < 2 ^ K) : h (2 ^ K * c + L) = K + h c := by
  have h1 := two_pow_h_le hc
  have h2 := @lt_two_pow_h c
  have h3 := h_pos c
  rw [h_eq_of (L := K + (h c - 1))]
  · omega
  · rw [pow_add]; exact le_trans (Nat.mul_le_mul_left _ h1) (Nat.le_add_right _ _)
  · rw [show K + (h c - 1) + 1 = K + h c by omega, pow_add]
    have : c + 1 ≤ 2 ^ h c := h2
    calc 2 ^ K * c + L < 2 ^ K * c + 2 ^ K := by omega
      _ = 2 ^ K * (c + 1) := by ring
      _ ≤ 2 ^ K * 2 ^ h c := Nat.mul_le_mul_left _ this

/-! ## Numbers from bits -/

noncomputable def ofBits (g : ℕ → Bool) (n : ℕ) : ℕ := ∑ i ∈ range n, if g i then 2 ^ i else 0

theorem ofBits_succ (g : ℕ → Bool) (n : ℕ) :
    ofBits g (n + 1) = 2 ^ n * (if g n then 1 else 0) + ofBits g n := by
  unfold ofBits; rw [Finset.sum_range_succ]; split_ifs <;> ring

theorem ofBits_lt (g : ℕ → Bool) (n : ℕ) : ofBits g n < 2 ^ n := by
  induction n with
  | zero => simp [ofBits]
  | succ n ih =>
    rw [ofBits_succ, pow_succ]; split_ifs <;> omega

theorem testBit_ofBits (g : ℕ → Bool) (n j : ℕ) :
    (ofBits g n).testBit j = (decide (j < n) && g j) := by
  induction n with
  | zero => simp [ofBits]
  | succ n ih =>
    rw [ofBits_succ, Nat.testBit_two_pow_mul_add _ (ofBits_lt g n)]
    by_cases hj : j < n
    · simp [hj, ih]; omega
    · simp only [hj, if_false]
      have hjn : n ≤ j := by omega
      by_cases hjn' : j = n
      · subst hjn'; split_ifs with hg <;> simp [hg]
      · have h1 : 1 < 2 ^ (j - n) := Nat.one_lt_two_pow (by omega)
        split_ifs with hg
        · rw [Nat.testBit_lt_two_pow h1]; simp; omega
        · simp; omega

/-! ## Families -/

def repunit (q n : ℕ) : ℕ := ∑ i ∈ range n, q ^ i

theorem repunit_succ (q n : ℕ) : repunit q (n + 1) = q * repunit q n + 1 := by
  unfold repunit; rw [Finset.sum_range_succ', Finset.mul_sum]; simp [pow_succ, mul_comm]

/-- The family number: `J` in the low `a` bits, then `n` copies of the `P`-bit word `U`,
then `c` on top. -/
def fam (c a J P U n : ℕ) : ℕ := 2 ^ a * (2 ^ (n * P) * c + U * repunit (2 ^ P) n) + J

theorem repunit_mul_lt {P U : ℕ} (hU : U < 2 ^ P) (n : ℕ) : U * repunit (2 ^ P) n < 2 ^ (n * P) := by
  induction n with
  | zero => simp [repunit]
  | succ n ih =>
    rw [repunit_succ, show (n + 1) * P = P + n * P by ring, pow_add]
    have : U * (2 ^ P * repunit (2 ^ P) n + 1) = 2 ^ P * (U * repunit (2 ^ P) n) + U := by ring
    rw [this]
    have h1 : 2 ^ P * (U * repunit (2 ^ P) n) + U < 2 ^ P * (U * repunit (2 ^ P) n + 1) := by
      rw [mul_add, mul_one]; omega
    calc _ < 2 ^ P * (U * repunit (2 ^ P) n + 1) := h1
      _ ≤ 2 ^ P * 2 ^ (n * P) := Nat.mul_le_mul_left _ ih

theorem testBit_repunit_mul {P U : ℕ} (hP : 0 < P) (hU : U < 2 ^ P) (n q : ℕ) :
    (U * repunit (2 ^ P) n).testBit q = (decide (q < n * P) && U.testBit (q % P)) := by
  induction n generalizing q with
  | zero => simp [repunit]
  | succ n ih =>
    have : U * repunit (2 ^ P) (n + 1) = 2 ^ P * (U * repunit (2 ^ P) n) + U := by rw [repunit_succ]; ring
    rw [this, Nat.testBit_two_pow_mul_add _ hU]
    by_cases hq : q < P
    · have : (n + 1) * P = n * P + P := by ring
      simp [hq, Nat.mod_eq_of_lt hq]; omega
    · simp only [hq, if_false, ih]
      have e : (q - P) % P = q % P := by
        conv_rhs => rw [show q = (q - P) + P by omega]
        simp
      rw [e]
      congr 1
      simp only [decide_eq_decide]
      have : (n + 1) * P = n * P + P := by ring
      constructor <;> intro h <;> omega

theorem testBit_fam {c a J P U n : ℕ} (hJ : J < 2 ^ a) (hP : 0 < P) (hU : U < 2 ^ P) (p : ℕ) :
    (fam c a J P U n).testBit p =
      if p < a then J.testBit p
      else if p - a < n * P then U.testBit ((p - a) % P)
      else c.testBit (p - a - n * P) := by
  unfold fam
  rw [Nat.testBit_two_pow_mul_add _ hJ]
  split_ifs with h1 h2
  · rfl
  · rw [Nat.testBit_two_pow_mul_add _ (repunit_mul_lt hU n), if_pos h2, testBit_repunit_mul hP hU]; simp [h2]
  · rw [Nat.testBit_two_pow_mul_add _ (repunit_mul_lt hU n), if_neg h2]

theorem h_fam {c a J P U n : ℕ} (hc : 0 < c) (hJ : J < 2 ^ a) (hU : U < 2 ^ P) :
    h (fam c a J P U n) = a + n * P + h c := by
  have : fam c a J P U n = 2 ^ (a + n * P) * c + (2 ^ a * (U * repunit (2 ^ P) n) + J) := by
    unfold fam; rw [pow_add]; ring
  rw [this, h_two_pow_mul_add hc]
  have h1 := repunit_mul_lt hU n
  rw [pow_add]
  calc 2 ^ a * (U * repunit (2 ^ P) n) + J < 2 ^ a * (U * repunit (2 ^ P) n) + 2 ^ a := by omega
    _ = 2 ^ a * (U * repunit (2 ^ P) n + 1) := by ring
    _ ≤ 2 ^ a * 2 ^ (n * P) := Nat.mul_le_mul_left _ h1


/-! ## Window sums of family numbers -/

theorem card_bad (L s a B : ℕ) :
    ((range L).filter (fun k => s + k < a ∨ B ≤ s + k)).card ≤ a + (L - (B - s)) := by
  have hsub : (range L).filter (fun k => s + k < a ∨ B ≤ s + k) ⊆
      range a ∪ Finset.Ico (B - s) L := by
    intro k hk
    simp only [Finset.mem_filter, Finset.mem_range] at hk
    simp only [Finset.mem_union, Finset.mem_range, Finset.mem_Ico]
    omega
  calc _ ≤ (range a ∪ Finset.Ico (B - s) L).card := Finset.card_le_card hsub
    _ ≤ (range a).card + (Finset.Ico (B - s) L).card := Finset.card_union_le _ _
    _ = a + (L - (B - s)) := by simp

theorem fam_tail {ℓ : ℕ} (φ : (Fin ℓ → Bool) → ℝ) (G : ℝ) (hG : ∀ w, |φ w| ≤ G)
    {c a J P U n : ℕ} (hc : 0 < c) (hJ : J < 2 ^ a) (hP : 0 < P) (hU : U < 2 ^ P) (s : ℕ) :
    |∑ k ∈ range (h (fam c a J P U n) - ℓ + 1 - s),
        φ (win ℓ (Nat.testBit (fam c a J P U n)) (s + k)) -
      ((h (fam c a J P U n) - ℓ + 1 - s : ℕ) : ℝ) *
        (cycsum φ (fun i => U.testBit (i % P)) P / P)| ≤
      2 * P * G + 2 * G * (a + h c + ℓ) := by
  set z := fam c a J P U n with hz
  have hhz : h z = a + n * P + h c := h_fam hc hJ hU
  set L := h z - ℓ + 1 - s with hL
  have hG0 : 0 ≤ G := le_trans (abs_nonneg _) (hG (fun _ => false))
  let ut : ℕ → Bool := fun i => U.testBit ((i + (P - 1) * a) % P)
  have hut : Per ut P := by
    intro i; simp only [ut]; congr 1
    rw [show i + P + (P - 1) * a = (i + (P - 1) * a) + P by ring]; simp
  let u : ℕ → Bool := fun i => U.testBit (i % P)
  have hu : Per u P := by intro i; simp [u]
  have hcs : cycsum φ ut P = cycsum φ u P := by
    rw [← cycsum_rot φ hu ((P - 1) * a)]
    unfold cycsum
    apply Finset.sum_congr rfl; intro k _
    congr 1; funext t; simp only [win, ut, u]; congr 2; ring
  let gt : ℕ → ℝ := fun i => φ (win ℓ ut i)
  have hgt : ∀ k, gt (k + P) = gt k := by intro k; simp [gt, hut.win_add]
  have hb1 := sum_per_bound gt P hP hgt G (fun k => hG _) s L
  have hgtP : ∑ k ∈ range P, gt k = cycsum φ u P := by rw [← hcs]; rfl
  rw [hgtP] at hb1
  -- mismatch
  have hgood : ∀ i, a ≤ i → i + ℓ ≤ a + n * P →
      win ℓ (Nat.testBit z) i = win ℓ ut i := by
    intro i h1 h2
    funext t
    have ht := t.isLt
    simp only [win, ut, hz]
    rw [testBit_fam hJ hP hU, if_neg (by omega), if_pos (by omega)]
    congr 1
    rw [show i + ↑t + (P - 1) * a = (i + ↑t - a) + P * a by
      have : P * a = (P - 1) * a + a := by
        rw [← Nat.succ_mul]; congr 1; omega
      omega]
    simp
  set B := a + n * P + 1 - ℓ with hB
  have hmis : |∑ k ∈ range L, φ (win ℓ (Nat.testBit z) (s + k)) - ∑ k ∈ range L, gt (s + k)|
      ≤ 2 * G * (a + h c + ℓ) := by
    rw [← Finset.sum_sub_distrib]
    calc _ ≤ ∑ k ∈ range L, |φ (win ℓ (Nat.testBit z) (s + k)) - gt (s + k)| :=
          Finset.abs_sum_le_sum_abs _ _
      _ ≤ ∑ k ∈ range L, (if s + k < a ∨ B ≤ s + k then 2 * G else 0) := by
          apply Finset.sum_le_sum; intro k hk
          split_ifs with hbad
          · calc _ ≤ |φ (win ℓ (Nat.testBit z) (s + k))| + |gt (s + k)| := abs_sub _ _
              _ ≤ G + G := add_le_add (hG _) (hG _)
              _ = 2 * G := by ring
          · push Not at hbad
            rw [hgood (s + k) hbad.1 (by omega)]; simp [gt]
      _ = 2 * G * ((range L).filter (fun k => s + k < a ∨ B ≤ s + k)).card := by
          rw [Finset.sum_ite, Finset.sum_const_zero, add_zero, Finset.sum_const, nsmul_eq_mul]
          ring
      _ ≤ 2 * G * (a + h c + ℓ) := by
          apply mul_le_mul_of_nonneg_left _ (by linarith)
          have := card_bad L s a B
          have h2 : a + (L - (B - s)) ≤ a + h c + ℓ := by omega
          exact_mod_cast le_trans this h2
  calc _ = |(∑ k ∈ range L, φ (win ℓ (Nat.testBit z) (s + k)) - ∑ k ∈ range L, gt (s + k)) +
          (∑ k ∈ range L, gt (s + k) - L * (cycsum φ u P / P))| := by
          rw [sub_add_sub_cancel]
    _ ≤ _ := abs_add_le _ _
    _ ≤ 2 * G * (a + h c + ℓ) + 2 * P * G := add_le_add hmis hb1
    _ = _ := by ring


/-! ## Number theory: hitting residues modulo powers of three -/

theorem geom_id (Q n : ℕ) (hQ : 1 ≤ Q) : (Q - 1) * repunit Q n + 1 = Q ^ n := by
  induction n with
  | zero => simp [repunit]
  | succ n ih =>
    rw [repunit_succ, pow_succ, ← ih]
    obtain ⟨q1, rfl⟩ : ∃ q1, Q = q1 + 1 := ⟨Q - 1, by omega⟩
    simp only [Nat.add_sub_cancel]; ring

theorem repunit_add (Q i d : ℕ) : repunit Q (i + d) = repunit Q i + Q ^ i * repunit Q d := by
  unfold repunit; rw [Finset.sum_range_add, Finset.mul_sum]; congr 1
  apply Finset.sum_congr rfl; intro k _; ring

theorem repunit_pos (Q d : ℕ) (hd : 0 < d) : 0 < repunit Q d := by
  obtain ⟨d', rfl⟩ : ∃ d', d = d' + 1 := ⟨d - 1, by omega⟩
  rw [repunit_succ]; omega

theorem padicValNat_repunit {Q : ℕ} (hQ : Q % 3 = 1) (hQ2 : 1 < Q) {d : ℕ} (hd : 0 < d) :
    padicValNat 3 (repunit Q d) = padicValNat 3 d := by
  haveI : Fact (Nat.Prime 3) := ⟨Nat.prime_three⟩
  have h1 : Q ^ d - 1 ^ d = (Q - 1) * repunit Q d := by
    have := geom_id Q d (by omega); simp; omega
  have h2 := padicValNat.pow_sub_pow (p := 3) (x := Q) (y := 1) (by decide) hQ2
    (by omega) (by omega) (n := d) (by omega)
  rw [h1, padicValNat.mul (by omega) (repunit_pos Q d hd).ne'] at h2
  simp at h2; omega

theorem dvd_of_dvd_repunit {Q : ℕ} (hQ : Q % 3 = 1) (hQ2 : 1 < Q) {M d : ℕ} (hd : 0 < d)
    (h : 3 ^ M ∣ repunit Q d) : 3 ^ M ∣ d := by
  haveI : Fact (Nat.Prime 3) := ⟨Nat.prime_three⟩
  rw [padicValNat_dvd_iff_le (repunit_pos Q d hd).ne', padicValNat_repunit hQ hQ2 hd] at h
  exact (padicValNat_dvd_iff_le (by omega)).mpr h

theorem dvd_repunit_of_dvd {Q : ℕ} (hQ : Q % 3 = 1) (hQ2 : 1 < Q) {M d : ℕ}
    (h : 3 ^ M ∣ d) : 3 ^ M ∣ repunit Q d := by
  haveI : Fact (Nat.Prime 3) := ⟨Nat.prime_three⟩
  rcases Nat.eq_zero_or_pos d with hd | hd
  · subst hd; simp [repunit]
  · rw [padicValNat_dvd_iff_le (by omega)] at h
    rw [padicValNat_dvd_iff_le (repunit_pos Q d hd).ne', padicValNat_repunit hQ hQ2 hd]; exact h

theorem coprime_three_of_mod {Q : ℕ} (hQ : Q % 3 = 1) (M i : ℕ) : Nat.Coprime (3 ^ M) (Q ^ i) := by
  apply Nat.Coprime.pow
  rw [Nat.Prime.coprime_iff_not_dvd Nat.prime_three]
  omega

theorem repunit_surj {Q : ℕ} (hQ : Q % 3 = 1) (hQ2 : 1 < Q) (M : ℕ) (x : ZMod (3 ^ M)) (kmin : ℕ) :
    ∃ k, kmin ≤ k ∧ ((repunit Q k : ℕ) : ZMod (3 ^ M)) = x := by
  haveI : NeZero (3 ^ M) := ⟨by positivity⟩
  let f : Fin (3 ^ M) → ZMod (3 ^ M) := fun k => ((repunit Q k : ℕ) : ZMod (3 ^ M))
  have hinj : Function.Injective f := by
    intro i j hij
    simp only [f] at hij
    by_contra hne
    have hne' : i.val ≠ j.val := fun h => hne (Fin.ext h)
    -- reduce to i < j
    have key : ∀ a b : ℕ, a < b → b < 3 ^ M →
        ((repunit Q a : ℕ) : ZMod (3 ^ M)) = ((repunit Q b : ℕ) : ZMod (3 ^ M)) → False := by
      intro a b hab hbM h
      have e : repunit Q b = repunit Q a + Q ^ a * repunit Q (b - a) := by
        rw [← repunit_add]; congr 1; omega
      rw [e, Nat.cast_add] at h
      have h0 : ((Q ^ a * repunit Q (b - a) : ℕ) : ZMod (3 ^ M)) = 0 := by
        have := congrArg (fun t => t - ((repunit Q a : ℕ) : ZMod (3 ^ M))) h
        simp only [sub_self, add_sub_cancel_left] at this
        exact this.symm
      rw [ZMod.natCast_eq_zero_iff] at h0
      have h1 : 3 ^ M ∣ repunit Q (b - a) :=
        (coprime_three_of_mod hQ M a).dvd_of_dvd_mul_left h0
      have h2 := dvd_of_dvd_repunit hQ hQ2 (by omega) h1
      have := Nat.le_of_dvd (by omega) h2
      omega
    rcases lt_or_gt_of_ne hne' with h | h
    · exact key _ _ h j.isLt hij
    · exact key _ _ h i.isLt hij.symm
  have hbij : Function.Bijective f :=
    (Fintype.bijective_iff_injective_and_card f).mpr ⟨hinj, by simp [ZMod.card]⟩
  obtain ⟨k0, hk0⟩ := hbij.2 x
  refine ⟨k0.val + 3 ^ M * kmin, ?_, ?_⟩
  · have : 1 ≤ 3 ^ M := Nat.one_le_pow _ _ (by norm_num)
    nlinarith
  · rw [repunit_add, Nat.cast_add]
    have : ((Q ^ k0.val * repunit Q (3 ^ M * kmin) : ℕ) : ZMod (3 ^ M)) = 0 := by
      rw [ZMod.natCast_eq_zero_iff]
      exact Dvd.dvd.mul_left (dvd_repunit_of_dvd hQ hQ2 (Dvd.intro _ rfl)) _
    rw [this, add_zero]; exact hk0

theorem repunit_two_mul (q k : ℕ) : repunit q (2 * k) = (1 + q) * repunit (q ^ 2) k := by
  induction k with
  | zero => simp [repunit]
  | succ k ih =>
    rw [show 2 * (k + 1) = 2 * k + 1 + 1 by ring, repunit_succ, repunit_succ, ih, repunit_succ]; ring

theorem fam_core (c U q n : ℕ) (hq : 1 ≤ q) :
    q ^ n * c + U * repunit q n = c + repunit q n * (c * (q - 1) + U) := by
  have := geom_id q n hq
  rw [← this]; ring

theorem three_pow_dvd_fam (c U P k0 : ℕ) (hc : 0 < c) (hP : 0 < P) :
    ∃ s J0, J0 < 2 ^ s ∧ ∀ M kmin, ∃ n, kmin ≤ n ∧ 3 ^ M ∣ 2 ^ k0 * fam c s J0 P U n + 1 := by
  haveI : Fact (Nat.Prime 3) := ⟨Nat.prime_three⟩
  set q := 2 ^ P with hq
  have hq2 : 2 ≤ q := by
    calc 2 = 2 ^ 1 := by norm_num
      _ ≤ 2 ^ P := Nat.pow_le_pow_right (by norm_num) hP
  set Q := q ^ 2 with hQdef
  have hQ : Q % 3 = 1 := by
    rw [hQdef, hq, ← pow_mul, pow_mul', Nat.pow_mod]; norm_num
  have hQ2 : 1 < Q := by rw [hQdef]; nlinarith
  set Δ := c * (q - 1) + U with hΔ
  set w := (1 + q) * Δ with hw
  have hwpos : 0 < w := by
    have : 0 < Δ := by
      have : 1 ≤ q - 1 := by omega
      have : 1 ≤ c * (q - 1) := Nat.one_le_iff_ne_zero.mpr (by positivity)
      omega
    positivity
  set f := padicValNat 3 w with hf
  obtain ⟨w1, hw1⟩ : 3 ^ f ∣ w := pow_padicValNat_dvd
  have hw1n : ¬ 3 ∣ w1 := by
    intro h
    obtain ⟨t, rfl⟩ := h
    have : 3 ^ (f + 1) ∣ w := ⟨t, by rw [hw1, pow_succ]; ring⟩
    exact pow_succ_padicValNat_not_dvd hwpos.ne' this
  set s := 2 * f with hs
  have h3f : 3 ^ f ≤ 2 ^ s := by
    rw [hs, pow_mul]; exact Nat.pow_le_pow_left (by norm_num) f
  haveI : NeZero (3 ^ f) := ⟨by positivity⟩
  have hcop2 : ∀ (a M : ℕ), Nat.Coprime (2 ^ a) (3 ^ M) := by
    intro a M; exact Nat.Coprime.pow _ _ (by norm_num)
  set inv := ((2 : ZMod (3 ^ f)) ^ k0)⁻¹ with hinv
  have hinv1 : (2 : ZMod (3 ^ f)) ^ k0 * inv = 1 := by
    have := ZMod.coe_mul_inv_eq_one (n := 3 ^ f) (2 ^ k0) (hcop2 k0 f)
    push_cast at this; exact this
  set J0 := (-inv - ((2 ^ s * c : ℕ) : ZMod (3 ^ f))).val with hJ0
  have hJ0lt : J0 < 2 ^ s := lt_of_lt_of_le (ZMod.val_lt _) h3f
  refine ⟨s, J0, hJ0lt, ?_⟩
  intro M kmin
  -- the divisibility of V
  have hV : 3 ^ f ∣ 2 ^ k0 * (2 ^ s * c + J0) + 1 := by
    rw [← ZMod.natCast_eq_zero_iff]
    push_cast
    rw [hJ0, ZMod.natCast_zmod_val]
    push_cast
    linear_combination (-1 : ZMod (3 ^ f)) * hinv1
  obtain ⟨V1, hV1⟩ := hV
  haveI : NeZero (3 ^ M) := ⟨by positivity⟩
  have hcopM : Nat.Coprime (2 ^ (k0 + s) * w1) (3 ^ M) := by
    apply Nat.Coprime.mul_left (hcop2 _ _)
    apply Nat.Coprime.pow_right
    rw [Nat.coprime_comm, Nat.Prime.coprime_iff_not_dvd Nat.prime_three]; exact hw1n
  obtain ⟨k, hk, hkx⟩ := repunit_surj hQ hQ2 M
    (-(V1 : ZMod (3 ^ M)) * ((2 ^ (k0 + s) * w1 : ℕ) : ZMod (3 ^ M))⁻¹) kmin
  refine ⟨2 * k, by omega, ?_⟩
  have hfam : 2 ^ k0 * fam c s J0 P U (2 * k) + 1 =
      3 ^ f * (V1 + 2 ^ (k0 + s) * w1 * repunit Q k) := by
    unfold fam
    have e1 : 2 ^ (2 * k * P) = q ^ (2 * k) := by rw [hq, ← pow_mul]; ring_nf
    rw [e1, fam_core c U q (2 * k) (by omega), repunit_two_mul]
    have e2 : 2 ^ k0 * (2 ^ s * (c + (1 + q) * repunit (q ^ 2) k * Δ) + J0) + 1 =
        (2 ^ k0 * (2 ^ s * c + J0) + 1) + 2 ^ (k0 + s) * (w * repunit Q k) := by
      rw [hw, hQdef, pow_add]; ring
    rw [e2, hV1, hw1, pow_add]; ring
  rw [hfam]
  apply Dvd.dvd.mul_left
  rw [← ZMod.natCast_eq_zero_iff]
  push_cast
  rw [hkx]
  have := ZMod.coe_mul_inv_eq_one (n := 3 ^ M) (2 ^ (k0 + s) * w1) hcopM
  push_cast at this ⊢
  linear_combination (-(V1 : ZMod (3 ^ M))) * this


/-! ## The one-row energy -/

structure RowData (ℓ : ℕ) where
  ah : (Fin ℓ → Bool) → ℝ
  bh : (Fin ℓ → Bool) → ℝ
  At : (Fin ℓ → Bool) → ℝ
  Bt : (Fin ℓ → Bool) → ℝ

noncomputable def rowEnergy {ℓ : ℕ} (d : RowData ℓ) (z : ℕ) : ℝ :=
  ∑ n ∈ range (h z - ℓ + 1),
      (d.ah (win ℓ z.testBit n) + (n : ℝ) * d.bh (win ℓ z.testBit n)) +
    d.At (win ℓ z.testBit (h z - ℓ)) + (h z : ℝ) * d.Bt (win ℓ z.testBit (h z - ℓ))

noncomputable def wnorm {ℓ : ℕ} (φ : (Fin ℓ → Bool) → ℝ) : ℝ := ∑ w, |φ w|

theorem abs_le_wnorm {ℓ : ℕ} (φ : (Fin ℓ → Bool) → ℝ) (w : Fin ℓ → Bool) : |φ w| ≤ wnorm φ :=
  abs_le_sum_abs φ w

theorem wnorm_nonneg {ℓ : ℕ} (φ : (Fin ℓ → Bool) → ℝ) : 0 ≤ wnorm φ :=
  le_trans (abs_nonneg _) (abs_le_wnorm φ (fun _ => false))

/-- The `a`- and top parts of `rowEnergy` are bounded linearly. -/
theorem rowEnergy_split {ℓ : ℕ} (d : RowData ℓ) (z : ℕ) (hz : ℓ ≤ h z) :
    rowEnergy d z = (∑ n ∈ range (h z - ℓ + 1), d.ah (win ℓ z.testBit n)) +
      (∑ n ∈ range (h z - ℓ + 1), (n : ℝ) * d.bh (win ℓ z.testBit n)) +
      (d.At (win ℓ z.testBit (h z - ℓ)) +
        (((h z - ℓ : ℕ) : ℝ) + ℓ) * d.Bt (win ℓ z.testBit (h z - ℓ))) := by
  unfold rowEnergy
  rw [Finset.sum_add_distrib]
  have : (h z : ℝ) = ((h z - ℓ : ℕ) : ℝ) + ℓ := by
    rw [Nat.cast_sub hz]; ring
  rw [this]; ring

theorem linear_part_bound {ℓ : ℕ} (d : RowData ℓ) (z : ℕ) (N : ℕ) :
    |(∑ n ∈ range (N + 1), d.ah (win ℓ z.testBit n)) +
      (d.At (win ℓ z.testBit (h z - ℓ)) + ((N : ℝ) + ℓ) * d.Bt (win ℓ z.testBit (h z - ℓ)))|
      ≤ (N + 1) * wnorm d.ah + wnorm d.At + (N + ℓ) * wnorm d.Bt := by
  have h1 : |∑ n ∈ range (N + 1), d.ah (win ℓ z.testBit n)| ≤ (N + 1) * wnorm d.ah := by
    calc _ ≤ ∑ n ∈ range (N + 1), |d.ah (win ℓ z.testBit n)| := Finset.abs_sum_le_sum_abs _ _
      _ ≤ ∑ n ∈ range (N + 1), wnorm d.ah := Finset.sum_le_sum (fun n _ => abs_le_wnorm _ _)
      _ = (N + 1) * wnorm d.ah := by simp
  have h2 := abs_le_wnorm d.At (win ℓ z.testBit (h z - ℓ))
  have h3 : |((N : ℝ) + ℓ) * d.Bt (win ℓ z.testBit (h z - ℓ))| ≤ (N + ℓ) * wnorm d.Bt := by
    rw [abs_mul, abs_of_nonneg (by positivity)]
    exact mul_le_mul_of_nonneg_left (abs_le_wnorm _ _) (by positivity)
  calc _ ≤ |∑ n ∈ range (N + 1), d.ah (win ℓ z.testBit n)| +
        (|d.At (win ℓ z.testBit (h z - ℓ))| +
          |((N : ℝ) + ℓ) * d.Bt (win ℓ z.testBit (h z - ℓ))|) :=
        le_trans (abs_add_le _ _) (add_le_add le_rfl (abs_add_le _ _))
    _ ≤ _ := by linarith

/-- Upper bound at the quadratic level. -/
theorem rowEnergy_upper_quad {ℓ : ℕ} (hℓ : 1 ≤ ℓ) (d : RowData ℓ) (μ : ℝ)
    (hμ : ∀ P u, 0 < P → Per u P → cycsum d.bh u P ≤ μ * P) (z : ℕ) (hz : ℓ ≤ h z) :
    rowEnergy d z ≤ μ * ((h z - ℓ : ℕ) * (((h z - ℓ : ℕ) : ℝ) + 1) / 2) +
      (μ * ((ℓ - 1 : ℕ) : ℝ) + ((ℓ - 1 : ℕ) : ℝ) * wnorm d.bh) * (h z - ℓ : ℕ) +
      ((((h z - ℓ : ℕ) : ℝ) + 1) * wnorm d.ah + wnorm d.At +
        (((h z - ℓ : ℕ) : ℝ) + ℓ) * wnorm d.Bt) := by
  rw [rowEnergy_split d z hz]
  set N := h z - ℓ with hN
  have hrest := linear_part_bound d z N
  have htail := tail_upper (fun n => d.bh (win ℓ z.testBit n)) N μ
    (μ * ((ℓ - 1 : ℕ) : ℝ) + ((ℓ - 1 : ℕ) : ℝ) * wnorm d.bh) (by
      intro t ht
      have := perext_upper hℓ d.bh μ (wnorm d.bh) hμ (abs_le_wnorm _) z.testBit (t + 1)
        (h z - (t + 1)) (by omega)
      rw [show h z - (t + 1) - ℓ + 1 = N - t by omega] at this
      have e : ((h z - (t + 1) : ℕ) : ℝ) = ((N - t : ℕ) : ℝ) + ((ℓ - 1 : ℕ) : ℝ) := by
        rw [← Nat.cast_add]; congr 1; omega
      rw [e] at this
      linarith)
  have := (abs_le.mp hrest).2
  linarith

/-- Family bounds at the quadratic level. -/
theorem rowEnergy_fam_quad {ℓ : ℕ} (d : RowData ℓ) {c a J P U n : ℕ} (hc : 0 < c) (hJ : J < 2 ^ a) (hP : 0 < P)
    (hU : U < 2 ^ P) (hz : ℓ ≤ h (fam c a J P U n)) :
    |rowEnergy d (fam c a J P U n) -
      (cycsum d.bh (fun i => U.testBit (i % P)) P / P) *
        ((h (fam c a J P U n) - ℓ : ℕ) * (((h (fam c a J P U n) - ℓ : ℕ) : ℝ) + 1) / 2)| ≤
      (2 * P * wnorm d.bh + 2 * wnorm d.bh * (a + h c + ℓ)) * (h (fam c a J P U n) - ℓ : ℕ) +
      ((((h (fam c a J P U n) - ℓ : ℕ) : ℝ) + 1) * wnorm d.ah + wnorm d.At +
        (((h (fam c a J P U n) - ℓ : ℕ) : ℝ) + ℓ) * wnorm d.Bt) := by
  set z := fam c a J P U n with hzdef
  rw [rowEnergy_split d z hz]
  set N := h z - ℓ with hN
  set m := cycsum d.bh (fun i => U.testBit (i % P)) P / P
  set Cf := 2 * P * wnorm d.bh + 2 * wnorm d.bh * (a + h c + ℓ)
  have hrest := linear_part_bound d z N
  have htail : ∀ t < N, |∑ k ∈ range (N - t), d.bh (win ℓ z.testBit (t + 1 + k)) -
      m * ((N - t : ℕ) : ℝ)| ≤ Cf := by
    intro t ht
    have := fam_tail d.bh (wnorm d.bh) (abs_le_wnorm _) (n := n) hc hJ hP hU (t + 1)
    rw [← hzdef, show h z - ℓ + 1 - (t + 1) = N - t by omega] at this
    rw [mul_comm m]; exact this
  have hu := tail_upper (fun n => d.bh (win ℓ z.testBit n)) N m Cf
    (fun t ht => by have := (abs_le.mp (htail t ht)).2; linarith)
  have hl := tail_lower (fun n => d.bh (win ℓ z.testBit n)) N m Cf
    (fun t ht => by have := (abs_le.mp (htail t ht)).1; linarith)
  have := abs_le.mp hrest
  rw [abs_le]; constructor <;> linarith


/-! ## Expansion -/

def ExpandLaw {ℓ : ℕ} (d : RowData ℓ) (k1 k0 X' : ℕ) (B' : ℝ) : Prop :=
  ∀ Y W t : ℕ, 0 < Y → 3 ^ (2 * t) * W = 2 ^ k0 * Y + 1 → X' + k0 + 2 * t ≤ 2 ^ (2 * t) * W - 1 →
    rowEnergy d (2 ^ k1 * Y) ≤ rowEnergy d (2 ^ k1 * (2 ^ (2 * t) * W - 1)) + B'

theorem fam_shift (c s J0 P U n k : ℕ) :
    2 ^ k * fam c s J0 P U n = fam c (k + s) (2 ^ k * J0) P U n := by
  unfold fam; rw [pow_add]; ring

theorem fam_gt {c a J P U n : ℕ} (hc : 0 < c) (hP : 0 < P) : n < fam c a J P U n := by
  unfold fam
  have h1 : n < 2 ^ n := Nat.lt_two_pow_self
  have h2 : 2 ^ n ≤ 2 ^ (n * P) := Nat.pow_le_pow_right (by norm_num) (by nlinarith)
  have h3 : 2 ^ (n * P) ≤ 2 ^ (n * P) * c := Nat.le_mul_of_pos_right _ hc
  have h4 : 2 ^ (n * P) * c ≤ 2 ^ a * (2 ^ (n * P) * c + U * repunit (2 ^ P) n) :=
    le_trans (Nat.le_add_right _ _) (Nat.le_mul_of_pos_left _ (by positivity))
  omega

theorem expand {ℓ : ℕ} (d : RowData ℓ) (k1 k0 X' : ℕ) (B' : ℝ) (H2 : ExpandLaw d k1 k0 X' B')
    (c U P : ℕ) (hc : 0 < c) (hP : 0 < P) :
    ∃ s J0, J0 < 2 ^ s ∧ ∀ t nmin, ∃ n, nmin ≤ n ∧ ∃ x : ℕ, 0 < x ∧
      h x + t ≤ h (fam c s J0 P U n) + k0 + 1 ∧
      rowEnergy d (2 ^ k1 * fam c s J0 P U n) ≤ rowEnergy d (2 ^ k1 * x) + B' := by
  obtain ⟨s, J0, hJ0, hNT⟩ := three_pow_dvd_fam c U P k0 hc hP
  refine ⟨s, J0, hJ0, ?_⟩
  intro t nmin
  set Q := X' + k0 + 2 * t + 2 with hQ
  obtain ⟨n, hn, hdvd⟩ := hNT (2 * t) (max nmin (9 ^ t * Q))
  refine ⟨n, le_trans (le_max_left _ _) hn, ?_⟩
  set Y := fam c s J0 P U n with hY
  have hYn : n < Y := fam_gt hc hP
  obtain ⟨W, hW⟩ := hdvd
  have h9 : 3 ^ (2 * t) = 9 ^ t := by rw [pow_mul]; norm_num
  rw [h9] at hW
  have hWQ : Q < W := by
    have : 9 ^ t * Q < 9 ^ t * W := by
      have := le_trans (le_max_right _ _) hn
      have : Y ≤ 2 ^ k0 * Y := Nat.le_mul_of_pos_left _ (by positivity)
      omega
    exact Nat.lt_of_mul_lt_mul_left this
  have hWle : W ≤ 2 ^ (2 * t) * W := Nat.le_mul_of_pos_left _ (by positivity)
  set x := 2 ^ (2 * t) * W - 1 with hx
  refine ⟨x, by omega, ?_, ?_⟩
  · -- length comparison
    have hYpos : 0 < Y := by omega
    have hYlt : Y + 1 ≤ 2 ^ h Y := lt_two_pow_h
    have h8 : 2 ^ t * (x + 1) ≤ 2 ^ (k0 + h Y) := by
      have e1 : 2 ^ t * (x + 1) = 8 ^ t * W := by
        rw [hx, Nat.sub_add_cancel (by omega), ← mul_assoc, ← pow_add,
          show t + 2 * t = 3 * t by ring, pow_mul]; norm_num
      have e2 : 8 ^ t ≤ 9 ^ t := Nat.pow_le_pow_left (by norm_num) t
      rw [e1, pow_add]
      calc 8 ^ t * W ≤ 9 ^ t * W := Nat.mul_le_mul_right _ e2
        _ = 2 ^ k0 * Y + 1 := hW.symm
        _ ≤ 2 ^ k0 * (Y + 1) := by
            have : 1 ≤ 2 ^ k0 := Nat.one_le_two_pow
            nlinarith
        _ ≤ 2 ^ k0 * 2 ^ h Y := Nat.mul_le_mul_left _ hYlt
    have hxpos : 0 < x := by omega
    have hxge := two_pow_h_le hxpos
    have : 2 ^ (t + (h x - 1)) < 2 ^ (k0 + h Y) := by
      rw [pow_add]
      calc 2 ^ t * 2 ^ (h x - 1) ≤ 2 ^ t * x := Nat.mul_le_mul_left _ hxge
        _ < 2 ^ t * (x + 1) := by have : 0 < 2 ^ t := by positivity
                                  nlinarith
        _ ≤ _ := h8
    have := (Nat.pow_lt_pow_iff_right (by norm_num)).mp this
    have := h_pos x
    omega
  · exact H2 Y W t (by omega) (by rw [h9]; exact hW.symm) (by omega)

/-! ## Elementary real inequalities -/

theorem quad_neg (ε A A' D : ℝ) (hε : 0 < ε) :
    ∃ N0 : ℕ, ∀ N : ℕ, N0 ≤ N → -ε * (N * ((N : ℝ) + 1) / 2) + A * N + A' < -D := by
  obtain ⟨N0, hN0⟩ := exists_nat_gt (2 * (|A| + |A'| + |D| + 1) / ε)
  refine ⟨N0 + 1, fun N hN => ?_⟩
  have hNr : (N0 : ℝ) + 1 ≤ N := by exact_mod_cast hN
  have h1 : 2 * (|A| + |A'| + |D| + 1) < ε * N0 := by
    rw [div_lt_iff₀ hε] at hN0; linarith
  have hN0' : (0 : ℝ) ≤ N0 := by positivity
  have hN1 : (1 : ℝ) ≤ N := by linarith
  have hN0N : (N0 : ℝ) ≤ N + 1 := by linarith
  have hNn : (0 : ℝ) ≤ N := by linarith
  have h2 : ε * N0 * N ≤ ε * (N * ((N : ℝ) + 1)) := by
    nlinarith [mul_nonneg (mul_nonneg hε.le hNn) (sub_nonneg.mpr hN0N)]
  have h3 : 2 * (|A| + |A'| + |D| + 1) * N ≤ ε * N0 * N := by
    exact mul_le_mul_of_nonneg_right h1.le hNn
  have hA := le_abs_self A
  have hA' := le_abs_self A'
  have hD := le_abs_self D
  have hA0 : 0 ≤ |A| := abs_nonneg _
  have hA'0 : 0 ≤ |A'| := abs_nonneg _
  have hD0 : 0 ≤ |D| := abs_nonneg _
  have h5 : A * N + A' + D + 1 ≤ (|A| + |A'| + |D| + 1) * N := by
    nlinarith [mul_le_mul_of_nonneg_right hA hNn, mul_le_mul_of_nonneg_left hN1 hA'0,
      mul_le_mul_of_nonneg_left hN1 hD0]
  nlinarith


/-! ## Level 1: the `b`-cycle sums vanish -/

theorem ofBits_testBit_mod {u : ℕ → Bool} {P : ℕ} (hu : Per u P) (hP : 0 < P) :
    (fun i => (ofBits u P).testBit (i % P)) = u := by
  funext i; rw [testBit_ofBits]; simp [Nat.mod_lt i hP, hu.mod]

theorem h_one : h 1 = 1 := by simp [h]

theorem quad_contra (μ A A0 Nr N'r δr : ℝ) (hμ : 0 < μ) (hN' : 0 ≤ N'r) (hNN : N'r + δr ≤ Nr)
    (hδ0 : 0 ≤ δr) (hδ : 2 * A + 1 < μ * δr) (hA : 0 ≤ A)
    (hmain : μ * (Nr * (Nr + 1) / 2) ≤ μ * (N'r * (N'r + 1) / 2) + A * Nr + A0) :
    Nr ≤ A0 + μ * δr ^ 2 / 2 := by
  have hq : N'r * (N'r + 1) ≤ (Nr - δr) * (Nr - δr + 1) :=
    mul_le_mul (by linarith) (by linarith) (by linarith) (by linarith)
  have h1 : μ * (Nr * (Nr + 1) / 2) - μ * ((Nr - δr) * (Nr - δr + 1) / 2) =
      μ * δr * Nr - μ * δr ^ 2 / 2 + μ * δr / 2 := by ring
  have h2 : μ * (N'r * (N'r + 1) / 2) ≤ μ * ((Nr - δr) * (Nr - δr + 1) / 2) :=
    mul_le_mul_of_nonneg_left (by linarith) hμ.le
  have h0 : 0 ≤ μ * δr := mul_nonneg hμ.le hδ0
  have h3 : μ * δr * Nr ≤ A * Nr + A0 + μ * δr ^ 2 / 2 := by linarith
  have hN0 : 0 ≤ Nr := by linarith
  have h4 : Nr ≤ (μ * δr - A) * Nr := by
    have : (1 : ℝ) ≤ μ * δr - A := by linarith
    nlinarith
  have h5 : (μ * δr - A) * Nr = μ * δr * Nr - A * Nr := by ring
  linarith

theorem cycsum_bh_eq_zero {ℓ : ℕ} (hℓ : 1 ≤ ℓ) (d : RowData ℓ) (k1 k0 : ℕ) (hk1 : ℓ ≤ k1 + 1) (X' : ℕ)
    (D' B' : ℝ) (H1 : ∀ y, X' ≤ y → -D' ≤ rowEnergy d (2 ^ k1 * y)) (H2 : ExpandLaw d k1 k0 X' B') :
    ∀ P u, 0 < P → Per u P → cycsum d.bh u P = 0 := by
  have hna := wnorm_nonneg d.ah
  have hnb := wnorm_nonneg d.bh
  have hnAt := wnorm_nonneg d.At
  have hnBt := wnorm_nonneg d.Bt
  -- (a) nonnegativity
  have hnn : ∀ P u, 0 < P → Per u P → 0 ≤ cycsum d.bh u P := by
    intro P u hP hu
    by_contra hneg
    push Not at hneg
    set U := ofBits u P
    have hU : U < 2 ^ P := ofBits_lt u P
    have hcs : cycsum d.bh (fun i => U.testBit (i % P)) P = cycsum d.bh u P := by
      rw [ofBits_testBit_mod hu hP]
    have hPr : (0 : ℝ) < P := by exact_mod_cast hP
    set m := cycsum d.bh u P / P with hm
    have hm0 : m < 0 := div_neg_of_neg_of_pos hneg hPr
    set Cf := 2 * P * wnorm d.bh + 2 * wnorm d.bh * ((k1 : ℕ) + h 1 + ℓ)
    obtain ⟨N0, hN0⟩ := quad_neg (-m) (Cf + wnorm d.ah + wnorm d.Bt)
      (wnorm d.ah + wnorm d.At + ℓ * wnorm d.Bt) D' (by linarith)
    set n := max N0 X'
    have hz : 2 ^ k1 * fam 1 0 0 P U n = fam 1 k1 0 P U n := by rw [fam_shift]; simp
    have hJ : (0 : ℕ) < 2 ^ k1 := by positivity
    have hhz : h (fam 1 k1 0 P U n) = k1 + n * P + h 1 := h_fam one_pos hJ hU
    rw [h_one] at hhz
    have hzl : ℓ ≤ h (fam 1 k1 0 P U n) := by rw [hhz]; omega
    have hF := rowEnergy_fam_quad d one_pos hJ hP hU (n := n) hzl
    rw [hcs] at hF
    have hH := H1 (fam 1 0 0 P U n)
      (le_of_lt (lt_of_le_of_lt (le_max_right _ _) (fam_gt one_pos hP)))
    rw [hz] at hH
    set N := h (fam 1 k1 0 P U n) - ℓ with hN
    have hNn : N0 ≤ N := by
      have : n ≤ n * P := Nat.le_mul_of_pos_right _ hP
      have : N0 ≤ n := le_max_left _ _
      omega
    have h1 := hN0 N hNn
    have h2 := (abs_le.mp hF).2
    linarith
  -- (b) the maximal mean is nonpositive
  obtain ⟨μ1, hμle, P1, u1, hP1, hu1, hcs1⟩ := cycsum_max d.bh
  have hμ0 : μ1 ≤ 0 := by
    by_contra hpos
    push Not at hpos
    set U1 := ofBits u1 P1
    have hU1 : U1 < 2 ^ P1 := ofBits_lt _ _
    have hP1r : (0 : ℝ) < P1 := by exact_mod_cast hP1
    have hcs : cycsum d.bh (fun i => U1.testBit (i % P1)) P1 / P1 = μ1 := by
      rw [ofBits_testBit_mod hu1 hP1, hcs1]; field_simp
    obtain ⟨s, J0, hJ0, hexp⟩ := expand d k1 k0 X' B' H2 1 U1 P1 one_pos hP1
    set Cf := 2 * P1 * wnorm d.bh + 2 * wnorm d.bh * (((k1 + s : ℕ) : ℝ) + h 1 + ℓ) with hCf
    set Cm := μ1 * ((ℓ - 1 : ℕ) : ℝ) + ((ℓ - 1 : ℕ) : ℝ) * wnorm d.bh with hCm
    have hCf0 : 0 ≤ Cf := by positivity
    have hCm0 : 0 ≤ Cm := by positivity
    set A := Cf + Cm + 2 * wnorm d.ah + 2 * wnorm d.Bt with hA
    set A0 := 2 * (wnorm d.ah + wnorm d.At + ℓ * wnorm d.Bt) + B' with hA0
    have hA0' : 0 ≤ A := by positivity
    obtain ⟨δ, hδ⟩ := exists_nat_gt ((2 * A + 1) / μ1)
    have hδ' : 2 * A + 1 < μ1 * δ := by rw [div_lt_iff₀ hpos] at hδ; linarith
    obtain ⟨nmin, hnmin⟩ := exists_nat_gt (A0 + μ1 * (δ : ℝ) ^ 2 / 2)
    obtain ⟨n, hn, x, hx, hlen, hF⟩ := hexp (δ + k0 + 1) nmin
    have hzY : 2 ^ k1 * fam 1 s J0 P1 U1 n = fam 1 (k1 + s) (2 ^ k1 * J0) P1 U1 n :=
      fam_shift _ _ _ _ _ _ _
    have hJ' : 2 ^ k1 * J0 < 2 ^ (k1 + s) := by
      rw [pow_add]; exact Nat.mul_lt_mul_of_pos_left hJ0 (by positivity)
    have hhY : h (fam 1 (k1 + s) (2 ^ k1 * J0) P1 U1 n) = (k1 + s) + n * P1 + h 1 :=
      h_fam one_pos hJ' hU1
    have hhY' : h (fam 1 s J0 P1 U1 n) = s + n * P1 + h 1 := h_fam one_pos hJ0 hU1
    have hhx : h (2 ^ k1 * x) = k1 + h x := h_two_pow_mul hx k1
    rw [h_one] at hhY hhY'
    have hzl : ℓ ≤ h (fam 1 (k1 + s) (2 ^ k1 * J0) P1 U1 n) := by rw [hhY]; omega
    have hfam := rowEnergy_fam_quad d one_pos hJ' hP1 hU1 (n := n) hzl
    rw [hcs] at hfam
    have hxpos := h_pos x
    have hmess := rowEnergy_upper_quad hℓ d μ1 hμle (2 ^ k1 * x) (by rw [hhx]; omega)
    rw [hzY] at hF
    set N := h (fam 1 (k1 + s) (2 ^ k1 * J0) P1 U1 n) - ℓ with hN
    set N' := h (2 ^ k1 * x) - ℓ with hN'
    have hNN : N' + δ ≤ N := by omega
    have hNn : nmin ≤ N := by
      have : n ≤ n * P1 := Nat.le_mul_of_pos_right _ hP1
      omega
    have e1 := (abs_le.mp hfam).1
    rw [← hCf] at e1
    rw [← hCm] at hmess
    have hNNr : (N' : ℝ) + δ ≤ N := by exact_mod_cast hNN
    have hNnr : (nmin : ℝ) ≤ N := by exact_mod_cast hNn
    have hN'0 : (0 : ℝ) ≤ N' := by positivity
    have hδ0 : (0 : ℝ) ≤ δ := by positivity
    have hmain : μ1 * (N * ((N : ℝ) + 1) / 2) ≤ μ1 * (N' * ((N' : ℝ) + 1) / 2) + A * N + A0 := by
      have t1 : Cm * N' ≤ Cm * N := mul_le_mul_of_nonneg_left (by linarith) hCm0
      have t2 : wnorm d.ah * N' ≤ wnorm d.ah * N := mul_le_mul_of_nonneg_left (by linarith) hna
      have t3 : wnorm d.Bt * N' ≤ wnorm d.Bt * N := mul_le_mul_of_nonneg_left (by linarith) hnBt
      have exA : A * N = Cf * N + Cm * N + 2 * (wnorm d.ah * N) + 2 * (wnorm d.Bt * N) := by
        rw [hA]; ring
      linarith
    have := quad_contra μ1 A A0 N N' δ hpos hN'0 hNNr hδ0 hδ' hA0' hmain
    linarith
  intro P u hP hu
  apply le_antisymm _ (hnn P u hP hu)
  have := hμle P u hP hu
  have : (0 : ℝ) ≤ P := by positivity
  nlinarith


/-! ## Level 2: potentials -/

def joinWord {ℓ : ℕ} (v w : Fin ℓ → Bool) : ℕ → Bool := fun p =>
  if h : p < ℓ then v ⟨p, h⟩ else if h2 : p - ℓ < ℓ then w ⟨p - ℓ, h2⟩ else false

noncomputable def joinSum {ℓ : ℕ} (φ : (Fin ℓ → Bool) → ℝ) (v w : Fin ℓ → Bool) : ℝ :=
  ∑ k ∈ range ℓ, φ (win ℓ (joinWord v w) k)

theorem segment_sum {ℓ : ℕ} (φ : (Fin ℓ → Bool) → ℝ) (hℓ : 1 ≤ ℓ)
    (hcyc : ∀ P u, 0 < P → Per u P → cycsum φ u P = 0) (f : ℕ → Bool) (s e : ℕ) (hse : s ≤ e) :
    ∑ k ∈ range (e - s), φ (win ℓ f (s + k)) = - joinSum φ (win ℓ f e) (win ℓ f s) := by
  set P := e - s + ℓ with hP
  have hc := hcyc P (fun x => f (s + x % P)) (by omega) (per_mod f s P)
  unfold cycsum at hc
  rw [hP, Finset.sum_range_add, ← hP] at hc
  have e1 : ∀ k ∈ range (e - s), φ (win ℓ (fun x => f (s + x % P)) k) = φ (win ℓ f (s + k)) := by
    intro k hk
    have := Finset.mem_range.mp hk
    congr 1; funext t; simp only [win]
    rw [Nat.mod_eq_of_lt (by omega)]; congr 1; ring
  have e2 : ∀ k ∈ range ℓ, φ (win ℓ (fun x => f (s + x % P)) (e - s + k)) =
      φ (win ℓ (joinWord (win ℓ f e) (win ℓ f s)) k) := by
    intro k hk
    have hk' := Finset.mem_range.mp hk
    congr 1; funext t
    have ht := t.isLt
    simp only [win, joinWord]
    by_cases h1 : k + ↑t < ℓ
    · rw [dif_pos h1, Nat.mod_eq_of_lt (by omega)]; congr 1; omega
    · rw [dif_neg h1, dif_pos (by omega)]
      have : (e - s + k + ↑t) % P = k + ↑t - ℓ := by
        rw [Nat.mod_eq_sub_mod (by omega), Nat.mod_eq_of_lt (by omega)]; omega
      rw [this]
  rw [Finset.sum_congr rfl e1, Finset.sum_congr rfl e2] at hc
  unfold joinSum; linarith

def zeroWord (ℓ : ℕ) : Fin ℓ → Bool := fun _ => false

noncomputable def pot {ℓ : ℕ} (φ : (Fin ℓ → Bool) → ℝ) (v : Fin ℓ → Bool) : ℝ := joinSum φ v (zeroWord ℓ)

theorem joinSum_cocycle {ℓ : ℕ} (φ : (Fin ℓ → Bool) → ℝ) (hℓ : 1 ≤ ℓ)
    (hcyc : ∀ P u, 0 < P → Per u P → cycsum φ u P = 0) (v w : Fin ℓ → Bool) :
    joinSum φ v w = pot φ v - pot φ w := by
  -- antisymmetry
  have anti : joinSum φ w (zeroWord ℓ) = - joinSum φ (zeroWord ℓ) w := by
    have := segment_sum φ hℓ hcyc (joinWord w (zeroWord ℓ)) 0 ℓ (by omega)
    have h0 : win ℓ (joinWord w (zeroWord ℓ)) 0 = w := by
      funext t; simp [win, joinWord, t.isLt]
    have hl : win ℓ (joinWord w (zeroWord ℓ)) ℓ = zeroWord ℓ := by
      funext t; simp [win, joinWord, zeroWord]
    rw [h0, hl] at this
    unfold joinSum at this ⊢
    simpa using this
  let f3 : ℕ → Bool := fun p =>
    if h : p < ℓ then w ⟨p, h⟩ else if p < 2 * ℓ then false
    else if h2 : p - 2 * ℓ < ℓ then v ⟨p - 2 * ℓ, h2⟩ else false
  have w0 : win ℓ f3 0 = w := by funext t; simp [win, f3, t.isLt]
  have wl : win ℓ f3 ℓ = zeroWord ℓ := by
    funext t; have := t.isLt; simp [win, f3, zeroWord]; omega
  have w2 : win ℓ f3 (2 * ℓ) = v := by
    funext t; have := t.isLt; simp [win, f3]; intro h; omega
  have s1 := segment_sum φ hℓ hcyc f3 0 (2 * ℓ) (by omega)
  have s2 := segment_sum φ hℓ hcyc f3 0 ℓ (by omega)
  have s3 := segment_sum φ hℓ hcyc f3 ℓ (2 * ℓ) (by omega)
  rw [w0, w2] at s1
  rw [w0, wl] at s2
  rw [wl, w2] at s3
  rw [show 2 * ℓ - 0 = ℓ + ℓ by omega, Finset.sum_range_add] at s1
  rw [show ℓ - 0 = ℓ by omega] at s2
  rw [show 2 * ℓ - ℓ = ℓ by omega] at s3
  simp only [zero_add] at s1 s2
  unfold pot
  linarith

def shiftWord {ℓ : ℕ} (v : Fin ℓ → Bool) : Fin ℓ → Bool :=
  fun t => if h : t.val + 1 < ℓ then v ⟨t.val + 1, h⟩ else false

theorem win_succ_top {ℓ : ℕ} (hℓ : 1 ≤ ℓ) (z : ℕ) (hz : ℓ ≤ h z) :
    win ℓ z.testBit (h z - ℓ + 1) = shiftWord (win ℓ z.testBit (h z - ℓ)) := by
  funext t
  have := t.isLt
  simp only [win, shiftWord]
  by_cases h : t.val + 1 < ℓ
  · rw [dif_pos h]; congr 1; omega
  · rw [dif_neg h]; exact testBit_of_h_le (by omega)

noncomputable def aPot {ℓ : ℕ} (d : RowData ℓ) : (Fin ℓ → Bool) → ℝ := fun w => d.ah w + pot d.bh w

noncomputable def topSlope {ℓ : ℕ} (d : RowData ℓ) : (Fin ℓ → Bool) → ℝ :=
  fun v => d.Bt v - pot d.bh (shiftWord v)

noncomputable def topConst {ℓ : ℕ} (d : RowData ℓ) : (Fin ℓ → Bool) → ℝ :=
  fun v => d.At v + ℓ * pot d.bh (shiftWord v)

theorem rowEnergy_pot {ℓ : ℕ} (hℓ : 1 ≤ ℓ) (d : RowData ℓ)
    (hcyc : ∀ P u, 0 < P → Per u P → cycsum d.bh u P = 0) (z : ℕ) (hz : ℓ ≤ h z) :
    rowEnergy d z = ∑ n ∈ range (h z - ℓ + 1), aPot d (win ℓ z.testBit n) -
      pot d.bh (win ℓ z.testBit 0) + (h z : ℝ) * topSlope d (win ℓ z.testBit (h z - ℓ)) +
      topConst d (win ℓ z.testBit (h z - ℓ)) := by
  set N := h z - ℓ with hN
  have hab := sum_mul_eq_tails (fun n => d.bh (win ℓ z.testBit n)) N
  have hinner : ∀ t ∈ range N, ∑ k ∈ range (N - t), d.bh (win ℓ z.testBit (t + 1 + k)) =
      pot d.bh (win ℓ z.testBit (t + 1)) - pot d.bh (win ℓ z.testBit (N + 1)) := by
    intro t ht
    have ht' := Finset.mem_range.mp ht
    have := segment_sum d.bh hℓ hcyc z.testBit (t + 1) (N + 1) (by omega)
    rw [show N + 1 - (t + 1) = N - t by omega, joinSum_cocycle d.bh hℓ hcyc] at this
    rw [this]; ring
  rw [Finset.sum_congr rfl hinner, Finset.sum_sub_distrib] at hab
  have hs : ∑ t ∈ range N, pot d.bh (win ℓ z.testBit (t + 1)) =
      ∑ n ∈ range (N + 1), pot d.bh (win ℓ z.testBit n) - pot d.bh (win ℓ z.testBit 0) := by
    rw [Finset.sum_range_succ']; ring
  rw [hs, Finset.sum_const, Finset.card_range, nsmul_eq_mul] at hab
  rw [win_succ_top hℓ z hz] at hab
  unfold rowEnergy
  rw [← hN, Finset.sum_add_distrib, hab]
  have hcast : (h z : ℝ) = (N : ℝ) + ℓ := by rw [hN, Nat.cast_sub hz]; ring
  unfold aPot topSlope topConst
  rw [Finset.sum_add_distrib, hcast]
  ring


/-! ## The abstract one-row rigidity theorem -/

theorem rowEnergy_bounded {ℓ : ℕ} (hℓ : 1 ≤ ℓ) (d : RowData ℓ) (k1 k0 : ℕ) (hk1 : ℓ ≤ k1 + 1) (X' : ℕ)
    (D' B' : ℝ) (H1 : ∀ y, X' ≤ y → -D' ≤ rowEnergy d (2 ^ k1 * y)) (H2 : ExpandLaw d k1 k0 X' B') :
    ∃ K, ∀ y, 0 < y → rowEnergy d (2 ^ k1 * y) ≤ K := by
  have hcyc := cycsum_bh_eq_zero hℓ d k1 k0 hk1 X' D' B' H1 H2
  set S := (Finset.univ : Finset (Fin ℓ → Bool)).filter
    (fun v => v ⟨ℓ - 1, by omega⟩ = true) with hS
  have hSne : S.Nonempty := ⟨fun _ => true, by simp [S]⟩
  obtain ⟨vs, hvsS, hvsmax⟩ := Finset.exists_max_image S (topSlope d) hSne
  set γs := topSlope d vs with hγs
  obtain ⟨ν, hνle, P2, u2, hP2, hu2, hcs2⟩ := cycsum_max (aPot d)
  set Ga := wnorm (aPot d) with hGa
  set Gk := wnorm (pot d.bh) with hGk
  set Gb := wnorm (topConst d) with hGb
  have hGa0 : 0 ≤ Ga := wnorm_nonneg _
  have hGk0 : 0 ≤ Gk := wnorm_nonneg _
  have hGb0 : 0 ≤ Gb := wnorm_nonneg _
  set C2 := ((ℓ - 1 : ℕ) : ℝ) * Ga + Gk + Gb with hC2
  -- the upper bound
  have hupper : ∀ z, 0 < z → ℓ ≤ h z → rowEnergy d z ≤ (ν + γs) * h z + C2 := by
    intro z hz hzl
    rw [rowEnergy_pot hℓ d hcyc z hzl]
    have h1 := perext_upper hℓ (aPot d) ν Ga hνle (abs_le_wnorm _) z.testBit 0 (h z) hzl
    simp only [zero_add] at h1
    have h2 := (abs_le.mp (abs_le_wnorm (pot d.bh) (win ℓ z.testBit 0))).1
    have h3 := (abs_le.mp (abs_le_wnorm (topConst d) (win ℓ z.testBit (h z - ℓ)))).2
    have hmem : win ℓ z.testBit (h z - ℓ) ∈ S := by
      simp only [hS, Finset.mem_filter, Finset.mem_univ, true_and, win]
      rw [show h z - ℓ + (ℓ - 1) = h z - 1 by omega]
      exact testBit_top hz
    have h4 : (h z : ℝ) * topSlope d (win ℓ z.testBit (h z - ℓ)) ≤ (h z : ℝ) * γs :=
      mul_le_mul_of_nonneg_left (hvsmax _ hmem) (by positivity)
    nlinarith
  -- the family realizing the maxima
  set vsN : ℕ → Bool := fun i => if h : i < ℓ then vs ⟨i, h⟩ else false with hvsN
  set c := ofBits vsN ℓ with hcdef
  have hctop : c.testBit (ℓ - 1) = true := by
    rw [testBit_ofBits]
    have := Finset.mem_filter.mp hvsS
    simp only [decide_eq_true (by omega : ℓ - 1 < ℓ), Bool.true_and, hvsN,
      dif_pos (by omega : ℓ - 1 < ℓ)]
    exact this.2
  have hcpos : 0 < c := by
    have := Nat.ge_two_pow_of_testBit hctop; have : 0 < 2 ^ (ℓ - 1) := by positivity
    omega
  have hcb : h c = ℓ := by
    have h1 := Nat.ge_two_pow_of_testBit hctop
    have h2 := ofBits_lt vsN ℓ
    rw [h_eq_of h1 (by rwa [show ℓ - 1 + 1 = ℓ by omega])]; omega
  set U2 := ofBits u2 P2 with hU2def
  have hU2 : U2 < 2 ^ P2 := ofBits_lt _ _
  have hP2r : (0 : ℝ) < P2 := by exact_mod_cast hP2
  have hcs : cycsum (aPot d) (fun i => U2.testBit (i % P2)) P2 / P2 = ν := by
    rw [ofBits_testBit_mod hu2 hP2, hcs2]; field_simp
  obtain ⟨s, J0, hJ0, hexp⟩ := expand d k1 k0 X' B' H2 c U2 P2 hcpos hP2
  set Cf := 2 * P2 * Ga + 2 * Ga * (((k1 + s : ℕ) : ℝ) + h c + ℓ) with hCf
  set C3 := |ν| * ℓ + Cf + Gk + Gb with hC3
  have hνγ : ν + γs ≤ 0 := by
    by_contra hpos
    push Not at hpos
    obtain ⟨δ, hδ⟩ := exists_nat_gt ((C2 + C3 + B') / (ν + γs))
    have hδ' : C2 + C3 + B' < (ν + γs) * δ := by rw [div_lt_iff₀ hpos] at hδ; linarith
    obtain ⟨n, -, x, hx, hlen, hF⟩ := hexp (δ + k0 + 1) 0
    have hzY : 2 ^ k1 * fam c s J0 P2 U2 n = fam c (k1 + s) (2 ^ k1 * J0) P2 U2 n :=
      fam_shift _ _ _ _ _ _ _
    rw [hzY] at hF
    have hJ' : 2 ^ k1 * J0 < 2 ^ (k1 + s) := by
      rw [pow_add]; exact Nat.mul_lt_mul_of_pos_left hJ0 (by positivity)
    set zY := fam c (k1 + s) (2 ^ k1 * J0) P2 U2 n with hzYdef
    have hhY : h zY = (k1 + s) + n * P2 + ℓ := by rw [h_fam hcpos hJ' hU2, hcb]
    have hhY' : h (fam c s J0 P2 U2 n) = s + n * P2 + ℓ := by rw [h_fam hcpos hJ0 hU2, hcb]
    have hhx : h (2 ^ k1 * x) = k1 + h x := h_two_pow_mul hx k1
    have hzl : ℓ ≤ h zY := by rw [hhY]; omega
    have hxl : ℓ ≤ h (2 ^ k1 * x) := by rw [hhx]; have := h_pos x; omega
    have hlen' : h (2 ^ k1 * x) + δ ≤ h zY := by omega
    -- top window of the family is `vs`
    have htop : win ℓ zY.testBit (h zY - ℓ) = vs := by
      funext t
      have ht := t.isLt
      simp only [win, hzYdef]
      rw [testBit_fam hJ' hP2 hU2, hhY, if_neg (by omega), if_neg (by omega), hcdef,
        testBit_ofBits]
      simp only [show k1 + s + n * P2 + ℓ - ℓ + ↑t - (k1 + s) - n * P2 = ↑t by omega,
        decide_eq_true ht, Bool.true_and, hvsN, dif_pos ht]
    -- lower bound for the family
    have hft := fam_tail (aPot d) Ga (abs_le_wnorm _) (n := n) hcpos hJ' hP2 hU2 0
    rw [hcs] at hft
    simp only [Nat.sub_zero, zero_add] at hft
    have hlow : (ν + γs) * h zY - C3 ≤ rowEnergy d zY := by
      rw [rowEnergy_pot hℓ d hcyc zY hzl, htop]
      have e1 := (abs_le.mp hft).1
      have h2 := (abs_le.mp (abs_le_wnorm (pot d.bh) (win ℓ zY.testBit 0))).2
      have h3 := (abs_le.mp (abs_le_wnorm (topConst d) vs)).1
      have hcast : (((h zY - ℓ + 1 : ℕ)) : ℝ) = h zY - ℓ + 1 := by
        rw [Nat.cast_add, Nat.cast_sub hzl]; simp
      rw [hcast] at e1
      have hν1 : -(|ν| * ℓ) ≤ ν * (-(ℓ : ℝ) + 1) := by
        have : |ν * (-(ℓ : ℝ) + 1)| ≤ |ν| * ℓ := by
          rw [abs_mul]
          apply mul_le_mul_of_nonneg_left _ (abs_nonneg _)
          have : (1 : ℝ) ≤ ℓ := by exact_mod_cast hℓ
          rw [abs_le]; constructor <;> linarith
        linarith [neg_abs_le (ν * (-(ℓ : ℝ) + 1))]
      have hcb' : ((h c : ℕ) : ℝ) = ℓ := by rw [hcb]
      rw [hγs]
      nlinarith
    have hup := hupper (2 ^ k1 * x) (by positivity) hxl
    have hlenr : ((h (2 ^ k1 * x) : ℕ) : ℝ) + δ ≤ h zY := by exact_mod_cast hlen'
    have : (ν + γs) * δ ≤ C2 + C3 + B' := by nlinarith
    linarith
  refine ⟨C2, fun y hy => ?_⟩
  have hz : 0 < 2 ^ k1 * y := by positivity
  have hzl : ℓ ≤ h (2 ^ k1 * y) := by rw [h_two_pow_mul hy]; have := h_pos y; omega
  have := hupper _ hz hzl
  have : (ν + γs) * (h (2 ^ k1 * y) : ℝ) ≤ 0 :=
    mul_nonpos_of_nonpos_of_nonneg hνγ (by positivity)
  linarith


/-! ## The link with the two-row energy -/

theorem T_two_mul (z : ℕ) : collatzT (2 * z) = z := by
  rw [collatzT_of_even (by omega)]; omega

theorem bit_two_mul (z : ℕ) (j : ℤ) :
    bit (2 * z) j = bit z (j - 1) := by
  unfold bit
  by_cases hj : 0 ≤ j
  · rw [if_pos hj]
    by_cases hj1 : 0 ≤ j - 1
    · rw [if_pos hj1]
      have : j.toNat = (j - 1).toNat + 1 := by omega
      rw [this, Nat.testBit_add_one]; congr 1; omega
    · rw [if_neg hj1]
      have : j.toNat = 0 := by omega
      rw [this, Nat.testBit_zero]; simp
  · rw [if_neg hj, if_neg (by omega)]

theorem carry_even {z : ℕ} (hz : z % 2 = 0) (j : ℤ) : carry z j = false := by
  unfold carry; rw [if_neg]; omega

theorem h_two_mul {z : ℕ} (hz : 0 < z) : h (2 * z) = h z + 1 := by
  have := h_two_pow_mul hz 1; simpa [add_comm] using this

theorem cell_two_mul {z : ℕ} (hz : 0 < z) (hz2 : z % 2 = 0) (j : ℤ) :
    cell (2 * z) j = (bit z (j - 1), bit z j, false, false,
      decide (j = 0), decide (j = ((h z + 1 : ℕ) : ℤ)), decide (j = (h z : ℤ))) := by
  unfold cell
  rw [T_two_mul, bit_two_mul, carry_even (by omega), carry_even hz2, h_two_mul hz]

theorem bit_of_nonneg (z : ℕ) (j : ℤ) (hj : 0 ≤ j) : bit z j = z.testBit j.toNat := by
  unfold bit; rw [if_pos hj]

theorem bit_of_neg (z : ℕ) (j : ℤ) (hj : j < 0) : bit z j = false := by
  unfold bit; rw [if_neg (by omega)]

def intPattern (r : ℕ) (w : Fin (2 * r + 2) → Bool) : Pattern r :=
  (false, false, fun k => (w ⟨k.val, by have := k.isLt; omega⟩,
    w ⟨k.val + 1, by have := k.isLt; omega⟩, false, false, false, false, false))

def topBit (ℓ : ℕ) (v : Fin ℓ → Bool) (e : ℤ) : Bool :=
  if h : 0 ≤ (ℓ : ℤ) + e ∧ (ℓ : ℤ) + e < ℓ then v ⟨((ℓ : ℤ) + e).toNat, by omega⟩ else false

def topPattern (r : ℕ) (v : Fin (2 * r + 2) → Bool) (dd : ℕ) : Pattern r :=
  (false, false, fun k => (topBit (2 * r + 2) v ((dd : ℤ) + (k : ℕ) - 2 * r - 1),
    topBit (2 * r + 2) v ((dd : ℤ) + (k : ℕ) - 2 * r), false, false, false,
    decide ((dd : ℤ) + (k : ℕ) - 2 * r = 1), decide ((dd : ℤ) + (k : ℕ) - 2 * r = 0)))

def botPattern (r : ℕ) (i : ℕ) : Pattern r :=
  (false, false, fun k => (false, false, false, false, decide ((i : ℤ) + (k : ℕ) - r = 0),
    false, false))

theorem colPattern_two_mul {r z : ℕ} (hz : 0 < z) (hz2 : z % 2 = 0) (i : ℕ) :
    colPattern r (2 * z) i = (false, false, fun k : Fin (2 * r + 1) =>
      (bit z ((i : ℤ) + (k : ℕ) - r - 1), bit z ((i : ℤ) + (k : ℕ) - r),
        false, false, decide ((i : ℤ) + (k : ℕ) - r = 0),
        decide ((i : ℤ) + (k : ℕ) - r = ((h z + 1 : ℕ) : ℤ)),
        decide ((i : ℤ) + (k : ℕ) - r = (h z : ℤ)))) := by
  unfold colPattern
  rw [T_two_mul]
  have h1 : decide (2 * z % 2 = 1) = false := by simp
  have h2 : decide (z % 2 = 1) = false := by simp; omega
  rw [h1, h2]
  congr 1; congr 1
  funext k
  rw [cell_two_mul hz hz2]

theorem bit_low {z : ℕ} (r : ℕ) (hz : 2 ^ (2 * r + 1) ∣ z) (j : ℤ) (hj : j < 2 * r + 1) :
    bit z j = false := by
  by_cases h0 : 0 ≤ j
  · rw [bit_of_nonneg _ _ h0]
    obtain ⟨y, rfl⟩ := hz
    rw [Nat.testBit_two_pow_mul]; simp; omega
  · exact bit_of_neg _ _ (by omega)

theorem colPattern_bot {r z : ℕ} (hz : 0 < z) (hdz : 2 ^ (2 * r + 1) ∣ z) (i : ℕ) (hi : i < r + 1) :
    colPattern r (2 * z) i = botPattern r i := by
  have hz2 : z % 2 = 0 := by
    obtain ⟨y, rfl⟩ := hdz; rw [pow_succ]; simp [Nat.mul_mod]
  have hzge : 2 * r + 2 ≤ h z := by
    obtain ⟨y, rfl⟩ := hdz
    have hy : 0 < y := by rcases Nat.eq_zero_or_pos y with h | h <;> simp_all
    rw [h_two_pow_mul hy]; have := h_pos y; omega
  rw [colPattern_two_mul hz hz2]
  unfold botPattern
  congr 1; congr 1; funext k
  have hk := k.isLt
  rw [bit_low r hdz _ (by omega), bit_low r hdz _ (by omega)]
  simp only [Prod.mk.injEq, true_and]
  constructor
  · simp; omega
  · simp; omega

theorem colPattern_int {r z : ℕ} (hz : 0 < z) (hdz : 2 ^ (2 * r + 1) ∣ z) (n : ℕ)
    (hn : n + (2 * r + 2) ≤ h z) :
    colPattern r (2 * z) (r + 1 + n) = intPattern r (win (2 * r + 2) z.testBit n) := by
  have hz2 : z % 2 = 0 := by
    obtain ⟨y, rfl⟩ := hdz; rw [pow_succ]; simp [Nat.mul_mod]
  rw [colPattern_two_mul hz hz2]
  unfold intPattern
  congr 1; congr 1; funext k
  have hk := k.isLt
  rw [bit_of_nonneg _ _ (by omega), bit_of_nonneg _ _ (by omega)]
  simp only [Prod.mk.injEq, win]
  refine ⟨by congr 1; omega, by congr 1; omega, trivial, trivial, ?_, ?_, ?_⟩
  · simp; omega
  · simp; omega
  · simp; omega

theorem bit_top_eq {z : ℕ} (ℓ : ℕ) (hℓ : ℓ ≤ h z) (e : ℤ) (he : -(ℓ : ℤ) ≤ e) :
    bit z ((h z : ℤ) + e) = topBit ℓ (win ℓ z.testBit (h z - ℓ)) e := by
  unfold topBit
  by_cases he0 : 0 ≤ e
  · rw [dif_neg (by omega), bit_of_nonneg _ _ (by omega)]
    exact testBit_of_h_le (by omega)
  · rw [dif_pos (by omega), bit_of_nonneg _ _ (by omega)]
    simp only [win]
    congr 1; omega

theorem colPattern_top {r z : ℕ} (hz : 0 < z) (hdz : 2 ^ (2 * r + 1) ∣ z) (dd : ℕ)
    (hzl : 2 * r + 2 ≤ h z) :
    colPattern r (2 * z) (r + 1 + (h z - (2 * r + 2) + 1 + dd)) =
      topPattern r (win (2 * r + 2) z.testBit (h z - (2 * r + 2))) dd := by
  have hz2 : z % 2 = 0 := by
    obtain ⟨y, rfl⟩ := hdz; rw [pow_succ]; simp [Nat.mul_mod]
  rw [colPattern_two_mul hz hz2]
  unfold topPattern
  congr 1; congr 1; funext k
  have hk := k.isLt
  have e1 : ((r + 1 + (h z - (2 * r + 2) + 1 + dd) : ℕ) : ℤ) + ((k : ℕ) : ℤ) - r - 1 =
      (h z : ℤ) + ((dd : ℤ) + (k : ℕ) - 2 * r - 1) := by push_cast [Nat.cast_sub hzl]; ring
  have e2 : ((r + 1 + (h z - (2 * r + 2) + 1 + dd) : ℕ) : ℤ) + ((k : ℕ) : ℤ) - r =
      (h z : ℤ) + ((dd : ℤ) + (k : ℕ) - 2 * r) := by push_cast [Nat.cast_sub hzl]; ring
  rw [e1, e2, bit_top_eq (2 * r + 2) hzl _ (by omega), bit_top_eq (2 * r + 2) hzl _ (by omega)]
  simp only [Prod.mk.injEq, true_and]
  refine ⟨?_, ?_, ?_⟩ <;> (simp; try omega)


noncomputable def rowData (r : ℕ) (a b : Pattern r → ℝ) : RowData (2 * r + 2) where
  ah := fun w => a (intPattern r w) + ((r : ℝ) + 1) * b (intPattern r w)
  bh := fun w => b (intPattern r w)
  At := fun v => ∑ dd ∈ range (2 * r + 5), (a (topPattern r v dd) + ((dd : ℝ) - r) * b (topPattern r v dd))
  Bt := fun v => ∑ dd ∈ range (2 * r + 5), b (topPattern r v dd)

noncomputable def botEnergy (r : ℕ) (a b : Pattern r → ℝ) : ℝ :=
  ∑ i ∈ range (r + 1), (a (botPattern r i) + (i : ℝ) * b (botPattern r i))

theorem energy_two_mul (r : ℕ) (a b : Pattern r → ℝ) {z : ℕ} (hz : 0 < z)
    (hdz : 2 ^ (2 * r + 1) ∣ z) :
    energy r a b (2 * z) = botEnergy r a b + rowEnergy (rowData r a b) z := by
  have hzl : 2 * r + 2 ≤ h z := by
    obtain ⟨y, rfl⟩ := hdz
    have hy : 0 < y := by rcases Nat.eq_zero_or_pos y with h | h <;> simp_all
    rw [h_two_pow_mul hy]; have := h_pos y; omega
  unfold energy
  rw [h_two_mul hz]
  rw [show h z + 1 + r + 4 = (r + 1) + ((h z - (2 * r + 2) + 1) + (2 * r + 5)) by omega]
  rw [Finset.sum_range_add _ (r + 1), Finset.sum_range_add _ (h z - (2 * r + 2) + 1) (2 * r + 5)]
  have hb1 : ∑ i ∈ range (r + 1), (a (colPattern r (2 * z) i) +
      (i : ℝ) * b (colPattern r (2 * z) i)) = botEnergy r a b := by
    unfold botEnergy
    apply Finset.sum_congr rfl; intro i hi
    rw [colPattern_bot hz hdz i (Finset.mem_range.mp hi)]
  have hb2 : ∑ x ∈ range (h z - (2 * r + 2) + 1),
      (a (colPattern r (2 * z) (r + 1 + x)) +
        ((r + 1 + x : ℕ) : ℝ) * b (colPattern r (2 * z) (r + 1 + x))) =
      ∑ n ∈ range (h z - (2 * r + 2) + 1),
        ((rowData r a b).ah (win (2 * r + 2) z.testBit n) +
          (n : ℝ) * (rowData r a b).bh (win (2 * r + 2) z.testBit n)) := by
    apply Finset.sum_congr rfl; intro n hn
    have hn' := Finset.mem_range.mp hn
    rw [colPattern_int hz hdz n (by omega)]
    simp only [rowData]; push_cast; ring
  have hb3 : ∑ x ∈ range (2 * r + 5),
      (a (colPattern r (2 * z) (r + 1 + (h z - (2 * r + 2) + 1 + x))) +
        ((r + 1 + (h z - (2 * r + 2) + 1 + x) : ℕ) : ℝ) *
          b (colPattern r (2 * z) (r + 1 + (h z - (2 * r + 2) + 1 + x)))) =
      (rowData r a b).At (win (2 * r + 2) z.testBit (h z - (2 * r + 2))) +
        (h z : ℝ) * (rowData r a b).Bt (win (2 * r + 2) z.testBit (h z - (2 * r + 2))) := by
    simp only [rowData]
    rw [Finset.mul_sum, ← Finset.sum_add_distrib]
    apply Finset.sum_congr rfl; intro dd hdd
    rw [colPattern_top hz hdz dd hzl]
    have : ((r + 1 + (h z - (2 * r + 2) + 1 + dd) : ℕ) : ℝ) = (h z : ℝ) + dd - r := by
      push_cast [Nat.cast_sub hzl]; ring
    rw [this]; ring
  rw [hb1, hb2, hb3]
  unfold rowEnergy
  ring

/-! ## Orbits -/

theorem iter_even (k x : ℕ) : ∀ j ≤ k, collatzT^[j] (2 ^ k * x) = 2 ^ (k - j) * x := by
  intro j
  induction j with
  | zero => intro _; simp
  | succ j ih =>
    intro hj
    rw [Function.iterate_succ_apply', ih (by omega)]
    rw [show k - j = (k - (j + 1)) + 1 by omega, pow_succ,
      show 2 ^ (k - (j + 1)) * 2 * x = 2 * (2 ^ (k - (j + 1)) * x) by ring, T_two_mul]

theorem iter_odd (m W : ℕ) (hW : 0 < W) :
    ∀ j ≤ m, collatzT^[j] (2 ^ m * W - 1) = 3 ^ j * 2 ^ (m - j) * W - 1 := by
  intro j
  induction j with
  | zero => intro _; simp
  | succ j ih =>
    intro hj
    rw [Function.iterate_succ_apply', ih (by omega)]
    set A := 3 ^ j * 2 ^ (m - (j + 1)) * W with hA
    have hA1 : 1 ≤ A := by
      have : 0 < 3 ^ j * 2 ^ (m - (j + 1)) * W := by positivity
      omega
    have e1 : 3 ^ j * 2 ^ (m - j) * W = 2 * A := by
      rw [hA, show m - j = (m - (j + 1)) + 1 by omega, pow_succ]; ring
    have e2 : 3 ^ (j + 1) * 2 ^ (m - (j + 1)) * W = 3 * A := by rw [hA, pow_succ]; ring
    rw [e1, e2, collatzT_of_odd (by omega)]
    omega

/-! ## The main theorem -/

theorem claim : statement := by
  intro r a b hyp
  obtain ⟨X, D, B, C, ⟨hX, hD, hlow⟩, ⟨hB, hC, hdec⟩⟩ := hyp
  set d := rowData r a b with hd
  have hE : ∀ y, 0 < y →
      energy r a b (2 ^ (2 * r + 2) * y) = botEnergy r a b + rowEnergy d (2 ^ (2 * r + 1) * y) := by
    intro y hy
    rw [show 2 ^ (2 * r + 2) * y = 2 * (2 ^ (2 * r + 1) * y) by ring]
    exact energy_two_mul r a b (by positivity) (Dvd.intro y rfl)
  have H1 : ∀ y, X ≤ y → -(D + botEnergy r a b) ≤ rowEnergy d (2 ^ (2 * r + 1) * y) := by
    intro y hy
    have := hlow (2 ^ (2 * r + 2) * y) (le_trans hy (Nat.le_mul_of_pos_left _ (by positivity)))
    rw [hE y (by omega)] at this; linarith
  have H2 : ExpandLaw d (2 * r + 1) (2 * r + 2) X (B + C) := by
    intro Y W t hY hW hx
    set k0 := 2 * r + 2 with hk0
    have hWpos : 0 < W := by
      rcases Nat.eq_zero_or_pos W with h | h
      · rw [h] at hW; simp at hW
      · exact h
    set x' := 2 ^ (2 * t) * W - 1 with hx'
    have hx'pos : 0 < x' := by omega
    set M := 2 * t + k0 with hM
    have hx0 : collatzT^[k0] (2 ^ k0 * x') = x' := by
      rw [iter_even k0 x' k0 le_rfl]; simp
    have horb : ∀ j, j ≤ M → x' ≤ collatzT^[j] (2 ^ k0 * x') := by
      intro j hj
      by_cases hjk : j ≤ k0
      · rw [iter_even k0 x' j hjk]
        exact Nat.le_mul_of_pos_left _ (by positivity)
      · obtain ⟨j', rfl⟩ : ∃ j', j = j' + k0 := ⟨j - k0, by omega⟩
        rw [Function.iterate_add_apply, hx0, hx', iter_odd (2 * t) W hWpos j' (by omega)]
        have h1 : 2 ^ (2 * t) ≤ 3 ^ j' * 2 ^ (2 * t - j') := by
          calc 2 ^ (2 * t) = 2 ^ j' * 2 ^ (2 * t - j') := by
                rw [← pow_add]; congr 1; omega
            _ ≤ 3 ^ j' * 2 ^ (2 * t - j') :=
                Nat.mul_le_mul_right _ (Nat.pow_le_pow_left (by norm_num) _)
        have := Nat.mul_le_mul_right W h1
        omega
    have hend : collatzT^[M] (2 ^ k0 * x') = 2 ^ k0 * Y := by
      rw [hM, Function.iterate_add_apply, hx0, hx', iter_odd (2 * t) W hWpos (2 * t) le_rfl]
      simp only [Nat.sub_self, pow_zero, mul_one]
      omega
    have hdecM := hdec M (by omega) (2 ^ k0 * x') (by positivity)
      (fun j hj => le_trans (by omega) (horb j hj))
    rw [hend, hE Y hY, hE x' hx'pos] at hdecM
    have hsum : ∑ j ∈ (range M).filter (fun j => collatzT^[j] (2 ^ k0 * x') % 2 = 1),
        1 / (collatzT^[j] (2 ^ k0 * x') : ℝ) ≤ 1 := by
      have hx'r : (0 : ℝ) < x' := by exact_mod_cast hx'pos
      calc _ ≤ ∑ j ∈ range M, 1 / (collatzT^[j] (2 ^ k0 * x') : ℝ) :=
            Finset.sum_le_sum_of_subset_of_nonneg (Finset.filter_subset _ _)
              (fun j _ _ => by positivity)
        _ ≤ ∑ j ∈ range M, 1 / (x' : ℝ) := by
            apply Finset.sum_le_sum; intro j hj
            apply one_div_le_one_div_of_le hx'r
            exact_mod_cast horb j (by have := Finset.mem_range.mp hj; omega)
        _ = M * (1 / (x' : ℝ)) := by simp
        _ ≤ 1 := by
            rw [mul_one_div, div_le_one hx'r]
            exact_mod_cast (by omega : M ≤ x')
    have : C * ∑ j ∈ (range M).filter (fun j => collatzT^[j] (2 ^ k0 * x') % 2 = 1),
        1 / (collatzT^[j] (2 ^ k0 * x') : ℝ) ≤ C := by
      calc _ ≤ C * 1 := mul_le_mul_of_nonneg_left hsum hC
        _ = C := mul_one C
    linarith
  obtain ⟨K0, hK0⟩ := rowEnergy_bounded (ℓ := 2 * r + 2) (by omega) d (2 * r + 1) (2 * r + 2)
    (by omega) X (D + botEnergy r a b) (B + C) H1 H2
  set S0 := ∑ y ∈ range X, |energy r a b y| with hS0
  have hS0nn : 0 ≤ S0 := Finset.sum_nonneg (fun _ _ => abs_nonneg _)
  refine ⟨S0 + |botEnergy r a b| + |K0| + |B| + D, fun x hx => ?_⟩
  by_cases hxX : X ≤ x
  · have hup : energy r a b x ≤ botEnergy r a b + K0 + B := by
      have h1 := hdec (2 * r + 2) (by omega) (2 ^ (2 * r + 2) * x) (by positivity) (fun j hj => by
        rw [iter_even _ x j hj]
        exact le_trans hxX (Nat.le_mul_of_pos_left _ (by positivity)))
      rw [iter_even _ x _ le_rfl, Nat.sub_self, pow_zero, one_mul, hE x hx] at h1
      have hempty : (range (2 * r + 2)).filter
          (fun j => collatzT^[j] (2 ^ (2 * r + 2) * x) % 2 = 1) = ∅ := by
        apply Finset.filter_false_of_mem
        intro j hj
        rw [iter_even _ x j (by have := Finset.mem_range.mp hj; omega)]
        have hj' := Finset.mem_range.mp hj
        rw [show 2 * r + 2 - j = (2 * r + 2 - j - 1) + 1 by omega, pow_succ]
        simp [Nat.mul_mod, Nat.mul_assoc]
      rw [hempty, Finset.sum_empty, mul_zero, add_zero] at h1
      have := hK0 x hx
      linarith
    have hlo := hlow x hxX
    rw [abs_le]; constructor
    · have := abs_nonneg (botEnergy r a b); have := abs_nonneg K0; have := abs_nonneg B; linarith
    · have := le_abs_self (botEnergy r a b); have := le_abs_self K0; have := le_abs_self B; linarith
  · push Not at hxX
    have : |energy r a b x| ≤ S0 :=
      Finset.single_le_sum (f := fun y => |energy r a b y|)
        (fun _ _ => abs_nonneg _) (Finset.mem_range.mpr hxX)
    have := abs_nonneg (botEnergy r a b); have := abs_nonneg K0; have := abs_nonneg B
    linarith

end Collatz.L786
