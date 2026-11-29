/-
Collatz/G0Cycles/L2123_DyadicStripTargetConsumer/Statement.lean -- the
statement of claim L2123 (dyadic strip target consumer).

Wiki claim: wiki/theory/g0_cycles/L2123_dyadic_strip_target_consumer.
Statement field: Let d be a positive odd integer, alpha a positive t-periodic word
of total a with D=2^a-3^t>0, and H a nonnegative integer t-periodic
sequence such that beta_i=alpha_i+H_(i+1)-H_i is positive.
Let S be the positive periodic solution of
2^alpha_i S_(i+1)=3S_i+d(1+2^H_i). For a periodic integer sequence
0<=q_i<=H_i with v_i=alpha_i+q_(i+1)-q_i>=1, put
A_j=sum_(i<j)alpha_i and c_j=3^(t-1-j)2^A_j.
The positive periodic literal forcing-d target with exponent word v
is ordinary integral if and only if D divides d*sum_j c_j*2^q_j.
Its normalized values R_i=2^q_i*y_i satisfy 0<R_i<S_i.
If S is integral, let I_i={R in Z: 0<R<S_i, v2(R)<=H_i}, and define
F_i(R)=(3R+d*2^v2(R))/2^alpha_i when this is in I_(i+1).
Fixed points of the partial t-step return G correspond exactly to
ordinary closed strip targets. A primitive ordinary forcing-d source
of length 2t inducing alpha,H,S gives a two-cycle of G.
At d=1, F_i is nondecreasing on its domain whenever alpha_i>=H_i;
consequently a primitive ordinary source cannot have this inequality
at every phase. No fixed-point existence is asserted.

Rendering notes:

* Sequences indexed by phase are `ℕ → _` with `Function.Periodic _ t`
  (so `i + t` returns to phase `i`); `t ≥ 1` is assumed (a word of
  length `t`). `d` is `ℕ` with `Odd d`; the words alpha, H, q, v are
  `ℕ → ℕ`, and the sequences S, y are `ℕ → ℚ`. `D = 2^a - 3^t > 0` is
  `3 ^ t < 2 ^ a`; `D` itself is `(2:ℤ)^a - 3^t`. "Positive word"
  is `1 ≤ α i`; beta positive is `0 < α i + H (i+1) - H i` in ℤ.
* "The positive periodic solution S" is read as: there is exactly one
  positive periodic solution (`∃!`), and the remaining parts quantify
  over it (`IsStripS` plus positivity).
* The periodic integer sequence `q` with `0 ≤ q_i ≤ H_i` and
  `v_i = α_i + q_(i+1) - q_i ≥ 1` is `IsStripHeights t α H q v`
  (`q`, `v : ℕ → ℕ`, the identity read in ℤ).
* "The positive periodic literal forcing-d target with exponent word
  v" is `y : ℕ → ℚ` with `IsTarget` (periodic, `2^v_i y_(i+1) =
  3 y_i + d`) and `0 < y i`; its existence and uniqueness are asserted
  (`∃!`). "Ordinary integral" is `IsOrdinaryTarget`: every `y_i` is a
  natural number whose `3 y_i + d` has 2-adic valuation exactly `v_i`
  (the literal exponent is the true valuation). `A_j`, `c_j` are
  written out in the divisibility `D ∣ d * ∑_{j<t} 3^(t-1-j) 2^(A_j)
  2^(q_j)`, in ℤ.
* The normalized strip bound is stated for every positive periodic
  target (integral or not), which includes the card's case.
* "If S is integral" is the hypothesis `∀ i, ∃ n : ℤ, S i = n`, which
  governs the whole remainder of the statement. `I_i` is `stripSet`
  (positive integers are `ℕ`, `v2` is `padicValNat 2`); the partial
  function `F_i` is the relation `StripEdge` (`R' = F_i(R)` iff `R ∈
  I_i`, `R' ∈ I_(i+1)` and `3R + d 2^v2(R) = 2^α_i R'`); the t-step
  return `G` is the relation `StripReturn` (an edge path `P 0, ..., P t`
  of `t` edges), so `G R = R` is a fixed point.
* "Fixed points of G correspond exactly to ordinary closed strip
  targets" is two assertions: `R` is a fixed point iff there are
  `q, v, y` (heights, ordinary positive periodic target) with `R =
  2^(q 0) y_0`; and distinct heights `q` give distinct `R` (so `q` is
  determined by `R`, the correspondence hides no choice of lift).
* A "primitive ordinary forcing-d source of length 2t inducing
  alpha, H, S" is `PrimitiveSource`: a positive odd natural sequence
  `x` of exact period `2t` ("primitive": no period `p` with `0 < p <
  2t`) with `3 x_i + d = 2^e_i x_(i+1)` where `e_i = exps d x i` is the
  2-adic valuation of `3 x_i + d`, total `∑_{i<2t} e_i = 2a`, signed
  height `h_i = ∑_{j<t} e_(i+j) - a` (`signedHeight`), and `alpha_i =
  e_i + min(h_(i+1),0) - min(h_i,0)`, `H_i = |h_i|`, `S_i =
  2^(-min(h_i,0)) (x_i + 2^(h_i) x_(i+t))` (the ordinary S coordinate
  of the source, as in the card's proof).
* "A two-cycle of G" is two distinct `R ≠ R'` with `G R = R'` and
  `G R' = R`.
