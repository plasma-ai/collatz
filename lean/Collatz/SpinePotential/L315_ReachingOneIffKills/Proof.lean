/-
Collatz/SpinePotential/L315_ReachingOneIffKills/Proof.lean -- the
kernel proof of claim L315 (the reaching-one iff). The wiki claim is
OPEN pending promotion: `claim` below proves the equivalence between
the charter conjecture and the three kills; it asserts NONE of the
four component targets (the conjecture, G0, G1, G2'), which all
remain open.

The two orbit atoms the assembly needs live here, inside this
claim's namespace:

* D4, the cycle through 1 (`collatzT_iterate_one`): the forward
  `T`-orbit of 1 is `1, 2, 1, 2, ...`, so an orbit that hits 1 is
  trapped in the trivial cycle -- this turns "every orbit reaches 1"
  into both forward kills at once.
* D5, the orbit pigeonhole dichotomy (`orbit_tendsto_or_periodic`,
  map-generic over `f : ℕ → ℕ`): every ℕ-orbit either tends to
  infinity or contains a periodic point -- a non-divergent orbit
  undercuts some bound infinitely often, and finitely many values
  below it force a repeat. This is the backward direction's engine.

The assembly composes them with the L25 charter<->shortcut bridges
(`Collatz.L25.reachesOne_T_of_C`,
`Collatz.L25.collatzConjectureT_implies_C`) and the horn partition
(`Collatz.L527.h1_iff_not_h2`): divergence factors through the
repaired horns (`noDivergentOrbit_iff_kills`), so the three kills
exactly exhaust the charter conjecture's failure modes. No
amortization apparatus is consumed anywhere -- the equivalence layer
is anchor-free.
-/
import Collatz.SpinePotential.L315_ReachingOneIffKills.Statement
import Collatz.SpinePotential.L527_G1TowerKill.Proof
import Collatz.SpinePotential.L25_ReachingOneEquivalence.Proof
import Mathlib.Order.Filter.AtTopBot.Basic
import Mathlib.Data.Set.Finite.Basic
import Mathlib.Data.Set.Finite.Lattice

namespace Collatz.L315

/-! ### Positivity plumbing for the T-orbit -/

/-- Orbit form of `Collatz.L25.collatzT_pos`: positivity persists
along the `T`-orbit. -/
theorem collatzT_iterate_pos {n : ℕ} (hn : 1 ≤ n) (k : ℕ) :
    1 ≤ collatzT^[k] n := by
  induction k with
  | zero => simpa using hn
  | succ k ih =>
      rw [Function.iterate_succ_apply']
      exact L25.collatzT_pos ih

/-! ### D4: the cycle through 1 -/

/-- **D4 (kernel-proved):** the forward `T`-orbit of 1 is
`1, 2, 1, 2, ...` -- every iterate is 1 or 2. -/
theorem collatzT_iterate_one (i : ℕ) :
    collatzT^[i] 1 = 1 ∨ collatzT^[i] 1 = 2 := by
  induction i with
  | zero => exact Or.inl rfl
  | succ i ih =>
      rw [Function.iterate_succ_apply']
      rcases ih with h | h
      · rw [h]; right; decide
      · rw [h]; left; decide

/-- D4, orbit-tail form: past a time where the orbit hits 1, every
later point is 1 or 2 (the orbit is trapped in the trivial cycle). -/
theorem collatzT_iterate_eq_one_tail {n j : ℕ}
    (hj : collatzT^[j] n = 1) {k : ℕ} (hk : j ≤ k) :
    collatzT^[k] n = 1 ∨ collatzT^[k] n = 2 := by
  obtain ⟨i, rfl⟩ := Nat.exists_eq_add_of_le hk
  rw [Nat.add_comm j i, Function.iterate_add_apply, hj]
  exact collatzT_iterate_one i

/-! ### D5: the orbit pigeonhole dichotomy (map-generic on ℕ -- the
argument reads only determinism and ℕ; stated for an arbitrary
`f : ℕ → ℕ` and consumed at `collatzT` by the assembly below) -/

/-- D5(b): a repeated value makes the orbit eventually periodic --
the earlier repeat point is a periodic point of positive period. -/
theorem orbit_periodic_of_repeat (f : ℕ → ℕ) {n i j : ℕ}
    (hij : i < j) (heq : f^[i] n = f^[j] n) :
    ∃ p : ℕ, 1 ≤ p ∧ f^[p] (f^[i] n) = f^[i] n := by
  refine ⟨j - i, by omega, ?_⟩
  rw [← Function.iterate_add_apply, Nat.sub_add_cancel hij.le]
  exact heq.symm

/-- D5(c) core: an orbit that does NOT tend to infinity repeats a
value (some bound is undercut beyond every index; finitely many
values below it force a repeat -- the pigeonhole). -/
theorem orbit_exists_repeat_of_not_tendsto (f : ℕ → ℕ) (n : ℕ)
    (h : ¬ Filter.Tendsto (fun k => f^[k] n) Filter.atTop Filter.atTop) :
    ∃ i j, i < j ∧ f^[i] n = f^[j] n := by
  rw [Filter.tendsto_atTop_atTop] at h
  push Not at h
  obtain ⟨b, hb⟩ := h
  have hinf : {k : ℕ | f^[k] n < b}.Infinite := by
    apply Set.infinite_of_not_bddAbove
    rintro ⟨ub, hub⟩
    obtain ⟨k, hk, hkb⟩ := hb (ub + 1)
    have hle : k ≤ ub := hub hkb
    omega
  have hmaps : Set.MapsTo (fun k => f^[k] n)
      {k : ℕ | f^[k] n < b} {v : ℕ | v < b} := fun k hk => hk
  obtain ⟨i, hi, j, hj, hne, heq⟩ :=
    hinf.exists_ne_map_eq_of_mapsTo hmaps (Set.finite_lt_nat b)
  rcases lt_or_gt_of_ne hne with hij | hij
  · exact ⟨i, j, hij, heq⟩
  · exact ⟨j, i, hij, heq.symm⟩

/-- **D5, THE DICHOTOMY (kernel-proved):** every ℕ-orbit either
tends to infinity or contains a periodic point. -/
theorem orbit_tendsto_or_periodic (f : ℕ → ℕ) (n : ℕ) :
    Filter.Tendsto (fun k => f^[k] n) Filter.atTop Filter.atTop ∨
      ∃ i p : ℕ, 1 ≤ p ∧ f^[p] (f^[i] n) = f^[i] n := by
  by_cases h : Filter.Tendsto (fun k => f^[k] n) Filter.atTop Filter.atTop
  · exact Or.inl h
  · right
    obtain ⟨i, j, hij, heq⟩ := orbit_exists_repeat_of_not_tendsto f n h
    obtain ⟨p, hp, hper⟩ := orbit_periodic_of_repeat f hij heq
    exact ⟨i, p, hp, hper⟩

/-! ### The forward legs: reaching 1 kills cycles and divergence -/

/-- If every positive orbit reaches 1, every positive `T`-periodic
point lies in `{1, 2}` -- i.e. the G0 kill (the L526 statement)
holds: run the cycle until it meets the orbit's hitting time of 1,
and D4 pins the periodic point to the trivial cycle. -/
theorem noNontrivialCycleT_of_reachesOne
    (hreach : ∀ m : ℕ, 1 ≤ m → ReachesOne collatzT m) :
    L526.statement := by
  intro n hn hcyc
  obtain ⟨p, hp, hper⟩ := hcyc
  obtain ⟨j, hj⟩ := hreach n hn
  have hiter : ∀ m, collatzT^[p * m] n = n := by
    intro m
    induction m with
    | zero => simp
    | succ m ih =>
        rw [Nat.mul_succ, Function.iterate_add_apply, hper]
        exact ih
  have hpj : j ≤ p * j := by
    have h1 : 1 * j ≤ p * j := Nat.mul_le_mul_right j hp
    omega
  have hsplit : n = collatzT^[p * j - j] 1 := by
    have h1 : collatzT^[(p * j - j) + j] n = n := by
      rw [Nat.sub_add_cancel hpj]
      exact hiter j
    rw [Function.iterate_add_apply, hj] at h1
    exact h1.symm
  rcases collatzT_iterate_one (p * j - j) with h | h
  · exact Or.inl (hsplit.trans h)
  · exact Or.inr (hsplit.trans h)

/-- An orbit that reaches 1 is trapped in `{1, 2}` and cannot
diverge. -/
theorem not_divergentOrbit_of_reachesOne {n : ℕ}
    (h : ReachesOne collatzT n) : ¬ L529.DivergentOrbit n := by
  obtain ⟨j, hj⟩ := h
  intro hdiv
  unfold L529.DivergentOrbit at hdiv
  rw [Filter.tendsto_atTop_atTop] at hdiv
  obtain ⟨K, hK⟩ := hdiv 3
  have h3 : 3 ≤ collatzT^[max j K] n := hK (max j K) (le_max_right j K)
  rcases collatzT_iterate_eq_one_tail hj (le_max_left j K) with h1 | h1 <;>
    omega

/-! ### Divergence factors through the repaired horns -/

/-- No-divergence (the L529 statement) iff both horn kills (the L527
and L528 statements): with no divergent orbit both kill conjunctions
are vacuous; conversely a divergent orbit realizes H1 or H2
(`Collatz.L527.h1_iff_not_h2` plus classical logic), and the
matching kill refutes it. -/
theorem noDivergentOrbit_iff_kills :
    L529.statement ↔ (L527.statement ∧ L528.statement) := by
  constructor
  · intro hnd
    exact ⟨fun n hn hdiv => (hnd n hn hdiv).elim,
           fun n hn hdiv => (hnd n hn hdiv).elim⟩
  · rintro ⟨hg1, hg2⟩ n hn hdiv
    by_cases h2 : L528.BoundedDepthSubsequence n
    · exact hg2 n hn hdiv h2
    · exact hg1 n hn hdiv ((L527.h1_iff_not_h2 n).mpr h2)

/-! ### The backward engine -/

/-- G0 plus no-divergence give the shortcut conjecture: a
non-divergent orbit contains a periodic point (D5), by G0 that point
is 1 or 2, and either way the orbit reaches 1. -/
theorem collatzConjectureT_of_kills (hg0 : L526.statement)
    (hnd : L529.statement) : CollatzConjectureT := by
  intro n hn
  rcases orbit_tendsto_or_periodic collatzT n with hdiv | ⟨i, p, hp, hper⟩
  · exact absurd hdiv (hnd n hn)
  · have hipos : 1 ≤ collatzT^[i] n := collatzT_iterate_pos hn i
    have h12 : collatzT^[i] n = 1 ∨ collatzT^[i] n = 2 :=
      hg0 (collatzT^[i] n) hipos ⟨p, hp, hper⟩
    rcases h12 with h1 | h2
    · exact ⟨i, h1⟩
    · refine ⟨i + 1, ?_⟩
      rw [Function.iterate_succ_apply', h2]
      decide

/-! ### The iff -/

/-- **L315 (the reaching-one iff), kernel-proved.** Forward: the
charter conjecture pushes to the T-side through the L25 bridge,
where D4 traps every orbit in the trivial cycle -- killing cycles
and divergence at once, and the horn kills follow vacuously.
Backward: the kills give no-divergence, D5 hands every orbit a
periodic point, G0 pins it to `{1, 2}`, and the L25 bridge carries
reaching-1 back to the charter form. All four component targets
remain open: this theorem is the equivalence between them, nothing
more. -/
theorem claim : L315.statement := by
  constructor
  · intro hC
    have hreach : ∀ m : ℕ, 1 ≤ m → ReachesOne collatzT m :=
      fun m hm => L25.reachesOne_T_of_C hm (hC m hm)
    refine ⟨noNontrivialCycleT_of_reachesOne hreach, ?_⟩
    exact noDivergentOrbit_iff_kills.mp
      (fun n hn => not_divergentOrbit_of_reachesOne (hreach n hn))
  · rintro ⟨hg0, hg1, hg2⟩
    exact L25.collatzConjectureT_implies_C
      (collatzConjectureT_of_kills hg0
        (noDivergentOrbit_iff_kills.mpr ⟨hg1, hg2⟩))

end Collatz.L315
