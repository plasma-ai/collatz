/-
Collatz/G2Divergence/L271_TautCrashAbsorption/Statement.lean -- the
statement of claim L271 (taut-crash absorption / depth-uniform slack
floor).

Wiki claim: wiki/theory/g2_divergence/div/L271_taut_crash_absorption.
Statement field: Work with T_c(n) = (3n + c)/2^{v2(3n+c)} on odd n > 0, c in
{+1, -1}, T = T_{+1}; D = v2(3n + c) is the pole depth of the odd
step at n, and (3n + c)/2^D is its crash image (the next odd
iterate). An orbit reaches 1 if some T_c-iterate equals 1;
otherwise it is basin-avoiding. Call V >= 1 a certified basin
bound at c if every odd u with 1 <= u <= V reaches 1 under T_c.
Then for every D >= 1: (i) the odd n with v2(3n + c) = D form
exactly one residue class n = n_D mod 2^{D+1}, where
n_D = (2^D - c) * 3^{-1} mod 2^{D+1}, and
m |-> (3(n_D + m 2^{D+1}) + c)/2^D = kappa_D + 6m is a bijection
from m >= 0 onto the AP kappa_D + 6 Z_{>=0}, where
kappa_D = (3 n_D + c)/2^D at the least positive member n_D lies
literally in {1, 5}, with closed form: at c = +1, kappa_D = 5 for
D odd and 1 for D even; at c = -1 anti-aligned, kappa_D = 1 for D
odd and 5 for D even. (ii) Let V be a certified basin bound at
c = +1: if n is odd, D = v2(3n + 1), and (3n + 1)/2^D <= V, then
the T-orbit of n reaches 1. (iii) Contrapositively,
depth-uniformly: every odd element n of a basin-avoiding T-orbit
at c = +1 satisfies 3n + 1 > V * 2^D at D = v2(3n + 1);
equivalently its crash-cell offset obeys m > (V - kappa_D)/6;
equivalently, in integers, 3n >= V * 2^D. (iv) Part (i) holds
verbatim at c = -1; part (ii) is FALSE at c = -1 for every
V >= 5 -- the depth-2 taut visitor n = 7 has crash image 5, and
{5, 7} is a T_{-1}-cycle, so 5 never reaches 1 -- while V_- = 3 is
a certified basin bound at c = -1, maximal among odd bounds (every
V >= 5 fails).

Rendering notes:

* Values live in ℕ, the sign `c` in ℤ; `3n + c` is the integer
  `3 * (n : ℤ) + c`, positive on the domain (odd `n > 0`). The pole
  depth `poleDepth c n` is `padicValNat 2` of its `Int.toNat`, and
  `T_c` is `tc c n = oddPart` of it (Core's `oddPart`), so `tc 1 n`
  agrees with Core's `syracuse n`. Off the domain (`n = 0`, or
  even `n`) the values are junk; every part quantifies over odd `n`
  or over orbits of odd starts.
* "Reaches 1" is Core's `ReachesOne (tc c) n` (`k = 0` allowed);
  basin-avoiding is its negation. `CertifiedBasinBound c V` keeps the
  prose's `V >= 1`.
* `n_D` is `classRep c D`, the `ZMod.val` of
  `(2^D - c) * 3⁻¹` in `ZMod (2^(D+1))`, a value in
  `[0, 2^(D+1))`. "The least positive member" is stated as
  `0 < n_D < 2^(D+1)` together with leastness among positive class
  members. "Exactly one residue class" is the iff
  `(Odd n ∧ poleDepth c n = D) ↔ n % 2^(D+1) = n_D` over all
  `n : ℕ` (so every class member is odd).
* `kappa_D` is `kappa c D = (3 n_D + c) / 2^D` (ℤ division). The
  crash-image formula `(3(n_D + m 2^{D+1}) + c)/2^D` is the ℤ
  expression, stated equal to `kappa_D + 6m` and to the crash image
  `tc c` of the class member; the bijection is `Set.BijOn` from all
  `m : ℕ` onto `{kappa_D + 6k | k : ℕ}`. Part (i) is stated for both
  signs (`c = 1 ∨ c = -1`), the two closed forms separately.
