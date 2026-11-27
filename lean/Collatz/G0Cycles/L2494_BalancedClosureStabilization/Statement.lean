/-
Collatz/G0Cycles/L2494_BalancedClosureStabilization/Statement.lean -- the
statement of claim L2494 (balanced closure stabilization).

Wiki claim: wiki/theory/g0_cycles/L2494_balanced_closure_stabilization.
Statement field: Let K>=2, E be positive integers with D=2^E-3^K>0. Put
T_i=ceil(Ei/K), epsilon_i=T_(i+1)-T_i, p_i=2^epsilon_i,
(Mx)_i=p_i*x_(i+1)-3*x_i cyclically. For nonzero integral f>=0,
legal subtraction of columns M_j, keeping f>=0, terminates in a unique
stable sigma(f) with 0<=sigma(f)_i<p_i. Its quotient is the greatest
stable member of M^(-1)f+Z^K below M^(-1)f. If the common reduced
denominator of M^(-1)f is q, the eventual orbit of f_t=sigma(2^t f)
has exact period ord_q(2), with period one for q=1.

Rendering notes:

* Vectors are indexed by `Fin K`; `T K E i` is `⌈E i / K⌉₊` for every
  natural `i`, `eps` and `p` are defined on all naturals, and the
  cyclic successor `i + 1` of the matrix is `finRotate K i`, so the
  closing edge `i = K - 1` reads `p_(K-1) * x_0` (with `T_K = E`).
  `Mint` is the integer matrix with `(M x)_i = p_i x_(i+1) - 3 x_i`
  and `Mq` is the same matrix over ℚ, so `M^(-1)` is `(Mq K E)⁻¹`;
  that `M` is invertible is the conjunct `(Mq K E).det ≠ 0`.
* "Nonzero integral f >= 0" is `IsForcing`: `f : Fin K → ℤ`, entrywise
  nonnegative, and `f ≠ 0`.
* "Legal subtraction of column M_j, keeping f >= 0" is `Step`:
  `g = f - M_j` with `g` entrywise nonnegative; `Reaches` is its
  reflexive-transitive closure. "Stable" is `Stable`: `0 <= f_i < p_i`.
* "Terminates in a unique stable sigma(f)" is stated in three parts:
  a nonnegative vector has no legal step exactly when it is stable;
  there is no infinite legal sequence from a forcing; and exactly one
  stable vector is reachable from a forcing. The function `sigma` is
  then any `σ` that sends every forcing to that stable vector
  (`IsStabilization`); the remaining parts are stated for every such
  `σ` (one exists by the uniqueness part).
