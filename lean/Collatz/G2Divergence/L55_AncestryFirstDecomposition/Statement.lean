/-
Collatz/G2Divergence/L55_AncestryFirstDecomposition/Statement.lean -- the
statement of claim L55 (ancestry first decomposition).

Wiki claim: wiki/theory/g2_divergence/c1/L55_ancestry_first_decomposition.
Statement field: Let C be the charter map on Z+ (C(n) = n/2 for even n, 3n + 1 for
odd n), Anc(1) = {n in Z+ : C^k(n) = 1 for some k >= 0},
oddpart(n) the largest odd divisor of n, v_2 the 2-adic valuation,
R(m) = {2^k m : k >= 0} the dyadic ray over m, and
Units = {n in Z+ : 3 does not divide n}. Then:
(a) ODD-PART DETERMINATION: n in Anc(1) iff oddpart(n) in Anc(1);
consequently Anc(1) is the disjoint union of the full rays R(m)
over its odd members m.
(b) BRANCHING LOCALIZATION: a node has an odd C-preimage exactly
when it is == 4 (mod 6), hence == 1 (mod 3): every
backward-branching node is a unit, and above any m with 3 | m the
backward tree is exactly the ray R(m).
(c) EXACT COUNTING IDENTITY for the class 0 mod 3: for every
integer x >= 1, #{n <= x : 3 | n, n in Anc(1)} = SUM over
{m <= x : m odd, 3 | m, m in Anc(1)} of
(floor(log_2(floor(x/m))) + 1) -- an identity (both sides count
the same disjoint rays), not an inequality.
(d) EXIT LEMMA: let 3 | n and a = v_2(n); then C^i(n) == 0 (mod 3)
for 0 <= i <= a, C^{a+1}(n) = 3 oddpart(n) + 1 == 1 (mod 3), and
C^i(n) is a unit for EVERY i >= a + 1 (units are closed under C):
the orbit leaves the class 0 (mod 3) at exactly step a + 1 and
never returns.
(e) UNIT REDUCTION AND EQUIVALENCE: for every n with 3 | n,
n in Anc(1) iff the unit 3 oddpart(n) + 1 is in Anc(1); hence
Anc(1) = Z+ iff Units subset-of Anc(1), and the residual set
Z+ \ Anc(1), if nonempty, is a disjoint union of FULL rays R(m)
over the odd m not in Anc(1), whose 3-multiple part is determined
by its unit part. No mass is discarded anywhere: every clause is
an identity or an equivalence. All five clauses hold verbatim for
the 3n - 1 cousin map Cm with the unit landing class
3 oddpart(n) - 1 == 2 (mod 3) (odd Cm-preimages require == 2
(mod 6); units are Cm-closed). [map: C; 3n-1 mirror in-statement]

Rendering notes:

* Z+ is `ℕ` with the explicit side condition `1 ≤ n`; `Anc f` is
  `{n | 1 ≤ n ∧ ReachesOne f n}` (Core's `ReachesOne`, `k = 0`
  allowed), `oddpart` is Core's `oddPart` (junk value 0 at 0, so
  every clause that uses it assumes `1 ≤ n`), `v_2` is
  `padicValNat 2`, and `R(m)` is `ray m`. `Units` is `IsUnitN`:
  `1 ≤ n ∧ ¬ 3 ∣ n`.
* The charter map is Core's `collatzC`; the cousin is `collatzCm`
  (`n/2` for even `n`, `3n - 1` for odd `n`; the ℕ-subtraction is
  exact since odd `n ≥ 1`). The five clauses are stated once, as
  `Clauses f land r b`, and the statement is the conjunction at
  `(collatzC, 3m + 1, 1, 4)` and `(collatzCm, 3m - 1, 2, 2)`:
  `land` is the landing value `3 m ± 1` applied to `oddpart(n)`,
  `r` the unit landing class mod 3 and `b` the class mod 6 of nodes
  with an odd preimage.
