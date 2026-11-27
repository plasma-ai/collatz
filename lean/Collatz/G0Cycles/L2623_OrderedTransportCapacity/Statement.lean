/-
Collatz/G0Cycles/L2623_OrderedTransportCapacity/Statement.lean -- the
statement of claim L2623 (ordered transport capacity).

Wiki claim: wiki/theory/g0_cycles/L2623_ordered_transport_capacity.
Statement field: For a primitive positive exponent word with K>=2 distinct
literal rational unit-cycle values y_i>1 and rho=3^K/2^E<1,
choose a homogeneous record phase and use H=K/[3(1-rho)].
With the transported intervals and two-sided CRT classes defined
in the proof, the rank-greedy representatives are coordinatewise
least among all ordered assignments. Such an assignment exists
if and only if each greedy value is below its upper endpoint.
Failure therefore excludes an ordinary integer realization.
For common positive depths f,h, every selected row defect is
divisible by its source cylinder modulus and obeys the proof's
strict transported size bound. For an integer B>=2, intersecting
at a phase all windows f,h>=1, f+h<=B is exactly the cylinder f=h=B-1.

Rendering notes:

* A word is `e : ℤ → ℕ` with period `K` (`IsWord`: `2 ≤ K`, letters
  `≥ 1`, `3^K < 2^E`, `E = outSum e 0 K` the letter sum of one period);
  indices outside `[0, K)` are the cyclic ones, which is how the
  proof's "cyclic indices" (incoming sums `B_{i,j}`) are read. A
  phase is a natural number `i < K`, cast to `ℤ` inside `e`.
  "Primitive" is `Primitive`: no proper period `0 < d < K`.
* The literal unit cycle is `y : ℤ → ℚ` with period `K` and rows
  `2^{e_i} y_{i+1} = 3 y_i + 1` (`UnitCycle`); "K distinct values
  y_i > 1" is `1 < y i` and injectivity of `y` on `[0, K)`.
* "Choose a homogeneous record phase" is `RecordPhase e K 0`: phase 0
  is a phase at which every incoming gain `3^n / 2^{B_{0,n}}`,
  `1 ≤ n ≤ K`, is below one (stated as `3^n < 2^{B_{0,n}}`); the
  first conjunct of `statement` says every word has such a phase
  (rotating it to zero is the choice of the proof). `H` is `H e K`.
* The prefix data are `u i = 3^i / 2^{S_i}` and
  `beta i = C_i / 2^{S_i}`, where `S_i = outSum e 0 i` and the carry
  `C_i = outCarry e 0 i` is the front recursion
  `C_{i+1} = 3 C_i + 2^{S_i}`, i.e. `y_i = u_i y_0 + beta_i`. The
  transported interval is `[lower e i, upper e K i)`.
* The window data at phase `i` and depths `f, h` are
  `F = outSum e i f`, `C_{i,f} = outCarry e i f` (same recursion from
  phase `i`), `B_{i,j} = inSum e i j`, and the modulus
  `M = 2^{F+1} 3^h` (`modulus`). `IsResidue` states the two
  congruences of the proof literally in `ZMod`
  (`(3^f)⁻¹`, `(2^{B})⁻¹` are the `ZMod` inverses, units there);
  `residue` is the representative in `[0, M)` satisfying both, chosen
  by `Classical.epsilon` (existence and uniqueness is the Chinese
  remainder theorem, proved in Proof.lean). `InClass` is the
  cylinder: integers congruent to `residue` modulo `M`.
* `ceilPt` is the proof's `ceil_i(z) = r_i + M_i ⌈(z - r_i)/M_i⌉`.
  The depth pair at phase `i` is `(f i, h i)` (different depths at
  different phases are allowed, as the proof says); `greedy` is the
  rank recursion along `σ`, where `σ j` is the phase of rank `j`
  (`IsRankOrder`: `σ` maps `[0, K)` onto itself and `y ∘ σ` is
  strictly increasing, so `σ` orders the distinct values increasingly).
  `greedy j` is the proof's `p_{σ(j)}`.
