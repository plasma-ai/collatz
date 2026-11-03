/-
Collatz/Wall/L29_DivergenceDichotomy/Statement.lean -- the statement of
claim L29 (divergence dichotomy).

Wiki claim: wiki/theory/wall/foundations/L29_divergence_dichotomy.
Statement field: C is the charter map, C(n) = n/2 for even n and 3n + 1 for odd
n, extended to the 2-adic integers Z_2 by the same
residue-branch formula (each branch is affine on its clopen
residue class, so C is continuous on Z_2). Let n_0 be a positive
integer with orbit n_k = C^k(n_0). (i) DICHOTOMY: the orbit is
bounded iff it is eventually periodic; it is unbounded iff
n_k -> infinity in the archimedean sense, and in that case all
n_k are pairwise distinct. Call such an orbit divergent.
(ii) WORKING OBJECT: for a divergent orbit the 2-adic closure
K := cl_{Z_2}{n_k : k >= 0} is compact and forward-invariant
(C(K) subset of K), and K contains every n_k, so K meets Z+ in
an unbounded set. (iii) INVARIANT CORE: for a divergent orbit
the omega-limit set Lambda := intersection over m of
cl_{Z_2}{n_k : k >= m} equals the set of 2-adic accumulation
points of {n_k}; it is nonempty, compact, and FULLY invariant,
C(Lambda) = Lambda (both inclusions); moreover
K = {n_k : k >= 0} union Lambda. Divergence is needed for the
accumulation-point description: an eventually periodic orbit
has Lambda equal to its cycle while its finite value set has no
accumulation points. (iv) DEGENERATE-POINT CRITERION (any
positive orbit; divergence not needed here): 0 in
Lambda iff sup_k v_2(n_k) = infinity iff v_2(3u + 1) is
unbounded as u ranges over the odd orbit terms, iff the odd
orbit terms accumulate 2-adically at -1/3, the unique x in Z_2
with 3x + 1 = 0; in that case -1/3 itself lies in Lambda (and
C(-1/3) = 0) [map: C on Z_2]

Rendering notes:

* `Z_2` is `ℤ_[2]` with its norm topology. "Even" is `2 ∣ x` in `ℤ_[2]`
  and "odd" its negation. `n/2` on an even point is `half y`, the `c`
  with `y = 2 * c` (unique: `ℤ_[2]` is a domain); its value `0` at odd
  `y` is junk and never read. `charterC` is the residue-branch formula on
  `ℤ_[2]`; "extended ... by the same residue-branch formula" is pinned in
  `conventions` by its agreement with `Collatz.collatzC` on the naturals,
  "each branch is affine on its clopen residue class" by the clopenness of
  the even class (the odd class is its complement), and "so C is
  continuous" by `Continuous charterC`.
* The orbit is the natural-number orbit `orbit n₀ k = collatzC^[k] n₀`;
  its points in `Z_2` are the casts `orbitPt n₀ k`. The value set
  `{n_k : k >= 0}` is `orbitSet n₀ = Set.range (orbitPt n₀)`, the tail
  `{n_k : k >= m}` is `tailSet n₀ m`, `K` is `closureK n₀` and `Lambda`
  is `omegaSet n₀`.
* (i): "bounded" is archimedean, `BoundedOrbit` (a bound `B` on every
  `n_k`); "eventually periodic" is `EventuallyPeriodic` (some `k₀` and
  period `p > 0` with `n_{k+p} = n_k` for `k >= k₀`); "n_k -> infinity in
  the archimedean sense" is `Tendsto (orbit n₀) atTop atTop`; "pairwise
  distinct" is injectivity of `k ↦ n_k`. "Divergent" is `Divergent`, the
  negation of `BoundedOrbit` (the unbounded case).
* (ii): "K meets Z+ in an unbounded set" is: for every bound `B` there is
  a positive integer `m > B` whose image lies in `K`.
