/-
Collatz/G0Cycles/L188_OstrowskiAnchorDichotomy/Statement.lean -- the
statement of claim L188 (Ostrowski anchor dichotomy).

Wiki claim: wiki/theory/g0_cycles/L188_ostrowski_anchor_dichotomy.
Statement field: Let theta = log2 3 with continued-fraction terms a_j,
convergents p_j/q_j, beta_j = |q_j theta - p_j|, margin convention
delta(x) = ceil(x theta) - x theta; fix a cap Mc within the certified
ladder, M1/M2 the largest odd/even index <= Mc - 1. Dichotomy (the
consumed surface): every b in [1, q_Mc) with delta(b) < 1/2 has an ODD
Ostrowski anchor (lowest nonzero digit index) -- equivalently
delta(b) > 1/2 for every even-anchored b; the even-anchor floor
splits by case, E(b) >= beta_{m+1} + beta_{M1+1} for even anchor
m <= M1 - 1 and E(b) >= beta_{M2} (exactly attained) at m = M2 >
M1. Support theorem: with anchor floors F(m) = beta_{m+1} +
beta_{M2+1} (m <= M2 - 1), F(M1) = beta_{M1} when M1 > M2 (even
caps; at odd caps M1 <= M2 - 1 and the general formula already
covers M1), and even-site floors
phi(i), each exactly attained by explicit convergent-difference
witnesses, every b with delta(b) < eps5(mLo, Mc) =
min(F(mLo - 2), min over live even sites of phi(i)) has support in
the odd band {mLo, ..., M1} with exactly additive margin, and
conversely; the bar is exactly sharp.

Rendering notes:

* `theta` is `Real.logb 2 3`. The continued fraction is the Gauss-map
  orbit `cfStream` (`x_0 = theta`, `x_{n+1} = (Int.fract x_n)⁻¹`), the
  terms are `cfA n = ⌊x_n⌋₊`, and the convergents are the recursions
  `convNum` (`p_j`) and `convDen` (`q_j`), as on L337; so
  `a_0 = a_1 = a_2 = 1` and `q_8 = 665`, `q_9 = 15601`.
* The cap: every statement part quantifies over every cap `Mc ≥ 2` (the
  least cap at which both M1 and M2 exist). The card's "within the
  certified ladder" (caps up to 200) is the scope of the computed
  evidence, not a hypothesis of the argument; dropping it makes the
  rendered statement stronger than the card's. `M1`/`M2` are
  `oddTop Mc`/`evenTop Mc`, read off the parity of `Mc - 1`.
* Ostrowski digits are digit vectors `c : ℕ → ℕ` with
  `Admissible Mc c`: `c_j = 0` for `j ≥ Mc`, `c_0 ≤ a_1 - 1`,
  `c_j ≤ a_{j+1}`, and `c_j = a_{j+1}` forcing `c_{j-1} = 0`. `b` is
  `ostValue Mc c = Σ_{j<Mc} c_j q_j`, and `IsRep Mc c b` says `c` is an
  admissible vector of value `b`. The prose's "the" Ostrowski digits of
  `b` is the part `ostrowski` (every `b < q_Mc` has exactly one
  admissible vector); every other part quantifies over that vector, so
  "every b in [1, q_Mc)" is `∀ b c, IsRep Mc c b → 1 ≤ b → b < q_Mc → ...`.
* The anchor is `IsAnchor c m` (`c_m ≠ 0`, all lower digits zero), and
  "the lowest even nonzero digit sits at i" is `IsLowestEven c i`.
  `E(b)` is `ostE Mc c = b theta - Σ_j c_j p_j`, the proof's
  `E(b) := b theta - sum_j c_j p_j`.
* Dichotomy: both the one-directional implication (delta < 1/2 forces
  an odd anchor) and its stated equivalent (every even anchor forces
  delta > 1/2) are stated.
* Even-anchor floor: "m <= M1 - 1" is `m + 1 ≤ M1`; "exactly attained"
  at `m = M2 > M1` is the bare convergent `b = q_{M2}`, whose digit
  vector has anchor `M2` and `E = beta_{M2}`.
