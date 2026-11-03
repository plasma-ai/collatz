/-
Collatz/G2Divergence/L959_LongestBinaryRunRankObstruction/Statement.lean --
the statement of claim L959 (longest binary run rank obstruction).

Wiki claim: wiki/theory/g2_divergence/L959_longest_binary_run_rank_obstruction.
Statement field: Let ell(n) be canonical binary length and Z(n),O(n)
the lengths of its longest zero and one runs, with a missing run
assigned zero. Fix s>=1. There is no real-valued function
R(n)=F(ell(n),Z(n),O(n),n mod 2^s) tending to plus infinity with n
and satisfying R(T(n))<=R(n) on every positive n>=2 with
v_2(n+1)<=2. There is also no strict well-founded rank of these
statistics decreasing on every such step. More precisely, put
S=max(s+3,10) and r=S-2. For every L>=5S+28 there is a positive
integer n with ell(n)=L, ell(T^3(n))=L+1, both endpoints having
Z=O=r and residue -5 modulo 2^s, and actual input parities 110
with depths two, one and zero. The construction consists of finite
positive integers, not one divergent orbit. The rank-class
obstruction applies to every larger cap as well. [map: shortcut T]

Rendering notes:

* `ell n` is the length of `Nat.digits 2 n` (least significant bit
  first), `0` at `n = 0`. `Z(n)` and `O(n)` are `zRun n` and `oRun n`,
  the greatest `k` such that `k` consecutive copies of the digit occur
  as an infix of the digit word (`longestRun`), which is `0` when the
  digit is absent. The statistic tuple is
  `stats s n = (ell n, Z n, O n, n % 2 ^ s)`.
* The nonexistence parts are stated for every depth cap `d ≥ 2` in
  place of the card's cap `2` (the card's "every larger cap"); the
  guard `v_2(n+1) ≤ d` is `padicValNat 2 (n + 1) ≤ d`, and
  `d = 2` is the card's guard. "Positive `n ≥ 2`" is `2 ≤ n`.
* "Real-valued function `R(n) = F(...)` tending to plus infinity with
  `n`" is `F : ℕ × ℕ × ℕ × ℕ → ℝ` with
  `Tendsto (fun n => F (stats s n)) atTop atTop`; the step condition
  is `F (stats s (collatzT n)) ≤ F (stats s n)`. "Strict well-founded
  rank decreasing on every such step" is a relation `rel` on the
  statistic tuples with `WellFounded rel` and
  `rel (stats s (collatzT n)) (stats s n)` on every guarded `n`.
* `T` is `collatzT` and `T^3` is `collatzT^[3]`. `S` is `bigS s`
  and `r` is `runBound s`. Residue `-5` modulo `2^s` is
  `(n : ℤ) ≡ -5 [ZMOD 2 ^ s]` at both endpoints.
* "Actual input parities 110 with depths two, one and zero" is: `n`
  and `T n` are odd, `T (T n)` is even, and
  `v_2(n+1), v_2(T n + 1), v_2(T (T n) + 1)` are `2, 1, 0`, with
  `v_2` as `padicValNat 2`. "Positive integer `n`" is carried by
  `2 ≤ n`, `2 ≤ T n`, `2 ≤ T (T n)` (the three guarded inputs).
-/
import Mathlib
import Collatz.Core

open Filter

namespace Collatz.L959

/-- Canonical binary length: the length of the least-significant-bit-first
digit word of `n` (`0` for `n = 0`). -/
def ell (n : ℕ) : ℕ := (Nat.digits 2 n).length

open Classical in
/-- Longest run of the digit `b` in the word `w`: the greatest `k` such that
`k` consecutive copies of `b` occur in `w`; `0` when `b` does not occur. -/
noncomputable def longestRun (b : ℕ) (w : List ℕ) : ℕ :=
  Nat.findGreatest (fun k => List.replicate k b <:+: w) w.length

/-- Length of the longest run of zeros in the canonical binary word of `n`. -/
noncomputable def zRun (n : ℕ) : ℕ := longestRun 0 (Nat.digits 2 n)

/-- Length of the longest run of ones in the canonical binary word of `n`. -/
noncomputable def oRun (n : ℕ) : ℕ := longestRun 1 (Nat.digits 2 n)

/-- The statistics `(ell(n), Z(n), O(n), n mod 2^s)`. -/
noncomputable def stats (s n : ℕ) : ℕ × ℕ × ℕ × ℕ :=
  (ell n, zRun n, oRun n, n % 2 ^ s)

/-- `S = max(s+3, 10)`. -/
def bigS (s : ℕ) : ℕ := max (s + 3) 10

/-- `r = S - 2`. -/
def runBound (s : ℕ) : ℕ := bigS s - 2

/-- The full claim: the two nonexistence statements for every depth cap
`d ≥ 2`, and the explicit family of positive integers whose three-step
image gains one bit while the four statistics are preserved. -/
def statement : Prop :=
  (∀ s : ℕ, 1 ≤ s → ∀ d : ℕ, 2 ≤ d →
    (¬ ∃ F : ℕ × ℕ × ℕ × ℕ → ℝ,
        Tendsto (fun n : ℕ => F (stats s n)) atTop atTop ∧
        ∀ n : ℕ, 2 ≤ n → padicValNat 2 (n + 1) ≤ d →
          F (stats s (collatzT n)) ≤ F (stats s n)) ∧
    (¬ ∃ rel : (ℕ × ℕ × ℕ × ℕ) → (ℕ × ℕ × ℕ × ℕ) → Prop,
        WellFounded rel ∧
        ∀ n : ℕ, 2 ≤ n → padicValNat 2 (n + 1) ≤ d →
          rel (stats s (collatzT n)) (stats s n))) ∧
  (∀ s : ℕ, 1 ≤ s → ∀ L : ℕ, 5 * bigS s + 28 ≤ L →
    ∃ n : ℕ,
      2 ≤ n ∧ 2 ≤ collatzT n ∧ 2 ≤ collatzT (collatzT n) ∧
      ell n = L ∧ ell (collatzT^[3] n) = L + 1 ∧
      zRun n = runBound s ∧ oRun n = runBound s ∧
      zRun (collatzT^[3] n) = runBound s ∧ oRun (collatzT^[3] n) = runBound s ∧
      (n : ℤ) ≡ -5 [ZMOD 2 ^ s] ∧ ((collatzT^[3] n : ℕ) : ℤ) ≡ -5 [ZMOD 2 ^ s] ∧
      n % 2 = 1 ∧ collatzT n % 2 = 1 ∧ collatzT (collatzT n) % 2 = 0 ∧
      padicValNat 2 (n + 1) = 2 ∧ padicValNat 2 (collatzT n + 1) = 1 ∧
      padicValNat 2 (collatzT (collatzT n) + 1) = 0)

end Collatz.L959
