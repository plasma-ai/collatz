/-
Collatz/ModelsComputation/L5172_ReturnCodeSeed/Statement.lean -- the
statement of claim L5172 (exact seeds and valuations for closed return
codes).

Wiki claim: wiki/theory/models_computation/sparse_transport/L5172_return_code_seed.
Statement field: Let C=16679 and let k_i>=7 be integers, with
K_n=sum_(i=1)^n k_i and M_n=K_n+11n. The unique 2-adic seed of the L5169
code is Z_0=-(C/2048)sum_(n>=1)2^M_n/3^K_n, where Z=Y+8. Its shifted
tails satisfy v2(Z_i)=k_(i+1) and Z_i=(3^K_i Z_0+C P_i)/2^M_i, with
P_i=sum_(j=1)^i 3^(K_i-K_j)2^(M_j-11). The code is realized forever by
positive ordinary integers exactly when this seed is a positive integer.
For a single guarded step Z'=(3^k Z+C2^k)/2^(k+11), v3(2048Z'-C)=k+v3(Z).
If y*_k=-(8*3^k+295*2^k)/(3^k-2^(k+11)), and l=v2(Z') differs from k,
then v2(Y-y*_k)=k+11+min(k,l).

Rendering notes:

* The code is `k : ℕ → ℕ` with `7 ≤ k i` for `i ≥ 1` (the value `k 0`
  is unused); `Kk k n = ∑_{i=1}^n k i`, `Mk k n = Kk k n + 11 n`,
  `Pk k i = ∑_{j=1}^i 3^(K_i-K_j) 2^(M_j-11)` in `ℕ` (the subtractions
  are exact: `K` is monotone and `M_j ≥ 11` for `j ≥ 1`), `C = 16679`.
* 2-adic numbers are `ℚ_[2]`; "2-adic integral" is norm `≤ 1`. The
  series `∑_{n≥1} 2^M_n/3^K_n` is `∑' n, 2^(M_(n+1))/3^(K_(n+1))` in
  `ℚ_[2]` (index shifted to start at `0`); `seed k` is the card's `Z_0`.
  `tsum` is the junk value `0` for a non-summable family, so the
  stated identification of the seed with `seed k` also asserts that the
  series converges.
* The L5169 code is the step map `Z ↦ (3^(k_i) Z + C 2^(k_i))/2^(k_i+11)`
  (`Z = Y + 8`, the L5169 return `F_k`), run along `k_1, k_2, …`;
  `tail k z i` is `Z_i`, the `i`-th iterate from `Z_0 = z` (step `i+1`
  uses `k (i+1)`). A "seed" is a `Z_0` all of whose tails are 2-adic
  integers (`IsSeed`); "the unique 2-adic seed is `Z_0 = …`" is that
  `seed k` is a seed and every seed equals it.
* "Its shifted tails": for the seed, for every `i ≥ 0`,
  `v2(Z_i) = k_(i+1)` (`Padic.valuation`, an integer) and
  `Z_i = (3^K_i Z_0 + C P_i)/2^M_i` in `ℚ_[2]`.
* "Realized forever by positive ordinary integers" is `Realized k`:
  positive naturals `Y i` such that for every `i` the L5169 words
  `WX`, `WY` of `k (i+1)` are legal from `X_i = 3 Y_i + 2` and `Y_i`,
  with outputs `3 Y_(i+1) + 2` and `Y_(i+1)` (L5169's `wordX`, `wordY`,
  `run`). "Exactly when this seed is a positive integer" is the
  equivalence with `∃ m, 0 < m ∧ seed k = m` (positive natural number).
* The single guarded step is a positive integer `Y` with the L5169
  guard for `k ≥ 7`, `Z = Y + 8`, `Z' = Fk k Y + 8` (the integer
  value of the step); `v3` is `padicValInt 3` of the (positive)
  integer `2048 Z' - C`, and `v3(Z)` is `padicValNat 3 (Y + 8)`.
* `y*_k` is the rational `ystar k`, `v2(Y - y*_k)` is `padicValRat 2`
  of the rational `Y - y*_k`, `l = v2(Z')` is `padicValNat 2 (Fk k Y + 8)`
  for the same guarded step (`k ≥ 7`, positive `Y`, guard), and the
  value `k + 11 + min k l` is the integer `((k + 11 + min k l : ℕ) : ℤ)`.
-/
import Mathlib
import Collatz.ModelsComputation.L5169_ClosedPairReturn.Statement

namespace Collatz.L5172

/-- `K_n = ∑_{i=1}^n k_i`. -/
def Kk (k : ℕ → ℕ) (n : ℕ) : ℕ :=
  ∑ i ∈ Finset.Icc 1 n, k i

/-- `M_n = K_n + 11 n`. -/
def Mk (k : ℕ → ℕ) (n : ℕ) : ℕ :=
  Kk k n + 11 * n

/-- `P_i = ∑_{j=1}^i 3^(K_i - K_j) 2^(M_j - 11)`. -/
def Pk (k : ℕ → ℕ) (i : ℕ) : ℕ :=
  ∑ j ∈ Finset.Icc 1 i, 3 ^ (Kk k i - Kk k j) * 2 ^ (Mk k j - 11)

/-- The tails `Z_i` of `Z_0 = z` under the guarded step
`Z ↦ (3^k Z + C 2^k)/2^(k+11)` with `C = 16679`, step `i+1` using
`k_(i+1)`. -/
noncomputable def tail (k : ℕ → ℕ) (z : ℚ_[2]) : ℕ → ℚ_[2]
  | 0 => z
  | i + 1 =>
    (3 ^ k (i + 1) * tail k z i + 16679 * 2 ^ k (i + 1)) / 2 ^ (k (i + 1) + 11)

/-- A 2-adic seed: every tail is a 2-adic integer. -/
def IsSeed (k : ℕ → ℕ) (z : ℚ_[2]) : Prop :=
  ∀ i : ℕ, ‖tail k z i‖ ≤ 1

/-- `Z_0 = -(C/2048) ∑_{n≥1} 2^(M_n)/3^(K_n)` in `ℚ_[2]`. -/
noncomputable def seed (k : ℕ → ℕ) : ℚ_[2] :=
  -(16679 / 2048) * ∑' n : ℕ, (2 : ℚ_[2]) ^ Mk k (n + 1) / 3 ^ Kk k (n + 1)

/-- The code is realized forever by positive integers: `Y i > 0` and the
L5169 words of `k (i+1)` carry `X_i = 3 Y_i + 2` to `3 Y_(i+1) + 2` and
`Y_i` to `Y_(i+1)`. -/
def Realized (k : ℕ → ℕ) : Prop :=
  ∃ Y : ℕ → ℕ, (∀ i, 0 < Y i) ∧ ∀ i : ℕ,
    Collatz.L5169.run (Collatz.L5169.wordX (k (i + 1))) (3 * Y i + 2) =
        some (3 * Y (i + 1) + 2) ∧
      Collatz.L5169.run (Collatz.L5169.wordY (k (i + 1))) (Y i) = some (Y (i + 1))

/-- `y*_k = -(8 * 3^k + 295 * 2^k)/(3^k - 2^(k+11))`. -/
noncomputable def ystar (k : ℕ) : ℚ :=
  -(8 * 3 ^ k + 295 * 2 ^ k) / (3 ^ k - 2 ^ (k + 11))

/-- The unique seed of the code, its tails' valuations and formula, and
the realization criterion. -/
def codeSeed : Prop :=
  ∀ k : ℕ → ℕ, (∀ i, 1 ≤ i → 7 ≤ k i) →
    (IsSeed k (seed k) ∧ ∀ z : ℚ_[2], IsSeed k z → z = seed k) ∧
    (∀ i : ℕ, Padic.valuation (tail k (seed k) i) = (k (i + 1) : ℤ) ∧
      tail k (seed k) i =
        (3 ^ Kk k i * seed k + 16679 * (Pk k i : ℚ_[2])) / 2 ^ Mk k i) ∧
    (Realized k ↔ ∃ m : ℕ, 0 < m ∧ seed k = (m : ℚ_[2]))

/-- For a single guarded step, `v3(2048 Z' - C) = k + v3(Z)`. -/
def ternaryStep : Prop :=
  ∀ k : ℕ, 7 ≤ k → ∀ Y : ℕ, 0 < Y → Collatz.L5169.guard k Y →
    padicValInt 3 (2048 * ((Collatz.L5169.Fk k Y : ℤ) + 8) - 16679) =
      ((k + padicValNat 3 (Y + 8) : ℕ) : ℤ)

/-- If `l = v2(Z') ≠ k`, then `v2(Y - y*_k) = k + 11 + min k l`. -/
def centerChange : Prop :=
  ∀ k : ℕ, 7 ≤ k → ∀ Y : ℕ, 0 < Y → Collatz.L5169.guard k Y →
    padicValNat 2 (Collatz.L5169.Fk k Y + 8) ≠ k →
    padicValRat 2 ((Y : ℚ) - ystar k) =
      ((k + 11 + min k (padicValNat 2 (Collatz.L5169.Fk k Y + 8)) : ℕ) : ℤ)

/-- The full claim. -/
def statement : Prop :=
  codeSeed ∧ ternaryStep ∧ centerChange

end Collatz.L5172