* Anchor floors: `anchorFloor Mc m` is `F(m)`: `beta_m` when `m > M2`
  (for an odd anchor that is `m = M1 > M2`) and
  `beta_{m+1} + beta_{M2+1}` otherwise. The floor is stated for every
  `b` with `delta(b) < 1/2` and anchor `m`; "exactly attained by
  explicit convergent-difference witnesses" is stated with the witness
  values `q_{M2+1} - q_{m+1}` (odd `m ≤ M2 - 1`) and `q_{M1}`
  (`M1 > M2`), each with an admissible vector of anchor `m` and
  margin `F(m) < 1/2`.
* Even-site floors: the class is `delta(b) < 1/2`, odd anchor
  `m ≥ mLo`, lowest even nonzero digit at `i`. The two cases of
  `_proof.md` are stated with their floors `floorCA Mc i =
  beta_i + beta_{M2+1}` (case `c_i ≤ a_{i+1} - 1`, which forces
  `a_{i+1} ≥ 2`) and `floorCB Mc i = a_{i-1} beta_{i-2} + beta_{M2+1}`
  (case `c_i = a_{i+1}`, which forces `mLo + 3 ≤ i`); a case is live
  exactly under that forced condition, and `siteFloor mLo Mc i` is
  `phi(i)`, the minimum over the live cases in `WithTop ℝ` (`⊤` for a
  dead site, so a dead site admits no `b` in the class). The witnesses
  are `q_{M2+1} - q_i` (CA) and `q_{M2+1} - a_{i-1} q_{i-2}` (CB), each
  with an admissible vector in the class and margin exactly the floor.
  These parts are stated for every `mLo`.
* Support theorem: `mLo` is odd with `3 ≤ mLo ≤ M1` (from `_proof.md`
  part S); `gammaEven` is the `WithTop ℝ` infimum of `phi(i)` over even
  `i ∈ (mLo, M2]` (`⊤` when every site is dead), and `eps5` is
  `min(F(mLo - 2), gammaEven)`. "Support in the odd band" is
  `InOddBand mLo Mc c`; "exactly additive margin" is
  `delta(b) = Σ_j c_j beta_j` together with `ceil(b theta) = Σ_j c_j p_j`
  (from part S). "Conversely" is stated twice: every admissible
  odd-band vector realizes its beta-sum as its exact margin, and below
  every bar `eps ≤ eps5` the hit set `{b ∈ [1, q_Mc) : delta(b) < eps}`
  is exactly the set of values of nonzero admissible odd-band vectors
  with beta-sum below `eps`. "The bar is exactly sharp" is a `b` in
  `[1, q_Mc)` with `delta(b) = eps5` whose digit vector leaves the band.
-/
import Mathlib.Analysis.SpecialFunctions.Log.Base
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Order.WithBot

namespace Collatz.L188

/-- `theta = log2 3`. -/
noncomputable def theta : ℝ := Real.logb 2 3

/-- The Gauss-map orbit of `theta`: `x_0 = theta`, `x_{n+1} = 1 / frac(x_n)`. -/
noncomputable def cfStream : ℕ → ℝ
  | 0 => theta
  | n + 1 => (Int.fract (cfStream n))⁻¹

/-- The continued-fraction terms `a_n = floor(x_n)` of
`log2 3 = [1; 1, 1, 2, 2, 3, ...]`. -/
noncomputable def cfA (n : ℕ) : ℕ := ⌊cfStream n⌋₊

/-- The convergent numerators `p_j`: `p_0 = a_0`, `p_1 = a_0 a_1 + 1`,
`p_j = a_j p_{j-1} + p_{j-2}`. -/
noncomputable def convNum : ℕ → ℕ
  | 0 => cfA 0
  | 1 => cfA 0 * cfA 1 + 1
  | j + 2 => cfA (j + 2) * convNum (j + 1) + convNum j

/-- The convergent denominators `q_j`: `q_0 = 1`, `q_1 = a_1`,
`q_j = a_j q_{j-1} + q_{j-2}`. -/
noncomputable def convDen : ℕ → ℕ
  | 0 => 1
  | 1 => cfA 1
  | j + 2 => cfA (j + 2) * convDen (j + 1) + convDen j

/-- `beta_j = |q_j theta - p_j|`. -/
noncomputable def beta (j : ℕ) : ℝ := |(convDen j : ℝ) * theta - convNum j|

/-- The margin `delta(x) = ceil(x theta) - x theta`. -/
noncomputable def delta (x : ℕ) : ℝ := ⌈(x : ℝ) * theta⌉ - (x : ℝ) * theta

/-- `M1`: the largest odd index `≤ Mc - 1`. -/
def oddTop (Mc : ℕ) : ℕ := if Odd (Mc - 1) then Mc - 1 else Mc - 2

