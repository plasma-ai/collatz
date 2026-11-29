/-
Collatz/G0Cycles/L2339_FullOrdinaryKernelConductor/Statement.lean -- the
statement of claim L2339 (full ordinary kernel conductor).

Wiki claim: wiki/theory/g0_cycles/L2339_full_ordinary_kernel_conductor.
Statement field: In the notation and hypotheses of L2338, put g_D=gcd(D,2^H+1),
g_M=gcd(M,2^H-1), q_D=D/g_D, q_M=M/g_M, Q=q_D*q_M and g=g_D*g_M.
For the positive closed rational paired return, let K_i be its skip-two
kernel based at reversal cut i. Every original phase has common reduced
denominator Q/gcd(Q,K_i). The reduced denominators of the complete
planes S_i=l_i+2^H*sigma_i and W_i=l_i-2^H*sigma_i are respectively
q_D/gcd(q_D,K_i) and q_M/gcd(q_M,K_i). Consequently the entire paired
return is ordinary exactly when Q divides one K_i, and then it divides
all K_i. Equivalently v_i=(g/C)*u_i=K_i/Q is integral at one cut.
This is equivalent to both conditions of L2338, not just its unit
integrality condition. Primitive rank and global minimality are separate.

Rendering notes:

* "The notation and hypotheses of L2338" are those of
  `Collatz.L2338.statement`: every height `H ≥ 1`, odd `r`, pattern
  `P : Pattern H r` with `3 ^ t < 2 ^ a`; `C` is `conductor H`, `u` a
  positive solution of the cyclic equations (`IsSolution`), `K_i` is
  `P.kerK i r` (the skip-two kernel started at vertex `i`, so `K_0` is
  L2338's `K`), `D = 2^a - 3^t` is `capD P` and `M = 2^a + 3^t` is
  `capM P` (naturals; `D > 0` by the hypothesis). `g_D, g_M, q_D, q_M,
  Q, g` are `gD, gM, qD, qM, capQ, gG`, with `/` the exact natural
  quotient and `gcd` the natural gcd.
* "The positive closed rational paired return" is `IsRatReturn P l σ`:
  rational phases `l i`, `σ i > 0` at the start of block `i` such that the
  `l`-coordinate follows the block's normal exponents with terminal
  exponent `ell_i + H` and arrives at `σ (i+1)`, and the `σ`-coordinate
  follows the same normal exponents with terminal exponent `ell_i - H`
  and arrives at `l (i+1)`; the steps are the literal affine steps
  `x -> (3x+1)/2^e` (`ratIter`), with no integrality or parity
  constraint. The card presupposes that it exists and is unique (L2338's
  construction); the first conjunct of `statement` states this as `∃!`,
  and the remaining assertions hold of every such return.
* "Every original phase" is every phase of the two chains of every block,
  interior ones included: `ratIter` of the length-`k` prefix of the block
  word, `0 ≤ k ≤ ` the word length, started from `l j` (the word with
  terminal `ell_j + H`) or from `σ j` (terminal `ell_j - H`), for every
  block `j`. Each has reduced denominator `Q/gcd(Q,K_i)` for every cut
  `i` (the card's common denominator, which therefore does not depend on
  the cut), the denominator being `Rat.den`.
* The complete planes are `l i + 2^H * σ i` and `l i - 2^H * σ i`, their
  reduced denominators `Rat.den`, at every cut `i`.
* "The entire paired return is ordinary" is the existence of an integer
  return in L2338's sense, `∃ l σ : ZMod r → ℕ, IsReturn P l σ`
  (positive odd integer phases with the exact odd chains); "exactly when
  `Q` divides one `K_i`, and then all `K_i`" are the equivalence with
  `∃ i, Q ∣ K_i` and the implication `(∃ i, Q ∣ K_i) → ∀ i, Q ∣ K_i`.
* `v_i = (g/C) u_i` is the rational `gG / conductor H * u i` for a
  solution `u`; the assertion `v_i = K_i/Q` is stated for every cut, and
  "integral at one cut" is `∃ i z, v_i = z` with `z : ℤ`, equivalent to
  the ordinary return.
* "Equivalent to both conditions of L2338" is the equivalence of
  `Q ∣ K_0` with the right-hand side of L2338's iff (`D M ∣ C K` and the
  grid congruence modulo `C` at some index), transcribed with the same
  integer expressions as `Collatz.L2338.statement`.
* "Primitive rank and global minimality are separate" is a remark that
  nothing about them is asserted; it has no formal content.
-/
import Mathlib
import Collatz.G0Cycles.L2338_ReversalUnitConductorCriterion.Statement

namespace Collatz.L2339

open Collatz.L2338

/-- The literal rational chain through the letters of `w`: the exact
affine steps `x -> (3x+1)/2^e`, with no integrality or parity
constraint. -/
def ratIter (w : List ℕ) (x : ℚ) : ℚ :=
  w.foldl (fun y e => (3 * y + 1) / 2 ^ e) x

