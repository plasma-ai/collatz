/-
Collatz/ModelsComputation/L5432_BoxedFloorMod243/Statement.lean -- the
statement of claim L5432 (a short boxed predecessor floor of exponent 21/32).

Wiki claim: wiki/theory/models_computation/moving_scale_hubs/L5432_boxed_floor_mod243.
Statement field: For every fertile positive odd b and X>=64b, at least
2^(-46)(X/b)^(21/32) distinct fertile odd integers reach b with every ordinary
path value at most X and at most 1+ceil(32 log_2 X) odd edges. At least
2^(-47)(X/b)^(21/32) such predecessors reach b within (9/4)log_2(X/b)+77
ordinary shortcut steps. For the one-step minimum-of-three-lifts kernel defined
in the proof, no positive subsolution exists at any modulus 3^d, d>=2, when
theta>=3/4, even allowing all inverse exponents and t(1)=0.

Rendering notes:

* "Fertile" is `¬ 3 ∣ n`; "positive odd" is `n % 2 = 1`, which forces
  `n ≥ 1`. The map of "ordinary path value" is the charter map `collatzC`
  (`3n + 1` on odd values, `n / 2` on even ones), as in claim L5428: "`n`
  reaches `b`" is `∃ k, collatzC^[k] n = b`, "every ordinary path value is
  at most `X`" is `(collatzC^[j] n : ℝ) ≤ X` for every `j ≤ k` (so the
  unshortened peaks `3n + 1` are inside the box, which is the card's
  "path ceiling also holds for the unshortened odd step"), and the odd
  edges are counted by L5428's `oddEdges n k`, the number of `j < k` with
  `collatzC^[j] n` odd. The depth ceiling is the natural ceiling
  `⌈32 log_2 X⌉₊` (`X ≥ 64`, so `log_2 X > 0`).
* `2^(-46)` and `2^(-47)` are the literals `1 / 2 ^ 46` and `1 / 2 ^ 47`;
  `(X/b)^(21/32)` is the real power `Real.rpow` with exponent
  `(21 : ℝ) / 32`. Each set of predecessors is finite (its elements are at
  most `X`), so `Set.ncard` is its cardinality.
* The second sentence's "such predecessors" are the elements of the first
  sentence's set (fertile odd, same path ceiling, same odd-edge ceiling)
  that in addition reach `b` within the stated number of ordinary shortcut
  steps along the same path. A shortcut step `T` is `n/2` on even and
  `(3n + 1)/2` on odd values; a path of `k` charter steps from an odd
  value to the odd value `b` consists of `k - oddEdges n k` shortcut
  steps (each odd charter step `3n + 1`, whose value is even, is merged
  with the next halving), so `shortcutTime n k = k - oddEdges n k` is the
  shortcut time, compared as a real with
  `(9/4) log_2 (X/b) + 77`.
* The kernel of the third sentence is the card's: for `Q = 3^d`,
  `q = Q/3 = 3^(d-1)`, a vector `c` on the residues modulo `Q` and the
  weights `2^(-theta t(e))` with `t(1) = t1` and
  `t(e) = e - log_2 3` for `e ≥ 2` (`tExp`),
  `(F c)_m = sum over e ≥ 1 of 2^(-theta t(e)) min_{j = 0,1,2} c_{r_e + j q}`,
  `r_e = ((2^e m mod Q) - 1)/3` (`childRes`), the sum running over every
  inverse exponent `e ≥ 1` that is eligible: `2^e m ≡ 1 (mod 3)` (so
  `3 ∣ 2^e m mod Q - 1`) and `r_e` fertile; all other `e` contribute `0`.
  "Allowing all inverse exponents" is the sum over every `e : ℕ`, `1 ≤ e`
  (`tsum`, which is summable here, the weights being geometric); the
  finite exponent window of the retained certificates only shrinks `F`,
  so excluding it does not weaken the claim. The lifts `r_e + j q` are
  `childRes + 3^(d-1) * j`.