* (a) "disjoint union of the full rays over its odd members" is
  `Anc f = ⋃ m ∈ {m | Odd m ∧ m ∈ Anc f}, ray m` together with
  `Set.PairwiseDisjoint` of `ray` over that index set.
* (b) "a node has an odd C-preimage" is `∃ y, Odd y ∧ f y = x` for a
  node `x ≥ 1`; "hence ≡ 1 (mod 3)" is `x % 6 = b → x % 3 = r`;
  "every backward-branching node is a unit" is that an
  odd-preimage node satisfies `IsUnitN`; "the backward tree above
  `m`" is the inductive `BackTree f m` (the least set containing `m`
  and closed under positive preimages), and "exactly the ray" is
  `BackTree f m n ↔ n ∈ ray m` for `1 ≤ m`, `3 ∣ m`.
* (c) both sides are exact finite counts over `Finset.Icc 1 x`
  (classical decidability), with `⌊log₂ ⌊x/m⌋⌋` as
  `Nat.log 2 (x / m)`.
* (d) "units are closed under C" is stated for every `u` (`IsUnitN u
  → IsUnitN (f u)`), "C^i(n) ≡ 0 (mod 3)" as `f^[i] n % 3 = 0`,
  and "for EVERY i ≥ a + 1 a unit" as `IsUnitN (f^[i] n)`.
* (e) "the unit 3 oddpart(n) + 1" is `IsUnitN (land (oddPart n))`;
  "Anc(1) = Z+" is `Anc f = {n | 1 ≤ n}`; the residual set
  `Z+ \ Anc(1)` is `{n | 1 ≤ n ∧ n ∉ Anc f}`, and "whose 3-multiple
  part is determined by its unit part" is the equivalence
  `n ∉ Anc f ↔ land (oddPart n) ∉ Anc f` for 3-multiples `n`.
-/
import Mathlib
import Collatz.Core

namespace Collatz.L55

/-- The 3n-1 cousin map `Cm`: `n/2` for even `n`, `3n - 1` for odd `n`. -/
def collatzCm (n : ℕ) : ℕ :=
  if n % 2 = 0 then n / 2 else 3 * n - 1

/-- `Anc(1)` for the map `f`: positive integers whose `f`-orbit reaches 1. -/
def Anc (f : ℕ → ℕ) : Set ℕ :=
  {n | 1 ≤ n ∧ ReachesOne f n}

/-- The dyadic ray `R(m) = {2^k m : k ≥ 0}`. -/
def ray (m : ℕ) : Set ℕ :=
  {n | ∃ k : ℕ, n = 2 ^ k * m}

/-- A unit: a positive integer not divisible by 3. -/
def IsUnitN (n : ℕ) : Prop :=
  1 ≤ n ∧ ¬ 3 ∣ n

/-- The backward tree over `m`: the least set containing `m` and
closed under positive `f`-preimages. -/
inductive BackTree (f : ℕ → ℕ) (m : ℕ) : ℕ → Prop
  | root : BackTree f m m
  | step {x y : ℕ} : BackTree f m x → 1 ≤ y → f y = x → BackTree f m y

/-- (a) Odd-part determination and the ray decomposition of `Anc`. -/
def oddPartDetermination (f : ℕ → ℕ) : Prop :=
  (∀ n : ℕ, 1 ≤ n → (n ∈ Anc f ↔ oddPart n ∈ Anc f)) ∧
  Anc f = (⋃ m ∈ {m : ℕ | Odd m ∧ m ∈ Anc f}, ray m) ∧
  Set.PairwiseDisjoint {m : ℕ | Odd m ∧ m ∈ Anc f} ray

