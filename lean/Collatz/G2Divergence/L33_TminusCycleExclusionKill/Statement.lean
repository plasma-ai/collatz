/-
Collatz/G2Divergence/L33_TminusCycleExclusionKill/Statement.lean -- the
statement of claim L33 (T-minus cycle-exclusion kill).

Wiki claim: wiki/theory/g2_divergence/b2/L33_tminus_cycle_exclusion_kill.
Statement field: Fix j >= 1 and a map b from the odd residues mod 2^j to odd
integers. The mixed-offset system T_b : N -> N is T_b(n) = n/2 for
n even and T_b(n) = (3n + b(n mod 2^j))/2 for n odd, subject to
(WD): T_b(n) in Z_{>=1} for all n, and, when j >= 2, to (Nd)
nondegeneracy: r |-> (3r + b(r mod 2^j))/2 mod 2^j is injective
from the odd residues mod 2^{j+1} to Z/2^j. Level M is the class
of such systems, with structure maps s = id, pi(n) = n mod 2.
Then: (a) (Lemma M) every Level-M system is a (2,3) parity system
in the sense of L32, with C0 = 1, C1 = (1 + max_r |b(r)|)/2,
C2 = 2^j + 1, and Ax3 holds in the strong form |count(w, N) -
N 2^(-k)| <= 2^j + 1 for ALL k -- no depth restriction, no N^(1/2)
loss. (b) T_minus (j = 1, b = -1; the 3n-1 system in shortcut
form) is a member with three pairwise-disjoint cycles in Z_{>=1}
-- {1}, {5, 7, 10}, and the 11-cycle {17, 25, 37, 55, 82, 41, 61,
91, 136, 68, 34} -- and its non-reaching-1 set B(T_minus) is
infinite (it contains {5 2^m : m >= 0}). (c) Consequently, no
statement Q that holds in every member of class A entails, over
members whose point set lies in Z_{>=1} and contains 1, that the
non-reaching-1 set is empty, nor that the system has a unique
cycle -- refuted at the single member T_minus, where every such Q
holds while B(T_minus) is infinite with three disjoint cycles. In
particular the derived statistics L32(i)-(ii), which DO hold for
T_minus, cannot exclude nontrivial cycles for the genuine map.
[map: Level-M mixed-offset systems in shortcut normalization;
genuine T (j = 1, b = +1) and T_minus (j = 1, b = -1) are members]

Rendering notes:

* The point set is `pointSet = {n : N | 1 <= n}`, i.e. `Z_{>=1}`: the
  map is read as `T_b : Z_{>=1} -> Z_{>=1}` (the `T_b : N -> N` of the
  prose with `N = Z_{>=1}`, which (WD) and Ax1 force). A Level-M system
  as a member of class A lives on `↥pointSet` (`Type`), with
  `s = id` (`s x = x`) and `pi(n) = n mod 2`.
* The map `b` is `b : ZMod (2 ^ j) → ℤ`; only its values at odd
  residues (`r.val % 2 = 1`) matter: `LevelM` asks them to be odd, and
  `stepZ` and the constant `C1` read `b` only there. `b(n mod 2^j)` is
  `b (n : ZMod (2 ^ j))`.
* `stepZ j b n` is the step `n/2` (n even), `(3n + b(n mod 2^j))/2`
  (n odd) on integers (the division is exact on both branches);
  `Tb j b n` is its value read in ℕ (`Int.toNat`), which is the value of
  `T_b` on `n ≥ 1` once (WD) holds.
* (WD) is `1 ≤ stepZ j b n` for every `n ≥ 1`. (Nd) is the implication
  `2 ≤ j → ...` that two odd residues `r, r' < 2^(j+1)` with
  `stepZ r ≡ stepZ r' (mod 2^j)` are equal; the injectivity of
  "r ↦ (3r + b(r mod 2^j))/2 mod 2^j" is read on the integer
  representatives `0 ≤ r < 2^(j+1)`.
* Part (a), "is a (2,3) parity system in the sense of L32 with ...", is
  the existence of a `Collatz.L32.ParitySystem ↥pointSet` whose `T`,
  `s`, `pi` are those of the system (`IsSystemOf`) with constants
  `C0 = 1`, `C1 = (1 + maxOff j b)/2` (`maxOff` is the maximum over odd
  residues of `|b r|`) and `C2 = 2^j + 1`, together with the strong form
  of Ax3: for every `N`, every `k` (including 0) and every word `w`,
  `|countWord - N (1/2)^k| ≤ 2^j + 1`.
