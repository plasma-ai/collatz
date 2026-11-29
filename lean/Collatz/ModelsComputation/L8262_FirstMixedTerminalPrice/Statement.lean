/-
Collatz/ModelsComputation/L8262_FirstMixedTerminalPrice/Statement.lean -- the
statement of claim L8262 (the first mixed-state contraction family pays its
original source price before its companion can be 1 or 2).

Wiki claim: wiki/theory/models_computation/relational_induction/L8262_first_mixed_terminal_price.
Statement field: In the full native family of L8261, retain r>=37, t>=1, original source n, original smaller head h, and the unpaid return (k,3k-1). Write k+1=2^s w with s>=2 and w odd. On the complementary guard u=(3^(s-1)w-1)/4 a positive integer, the source and head reach (9u+2,u). If u=4^j v, j>=0, their further native contraction words give (3^(j+2)v+2,v). One has v=2 modulo 3. If v=2, then 3^(j+2)v+2<n. Thus no unpaid state in this first contraction family has its head in {1,2}. The original price is not reset, and the conclusion is not asserted for later returns with different provenance.

Rendering notes:

* Words, `run`, `pow`, `word`, `nOf`, `hOf` are the vocabulary of the L8242
  statement module, `sOf`, `wOf` that of the L8258 statement module, and
  `OriginalSource`, `sourcePrefix`, `headPrefix`, `pTail`, `qTail` that of the
  L8261 statement module.
* "The full native family of L8261, retain r>=37, t>=1, original source n,
  original smaller head h, and the unpaid return (k,3k-1)" is: `r >= 37`,
  `t >= 1`, `OriginalSource r t n Y` with `Y % 65536 = 4804` (the family of
  L8261), `h = hOf n`, and the existence of `k` with the source word
  `sourcePrefix ++ pTail` from `n` reaching `k` and the head word
  `headPrefix ++ qTail` from `h` reaching `3k-1`. The unpaid return is
  asserted as a conclusion (it is the first part of L8261, reproved here), not
  assumed.
* "Write `k+1 = 2^s w` with `s >= 2` and `w` odd" is `s = sOf k`, `w = wOf k`
  and the hypothesis `2 <= sOf k` (`k + 1 = 2^s w` with `w` odd is the
  defining property of `sOf`, `wOf`). "The complementary guard `u =
  (3^(s-1)w-1)/4` a positive integer" is the hypotheses `0 < u` and `4 * u +
  1 = 3 ^ (s - 1) * w` (so the division is exact).
* "The source and head reach `(9u+2, u)`" is `returnSource r t s` run from
  `n` giving `9u+2` and `returnHead r t s` run from `h` giving `u`, where the
  words are the literal words of L8261 followed by the odd run and its two
  tails: the source continues `pTail` by `O^s EO`, the head continues `qTail`
  by `EE O^(s-2) EE`.
* "If `u = 4^j v`, `j >= 0`" is `u = 4 ^ j * v` for natural `j`, `v`
  (`v` is then positive since `u` is). "Their further native contraction
  words give `(3^(j+2)v+2, v)`" is that the source word followed by
  `(EO)^j` (`pow (word "EO") j`) and the head word followed by `E^(2j)`
  (`pow (word "E") (2 * j)`) run from `n` and `h` to `3^(j+2)v+2` and `v`.
* "One has `v = 2` modulo 3" is `v % 3 = 2`; "if `v = 2`, then
  `3^(j+2)v+2 < n`" is the implication on the source endpoint and the
  unchanged original `n`. "Thus no unpaid state in this first contraction
  family has its head in `{1,2}`" is that `v = 1` or `v = 2` forces the
  source endpoint below `n` (that is, the state is paid); `v = 1` is excluded
  by `v % 3 = 2`.
* The closing sentences ("the original price is not reset", "not asserted
  for later returns with different provenance") are scope remarks: every
  assertion above concerns the unchanged integer `n` and the first return
  only.
-/
import Collatz.ModelsComputation.L8261_UnpaidReturnDirectMerger.Statement

namespace Collatz.L8262

open Collatz Collatz.L8242 Collatz.L8258 Collatz.L8261

/-- The source word `OOE V^r B^(7t) P O^s EO` of the complementary return. -/
def returnSource (r t s : ℕ) : List Letter :=
  sourcePrefix r t ++ pTail ++ pow [Letter.O] s ++ word "EO"

/-- The head word `OOEO V^r (R_0...R_6)^t Q EE O^(s-2) EE` of the
complementary return. -/
def returnHead (r t s : ℕ) : List Letter :=
  headPrefix r t ++ qTail ++ word "EE" ++ pow [Letter.O] (s - 2) ++ word "EE"

/-- The full claim. -/
def statement : Prop :=
  ∀ r t n Y : ℕ, 37 ≤ r → 1 ≤ t → OriginalSource r t n Y → Y % 65536 = 4804 →
    ∃ k : ℕ, run (sourcePrefix r t ++ pTail) n = some k ∧
      run (headPrefix r t ++ qTail) (hOf n) = some (3 * k - 1) ∧
      (2 ≤ sOf k → ∀ u : ℕ, 0 < u → 4 * u + 1 = 3 ^ (sOf k - 1) * wOf k →
        run (returnSource r t (sOf k)) n = some (9 * u + 2) ∧
        run (returnHead r t (sOf k)) (hOf n) = some u ∧
        ∀ j v : ℕ, u = 4 ^ j * v →
          run (returnSource r t (sOf k) ++ pow (word "EO") j) n =
            some (3 ^ (j + 2) * v + 2) ∧
          run (returnHead r t (sOf k) ++ pow (word "E") (2 * j)) (hOf n) = some v ∧
          v % 3 = 2 ∧ (v = 2 → 3 ^ (j + 2) * v + 2 < n) ∧
          (v = 1 ∨ v = 2 → 3 ^ (j + 2) * v + 2 < n))

end Collatz.L8262