/-- (b) Branching localization: odd preimages exactly at the class
`b` mod 6, which lies in the class `r` mod 3, so branching nodes are
units, and above a 3-multiple the backward tree is the bare ray. -/
def branchingLocalization (f : ℕ → ℕ) (r b : ℕ) : Prop :=
  (∀ x : ℕ, 1 ≤ x → ((∃ y : ℕ, Odd y ∧ f y = x) ↔ x % 6 = b)) ∧
  (∀ x : ℕ, 1 ≤ x → x % 6 = b → x % 3 = r) ∧
  (∀ x : ℕ, 1 ≤ x → (∃ y : ℕ, Odd y ∧ f y = x) → IsUnitN x) ∧
  (∀ m : ℕ, 1 ≤ m → 3 ∣ m → ∀ n : ℕ, BackTree f m n ↔ n ∈ ray m)

open Classical in
/-- (c) The exact counting identity for the class 0 mod 3. -/
def countingIdentity (f : ℕ → ℕ) : Prop :=
  ∀ x : ℕ, 1 ≤ x →
    ((Finset.Icc 1 x).filter fun n => 3 ∣ n ∧ n ∈ Anc f).card =
      ∑ m ∈ (Finset.Icc 1 x).filter fun m => Odd m ∧ 3 ∣ m ∧ m ∈ Anc f,
        (Nat.log 2 (x / m) + 1)

/-- (d) The exit lemma: units are `f`-closed; a 3-multiple stays in
the class 0 mod 3 for `0 ≤ i ≤ a`, lands at step `a + 1` on
`land (oddPart n)` in the class `r` mod 3, and is a unit forever
after. -/
def exitLemma (f land : ℕ → ℕ) (r : ℕ) : Prop :=
  (∀ u : ℕ, IsUnitN u → IsUnitN (f u)) ∧
  ∀ n : ℕ, 1 ≤ n → 3 ∣ n →
    (∀ i : ℕ, i ≤ padicValNat 2 n → f^[i] n % 3 = 0) ∧
    f^[padicValNat 2 n + 1] n = land (oddPart n) ∧
    f^[padicValNat 2 n + 1] n % 3 = r ∧
    ∀ i : ℕ, padicValNat 2 n + 1 ≤ i → IsUnitN (f^[i] n)

/-- (e) Unit reduction and equivalence, and the residual set as a
disjoint union of full rays. -/
def unitReduction (f land : ℕ → ℕ) : Prop :=
  (∀ n : ℕ, 1 ≤ n → 3 ∣ n →
    IsUnitN (land (oddPart n)) ∧ (n ∈ Anc f ↔ land (oddPart n) ∈ Anc f)) ∧
  (Anc f = {n : ℕ | 1 ≤ n} ↔ {n : ℕ | IsUnitN n} ⊆ Anc f) ∧
  {n : ℕ | 1 ≤ n ∧ n ∉ Anc f} = (⋃ m ∈ {m : ℕ | Odd m ∧ m ∉ Anc f}, ray m) ∧
  Set.PairwiseDisjoint {m : ℕ | Odd m ∧ m ∉ Anc f} ray ∧
  (∀ n : ℕ, 1 ≤ n → 3 ∣ n → (n ∉ Anc f ↔ land (oddPart n) ∉ Anc f))

/-- The five clauses (a)-(e) for the map `f` with landing value
`land`, unit landing class `r` mod 3 and branching class `b` mod 6. -/
def Clauses (f land : ℕ → ℕ) (r b : ℕ) : Prop :=
  oddPartDetermination f ∧ branchingLocalization f r b ∧ countingIdentity f ∧
    exitLemma f land r ∧ unitReduction f land

/-- The full claim: all five clauses for the charter map `C`
(landing `3 oddpart(n) + 1`, class 1 mod 3, branching class 4 mod 6)
and for the 3n-1 cousin `Cm` (landing `3 oddpart(n) - 1`, class
2 mod 3, branching class 2 mod 6). -/
def statement : Prop :=
  Clauses collatzC (fun m => 3 * m + 1) 1 4 ∧
  Clauses collatzCm (fun m => 3 * m - 1) 2 2

end Collatz.L55