* Part (b): T_minus is `Tb 1 (fun _ => -1)`; "is a member" is `LevelM`
  at `j = 1`, `b = -1`; a cycle is a nonempty list of distinct values
  on which the map steps each entry to the next and the last back to the
  first (`IsCycle`); pairwise disjointness is listed entrywise; the
  non-reaching-1 set is `nonReachingOne`, the points `x ≥ 1` none of
  whose iterates (the 0-th included) equals 1.
* Part (c): a statement `Q` holding in every member of class A is a
  predicate `Q X S` on all `S : ParitySystem X` over `X : Type`, with
  `hQ : ∀ X S, Q X S`. "Members whose point set lies in Z_{>=1} and
  contains 1" are `S : ParitySystem ↥P` with `P ⊆ pointSet`, `1 ∈ P`.
  "Refuted at the single member T_minus" is `Witness Q`: such a member
  `S` equal to the T_minus system (`IsSystemOf`) at which `Q` holds, with
  `nonReachingOne` infinite (so not empty) and three periodic points
  whose orbits never meet (so the cycles are disjoint and not unique).
  `UniqueCycle S` reads "S has a unique cycle" as: any two periodic
  points are in the same cycle; its negation is also stated. The final
  sentence is `Witness` for `Q` the L32(i)-(ii) clauses, `Stats` (the
  Terras bound, density 1 of finite stopping time, and the Korec set of
  density 0: the three conjuncts of L32's `statement`), which holds in every
  member by L32.
-/
import Mathlib
import Collatz.Core
import Collatz.G2Divergence.L32_ClassAStatistics.Statement

namespace Collatz.L33

open Collatz.L32 Filter

/-- The point set `Z_{>=1}`. -/
def pointSet : Set ℕ := {n : ℕ | 1 ≤ n}

/-- The step of `T_b` on integers: `n / 2` for even `n`,
`(3 n + b (n mod 2^j)) / 2` for odd `n`. -/
def stepZ (j : ℕ) (b : ZMod (2 ^ j) → ℤ) (n : ℤ) : ℤ :=
  if n % 2 = 0 then n / 2 else (3 * n + b (n : ZMod (2 ^ j))) / 2

/-- The map `T_b` read in `ℕ`. -/
def Tb (j : ℕ) (b : ZMod (2 ^ j) → ℤ) (n : ℕ) : ℕ :=
  (stepZ j b n).toNat

/-- The data of a Level-M system: `j ≥ 1`, `b` odd on the odd residues,
(WD) and, for `j ≥ 2`, (Nd). -/
def LevelM (j : ℕ) (b : ZMod (2 ^ j) → ℤ) : Prop :=
  1 ≤ j ∧
  (∀ r : ZMod (2 ^ j), r.val % 2 = 1 → Odd (b r)) ∧
  (∀ n : ℕ, 1 ≤ n → 1 ≤ stepZ j b n) ∧
  (2 ≤ j → ∀ r r' : ℕ, r < 2 ^ (j + 1) → r' < 2 ^ (j + 1) →
    r % 2 = 1 → r' % 2 = 1 →
    stepZ j b r ≡ stepZ j b r' [ZMOD 2 ^ j] → r = r')

/-- `max_r |b r|` over the odd residues `r`. -/
def maxOff (j : ℕ) (b : ZMod (2 ^ j) → ℤ) : ℕ :=
  (Finset.univ.filter (fun r : ZMod (2 ^ j) => r.val % 2 = 1)).sup
    (fun r => (b r).natAbs)

/-- `S` is the parity system of `T_b` on the point set `P`: its map,
size and parity are `Tb`, `id` and `n mod 2`. -/
def IsSystemOf (P : Set ℕ) (j : ℕ) (b : ZMod (2 ^ j) → ℤ)
    (S : ParitySystem ↥P) : Prop :=
  (∀ x : ↥P, (S.T x : ℕ) = Tb j b x) ∧ (∀ x : ↥P, S.s x = x) ∧
    (∀ x : ↥P, (S.pi x : ℕ) = (x : ℕ) % 2)

/-- `l` is a cycle of `T`: distinct entries, each stepping to the next,
the last back to the first. -/
def IsCycle (T : ℕ → ℕ) (l : List ℕ) : Prop :=
  l ≠ [] ∧ l.Nodup ∧
    ∀ i < l.length, T (l.getD i 0) = l.getD ((i + 1) % l.length) 0

/-- The non-reaching-1 set of `T`: the points `x ≥ 1` with no iterate
equal to `1`. -/
def nonReachingOne (T : ℕ → ℕ) : Set ℕ :=
  {x : ℕ | 1 ≤ x ∧ ∀ m : ℕ, T^[m] x ≠ 1}

/-- `x` is a periodic point of `T`. -/
def IsPeriodicPt {X : Type} (T : X → X) (x : X) : Prop :=
  ∃ p : ℕ, 1 ≤ p ∧ T^[p] x = x

/-- The system `S` has a unique cycle: any two periodic points lie in
the same cycle. -/
def UniqueCycle {X : Type} (S : ParitySystem X) : Prop :=
  ∀ x y : X, IsPeriodicPt S.T x → IsPeriodicPt S.T y →
    ∃ m : ℕ, S.T^[m] x = y

/-- The L32(i)-(ii) statistics of a member: the Terras bound, density 1
of finite stopping time, and the Korec set of density 0. -/
def Stats {X : Type} (S : ParitySystem X) : Prop :=
  (∀ k : ℕ, 1 ≤ k →
    upperDensity S.s {x | (k : ℕ∞) < sigma S x} ≤
      ENNReal.ofReal (Real.exp (-(k : ℝ) / 200))) ∧
  HasNaturalDensity S.s {x | sigma S x < ⊤} 1 ∧
  HasNaturalDensity S.s
    {x | ∀ k : ℕ, 1 ≤ k →
      (S.s x : ℝ) ^ ((97 : ℝ) / 100) ≤ (S.s (S.T^[k] x) : ℝ)} 0

/-- The refutation at T_minus for a statement `Q`: a member on a point
set inside `Z_{>=1}` containing `1`, equal to the T_minus system
(`j = 1`, `b = -1`), at which `Q` holds, whose non-reaching-1 set is
infinite, which has three periodic points on pairwise disjoint cycles,
and which has no unique cycle. -/
def Witness (Q : ∀ X : Type, ParitySystem X → Prop) : Prop :=
  ∃ P : Set ℕ, P ⊆ pointSet ∧ 1 ∈ P ∧
    ∃ S : ParitySystem ↥P, IsSystemOf P 1 (fun _ => -1) S ∧ Q ↥P S ∧
      (nonReachingOne (Tb 1 (fun _ => -1)) ∩ P).Infinite ∧
      (∃ x : Fin 3 → ↥P, (∀ i, IsPeriodicPt S.T (x i)) ∧
        ∀ i j, i ≠ j → ∀ m : ℕ, S.T^[m] (x i) ≠ x j) ∧
      ¬ UniqueCycle S

/-- The statement of claim L33: (a) Lemma M, (b) the T_minus witness,
(c) the no-go consequence. -/
def statement : Prop :=
  (∀ (j : ℕ) (b : ZMod (2 ^ j) → ℤ), LevelM j b →
    ∃ S : ParitySystem ↥pointSet, IsSystemOf pointSet j b S ∧
      S.C0 = 1 ∧ S.C1 = (1 + (maxOff j b : ℝ)) / 2 ∧
      S.C2 = 2 ^ j + 1 ∧
      ∀ (N k : ℕ) (w : Fin k → Fin 2),
        |(countWord S.T S.s S.pi k w N : ℝ) - N * (2⁻¹ : ℝ) ^ k| ≤
          2 ^ j + 1) ∧
  (LevelM 1 (fun _ => -1) ∧
    IsCycle (Tb 1 (fun _ => -1)) [1] ∧
    IsCycle (Tb 1 (fun _ => -1)) [5, 7, 10] ∧
    IsCycle (Tb 1 (fun _ => -1))
      [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34] ∧
    (∀ x ∈ [1], x ∉ [5, 7, 10]) ∧
    (∀ x ∈ [1], x ∉ [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34]) ∧
    (∀ x ∈ [5, 7, 10], x ∉ [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34]) ∧
    (nonReachingOne (Tb 1 (fun _ => -1))).Infinite ∧
    (∀ m : ℕ, 5 * 2 ^ m ∈ nonReachingOne (Tb 1 (fun _ => -1)))) ∧
  ((∀ Q : (∀ X : Type, ParitySystem X → Prop), (∀ X S, Q X S) → Witness Q) ∧
    Witness (fun _ S => Stats S))

end Collatz.L33