* At `d = 1`: `F_i` nondecreasing on its domain is `StripEdge i R R'`,
  `StripEdge i T T'`, `R < T` imply `R' ≤ T'`, for each `i` with
  `H i ≤ α i`; the consequence is `¬ ∀ i < t, H i ≤ α i` for every
  primitive source. "No fixed-point existence is asserted" adds no
  clause.
-/
import Mathlib

namespace Collatz.L2123

open Finset

/-- `S` is a periodic solution of `2^α_i S_(i+1) = 3 S_i + d (1 + 2^H_i)`. -/
def IsStripS (d t : ℕ) (α H : ℕ → ℕ) (S : ℕ → ℚ) : Prop :=
  Function.Periodic S t ∧
    ∀ i, (2 : ℚ) ^ α i * S (i + 1) = 3 * S i + d * (1 + 2 ^ H i)

/-- `q` is a periodic height sequence with `q_i ≤ H_i` and exponent word
`v_i = α_i + q_(i+1) - q_i ≥ 1`. -/
def IsStripHeights (t : ℕ) (α H q v : ℕ → ℕ) : Prop :=
  Function.Periodic q t ∧ (∀ i, q i ≤ H i) ∧
    ∀ i, 1 ≤ v i ∧ (v i : ℤ) = α i + q (i + 1) - q i

/-- `y` is a periodic literal forcing-`d` target with exponent word `v`. -/
def IsTarget (d t : ℕ) (v : ℕ → ℕ) (y : ℕ → ℚ) : Prop :=
  Function.Periodic y t ∧ ∀ i, (2 : ℚ) ^ v i * y (i + 1) = 3 * y i + d

/-- The target `y` is ordinary integral: natural values whose exact 2-adic
step exponents are the literal exponents `v`. -/
def IsOrdinaryTarget (d : ℕ) (v : ℕ → ℕ) (y : ℕ → ℚ) : Prop :=
  ∀ i, ∃ n : ℕ, y i = n ∧ padicValNat 2 (3 * n + d) = v i

/-- The strip `I_i = {R : 0 < R < S_i, v2(R) ≤ H_i}`. -/
def stripSet (S : ℕ → ℚ) (H : ℕ → ℕ) (i : ℕ) : Set ℕ :=
  {R | 0 < R ∧ (R : ℚ) < S i ∧ padicValNat 2 R ≤ H i}