* An "ordered assignment" (`Admissible`) is one integer per phase,
  positive, in `[lower, upper)`, in the phase's cylinder, with the
  integer order the order of the rational values `y`. "Coordinatewise
  least" is `greedy j ≤ q (σ j)` for every admissible `q`. "Exists iff
  each greedy value is below its upper endpoint" is part (B).
* "Failure excludes an ordinary integer realization" is stated twice,
  as the exclusion of any admissible assignment and as the exclusion
  of the literal cycle being integer-valued (all `y_i` integers).
* Row defect `R_i = 2^{e_i} p_{i+1} - 3 p_i - 1` with `p_K = p_0`
  (`rowDefect`); the integers `p_i` lie in the interval
  `[lower, upper)` and in their cylinders of common depths `f, h ≥ 1`. The strict transported bounds are
  `|R_i| < 3 u_i (H - 1)` for `i < K - 1` and
  `|R_{K-1}| < 2^{e_{K-1}} (H - 1)`.
* Window intersection: for every phase `i` and integer `B ≥ 2`, an
  integer lies in every cylinder `(f, h)` with `f, h ≥ 1`,
  `f + h ≤ B`, iff it lies in the cylinder `(B-1, B-1)`.
-/
import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Rat.Floor

namespace Collatz.L2623

/-- `F = e_i + ... + e_{i+f-1}`: the outgoing exponent sum of `f` rows
from phase `i`. -/
def outSum (e : ℤ → ℕ) (i : ℤ) (f : ℕ) : ℕ :=
  ∑ t ∈ Finset.range f, e (i + t)

/-- The outgoing carry `C_{i,f}`: `2^F y_{i+f} = 3^f y_i + C_{i,f}`, by
the recursion `C_{i,f+1} = 3 C_{i,f} + 2^{F_{i,f}}`. -/
def outCarry (e : ℤ → ℕ) (i : ℤ) : ℕ → ℕ
  | 0 => 0
  | f + 1 => 3 * outCarry e i f + 2 ^ outSum e i f

/-- `B_{i,j} = e_{i-1} + ... + e_{i-j}`: the incoming exponent sum of `j`
rows ending at phase `i` (cyclic indices). -/
def inSum (e : ℤ → ℕ) (i : ℤ) (j : ℕ) : ℕ :=
  ∑ r ∈ Finset.range j, e (i - 1 - r)

/-- `u_i = 3^i / 2^{S_i}`. -/
def u (e : ℤ → ℕ) (i : ℕ) : ℚ :=
  3 ^ i / 2 ^ outSum e 0 i

/-- `beta_i = C_i / 2^{S_i}`. -/
def beta (e : ℤ → ℕ) (i : ℕ) : ℚ :=
  (outCarry e 0 i : ℚ) / 2 ^ outSum e 0 i

/-- `rho = 3^K / 2^E`. -/
def rho (e : ℤ → ℕ) (K : ℕ) : ℚ :=
  3 ^ K / 2 ^ outSum e 0 K

/-- `H = K / [3 (1 - rho)]`. -/
def H (e : ℤ → ℕ) (K : ℕ) : ℚ :=
  (K : ℚ) / (3 * (1 - rho e K))

/-- Lower endpoint `ell_i = u_i + beta_i` of the transported interval. -/
def lower (e : ℤ → ℕ) (i : ℕ) : ℚ :=
  u e i + beta e i

/-- Upper endpoint `U_i = u_i H + beta_i` of the transported interval. -/
def upper (e : ℤ → ℕ) (K i : ℕ) : ℚ :=
  u e i * H e K + beta e i

/-- The modulus `M_i = 2^{F_i + 1} 3^h` of the depth-`(f, h)` cylinder at
phase `i`. -/
def modulus (e : ℤ → ℕ) (f h : ℕ) (i : ℤ) : ℕ :=
  2 ^ (outSum e i f + 1) * 3 ^ h