* (iii): "the set of 2-adic accumulation points of {n_k}" is
  `{y | AccPt y (𝓟 (orbitSet n₀))}`, the accumulation points of the value
  SET (the prose proof's reading). "C(Lambda) = Lambda (both inclusions)"
  is the set equality `charterC '' omegaSet n₀ = omegaSet n₀`. The contrast
  sentence "an eventually periodic orbit has Lambda equal to its cycle
  while its finite value set has no accumulation points" is stated as
  `periodicContrast`: for every eventual-periodicity witness `(k₀, p)`,
  `Lambda` is the cycle `{n_k : k₀ <= k < k₀ + p}` and the accumulation
  set of the value set is empty.
* (iv): `v_2` is `padicValNat 2` (finite on the positive orbit terms);
  "sup_k v_2(n_k) = infinity" is `valUnbounded` (every bound is reached),
  and "v_2(3u + 1) is unbounded as u ranges over the odd orbit terms" is
  `oddValUnbounded`. "-1/3, the unique x in Z_2 with 3x + 1 = 0" is stated
  as `∃! x, 3 * x + 1 = 0` and the criterion is asserted for every such
  `x`. "The odd orbit terms accumulate 2-adically at -1/3" is
  `AccPt x (𝓟 (oddSet n₀))`, `oddSet n₀` the set of odd orbit terms.
  "In that case" is read as under `oddValUnbounded` (equivalent to each
  condition of the chain); `C(-1/3) = 0` holds unconditionally and is
  stated so.
* The map tag `[map: C on Z_2]` is the choice of `charterC` throughout.
-/
import Collatz.Core
import Mathlib

namespace Collatz.L29

open Filter Topology

open scoped Classical in
/-- Exact halving `y/2` on even points: the `c` with `y = 2 * c` (junk `0`
at odd `y`). -/
noncomputable def half (y : ℤ_[2]) : ℤ_[2] :=
  if h : (2 : ℤ_[2]) ∣ y then Classical.choose h else 0

open scoped Classical in
/-- The charter map `C` on `Z_2`: `x/2` on evens, `3x + 1` on odds. -/
noncomputable def charterC (x : ℤ_[2]) : ℤ_[2] :=
  if (2 : ℤ_[2]) ∣ x then half x else 3 * x + 1

/-- The orbit `n_k = C^k(n_0)` of a natural number under the charter map. -/
def orbit (n₀ : ℕ) (k : ℕ) : ℕ :=
  collatzC^[k] n₀

/-- The orbit point `n_k` as a point of `Z_2`. -/
noncomputable def orbitPt (n₀ : ℕ) (k : ℕ) : ℤ_[2] :=
  (orbit n₀ k : ℤ_[2])

/-- The value set `{n_k : k >= 0}` in `Z_2`. -/
def orbitSet (n₀ : ℕ) : Set ℤ_[2] :=
  Set.range (orbitPt n₀)

/-- The tail `{n_k : k >= m}` in `Z_2`. -/
def tailSet (n₀ : ℕ) (m : ℕ) : Set ℤ_[2] :=
  orbitPt n₀ '' Set.Ici m

/-- The 2-adic orbit closure `K := cl_{Z_2}{n_k : k >= 0}`. -/
def closureK (n₀ : ℕ) : Set ℤ_[2] :=
  closure (orbitSet n₀)

/-- The omega-limit set `Lambda := ⋂_m cl_{Z_2}{n_k : k >= m}`. -/
def omegaSet (n₀ : ℕ) : Set ℤ_[2] :=
  ⋂ m : ℕ, closure (tailSet n₀ m)

/-- The odd orbit terms, as points of `Z_2`. -/
def oddSet (n₀ : ℕ) : Set ℤ_[2] :=
  {y | ∃ k, Odd (orbit n₀ k) ∧ y = orbitPt n₀ k}

/-- The orbit is bounded (archimedean). -/
def BoundedOrbit (n₀ : ℕ) : Prop :=
  ∃ B : ℕ, ∀ k, orbit n₀ k ≤ B

/-- The orbit is eventually periodic. -/
def EventuallyPeriodic (n₀ : ℕ) : Prop :=
  ∃ k₀ p : ℕ, 0 < p ∧ ∀ k, k₀ ≤ k → orbit n₀ (k + p) = orbit n₀ k

/-- A divergent orbit: an unbounded one. -/
def Divergent (n₀ : ℕ) : Prop :=
  ¬ BoundedOrbit n₀

/-- `sup_k v_2(n_k) = infinity`. -/
def valUnbounded (n₀ : ℕ) : Prop :=
  ∀ B : ℕ, ∃ k, B ≤ padicValNat 2 (orbit n₀ k)

/-- `v_2(3u + 1)` is unbounded as `u` ranges over the odd orbit terms. -/
def oddValUnbounded (n₀ : ℕ) : Prop :=
  ∀ B : ℕ, ∃ k, Odd (orbit n₀ k) ∧ B ≤ padicValNat 2 (3 * orbit n₀ k + 1)

/-- Conventions: `C` on `Z_2` extends the charter map on the naturals, its
even residue class is clopen, and it is continuous. -/
def conventions : Prop :=
  (∀ n : ℕ, charterC (n : ℤ_[2]) = ((collatzC n : ℕ) : ℤ_[2])) ∧
  IsClopen {x : ℤ_[2] | (2 : ℤ_[2]) ∣ x} ∧
  Continuous charterC

/-- (i) "the orbit is bounded iff it is eventually periodic; it is unbounded
iff n_k -> infinity in the archimedean sense, and in that case all n_k are
pairwise distinct". -/
def dichotomy : Prop :=
  ∀ n₀ : ℕ, 0 < n₀ →
    (BoundedOrbit n₀ ↔ EventuallyPeriodic n₀) ∧
    (¬ BoundedOrbit n₀ ↔ Tendsto (orbit n₀) atTop atTop) ∧
    (¬ BoundedOrbit n₀ → Function.Injective (orbit n₀))

/-- (ii) "for a divergent orbit the 2-adic closure K is compact and
forward-invariant (C(K) subset of K), and K contains every n_k, so K meets
Z+ in an unbounded set". -/
def workingObject : Prop :=
  ∀ n₀ : ℕ, 0 < n₀ → Divergent n₀ →
    IsCompact (closureK n₀) ∧
    charterC '' closureK n₀ ⊆ closureK n₀ ∧
    (∀ k, orbitPt n₀ k ∈ closureK n₀) ∧
    ∀ B : ℕ, ∃ m : ℕ, 0 < m ∧ B < m ∧ (m : ℤ_[2]) ∈ closureK n₀

/-- (iii) "for a divergent orbit the omega-limit set Lambda equals the set of
2-adic accumulation points of {n_k}; it is nonempty, compact, and FULLY
invariant, C(Lambda) = Lambda; moreover K = {n_k : k >= 0} union Lambda". -/
def invariantCore : Prop :=
  ∀ n₀ : ℕ, 0 < n₀ → Divergent n₀ →
    omegaSet n₀ = {y | AccPt y (𝓟 (orbitSet n₀))} ∧
    (omegaSet n₀).Nonempty ∧
    IsCompact (omegaSet n₀) ∧
    charterC '' omegaSet n₀ = omegaSet n₀ ∧
    closureK n₀ = orbitSet n₀ ∪ omegaSet n₀

/-- (iii), contrast: "an eventually periodic orbit has Lambda equal to its
cycle while its finite value set has no accumulation points". -/
def periodicContrast : Prop :=
  ∀ n₀ : ℕ, 0 < n₀ → ∀ k₀ p : ℕ, 0 < p →
    (∀ k, k₀ ≤ k → orbit n₀ (k + p) = orbit n₀ k) →
    omegaSet n₀ = orbitPt n₀ '' Set.Ico k₀ (k₀ + p) ∧
    {y | AccPt y (𝓟 (orbitSet n₀))} = ∅

/-- (iv) "0 in Lambda iff sup_k v_2(n_k) = infinity iff v_2(3u + 1) is
unbounded as u ranges over the odd orbit terms, iff the odd orbit terms
accumulate 2-adically at -1/3, the unique x in Z_2 with 3x + 1 = 0; in that
case -1/3 itself lies in Lambda (and C(-1/3) = 0)", for any positive
orbit. -/
def degenerateCriterion : Prop :=
  (∃! x : ℤ_[2], 3 * x + 1 = 0) ∧
  ∀ x : ℤ_[2], 3 * x + 1 = 0 →
    charterC x = 0 ∧
    ∀ n₀ : ℕ, 0 < n₀ →
      ((0 : ℤ_[2]) ∈ omegaSet n₀ ↔ valUnbounded n₀) ∧
      (valUnbounded n₀ ↔ oddValUnbounded n₀) ∧
      (oddValUnbounded n₀ ↔ AccPt x (𝓟 (oddSet n₀))) ∧
      (oddValUnbounded n₀ → x ∈ omegaSet n₀)

/-- The full claim: the conventions of the 2-adic charter map, the
dichotomy, the working object, the invariant core with its periodic
contrast, and the degenerate-point criterion. -/
def statement : Prop :=
  conventions ∧ dichotomy ∧ workingObject ∧ invariantCore ∧ periodicContrast ∧
    degenerateCriterion

end Collatz.L29
