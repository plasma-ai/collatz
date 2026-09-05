/-
Collatz/G2Divergence/L172_RationalGenfunPeriodicity/Statement.lean --
the statement of claim L172 (rational genfun periodicity).

Wiki claim: collatz/theory/g2_divergence/gf/L172_rational_genfun_periodicity.
Statement field: fix an odd integer a >= 3, an odd integer k, and a
normalization sigma in {0, 1}; define the parity-driven affine map U
on Z by U(x) = (a x + k) / 2^sigma for x odd and U(x) = x / 2 for x
even (sigma = 0 is the unshortened normalization, U = C; sigma = 1
the shortened, U = T; named instances a = 3, k = 1; a = 3, k = -1;
a = 5, k = 1 -- both normalizations, all integer seeds). For n in Z
let a_m = U^m(n) and F_n(z) = sum_{m>=0} a_m z^m be the forward-orbit
generating function. Lemma A: if F_n is a rational function, the
orbit (a_m) is eventually periodic. C1: F_n rational <=> orbit
eventually periodic <=> F_n rational with all poles simple and
located at roots of unity. C2: a divergent orbit (|a_m| -> infinity;
the only alternative to eventual periodicity) has irrational F_n.
C3 (Bell-Lagarias sec.-7 resolution): for the shortened map T_k
(a = 3, k = +-1) and any seed n >= 1, the Berg-Meinardus generating
function h_{k,n} is rational iff the orbit is eventually periodic;
in particular a divergent trajectory has non-rational h_{k,n}.

Rendering notes:

* "Rational" is read FORMALLY -- `Q * F = P` over `PowerSeries ℤ`
  with `Q ≠ 0` (`IsRatGF`) -- under the statement's own license:
  ""rational" may be read analytically or formally -- the readings
  coincide for series of positive radius". The analytic reading is
  not formalized; no part here needs it.
* C1's third face, "rational with all poles simple and located at
  roots of unity", is rendered as clearability by a denominator of
  the explicit form `1 - X^p` (p >= 1): `1 - X^p` is squarefree with
  root set exactly the p-th roots of unity, so these are precisely
  the simple-poles-at-roots-of-unity rational functions with no pole
  at 0 -- and orbit generating functions have no pole at 0.
* C2's parenthetical "(|a_m| -> infinity; the only alternative to
  eventual periodicity)" is carried as its own named part
  (`c2Dichotomy`); the divergence signature is
  `c2DivergenceSignature`.
* C3 is rendered at the statement's displayed headline members
  k = 1 and k = -1 (seeds n >= 1, sigma = 1, a = 3), with both the
  biconditional and the "in particular" divergence clause. The
  claim page's display-scope note (the resolved Bell-Lagarias family
  runs over odd k == +-1 (mod 6), all inside Lemma A's scope) is
  carried by `lemmaA`/`c1Biconditional`, quantified over ALL odd k.
* The setting's convention sentence "sigma = 0 is the unshortened
  normalization, U = C; sigma = 1 the shortened, U = T" is carried
  as the named part `coreInstances`, identifying the named instance
  a = 3, k = 1 at each normalization with the frozen core's
  `collatzC` / `collatzT` on the natural numbers (where the core
  maps live).
* The setting's `3 ≤ a` is carried verbatim in every part's
  hypothesis bundle (the proof consumes only `Odd a`; the page's
  transport remark says the same of the prose proof).
* Parity is tested as `x % 2 = 0` (`Int.emod`); all divisions taken
  by the development are exact, so the `Int` division convention is
  immaterial -- every proof exits through cleared step lemmas
  (Proof.lean).
-/
import Collatz.Core
import Mathlib.RingTheory.PowerSeries.Basic
import Mathlib.Order.Filter.AtTopBot.Basic

namespace Collatz

open Polynomial PowerSeries

/-! ## The claim's vocabulary: the parity-driven affine system, its
orbit generating function, and the two target properties -/

/-- The **parity-driven affine map** `U` of the claim's setting:
`U x = (a x + k) / 2^σ` for odd `x`, `x / 2` for even `x`. Parity is
tested as `x % 2 = 0`; the divisions are exact on every branch the
statement quantifies over (odd·odd + odd is even), so the `Int`
division convention is immaterial. -/
def gfU (a k : ℤ) (σ : ℕ) (x : ℤ) : ℤ :=
  if x % 2 = 0 then x / 2 else (a * x + k) / 2 ^ σ

/-- The **forward orbit** `a_m = U^m(n)` (any integer seed `n`). -/
def gfOrbit (a k : ℤ) (σ : ℕ) (n : ℤ) (m : ℕ) : ℤ :=
  (gfU a k σ)^[m] n

/-- The **forward-orbit generating function**
`F_n = ∑ a_m z^m ∈ ℤ⟦z⟧` (integer coefficients, per the card). -/
noncomputable def gfGF (a k : ℤ) (σ : ℕ) (n : ℤ) : PowerSeries ℤ :=
  PowerSeries.mk (gfOrbit a k σ n)

