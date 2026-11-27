/-
Collatz/G0Cycles/L1_CycleBijection/Fidelity.lean --
statement-fidelity suite for claim L1 (cycle bijection).

Wiki claim: wiki/theory/g0_cycles/L1_cycle_bijection. The restatement pins
below are transcribed from the PROSE statement field (Φ(Γ_C) = Γ_C \ D
with D = {3u+1 : u ∈ Γ_C odd}, Ψ(Γ_T) = Γ_T ∪ E, mutually inverse
bijections, same odd elements, lengths p ↦ p − w, trivial cycles
correspond, and the two consequences) and proved from the claim and
its step theorems; the `Equiv` pin realizes the prose's "bijections
between the two sets of cycles" literally. Definition pins evaluate
D/Φ/Ψ on concrete sets; consequence probes derive the advertised
transfers at B = 1; non-vacuity is the trivial-cycle pair.
-/
import Collatz.G0Cycles.L1_CycleBijection.Proof
import Mathlib.Tactic.Push

namespace Collatz

/-! ### The cycle notion (statement field: "A cycle of a map is a
finite nonempty set on which the map restricts to a cyclic
permutation") -/

-- Restatement pin, transcribed from the prose's cyclic-permutation
-- reading: a cycle on ℤ+ is exactly a subset of ℤ+ that is the orbit
-- {x, f x, ..., f^[p-1] x} of a periodic point of positive period.
private theorem pin_1 (f : ℕ → ℕ) (Γ : Finset ℕ) :
    IsCycle f Γ ↔
      (∀ y ∈ Γ, 1 ≤ y) ∧
        ∃ x p : ℕ, 0 < p ∧ f^[p] x = x ∧
          Γ = (Finset.range p).image fun i => f^[i] x :=
  isCycle_iff_orbit_of_periodic f Γ

-- The proof's only tool -- "every element of a cycle has exactly one
-- f-preimage inside the cycle" -- existence + uniqueness spelled out.
private theorem pin_2 (f : ℕ → ℕ) (Γ : Finset ℕ) (h : IsCycle f Γ) (y : ℕ) (hy : y ∈ Γ) :
    ∃! x, x ∈ Γ ∧ f x = y := by
  obtain ⟨x, hx, hfx⟩ := h.exists_preimage hy
  exact ⟨x, ⟨hx, hfx⟩, fun z ⟨hz, hfz⟩ =>
    h.injOn (Finset.mem_coe.2 hz) (Finset.mem_coe.2 hx) (hfz.trans hfx.symm)⟩

/-! ### D, E, Φ, Ψ (statement field definitions) -/

-- Restatement pins: "D := {3u + 1 : u in Gamma_C odd}" (same shape
-- for E), "Phi(Gamma_C) := Gamma_C \ D", "Psi(Gamma_T) := Gamma_T
-- union E".
private theorem pin_3 (Γ : Finset ℕ) (z : ℕ) :
    z ∈ oddImage Γ ↔ ∃ u ∈ Γ, u % 2 = 1 ∧ z = 3 * u + 1 := by
  rw [mem_oddImage]
  constructor
  · rintro ⟨u, hu, hodd, rfl⟩
    exact ⟨u, hu, hodd, rfl⟩
  · rintro ⟨u, hu, hodd, rfl⟩
    exact ⟨u, hu, hodd, rfl⟩

private theorem pin_4 (Γ : Finset ℕ) : cyclePhi Γ = Γ \ oddImage Γ := rfl

private theorem pin_5 (Γ : Finset ℕ) : cyclePsi Γ = Γ ∪ oddImage Γ := rfl

-- "D and E are sets of even numbers", "|D| = w" (u ↦ 3u+1 injective).
private theorem pin_6 (Γ : Finset ℕ) (z : ℕ) (hz : z ∈ oddImage Γ) : Even z :=
  Nat.even_iff.mpr (even_of_mem_oddImage hz)

private theorem pin_7 (Γ : Finset ℕ) :
    (oddImage Γ).card = (Γ.filter fun u => u % 2 = 1).card :=
  card_oddImage Γ

-- Definition pins: the trivial cycles' odd-images and a bigger set.
#guard oddImage {1, 4, 2} = {4}
#guard oddImage {1, 2} = {4}
#guard oddImage {7, 11, 17} = {22, 34, 52}
#guard cyclePhi {1, 4, 2} = {1, 2}
#guard cyclePsi {1, 2} = {1, 4, 2}
#guard cyclePhi {3} = {3}

