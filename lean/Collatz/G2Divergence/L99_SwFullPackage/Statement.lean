/-
Collatz/G2Divergence/L99_SwFullPackage/Statement.lean -- the statement of
claim L99 (S_W full package).

Wiki claim: wiki/theory/g2_divergence/kl/L99_sw_full_package.
Statement field: Class A of (2,3) parity systems and its axioms Ax1 (counting,
  constant C0), Ax2 (branch geometry, constant C1), Ax3 (itinerary
  equidistribution, constant C2) are those of L32; the backward
  package BX(eps, K) (label axioms BX0-BX3 with unit gauge eps and
  level K, the eps-gauge lemma, the even/odd backward maps E and O)
  is that of L96; the engine floor is L97(i); the two-track witness
  S_W = (Z+, T, s = id, pi) with constants (C0, C1, C2) = (1, 4, 2)
  -- tracks F = 5 Z+ (planted cycle {5, 10}) and G = Z+ minus 5 Z+
  (order isomorphism g(4q + r) = 5q + r, r in {1, 2, 3, 4}; true
  cycle {1, 2}), each conjugate to the genuine shortcut map T0 --
  and its variants S_W' (parity-preserving) and S_W(m) are those of
  L49. Then: (i) FULL COMPLIANCE: S_W satisfies BX(+1, K) for EVERY
  level K in {1, 2, ...} union {infinity}, with the piecewise
  conjugacy labels lambda_k(x) = (track index of x) mod 3^k -- and
  hence, by the gauge lemma, BX(eps, K) for every unit eps -- with
  the backward maps explicitly E(5n) = 10n, E(g(n)) = g(2n), and O
  defined exactly at index = 2 mod 3, where O(5n) = 5 (2n - 1)/3
  and O(g(n)) = g((2n - 1)/3). (ii) BOTH ATTRACTORS FLOORED: with
  s~ = s + 2 C1 = s + 8, the engine applies to the off-cycle
  unit-label roots 20 (basin of the planted cycle) and 4 (basin of
  the true cycle): #{z in Anc(20) : z <= x} >= (1/2) (x/28)^(1/4)
  for all x >= 28, and #{z in Anc(4) : z <= x} >= (1/2)
  (x/12)^(1/4) for all x >= 12. (iii) VARIANTS: S_W' satisfies
  BX(+1, K) for all K likewise (and Ax-P); S_W(m) satisfies
  BX(+1, K) for all K likewise, with C1 = 11m. (iv) ATLAS
  CONSEQUENCE: Ax1-Ax3 + BX(eps, K) at all levels K, all unit eps,
  + uniform O(1) itinerary discrepancy are JOINTLY consistent with
  a bad set of lower density >= 1/5 -- and, via S_W(m) with Ax-P
  added, of lower density >= 1 - 1/m for every m >= 3 -- so no
  statement derivable from these axioms, at any level including
  infinity, can prove that a member's bad set is empty or
  density-null, or that its attractor is unique. Moreover no raw
  residue labeling mu_k(x) = x mod 3^k satisfies BX2 for S_W: the
  package's labels are structural (conjugacy-invariant), not
  arithmetic. [map: model member S_W over the genuine shortcut map
  T0; everything shortcut-form]

Rendering notes:

* Class A is `L32.ParitySystem`, BX is L96's `IsLabeling` / `BX`, the engine
  floor is L97's, and the witnesses are L49's: the ground set is `ℕ+`, the
  tracks are the relabelings `fMap5` (`n ↦ 5 n`) and `gMap` (`g`), and
  `IsTrackSystem φF φG S` with the constants says `S` is `S_W` (`φG = gMap`,
  constants `(1, 4, 2)`), `S_W'` (`φG = hMap`, constants `(1, 6, 8)`, the card's
  L49(d)) or the member of `FamilySpec m` (`S_W(m)`, constants `(1, 11 m, 2)`).
  Each clause states the existence of the member (L49) and then the compliance
  for every system with that specification.
