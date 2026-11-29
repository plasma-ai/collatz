/-
Collatz/G0Cycles/L2487_CyclicAddedNormConsumer/Statement.lean -- the
statement of claim L2487 (cyclic added-norm consumer).

Wiki claim: wiki/theory/g0_cycles/L2487_cyclic_added_norm_consumer.
Statement field: For e_0,...,e_(K-1)>=1 put E=sum e_i, A=2^E,
D=A-3^K and P_j(X)=sum_(i=0)^(K-1) 2^(S_i^(j))X^(K-1-i),
where S_i^(j) are the prefixes of the cyclic word starting at j.
Set F0=X^K-A and F1=X^(K+1)-3A. Then
2^e_j P_(j+1)=X P_j-F0 and F1=X F0+A(X-3).
All R_j=Res_X(F1,P_j) are nonzero. The number
C_cyc=gcd_j odd(R_j), with odd(n)=abs(n)/2^v_2(n), is a positive
integer coprime to six. For g=gcd(D,P_0(3)), g divides C_cyc.
Consequently an integral closed literal-unit source has |D| dividing C_cyc.

Rendering notes:

* The cyclic word is `e : ℕ → ℕ` with `K ≥ 1` and `1 ≤ e i` for `i < K`;
  only the values `e 0, ..., e (K-1)` enter, every index being reduced
  mod `K`. Phases `j` range over `j < K`, and `P_(j+1)` is the pencil at
  phase `j + 1`, whose indices wrap mod `K`.
* `S_i^(j)` is `prefixSum K e j i = ∑_{l<i} e ((j + l) % K)`, the sum
  of the first `i` letters of the cyclic word read from `j`. `E`, `A`,
  `D` are `totalE`, `2 ^ totalE`, `denom`; `P_j`, `F0`, `F1` are
  `pencil`, `F0`, `F1` over `ℤ[X]`.
* `Res_X(F1, P_j)` is Mathlib's `Polynomial.resultant` at the actual
  degrees (`F1` has degree `K + 1`, `P_j` is monic of degree `K - 1`).
* `odd(n)` is `oddPart n = |n| / 2 ^ v_2(|n|)` in `ℕ`, with
  `v_2` the `padicValNat 2`; `C_cyc` is the `Finset.gcd` of the odd
  parts over the phases `j < K` (`ℕ`-valued, so a positive integer is
  `0 < C_cyc`), "coprime to six" is `Nat.Coprime C_cyc 6`.
* `g = gcd(D, P_0(3))` is `Int.gcd D (eval 3 (pencil K e 0))`.
* "An integral closed literal-unit source" is read as its row system:
  integers `y_0, ..., y_(K-1)` (`y : ℕ → ℤ`, indices mod `K`) with
  `2 ^ e_j * y_(j+1) = 3 * y_j + 1` for all `j < K`, indices cyclic (the
  rows `m*y_j + c = 2^e_j*y_(j+1)` at `m = 3`, `c = 1`). The consequence
  is `|D|` dividing `C_cyc` for every such `y`; no positivity or
  primitivity of the source is assumed, which only strengthens the
  statement.
-/
import Mathlib.RingTheory.Polynomial.Resultant.Basic
import Mathlib.NumberTheory.Padics.PadicVal.Basic

open Polynomial

namespace Collatz.L2487

/-- `S_i^(j)`: the sum of the first `i` letters of the cyclic word `e`
(of length `K`) read from phase `j`. -/
def prefixSum (K : ℕ) (e : ℕ → ℕ) (j i : ℕ) : ℕ :=
  ∑ l ∈ Finset.range i, e ((j + l) % K)

/-- `E`: the letter sum of the cyclic word. -/
def totalE (K : ℕ) (e : ℕ → ℕ) : ℕ :=
  ∑ i ∈ Finset.range K, e i

/-- `D = 2 ^ E - 3 ^ K`. -/
def denom (K : ℕ) (e : ℕ → ℕ) : ℤ :=
  2 ^ totalE K e - 3 ^ K

/-- `P_j(X) = ∑_{i<K} 2 ^ (S_i^(j)) X ^ (K - 1 - i)`. -/
noncomputable def pencil (K : ℕ) (e : ℕ → ℕ) (j : ℕ) : ℤ[X] :=
  ∑ i ∈ Finset.range K, C ((2 : ℤ) ^ prefixSum K e j i) * X ^ (K - 1 - i)

/-- `F0 = X ^ K - A`. -/
noncomputable def F0 (K : ℕ) (e : ℕ → ℕ) : ℤ[X] :=
  X ^ K - C ((2 : ℤ) ^ totalE K e)

/-- `F1 = X ^ (K + 1) - 3 A`. -/
noncomputable def F1 (K : ℕ) (e : ℕ → ℕ) : ℤ[X] :=
  X ^ (K + 1) - C (3 * (2 : ℤ) ^ totalE K e)

/-- `R_j = Res_X(F1, P_j)`. -/
noncomputable def resPhase (K : ℕ) (e : ℕ → ℕ) (j : ℕ) : ℤ :=
  (F1 K e).resultant (pencil K e j)

/-- `odd(n) = |n| / 2 ^ v_2(n)`. -/
def oddPart (n : ℤ) : ℕ :=
  n.natAbs / 2 ^ padicValNat 2 n.natAbs

/-- `C_cyc = gcd_j odd(R_j)`. -/
noncomputable def cCyc (K : ℕ) (e : ℕ → ℕ) : ℕ :=
  (Finset.range K).gcd fun j => oddPart (resPhase K e j)

/-- The statement of claim L2487. -/
def statement : Prop :=
  ∀ (K : ℕ) (e : ℕ → ℕ), 1 ≤ K → (∀ i < K, 1 ≤ e i) →
    (∀ j < K, C ((2 : ℤ) ^ e j) * pencil K e (j + 1) = X * pencil K e j - F0 K e) ∧
    F1 K e = X * F0 K e + C ((2 : ℤ) ^ totalE K e) * (X - C 3) ∧
    (∀ j < K, resPhase K e j ≠ 0) ∧
    (0 < cCyc K e ∧ Nat.Coprime (cCyc K e) 6) ∧
    Int.gcd (denom K e) ((pencil K e 0).eval 3) ∣ cCyc K e ∧
    (∀ y : ℕ → ℤ, (∀ j < K, 2 ^ e j * y ((j + 1) % K) = 3 * y j + 1) →
      (denom K e).natAbs ∣ cCyc K e)

end Collatz.L2487
