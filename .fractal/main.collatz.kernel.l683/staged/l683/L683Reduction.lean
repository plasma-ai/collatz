/-
75.1 CONVERGE scratch — the L683 reduction skeleton.

Goal: machine-check that O3 (the Garcia--Tal window bound GT(6)) is the ONLY
gap, by proving `GT6Dyadic → GarciaTalFloor` with no other hypothesis.

Plain `namespace Collatz`, scratch only, imports Core + Mathlib only.
No claim-surface name appears anywhere: these are vocabulary-landing
declarations, never a claim surface.

WARNING for any future reader: `GT6Dyadic` is a HYPOTHESIS, not a theorem. It
is dossier obligation O3 — the Garcia--Tal window estimate — and it is NOT
proved here or anywhere in this tree. `garciaTalFloor_of_gt6` is a conditional
reduction and asserts nothing about the Collatz conjecture.
-/
import Collatz.Core
import Mathlib.Analysis.SpecificLimits.Normed
import Mathlib.Topology.Algebra.InfiniteSum.Real
import Mathlib.Order.Filter.AtTopBot.Basic
import Mathlib.Data.Nat.Log

namespace Collatz

/-! ## Vocabulary (the dossier's §1.1 rendering) -/

/-- The actual shortcut-`T` orbit of `n` tends to infinity. -/
def TOrbitDiverges (n : ℕ) : Prop :=
  Filter.Tendsto (fun k => collatzT^[k] n) Filter.atTop Filter.atTop