* "Quotient" of `σ f` is `M^(-1) (σ f)`. "Stable member of
  `M^(-1) f + Z^K`" is a rational vector `x` with every `x_i - (M^(-1)
  f)_i` an integer and `M x` stable (`stableCoset`); "below" is the
  entrywise order. The quotient is the greatest such member that is
  entrywise at most `M^(-1) f` (`IsGreatest`).
* The common reduced denominator `q` of `M^(-1) f` is the least common
  multiple of the reduced denominators of its entries (`commonDenom`),
  the least positive `q` with `q M^(-1) f` integral. `ord_q(2)` is
  `orderOf (2 : ZMod q)`. "The eventual orbit of `f_t = σ(2^t f)` has
  exact period `ord_q(2)`" is: from some `t0` on, `f_(t+m) = f_t` holds
  exactly when `ord_q(2)` divides `m`, for every `t >= t0` and `m`; this
  gives period `ord_q(2)` and no smaller period at every such `t`. The
  clause "period one for `q = 1`" is stated separately.
-/
import Mathlib

namespace Collatz.L2494

/-- `T_i = ceil(E i / K)`. -/
def T (K E i : ℕ) : ℕ :=
  ⌈((E * i : ℕ) : ℚ) / K⌉₊

/-- `epsilon_i = T_(i+1) - T_i`. -/
def eps (K E i : ℕ) : ℕ :=
  T K E (i + 1) - T K E i

/-- `p_i = 2^epsilon_i`. -/
def p (K E i : ℕ) : ℕ :=
  2 ^ eps K E i

/-- The integer matrix `M` with `(M x)_i = p_i x_(i+1) - 3 x_i`, the
successor `i + 1` taken cyclically. -/
def Mint (K E : ℕ) : Matrix (Fin K) (Fin K) ℤ :=
  Matrix.of fun i j =>
    (if j = finRotate K i then (p K E i : ℤ) else 0) - (if j = i then 3 else 0)

/-- The matrix `M` over ℚ. -/
def Mq (K E : ℕ) : Matrix (Fin K) (Fin K) ℚ :=
  (Mint K E).map (Int.cast : ℤ → ℚ)

/-- A nonzero integral `f >= 0`. -/
def IsForcing {K : ℕ} (f : Fin K → ℤ) : Prop :=
  (∀ i, 0 ≤ f i) ∧ f ≠ 0

/-- One legal subtraction of a column `M_j`, keeping the vector `>= 0`. -/
def Step (K E : ℕ) (f g : Fin K → ℤ) : Prop :=
  (∀ i, 0 ≤ g i) ∧ ∃ j : Fin K, g = f - fun i => Mint K E i j

/-- Reachability by legal subtractions. -/
def Reaches (K E : ℕ) : (Fin K → ℤ) → (Fin K → ℤ) → Prop :=
  Relation.ReflTransGen (Step K E)

/-- Stable: `0 <= f_i < p_i`. -/
def Stable (K E : ℕ) (f : Fin K → ℤ) : Prop :=
  ∀ i, 0 ≤ f i ∧ f i < p K E i

/-- A function `σ` sending every forcing to a stable vector reachable
from it. -/
def IsStabilization (K E : ℕ) (σ : (Fin K → ℤ) → (Fin K → ℤ)) : Prop :=
  ∀ f, IsForcing f → Stable K E (σ f) ∧ Reaches K E f (σ f)

/-- The stable members of the coset `c + Z^K`: rational vectors `x`
with every `x_i - c_i` an integer and `M x` stable. -/
def stableCoset (K E : ℕ) (c : Fin K → ℚ) : Set (Fin K → ℚ) :=
  {x | (∀ i, ∃ k : ℤ, x i - c i = k) ∧
    ∀ i, 0 ≤ (Mq K E).mulVec x i ∧ (Mq K E).mulVec x i < p K E i}

/-- The common reduced denominator of a rational vector: the least
common multiple of the reduced denominators of its entries. -/
def commonDenom {K : ℕ} (y : Fin K → ℚ) : ℕ :=
  Finset.univ.lcm fun i => (y i).den

/-- The full claim. -/
def statement : Prop :=
  ∀ K E : ℕ, 2 ≤ K → 1 ≤ E → (0 : ℤ) < 2 ^ E - 3 ^ K →
    (Mq K E).det ≠ 0 ∧
    (∀ g : Fin K → ℤ, (∀ i, 0 ≤ g i) →
      ((¬ ∃ g', Step K E g g') ↔ Stable K E g)) ∧
    (∀ f : Fin K → ℤ, IsForcing f →
      (¬ ∃ s : ℕ → Fin K → ℤ, s 0 = f ∧ ∀ n, Step K E (s n) (s (n + 1))) ∧
      ∃! s, Stable K E s ∧ Reaches K E f s) ∧
    ∀ σ, IsStabilization K E σ → ∀ f : Fin K → ℤ, IsForcing f →
      IsGreatest {x ∈ stableCoset K E ((Mq K E)⁻¹.mulVec fun i => (f i : ℚ)) |
          ∀ i, x i ≤ (Mq K E)⁻¹.mulVec (fun i => (f i : ℚ)) i}
        ((Mq K E)⁻¹.mulVec fun i => (σ f i : ℚ)) ∧
      (∃ t0 : ℕ, ∀ t, t0 ≤ t → ∀ m : ℕ,
        orderOf (2 : ZMod (commonDenom ((Mq K E)⁻¹.mulVec fun i => (f i : ℚ)))) ∣ m ↔
          σ ((2 ^ (t + m)) • f) = σ ((2 ^ t) • f)) ∧
      (commonDenom ((Mq K E)⁻¹.mulVec fun i => (f i : ℚ)) = 1 →
        ∃ t0 : ℕ, ∀ t, t0 ≤ t → σ ((2 ^ (t + 1)) • f) = σ ((2 ^ t) • f))

end Collatz.L2494
