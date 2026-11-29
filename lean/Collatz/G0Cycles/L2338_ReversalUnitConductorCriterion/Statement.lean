/-
Collatz/G0Cycles/L2338_ReversalUnitConductorCriterion/Statement.lean --
the statement of claim L2338 (reversal unit conductor criterion).

Wiki claim: wiki/theory/g0_cycles/L2338_reversal_unit_conductor_criterion.
Statement field: Fix an integer H>=1 and a positive odd number r of cyclic blocks,
each consisting of a possibly empty list of positive integer normal
exponents followed by an integer ell_i>H. Let m_i be its length,
A_i its exponent total, T_i=A_i-H, R_i its ordinary affine numerator,
a=sum A_i, t=sum m_i, and assume 2^a>3^t. Put B=2^H,
rho=v3(B^2-1)=1+v3(H), C=(B^2-1)/3^rho. The cyclic equations
B^2*2^(T_i+T_(i+1))*u_(i+1)=3^(m_i+m_(i-1))*u_(i-1)+C*R_i
have a unique positive rational solution. All its u_i have valuations
zero at 2 and 3 and a common denominator. With the positive kernel K
defined by the skip-two composition in the proof, u_0=C*K/(D*M),
D=2^a-3^t, M=2^a+3^t, so that denominator is D*M/gcd(D*M,C*K).
The pattern admits a closed positive odd integer paired return with
equal normal exponents and terminal exponents ell_i+H,ell_i-H,
followed by a swap, if and only if D*M divides C*K and
2^T_i*u_i+3^m_(i-1)*u_(i-1)=0 modulo C at one index i.
This congruence then holds at every index. The reconstructed phases
are sigma_i=(2^T_i*u_i+3^m_(i-1)*u_(i-1))/C and
l_i=sigma_i+3^rho*2^T_i*u_i. No primitive-rank or minimality
conclusion is included.

Rendering notes:

