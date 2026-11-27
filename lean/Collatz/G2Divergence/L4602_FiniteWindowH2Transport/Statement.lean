/-
Collatz/G2Divergence/L4602_FiniteWindowH2Transport/Statement.lean -- the
statement of claim L4602 (finite ordinary windows suffice for H2
transport).

Wiki claim: wiki/theory/g2_divergence/pole_excursions/L4602_finite_window_h2_transport.
Statement field: For T on positive integers put d_x(t)=v2(x_t+1) and
D_x(t)=max_{s>=0}(3*d_x(t+s)-2*s). Let F be a fixed finite set of
positive-slope rational affine maps. Choose integers K,R>=0 so that
3^(K+1)*a_min>a_max and, when nonzero pole gaps delta=b+1-a occur,
(3/2)^R*delta_min>delta_max; take R=0 if none occur. Put B=K+(K+1)*R.
Suppose one actual pair x,y has exact affine transitions in F at every
time t through t+N, x is pd at t with depth at most V, and an integer H
satisfies (y_t+1)^3*27^H<=32^H. If
N>=H+V+floor(2*(H+B)/3)+2*B+1, then D_y(t)<=3*V+8*B.
Cofinal such windows with fixed F,V on one original pair transfer H2
and, when x diverges, divergence to y. A globally finite positive affine
companion also satisfies D_y(t)<=D_x(t+B)+6*B and transfers H2.

Rendering notes:

* The orbits are `x_u = collatzT^[u] x₀` and `y_u = collatzT^[u] y₀` of
  the corpus shortcut map from positive natural starts; `d`, `D`, "pd"
  and "H2" are the L4506 vocabulary (`depth`, `envelope`, `IsPd`,
  `IsH2`), so `D_x(t)` is `envelope x₀ t` read in ℤ.
* An affine map `a x + b` is a pair `(a, b) : ℚ × ℚ`; `F` is a
  `Finset (ℚ × ℚ)`, "positive-slope" is `PosSlopes F`. The pole gap
  `δ = b + 1 - a` is `gap`.
* "Exact affine transitions in F at every time t through t+N" is
  `IsAffineWindow F x₀ y₀ c t N`: a coefficient path `c` with
  `c u ∈ F` and `y_u = a_u x_u + b_u` for `t ≤ u ≤ t+N`, in which each
  step from `u` to `u+1` (`u < t+N`) is the elementary step update
  `stepCoeff` of the card's argument: for input parity `e` and output
  parity `f`, `a' = 3^(f-e) a` and `b' = (3^f b + f - a' e)/2`. The
  parities are the actual parities of `x_u`, `y_u`.
* `a_min`, `a_max` are the least and greatest slope in `F`; the
  condition `3^(K+1) a_min > a_max` is `SlopeRange F K`:
  `a_q < 3^(K+1) a_p` for all `p, q ∈ F`. "Nonzero pole gaps" are
  those `p ∈ F` with `gap p ≠ 0`; `δ_min`, `δ_max` are the least and
  greatest absolute value of a nonzero gap, so the condition
  `(3/2)^R δ_min > δ_max` is, when a nonzero gap occurs,
  `|gap q| < (3/2)^R |gap p|` for all `p, q ∈ F` with nonzero gaps; and
  "take R = 0 if none occur" is `R = 0` when every gap in `F` is zero
  (`GapRange F R`). `K, R, H, V, N` are natural numbers (a negative
  `H` makes `(y_t+1)^3 27^H ≤ 32^H` false). `B` is `blockBound K R`.
* The height condition is `(y_t+1)^3 * 27^H ≤ 32^H` in ℕ and the window
  length condition is `H+V+⌊2(H+B)/3⌋+2B+1 ≤ N` with ℕ division as the
  floor; `x` is pd at `t` with depth at most `V` is `IsPd x₀ t` and
  `depth x₀ t ≤ V`.
* `windowBound` is the first bound `D_y(t) ≤ 3V+8B`. `cofinalTransfer`
  is the cofinal-windows part: windows (each with its own coefficient
  path `c`, window length `N` and height `H`, all with the same `F`,
  `K`, `R`, `V`) starting at arbitrarily late times `t` give `IsH2 y₀`,
  and divergence of `x` -- `x_t → ∞`, which for an integer orbit is
  equivalent to being unbounded -- gives divergence `y_t → ∞` of `y`.
  `globalTransfer` is the global part: a coefficient path in `F` that
  is an exact affine transition path on every window `[0, N]` gives
  `D_y(t) ≤ D_x(t+B) + 6B` for every `t` and `IsH2 x₀ → IsH2 y₀`.
-/
import Mathlib
import Collatz.Core
import Collatz.G2Divergence.L4506_DepthEnvelopeH2Transfer.Statement

namespace Collatz.L4602

open Filter Collatz.L4506

/-- The elementary step update of an affine coefficient pair `(a, b)` for
input parity `e` and output parity `f`: `a' = 3^(f-e) a`,
`b' = (3^f b + f - a' e) / 2`. -/
def stepCoeff (p : ℚ × ℚ) (e f : ℕ) : ℚ × ℚ :=
  (3 ^ f / 3 ^ e * p.1, (3 ^ f * p.2 + f - 3 ^ f / 3 ^ e * p.1 * e) / 2)

/-- The pole gap `δ = b + 1 - a` of an affine map `a x + b`. -/
def gap (p : ℚ × ℚ) : ℚ :=
  p.2 + 1 - p.1