/-! ### The bijection (statement parts, from the claim) -/

-- Each named statement part is carried by the claim.
private theorem pin_8 : L1.phiMapsCycles := L1.claim.1
private theorem pin_9 : L1.psiMapsCycles := L1.claim.2.1
private theorem pin_10 : L1.mutuallyInverse := L1.claim.2.2.1
private theorem pin_11 : L1.oddElementsPreserved := L1.claim.2.2.2.1
private theorem pin_12 : L1.lengthArithmetic := L1.claim.2.2.2.2.1
private theorem pin_13 : L1.trivialCorrespondence := L1.claim.2.2.2.2.2.1
private theorem pin_14 : L1.noNontrivialEquiv := L1.claim.2.2.2.2.2.2.1
private theorem pin_15 : L1.oddBoundTransfer := L1.claim.2.2.2.2.2.2.2

-- "Phi maps C-cycles to T-cycles" (D written out, defeq to cyclePhi).
private theorem pin_16 (Γ : Finset ℕ) (h : IsCycle collatzC Γ) :
    IsCycle collatzT
      (Γ \ (Γ.filter fun u => u % 2 = 1).image fun u => 3 * u + 1) :=
  isCycleT_cyclePhi h

-- "Psi maps T-cycles to C-cycles" (E written out, defeq to cyclePsi).
private theorem pin_17 (Γ : Finset ℕ) (h : IsCycle collatzT Γ) :
    IsCycle collatzC
      (Γ ∪ (Γ.filter fun u => u % 2 = 1).image fun u => 3 * u + 1) :=
  isCycleC_cyclePsi h

-- "mutually inverse".
private theorem pin_18 (Γ : Finset ℕ) (h : IsCycle collatzC Γ) : cyclePsi (cyclePhi Γ) = Γ :=
  cyclePsi_cyclePhi h

private theorem pin_19 (Γ : Finset ℕ) (h : IsCycle collatzT Γ) : cyclePhi (cyclePsi Γ) = Γ :=
  cyclePhi_cyclePsi h