/-- Times at which the actual shortcut-`T` orbit point is odd. -/
def OddTOrbitTime (n : ℕ) :=
  {k : ℕ // Odd (collatzT^[k] n)}

/-- The reciprocal attached to the `k`-th actual shortcut-`T` iterate. -/
noncomputable def tOrbitReciprocal (n k : ℕ) : ℝ :=
  ((collatzT^[k] n : ℕ) : ℝ)⁻¹

/-- Synchronized collision: the same iterate of both inputs is equal. -/
def SynchronouslyCollides (f : ℕ → ℕ) (a b : ℕ) : Prop :=
  ∃ r : ℕ, f^[r] a = f^[r] b

/-- Filed positive content of L683, in the filed order. -/
def GarciaTalFloor : Prop :=
  ∀ n : ℕ, 1 ≤ n → TOrbitDiverges n →
    Summable (fun k : OddTOrbitTime n => tOrbitReciprocal n k.1) ∧
    Summable (tOrbitReciprocal n)

/-! ## Positivity and injectivity (dossier O6 / O2) -/

theorem collatzT_pos {n : ℕ} (hn : 1 ≤ n) : 1 ≤ collatzT n := by
  rw [collatzT]
  split_ifs with heven
  · omega
  · omega

theorem collatzT_iterate_pos {n k : ℕ} (hn : 1 ≤ n) : 1 ≤ collatzT^[k] n := by
  induction k generalizing n with
  | zero => simpa
  | succ k ih =>
      rw [Function.iterate_succ_apply]
      exact ih (collatzT_pos hn)

theorem orbit_injective_of_tendsto_atTop (f : ℕ → ℕ) (n : ℕ)
    (hdiv : Filter.Tendsto (fun k => f^[k] n) Filter.atTop Filter.atTop) :
    Function.Injective (fun k => f^[k] n) := by
  intro i j heq
  by_contra hij
  have no_repeat_forward : ∀ {a b : ℕ}, a < b → f^[a] n ≠ f^[b] n := by
    intro a b hab hab_eq
    let p := b - a
    have hp_pos : 1 ≤ p := by
      dsimp [p]
      omega
    have hp_fix : f^[p] (f^[a] n) = f^[a] n := by
      rw [← Function.iterate_add_apply]
      have hpa : p + a = b := by
        dsimp [p]
        omega
      rw [hpa, hab_eq]
    have hp_mul_fix : ∀ q : ℕ, f^[p * q] (f^[a] n) = f^[a] n := by
      intro q
      induction q with
      | zero => simp
      | succ q ih => rw [Nat.mul_succ, Function.iterate_add_apply, hp_fix, ih]
    rw [Filter.tendsto_atTop_atTop] at hdiv
    obtain ⟨N, hN⟩ := hdiv (f^[a] n + 1)
    have hq_le : N + 1 ≤ p * (N + 1) := by
      have := Nat.mul_le_mul_right (N + 1) hp_pos
      simpa using this
    have hlarge : N ≤ p * (N + 1) + a := by omega
    have hbound := hN (p * (N + 1) + a) hlarge
    rw [Function.iterate_add_apply, hp_mul_fix (N + 1)] at hbound
    omega
  rcases lt_or_gt_of_ne hij with hij' | hji'
  · exact (no_repeat_forward hij' heq).elim
  · exact (no_repeat_forward hji' heq.symm).elim

/-- The orbit value set of a divergent start is synchronized-collision-free.
This is the ONLY property of the value set the window bound consumes; it
replaces the import record's complete-transversal embedding entirely. -/
theorem orbitRange_pairwise_collisionFree (f : ℕ → ℕ) (n : ℕ)
    (hinj : Function.Injective (fun k => f^[k] n)) :
    (Set.range fun k => f^[k] n).Pairwise
      (fun x y => ¬ SynchronouslyCollides f x y) := by
  rintro x ⟨i, rfl⟩ y ⟨j, rfl⟩ hxy ⟨r, hr⟩
  have htimes : f^[r + i] n = f^[r + j] n := by
    simpa only [Function.iterate_add_apply] using hr
  exact hxy (by rw [Nat.add_left_cancel (hinj htimes)])

/-! ## The dyadic majorant (dossier O4, the corpus B1 leg's exact rational form) -/

/-- `2(j+1)((39/40)^j + 3(399/400)^j)` — the block majorant certified by the
canonical B1 evidence leg, with `39/40 ≥ 2^(-1/20)` and `399/400 ≥ 2^(-1/200)`
the two rational over-approximations it prints. -/
noncomputable def gtMajorant (j : ℕ) : ℝ :=
  2 * (j + 1) * ((39 / 40 : ℝ) ^ j + 3 * (399 / 400 : ℝ) ^ j)

theorem gtMajorant_nonneg (j : ℕ) : 0 ≤ gtMajorant j := by
  have h1 : (0:ℝ) ≤ (39 / 40 : ℝ) ^ j := by positivity
  have h2 : (0:ℝ) ≤ (399 / 400 : ℝ) ^ j := by positivity
  unfold gtMajorant
  positivity

/-- The full majorant: the pre-threshold blocks `j < 29` are paid by
distinctness alone (each contributes at most `1`), the rest by `gtMajorant`. -/
noncomputable def dyadicMajorant (j : ℕ) : ℝ :=
  (if j < 29 then 1 else 0) + gtMajorant j

theorem dyadicMajorant_nonneg (j : ℕ) : 0 ≤ dyadicMajorant j := by
  unfold dyadicMajorant
  have := gtMajorant_nonneg j
  split_ifs <;> linarith

theorem summable_gtMajorant : Summable gtMajorant := by
  have key : ∀ r : ℝ, 0 ≤ r → r < 1 → Summable (fun j : ℕ => ((j : ℝ) + 1) * r ^ j) := by
    intro r hr0 hr1
    have h1 : Summable (fun j : ℕ => (j : ℝ) ^ 1 * r ^ j) :=
      summable_pow_mul_geometric_of_norm_lt_one 1 (by rwa [Real.norm_eq_abs, abs_of_nonneg hr0])
    have h2 : Summable (fun j : ℕ => r ^ j) := summable_geometric_of_lt_one hr0 hr1
    have := h1.add h2
    refine this.congr fun j => ?_
    ring
  have ha : Summable (fun j : ℕ => ((j : ℝ) + 1) * (39 / 40 : ℝ) ^ j) := by
    refine key _ (by norm_num) (by norm_num)
  have hb : Summable (fun j : ℕ => ((j : ℝ) + 1) * (399 / 400 : ℝ) ^ j) := by
    refine key _ (by norm_num) (by norm_num)
  have := (ha.mul_left 2).add (hb.mul_left 6)
  refine this.congr fun j => ?_
  unfold gtMajorant
  ring

theorem summable_dyadicMajorant : Summable dyadicMajorant := by
  have hfin : Summable (fun j : ℕ => if j < 29 then (1:ℝ) else 0) := by
    refine summable_of_ne_finset_zero (s := Finset.range 29) fun j hj => ?_
    simp only [Finset.mem_range] at hj
    simp [hj]
  exact hfin.add summable_gtMajorant

/-- The bound `C` every finite partial sum of the reciprocal series obeys. -/
noncomputable def floorBound : ℝ := ∑' j : ℕ, dyadicMajorant j

/-! ## GT(6), in the dyadic shape the summation consumes -/

/-- The Garcia--Tal window estimate GT(6), specialized to dyadic windows
`[2^j, 2^(j+1))` and stated over synchronized-collision-free sets — which is
all its proof (Fundamental Lemma 3's contrapositive) consumes. This is the sole
hypothesis of `garciaTalFloor_of_gt6` below: it is dossier obligation O3, and
nothing else in the composition remains unproved. -/
def GT6Dyadic : Prop :=
  ∀ S : Set ℕ, S.Pairwise (fun x y => ¬ SynchronouslyCollides collatzT x y) →
    ∀ j : ℕ, 29 ≤ j → ∀ F : Finset ℕ, ↑F ⊆ S →
      (∀ x ∈ F, 2 ^ j ≤ x ∧ x < 2 ^ (j + 1)) →
      (F.card : ℝ) ≤ 2 ^ j * gtMajorant j

/-! ## The block estimates -/

/-- Every reciprocal in the dyadic block `[2^j, 2^(j+1))` is at most `2^(-j)`. -/
theorem blockSum_le_card (F : Finset ℕ) (j : ℕ)
    (hF : ∀ x ∈ F, 2 ^ j ≤ x ∧ x < 2 ^ (j + 1)) :
    ∑ x ∈ F, ((x : ℝ))⁻¹ ≤ (F.card : ℝ) * ((2:ℝ) ^ j)⁻¹ := by
  have hterm : ∀ x ∈ F, ((x : ℝ))⁻¹ ≤ ((2:ℝ) ^ j)⁻¹ := by
    intro x hx
    have hxl : (2:ℕ) ^ j ≤ x := (hF x hx).1
    have hxl' : ((2:ℝ) ^ j) ≤ (x : ℝ) := by exact_mod_cast hxl
    have hpos : (0:ℝ) < (2:ℝ) ^ j := by positivity
    gcongr
  calc ∑ x ∈ F, ((x : ℝ))⁻¹ ≤ F.card • ((2:ℝ) ^ j)⁻¹ :=
        Finset.sum_le_card_nsmul F _ _ hterm
    _ = (F.card : ℝ) * ((2:ℝ) ^ j)⁻¹ := by simp [nsmul_eq_mul]

/-- The pre-threshold blocks: a block holds at most `2^j` distinct integers. -/
theorem card_le_two_pow (F : Finset ℕ) (j : ℕ)
    (hF : ∀ x ∈ F, 2 ^ j ≤ x ∧ x < 2 ^ (j + 1)) :
    (F.card : ℝ) ≤ (2:ℝ) ^ j := by
  have hsub : F ⊆ Finset.Ico (2 ^ j) (2 ^ (j + 1)) := by
    intro x hx
    exact Finset.mem_Ico.2 (hF x hx)
  have hcard := Finset.card_le_card hsub
  rw [Nat.card_Ico] at hcard
  have : (F.card : ℝ) ≤ ((2 ^ (j + 1) - 2 ^ j : ℕ) : ℝ) := by exact_mod_cast hcard
  have heq : (2 ^ (j + 1) - 2 ^ j : ℕ) = 2 ^ j := by
    have : (2:ℕ) ^ (j + 1) = 2 * 2 ^ j := by ring
    omega
  rw [heq] at this
  simpa using this

/-! ## The reduction: GT(6) is the only remaining gap -/

/-- Every finite partial sum of the actual-time reciprocal series of a
divergent positive orbit is bounded by `floorBound`, given GT(6). -/
theorem finiteSum_le_floorBound (hGT : GT6Dyadic) {n : ℕ} (hn : 1 ≤ n)
    (hdiv : TOrbitDiverges n) (G : Finset ℕ) :
    ∑ k ∈ G, tOrbitReciprocal n k ≤ floorBound := by
  classical
  have hinj : Function.Injective (fun k => collatzT^[k] n) :=
    orbit_injective_of_tendsto_atTop collatzT n hdiv
  have hpos : ∀ k, 1 ≤ collatzT^[k] n := fun _ => collatzT_iterate_pos hn
  have hfree := orbitRange_pairwise_collisionFree collatzT n hinj
  have hmaps : ∀ k ∈ G, Nat.log 2 (collatzT^[k] n) ∈
      Finset.range (G.sup (fun k => Nat.log 2 (collatzT^[k] n)) + 1) := by
    intro k hk
    exact Finset.mem_range.2 (Nat.lt_succ_of_le
      (Finset.le_sup (f := fun k => Nat.log 2 (collatzT^[k] n)) hk))
  have hfiber : ∀ j ∈ Finset.range (G.sup (fun k => Nat.log 2 (collatzT^[k] n)) + 1),
      ∑ k ∈ G with Nat.log 2 (collatzT^[k] n) = j, tOrbitReciprocal n k
        ≤ dyadicMajorant j := by
    intro j _
    set Gj := G.filter (fun k => Nat.log 2 (collatzT^[k] n) = j) with hGj
    set Fj := Gj.image (fun k => collatzT^[k] n) with hFj
    have hbounds : ∀ x ∈ Fj, 2 ^ j ≤ x ∧ x < 2 ^ (j + 1) := by
      intro x hx
      obtain ⟨k, hk, rfl⟩ := Finset.mem_image.1 hx
      have hkj : Nat.log 2 (collatzT^[k] n) = j := (Finset.mem_filter.1 hk).2
      have hne : collatzT^[k] n ≠ 0 := by have := hpos k; omega
      refine ⟨?_, ?_⟩
      · have h := Nat.pow_log_le_self 2 hne
        rwa [hkj] at h
      · have h := Nat.lt_pow_succ_log_self (b := 2) (by norm_num) (collatzT^[k] n)
        rwa [hkj] at h
    have hsumeq : ∑ k ∈ Gj, tOrbitReciprocal n k = ∑ x ∈ Fj, ((x : ℝ))⁻¹ := by
      rw [hFj, Finset.sum_image (Set.injOn_of_injective hinj)]
      rfl
    have hinvpos : (0:ℝ) < (2:ℝ) ^ j := by positivity
    have hcard : (Fj.card : ℝ) ≤ 2 ^ j * dyadicMajorant j := by
      by_cases hj : 29 ≤ j
      · have hsub : ↑Fj ⊆ Set.range (fun k => collatzT^[k] n) := by
          intro x hx
          have hx' : x ∈ Fj := hx
          rw [hFj, Finset.mem_image] at hx'
          obtain ⟨k, _, rfl⟩ := hx'
          exact ⟨k, rfl⟩
        have := hGT _ hfree j hj Fj hsub hbounds
        have hmaj : gtMajorant j ≤ dyadicMajorant j := by
          unfold dyadicMajorant
          have : ¬ j < 29 := by omega
          simp [this]
        nlinarith [gtMajorant_nonneg j, hinvpos]
      · have hcd := card_le_two_pow Fj j hbounds
        have hone : (1:ℝ) ≤ dyadicMajorant j := by
          unfold dyadicMajorant
          have hlt : j < 29 := by omega
          have := gtMajorant_nonneg j
          simp only [hlt, if_true]
          linarith
        nlinarith [hinvpos]
    calc ∑ k ∈ Gj, tOrbitReciprocal n k = ∑ x ∈ Fj, ((x : ℝ))⁻¹ := hsumeq
      _ ≤ (Fj.card : ℝ) * ((2:ℝ) ^ j)⁻¹ := blockSum_le_card Fj j hbounds
      _ ≤ (2 ^ j * dyadicMajorant j) * ((2:ℝ) ^ j)⁻¹ := by
          exact mul_le_mul_of_nonneg_right hcard (le_of_lt (inv_pos.2 hinvpos))
      _ = dyadicMajorant j := by field_simp
  calc ∑ k ∈ G, tOrbitReciprocal n k
      = ∑ j ∈ Finset.range (G.sup (fun k => Nat.log 2 (collatzT^[k] n)) + 1),
          ∑ k ∈ G with Nat.log 2 (collatzT^[k] n) = j, tOrbitReciprocal n k :=
        (Finset.sum_fiberwise_of_maps_to hmaps _).symm
    _ ≤ ∑ j ∈ Finset.range (G.sup (fun k => Nat.log 2 (collatzT^[k] n)) + 1),
          dyadicMajorant j := Finset.sum_le_sum hfiber
    _ ≤ floorBound :=
        summable_dyadicMajorant.sum_le_tsum _ (fun j _ => dyadicMajorant_nonneg j)

/-- **The reduction.** The filed L683 statement follows from GT(6) alone: every
other component of the import record's composition — the divergence normal
form, positivity, time-injectivity, synchronized-collision-freedom of the orbit
value set, the dyadic summation with its pre-threshold blocks paid, and the
odd-point subseries extraction — is proved here over `Collatz.Core` + Mathlib,
with no other claim's vocabulary and no axiom beyond Mathlib's. -/
theorem garciaTalFloor_of_gt6 (hGT : GT6Dyadic) : GarciaTalFloor := by
  intro n hn hdiv
  have hnonneg : (0 : ℕ → ℝ) ≤ tOrbitReciprocal n := by
    intro k
    simp only [Pi.zero_apply, tOrbitReciprocal]
    positivity
  have hsum : Summable (tOrbitReciprocal n) :=
    summable_of_sum_le hnonneg fun G => finiteSum_le_floorBound hGT hn hdiv G
  exact ⟨hsum.subtype (fun k => Odd (collatzT^[k] n)), hsum⟩

#print axioms garciaTalFloor_of_gt6

end Collatz
