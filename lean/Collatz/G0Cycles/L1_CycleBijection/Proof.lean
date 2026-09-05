/-
Collatz/G0Cycles/L1_CycleBijection/Proof.lean -- the proof of claim
L1 (cycle bijection).

Proofs follow the wiki proof page's steps (1)-(4)
(collatz/theory/g0_cycles/L1_cycle_bijection/_proof.md). The prose's only tool
-- every element of a cycle has exactly one f-preimage inside the
cycle -- is `IsCycle.injOn` (f restricted to a finite closed
orbit-transitive set is injective). The prose's walk-the-cycle
traversal arguments are replaced by strong induction on the C-step
count (`cyclePhi_reaches`) and plain induction on the T-step count
(`reaches_of_isCycleT`): same content, no cyclic-order arithmetic.

Decl map (statement part <- step theorems):
  phiMapsCycles         <- `isCycleT_cyclePhi`   (step (1))
  psiMapsCycles         <- `isCycleC_cyclePsi`   (step (2))
  mutuallyInverse       <- `cyclePsi_cyclePhi`, `cyclePhi_cyclePsi`
                           (step (3))
  oddElementsPreserved  <- `cyclePhi_filter_odd`, `cyclePsi_filter_odd`
                           (unconditional; the cycle hypothesis of the
                           statement part is discarded)
  lengthArithmetic      <- `card_cyclePhi`, `card_cyclePsi`
  trivialCorrespondence <- `isCycleC_trivial`, `isCycleT_trivial`,
                           `cyclePhi_trivial`, `cyclePsi_trivial`
                           (step (4))
  noNontrivialEquiv     <- `no_nontrivial_T_iff_no_nontrivial_C`
  oddBoundTransfer      <- `oddCard_bound_transfer`
-/
import Collatz.G0Cycles.L1_CycleBijection.Statement

namespace Collatz

/-! ### The cycle notion: closure, preimages, injectivity -/