/-- `M2`: the largest even index `≤ Mc - 1`. -/
def evenTop (Mc : ℕ) : ℕ := if Even (Mc - 1) then Mc - 1 else Mc - 2

/-- Ostrowski admissibility of the digit vector `c_0, ..., c_{Mc-1}`:
digits vanish from `Mc` on, `0 ≤ c_0 ≤ a_1 - 1`, `0 ≤ c_j ≤ a_{j+1}`, and
`c_j = a_{j+1}` forces `c_{j-1} = 0`. -/
def Admissible (Mc : ℕ) (c : ℕ → ℕ) : Prop :=
  (∀ j, Mc ≤ j → c j = 0) ∧ c 0 ≤ cfA 1 - 1 ∧ (∀ j, c j ≤ cfA (j + 1)) ∧
    ∀ j, c (j + 1) = cfA (j + 2) → c j = 0

/-- The value `Σ_{j<Mc} c_j q_j` of a digit vector. -/
noncomputable def ostValue (Mc : ℕ) (c : ℕ → ℕ) : ℕ :=
  ∑ j ∈ Finset.range Mc, c j * convDen j

/-- The numerator sum `Σ_{j<Mc} c_j p_j` of a digit vector. -/
noncomputable def ostNum (Mc : ℕ) (c : ℕ → ℕ) : ℕ :=
  ∑ j ∈ Finset.range Mc, c j * convNum j

/-- `E(b) = b theta - Σ_j c_j p_j` for the digit vector `c` of `b`. -/
noncomputable def ostE (Mc : ℕ) (c : ℕ → ℕ) : ℝ :=
  (ostValue Mc c : ℝ) * theta - ostNum Mc c

/-- `c` is an Ostrowski digit vector (cap `Mc`) of `b`. -/
def IsRep (Mc : ℕ) (c : ℕ → ℕ) (b : ℕ) : Prop :=
  Admissible Mc c ∧ ostValue Mc c = b

/-- `m` is the Ostrowski anchor (lowest nonzero digit index) of `c`. -/
def IsAnchor (c : ℕ → ℕ) (m : ℕ) : Prop :=
  c m ≠ 0 ∧ ∀ j < m, c j = 0

/-- The lowest even nonzero digit of `c` sits at `i`. -/
def IsLowestEven (c : ℕ → ℕ) (i : ℕ) : Prop :=
  Even i ∧ c i ≠ 0 ∧ ∀ j < i, Even j → c j = 0

/-- The support of `c` lies in the odd band `{mLo, mLo + 2, ..., M1}`. -/
def InOddBand (mLo Mc : ℕ) (c : ℕ → ℕ) : Prop :=
  ∀ j, c j ≠ 0 → Odd j ∧ mLo ≤ j ∧ j ≤ oddTop Mc

/-- The anchor floor `F(m)`: `beta_{M1}` at `m = M1 > M2`, else
`beta_{m+1} + beta_{M2+1}`. -/
noncomputable def anchorFloor (Mc m : ℕ) : ℝ :=
  if evenTop Mc < m then beta m else beta (m + 1) + beta (evenTop Mc + 1)

/-- The case-CA even-site floor `beta_i + beta_{M2+1}`. -/
noncomputable def floorCA (Mc i : ℕ) : ℝ :=
  beta i + beta (evenTop Mc + 1)

/-- The case-CB even-site floor `a_{i-1} beta_{i-2} + beta_{M2+1}`. -/
noncomputable def floorCB (Mc i : ℕ) : ℝ :=
  cfA (i - 1) * beta (i - 2) + beta (evenTop Mc + 1)

/-- The even-site floor `phi(i)`: the minimum over the live cases (CA live
iff `a_{i+1} ≥ 2`, CB live iff `mLo + 3 ≤ i`), `⊤` at a dead site. -/
noncomputable def siteFloor (mLo Mc i : ℕ) : WithTop ℝ :=
  (if 2 ≤ cfA (i + 1) then ((floorCA Mc i : ℝ) : WithTop ℝ) else ⊤) ⊓
    (if mLo + 3 ≤ i then ((floorCB Mc i : ℝ) : WithTop ℝ) else ⊤)