* Part (ii) is `absorption 1 V` for every certified `V` at `c = +1`,
  with `(3n + 1)/2^D` read in ℤ; `absorption c V` is the same
  implication at sign `c`. "FALSE at c = -1 for every V >= 5" is
  `¬ absorption (-1) V` (the bare implication: no `V >= 5` is
  certified at `c = -1`, so the certified form would be vacuous),
  with the witness facts `n_2 = 7`, `poleDepth (-1) 7 = 2`,
  `T_{-1}(7) = 5`, `T_{-1}(5) = 7` and `¬ ReachesOne (tc (-1)) 5`
  stated alongside.
* Part (iii): the odd elements of a basin-avoiding T-orbit are the
  iterates `(tc 1)^[k] x` of an odd `x` with `¬ ReachesOne (tc 1) x`
  (every iterate of an odd start is odd); for each, at its depth
  `D`, all three forms are asserted: `V * 2^D < 3n + 1`, the
  crash-cell form `∃ m, n = n_D + m 2^{D+1} ∧ (V - kappa_D)/6 < m`
  (read in ℚ), and `V * 2^D ≤ 3n`. The two "equivalently"s are also
  stated as equivalences for every odd `n` and every `V`
  (`slackForms`).
* "Maximal among odd bounds (every V >= 5 fails)" is
  `∀ V, 5 ≤ V → ¬ CertifiedBasinBound (-1) V`.
-/
import Collatz.Core
import Mathlib.Data.ZMod.Basic
import Mathlib.NumberTheory.Padics.PadicVal.Basic

namespace Collatz.L271

/-- The pole depth `D = v2(3n + c)` of the odd step at `n`. -/
def poleDepth (c : ℤ) (n : ℕ) : ℕ :=
  padicValNat 2 (3 * (n : ℤ) + c).toNat

/-- `T_c(n) = (3n + c)/2^{v2(3n+c)}`: the odd part of `3n + c`, the
crash image of the odd step at `n`. -/
def tc (c : ℤ) (n : ℕ) : ℕ :=
  oddPart (3 * (n : ℤ) + c).toNat

/-- "V >= 1 is a certified basin bound at c": every odd `u` with
`1 ≤ u ≤ V` reaches 1 under `T_c`. -/
def CertifiedBasinBound (c : ℤ) (V : ℕ) : Prop :=
  1 ≤ V ∧ ∀ u : ℕ, Odd u → 1 ≤ u → u ≤ V → ReachesOne (tc c) u

/-- `n_D = (2^D - c) * 3^{-1} mod 2^{D+1}`, as a value in
`[0, 2^(D+1))`. -/
def classRep (c : ℤ) (D : ℕ) : ℕ :=
  (((2 ^ D - c : ℤ) : ZMod (2 ^ (D + 1))) * (3 : ZMod (2 ^ (D + 1)))⁻¹).val

/-- `kappa_D = (3 n_D + c)/2^D`. -/
def kappa (c : ℤ) (D : ℕ) : ℤ :=
  (3 * (classRep c D : ℤ) + c) / 2 ^ D

/-- Part (i) at sign `c`, for every `D ≥ 1`: `n_D` is the least
positive member of the single residue class mod `2^(D+1)` holding the
odd `n` of depth `D`; the crash-image formula maps `m ≥ 0` to
`kappa_D + 6m`, the crash image of the class member, bijectively onto
the AP; and `kappa_D ∈ {1, 5}`. -/
def crashTables (c : ℤ) : Prop :=
  ∀ D : ℕ, 1 ≤ D →
    (0 < classRep c D ∧ classRep c D < 2 ^ (D + 1) ∧
      ∀ n : ℕ, 0 < n → n % 2 ^ (D + 1) = classRep c D → classRep c D ≤ n) ∧
    (∀ n : ℕ, (Odd n ∧ poleDepth c n = D) ↔ n % 2 ^ (D + 1) = classRep c D) ∧
    (∀ m : ℕ,
      (3 * ((classRep c D : ℤ) + m * 2 ^ (D + 1)) + c) / 2 ^ D = kappa c D + 6 * m ∧
      (tc c (classRep c D + m * 2 ^ (D + 1)) : ℤ) = kappa c D + 6 * m) ∧
    Set.BijOn (fun m : ℕ => (3 * ((classRep c D : ℤ) + m * 2 ^ (D + 1)) + c) / 2 ^ D)
      Set.univ {y : ℤ | ∃ k : ℕ, y = kappa c D + 6 * k} ∧
    (kappa c D = 1 ∨ kappa c D = 5)

