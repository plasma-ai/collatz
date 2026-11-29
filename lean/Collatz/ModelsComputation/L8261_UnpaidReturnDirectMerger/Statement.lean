/-
Collatz/ModelsComputation/L8261_UnpaidReturnDirectMerger/Statement.lean -- the
statement of claim L8261 (unbounded direct mergers close one eighth of the
native unpaid-return cylinder at the unchanged original price).

Wiki claim: wiki/theory/models_computation/relational_induction/L8261_unpaid_return_direct_merger.
Statement field: In the full original-source family of L8258 with r>=37, t>=1 and terminal Y=4804 modulo 65536, the actual source n and its original smaller head h=(8n+27)/9 reach k and 3k-1, respectively, with k>n. Put s=v2(k+1) and w=(k+1)/2^s. If s>=2 and w=3^s modulo 4, the native tails O^s EE and EE O^(s-2) EO meet at (3^s w-1)/4. Their total clocks differ by three. These disjoint guards have relative natural density 1/8 in each fixed r,t source progression. For r>=38 every nonempty source prefix through the meeting remains above n. No induction call at k is used.

Rendering notes:

* Words, `run`, `native`, `pow`, `V`, `B`, `Rall`, `nOf`, `hOf` are the
  vocabulary of the L8242 statement module, and `sOf`, `wOf` (`padicValNat 2
  (x + 1)` and `(x + 1) / 2 ^ sOf x`) that of the L8258 statement module.
* The "full original-source family of L8258" at `r, t` with terminal `Y` is
  `OriginalSource r t n Y`: `n = nOf r w` for a positive odd `w` with
  `2 ^ (11 r + 3) w = 47 mod 27` (so `9 | 8n + 27` and `h = hOf n` is the
  integer of the prose), `0 < h < n`, and the L8258 prefixes
  `OOE V^r B^(7t)` and `OOEO V^r (R_0...R_6)^t` reach `3Y-17` and `4Y-17`
  (natural subtraction, as in L8258; here `Y >= 4804`). "Terminal
  `Y = 4804 modulo 65536`" is `Y % 65536 = 4804`.