/-- A positive closed rational paired return: rational phases `l i`,
`σ i > 0` where the `l`-coordinate follows the block's normal exponents
and the terminal exponent `ℓ_i + H` to `σ (i+1)`, and the `σ`-coordinate
follows them with terminal exponent `ℓ_i - H` to `l (i+1)`. -/
def IsRatReturn {H r : ℕ} (P : Pattern H r) (l σ : ZMod r → ℚ) : Prop :=
  (∀ i, 0 < l i ∧ 0 < σ i) ∧
    ∀ i, ratIter (P.normals i ++ [P.terminal i + H]) (l i) = σ (i + 1) ∧
      ratIter (P.normals i ++ [P.terminal i - H]) (σ i) = l (i + 1)

/-- `D = 2^a - 3^t`. -/
def capD {H r : ℕ} [NeZero r] (P : Pattern H r) : ℕ :=
  2 ^ P.a - 3 ^ P.t

/-- `M = 2^a + 3^t`. -/
def capM {H r : ℕ} [NeZero r] (P : Pattern H r) : ℕ :=
  2 ^ P.a + 3 ^ P.t

/-- `g_D = gcd(D, 2^H + 1)`. -/
def gD {H r : ℕ} [NeZero r] (P : Pattern H r) : ℕ :=
  Nat.gcd (capD P) (2 ^ H + 1)

/-- `g_M = gcd(M, 2^H - 1)`. -/
def gM {H r : ℕ} [NeZero r] (P : Pattern H r) : ℕ :=
  Nat.gcd (capM P) (2 ^ H - 1)

/-- `q_D = D / g_D`. -/
def qD {H r : ℕ} [NeZero r] (P : Pattern H r) : ℕ :=
  capD P / gD P

/-- `q_M = M / g_M`. -/
def qM {H r : ℕ} [NeZero r] (P : Pattern H r) : ℕ :=
  capM P / gM P

/-- `Q = q_D q_M`. -/
def capQ {H r : ℕ} [NeZero r] (P : Pattern H r) : ℕ :=
  qD P * qM P

/-- `g = g_D g_M`. -/
def gG {H r : ℕ} [NeZero r] (P : Pattern H r) : ℕ :=
  gD P * gM P

/-- The full claim: in the setting of L2338, the positive closed rational
paired return exists and is unique; every original phase (interior ones
included, at every block) has reduced denominator `Q/gcd(Q,K_i)`; the
complete planes `S_i`, `W_i` have reduced denominators `q_D/gcd(q_D,K_i)`
and `q_M/gcd(q_M,K_i)`; the paired return is ordinary exactly when `Q`
divides one `K_i`, and then all of them; for a solution `u`,
`v_i = (g/C) u_i = K_i/Q`, integral at one cut exactly in the ordinary
case; and `Q ∣ K_0` is equivalent to both conditions of L2338. -/
def statement : Prop :=
  ∀ H : ℕ, 1 ≤ H → ∀ (r : ℕ) [NeZero r], Odd r → ∀ P : Pattern H r,
    3 ^ P.t < 2 ^ P.a →
    (∃! p : (ZMod r → ℚ) × (ZMod r → ℚ), IsRatReturn P p.1 p.2) ∧
    (∀ l σ : ZMod r → ℚ, IsRatReturn P l σ →
      (∀ i j : ZMod r,
        (∀ k ≤ (P.normals j ++ [P.terminal j + H]).length,
          (ratIter ((P.normals j ++ [P.terminal j + H]).take k) (l j)).den =
            capQ P / Nat.gcd (capQ P) (P.kerK i r)) ∧
        (∀ k ≤ (P.normals j ++ [P.terminal j - H]).length,
          (ratIter ((P.normals j ++ [P.terminal j - H]).take k) (σ j)).den =
            capQ P / Nat.gcd (capQ P) (P.kerK i r))) ∧
      ∀ i : ZMod r,
        (l i + 2 ^ H * σ i).den = qD P / Nat.gcd (qD P) (P.kerK i r) ∧
        (l i - 2 ^ H * σ i).den = qM P / Nat.gcd (qM P) (P.kerK i r)) ∧
    ((∃ l σ : ZMod r → ℕ, P.IsReturn l σ) ↔ ∃ i : ZMod r, capQ P ∣ P.kerK i r) ∧
    ((∃ i : ZMod r, capQ P ∣ P.kerK i r) → ∀ i : ZMod r, capQ P ∣ P.kerK i r) ∧
    ∀ u : ZMod r → ℚ, P.IsSolution u →
      (∀ i : ZMod r,
        (gG P : ℚ) / conductor H * u i = (P.kerK i r : ℚ) / capQ P) ∧
      ((∃ (i : ZMod r) (z : ℤ), (gG P : ℚ) / conductor H * u i = z) ↔
        ∃ l σ : ZMod r → ℕ, P.IsReturn l σ) ∧
      (capQ P ∣ P.kerK 0 r ↔
        (((2 : ℤ) ^ P.a - 3 ^ P.t) * (2 ^ P.a + 3 ^ P.t) ∣
            (conductor H : ℤ) * (P.kerK 0 r : ℤ) ∧
          ∃ i : ZMod r, ∃ z : ℤ, P.grid u i = (conductor H : ℚ) * z))

end Collatz.L2339