/-- **Formal rationality** of an integer power series (the card's
formal reading of "rational"): `Q * F = P` as formal power series,
for integer polynomials `P`, `Q` with `Q ≠ 0`. -/
def IsRatGF (F : PowerSeries ℤ) : Prop :=
  ∃ P Q : Polynomial ℤ, Q ≠ 0 ∧
    (Q : PowerSeries ℤ) * F = (P : PowerSeries ℤ)

/-- **Eventual periodicity** of an integer sequence: some period
`P ≥ 1` holds from some onset `K` on. -/
def EventuallyPeriodicSeq (s : ℕ → ℤ) : Prop :=
  ∃ K P : ℕ, 1 ≤ P ∧ ∀ m, K ≤ m → s (m + P) = s m

namespace L172

/-! ### The named statement parts -/

/-- **The setting's convention sentence**: at the named instance
`a = 3, k = 1`, the normalization `σ = 0` is the frozen core's
charter map `C` and `σ = 1` its shortcut map `T` (on the natural
numbers, where the core maps live). -/
def coreInstances : Prop :=
  ∀ x : ℕ, gfU 3 1 0 (x : ℤ) = (collatzC x : ℤ) ∧
    gfU 3 1 1 (x : ℤ) = (collatzT x : ℤ)

/-- **Lemma A**: for every parity-driven affine system (odd `a ≥ 3`,
odd `k`, `σ ∈ {0, 1}`) and every integer seed, a (formally) rational
forward-orbit generating function forces an eventually periodic
orbit. -/
def lemmaA : Prop :=
  ∀ a k : ℤ, Odd a → 3 ≤ a → Odd k → ∀ σ : ℕ, σ ≤ 1 → ∀ n : ℤ,
    IsRatGF (gfGF a k σ n) → EventuallyPeriodicSeq (gfOrbit a k σ n)

/-- **Corollary C1 (exact biconditional)**: `F_n` is rational iff the
orbit is eventually periodic, and iff `F_n` is clearable by the
explicit simple-pole denominator `1 - X^p` -- the rendering of
"rational with all poles simple and located at roots of unity". -/
def c1Biconditional : Prop :=
  ∀ a k : ℤ, Odd a → 3 ≤ a → Odd k → ∀ σ : ℕ, σ ≤ 1 → ∀ n : ℤ,
    (IsRatGF (gfGF a k σ n) ↔ EventuallyPeriodicSeq (gfOrbit a k σ n)) ∧
    (IsRatGF (gfGF a k σ n) ↔
      ∃ p : ℕ, 1 ≤ p ∧ ∃ Pl : Polynomial ℤ,
        ((1 - Polynomial.X ^ p : Polynomial ℤ) : PowerSeries ℤ) *
          gfGF a k σ n = (Pl : PowerSeries ℤ))

/-- **Corollary C2, dichotomy clause**: divergence
(`|a_m| → ∞`) is the only alternative to eventual periodicity. -/
def c2Dichotomy : Prop :=
  ∀ a k : ℤ, Odd a → 3 ≤ a → Odd k → ∀ σ : ℕ, σ ≤ 1 → ∀ n : ℤ,
    EventuallyPeriodicSeq (gfOrbit a k σ n) ∨
      Filter.Tendsto (fun m => |gfOrbit a k σ n m|) Filter.atTop
        Filter.atTop

/-- **Corollary C2, divergence signature**: a divergent orbit has
irrational (non-rational) generating function. -/
def c2DivergenceSignature : Prop :=
  ∀ a k : ℤ, Odd a → 3 ≤ a → Odd k → ∀ σ : ℕ, σ ≤ 1 → ∀ n : ℤ,
    Filter.Tendsto (fun m => |gfOrbit a k σ n m|) Filter.atTop
      Filter.atTop → ¬IsRatGF (gfGF a k σ n)

/-- **Corollary C3 (Bell-Lagarias sec.-7 resolution)**, at the
statement's displayed headline members: for the shortened map
(`σ = 1`, `a = 3`) with `k = ±1` and any seed `n ≥ 1`, the
Berg-Meinardus forward-orbit generating function is rational iff the
orbit is eventually periodic; in particular a divergent trajectory
has non-rational generating function. -/
def c3BellLagarias : Prop :=
  ∀ k : ℤ, k = 1 ∨ k = -1 → ∀ n : ℤ, 1 ≤ n →
    (IsRatGF (gfGF 3 k 1 n) ↔ EventuallyPeriodicSeq (gfOrbit 3 k 1 n)) ∧
    (Filter.Tendsto (fun m => |gfOrbit 3 k 1 n m|) Filter.atTop
      Filter.atTop → ¬IsRatGF (gfGF 3 k 1 n))

/-- **L172 (rational genfun periodicity)**: the setting's named-map
conventions, Lemma A, the C1 exact biconditional (both faces), the
C2 dichotomy and divergence signature, and the C3 Bell-Lagarias
section-7 resolution. -/
def statement : Prop :=
  coreInstances ∧ lemmaA ∧ c1Biconditional ∧ c2Dichotomy ∧
    c2DivergenceSignature ∧ c3BellLagarias

end L172

end Collatz