/-- `gamma_even(mLo, Mc)`: the minimum of `phi(i)` over even `i` in
`(mLo, M2]`, `⊤` when every site is dead. -/
noncomputable def gammaEven (mLo Mc : ℕ) : WithTop ℝ :=
  ((Finset.Ioc mLo (evenTop Mc)).filter Even).inf (siteFloor mLo Mc)

/-- `eps5(mLo, Mc) = min(F(mLo - 2), gamma_even(mLo, Mc))`. -/
noncomputable def eps5 (mLo Mc : ℕ) : WithTop ℝ :=
  ((anchorFloor Mc (mLo - 2) : ℝ) : WithTop ℝ) ⊓ gammaEven mLo Mc

/-- Ostrowski numeration: every `b < q_Mc` has exactly one admissible
digit vector. -/
def ostrowski : Prop :=
  ∀ Mc b : ℕ, b < convDen Mc → ∃! c : ℕ → ℕ, IsRep Mc c b

/-- Dichotomy: every `b ∈ [1, q_Mc)` with `delta(b) < 1/2` has an odd
anchor; equivalently every even-anchored `b` has `delta(b) > 1/2`. -/
def dichotomy : Prop :=
  ∀ Mc : ℕ, 2 ≤ Mc → ∀ (b : ℕ) (c : ℕ → ℕ), IsRep Mc c b → 1 ≤ b → b < convDen Mc →
    (delta b < 1 / 2 → ∀ m, IsAnchor c m → Odd m) ∧
      (∀ m, IsAnchor c m → Even m → 1 / 2 < delta b)

/-- The two-case even-anchor floor: `E(b) ≥ beta_{m+1} + beta_{M1+1}` for
even anchor `m ≤ M1 - 1`, `E(b) ≥ beta_{M2}` at `m = M2 > M1`, the latter
exactly attained by `b = q_{M2}`. -/
def evenAnchorFloor : Prop :=
  ∀ Mc : ℕ, 2 ≤ Mc →
    (∀ (b : ℕ) (c : ℕ → ℕ), IsRep Mc c b → 1 ≤ b → b < convDen Mc →
      ∀ m, IsAnchor c m → Even m →
        (m + 1 ≤ oddTop Mc → beta (m + 1) + beta (oddTop Mc + 1) ≤ ostE Mc c) ∧
          (m = evenTop Mc → oddTop Mc < evenTop Mc → beta (evenTop Mc) ≤ ostE Mc c)) ∧
      (oddTop Mc < evenTop Mc →
        ∃ c : ℕ → ℕ, IsRep Mc c (convDen (evenTop Mc)) ∧ IsAnchor c (evenTop Mc) ∧
          ostE Mc c = beta (evenTop Mc))

/-- Anchor floors: `delta(b) ≥ F(m)` for every `b` with `delta(b) < 1/2`
and anchor `m`, each floor exactly attained by its convergent-difference
witness. -/
def anchorFloors : Prop :=
  ∀ Mc : ℕ, 2 ≤ Mc →
    (∀ (b : ℕ) (c : ℕ → ℕ), IsRep Mc c b → 1 ≤ b → b < convDen Mc → delta b < 1 / 2 →
      ∀ m, IsAnchor c m → anchorFloor Mc m ≤ delta b) ∧
    (∀ m, Odd m → m + 1 ≤ evenTop Mc →
      ∃ c : ℕ → ℕ, IsRep Mc c (convDen (evenTop Mc + 1) - convDen (m + 1)) ∧ IsAnchor c m ∧
        delta (convDen (evenTop Mc + 1) - convDen (m + 1)) = anchorFloor Mc m ∧
        anchorFloor Mc m < 1 / 2) ∧
    (evenTop Mc < oddTop Mc →
      ∃ c : ℕ → ℕ, IsRep Mc c (convDen (oddTop Mc)) ∧ IsAnchor c (oddTop Mc) ∧
        delta (convDen (oddTop Mc)) = anchorFloor Mc (oddTop Mc) ∧
        anchorFloor Mc (oddTop Mc) < 1 / 2)