* The conjugacy labels `lambda_k(x) = (track index of x) mod 3^k` are
  `IndexLabels φF φG lam`: `lam k x = (n : ZMod (3 ^ k))` whenever
  `x = φF n` or `x = φG n` (every point of `ℕ+` has exactly one such index).
  BX(+1, K) is `IsLabeling S 1 K lam` and "for every level `K` in
  `{1, 2, ...} ∪ {∞}`" is `K : ℕ∞` with `1 ≤ K` (`K = ⊤` is infinity: all
  levels coherent, which is the `Z_3`-valued label). "Hence by the gauge lemma
  BX(eps, K) for every unit eps" is `BX S eps K` for every `eps` with `3 ∤ eps`.
* The backward maps (`BackwardMaps S φ`) are stated on the index `n` of
  `x = φ n`: the even-type preimages of `x` are exactly `φ (2 n)`
  (`E(5 n) = 5 (2 n) = 10 n`, `E(g(n)) = g(2 n)`), and an odd-type preimage
  exists iff `n % 3 = 2`, and then is exactly `φ ((2 n - 1)/3)`
  (`O(5 n) = 5 (2 n - 1)/3`, `O(g(n)) = g((2 n - 1)/3)`); division is natural
  division, exact since `n % 3 = 2`.
* Part (ii) (`RootFloor`): the root `u` has index `4` (`20 = 5 * 4`,
  `4 = g(4)`), so its label is `(4 : ZMod 3) ≠ 0` (unit-label); `u` is
  non-periodic (L97's `NonPeriodic`) one step from the two-cycle `{a, b}`
  (`{5, 10}` planted resp. `{1, 2}` true) that `S.T` swaps; `s~ = s + 2 C1`
  (L96's `sTilde`) of `u` is `28` resp. `12`; `Anc(u)` (L96's `ancestors`)
  lies in the basin of the cycle (every `z` reaches `a` or `b`); and the floor
  `(1/2) (x/s~)^(1/4) ≤ #{z ∈ Anc(u) : s z ≤ x}` holds for every real
  `x ≥ s~` (`#` is `Set.ncard`, as in L97).
* Part (iii): for `S_W'` and `S_W(m)` the compliance is `FullCompliance` (the
  labels `IndexLabels`, BX(+1, K) at every level, and BX(eps, K) for every unit
  eps) together with `AxP`; `S_W(m)` is stated for every `m ≥ 3`, with
  `C1 = 11 m` carried by `FamilySpec`.
* Part (iv): "jointly consistent" is the existence of one member satisfying
  `BXAxioms` (BX(eps, K) at all levels and unit eps, and `UniformDiscrepancy S c`
  for some `c`, the uniform `O(1)` discrepancy; Ax1-Ax3 are the fields of
  `ParitySystem`) together with the lower density bound of its bad set
  (`ENNReal.ofReal (1/5)` for `S_W`, in lower natural and lower logarithmic
  density; `ENNReal.ofReal (1 - 1/m)` for `S_W(m)` with `AxP`, in lower natural
  density).
  "No statement derivable from these axioms" is read semantically as in L49:
  `NoGo Γ` says that for every property `P` of members that holds in every
  `Γ`-member, `P` does not entail for every member that `badSet` is empty, nor
  null in natural or logarithmic density, nor that the lower density is bounded
  away from `1`, nor `UniqueCycle` (L33's reading of "its attractor is unique":
  any two periodic points lie in one cycle). It is stated for `Γ = BXAxioms` and
  for `BXAxioms` with `AxP` added.
* "No raw residue labeling `mu_k(x) = x mod 3^k` satisfies BX2 for S_W" is
  `RawResidueFails`: for every integer `eps` and every level `K ≥ 1`, L96's
  `Transport S eps K` fails for the labels `k, x ↦ (x : ZMod (3 ^ k))`.
* Everything is stated over `X : Type`.
-/
import Mathlib
import Collatz.Core
import Collatz.G2Divergence.L32_ClassAStatistics.Statement
import Collatz.G2Divergence.L33_TminusCycleExclusionKill.Statement
import Collatz.G2Divergence.L49_TwoTrackWitness.Statement
import Collatz.G2Divergence.L96_BackwardPackageBx.Statement
import Collatz.G2Divergence.L97_BackwardTreeFloor.Statement

namespace Collatz.L99

open Collatz.L32 Collatz.L33 Collatz.L49 Collatz.L96 Collatz.L97

/-- The conjugacy labels: `lam k x = (track index of x) mod 3^k`, the index of
`x = φF n` or `x = φG n` being `n`. -/
def IndexLabels (φF φG : ℕ → ℕ) (lam : Labels ℕ+) : Prop :=
  ∀ (k : ℕ) (x : ℕ+) (n : ℕ),
    ((x : ℕ) = φF n → lam k x = (n : ZMod (3 ^ k))) ∧
    ((x : ℕ) = φG n → lam k x = (n : ZMod (3 ^ k)))

/-- Full compliance of the two-track system `S` over `φF`, `φG`: for every level
`K ≥ 1` (infinity included) the index labels witness BX(+1, K), and BX(eps, K)
holds for every unit eps. -/
def FullCompliance (S : ParitySystem ℕ+) (φF φG : ℕ → ℕ) : Prop :=
  ∀ K : ℕ∞, 1 ≤ K →
    (∃ lam : Labels ℕ+, IndexLabels φF φG lam ∧ IsLabeling S 1 K lam) ∧
    ∀ eps : ℤ, ¬ (3 : ℤ) ∣ eps → BX S eps K

/-- The backward maps on the track `φ`, in index form: the even-type preimage
of `φ n` is `φ (2 n)`; an odd-type preimage exists iff `n % 3 = 2` and is then
`φ ((2 n - 1)/3)`. -/
def BackwardMaps (S : ParitySystem ℕ+) (φ : ℕ → ℕ) : Prop :=
  ∀ (x y : ℕ+) (n : ℕ), (x : ℕ) = φ n →
    ((S.pi y = 0 ∧ S.T y = x) ↔ (y : ℕ) = φ (2 * n)) ∧
    ((S.pi y = 1 ∧ S.T y = x) ↔ (n % 3 = 2 ∧ (y : ℕ) = φ ((2 * n - 1) / 3)))

/-- The root `u` of index `4`, one step from the swapped two-cycle `{a, b}`,
is non-periodic, has shifted size `st`, its backward tree lies in the basin of
the cycle, and it carries the engine floor. -/
def RootFloor (S : ParitySystem ℕ+) (u : ℕ+) (st : ℝ) (a b : ℕ) : Prop :=
  ((4 : ℕ) : ZMod (3 ^ 1)) ≠ 0 ∧
  (∀ z : ℕ+, (z : ℕ) = a → (S.T z : ℕ) = b) ∧
  (∀ z : ℕ+, (z : ℕ) = b → (S.T z : ℕ) = a) ∧
  (S.T u : ℕ) = b ∧
  NonPeriodic S.T u ∧
  sTilde S u = st ∧
  (∀ z ∈ ancestors S.T u, ∃ m : ℕ, ((S.T^[m] z : ℕ+) : ℕ) = a ∨ ((S.T^[m] z : ℕ+) : ℕ) = b) ∧
  ∀ x : ℝ, st ≤ x →
    (1 / 2 : ℝ) * (x / st) ^ (1 / 4 : ℝ) ≤
      ({z : ℕ+ | z ∈ ancestors S.T u ∧ (S.s z : ℝ) ≤ x}.ncard : ℝ)

/-- BX(eps, K) at every level `K ≥ 1` (infinity included) and every unit eps. -/
def AllLevelsBX {X : Type} (S : ParitySystem X) : Prop :=
  ∀ (eps : ℤ) (K : ℕ∞), ¬ (3 : ℤ) ∣ eps → 1 ≤ K → BX S eps K

/-- The axioms of the atlas: BX at all levels and unit eps, and uniform `O(1)`
itinerary discrepancy (Ax1-Ax3 are the fields of `ParitySystem`). -/
def BXAxioms (X : Type) (S : ParitySystem X) : Prop :=
  AllLevelsBX S ∧ ∃ c : ℝ, UniformDiscrepancy S c

/-- No property `P` that holds in every `Γ`-member entails, for every member,
that the bad set is empty, null in natural or logarithmic density, that its
lower density is bounded away from `1`, or that the attractor is unique. -/
def NoGo (Γ : (X : Type) → ParitySystem X → Prop) : Prop :=
  NoDensityBound Γ ∧
  ∀ P : (X : Type) → ParitySystem X → Prop,
    (∀ (X : Type) (S : ParitySystem X), Γ X S → P X S) →
    (¬ ∀ (X : Type) (S : ParitySystem X), P X S → badSet S = ∅) ∧
    ¬ ∀ (X : Type) (S : ParitySystem X), P X S → UniqueCycle S

/-- The raw residue labels `mu_k(x) = x mod 3^k` fail BX2 for every `eps`
and every level `K ≥ 1`. -/
def RawResidueFails (S : ParitySystem ℕ+) : Prop :=
  ∀ (eps : ℤ) (K : ℕ∞), 1 ≤ K →
    ¬ Transport S eps K (fun k x => ((x : ℕ) : ZMod (3 ^ k)))

/-- The statement of claim L99. -/
def statement : Prop :=
  -- (i) full compliance of `S_W`, the backward maps, the raw-residue failure
  ((∃ S : ParitySystem ℕ+, IsTrackSystem fMap5 gMap S ∧
      S.C0 = 1 ∧ S.C1 = 4 ∧ S.C2 = 2) ∧
    ∀ S : ParitySystem ℕ+, IsTrackSystem fMap5 gMap S →
      S.C0 = 1 → S.C1 = 4 → S.C2 = 2 →
      (FullCompliance S fMap5 gMap ∧
        BackwardMaps S fMap5 ∧ BackwardMaps S gMap ∧ RawResidueFails S) ∧
      -- (ii) both attractors floored
      ((∀ u : ℕ+, (u : ℕ) = 20 → RootFloor S u 28 5 10) ∧
        (∀ u : ℕ+, (u : ℕ) = 4 → RootFloor S u 12 1 2))) ∧
  -- (iii) the variants
  ((∃ S : ParitySystem ℕ+, IsTrackSystem fMap5 hMap S ∧
      S.C0 = 1 ∧ S.C1 = 6 ∧ S.C2 = 8) ∧
    ∀ S : ParitySystem ℕ+, IsTrackSystem fMap5 hMap S →
      S.C0 = 1 → S.C1 = 6 → S.C2 = 8 →
      FullCompliance S fMap5 hMap ∧ AxP S) ∧
  (∀ m : ℕ, 3 ≤ m →
    (∃ S : ParitySystem ℕ+, FamilySpec m S) ∧
    ∀ S : ParitySystem ℕ+, FamilySpec m S →
      FullCompliance S (phiFMap m) (phiGMap m)) ∧
  -- (iv) the atlas consequence
  ((∃ S : ParitySystem ℕ+, IsTrackSystem fMap5 gMap S ∧
      S.C0 = 1 ∧ S.C1 = 4 ∧ S.C2 = 2 ∧ BXAxioms ℕ+ S ∧
      ENNReal.ofReal (1 / 5) ≤ lowerDensity S.s (badSet S) ∧
      ENNReal.ofReal (1 / 5) ≤ lowerLogDensity S.s (badSet S)) ∧
    (∀ m : ℕ, 3 ≤ m → ∃ S : ParitySystem ℕ+, FamilySpec m S ∧ AxP S ∧ BXAxioms ℕ+ S ∧
      ENNReal.ofReal (1 - 1 / (m : ℝ)) ≤ lowerDensity S.s (badSet S)) ∧
    NoGo (fun X S => BXAxioms X S) ∧
    NoGo (fun X S => AxP S ∧ BXAxioms X S))

end Collatz.L99