/-- `R' = F_i(R)`: `R ∈ I_i`, `R' ∈ I_(i+1)` and
`R' = (3R + d 2^v2(R)) / 2^α_i`. -/
def StripEdge (d : ℕ) (α : ℕ → ℕ) (S : ℕ → ℚ) (H : ℕ → ℕ) (i R R' : ℕ) : Prop :=
  R ∈ stripSet S H i ∧ R' ∈ stripSet S H (i + 1) ∧
    3 * R + d * 2 ^ padicValNat 2 R = 2 ^ α i * R'

/-- `R' = G R`: a path of `t` strip edges from phase `0`. -/
def StripReturn (d t : ℕ) (α : ℕ → ℕ) (S : ℕ → ℚ) (H : ℕ → ℕ) (R R' : ℕ) : Prop :=
  ∃ P : ℕ → ℕ, P 0 = R ∧ P t = R' ∧ ∀ i < t, StripEdge d α S H i (P i) (P (i + 1))

/-- The 2-adic exponent `e_i` of the source step at `x_i`. -/
def exps (d : ℕ) (x : ℕ → ℕ) (i : ℕ) : ℕ :=
  padicValNat 2 (3 * x i + d)

/-- The signed height `h_i = ∑_{j<t} e_(i+j) - a`. -/
def signedHeight (d t a : ℕ) (x : ℕ → ℕ) (i : ℕ) : ℤ :=
  ((∑ j ∈ range t, exps d x (i + j) : ℕ) : ℤ) - a

/-- A primitive ordinary forcing-`d` source of length `2t` and total `2a`
inducing `α, H, S`. -/
structure PrimitiveSource (d t a : ℕ) (α H : ℕ → ℕ) (S : ℕ → ℚ) (x : ℕ → ℕ) : Prop where
  pos : ∀ i, 0 < x i
  odd : ∀ i, Odd (x i)
  orbit : ∀ i, 3 * x i + d = 2 ^ exps d x i * x (i + 1)
  periodic : Function.Periodic x (2 * t)
  total : ∑ i ∈ range (2 * t), exps d x i = 2 * a
  primitive : ∀ p, 0 < p → p < 2 * t → ∃ i, x (i + p) ≠ x i
  alpha_eq : ∀ i, (α i : ℤ) = exps d x i + min (signedHeight d t a x (i + 1)) 0
    - min (signedHeight d t a x i) 0
  height_eq : ∀ i, H i = (signedHeight d t a x i).natAbs
  S_eq : ∀ i, S i = (2 : ℚ) ^ (-min (signedHeight d t a x i) 0) *
    (x i + (2 : ℚ) ^ (signedHeight d t a x i) * x (i + t))

/-- The statement of claim L2123. -/
def statement : Prop :=
  ∀ (d t a : ℕ) (α H : ℕ → ℕ), Odd d → 0 < t → 3 ^ t < 2 ^ a →
    (∀ i, 1 ≤ α i) → Function.Periodic α t → ∑ i ∈ range t, α i = a →
    Function.Periodic H t → (∀ i, 0 < (α i : ℤ) + H (i + 1) - H i) →
    (∃! S : ℕ → ℚ, IsStripS d t α H S ∧ ∀ i, 0 < S i) ∧
    ∀ S : ℕ → ℚ, IsStripS d t α H S → (∀ i, 0 < S i) →
      (∀ q v : ℕ → ℕ, IsStripHeights t α H q v →
        (∃! y : ℕ → ℚ, IsTarget d t v y ∧ ∀ i, 0 < y i) ∧
        ∀ y : ℕ → ℚ, IsTarget d t v y → (∀ i, 0 < y i) →
          (IsOrdinaryTarget d v y ↔ ((2 : ℤ) ^ a - 3 ^ t) ∣
            (d : ℤ) * ∑ j ∈ range t, 3 ^ (t - 1 - j) * 2 ^ (∑ i ∈ range j, α i) * 2 ^ q j) ∧
          ∀ i, 0 < (2 : ℚ) ^ q i * y i ∧ (2 : ℚ) ^ q i * y i < S i) ∧
      ((∀ i, ∃ n : ℤ, S i = n) →
        ((∀ R : ℕ, StripReturn d t α S H R R ↔
            ∃ q v : ℕ → ℕ, ∃ y : ℕ → ℚ, IsStripHeights t α H q v ∧ IsTarget d t v y ∧
              (∀ i, 0 < y i) ∧ IsOrdinaryTarget d v y ∧ (R : ℚ) = 2 ^ q 0 * y 0) ∧
          (∀ q v q' v' : ℕ → ℕ, ∀ y y' : ℕ → ℚ,
            IsStripHeights t α H q v → IsTarget d t v y → (∀ i, 0 < y i) →
            IsOrdinaryTarget d v y →
            IsStripHeights t α H q' v' → IsTarget d t v' y' → (∀ i, 0 < y' i) →
            IsOrdinaryTarget d v' y' →
            (2 : ℚ) ^ q 0 * y 0 = 2 ^ q' 0 * y' 0 → q = q')) ∧
        (∀ x : ℕ → ℕ, PrimitiveSource d t a α H S x →
          ∃ R R' : ℕ, R ≠ R' ∧ StripReturn d t α S H R R' ∧ StripReturn d t α S H R' R) ∧
        (d = 1 →
          (∀ i, H i ≤ α i → ∀ R R' T T' : ℕ, StripEdge d α S H i R R' →
            StripEdge d α S H i T T' → R < T → R' ≤ T') ∧
          ∀ x : ℕ → ℕ, PrimitiveSource d t a α H S x → ¬ ∀ i, i < t → H i ≤ α i))

end Collatz.L2123
