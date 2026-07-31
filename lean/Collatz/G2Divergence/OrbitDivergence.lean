/-
Unboundedness and divergence of an actual orbit are the same thing.

Scratch candidate for iteration 70.5 (CONVERGE seat).  Plain `Collatz`
namespace: interface vocabulary, no claim surface.  The filed divergence
chapters say "divergent positive T-orbit" and identify divergence with
unboundedness in prose (the live L325(a) row: "a positive T-orbit is
unbounded iff x_k -> infinity").  The kernel modules render divergence as
`Filter.Tendsto ... atTop`, which is a priori the stronger hypothesis.  This
module proves the two renderings agree, for iterates of any `f : ℕ → ℕ`, so
no fidelity gap remains between the filed word and the kernel hypothesis.
-/
import Collatz.G2Divergence.OddPointExtraction

namespace Collatz

/-! ## A repeated orbit value bounds the whole orbit -/

/-- Past a repeat, the orbit is periodic with the repeat's period. -/
theorem iterate_periodic_of_repeat (f : ℕ → ℕ) (n : ℕ) {a b : ℕ}
    (hab : a < b) (heq : f^[a] n = f^[b] n) {j : ℕ} (hj : a ≤ j) :
    f^[j + (b - a)] n = f^[j] n := by
  obtain ⟨m, rfl⟩ : ∃ m : ℕ, j = a + m := ⟨j - a, by omega⟩
  have hsplit : a + m + (b - a) = m + b := by omega
  calc
    f^[a + m + (b - a)] n = f^[m + b] n := by rw [hsplit]
    _ = f^[m] (f^[b] n) := Function.iterate_add_apply f m b n
    _ = f^[m] (f^[a] n) := by rw [heq]
    _ = f^[m + a] n := (Function.iterate_add_apply f m a n).symm
    _ = f^[a + m] n := by rw [Nat.add_comm]

/-- Every orbit value of a repeating orbit already occurs before the repeat's
right endpoint. -/
theorem exists_lt_iterate_eq_of_repeat (f : ℕ → ℕ) (n : ℕ) {a b : ℕ}
    (hab : a < b) (heq : f^[a] n = f^[b] n) :
    ∀ k : ℕ, ∃ k' : ℕ, k' < b ∧ f^[k] n = f^[k'] n := by
  intro k
  induction k using Nat.strong_induction_on with
  | _ k ih =>
      by_cases hk : k < b
      · exact ⟨k, hk, rfl⟩
      · have hkb : b ≤ k := by omega
        have hstep : f^[k - (b - a) + (b - a)] n = f^[k - (b - a)] n :=
          iterate_periodic_of_repeat f n hab heq (by omega)
        have hkk : k - (b - a) + (b - a) = k := by omega
        rw [hkk] at hstep
        obtain ⟨k', hk', hval⟩ := ih (k - (b - a)) (by omega)
        exact ⟨k', hk', hstep.trans hval⟩

/-- A repeated value makes the orbit bounded. -/
theorem orbit_bddAbove_of_repeat (f : ℕ → ℕ) (n : ℕ) {a b : ℕ}
    (hab : a < b) (heq : f^[a] n = f^[b] n) :
    ∃ B : ℕ, ∀ k : ℕ, f^[k] n ≤ B := by
  refine ⟨(Finset.range b).sup (fun k => f^[k] n), fun k => ?_⟩
  obtain ⟨k', hk', hval⟩ := exists_lt_iterate_eq_of_repeat f n hab heq k
  rw [hval]
  exact Finset.le_sup (f := fun k => f^[k] n) (Finset.mem_range.mpr hk')

/-! ## Unbounded orbits diverge -/

/-- An orbit that exceeds every bound tends to infinity: otherwise it returns
below a fixed level infinitely often, repeats a value there, and is bounded
by the previous lemma. -/
theorem tendsto_atTop_of_unbounded (f : ℕ → ℕ) (n : ℕ)
    (hub : ∀ B : ℕ, ∃ k : ℕ, B < f^[k] n) :
    Filter.Tendsto (fun k => f^[k] n) Filter.atTop Filter.atTop := by
  by_contra hnot
  rw [Filter.tendsto_atTop_atTop] at hnot
  push Not at hnot
  obtain ⟨b, hb⟩ := hnot
  -- the times at which the orbit sits below `b`
  set S : Set ℕ := {k : ℕ | f^[k] n < b} with hS
  have hSinf : S.Infinite := by
    apply Set.infinite_of_not_bddAbove
    rw [not_bddAbove_iff]
    intro x
    obtain ⟨k, hxk, hkb⟩ := hb (x + 1)
    exact ⟨k, by simpa [hS] using hkb, by omega⟩
  obtain ⟨i, hi, j, hj, hij, hval⟩ :=
    hSinf.exists_ne_map_eq_of_mapsTo
      (f := fun k => f^[k] n) (t := Set.Iio b)
      (fun k hk => by simpa [hS] using hk) (Set.finite_Iio b)
  rcases lt_or_gt_of_ne hij with h | h
  · obtain ⟨B, hB⟩ := orbit_bddAbove_of_repeat f n h hval
    obtain ⟨k, hk⟩ := hub B
    exact absurd (hB k) (by omega)
  · obtain ⟨B, hB⟩ := orbit_bddAbove_of_repeat f n h hval.symm
    obtain ⟨k, hk⟩ := hub B
    exact absurd (hB k) (by omega)

/-- A divergent orbit is unbounded. -/
theorem unbounded_of_tendsto_atTop (f : ℕ → ℕ) (n : ℕ)
    (hdiv : Filter.Tendsto (fun k => f^[k] n) Filter.atTop Filter.atTop)
    (B : ℕ) :
    ∃ k : ℕ, B < f^[k] n := by
  rw [Filter.tendsto_atTop_atTop] at hdiv
  obtain ⟨N, hN⟩ := hdiv (B + 1)
  exact ⟨N, by have := hN N le_rfl; omega⟩

/-- **The two readings of "divergent orbit" agree**, for iterates of any
`f : ℕ → ℕ`: tending to infinity is exactly unboundedness. -/
theorem tendsto_atTop_iff_unbounded (f : ℕ → ℕ) (n : ℕ) :
    Filter.Tendsto (fun k => f^[k] n) Filter.atTop Filter.atTop ↔
      ∀ B : ℕ, ∃ k : ℕ, B < f^[k] n :=
  ⟨unbounded_of_tendsto_atTop f n, tendsto_atTop_of_unbounded f n⟩

/-- The shortcut-`T` specialization: the filed word "divergent" and the
kernel hypothesis `TOrbitDiverges` are interchangeable. -/
theorem TOrbitDiverges_iff_unbounded (n : ℕ) :
    TOrbitDiverges n ↔ ∀ B : ℕ, ∃ k : ℕ, B < collatzT^[k] n :=
  tendsto_atTop_iff_unbounded collatzT n

/-- Contrapositive form used by the filed L325(a) sentence: a bounded orbit
repeats, and a non-repeating (injective) orbit is divergent. -/
theorem TOrbitDiverges_of_injective {n : ℕ}
    (hinj : Function.Injective (fun k => collatzT^[k] n)) :
    TOrbitDiverges n := by
  rw [TOrbitDiverges_iff_unbounded]
  intro B
  by_contra hbound
  push Not at hbound
  have hmaps :
      Set.MapsTo (fun k => collatzT^[k] n) Set.univ (Set.Iic B) := by
    intro k _
    exact hbound k
  obtain ⟨i, _, j, _, hij, hval⟩ :=
    Set.infinite_univ.exists_ne_map_eq_of_mapsTo hmaps (Set.finite_Iic B)
  exact hij (hinj hval)

end Collatz
