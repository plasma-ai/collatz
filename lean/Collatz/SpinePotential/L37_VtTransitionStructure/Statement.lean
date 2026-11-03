/-
Collatz/SpinePotential/L37_VtTransitionStructure/Statement.lean -- the
statement of claim L37 ((v,t)-transition structure).

Wiki claim: wiki/theory/spine_potential/L37_vt_transition_structure.
Statement field: For the Syracuse map Syr(n) = (an+b)/2^{v(n)}, v(n) = v2(an+b), on
odd integers of either sign (a, b odd; Collatz case (3,1)), with
t(m) = v2(m+1) for odd m != -1: (i) t(m) = t' iff m = 2^{t'} - 1
(mod 2^{t'+1}) -- one reading class per value, map-free; (ii) if
a - b = 2 then t(n) >= 2 implies v(n) = 1 and
t(Syr(n)) = t(n) - 1, and this exact spine holds precisely for the
maps with a - b = 2; (iii) for (3,1): t(n) = 1 iff n = 1 (mod 4)
iff v(n) >= 2 -- branching only at t = 1; (iv) for any odd a, b
and v, t' >= 1, { odd n : v(n) = v, t(Syr(n)) = t' } is exactly
one residue class mod 2^{v+t'+1}, the solution of
a n = 2^{v+t'} - 2^v - b (mod 2^{v+t'+1}); at v = 1 on (3,1) it is
the reading class t(n) = t' + 1; (v) each landing class holds
exactly 2^{K-(v+t'+1)} odd residues per period 2^K (K >= v+t'+1),
the densities
2^{-(v+t'+1)} sum to 1/2, and when a > 0 and a + b > 0 (as for
(3,1)) the landing classes partition the positive odd integers
exactly; for (3,1), over negative odds the exceptions are exactly
-1 and its preimages -(2^v+1)/3, v odd. [map: Syr]

Rendering notes:

* Everything lives on ℤ, so both signs of `n` and of `a, b` are
  covered. `v2` is `padicValInt 2`, whose junk value at 0 is 0; every
  clause that reads `v2` either carries the nonzeroness of its
  argument explicitly (`a * n + b ≠ 0`, `syr a b n ≠ -1`, `m ≠ -1`)
  or asserts a value `≥ 1` that excludes the junk case.
* `vval a b n` is `v(n) = v2(an+b)`, `tval m` is `t(m) = v2(m+1)`, and
  `syr a b n = (an+b) / 2^{v(n)}` is ℤ division, exact by the
  definition of `v2`. The core `Collatz.syracuse` is the ℕ form of the
  (3,1) map; this claim needs both signs and every odd pair, so it
  uses its own ℤ map.
* (i) is stated twice: as the card's iff for every odd `m ≠ -1` and
  every `t' : ℕ` (at `t' = 0` both sides are false), and as the
  set-level form "one reading class per value": for `t' ≥ 1` the odd
  `m ≠ -1` with `t(m) = t'` are exactly the residue class
  `2^{t'} - 1 mod 2^{t'+1}` (so its members are odd and `-1` lies in
  no reading class).
* (ii) is `SpineHolds a b ↔ a - b = 2` for all odd `a, b`: the `←`
  direction is "if a - b = 2 then t(n) >= 2 implies v(n) = 1 and
  t(Syr(n)) = t(n) - 1", and the iff is "this exact spine holds
  precisely for the maps with a - b = 2". `SpineHolds` quantifies over
  odd `n ≠ -1` of either sign and asserts the definedness of the two
  valuations it reads.
* (iii) is stated for odd `n`: `t(n) = 1 ↔ n ≡ 1 (mod 4)` for
  `n ≠ -1` (where `t` is defined), and `n ≡ 1 (mod 4) ↔ v(n) ≥ 2` for
  every odd `n` (`3n + 1 ≠ 0` on ℤ). "Branching only at t = 1" is
  rendered as: at (3,1), every odd `n ≠ -1` with `t(n) ≠ 1` has the
  forced symbol `v(n) = 1`, `t(Syr(n)) = t(n) - 1`.
* The landing set `{ odd n : v(n) = v, t(Syr(n)) = t' }` is
  `IsLanding a b v t'`, which carries the definedness conditions
  `a n + b ≠ 0` and `Syr(n) ≠ -1`. (iv) states that it is exactly the
  solution set of the displayed congruence, and that this solution
  set is one residue class `r mod 2^{v+t'+1}`; the v = 1 column at
  (3,1) is the set equality with the reading class `t(n) = t' + 1`.
* (v): "holds exactly 2^{K-(v+t'+1)} odd residues per period 2^K" is
  the count of `i ∈ [0, 2^K)` lying in the landing class
  (`landingCount`); its members are odd, so these are odd residues.
  The density of a landing class is its share of one period,
  `periodDensity a b v t' = landingCount a b v t' (v+t'+1) / 2^{v+t'+1}`;
  the clause states that it equals `2^{-(v+t'+1)}` and that these
  densities, indexed by `v = p.1 + 1`, `t' = p.2 + 1` over
  `p : ℕ × ℕ`, have sum (`HasSum`) 1/2, for every odd `a, b`.
* "Partition the positive odd integers exactly" is: every positive
  odd `n` lies in exactly one landing class (`∃!` over the index pair
  with `v, t' ≥ 1`), for odd `a, b` with `a > 0`, `a + b > 0`.
* The (3,1) negative-side exceptions: `n = -(2^v+1)/3` with `v` odd
  is rendered `3 * n = -(2^v + 1)` (the division is exact for odd
  `v`); `v = 1` is the fixed point `-1` itself. A negative odd
  exception lies in no landing class, and every other negative odd
  lies in exactly one.
-/
import Mathlib.NumberTheory.Padics.PadicVal.Basic
import Mathlib.Topology.Algebra.InfiniteSum.Defs
import Mathlib.Analysis.Normed.Field.Basic

namespace Collatz.L37

/-- `t(m) = v2(m+1)`, the trailing-ones count of an odd `m`; defined
for odd `m ≠ -1` (junk value 0 at `m = -1`). -/
def tval (m : ℤ) : ℕ :=
  padicValInt 2 (m + 1)

/-- `v(n) = v2(an+b)`, the halving count of one Syracuse block of the
`(a, b)` map (junk value 0 when `an + b = 0`). -/
def vval (a b n : ℤ) : ℕ :=
  padicValInt 2 (a * n + b)

/-- The `(a, b)` Syracuse block map on ℤ:
`Syr(n) = (an+b)/2^{v(n)}`, an exact division. -/
def syr (a b n : ℤ) : ℤ :=
  (a * n + b) / 2 ^ vval a b n

/-- The landing set `{ odd n : v(n) = v, t(Syr(n)) = t' }`, with the
definedness of both valuations explicit. -/
def IsLanding (a b : ℤ) (v t' : ℕ) (n : ℤ) : Prop :=
  Odd n ∧ a * n + b ≠ 0 ∧ vval a b n = v ∧ syr a b n ≠ -1 ∧ tval (syr a b n) = t'

/-- The exact spine of the `(a, b)` map: every odd `n ≠ -1` with
`t(n) ≥ 2` has `v(n) = 1` and `t(Syr(n)) = t(n) - 1`. -/
def SpineHolds (a b : ℤ) : Prop :=
  ∀ n : ℤ, Odd n → n ≠ -1 → 2 ≤ tval n →
    a * n + b ≠ 0 ∧ vval a b n = 1 ∧ syr a b n ≠ -1 ∧ tval (syr a b n) = tval n - 1

open Classical in
/-- The number of residues `i ∈ [0, 2^K)` in the landing class of
`(v, t')`. -/
noncomputable def landingCount (a b : ℤ) (v t' K : ℕ) : ℕ :=
  ((Finset.range (2 ^ K)).filter fun i : ℕ => IsLanding a b v t' i).card

/-- The density of the landing class of `(v, t')`: its share of one
period `2^{v+t'+1}`. -/
noncomputable def periodDensity (a b : ℤ) (v t' : ℕ) : ℝ :=
  (landingCount a b v t' (v + t' + 1) : ℝ) / 2 ^ (v + t' + 1)

/-- (i) "t(m) = t' iff m = 2^{t'} - 1 (mod 2^{t'+1}) -- one reading
class per value, map-free". -/
def readingClasses : Prop :=
  (∀ m : ℤ, Odd m → m ≠ -1 → ∀ t' : ℕ,
    (tval m = t' ↔ m ≡ 2 ^ t' - 1 [ZMOD 2 ^ (t' + 1)])) ∧
  ∀ t' : ℕ, 1 ≤ t' → ∀ m : ℤ,
    (Odd m ∧ m ≠ -1 ∧ tval m = t') ↔ m ≡ 2 ^ t' - 1 [ZMOD 2 ^ (t' + 1)]

/-- (ii) "if a - b = 2 then t(n) >= 2 implies v(n) = 1 and
t(Syr(n)) = t(n) - 1, and this exact spine holds precisely for the
maps with a - b = 2". -/
def spine : Prop :=
  ∀ a b : ℤ, Odd a → Odd b → (SpineHolds a b ↔ a - b = 2)

/-- (iii) "for (3,1): t(n) = 1 iff n = 1 (mod 4) iff v(n) >= 2 --
branching only at t = 1". -/
def branch : Prop :=
  (∀ n : ℤ, Odd n → n ≠ -1 → (tval n = 1 ↔ n ≡ 1 [ZMOD 4])) ∧
  (∀ n : ℤ, Odd n → (n ≡ 1 [ZMOD 4] ↔ 2 ≤ vval 3 1 n)) ∧
  ∀ n : ℤ, Odd n → n ≠ -1 → tval n ≠ 1 →
    vval 3 1 n = 1 ∧ tval (syr 3 1 n) = tval n - 1

/-- (iv) "for any odd a, b and v, t' >= 1, { odd n : v(n) = v,
t(Syr(n)) = t' } is exactly one residue class mod 2^{v+t'+1}, the
solution of a n = 2^{v+t'} - 2^v - b (mod 2^{v+t'+1}); at v = 1 on
(3,1) it is the reading class t(n) = t' + 1". -/
def landingClasses : Prop :=
  (∀ a b : ℤ, Odd a → Odd b → ∀ v t' : ℕ, 1 ≤ v → 1 ≤ t' → ∀ n : ℤ,
    IsLanding a b v t' n ↔ a * n ≡ 2 ^ (v + t') - 2 ^ v - b [ZMOD 2 ^ (v + t' + 1)]) ∧
  (∀ a b : ℤ, Odd a → Odd b → ∀ v t' : ℕ, 1 ≤ v → 1 ≤ t' → ∃ r : ℤ, ∀ n : ℤ,
    a * n ≡ 2 ^ (v + t') - 2 ^ v - b [ZMOD 2 ^ (v + t' + 1)] ↔
      n ≡ r [ZMOD 2 ^ (v + t' + 1)]) ∧
  ∀ t' : ℕ, 1 ≤ t' → ∀ n : ℤ,
    IsLanding 3 1 1 t' n ↔ Odd n ∧ n ≠ -1 ∧ tval n = t' + 1

/-- (v) "each landing class holds exactly 2^{K-(v+t'+1)} odd residues
per period 2^K (K >= v+t'+1), the densities 2^{-(v+t'+1)} sum to 1/2,
and when a > 0 and a + b > 0 (as for (3,1)) the landing classes
partition the positive odd integers exactly; for (3,1), over negative
odds the exceptions are exactly -1 and its preimages -(2^v+1)/3, v
odd". -/
def realization : Prop :=
  (∀ a b : ℤ, Odd a → Odd b → ∀ v t' K : ℕ, 1 ≤ v → 1 ≤ t' → v + t' + 1 ≤ K →
    landingCount a b v t' K = 2 ^ (K - (v + t' + 1))) ∧
  (∀ a b : ℤ, Odd a → Odd b →
    (∀ v t' : ℕ, 1 ≤ v → 1 ≤ t' → periodDensity a b v t' = 1 / 2 ^ (v + t' + 1)) ∧
    HasSum (fun p : ℕ × ℕ => periodDensity a b (p.1 + 1) (p.2 + 1)) (1 / 2)) ∧
  (∀ a b : ℤ, Odd a → Odd b → 0 < a → 0 < a + b → ∀ n : ℤ, Odd n → 0 < n →
    ∃! p : ℕ × ℕ, 1 ≤ p.1 ∧ 1 ≤ p.2 ∧ IsLanding a b p.1 p.2 n) ∧
  ∀ n : ℤ, Odd n → n < 0 →
    ((∃ v : ℕ, Odd v ∧ 3 * n = -(2 ^ v + 1)) →
      ¬ ∃ p : ℕ × ℕ, 1 ≤ p.1 ∧ 1 ≤ p.2 ∧ IsLanding 3 1 p.1 p.2 n) ∧
    ((¬ ∃ v : ℕ, Odd v ∧ 3 * n = -(2 ^ v + 1)) →
      ∃! p : ℕ × ℕ, 1 ≤ p.1 ∧ 1 ≤ p.2 ∧ IsLanding 3 1 p.1 p.2 n)

/-- The full claim: the reading classes, the a - b = 2 spine
characterization, the (3,1) branch criterion, the landing classes,
and their realization, densities and partitions. -/
def statement : Prop :=
  readingClasses ∧ spine ∧ branch ∧ landingClasses ∧ realization

end Collatz.L37