* "No positive subsolution" is: there is no `c` with `0 < c m` on every
  fertile residue `m < 3^d` and `c m ≤ (F c) m` on every fertile
  residue `m < 3^d`. "`theta >= 3/4`" is `3/4 ≤ θ`; "even allowing
  `t(1) = 0`" is quantified as every `t1` with `0 ≤ t1 ≤ 1/32`, which
  contains both the certificate value `t(1) = 1/32` and `t(1) = 0`.
  The claim is quantified over every `d ≥ 2`.
-/
import Mathlib.Analysis.SpecialFunctions.Log.Base
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Data.Set.Card
import Mathlib.Topology.Algebra.InfiniteSum.Basic
import Collatz.ModelsComputation.L5428_ShortFertileBoxedFloor.Statement

namespace Collatz.L5432

open Collatz Collatz.L5428

/-- `shortcutTime n k`: the number of shortcut steps of the `k`-step charter
path from `n`, namely `k - oddEdges n k`. -/
def shortcutTime (n k : ℕ) : ℕ :=
  k - oddEdges n k

/-- The retarded cost `t(e)`: `t(1) = t1` and `t(e) = e - log_2 3` for
`e ≥ 2`. -/
noncomputable def tExp (t1 : ℝ) (e : ℕ) : ℝ :=
  if e = 1 then t1 else (e : ℝ) - Real.logb 2 3

/-- The residue `r_e = ((2^e m mod Q) - 1)/3` of the inverse child of the
class `m` modulo `Q` at exponent `e`. -/
def childRes (Q m e : ℕ) : ℕ :=
  (2 ^ e * m % Q - 1) / 3

/-- The one-step minimum-of-three-lifts kernel `F_theta` at modulus `3^d`,
summed over every eligible inverse exponent `e ≥ 1`. -/
noncomputable def kernel (d : ℕ) (θ t1 : ℝ) (c : ℕ → ℝ) (m : ℕ) : ℝ :=
  ∑' e : ℕ,
    if 1 ≤ e ∧ 2 ^ e * m % 3 = 1 ∧ childRes (3 ^ d) m e % 3 ≠ 0 then
      (2 : ℝ) ^ (-θ * tExp t1 e) *
        min (min (c (childRes (3 ^ d) m e)) (c (childRes (3 ^ d) m e + 3 ^ (d - 1))))
          (c (childRes (3 ^ d) m e + 2 * 3 ^ (d - 1)))
    else 0

/-- The full claim: the two predecessor floors with exponent `21/32`, and
the absence of a positive subsolution of the kernel. -/
def statement : Prop :=
  (∀ b : ℕ, b % 2 = 1 → ¬ 3 ∣ b → ∀ X : ℝ, 64 * (b : ℝ) ≤ X →
    (1 / 2 ^ 46 : ℝ) * (X / b) ^ ((21 : ℝ) / 32) ≤
        ({n : ℕ | n % 2 = 1 ∧ ¬ 3 ∣ n ∧ ∃ k : ℕ, collatzC^[k] n = b ∧
            (∀ j ≤ k, (collatzC^[j] n : ℝ) ≤ X) ∧
            oddEdges n k ≤ 1 + ⌈32 * Real.logb 2 X⌉₊}.ncard : ℝ) ∧
    (1 / 2 ^ 47 : ℝ) * (X / b) ^ ((21 : ℝ) / 32) ≤
        ({n : ℕ | n % 2 = 1 ∧ ¬ 3 ∣ n ∧ ∃ k : ℕ, collatzC^[k] n = b ∧
            (∀ j ≤ k, (collatzC^[j] n : ℝ) ≤ X) ∧
            oddEdges n k ≤ 1 + ⌈32 * Real.logb 2 X⌉₊ ∧
            (shortcutTime n k : ℝ) ≤ 9 / 4 * Real.logb 2 (X / b) + 77}.ncard : ℝ)) ∧
  (∀ d : ℕ, 2 ≤ d → ∀ θ : ℝ, 3 / 4 ≤ θ → ∀ t1 : ℝ, 0 ≤ t1 → t1 ≤ 1 / 32 →
    ¬ ∃ c : ℕ → ℝ, (∀ m : ℕ, m < 3 ^ d → ¬ 3 ∣ m → 0 < c m) ∧
      ∀ m : ℕ, m < 3 ^ d → ¬ 3 ∣ m → c m ≤ kernel d θ t1 c m)

end Collatz.L5432