/-- (i) "for every D >= 1 ... c in {+1, -1}": the crash tables at
both signs, with the closed forms -- at c = +1, kappa_D = 5 for D odd
and 1 for D even; at c = -1 anti-aligned. -/
def partI : Prop :=
  (∀ c : ℤ, c = 1 ∨ c = -1 → crashTables c) ∧
  (∀ D : ℕ, 1 ≤ D → kappa 1 D = if Odd D then 5 else 1) ∧
  (∀ D : ℕ, 1 ≤ D → kappa (-1) D = if Odd D then 1 else 5)

/-- Absorption at sign `c` and bound `V`: every odd `n` whose crash
image `(3n + c)/2^D` at `D = v2(3n + c)` is at most `V` reaches 1. -/
def absorption (c : ℤ) (V : ℕ) : Prop :=
  ∀ n D : ℕ, Odd n → D = poleDepth c n →
    (3 * (n : ℤ) + c) / 2 ^ D ≤ V → ReachesOne (tc c) n

/-- (ii) "Let V be a certified basin bound at c = +1: if n is odd,
D = v2(3n + 1), and (3n + 1)/2^D <= V, then the T-orbit of n reaches
1." -/
def partII : Prop :=
  ∀ V : ℕ, CertifiedBasinBound 1 V → absorption 1 V

/-- The three slack-floor forms of (iii) agree on every odd `n` at
its depth `D`: `3n + 1 > V * 2^D`, the crash-cell offset form
`m > (V - kappa_D)/6`, and the integer form `3n >= V * 2^D`. -/
def slackForms : Prop :=
  ∀ V n D : ℕ, Odd n → D = poleDepth 1 n →
    (V * 2 ^ D < 3 * n + 1 ↔
      ∃ m : ℕ, n = classRep 1 D + m * 2 ^ (D + 1) ∧ ((V : ℚ) - kappa 1 D) / 6 < m) ∧
    (V * 2 ^ D < 3 * n + 1 ↔ V * 2 ^ D ≤ 3 * n)

/-- (iii) "every odd element n of a basin-avoiding T-orbit at c = +1
satisfies 3n + 1 > V * 2^D at D = v2(3n + 1); equivalently its
crash-cell offset obeys m > (V - kappa_D)/6; equivalently, in
integers, 3n >= V * 2^D", for every certified `V` at `c = +1`. -/
def partIII : Prop :=
  slackForms ∧
  ∀ V : ℕ, CertifiedBasinBound 1 V →
    ∀ x : ℕ, Odd x → ¬ ReachesOne (tc 1) x →
      ∀ k n D : ℕ, n = (tc 1)^[k] x → D = poleDepth 1 n →
        V * 2 ^ D < 3 * n + 1 ∧
        (∃ m : ℕ, n = classRep 1 D + m * 2 ^ (D + 1) ∧ ((V : ℚ) - kappa 1 D) / 6 < m) ∧
        V * 2 ^ D ≤ 3 * n

/-- (iv) Part (i) at c = -1; the depth-2 taut visitor `n_2 = 7` has
crash image 5 and `{5, 7}` is a `T_{-1}`-cycle, so 5 never reaches 1;
absorption fails at c = -1 for every `V ≥ 5`; `V_- = 3` is certified
at c = -1 and every `V ≥ 5` fails. -/
def partIV : Prop :=
  crashTables (-1) ∧
  (classRep (-1) 2 = 7 ∧ poleDepth (-1) 7 = 2 ∧ tc (-1) 7 = 5 ∧ tc (-1) 5 = 7 ∧
    ¬ ReachesOne (tc (-1)) 5) ∧
  (∀ V : ℕ, 5 ≤ V → ¬ absorption (-1) V) ∧
  CertifiedBasinBound (-1) 3 ∧
  (∀ V : ℕ, 5 ≤ V → ¬ CertifiedBasinBound (-1) V)

/-- The full claim: parts (i)-(iv). -/
def statement : Prop :=
  partI ∧ partII ∧ partIII ∧ partIV

end Collatz.L271
