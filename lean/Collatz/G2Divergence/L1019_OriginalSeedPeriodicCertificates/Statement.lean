/-
Collatz/G2Divergence/L1019_OriginalSeedPeriodicCertificates/Statement.lean
-- the statement of claim L1019 (periodic-continuation certificates at
the original seed).

Wiki claim: wiki/theory/g2_divergence/L1019_original_seed_periodic_certificates.
Statement field: For the shortcut 3x+1 map let v,u be binary words of lengths a>=0
and p>=1, with odd counts O,o and ordinary affine deposits C_v,C_u.
Put Delta=2^p-3^o, A_0=3^O Delta and B_0=Delta C_v-2^a C_u.
The two-adic seed of vu^infinity is r=-B_0/A_0. The integer
g=gcd(A_0,B_0)>0 is odd. With A=A_0/g and B=B_0/g, any tape with
two-adic seed nu beginning vu^k, for an integer k>=1, has
2^(a+kp) dividing A nu+B in the two-adic integers.
If its first parity mismatch with vu^infinity is at time t, then
v_2(A nu+B)=t. On a positive divergent integer realization n this
form is nonzero. If 3^o>2^p, its root is negative, so it is nonzero
at every positive integer without a divergence assumption.
The raw height obeys |A_0|+|B_0|<=2*3^(a+p).

Rendering notes:

* Binary words are `List Bool` (`true` is the odd letter 1), `a` and `p`
  are `v.length` and `u.length` with the hypothesis `1 ≤ u.length`, and
  `O`, `o` are `oddCount v`, `oddCount u` (the number of `true` letters).
* The ordinary affine deposit `C_w` of a word is `deposit w`: the integer
  of the affine branch composition `2^l x' = 3^O x + C_w` of the shortcut
  branches `x -> x/2` and `x -> (3x+1)/2`, in the front recursion
  `C_(b :: w) = 3^(O w) b + 2 C_w` (first letter `b`, then `w`). Then
  `Delta`, `A0`, `B0` and `g = gcd(A_0, B_0)` (as an integer) are `delta`,
  `A0`, `B0`, `gcdAB`, and `A`, `B` are the exact integer quotients `A_0 / g`,
  `B_0 / g`.
* A tape is an infinite parity sequence `ℕ → Bool`. Its two-adic seed
  `nu` in `ℤ_2 = PadicInt 2` is the point whose shortcut-map orbit has that
  parity tape, stated as `IsSeed s nu`: there are orbit points
  `x_n ∈ ℤ_2` with `x_0 = nu`, `x_n ≡ s_n (mod 2)` and
  `2 x_(n+1) = 3^(s_n) x_n + s_n` (that is `x_(n+1) = x_n/2` or
  `(3 x_n + 1)/2`; division by 2 is unique in `ℤ_2`).
* `vu^infinity` is `periodicTape v u`: the letters of `v`, then `u`
  repeated. "The two-adic seed of `vu^infinity` is `r = -B_0/A_0`" is
  rendered as: a seed exists, and a point of `ℤ_2` is a seed of
  `vu^infinity` exactly when `A_0 r + B_0 = 0` (`A_0` is odd, hence a unit
  of `ℤ_2`, so that point is `-B_0/A_0`, and it is unique).
* "`g > 0` and odd" is `0 < gcdAB v u ∧ Odd (gcdAB v u)`.
* "Any tape with seed `nu` beginning `vu^k`" is a tape `s` with
  `s n = periodicTape v u n` for `n < a + k p`; the divisibility is in
  `ℤ_2`, with `A`, `B` and `nu` read in `ℤ_2`.
* "`v_2(A nu + B) = t`" is `2^t ∣ A nu + B ∧ ¬ 2^(t+1) ∣ A nu + B` in
  `ℤ_2` (which also records `A nu + B ≠ 0`); "first parity mismatch at time
  `t`" is `s n = periodicTape v u n` for `n < t` and
  `s t ≠ periodicTape v u t`.
* "A positive divergent integer realization `n`" is rendered for every
  `n : ℕ` with `0 < n` whose shortcut orbit tends to infinity
  (`Diverges n`, the corpus's `TOrbitDiverges`, declared here so the module
  imports no other claim); `n` is not required to be a realization of the
  prefix `v`, so the statement covers every realization. "This form" is
  the primitive form `A n + B`, which is nonzero exactly when `A_0 n + B_0`
  is, `g` being positive.
* "Its root is negative" is `-B/A < 0` in `ℚ` (hence also the root
  `-B_0/A_0`), and "nonzero at every positive integer" is
  `A n + B ≠ 0` for every integer `n > 0`.
* The raw height bound is `|A_0| + |B_0| ≤ 2 * 3^(a+p)` in `ℤ`.
-/
import Mathlib
import Collatz.Core

namespace Collatz.L1019

