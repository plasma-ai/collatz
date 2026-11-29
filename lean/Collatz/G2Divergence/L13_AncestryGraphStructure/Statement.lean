/-
Collatz/G2Divergence/L13_AncestryGraphStructure/Statement.lean -- the
statement of claim L13 (ancestry graph structure).

Wiki claim: wiki/theory/g2_divergence/c1/L13_ancestry_graph_structure.
Statement field: Let C be the charter map on Z_{>=1} (C(n) = n/2 for even n, 3n+1
for odd n) and Anc(1) = { n in Z_{>=1} : C^k(n) = 1 for some
k >= 0 }. (a) The unique C-periodic orbit meeting Anc(1) is
1 -> 4 -> 2 -> 1, of exact period 3. (b) C maps Anc(1) onto
Anc(1), and the functional graph of C restricted to Anc(1)
consists of the 3-cycle {1, 2, 4} together with disjoint trees
attached to it; the unique tree attachment point is 4, whose
non-cycle preimage is 8, so Anc(1) = {1, 2, 4} u Tree(8) where
Tree(8) = { n : the C-orbit of n passes through 8 }. (c) If
m in Z_{>=1} with 3 | m, the complete backward tree above m is
exactly the ray { 2^k m : k >= 0 }: every C-ancestor of m is 2^k m
for some k >= 0, and #{ n <= x : n is a C-ancestor of m } =
floor(log_2(x/m)) + 1 exactly for every x >= m (a counting
equality; log_2 is the integer floor-log). (d) 3 in Anc(1).
[map: C]

Rendering notes:

* `C` is the corpus charter map `collatzC` on `ℕ`, `Z_{>=1}` is
  `{n : ℕ | 1 ≤ n}`, and `Anc` is `Anc(1)`. `C^k` is `collatzC^[k]`.
* "C-ancestor of m" and "the orbit passes through r" are read
  reflexively (`k = 0` allowed), as in the definition of `Anc(1)` and
  the "+1" of the count: `ancestors m = {n ≥ 1 | C^k n = m, some k}`,
  `Tree r = {n ≥ 1 | C^k n = r, some k}`.
* (a) "periodic orbit meeting `Anc(1)`" is a point `x ∈ Anc` with
  `C^p x = x` for some `p ≥ 1`; "the unique ... orbit is
  1 -> 4 -> 2 -> 1" is `C 1 = 4`, `C 4 = 2`, `C 2 = 1` and that the
  orbit `{C^i x | i}` of every such `x` is `{1, 4, 2}`; "exact period 3"
  is `Function.minimalPeriod collatzC 1 = 3`.
* (b) "C maps Anc(1) onto Anc(1)" is `collatzC '' Anc = Anc`. The
  functional graph has out-degree 1 at every node (`C`). "Disjoint trees
  attached to the cycle" is rendered by its content: a tree root is a
  non-cycle node of `Anc` whose image lies on the cycle (`IsRoot`);
  for every root `r`, `Tree r` lies in `Anc` off the cycle, contains `r`,
  is closed under `C` away from `r`, every node reaches `r` by the
  definition of `Tree`, and `Tree r` contains no periodic point (so the
  parent map `C` makes it a tree with root `r`: acyclic, with a finite
  path to `r` from every node); distinct roots have disjoint trees; and
  every non-cycle node of `Anc` lies in some root's tree. "The unique
  attachment point is 4, whose non-cycle preimage is 8" is the
  computation of the non-cycle preimages in `Anc` of each cycle node
  (none for 1 and 2, exactly `{8}` for 4) together with `{r | IsRoot r} = {8}`;
  the decomposition is `Anc = {1, 2, 4} ∪ Tree 8`.
* (c) "the complete backward tree above m is exactly the ray" is the set
  equality `ancestors m = {2^k m | k}`, which contains both stated
  directions. `floor(log_2(x/m))` is `Int.log 2 ((x : ℚ) / m)` (the integer
  floor-log of a rational), the count is the `ncard` of the ancestors
  `≤ x`, and the equality is stated in `ℤ`.
-/
import Mathlib.Data.Set.Card
import Mathlib.Data.Rat.Floor
import Mathlib.Data.Int.Log
import Mathlib.Dynamics.PeriodicPts.Defs
import Collatz.Core

namespace Collatz.L13

/-- `Anc(1) = {n ≥ 1 | C^k n = 1 for some k ≥ 0}`. -/
def Anc : Set ℕ :=
  {n : ℕ | 1 ≤ n ∧ ∃ k : ℕ, collatzC^[k] n = 1}

/-- The 3-cycle `{1, 2, 4}`. -/
def cycle3 : Set ℕ :=
  {1, 2, 4}

/-- The forward `C`-orbit `{C^i x | i ≥ 0}` of `x`. -/
def orbit (x : ℕ) : Set ℕ :=
  {y : ℕ | ∃ i : ℕ, collatzC^[i] x = y}