-- "bijections between the two sets of cycles on ℤ+": the prose claim
-- realized literally as an equivalence of the two cycle subtypes,
-- built from the four statement parts of the claim and nothing else.
private def pin_20 : {Γ : Finset ℕ // IsCycle collatzC Γ} ≃
    {Γ : Finset ℕ // IsCycle collatzT Γ} :=
  { toFun := fun p => ⟨cyclePhi p.1, L1.claim.1 p.1 p.2⟩
    invFun := fun p => ⟨cyclePsi p.1, L1.claim.2.1 p.1 p.2⟩
    left_inv := fun p => Subtype.ext (L1.claim.2.2.1.1 p.1 p.2)
    right_inv := fun p => Subtype.ext (L1.claim.2.2.1.2 p.1 p.2) }

-- "Corresponding cycles have exactly the same odd elements". The
-- statement part carries the cycle hypothesis (the prose speaks of
-- corresponding cycles); the step theorems show the preservation is
-- in fact unconditional -- a benign strengthening, pinned here.
private theorem pin_21 (Γ : Finset ℕ) :
    (cyclePhi Γ).filter (fun u => u % 2 = 1) =
      Γ.filter (fun u => u % 2 = 1) :=
  cyclePhi_filter_odd Γ

private theorem pin_22 (Γ : Finset ℕ) :
    (cyclePsi Γ).filter (fun u => u % 2 = 1) =
      Γ.filter (fun u => u % 2 = 1) :=
  cyclePsi_filter_odd Γ

-- "a C-cycle of length p with w odd elements corresponds to a
-- T-cycle of length p − w with the same w odd elements".
private theorem pin_23 (Γ : Finset ℕ) (h : IsCycle collatzC Γ) (p w : ℕ)
    (hp : Γ.card = p) (hw : (Γ.filter fun u => u % 2 = 1).card = w) :
    (cyclePhi Γ).card = p - w ∧
      ((cyclePhi Γ).filter fun u => u % 2 = 1).card = w := by
  subst hp hw
  exact ⟨card_cyclePhi h, by rw [cyclePhi_filter_odd]⟩

-- ... and the ℕ-subtraction in `lengthArithmetic` is exact (w ≤ p),
-- so the truncated form is the prose's: untruncated check.
private theorem pin_24 (Γ : Finset ℕ) (h : IsCycle collatzC Γ) :
    (cyclePhi Γ).card + (Γ.filter fun u => u % 2 = 1).card = Γ.card := by
  have h1 := card_cyclePhi h
  have h2 := Finset.card_filter_le Γ fun u => u % 2 = 1
  omega

-- Ψ direction of the length bookkeeping: p′ ↦ p′ + w′.
private theorem pin_25 (Γ : Finset ℕ) (h : IsCycle collatzT Γ) :
    (cyclePsi Γ).card = Γ.card + (Γ.filter fun u => u % 2 = 1).card :=
  card_cyclePsi h

/-! ### The trivial cycles correspond (non-vacuity witnesses) -/

private theorem pin_26 : IsCycle collatzC {1, 4, 2} := isCycleC_trivial

private theorem pin_27 : IsCycle collatzT {1, 2} := isCycleT_trivial

-- "Phi({1,4,2}) = {1,4,2} \ {4} = {1,2}" and its Ψ mirror.
private theorem pin_28 : cyclePhi {1, 4, 2} = {1, 2} := cyclePhi_trivial

private theorem pin_29 : cyclePsi {1, 2} = {1, 4, 2} := cyclePsi_trivial

-- Length bookkeeping on the trivial pair: p = 3, w = 1, p − w = 2.
#guard ({1, 4, 2} : Finset ℕ).card = 3
#guard (({1, 4, 2} : Finset ℕ).filter fun u => u % 2 = 1).card = 1
#guard (cyclePhi {1, 4, 2}).card = 3 - 1

/-! ### The consequences -/

-- "There are no nontrivial T-cycles on Z+ iff there are no
-- nontrivial C-cycles on Z+" -- transcribed in the prose's
-- no-existence form and pushed to the statement's ∀-form.
private theorem pin_30 :
    (¬ ∃ Γ : Finset ℕ, IsCycle collatzT Γ ∧ Γ ≠ {1, 2}) ↔
      ¬ ∃ Γ : Finset ℕ, IsCycle collatzC Γ ∧ Γ ≠ {1, 4, 2} := by
  push Not
  exact no_nontrivial_T_iff_no_nontrivial_C

-- "for every constant B, every nontrivial T-cycle on Z+ has at least
-- B odd elements iff every nontrivial C-cycle on Z+ does".
private theorem pin_31 (B : ℕ) :
    (∀ Γ : Finset ℕ, IsCycle collatzT Γ → Γ ≠ {1, 2} →
        B ≤ (Γ.filter fun u => u % 2 = 1).card) ↔
      ∀ Γ : Finset ℕ, IsCycle collatzC Γ → Γ ≠ {1, 4, 2} →
        B ≤ (Γ.filter fun u => u % 2 = 1).card :=
  oddCard_bound_transfer B

-- Consequence probe at B = 1: the C-side floor holds outright (every
-- C-cycle on ℤ+ contains an odd element), and the transfer then
-- produces the T-side floor -- the claim yields its own advertised
-- consequence.
private theorem c_side_odd_floor :
    ∀ Γ : Finset ℕ, IsCycle collatzC Γ → Γ ≠ {1, 4, 2} →
      1 ≤ (Γ.filter fun u => u % 2 = 1).card := by
  intro Γ h _
  obtain ⟨x, hx, hodd⟩ := exists_odd_of_isCycleC h
  exact Finset.card_pos.mpr ⟨x, Finset.mem_filter.mpr ⟨hx, hodd⟩⟩

private theorem pin_32 :
    ∀ Γ : Finset ℕ, IsCycle collatzT Γ → Γ ≠ {1, 2} →
      1 ≤ (Γ.filter fun u => u % 2 = 1).card :=
  (L1.claim.2.2.2.2.2.2.2 1).mpr c_side_odd_floor

-- Consequence probes on the packaged claim: the statement parts
-- really carry each prose clause (instantiate on the trivial pair).
private theorem pin_33 : cyclePsi (cyclePhi {1, 4, 2}) = {1, 4, 2} :=
  L1.claim.2.2.1.1 {1, 4, 2} isCycleC_trivial

private theorem pin_34 : cyclePhi (cyclePsi {1, 2}) = {1, 2} :=
  L1.claim.2.2.1.2 {1, 2} isCycleT_trivial

end Collatz