* A block is `Pattern.normals i` (the list of normal exponents, letters
  at least 1, possibly empty) followed by `Pattern.terminal i` (the
  integer ell_i, above H). The block, as the word
  `normals i ++ [terminal i]`, has length `m_i = |normals i| + 1`
  (`Pattern.m`: the terminal letter counts, which is the reading the
  card's numerator convention and its `3^(m_i)` coefficients use),
  exponent total `A_i = sum(normals i) + ell_i` (`Pattern.A`), and
  `T_i = A_i - H` (`Pattern.T`, a natural number because ell_i > H).
  Indices are `ZMod r` with `r` positive and odd, so `i + 1` and `i - 1`
  are the cyclic neighbours; `r` positive is the `NeZero r` argument.
* `R_i` is `Pattern.R i`, the ordinary numerator
  `sum_{j<m_i} 3^(m_i-1-j) 2^(alpha_1+...+alpha_j)` (`ordNum`) of the
  block word; the last exponent does not enter it. `a`, `t` are
  `Pattern.a`, `Pattern.t`; the hypothesis `2^a > 3^t` is `3 ^ t < 2 ^ a`.
* `rho` is `padicValNat 3 ((2^H)^2 - 1)`; the assertion `= 1 + v3(H)` is
  the first conjunct of `statement`. `C` is `conductor H`, the exact
  natural quotient `((2^H)^2 - 1) / 3^rho`.
* The cyclic equations are `IsSolution`: positivity of every `u_i` and,
  at every `i`, `stepD i * u_(i+1) = stepN i * u_(i-1) + C * R_i`, with
  `stepD i = B^2 * 2^(T_i + T_(i+1))` and `stepN i = 3^(m_i + m_(i-1))`,
  over ℚ. "A unique positive rational solution" is `∃!` over
  `IsSolution`; the remaining assertions hold of every solution.
* "valuations zero at 2 and 3" is `padicValRat 2 (u i) = 0` and the same
  at 3; "a common denominator" is `(u i).den = (u 0).den` for all `i`.
* The skip-two composition is `kerD`/`kerK` started at vertex `s`: at
  step `j` it uses the equation with index `s + 2j + 1` (current vertex
  `s + 2j`, next vertex `s + 2j + 2`), `D_(j+1) = stepD * D_j`,
  `K_(j+1) = stepN * K_j + D_j * R`, `D_0 = 1`, `K_0 = 0`. The kernel
  `K` of the statement is `kerK P 0 r` (start at vertex 0, `r` steps).
  `D = 2^a - 3^t` and `M = 2^a + 3^t` are integers.
* The denominator of `u_0` is the natural number `(u 0).den`; the
  asserted value `D*M/gcd(D*M, C*K)` is `(D*M).natAbs / Int.gcd (D*M) (C*K)`.
* A "closed positive odd integer paired return" is `IsReturn P l σ`:
  natural phases `l i`, `σ i` at the start of block `i` such that the
  `l`-coordinate follows the block's normal exponents with terminal
  exponent `ell_i + H` and arrives at `σ (i+1)`, and the
  `σ`-coordinate follows the same normal exponents with terminal
  exponent `ell_i - H` and arrives at `l (i+1)` (the swap), for every `i`
  (indices cyclic). `OddChain w x y` chains the exact steps
  `x -> (3x+1)/2^e` (division exact, `2^e * x₁ = 3x+1`) through the
  letters of `w`, with every phase visited, endpoints included, odd; a
  phase is positive because it is an odd natural number, so every
  exponent is the exact 2-adic valuation.
* "`2^T_i u_i + 3^(m_(i-1)) u_(i-1) = 0 modulo C`" is that rational
  number (`grid P u i`) being `C * z` for an integer `z`; it is asserted
  jointly with `D*M ∣ C*K`, which makes every `u_i` an integer (this is
  what the card's congruence refers to). "This congruence then holds at
  every index" is the propagation conjunct, assuming `D*M ∣ C*K`.
* "The reconstructed phases are ..." is the last conjunct: every closed
  paired return has `σ i = grid P u i / C` and
  `l i = σ i + 3^rho * 2^T_i * u i` (as rational numbers) at every
  index; with the iff this also gives existence of the return with these
  phases.
-/
import Mathlib

namespace Collatz.L2338

/-- The ordinary affine numerator of a word of exponents
`β = (α_1, …, α_m)`: `∑_{j=0}^{m-1} 3^(m-1-j) 2^(α_1+⋯+α_j)`; the last
exponent does not enter. -/
def ordNum (β : List ℕ) : ℕ :=
  ∑ j ∈ Finset.range β.length, 3 ^ (β.length - 1 - j) * 2 ^ (β.take j).sum

/-- `OddChain w x y`: the exact steps `x -> (3x+1)/2^e` through the letters
of `w` from `x` to `y`, every phase visited (endpoints included) an odd
number. -/
def OddChain : List ℕ → ℕ → ℕ → Prop
  | [], x, y => x = y ∧ Odd x
  | e :: t, x, y => Odd x ∧ ∃ x₁ : ℕ, 2 ^ e * x₁ = 3 * x + 1 ∧ OddChain t x₁ y

/-- `ρ = v3(B^2 - 1)` for `B = 2^H` (the card's `= 1 + v3(H)` is the first
conjunct of `statement`). -/
def rho (H : ℕ) : ℕ :=
  padicValNat 3 ((2 ^ H) ^ 2 - 1)

/-- `C = (B^2 - 1) / 3^ρ`, an exact natural quotient. -/
def conductor (H : ℕ) : ℕ :=
  ((2 ^ H) ^ 2 - 1) / 3 ^ rho H

/-- A cyclic pattern of `r` blocks over the height `H`: block `i` is the
list `normals i` of normal exponents (each at least 1, possibly empty)
followed by the integer `terminal i` above `H`. -/
structure Pattern (H r : ℕ) where
  normals : ZMod r → List ℕ
  terminal : ZMod r → ℕ
  normals_pos : ∀ i, ∀ e ∈ normals i, 1 ≤ e
  terminal_gt : ∀ i, H < terminal i

namespace Pattern

variable {H r : ℕ}

/-- `m_i`: the length of block `i`, the terminal letter included. -/
def m (P : Pattern H r) (i : ZMod r) : ℕ :=
  (P.normals i).length + 1

/-- `A_i`: the exponent total of block `i`. -/
def A (P : Pattern H r) (i : ZMod r) : ℕ :=
  (P.normals i).sum + P.terminal i

/-- `T_i = A_i - H`. -/
def T (P : Pattern H r) (i : ZMod r) : ℕ :=
  P.A i - H

/-- `R_i`: the ordinary affine numerator of block `i`. -/
def R (P : Pattern H r) (i : ZMod r) : ℕ :=
  ordNum (P.normals i ++ [P.terminal i])

/-- `a = ∑ A_i`. -/
def a [NeZero r] (P : Pattern H r) : ℕ :=
  ∑ i, P.A i

/-- `t = ∑ m_i`. -/
def t [NeZero r] (P : Pattern H r) : ℕ :=
  ∑ i, P.m i

/-- The coefficient `B^2 * 2^(T_i + T_(i+1))` of `u_(i+1)`, `B = 2^H`. -/
def stepD (P : Pattern H r) (i : ZMod r) : ℕ :=
  (2 ^ H) ^ 2 * 2 ^ (P.T i + P.T (i + 1))

/-- The coefficient `3^(m_i + m_(i-1))` of `u_(i-1)`. -/
def stepN (P : Pattern H r) (i : ZMod r) : ℕ :=
  3 ^ (P.m i + P.m (i - 1))

/-- The skip-two composition, denominator accumulator started at vertex
`s`: `D_0 = 1`, `D_(j+1) = stepD (s + 2j + 1) * D_j`. -/
def kerD (P : Pattern H r) (s : ZMod r) : ℕ → ℕ
  | 0 => 1
  | j + 1 => stepD P (s + 2 * (j : ZMod r) + 1) * kerD P s j

/-- The skip-two composition, kernel accumulator started at vertex `s`:
`K_0 = 0`, `K_(j+1) = stepN (s + 2j + 1) * K_j + D_j * R_(s + 2j + 1)`. -/
def kerK (P : Pattern H r) (s : ZMod r) : ℕ → ℕ
  | 0 => 0
  | j + 1 =>
    stepN P (s + 2 * (j : ZMod r) + 1) * kerK P s j +
      kerD P s j * P.R (s + 2 * (j : ZMod r) + 1)

/-- The grid expression `2^T_i u_i + 3^(m_(i-1)) u_(i-1)`. -/
def grid (P : Pattern H r) (u : ZMod r → ℚ) (i : ZMod r) : ℚ :=
  2 ^ P.T i * u i + 3 ^ P.m (i - 1) * u (i - 1)

/-- The cyclic equations with `u` positive:
`B^2 2^(T_i+T_(i+1)) u_(i+1) = 3^(m_i+m_(i-1)) u_(i-1) + C R_i`. -/
def IsSolution (P : Pattern H r) (u : ZMod r → ℚ) : Prop :=
  (∀ i, 0 < u i) ∧
    ∀ i, (stepD P i : ℚ) * u (i + 1) = stepN P i * u (i - 1) + (conductor H : ℚ) * P.R i

/-- A closed positive odd integer paired return with equal normal
exponents and terminal exponents `ℓ_i + H` (the `l`-coordinate) and
`ℓ_i - H` (the `σ`-coordinate), followed by a swap. -/
def IsReturn (P : Pattern H r) (l σ : ZMod r → ℕ) : Prop :=
  ∀ i, OddChain (P.normals i ++ [P.terminal i + H]) (l i) (σ (i + 1)) ∧
    OddChain (P.normals i ++ [P.terminal i - H]) (σ i) (l (i + 1))

end Pattern

/-- The full claim: for every height `H ≥ 1`, odd cyclic block count `r`
and pattern with `2^a > 3^t`: `ρ = 1 + v3(H)`; the cyclic equations have a
unique positive rational solution `u`; every such `u` has `2`- and
`3`-adic valuations zero and a common denominator, `u_0 = C K / (D M)`
with denominator `D M / gcd(D M, C K)`; a closed paired return exists iff
`D M ∣ C K` and the grid congruence holds modulo `C` at one index; that
congruence then holds at every index; and the phases of every return are
the reconstructed ones. -/
def statement : Prop :=
  ∀ H : ℕ, 1 ≤ H → ∀ (r : ℕ) [NeZero r], Odd r → ∀ P : Pattern H r,
    3 ^ P.t < 2 ^ P.a →
    rho H = 1 + padicValNat 3 H ∧
    (∃! u : ZMod r → ℚ, P.IsSolution u) ∧
    ∀ u : ZMod r → ℚ, P.IsSolution u →
      (∀ i, padicValRat 2 (u i) = 0 ∧ padicValRat 3 (u i) = 0) ∧
      (∀ i, (u i).den = (u 0).den) ∧
      u 0 = ((conductor H : ℤ) * (P.kerK 0 r : ℤ) : ℚ) /
        (((2 : ℤ) ^ P.a - 3 ^ P.t) * (2 ^ P.a + 3 ^ P.t) : ℤ) ∧
      (u 0).den =
        (((2 : ℤ) ^ P.a - 3 ^ P.t) * (2 ^ P.a + 3 ^ P.t)).natAbs /
          Int.gcd (((2 : ℤ) ^ P.a - 3 ^ P.t) * (2 ^ P.a + 3 ^ P.t))
            ((conductor H : ℤ) * (P.kerK 0 r : ℤ)) ∧
      ((∃ l σ : ZMod r → ℕ, P.IsReturn l σ) ↔
        (((2 : ℤ) ^ P.a - 3 ^ P.t) * (2 ^ P.a + 3 ^ P.t) ∣
            (conductor H : ℤ) * (P.kerK 0 r : ℤ) ∧
          ∃ i : ZMod r, ∃ z : ℤ, P.grid u i = (conductor H : ℚ) * z)) ∧
      ((((2 : ℤ) ^ P.a - 3 ^ P.t) * (2 ^ P.a + 3 ^ P.t) ∣
            (conductor H : ℤ) * (P.kerK 0 r : ℤ) ∧
          ∃ i : ZMod r, ∃ z : ℤ, P.grid u i = (conductor H : ℚ) * z) →
        ∀ i : ZMod r, ∃ z : ℤ, P.grid u i = (conductor H : ℚ) * z) ∧
      ∀ l σ : ZMod r → ℕ, P.IsReturn l σ → ∀ i : ZMod r,
        (σ i : ℚ) = P.grid u i / conductor H ∧
          (l i : ℚ) = σ i + 3 ^ rho H * 2 ^ P.T i * u i

end Collatz.L2338