/-- A cycle is closed under all iterates of its map. -/
theorem IsCycle.iterate_mem {f : ℕ → ℕ} {Γ : Finset ℕ}
    (h : IsCycle f Γ) {x : ℕ} (hx : x ∈ Γ) (k : ℕ) : f^[k] x ∈ Γ := by
  induction k with
  | zero => simpa using hx
  | succ k ih => rw [Function.iterate_succ_apply']; exact h.2.2.1 _ ih

/-- Every element of a cycle has an f-preimage inside the cycle
(`f|Γ` is surjective): reach `y` from `f y` and prepend one step. -/
theorem IsCycle.exists_preimage {f : ℕ → ℕ} {Γ : Finset ℕ}
    (h : IsCycle f Γ) {y : ℕ} (hy : y ∈ Γ) : ∃ x ∈ Γ, f x = y := by
  obtain ⟨k, hk⟩ := h.2.2.2 (f y) (h.2.2.1 y hy) y hy
  refine ⟨f^[k] y, h.iterate_mem hy k, ?_⟩
  calc f (f^[k] y) = f^[k + 1] y := (Function.iterate_succ_apply' f k y).symm
    _ = f^[k] (f y) := Function.iterate_succ_apply f k y
    _ = y := hk

/-- The wiki proof's only tool, "every element of a cycle has exactly
one f-preimage inside the cycle": `f|Γ` is injective, because it is
a surjection (`IsCycle.exists_preimage`) of the finite set `Γ` onto
itself. -/
theorem IsCycle.injOn {f : ℕ → ℕ} {Γ : Finset ℕ} (h : IsCycle f Γ) :
    Set.InjOn f ↑Γ := by
  have himg : Γ.image f = Γ := by
    apply Finset.Subset.antisymm
    · intro z hz
      obtain ⟨x, hx, rfl⟩ := Finset.mem_image.1 hz
      exact h.2.2.1 x hx
    · intro y hy
      obtain ⟨x, hx, hfx⟩ := h.exists_preimage hy
      exact Finset.mem_image.2 ⟨x, hx, hfx⟩
  exact Finset.injOn_of_card_image_eq (by rw [himg])

private theorem iterate_mul_period {f : ℕ → ℕ} {x p : ℕ}
    (hper : f^[p] x = x) : ∀ q : ℕ, f^[p * q] x = x := by
  intro q
  induction q with
  | zero => simp
  | succ q ih => rw [Nat.mul_succ, Function.iterate_add_apply, hper, ih]

private theorem iterate_mod_period {f : ℕ → ℕ} {x p : ℕ}
    (hper : f^[p] x = x) (j : ℕ) : f^[j % p] x = f^[j] x := by
  conv_rhs => rw [← Nat.mod_add_div j p]
  rw [Function.iterate_add_apply, iterate_mul_period hper (j / p)]

/-- Fidelity anchor for `IsCycle`, pinning the wiki statement's
"restricts to a cyclic permutation" reading: `Γ` is a cycle of `f` on
ℤ+ iff `Γ` lies in ℤ+ and is
the orbit `{x, f x, …, f^[p−1] x}` of a periodic point `x` of some
positive period `p`. -/
theorem isCycle_iff_orbit_of_periodic (f : ℕ → ℕ) (Γ : Finset ℕ) :
    IsCycle f Γ ↔
      (∀ y ∈ Γ, 1 ≤ y) ∧
        ∃ x p : ℕ, 0 < p ∧ f^[p] x = x ∧
          Γ = (Finset.range p).image fun i => f^[i] x := by
  constructor
  · intro h
    refine ⟨h.2.1, ?_⟩
    obtain ⟨x, hxΓ⟩ := h.1
    obtain ⟨k, hk⟩ := h.2.2.2 (f x) (h.2.2.1 x hxΓ) x hxΓ
    have hper : f^[k + 1] x = x := by
      rw [Function.iterate_succ_apply]; exact hk
    refine ⟨x, k + 1, Nat.succ_pos k, hper, ?_⟩
    apply Finset.Subset.antisymm
    · intro y hyΓ
      obtain ⟨j, hj⟩ := h.2.2.2 x hxΓ y hyΓ
      refine Finset.mem_image.2
        ⟨j % (k + 1), Finset.mem_range.2 (Nat.mod_lt _ (Nat.succ_pos k)), ?_⟩
      show f^[j % (k + 1)] x = y
      rw [iterate_mod_period hper j]
      exact hj
    · intro y hy
      obtain ⟨i, _, rfl⟩ := Finset.mem_image.1 hy
      exact h.iterate_mem hxΓ i
  · rintro ⟨hpos, x, p, hp, hper, rfl⟩
    refine ⟨⟨x, Finset.mem_image.2 ⟨0, Finset.mem_range.2 hp, rfl⟩⟩, hpos, ?_, ?_⟩
    · -- closure: the successor of an orbit point is an orbit point
      intro z hz
      obtain ⟨i, hi, rfl⟩ := Finset.mem_image.1 hz
      have hi' : i < p := Finset.mem_range.1 hi
      by_cases hip : i + 1 < p
      · refine Finset.mem_image.2 ⟨i + 1, Finset.mem_range.2 hip, ?_⟩
        show f^[i + 1] x = f (f^[i] x)
        exact Function.iterate_succ_apply' f i x
      · have hieq : i + 1 = p := by omega
        refine Finset.mem_image.2 ⟨0, Finset.mem_range.2 hp, ?_⟩
        show f^[0] x = f (f^[i] x)
        calc f^[0] x = x := rfl
          _ = f^[p] x := hper.symm
          _ = f^[i + 1] x := by rw [hieq]
          _ = f (f^[i] x) := Function.iterate_succ_apply' f i x
    · -- reach-everything: wind forward past the period
      intro a ha b hb
      obtain ⟨i, hi, rfl⟩ := Finset.mem_image.1 ha
      obtain ⟨j, _, rfl⟩ := Finset.mem_image.1 hb
      have hi' : i < p := Finset.mem_range.1 hi
      refine ⟨j + (p - i), ?_⟩
      show f^[j + (p - i)] (f^[i] x) = f^[j] x
      rw [Function.iterate_add_apply]
      congr 1
      rw [← Function.iterate_add_apply, Nat.sub_add_cancel (le_of_lt hi')]
      exact hper

/-! ### The odd-image set and the maps Φ, Ψ -/

/-- Membership unfolding for `oddImage`: `z ∈ oddImage Γ` iff
`z = 3u + 1` for some odd `u ∈ Γ`. -/
theorem mem_oddImage {Γ : Finset ℕ} {z : ℕ} :
    z ∈ oddImage Γ ↔ ∃ u, u ∈ Γ ∧ u % 2 = 1 ∧ 3 * u + 1 = z := by
  constructor
  · intro hz
    obtain ⟨u, hu, huz⟩ := Finset.mem_image.1 hz
    obtain ⟨huΓ, hodd⟩ := Finset.mem_filter.1 hu
    exact ⟨u, huΓ, hodd, huz⟩
  · rintro ⟨u, huΓ, hodd, rfl⟩
    exact Finset.mem_image.2 ⟨u, Finset.mem_filter.2 ⟨huΓ, hodd⟩, rfl⟩

/-- Every element of the odd-image is even (`3u + 1` for odd `u` --
the wiki proof's "D and E are sets of even numbers"). -/
theorem even_of_mem_oddImage {Γ : Finset ℕ} {z : ℕ}
    (hz : z ∈ oddImage Γ) : z % 2 = 0 := by
  obtain ⟨u, _, hodd, rfl⟩ := mem_oddImage.1 hz
  omega

/-- `|D| = w`: `u ↦ 3u + 1` is injective, so the odd-image has
exactly as many elements as `Γ` has odd elements. -/
theorem card_oddImage (Γ : Finset ℕ) :
    (oddImage Γ).card = (Γ.filter fun u => u % 2 = 1).card :=
  Finset.card_image_of_injective _ fun a b h => by omega

/-- `oddImage` depends only on the odd elements: equal odd filters
give equal odd-images (used to identify the re-added/removed sets in
step (3)). -/
theorem oddImage_eq_of_filter_eq {Γ Δ : Finset ℕ}
    (h : Γ.filter (fun u => u % 2 = 1) = Δ.filter (fun u => u % 2 = 1)) :
    oddImage Γ = oddImage Δ := by
  unfold oddImage
  rw [h]

/-- Φ preserves the odd elements exactly (only even elements are
dropped -- `D` is a set of even numbers). No cycle hypothesis is
needed. -/
theorem cyclePhi_filter_odd (Γ : Finset ℕ) :
    (cyclePhi Γ).filter (fun u => u % 2 = 1) =
      Γ.filter (fun u => u % 2 = 1) := by
  ext x
  simp only [cyclePhi, Finset.mem_filter, Finset.mem_sdiff]
  constructor
  · rintro ⟨⟨hxΓ, _⟩, hodd⟩
    exact ⟨hxΓ, hodd⟩
  · rintro ⟨hxΓ, hodd⟩
    refine ⟨⟨hxΓ, fun hD => ?_⟩, hodd⟩
    have := even_of_mem_oddImage hD
    omega

/-- Ψ preserves the odd elements exactly (only even elements are
inserted -- `E` is a set of even numbers). No cycle hypothesis is
needed. -/
theorem cyclePsi_filter_odd (Γ : Finset ℕ) :
    (cyclePsi Γ).filter (fun u => u % 2 = 1) =
      Γ.filter (fun u => u % 2 = 1) := by
  ext x
  simp only [cyclePsi, Finset.mem_filter, Finset.mem_union]
  constructor
  · rintro ⟨hx | hxE, hodd⟩
    · exact ⟨hx, hodd⟩
    · have := even_of_mem_oddImage hxE
      omega
  · rintro ⟨hx, hodd⟩
    exact ⟨Or.inl hx, hodd⟩

/-! ### Step (1): Φ maps C-cycles to T-cycles -/

/-- `D ⊆ Γ_C`: the odd-image of a C-cycle is inside the cycle
(`3u + 1 = C(u)` and the cycle is C-closed). -/
theorem oddImage_subset_of_isCycleC {Γ : Finset ℕ}
    (h : IsCycle collatzC Γ) : oddImage Γ ⊆ Γ := by
  intro z hz
  obtain ⟨u, huΓ, hodd, rfl⟩ := mem_oddImage.1 hz
  have hu := h.2.2.1 u huΓ
  rwa [collatzC_of_odd hodd] at hu

/-- Every C-cycle on ℤ+ contains an odd element -- its minimum (the
wiki proof argues no-all-even by orbit contraction; the minimum form
is the same fact: an even minimum ≥ 2 would halve into the cycle
strictly below itself). -/
theorem exists_odd_of_isCycleC {Γ : Finset ℕ} (h : IsCycle collatzC Γ) :
    ∃ x ∈ Γ, x % 2 = 1 := by
  obtain ⟨hne, hpos, hcl, -⟩ := h
  have hmΓ : Γ.min' hne ∈ Γ := Γ.min'_mem hne
  refine ⟨Γ.min' hne, hmΓ, ?_⟩
  by_contra hodd
  have heven : Γ.min' hne % 2 = 0 := by omega
  have h1 : 1 ≤ Γ.min' hne := hpos _ hmΓ
  have h2 := hcl _ hmΓ
  rw [collatzC_of_even heven] at h2
  have := Γ.min'_le _ h2
  omega

/-- Step (1), survivor closure: `T` maps `Φ(Γ_C)` into itself. Both
parities of `x` land back in `Γ`, and landing in `D` would give the
landing point two distinct C-preimages inside `Γ` (one even, one
odd), contradicting `IsCycle.injOn`. -/
theorem collatzT_mem_cyclePhi {Γ : Finset ℕ} (h : IsCycle collatzC Γ)
    {x : ℕ} (hx : x ∈ cyclePhi Γ) : collatzT x ∈ cyclePhi Γ := by
  obtain ⟨hxΓ, -⟩ := Finset.mem_sdiff.1 hx
  rcases Nat.mod_two_eq_zero_or_one x with heven | hodd
  · -- x even: T x = x/2 = C x ∈ Γ, and x/2 ∉ D
    have hCx := h.2.2.1 x hxΓ
    rw [collatzC_of_even heven] at hCx
    rw [collatzT_of_even heven]
    refine Finset.mem_sdiff.2 ⟨hCx, fun hD => ?_⟩
    obtain ⟨u, huΓ, huodd, hue⟩ := mem_oddImage.1 hD
    have hux : u = x := h.injOn (Finset.mem_coe.2 huΓ) (Finset.mem_coe.2 hxΓ)
      (by rw [collatzC_of_odd huodd, collatzC_of_even heven]; exact hue)
    omega
  · -- x odd: T x = (3x+1)/2 = C(C x) ∈ Γ, and (3x+1)/2 ∉ D
    have h3x := h.2.2.1 x hxΓ
    rw [collatzC_of_odd hodd] at h3x
    have h3even : (3 * x + 1) % 2 = 0 := by omega
    have hTx := h.2.2.1 _ h3x
    rw [collatzC_of_even h3even] at hTx
    rw [collatzT_of_odd hodd]
    refine Finset.mem_sdiff.2 ⟨hTx, fun hD => ?_⟩
    obtain ⟨u, huΓ, huodd, hue⟩ := mem_oddImage.1 hD
    have hu3x : u = 3 * x + 1 := h.injOn (Finset.mem_coe.2 huΓ)
      (Finset.mem_coe.2 h3x)
      (by rw [collatzC_of_odd huodd, collatzC_of_even h3even]; exact hue)
    omega

/-- `Φ(Γ_C)` is nonempty: the cycle's odd minimum survives (step (1),
"odds survive" + "some element is odd"). -/
theorem cyclePhi_nonempty {Γ : Finset ℕ} (h : IsCycle collatzC Γ) :
    (cyclePhi Γ).Nonempty := by
  obtain ⟨x, hxΓ, hodd⟩ := exists_odd_of_isCycleC h
  refine ⟨x, Finset.mem_sdiff.2 ⟨hxΓ, fun hD => ?_⟩⟩
  have := even_of_mem_oddImage hD
  omega

/-- Step (1), traversal: from a survivor, every survivor is
T-reachable. Strong induction on the C-step count `j` replacing the
prose's walk-the-cycle argument: one T-step is one C-step from an
even survivor and two C-steps from an odd one, and a C-orbit sitting
at an odd survivor cannot hit the (D-valued) target in one step, so
`j` drops by 1 or 2 toward the base case. -/
theorem cyclePhi_reaches {Γ : Finset ℕ} (h : IsCycle collatzC Γ)
    {y : ℕ} (hy : y ∈ cyclePhi Γ) :
    ∀ j : ℕ, ∀ x ∈ cyclePhi Γ, collatzC^[j] x = y →
      ∃ k : ℕ, collatzT^[k] x = y := by
  intro j
  induction j using Nat.strong_induction_on with
  | _ j ih =>
    intro x hx hj
    obtain ⟨hxΓ, -⟩ := Finset.mem_sdiff.1 hx
    rcases Nat.eq_zero_or_pos j with rfl | hjpos
    · exact ⟨0, hj⟩
    rcases Nat.mod_two_eq_zero_or_one x with heven | hodd
    · -- even survivor: T x = C x, one C-step consumed
      obtain ⟨j', rfl⟩ : ∃ j', j = j' + 1 := ⟨j - 1, by omega⟩
      have hTx : collatzT x = collatzC x := by
        rw [collatzT_of_even heven, collatzC_of_even heven]
      have hstep : collatzC^[j'] (collatzC x) = y := by
        rw [← Function.iterate_succ_apply]
        exact hj
      have hTmem := collatzT_mem_cyclePhi h hx
      rw [hTx] at hTmem
      obtain ⟨k, hk⟩ := ih j' (by omega) (collatzC x) hTmem hstep
      exact ⟨k + 1, by rw [Function.iterate_succ_apply, hTx, hk]⟩
    · -- odd survivor: C x ∈ D ≠ y forces j ≥ 2; T x = C (C x)
      have hCx : collatzC x = 3 * x + 1 := collatzC_of_odd hodd
      have hCxD : collatzC x ∈ oddImage Γ := by
        rw [hCx]
        exact mem_oddImage.2 ⟨x, hxΓ, hodd, rfl⟩
      have hyD : y ∉ oddImage Γ := (Finset.mem_sdiff.1 hy).2
      have hj1 : j ≠ 1 := by
        rintro rfl
        rw [Function.iterate_one] at hj
        exact hyD (hj ▸ hCxD)
      obtain ⟨j', rfl⟩ : ∃ j', j = j' + 2 := ⟨j - 2, by omega⟩
      have h3even : (3 * x + 1) % 2 = 0 := by omega
      have hTx : collatzT x = collatzC (collatzC x) := by
        rw [collatzT_of_odd hodd, hCx, collatzC_of_even h3even]
      have h2 : collatzC^[2] x = collatzC (collatzC x) := rfl
      have hstep : collatzC^[j'] (collatzC (collatzC x)) = y := by
        rw [← h2, ← Function.iterate_add_apply]
        exact hj
      have hTmem := collatzT_mem_cyclePhi h hx
      rw [hTx] at hTmem
      obtain ⟨k, hk⟩ := ih j' (by omega) _ hTmem hstep
      exact ⟨k + 1, by rw [Function.iterate_succ_apply, hTx, hk]⟩

/-- **Step (1)**: Φ maps C-cycles to T-cycles. -/
theorem isCycleT_cyclePhi {Γ : Finset ℕ} (h : IsCycle collatzC Γ) :
    IsCycle collatzT (cyclePhi Γ) := by
  refine ⟨cyclePhi_nonempty h, ?_, fun x hx => collatzT_mem_cyclePhi h hx, ?_⟩
  · intro x hx
    exact h.2.1 x (Finset.mem_sdiff.1 hx).1
  · intro x hx y hy
    obtain ⟨j, hj⟩ :=
      h.2.2.2 x (Finset.mem_sdiff.1 hx).1 y (Finset.mem_sdiff.1 hy).1
    exact cyclePhi_reaches h hy j x hx hj

/-- Step (1), lengths: `|Φ(Γ_C)| = p − w` (`D ⊆ Γ_C` and `|D| = w`).
ℕ-subtraction caveat: `w ≤ p` always holds here (`card_filter_le`),
so the truncated subtraction is the prose's. -/
theorem card_cyclePhi {Γ : Finset ℕ} (h : IsCycle collatzC Γ) :
    (cyclePhi Γ).card = Γ.card - (Γ.filter fun u => u % 2 = 1).card := by
  show (Γ \ oddImage Γ).card = _
  rw [Finset.card_sdiff_of_subset (oddImage_subset_of_isCycleC h),
    card_oddImage]

/-! ### Step (2): Ψ maps T-cycles to C-cycles -/

/-- Step (2): `E ∩ Γ_T = ∅`. An inserted element `3u + 1` already in
the T-cycle would share its T-image `(3u+1)/2 = T(u)` with the odd
`u ≠ 3u + 1`, contradicting `IsCycle.injOn`. -/
theorem disjoint_oddImage_of_isCycleT {Γ : Finset ℕ}
    (h : IsCycle collatzT Γ) : Disjoint Γ (oddImage Γ) := by
  rw [Finset.disjoint_right]
  intro z hzE hzΓ
  obtain ⟨u, huΓ, huodd, rfl⟩ := mem_oddImage.1 hzE
  have h3even : (3 * u + 1) % 2 = 0 := by omega
  have hu3u : 3 * u + 1 = u := h.injOn (Finset.mem_coe.2 hzΓ)
    (Finset.mem_coe.2 huΓ)
    (by rw [collatzT_of_even h3even, collatzT_of_odd huodd])
  omega

/-- Step (2), closure: `C` maps `Ψ(Γ_T) = Γ_T ∪ E` into itself (even
in `Γ_T` steps to `T` of it; odd in `Γ_T` steps into `E`; an `E`
element steps to the `T`-image of its odd source). -/
theorem collatzC_mem_cyclePsi {Γ : Finset ℕ} (h : IsCycle collatzT Γ)
    {x : ℕ} (hx : x ∈ cyclePsi Γ) : collatzC x ∈ cyclePsi Γ := by
  rcases Finset.mem_union.1 hx with hxΓ | hxE
  · rcases Nat.mod_two_eq_zero_or_one x with heven | hodd
    · have hTx := h.2.2.1 x hxΓ
      rw [collatzT_of_even heven] at hTx
      rw [collatzC_of_even heven]
      exact Finset.mem_union_left _ hTx
    · rw [collatzC_of_odd hodd]
      exact Finset.mem_union_right _ (mem_oddImage.2 ⟨x, hxΓ, hodd, rfl⟩)
  · obtain ⟨u, huΓ, huodd, rfl⟩ := mem_oddImage.1 hxE
    have h3even : (3 * u + 1) % 2 = 0 := by omega
    have hTu := h.2.2.1 u huΓ
    rw [collatzT_of_odd huodd] at hTu
    rw [collatzC_of_even h3even]
    exact Finset.mem_union_left _ hTu

/-- On a T-cycle, every T-reachability is a C-reachability: one
T-step is one C-step (even start) or two C-steps (odd start).
Induction on the T-step count. -/
theorem reaches_of_isCycleT {Γ : Finset ℕ} (h : IsCycle collatzT Γ) :
    ∀ j : ℕ, ∀ x ∈ Γ, ∀ y : ℕ, collatzT^[j] x = y →
      ∃ k : ℕ, collatzC^[k] x = y := by
  intro j
  induction j with
  | zero => exact fun x _ y hj => ⟨0, hj⟩
  | succ j ih =>
    intro x hx y hj
    rw [Function.iterate_succ_apply] at hj
    obtain ⟨k, hk⟩ := ih (collatzT x) (h.2.2.1 x hx) y hj
    rcases Nat.mod_two_eq_zero_or_one x with heven | hodd
    · refine ⟨k + 1, ?_⟩
      rw [Function.iterate_succ_apply, collatzC_of_even heven,
        ← collatzT_of_even heven, hk]
    · refine ⟨k + 2, ?_⟩
      have h3even : (3 * x + 1) % 2 = 0 := by omega
      have hCC : collatzC (collatzC x) = collatzT x := by
        rw [collatzC_of_odd hodd, collatzC_of_even h3even,
          collatzT_of_odd hodd]
      have h2 : collatzC^[2] x = collatzC (collatzC x) := rfl
      rw [Function.iterate_add_apply, h2, hCC, hk]

/-- Step (2), traversal: every element of `Ψ(Γ_T)` C-reaches every
other (route through `Γ_T`: an `E` start C-steps into `Γ_T`, an `E`
target is one C-step past its odd source). -/
theorem cyclePsi_reaches {Γ : Finset ℕ} (h : IsCycle collatzT Γ)
    {x y : ℕ} (hx : x ∈ cyclePsi Γ) (hy : y ∈ cyclePsi Γ) :
    ∃ k : ℕ, collatzC^[k] x = y := by
  have hΓΓ : ∀ a ∈ Γ, ∀ b ∈ Γ, ∃ k, collatzC^[k] a = b := by
    intro a ha b hb
    obtain ⟨j, hj⟩ := h.2.2.2 a ha b hb
    exact reaches_of_isCycleT h j a ha b hj
  have hstep : ∀ a ∈ Γ, ∃ k, collatzC^[k] x = a := by
    rcases Finset.mem_union.1 hx with hxΓ | hxE
    · exact fun a ha => hΓΓ x hxΓ a ha
    · obtain ⟨u, huΓ, huodd, rfl⟩ := mem_oddImage.1 hxE
      intro a ha
      have h3even : (3 * u + 1) % 2 = 0 := by omega
      have hCx : collatzC (3 * u + 1) = collatzT u := by
        rw [collatzC_of_even h3even, collatzT_of_odd huodd]
      obtain ⟨k, hk⟩ := hΓΓ (collatzT u) (h.2.2.1 u huΓ) a ha
      exact ⟨k + 1, by rw [Function.iterate_succ_apply, hCx, hk]⟩
  rcases Finset.mem_union.1 hy with hyΓ | hyE
  · exact hstep y hyΓ
  · obtain ⟨v, hvΓ, hvodd, rfl⟩ := mem_oddImage.1 hyE
    obtain ⟨k, hk⟩ := hstep v hvΓ
    exact ⟨k + 1, by
      rw [Function.iterate_succ_apply', hk, collatzC_of_odd hvodd]⟩

/-- **Step (2)**: Ψ maps T-cycles to C-cycles. -/
theorem isCycleC_cyclePsi {Γ : Finset ℕ} (h : IsCycle collatzT Γ) :
    IsCycle collatzC (cyclePsi Γ) := by
  refine ⟨?_, ?_, fun x hx => collatzC_mem_cyclePsi h hx,
    fun x hx y hy => cyclePsi_reaches h hx hy⟩
  · obtain ⟨x, hx⟩ := h.1
    exact ⟨x, Finset.mem_union_left _ hx⟩
  · intro x hx
    rcases Finset.mem_union.1 hx with hxΓ | hxE
    · exact h.2.1 x hxΓ
    · obtain ⟨u, -, -, rfl⟩ := mem_oddImage.1 hxE
      omega

/-- Step (2), lengths: `|Ψ(Γ_T)| = p′ + w′` (`E` is disjoint from
`Γ_T` and `|E| = w′`). -/
theorem card_cyclePsi {Γ : Finset ℕ} (h : IsCycle collatzT Γ) :
    (cyclePsi Γ).card = Γ.card + (Γ.filter fun u => u % 2 = 1).card := by
  show (Γ ∪ oddImage Γ).card = _
  rw [Finset.card_union_of_disjoint (disjoint_oddImage_of_isCycleT h),
    card_oddImage]

/-! ### Step (3): Φ and Ψ are mutually inverse -/

/-- **Step (3)**: `Ψ(Φ(Γ_C)) = Γ_C`. Φ preserves odds, so the
re-added odd-image is exactly the removed `D`, and `D ⊆ Γ_C`. -/
theorem cyclePsi_cyclePhi {Γ : Finset ℕ} (h : IsCycle collatzC Γ) :
    cyclePsi (cyclePhi Γ) = Γ := by
  have hE : oddImage (cyclePhi Γ) = oddImage Γ :=
    oddImage_eq_of_filter_eq (cyclePhi_filter_odd Γ)
  show cyclePhi Γ ∪ oddImage (cyclePhi Γ) = Γ
  rw [hE]
  show Γ \ oddImage Γ ∪ oddImage Γ = Γ
  exact Finset.sdiff_union_of_subset (oddImage_subset_of_isCycleC h)

/-- **Step (3)**: `Φ(Ψ(Γ_T)) = Γ_T`. Ψ preserves odds, so the removed
odd-image is exactly the added `E`, which was disjoint. -/
theorem cyclePhi_cyclePsi {Γ : Finset ℕ} (h : IsCycle collatzT Γ) :
    cyclePhi (cyclePsi Γ) = Γ := by
  have hD : oddImage (cyclePsi Γ) = oddImage Γ :=
    oddImage_eq_of_filter_eq (cyclePsi_filter_odd Γ)
  show cyclePsi Γ \ oddImage (cyclePsi Γ) = Γ
  rw [hD]
  show (Γ ∪ oddImage Γ) \ oddImage Γ = Γ
  exact Finset.union_sdiff_cancel_right (disjoint_oddImage_of_isCycleT h)

/-! ### Step (4): trivial cycles and the consequences -/

/-- The trivial C-cycle `{1, 4, 2}` (`1 → 4 → 2 → 1`). -/
theorem isCycleC_trivial : IsCycle collatzC {1, 4, 2} := by
  refine ⟨⟨1, by decide⟩, by decide, by decide, ?_⟩
  intro x hx y hy
  simp only [Finset.mem_insert, Finset.mem_singleton] at hx hy
  rcases hx with rfl | rfl | rfl <;> rcases hy with rfl | rfl | rfl <;>
    first
      | exact ⟨0, by decide⟩
      | exact ⟨1, by decide⟩
      | exact ⟨2, by decide⟩

/-- The trivial T-cycle `{1, 2}` (`1 → 2 → 1`). -/
theorem isCycleT_trivial : IsCycle collatzT {1, 2} := by
  refine ⟨⟨1, by decide⟩, by decide, by decide, ?_⟩
  intro x hx y hy
  simp only [Finset.mem_insert, Finset.mem_singleton] at hx hy
  rcases hx with rfl | rfl <;> rcases hy with rfl | rfl <;>
    first
      | exact ⟨0, by decide⟩
      | exact ⟨1, by decide⟩

/-- **Step (4)**: `Φ({1,4,2}) = {1,4,2} \ {4} = {1,2}`. -/
theorem cyclePhi_trivial : cyclePhi {1, 4, 2} = {1, 2} := by decide

/-- **Step (4)**: `Ψ({1,2}) = {1,2} ∪ {4} = {1,4,2}`. -/
theorem cyclePsi_trivial : cyclePsi {1, 2} = {1, 4, 2} := by decide

/-- **Consequence**: there are no nontrivial T-cycles on ℤ+ iff there
are no nontrivial C-cycles on ℤ+ (by the bijection, a nontrivial
cycle on either side maps to a nontrivial one on the other -- else
the inverse identities would force it trivial). -/
theorem no_nontrivial_T_iff_no_nontrivial_C :
    (∀ Γ : Finset ℕ, IsCycle collatzT Γ → Γ = {1, 2}) ↔
      (∀ Γ : Finset ℕ, IsCycle collatzC Γ → Γ = {1, 4, 2}) := by
  constructor
  · intro hT Γ hΓ
    have h1 : cyclePhi Γ = {1, 2} := hT _ (isCycleT_cyclePhi hΓ)
    have h2 := cyclePsi_cyclePhi hΓ
    rw [h1, cyclePsi_trivial] at h2
    exact h2.symm
  · intro hC Γ hΓ
    have h1 : cyclePsi Γ = {1, 4, 2} := hC _ (isCycleC_cyclePsi hΓ)
    have h2 := cyclePhi_cyclePsi hΓ
    rw [h1, cyclePhi_trivial] at h2
    exact h2.symm

/-- **Consequence**: any lower bound on the number of odd elements of
a nontrivial cycle transfers verbatim between the two conventions
(corresponding cycles have exactly the same odd elements, and
triviality corresponds). -/
theorem oddCard_bound_transfer (B : ℕ) :
    (∀ Γ : Finset ℕ, IsCycle collatzT Γ → Γ ≠ {1, 2} →
        B ≤ (Γ.filter fun u => u % 2 = 1).card) ↔
      (∀ Γ : Finset ℕ, IsCycle collatzC Γ → Γ ≠ {1, 4, 2} →
        B ≤ (Γ.filter fun u => u % 2 = 1).card) := by
  constructor
  · intro hT Γ hΓ hne
    have hphi : cyclePhi Γ ≠ {1, 2} := by
      intro heq
      have h2 := cyclePsi_cyclePhi hΓ
      rw [heq, cyclePsi_trivial] at h2
      exact hne h2.symm
    have := hT _ (isCycleT_cyclePhi hΓ) hphi
    rwa [cyclePhi_filter_odd] at this
  · intro hC Γ hΓ hne
    have hpsi : cyclePsi Γ ≠ {1, 4, 2} := by
      intro heq
      have h2 := cyclePhi_cyclePsi hΓ
      rw [heq, cyclePhi_trivial] at h2
      exact hne h2.symm
    have := hC _ (isCycleC_cyclePsi hΓ) hpsi
    rwa [cyclePsi_filter_odd] at this

end Collatz

namespace Collatz.L1

theorem claim : L1.statement :=
  ⟨fun _ h => isCycleT_cyclePhi h,
   fun _ h => isCycleC_cyclePsi h,
   ⟨fun _ h => cyclePsi_cyclePhi h, fun _ h => cyclePhi_cyclePsi h⟩,
   ⟨fun Γ _ => cyclePhi_filter_odd Γ, fun Γ _ => cyclePsi_filter_odd Γ⟩,
   ⟨fun _ h => card_cyclePhi h, fun _ h => card_cyclePsi h⟩,
   ⟨isCycleC_trivial, isCycleT_trivial, cyclePhi_trivial, cyclePsi_trivial⟩,
   no_nontrivial_T_iff_no_nontrivial_C,
   oddCard_bound_transfer⟩

end Collatz.L1