/-- Even-site floors: in the class `delta(b) < 1/2`, odd anchor `m ≥ mLo`,
lowest even digit at `i`, case CA forces `a_{i+1} ≥ 2` and
`delta(b) ≥ beta_i + beta_{M2+1}`, case CB forces `mLo + 3 ≤ i` and
`delta(b) ≥ a_{i-1} beta_{i-2} + beta_{M2+1}`, so `delta(b) ≥ phi(i)`;
each live case is exactly attained by its convergent-difference
witness. -/
def evenSiteFloors : Prop :=
  ∀ Mc : ℕ, 2 ≤ Mc → ∀ mLo : ℕ,
    (∀ (b : ℕ) (c : ℕ → ℕ), IsRep Mc c b → 1 ≤ b → b < convDen Mc → delta b < 1 / 2 →
      ∀ m, IsAnchor c m → Odd m → mLo ≤ m → ∀ i, IsLowestEven c i →
        (c i ≤ cfA (i + 1) - 1 → 2 ≤ cfA (i + 1) ∧ floorCA Mc i ≤ delta b) ∧
        (c i = cfA (i + 1) → mLo + 3 ≤ i ∧ floorCB Mc i ≤ delta b) ∧
        siteFloor mLo Mc i ≤ ((delta b : ℝ) : WithTop ℝ)) ∧
    (∀ i, Even i → mLo < i → i ≤ evenTop Mc → 2 ≤ cfA (i + 1) →
      ∃ c : ℕ → ℕ, IsRep Mc c (convDen (evenTop Mc + 1) - convDen i) ∧
        IsAnchor c (i - 1) ∧ IsLowestEven c i ∧ c i = cfA (i + 1) - 1 ∧
        delta (convDen (evenTop Mc + 1) - convDen i) = floorCA Mc i ∧ floorCA Mc i < 1 / 2) ∧
    (∀ i, Even i → mLo + 3 ≤ i → i ≤ evenTop Mc →
      ∃ c : ℕ → ℕ, IsRep Mc c (convDen (evenTop Mc + 1) - cfA (i - 1) * convDen (i - 2)) ∧
        IsAnchor c (i - 3) ∧ IsLowestEven c i ∧ c i = cfA (i + 1) ∧
        delta (convDen (evenTop Mc + 1) - cfA (i - 1) * convDen (i - 2)) = floorCB Mc i ∧
        floorCB Mc i < 1 / 2)

/-- The support theorem: below `eps5(mLo, Mc)` the support lies in the odd
band with exactly additive margin; conversely every admissible odd-band
vector realizes its beta-sum, so below any bar `≤ eps5` the hit set is the
admissible odd-band vector set below the bar; and the bar is exactly
sharp. -/
def supportTheorem : Prop :=
  ∀ Mc : ℕ, 2 ≤ Mc → ∀ mLo : ℕ, Odd mLo → 3 ≤ mLo → mLo ≤ oddTop Mc →
    (∀ (b : ℕ) (c : ℕ → ℕ), IsRep Mc c b → 1 ≤ b → b < convDen Mc →
      ((delta b : ℝ) : WithTop ℝ) < eps5 mLo Mc →
        InOddBand mLo Mc c ∧ delta b = ∑ j ∈ Finset.range Mc, (c j : ℝ) * beta j ∧
          ⌈(b : ℝ) * theta⌉ = (ostNum Mc c : ℤ)) ∧
    (∀ c : ℕ → ℕ, Admissible Mc c → InOddBand mLo Mc c →
      delta (ostValue Mc c) = ∑ j ∈ Finset.range Mc, (c j : ℝ) * beta j ∧
        ⌈(ostValue Mc c : ℝ) * theta⌉ = (ostNum Mc c : ℤ)) ∧
    (∀ eps : ℝ, (eps : WithTop ℝ) ≤ eps5 mLo Mc → ∀ b : ℕ,
      (1 ≤ b ∧ b < convDen Mc ∧ delta b < eps) ↔
        ∃ c : ℕ → ℕ, Admissible Mc c ∧ InOddBand mLo Mc c ∧ c ≠ 0 ∧ ostValue Mc c = b ∧
          ∑ j ∈ Finset.range Mc, (c j : ℝ) * beta j < eps) ∧
    (∃ (b : ℕ) (c : ℕ → ℕ), IsRep Mc c b ∧ 1 ≤ b ∧ b < convDen Mc ∧
      ((delta b : ℝ) : WithTop ℝ) = eps5 mLo Mc ∧ ¬ InOddBand mLo Mc c)

/-- The full claim: Ostrowski numeration, the dichotomy, the two-case
even-anchor floor, the anchor floors, the even-site floors and the support
theorem, at every cap `Mc ≥ 2`. -/
def statement : Prop :=
  ostrowski ∧ dichotomy ∧ evenAnchorFloor ∧ anchorFloors ∧ evenSiteFloors ∧ supportTheorem

end Collatz.L188