/-- The two CRT congruences of the proof for `r` at phase `i`, depths
`f, h`: `r = (2^F - C_{i,f}) 3^{-f}` modulo `2^{F+1}` and
`r = SUM_{j=1}^h 3^{j-1} 2^{-B_{i,j}}` modulo `3^h`. -/
def IsResidue (e : ℤ → ℕ) (f h : ℕ) (i r : ℤ) : Prop :=
  ((r : ZMod (2 ^ (outSum e i f + 1))) =
      (2 ^ outSum e i f - (outCarry e i f : ZMod (2 ^ (outSum e i f + 1)))) *
        ((3 : ZMod (2 ^ (outSum e i f + 1))) ^ f)⁻¹) ∧
    ((r : ZMod (3 ^ h)) =
      ∑ j ∈ Finset.range h, 3 ^ j * ((2 : ZMod (3 ^ h)) ^ inSum e i (j + 1))⁻¹)

/-- The residue `r_i` in `[0, M_i)` satisfying both congruences. -/
noncomputable def residue (e : ℤ → ℕ) (f h : ℕ) (i : ℤ) : ℤ :=
  Classical.epsilon fun r : ℤ =>
    0 ≤ r ∧ r < (modulus e f h i : ℤ) ∧ IsResidue e f h i r

/-- The cylinder: `p` lies in the class of `r_i` modulo `M_i`. -/
def InClass (e : ℤ → ℕ) (f h : ℕ) (i p : ℤ) : Prop :=
  p ≡ residue e f h i [ZMOD (modulus e f h i : ℤ)]

/-- `ceil_i(z) = r_i + M_i ⌈(z - r_i) / M_i⌉`. -/
noncomputable def ceilPt (e : ℤ → ℕ) (f h : ℕ) (i : ℤ) (z : ℚ) : ℤ :=
  residue e f h i +
    (modulus e f h i : ℤ) *
      ⌈(z - (residue e f h i : ℚ)) / (modulus e f h i : ℚ)⌉

/-- The rank-greedy representatives: `greedy j` is `p_{σ(j)}`, with
depths `(f i, h i)` at phase `i`. -/
noncomputable def greedy (e : ℤ → ℕ) (f h σ : ℕ → ℕ) : ℕ → ℤ
  | 0 => ceilPt e (f (σ 0)) (h (σ 0)) (σ 0) (max 1 (lower e (σ 0)))
  | j + 1 =>
      ceilPt e (f (σ (j + 1))) (h (σ (j + 1))) (σ (j + 1))
        (max (lower e (σ (j + 1))) ((greedy e f h σ j + 2 : ℤ) : ℚ))

/-- `σ j` is the phase of rank `j`: `σ` maps `[0, K)` onto itself and
orders the values `y` strictly increasingly. -/
def IsRankOrder (K : ℕ) (y : ℤ → ℚ) (σ : ℕ → ℕ) : Prop :=
  (∀ j < K, σ j < K) ∧ (∀ i < K, ∃ j < K, σ j = i) ∧
    ∀ j < K, ∀ k < K, j < k → y (σ j) < y (σ k)

/-- An ordered assignment: one positive integer `q i` per phase, in the
transported interval and in the cylinder of depth `(f i, h i)`, whose
integer order is the order of the values `y`. -/
def Admissible (K : ℕ) (e : ℤ → ℕ) (y : ℤ → ℚ) (f h : ℕ → ℕ) (q : ℕ → ℤ) :
    Prop :=
  (∀ i < K, 1 ≤ q i ∧ lower e i ≤ (q i : ℚ) ∧ (q i : ℚ) < upper e K i ∧
      InClass e (f i) (h i) i (q i)) ∧
    ∀ i < K, ∀ k < K, y i < y k → q i < q k

/-- The row defect `R_i = 2^{e_i} p_{i+1} - 3 p_i - 1`, `p_K = p_0`. -/
def rowDefect (e : ℤ → ℕ) (K : ℕ) (p : ℕ → ℤ) (i : ℕ) : ℤ :=
  2 ^ e i * p ((i + 1) % K) - 3 * p i - 1

/-- The standing hypotheses on the word: `K ≥ 2`, `K`-periodic, positive
letters, and `rho = 3^K / 2^E < 1`. -/
def IsWord (e : ℤ → ℕ) (K : ℕ) : Prop :=
  2 ≤ K ∧ (∀ i, 1 ≤ e i) ∧ (∀ i, e (i + K) = e i) ∧
    3 ^ K < 2 ^ outSum e 0 K

