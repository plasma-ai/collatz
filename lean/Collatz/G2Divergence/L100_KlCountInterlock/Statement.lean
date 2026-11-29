/-
Collatz/G2Divergence/L100_KlCountInterlock/Statement.lean -- the statement of
claim L100 (KL-Count interlock).

Wiki claim: wiki/theory/g2_divergence/kl/L100_kl_count_interlock.
Statement field: Class A, the backward package BX(eps, K), the engine floor, and
  the two-track witness S_W with its piecewise conjugacy labels are
  those of L32, L96, L97, L49, and L99; s~ = s + 2 C1. (I) SCHEMA.
  A class-A member S = (X, T, s, pi) carrying labels lambda (any BX
  level >= 1), with s >= 1, satisfies KL-Count(theta, c) if for
  EVERY root u with lambda_1(u) != 0 and EVERY real x >= s(u):
  #{v in Anc(u) : s(v) <= x} >= c (x/s(u))^theta -- every
  unit-label root, no exceptional roots, all x from the root's own
  size on, absolute constants. (II) LEMMA GT (grade transfer,
  exact): if S satisfies BX(eps, 2) with Ax2 constant C1 and
  s >= 1, and Anc(u) contains a non-periodic unit-label point w
  with s~(w) <= 16 s(u), then #{v in Anc(u) : s(v) <= x} >=
  (1/4) (x/s(u))^(1/4) for ALL real x >= s(u); the self-witness
  case w = u covers every non-periodic unit-label root whenever
  C1 <= 7. (III) THEOREM: S_W satisfies KL-Count(1/4, 1/4) at
  EVERY unit-label root -- hypothetical cycles included, via the
  odd-minimum witness w = (track image of) 3m + 1 with ratio
  certificates <= 16 in exact integers -- and hence, by pointwise
  subsumption ((x/s)^(1/4) >= (x/s)^(9/40) for x >= s), the grade
  KL-Count(9/40, 1/4). The pair (9/40, 1/4) is the L40 grade,
  referenced solely to fix the target constants; L40's truth is
  never consumed. (III') Genuine T and T_minus likewise satisfy
  KL-Count(1/4, 1/4) at every unit root, hypothetical cycles
  included (witness w = 2 T(m) = 3m + eps at the odd cycle minimum
  m). (IV) VERDICT: SATISFIABLE -- KL-Count at the L40 grade holds
  in class A JOINTLY with the full package BX(eps, K) at every
  level, Ax1-Ax3 with uniform O(1) itinerary discrepancy, and a
  model-internal bad set of lower density >= 1/5 (witness S_W,
  which carries the strictly stronger native grade
  KL-Count(1/4, 1/4)): counting floors at that grade, even
  root-uniform and even on top of the full backward package,
  cannot ALONE empty the exceptional set. [map: shortcut-form
  class members; the L40 grade is a charter-map calibration,
  deliberately not translated]

Rendering notes:

* Class A is `L32.ParitySystem` (`X : Type`; `s ≥ 1` is its field `s_pos`),
  BX is L96's `IsLabeling` / `BX` with `Labels X`, `s~` is L96's `sTilde`
  (`s + 2 C1` with the system's field `C1`), `Anc` is L96's `ancestors`, "non-periodic"
  is L97's `NonPeriodic`, and `#` is `Set.ncard` (the counted sets are finite by
  Ax1, so no value is a junk value). Every inequality is in `ℝ` with real powers.
* (I) is `KLCount S lam θ c`: for every `u` with `lam 1 u ≠ 0` (unit label,
  `lam 1 u` in `ZMod (3 ^ 1)`) and every real `x ≥ s u`,
  `c (x / s u) ^ θ ≤ #{v ∈ Anc u : s v ≤ x}`. The labels `lam` are an argument;
  each clause below that asserts a count floor carries its labels as a BX
  labeling (`IsLabeling` at the level the clause names) or as the labels of the
  member it names.
* (II) is for every `S`, every integer `eps` with `3 ∤ eps` and every `lam` with
  `IsLabeling S eps 2 lam` (BX(eps, 2), the labels named since "unit-label"
  refers to `lambda_1`); "Ax2 constant `C1`" is the field `S.C1`, which every
  admissible constant instantiates. `w` is any point of `ancestors S.T u` that is
  `NonPeriodic` with `lam 1 w ≠ 0` and `sTilde S w ≤ 16 s(u)`; the conclusion is
  the `(1/4)(x/s u)^(1/4)` floor for every real `x ≥ s u`, together with its
  pointwise subsumption `(1/4)(x/s u)^(9/40)` (the card's corollary in (III)).
  The self-witness case is its own clause: `S.C1 ≤ 7` gives the floor at every
  `NonPeriodic` `u` with `lam 1 u ≠ 0`.
* (III) is `S_W` as in L99: `IsTrackSystem fMap5 gMap S` with constants
  `(C0, C1, C2) = (1, 4, 2)` (the existence of such a system is stated, as in L99),
  carrying the labels `IndexLabels fMap5 gMap lam` (`lambda_k(x) = (track index of
  x) mod 3^k`, L99), at every unit-label root, without any restriction to
  non-periodic roots, so hypothetical cycles are covered. The floors are
  `KLCount S lam (1/4) (1/4)` and `KLCount S lam (9/40) (1/4)`.
* (III') genuine `T` is `Tb 1 (fun _ => 1)` and `T_minus` is `Tb 1 (fun _ => -1)`,
  as members `S : ParitySystem ↥pointSet` with `IsSystemOf pointSet 1 b S` (L33);
  the labels are the natural labels `natLam`; the constant `C1` of the member is
  not restricted (the floor does not depend on it), and the existence of a member
  is stated for each sign. The floor is `KLCount S natLam (1/4) (1/4)`.
* (IV) "SATISFIABLE ... JOINTLY" is the existence of `S_W` (constants as above)
  with `BXAxioms` (L99: BX(eps, K) at every level `K ≥ 1` including infinity and
  every unit `eps`, and uniform `O(1)` itinerary discrepancy `UniformDiscrepancy S
  c`; Ax1-Ax3 are fields of `ParitySystem`), the lower natural and lower
  logarithmic density of its bad set at least `1/5` (L49's `lowerDensity`,
  `lowerLogDensity`), and labels `lam` that are `IndexLabels` and witness BX(+1,
  infinity) (`IsLabeling S 1 ⊤ lam`) at which both `KLCount S lam (1/4) (1/4)` and
  `KLCount S lam (9/40) (1/4)` hold.
* The closing "counting floors ... cannot ALONE empty the exceptional set" (the
  card's meta-form: a proof that the exceptional set is empty or null must consume an
  input outside Ax1-Ax3 + BX + KL-Count) is read semantically as in L49 and L99:
  `KLMember θ c` is the class of members satisfying `BXAxioms` and carrying
  BX(+1, infinity) labels with `KLCount θ c`, and `NoEmptyOrNull Γ` says that no
  property `P` true in every `Γ`-member entails, for every member, that the
  exceptional set `badSet S` (L49's bad set) is empty, nor that it is null in natural
  or in logarithmic density. It is stated for the grades `(9/40, 1/4)` (the L40
  grade) and `(1/4, 1/4)`.
* The L40 grade is only the pair of constants `(9/40, 1/4)`; nothing about L40 is
  stated or used. Everything is stated for every `X : Type`.
-/
import Mathlib
import Collatz.Core
import Collatz.G2Divergence.L32_ClassAStatistics.Statement
import Collatz.G2Divergence.L33_TminusCycleExclusionKill.Statement
import Collatz.G2Divergence.L49_TwoTrackWitness.Statement
import Collatz.G2Divergence.L96_BackwardPackageBx.Statement
import Collatz.G2Divergence.L97_BackwardTreeFloor.Statement
import Collatz.G2Divergence.L99_SwFullPackage.Statement

namespace Collatz.L100

open Collatz.L32 Collatz.L33 Collatz.L49 Collatz.L96 Collatz.L97 Collatz.L99

/-- `KL-Count(θ, c)` for the labels `lam`: for every unit-label root `u` and every
real `x ≥ s u`, `#{v ∈ Anc u : s v ≤ x} ≥ c (x / s u)^θ`. -/
def KLCount {X : Type} (S : ParitySystem X) (lam : Labels X) (θ c : ℝ) : Prop :=
  ∀ u : X, lam 1 u ≠ 0 → ∀ x : ℝ, (S.s u : ℝ) ≤ x →
    c * (x / (S.s u : ℝ)) ^ θ ≤
      ({v : X | v ∈ ancestors S.T u ∧ (S.s v : ℝ) ≤ x}.ncard : ℝ)

/-- The members satisfying the full backward package (`BXAxioms`) and carrying
BX(+1, infinity) labels with `KL-Count(θ, c)`. -/
def KLMember (θ c : ℝ) (X : Type) (S : ParitySystem X) : Prop :=
  BXAxioms X S ∧ ∃ lam : Labels X, IsLabeling S 1 ⊤ lam ∧ KLCount S lam θ c

/-- No property `P` true in every `Γ`-member entails, for every member, that the
exceptional set `badSet` is empty, nor that it is null in natural or logarithmic
density. -/
def NoEmptyOrNull (Γ : (X : Type) → ParitySystem X → Prop) : Prop :=
  ∀ P : (X : Type) → ParitySystem X → Prop,
    (∀ (X : Type) (S : ParitySystem X), Γ X S → P X S) →
    (¬ ∀ (X : Type) (S : ParitySystem X), P X S → badSet S = ∅) ∧
    ¬ ∀ (X : Type) (S : ParitySystem X), P X S →
      (HasNaturalDensity S.s (badSet S) 0 ∨ HasLogDensity S.s (badSet S) 0)

/-- The statement of claim L100. -/
def statement : Prop :=
  -- (II) Lemma GT and the self-witness case
  ((∀ (X : Type) (S : ParitySystem X) (eps : ℤ) (lam : Labels X),
      ¬ (3 : ℤ) ∣ eps → IsLabeling S eps 2 lam →
      ∀ u w : X, w ∈ ancestors S.T u → NonPeriodic S.T w → lam 1 w ≠ 0 →
        sTilde S w ≤ 16 * (S.s u : ℝ) →
        ∀ x : ℝ, (S.s u : ℝ) ≤ x →
          (1 / 4 : ℝ) * (x / (S.s u : ℝ)) ^ (1 / 4 : ℝ) ≤
            ({v : X | v ∈ ancestors S.T u ∧ (S.s v : ℝ) ≤ x}.ncard : ℝ) ∧
          (1 / 4 : ℝ) * (x / (S.s u : ℝ)) ^ (9 / 40 : ℝ) ≤
            ({v : X | v ∈ ancestors S.T u ∧ (S.s v : ℝ) ≤ x}.ncard : ℝ)) ∧
    (∀ (X : Type) (S : ParitySystem X) (eps : ℤ) (lam : Labels X),
      ¬ (3 : ℤ) ∣ eps → IsLabeling S eps 2 lam → S.C1 ≤ 7 →
      ∀ u : X, NonPeriodic S.T u → lam 1 u ≠ 0 →
        ∀ x : ℝ, (S.s u : ℝ) ≤ x →
          (1 / 4 : ℝ) * (x / (S.s u : ℝ)) ^ (1 / 4 : ℝ) ≤
            ({v : X | v ∈ ancestors S.T u ∧ (S.s v : ℝ) ≤ x}.ncard : ℝ))) ∧
  -- (III) S_W carries the grade at every unit-label root
  ((∃ S : ParitySystem ℕ+, IsTrackSystem fMap5 gMap S ∧
      S.C0 = 1 ∧ S.C1 = 4 ∧ S.C2 = 2) ∧
    ∀ S : ParitySystem ℕ+, IsTrackSystem fMap5 gMap S →
      S.C0 = 1 → S.C1 = 4 → S.C2 = 2 →
      ∀ lam : Labels ℕ+, IndexLabels fMap5 gMap lam →
        KLCount S lam (1 / 4) (1 / 4) ∧ KLCount S lam (9 / 40) (1 / 4)) ∧
  -- (III') genuine T and T_minus
  (((∃ S : ParitySystem ↥pointSet, IsSystemOf pointSet 1 (fun _ => (1 : ℤ)) S) ∧
      ∀ S : ParitySystem ↥pointSet, IsSystemOf pointSet 1 (fun _ => (1 : ℤ)) S →
        KLCount S natLam (1 / 4) (1 / 4)) ∧
    ((∃ S : ParitySystem ↥pointSet, IsSystemOf pointSet 1 (fun _ => (-1 : ℤ)) S) ∧
      ∀ S : ParitySystem ↥pointSet, IsSystemOf pointSet 1 (fun _ => (-1 : ℤ)) S →
        KLCount S natLam (1 / 4) (1 / 4))) ∧
  -- (IV) the verdict
  ((∃ S : ParitySystem ℕ+, IsTrackSystem fMap5 gMap S ∧
      S.C0 = 1 ∧ S.C1 = 4 ∧ S.C2 = 2 ∧ BXAxioms ℕ+ S ∧
      (∃ lam : Labels ℕ+, IndexLabels fMap5 gMap lam ∧ IsLabeling S 1 ⊤ lam ∧
        KLCount S lam (1 / 4) (1 / 4) ∧ KLCount S lam (9 / 40) (1 / 4)) ∧
      ENNReal.ofReal (1 / 5) ≤ lowerDensity S.s (badSet S) ∧
      ENNReal.ofReal (1 / 5) ≤ lowerLogDensity S.s (badSet S)) ∧
    NoEmptyOrNull (KLMember (9 / 40) (1 / 4)) ∧
    NoEmptyOrNull (KLMember (1 / 4) (1 / 4)))

end Collatz.L100