/-- Every map of `F` has positive slope. -/
def PosSlopes (F : Finset (ℚ × ℚ)) : Prop :=
  ∀ p ∈ F, 0 < p.1

/-- `3^(K+1) a_min > a_max` for the slopes of `F`. -/
def SlopeRange (F : Finset (ℚ × ℚ)) (K : ℕ) : Prop :=
  ∀ p ∈ F, ∀ q ∈ F, q.1 < 3 ^ (K + 1) * p.1

/-- When nonzero pole gaps occur, `(3/2)^R δ_min > δ_max` for their
absolute values; `R = 0` if none occur. -/
def GapRange (F : Finset (ℚ × ℚ)) (R : ℕ) : Prop :=
  ((∃ p ∈ F, gap p ≠ 0) →
    ∀ p ∈ F, ∀ q ∈ F, gap p ≠ 0 → gap q ≠ 0 → |gap q| < (3 / 2) ^ R * |gap p|) ∧
  ((∀ p ∈ F, gap p = 0) → R = 0)

/-- `B = K + (K+1) R`. -/
def blockBound (K R : ℕ) : ℕ :=
  K + (K + 1) * R

/-- The pair of orbits from `x₀`, `y₀` has exact affine transitions in
`F` at every time `u` with `t ≤ u ≤ t + N`, along the coefficient path
`c`. -/
def IsAffineWindow (F : Finset (ℚ × ℚ)) (x₀ y₀ : ℕ) (c : ℕ → ℚ × ℚ) (t N : ℕ) : Prop :=
  (∀ u, t ≤ u → u ≤ t + N → c u ∈ F) ∧
  (∀ u, t ≤ u → u ≤ t + N →
    ((collatzT^[u] y₀ : ℕ) : ℚ) = (c u).1 * (collatzT^[u] x₀ : ℕ) + (c u).2) ∧
  (∀ u, t ≤ u → u < t + N →
    c (u + 1) = stepCoeff (c u) (collatzT^[u] x₀ % 2) (collatzT^[u] y₀ % 2))

/-- The window hypotheses of the bound at time `t`: exact affine
transitions through `t + N`, `x` pd at `t` with depth at most `V`, the
height condition `(y_t+1)^3 27^H ≤ 32^H`, and the length condition
`N ≥ H+V+⌊2(H+B)/3⌋+2B+1`. -/
def IsGoodWindow (F : Finset (ℚ × ℚ)) (K R V : ℕ) (x₀ y₀ : ℕ) (c : ℕ → ℚ × ℚ)
    (t N H : ℕ) : Prop :=
  IsAffineWindow F x₀ y₀ c t N ∧ IsPd x₀ t ∧ depth x₀ t ≤ V ∧
  (collatzT^[t] y₀ + 1) ^ 3 * 27 ^ H ≤ 32 ^ H ∧
  H + V + 2 * (H + blockBound K R) / 3 + 2 * blockBound K R + 1 ≤ N

/-- The bound: `D_y(t) ≤ 3 V + 8 B` for a window as above. -/
def windowBound : Prop :=
  ∀ (F : Finset (ℚ × ℚ)) (K R : ℕ), PosSlopes F → SlopeRange F K → GapRange F R →
    ∀ (V x₀ y₀ : ℕ), 0 < x₀ → 0 < y₀ → ∀ (c : ℕ → ℚ × ℚ) (t N H : ℕ),
      IsGoodWindow F K R V x₀ y₀ c t N H →
      envelope y₀ t ≤ 3 * (V : ℤ) + 8 * (blockBound K R : ℤ)

/-- Cofinal such windows with fixed `F`, `V` on one original pair transfer
H2 and, when `x` diverges, divergence to `y`. -/
def cofinalTransfer : Prop :=
  ∀ (F : Finset (ℚ × ℚ)) (K R : ℕ), PosSlopes F → SlopeRange F K → GapRange F R →
    ∀ (V x₀ y₀ : ℕ), 0 < x₀ → 0 < y₀ →
      (∀ M : ℕ, ∃ t : ℕ, M ≤ t ∧ ∃ (c : ℕ → ℚ × ℚ) (N H : ℕ),
        IsGoodWindow F K R V x₀ y₀ c t N H) →
      IsH2 y₀ ∧
      (Tendsto (fun t => collatzT^[t] x₀) atTop atTop →
        Tendsto (fun t => collatzT^[t] y₀) atTop atTop)

/-- A globally finite positive affine companion satisfies
`D_y(t) ≤ D_x(t+B) + 6 B` and transfers H2. -/
def globalTransfer : Prop :=
  ∀ (F : Finset (ℚ × ℚ)) (K R : ℕ), PosSlopes F → SlopeRange F K → GapRange F R →
    ∀ (x₀ y₀ : ℕ), 0 < x₀ → 0 < y₀ → ∀ (c : ℕ → ℚ × ℚ),
      (∀ N : ℕ, IsAffineWindow F x₀ y₀ c 0 N) →
      (∀ t : ℕ, envelope y₀ t ≤ envelope x₀ (t + blockBound K R) + 6 * (blockBound K R : ℤ)) ∧
      (IsH2 x₀ → IsH2 y₀)

/-- The full claim: the window bound, the cofinal transfer of H2 and
divergence, and the global bound and transfer. -/
def statement : Prop :=
  windowBound ∧ cofinalTransfer ∧ globalTransfer

end Collatz.L4602