/-- Primitive: no proper period. -/
def Primitive (e : ℤ → ℕ) (K : ℕ) : Prop :=
  ∀ d : ℕ, 0 < d → d < K → ∃ i : ℤ, e (i + d) ≠ e i

/-- The literal unit cycle: `K`-periodic rational values with rows
`2^{e_i} y_{i+1} = 3 y_i + 1`. -/
def UnitCycle (e : ℤ → ℕ) (K : ℕ) (y : ℤ → ℚ) : Prop :=
  (∀ i, y (i + K) = y i) ∧ ∀ i, 2 ^ e i * y (i + 1) = 3 * y i + 1

/-- Phase `k` is a homogeneous record phase: every incoming gain of
length `1 ≤ n ≤ K` is below one. -/
def RecordPhase (e : ℤ → ℕ) (K : ℕ) (k : ℤ) : Prop :=
  ∀ n : ℕ, 1 ≤ n → n ≤ K → 3 ^ n < 2 ^ inSum e k n

/-- The consequences of the statement for a word, unit cycle and record
phase 0 as in the card. -/
def consequences (K : ℕ) (e : ℤ → ℕ) (y : ℤ → ℚ) : Prop :=
  -- (A) the greedy representatives are coordinatewise least
  (∀ f h σ : ℕ → ℕ, (∀ i < K, 1 ≤ f i ∧ 1 ≤ h i) → IsRankOrder K y σ →
    ∀ q : ℕ → ℤ, Admissible K e y f h q → ∀ j < K, greedy e f h σ j ≤ q (σ j)) ∧
  -- (B) an assignment exists iff each greedy value is below its upper endpoint
  (∀ f h σ : ℕ → ℕ, (∀ i < K, 1 ≤ f i ∧ 1 ≤ h i) → IsRankOrder K y σ →
    ((∃ q : ℕ → ℤ, Admissible K e y f h q) ↔
      ∀ j < K, ((greedy e f h σ j : ℤ) : ℚ) < upper e K (σ j))) ∧
  -- (C) failure excludes an ordinary integer realization
  (∀ f h σ : ℕ → ℕ, (∀ i < K, 1 ≤ f i ∧ 1 ≤ h i) → IsRankOrder K y σ →
    (∃ j < K, upper e K (σ j) ≤ ((greedy e f h σ j : ℤ) : ℚ)) →
      (¬ ∃ q : ℕ → ℤ, Admissible K e y f h q) ∧
      ¬ ∀ i < K, ∃ n : ℤ, y i = n) ∧
  -- (D) divisible row defects with the strict transported size bounds
  (∀ f h : ℕ, 1 ≤ f → 1 ≤ h → ∀ p : ℕ → ℤ,
    (∀ i < K, lower e i ≤ (p i : ℚ) ∧ (p i : ℚ) < upper e K i ∧
      InClass e f h i (p i)) →
    ∀ i < K, (modulus e f h i : ℤ) ∣ rowDefect e K p i ∧
      (i + 1 < K → |(rowDefect e K p i : ℚ)| < 3 * u e i * (H e K - 1)) ∧
      (i + 1 = K → |(rowDefect e K p i : ℚ)| < 2 ^ e i * (H e K - 1))) ∧
  -- (E) the window intersection is the cylinder f = h = B - 1
  (∀ (i : ℤ) (B : ℕ), 2 ≤ B → ∀ p : ℤ,
    (∀ f h : ℕ, 1 ≤ f → 1 ≤ h → f + h ≤ B → InClass e f h i p) ↔
      InClass e (B - 1) (B - 1) i p)

/-- The full claim: every word has a record phase; and for a primitive
word with `K ≥ 2` distinct literal values `y_i > 1` and `rho < 1` at a
record phase, the consequences (A)-(E) hold. -/
def statement : Prop :=
  (∀ (K : ℕ) (e : ℤ → ℕ), IsWord e K → ∃ k : ℤ, RecordPhase e K k) ∧
    ∀ (K : ℕ) (e : ℤ → ℕ) (y : ℤ → ℚ), IsWord e K → Primitive e K →
      UnitCycle e K y → (∀ i < K, 1 < y i) →
      (∀ i < K, ∀ j < K, y i = y j → i = j) → RecordPhase e K 0 →
      consequences K e y

end Collatz.L2623