* The two words after the prefixes are the literal words of the proof,
  `pTail = OOEOOEEEOOEOEEEO` and `qTail = OOOOOOOOEOEEEEEOEE` (called `P`
  and `Q` there; the names `P`, `Q` already denote L8242 words). "The
  source and the head reach `k` and `3k-1`" is `run (sourcePrefix ++ pTail)
  n = some k` and `run (headPrefix ++ qTail) h = some (3k-1)`, with `k`
  existentially quantified, and `k > n`. The closed form
  `k = (19683Y-54220)/65536` is not part of the statement field.
* `s = v2(k+1)` and `w = (k+1)/2^s` are `sOf k` and `wOf k`. "`w = 3^s
  modulo 4`" is `wOf k % 4 = 3 ^ sOf k % 4`. The meeting `mergerClause`
  says that the full source word `W O^s EE` from `n` and the full head word
  `... EE O^(s-2) EO` from `h` end at the same `m`, with `4m + 1 = 3^s w`
  (that is `m = (3^s w - 1)/4`, exact division), and that the head word is
  exactly three letters longer than the source word ("total clocks differ
  by three"; the clock of a word is its length, one step per letter).
* "Every nonempty source prefix through the meeting remains above `n`" is
  `prefixClause`: every nonempty prefix of the full source word `W O^s EE`
  is native at `n` with value above `n`; it is stated for `r >= 38` under
  the hypotheses of the meeting (`s >= 2`, `w = 3^s mod 4`).
* The source progression at `r, t` is `srcFamily r t`, the set of sources
  `n` of the original-source family at `r, t` with some terminal
  `Y % 65536 = 4804`. The guard of valuation `s` is `guardSet r t s`: the
  sources whose endpoint `k` has `sOf k = s` and `wOf k % 4 = 3 ^ s % 4`.
  The guards for `s >= 2` are pairwise disjoint, and their union has
  relative natural density `1/8` in `srcFamily r t`, where `relDensity A P d`
  is `|A inter P inter [0, N)| / |P inter [0, N)| -> d` as `N -> infinity`.
* The closing sentence "No induction call at `k` is used" is not a
  mathematical assertion beyond the above: every statement here concerns
  literal words from the family and an arbitrary `k`, and no induction
  hypothesis on `k` occurs.
-/
import Collatz.ModelsComputation.L8258_EvenDepartureRunMergers.Statement

namespace Collatz.L8261

open Collatz Collatz.L8242 Collatz.L8258

/-- The literal word `P = OOEOOEEEOOEOEEEO` of the proof. -/
def pTail : List Letter :=
  word "OOEOOEEEOOEOEEEO"

/-- The literal word `Q = OOOOOOOOEOEEEEEOEE` of the proof. -/
def qTail : List Letter :=
  word "OOOOOOOOEOEEEEEOEE"

/-- The source prefix `OOE V^r B^(7t)`. -/
def sourcePrefix (r t : ℕ) : List Letter :=
  word "OOE" ++ pow V r ++ pow B (7 * t)

/-- The original-head prefix `OOEO V^r (R_0...R_6)^t`. -/
def headPrefix (r t : ℕ) : List Letter :=
  word "OOEO" ++ pow V r ++ pow Rall t

/-- The full source word `OOE V^r B^(7t) P O^s EE`. -/
def sourceWord (r t s : ℕ) : List Letter :=
  sourcePrefix r t ++ pTail ++ pow [Letter.O] s ++ word "EE"

/-- The full head word `OOEO V^r (R_0...R_6)^t Q EE O^(s-2) EO`. -/
def headWord (r t s : ℕ) : List Letter :=
  headPrefix r t ++ qTail ++ word "EE" ++ pow [Letter.O] (s - 2) ++ word "EO"

/-- The original-source family of L8258 at `r, t` with terminal `Y`. -/
def OriginalSource (r t n Y : ℕ) : Prop :=
  ∃ w : ℕ, 0 < w ∧ Odd w ∧ 2 ^ (11 * r + 3) * w ≡ 47 [MOD 27] ∧ n = nOf r w ∧
    9 ∣ 8 * n + 27 ∧ 0 < hOf n ∧ hOf n < n ∧
    run (sourcePrefix r t) n = some (3 * Y - 17) ∧
    run (headPrefix r t) (hOf n) = some (4 * Y - 17)

/-- The meeting of the tails: the full words reach the same `m = (3^s w - 1)/4`
and the head clock is three larger. -/
def mergerClause (r t n : ℕ) (k : ℕ) : Prop :=
  ∃ m : ℕ, run (sourceWord r t (sOf k)) n = some m ∧
    run (headWord r t (sOf k)) (hOf n) = some m ∧
    4 * m + 1 = 3 ^ sOf k * wOf k ∧
    (headWord r t (sOf k)).length = (sourceWord r t (sOf k)).length + 3

/-- Every nonempty source prefix through the meeting is native at `n` and
above `n`. -/
def prefixClause (r t n : ℕ) (k : ℕ) : Prop :=
  ∀ pre : List Letter, pre <+: sourceWord r t (sOf k) → pre ≠ [] →
    ∃ y : ℕ, run pre n = some y ∧ n < y

/-- The source progression at `r, t`: the sources of the original-source
family with a terminal `Y = 4804 modulo 65536`. -/
def srcFamily (r t : ℕ) : Set ℕ :=
  {n : ℕ | ∃ Y : ℕ, OriginalSource r t n Y ∧ Y % 65536 = 4804}

/-- The guard of valuation `s`: sources whose endpoint `k` has `v2(k+1) = s`
and `w = 3^s modulo 4`. -/
def guardSet (r t s : ℕ) : Set ℕ :=
  {n : ℕ | n ∈ srcFamily r t ∧ ∃ k : ℕ, run (sourcePrefix r t ++ pTail) n = some k ∧
    sOf k = s ∧ wOf k % 4 = 3 ^ s % 4}

/-- Relative natural density: `|A inter P inter [0, N)| / |P inter [0, N)| -> d`. -/
def relDensity (A P : Set ℕ) (d : ℝ) : Prop :=
  Filter.Tendsto
    (fun N : ℕ => ((A ∩ P ∩ Set.Iio N).ncard : ℝ) / ((P ∩ Set.Iio N).ncard : ℝ))
    Filter.atTop (nhds d)

/-- The full claim. -/
def statement : Prop :=
  (∀ r t n Y : ℕ, 37 ≤ r → 1 ≤ t → OriginalSource r t n Y → Y % 65536 = 4804 →
    ∃ k : ℕ, run (sourcePrefix r t ++ pTail) n = some k ∧
      run (headPrefix r t ++ qTail) (hOf n) = some (3 * k - 1) ∧ n < k ∧
      (2 ≤ sOf k → wOf k % 4 = 3 ^ sOf k % 4 →
        mergerClause r t n k ∧ (38 ≤ r → prefixClause r t n k))) ∧
  ∀ r t : ℕ, 37 ≤ r → 1 ≤ t →
    (∀ s s' : ℕ, 2 ≤ s → 2 ≤ s' → s ≠ s' →
      Disjoint (guardSet r t s) (guardSet r t s')) ∧
    relDensity {n : ℕ | ∃ s : ℕ, 2 ≤ s ∧ n ∈ guardSet r t s} (srcFamily r t) (1 / 8)

end Collatz.L8261