/-- `Tree r = {n ≥ 1 | the C-orbit of n passes through r}`. -/
def Tree (r : ℕ) : Set ℕ :=
  {n : ℕ | 1 ≤ n ∧ ∃ k : ℕ, collatzC^[k] n = r}

/-- A tree root: a non-cycle node of `Anc(1)` whose image lies on the
3-cycle. -/
def IsRoot (r : ℕ) : Prop :=
  r ∈ Anc ∧ r ∉ cycle3 ∧ collatzC r ∈ cycle3

/-- The C-ancestors of `m` (reflexive): `{n ≥ 1 | C^k n = m, some k ≥ 0}`. -/
def ancestors (m : ℕ) : Set ℕ :=
  {n : ℕ | 1 ≤ n ∧ ∃ k : ℕ, collatzC^[k] n = m}

/-- (a) "The unique C-periodic orbit meeting Anc(1) is 1 -> 4 -> 2 -> 1,
of exact period 3". -/
def uniquePeriodicOrbit : Prop :=
  collatzC 1 = 4 ∧ collatzC 4 = 2 ∧ collatzC 2 = 1 ∧
    Function.minimalPeriod collatzC 1 = 3 ∧
    ∀ x : ℕ, x ∈ Anc → (∃ p : ℕ, 0 < p ∧ collatzC^[p] x = x) →
      orbit x = {1, 4, 2}

/-- (b) first part: "C maps Anc(1) onto Anc(1)". -/
def mapsOnto : Prop :=
  collatzC '' Anc = Anc

/-- (b) the 3-cycle lies in `Anc(1)`, and the non-cycle preimages in
`Anc(1)` of the cycle nodes: none for 1 and 2, exactly 8 for 4 ("the
unique tree attachment point is 4, whose non-cycle preimage is 8"). -/
def attachment : Prop :=
  cycle3 ⊆ Anc ∧
    {n : ℕ | n ∈ Anc ∧ n ∉ cycle3 ∧ collatzC n = 1} = ∅ ∧
    {n : ℕ | n ∈ Anc ∧ n ∉ cycle3 ∧ collatzC n = 2} = ∅ ∧
    {n : ℕ | n ∈ Anc ∧ n ∉ cycle3 ∧ collatzC n = 4} = {8} ∧
    {r : ℕ | IsRoot r} = {8}

/-- (b) "disjoint trees attached to [the cycle]": the trees of the roots
are trees under the parent map `C`, are pairwise disjoint, and cover
`Anc(1)` off the cycle. -/
def disjointTrees : Prop :=
  (∀ r : ℕ, IsRoot r →
    Tree r ⊆ Anc \ cycle3 ∧ r ∈ Tree r ∧
      (∀ n : ℕ, n ∈ Tree r → n ≠ r → collatzC n ∈ Tree r) ∧
      ∀ n : ℕ, n ∈ Tree r → ∀ p : ℕ, 0 < p → collatzC^[p] n ≠ n) ∧
    (∀ r r' : ℕ, IsRoot r → IsRoot r' → r ≠ r' → Disjoint (Tree r) (Tree r')) ∧
    ∀ n : ℕ, n ∈ Anc → n ∉ cycle3 → ∃ r : ℕ, IsRoot r ∧ n ∈ Tree r

/-- (b) "Anc(1) = {1, 2, 4} u Tree(8)". -/
def decomposition : Prop :=
  Anc = cycle3 ∪ Tree 8

/-- (c) "If m in Z_{>=1} with 3 | m, the complete backward tree above m
is exactly the ray { 2^k m : k >= 0 }: every C-ancestor of m is 2^k m
for some k >= 0, and #{ n <= x : n is a C-ancestor of m } =
floor(log_2(x/m)) + 1 exactly for every x >= m". -/
def rayEquality : Prop :=
  ∀ m : ℕ, 1 ≤ m → 3 ∣ m →
    ancestors m = {n : ℕ | ∃ k : ℕ, n = 2 ^ k * m} ∧
    ∀ x : ℕ, m ≤ x →
      (((ancestors m ∩ {n : ℕ | n ≤ x}).ncard : ℕ) : ℤ) =
        Int.log 2 ((x : ℚ) / m) + 1

/-- (d) "3 in Anc(1)". -/
def threeInAnc : Prop :=
  3 ∈ Anc

/-- The full claim: (a) the unique periodic orbit, (b) the onto map, the
attachment at 4 via 8, the disjoint trees and the decomposition, (c) the
ray equality with its exact count, and (d) `3 ∈ Anc(1)`. -/
def statement : Prop :=
  uniquePeriodicOrbit ∧ (mapsOnto ∧ attachment ∧ disjointTrees ∧ decomposition) ∧
    rayEquality ∧ threeInAnc

end Collatz.L13