/-- The number of odd letters (`true`) of a word. -/
def oddCount (w : List Bool) : ℕ :=
  w.count true

/-- The ordinary affine deposit `C_w`, with `2^l x' = 3^O x + C_w` for the
shortcut branches read along `w`, by the front recursion
`C_(b :: w) = 3^(O w) b + 2 C_w`. -/
def deposit : List Bool → ℤ
  | [] => 0
  | b :: w => 3 ^ oddCount w * (b.toNat : ℤ) + 2 * deposit w

/-- `Delta = 2^p - 3^o` for the period `u`. -/
def delta (u : List Bool) : ℤ :=
  2 ^ u.length - 3 ^ oddCount u

/-- `A_0 = 3^O Delta`. -/
def A0 (v u : List Bool) : ℤ :=
  3 ^ oddCount v * delta u

/-- `B_0 = Delta C_v - 2^a C_u`. -/
def B0 (v u : List Bool) : ℤ :=
  delta u * deposit v - 2 ^ v.length * deposit u

/-- `g = gcd(A_0, B_0)`, as an integer. -/
def gcdAB (v u : List Bool) : ℤ :=
  (Int.gcd (A0 v u) (B0 v u) : ℤ)

/-- `A = A_0 / g`. -/
def A (v u : List Bool) : ℤ :=
  A0 v u / gcdAB v u

/-- `B = B_0 / g`. -/
def B (v u : List Bool) : ℤ :=
  B0 v u / gcdAB v u

/-- `v u^infinity` as a tape: the letters of `v`, then `u` repeated. -/
def periodicTape (v u : List Bool) (n : ℕ) : Bool :=
  if n < v.length then v.getD n false else u.getD ((n - v.length) % u.length) false

/-- `nu` is the two-adic seed of the tape `s`: its shortcut orbit
`x_n` in `ℤ_2` starts at `nu`, has parity `s_n` at time `n`, and moves by
`2 x_(n+1) = 3^(s_n) x_n + s_n`. -/
def IsSeed (s : ℕ → Bool) (nu : PadicInt 2) : Prop :=
  ∃ x : ℕ → PadicInt 2, x 0 = nu ∧ ∀ n : ℕ,
    (2 : PadicInt 2) ∣ x n - ((s n).toNat : PadicInt 2) ∧
      2 * x (n + 1) = 3 ^ (s n).toNat * x n + ((s n).toNat : PadicInt 2)

/-- The shortcut orbit of `n` tends to infinity. -/
def Diverges (n : ℕ) : Prop :=
  Filter.Tendsto (fun k => Collatz.collatzT^[k] n) Filter.atTop Filter.atTop

/-- The full claim, for every `v` and every `u` of length at least 1. -/
def statement : Prop :=
  ∀ v u : List Bool, 1 ≤ u.length →
    -- the two-adic seed of `v u^infinity` is `-B_0 / A_0`
    ((∃ r : PadicInt 2, IsSeed (periodicTape v u) r) ∧
      ∀ r : PadicInt 2, IsSeed (periodicTape v u) r ↔ (A0 v u : PadicInt 2) * r + B0 v u = 0) ∧
    -- `g > 0` is odd
    (0 < gcdAB v u ∧ Odd (gcdAB v u)) ∧
    -- divisibility along a tape beginning `v u^k`
    (∀ k : ℕ, 1 ≤ k → ∀ (s : ℕ → Bool) (nu : PadicInt 2), IsSeed s nu →
      (∀ n : ℕ, n < v.length + k * u.length → s n = periodicTape v u n) →
        (2 : PadicInt 2) ^ (v.length + k * u.length) ∣ (A v u : PadicInt 2) * nu + B v u) ∧
    -- the valuation equals the first mismatch time
    (∀ (s : ℕ → Bool) (nu : PadicInt 2) (t : ℕ), IsSeed s nu →
      (∀ n : ℕ, n < t → s n = periodicTape v u n) → s t ≠ periodicTape v u t →
        (2 : PadicInt 2) ^ t ∣ (A v u : PadicInt 2) * nu + B v u ∧
          ¬ (2 : PadicInt 2) ^ (t + 1) ∣ (A v u : PadicInt 2) * nu + B v u) ∧
    -- nonzero at a positive divergent integer
    (∀ n : ℕ, 0 < n → Diverges n → A v u * (n : ℤ) + B v u ≠ 0) ∧
    -- negative root when `3^o > 2^p`
    (2 ^ u.length < 3 ^ oddCount u →
      -(B v u : ℚ) / (A v u : ℚ) < 0 ∧ ∀ n : ℤ, 0 < n → A v u * n + B v u ≠ 0) ∧
    -- the raw height bound
    |A0 v u| + |B0 v u| ≤ 2 * 3 ^ (v.length + u.length)

end Collatz.L1019
