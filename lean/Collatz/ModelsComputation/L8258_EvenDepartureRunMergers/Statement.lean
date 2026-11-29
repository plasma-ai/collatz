/-
Collatz/ModelsComputation/L8258_EvenDepartureRunMergers/Statement.lean -- the
statement of claim L8258 (unbounded even-departure mergers with the original
smaller head).

Wiki claim: wiki/theory/models_computation/relational_induction/L8258_even_departure_run_mergers.
Statement field: For the native pair (3Y-17,4Y-17), the two prefix pairs and complete guards specified in the proof reduce to x and y with y+1=(9/2)(x+1) or 3(x+1). Put epsilon=1 or 0 respectively, s=v2(x+1), w=(x+1)/2^s. Whenever w=3^(s+1) mod4, native tails O^s EO and O^(s-epsilon) EE merge. The disjoint terminal families have combined natural density 1/4096 in Y. For every r>=37,t>=1, they compose with the original smaller head of L8242 through B^(7t); the source never first descends below its original n on these paths.

Rendering notes:

* Words, `run`, `native`, `pow`, `V`, `B`, `P`, `Rall`, `nOf`, `hOf` are the
  vocabulary of the L8242 statement module. The two prefix pairs of the
  proof are the words `p1, q1` and `p2, q2` of the `Family` values `fam1` and
  `fam2` (`OOEOOEEEOOE`/`OOOOOOOOEOEEEE` and `OOEOEEOEOOOE`/`OOOOOOEOEOEOEE`).
  A `Family` also records the guard residue (`Y = 708` or `2996` mod 4096),
  the endpoint line `x = xa*u + xb` for `Y = 4096u + res`, the relation
  `den*(y+1) = num*(x+1)` (that is `y+1 = (9/2)(x+1)` or `3(x+1)`) and
  `epsilon` (`eps = 1` or `0`).
* The native pair is `(3Y-17, 4Y-17)` with natural subtraction, read for
  `Y >= 6`. "Complete guards" is the equivalence that `p` is native at
  `3Y-17` and `q` is native at `4Y-17` exactly when `Y % 4096 = res`
  (`reductionPart`). `x` and `y` are the endpoints `endX`, `endY` of `p` and
  `q`.
* `s = v2(x+1)` is `padicValNat 2 (x+1)` and `w = (x+1)/2^s` with natural
  division (`sOf`, `wOf`). `reductionPart`'s companion `mergerPart` states
  `epsilon <= s`, that `w` is odd, and, whenever `w = 3^(s+1) mod 4`, that the
  words `p O^s EO` from `3Y-17` and `q O^(s-epsilon) EE` from `4Y-17`
  (`O^k` is `pow [O] k`) both run and end at the same `m`, with
  `4m = 3(3^s w - 1) + 2`, that is `m = (3z+2)/4` for `z = 3^s w - 1`; the
  second word is exactly two letters longer than the first ("the clocks
  differ by two").
* The terminal families are `terminal F Y`: the guard `Y % 4096 = res` and
  the condition `w = 3^(s+1) mod 4`. "Disjoint" is disjointness of the two
  sets and "combined natural density 1/4096 in Y" is `natDensity` of their
  union, `natDensity S d` being `|S inter [0, N)| / N -> d` as `N -> infinity`
  (`densityPart`).
* The composition (`compositionPart`) reads "for every `r >= 37`, `t >= 1`":
  for every terminal valuation `s >= epsilon` and every bound `M`, a positive
  odd `w > M` with `2^(11r+3) w = 47 mod 27` (the L8242 price condition),
  `n = nOf r w`, `h = hOf n`, with `9 | 8n + 27` and `0 < h < n`, for which
  the L8242 prefixes `OOE V^r B^(7t)` and `OOEO V^r (R_0...R_6)^t` reach
  `3Y-17` and `4Y-17` for a terminal `Y` with `v2(x+1) = s`, the maximal `B`
  run on `3Y-17` is exactly the `7t` blocks (`B` and `P` fail on the first
  letter there, so this is an even departure outside the L8242 guard), the
  full source word `OOE V^r B^(7t) p O^s EO` from `n` and the original-head
  word `OOEO V^r (R_0...R_6)^t q O^(s-epsilon) EE` from `h` end at the same
  `m`, and every nonempty prefix of the source word is native at `n` with
  value above `n`. "Never first descends below its original `n`" is that
  strict bound, as in L8242. The rendering is existential: for each
  `r`, `t`, `s` and bound `M` it gives one witness `w > M` whose path stays
  above `n`; `_proof.md` argues the bound on the whole family of such `w`,
  which is more than this statement asserts.
* The family quantification is `F = fam1 ∨ F = fam2`.
-/
import Collatz.ModelsComputation.L8242_PairedRefillRunMerger.Statement
import Mathlib.NumberTheory.Padics.PadicVal.Basic
import Mathlib.Data.Set.Card
import Mathlib.Analysis.SpecificLimits.Basic

namespace Collatz.L8258

open Collatz Collatz.L8242

/-- A prefix family: the prefix `p` of the lower start `3Y-17`, the prefix `q`
of the upper start `4Y-17`, the guard residue of `Y` modulo `4096`, the
endpoint line `x = xa*u + xb` for `Y = 4096u + res`, the endpoint relation
`den*(y+1) = num*(x+1)` and `epsilon`. -/
structure Family where
  p : List Letter
  q : List Letter
  res : ℕ
  xa : ℕ
  xb : ℕ
  num : ℕ
  den : ℕ
  eps : ℕ

/-- The first family: `p1 = OOEOOEEEOOE`, `q1 = OOOOOOOOEOEEEE`,
`Y = 4096u + 708`, `x = 4374u + 751`, `y+1 = (9/2)(x+1)`, `epsilon = 1`. -/
def fam1 : Family :=
  ⟨word "OOEOOEEEOOE", word "OOOOOOOOEOEEEE", 708, 4374, 751, 9, 2, 1⟩

/-- The second family: `p2 = OOEOEEOEOOOE`, `q2 = OOOOOOEOEOEOEE`,
`Y = 4096u + 2996`, `x = 6561u + 4792`, `y+1 = 3(x+1)`, `epsilon = 0`. -/
def fam2 : Family :=
  ⟨word "OOEOEEOEOOOE", word "OOOOOOEOEOEOEE", 2996, 6561, 4792, 3, 1, 0⟩

/-- The endpoint `x` of the prefix `p` run from `3Y-17`. -/
def endX (F : Family) (Y : ℕ) : ℕ :=
  (run F.p (3 * Y - 17)).getD 0

/-- The endpoint `y` of the prefix `q` run from `4Y-17`. -/
def endY (F : Family) (Y : ℕ) : ℕ :=
  (run F.q (4 * Y - 17)).getD 0

/-- `s = v2(x+1)`. -/
def sOf (x : ℕ) : ℕ :=
  padicValNat 2 (x + 1)

/-- `w = (x+1)/2^s`. -/
def wOf (x : ℕ) : ℕ :=
  (x + 1) / 2 ^ sOf x

/-- The terminal family of `F`: the complete guard and `w = 3^(s+1) mod 4`. -/
def terminal (F : Family) (Y : ℕ) : Prop :=
  Y % 4096 = F.res ∧
    wOf (endX F Y) % 4 = 3 ^ (sOf (endX F Y) + 1) % 4

/-- The reduction: the complete joint guard of the prefix pair, and the
endpoints it produces. -/
def reductionPart (F : Family) : Prop :=
  ∀ Y : ℕ, 6 ≤ Y →
    ((native F.p (3 * Y - 17) ∧ native F.q (4 * Y - 17)) ↔ Y % 4096 = F.res) ∧
    (Y % 4096 = F.res →
      ∃ x y : ℕ, run F.p (3 * Y - 17) = some x ∧ run F.q (4 * Y - 17) = some y ∧
        x = F.xa * (Y / 4096) + F.xb ∧ F.den * (y + 1) = F.num * (x + 1))

/-- The merger: on the guard, `epsilon <= s`, `w` is odd, and when
`w = 3^(s+1) mod 4` the tails `O^s EO` and `O^(s-epsilon) EE` merge at
`(3z+2)/4`, `z = 3^s w - 1`, with clocks two apart. -/
def mergerPart (F : Family) : Prop :=
  ∀ Y : ℕ, Y % 4096 = F.res →
    F.eps ≤ sOf (endX F Y) ∧ Odd (wOf (endX F Y)) ∧
    (wOf (endX F Y) % 4 = 3 ^ (sOf (endX F Y) + 1) % 4 →
      ∃ m : ℕ,
        run (F.p ++ pow [Letter.O] (sOf (endX F Y)) ++ word "EO") (3 * Y - 17) = some m ∧
        run (F.q ++ pow [Letter.O] (sOf (endX F Y) - F.eps) ++ word "EE")
          (4 * Y - 17) = some m ∧
        4 * m = 3 * (3 ^ sOf (endX F Y) * wOf (endX F Y) - 1) + 2 ∧
        (F.q ++ pow [Letter.O] (sOf (endX F Y) - F.eps) ++ word "EE").length =
          (F.p ++ pow [Letter.O] (sOf (endX F Y)) ++ word "EO").length + 2)

/-- Natural density: `|S inter [0, N)| / N -> d`. -/
def natDensity (S : Set ℕ) (d : ℝ) : Prop :=
  Filter.Tendsto (fun N : ℕ => ((S ∩ Set.Iio N).ncard : ℝ) / N) Filter.atTop (nhds d)

/-- The two terminal families are disjoint and have combined natural density
`1/4096` in `Y`. -/
def densityPart : Prop :=
  Disjoint {Y : ℕ | terminal fam1 Y} {Y : ℕ | terminal fam2 Y} ∧
    natDensity ({Y : ℕ | terminal fam1 Y} ∪ {Y : ℕ | terminal fam2 Y}) (1 / 4096)

/-- The source word `OOE V^r B^(7t) p O^s EO`. -/
def sourceWord (F : Family) (r t s : ℕ) : List Letter :=
  word "OOE" ++ pow V r ++ pow B (7 * t) ++ F.p ++ pow [Letter.O] s ++ word "EO"

/-- The original-head word `OOEO V^r (R_0...R_6)^t q O^(s-epsilon) EE`. -/
def headWord (F : Family) (r t s : ℕ) : List Letter :=
  word "OOEO" ++ pow V r ++ pow Rall t ++ F.q ++ pow [Letter.O] (s - F.eps) ++ word "EE"

/-- The composition with the original smaller head of L8242 through
`B^(7t)`. -/
def compositionPart (F : Family) : Prop :=
  ∀ r t : ℕ, 37 ≤ r → 1 ≤ t → ∀ s : ℕ, F.eps ≤ s → ∀ M : ℕ,
    ∃ w : ℕ, M < w ∧ Odd w ∧ 2 ^ (11 * r + 3) * w ≡ 47 [MOD 27] ∧
      9 ∣ 8 * nOf r w + 27 ∧ 0 < hOf (nOf r w) ∧ hOf (nOf r w) < nOf r w ∧
      ∃ Y : ℕ,
        run (word "OOE" ++ pow V r ++ pow B (7 * t)) (nOf r w) = some (3 * Y - 17) ∧
        run (word "OOEO" ++ pow V r ++ pow Rall t) (hOf (nOf r w)) = some (4 * Y - 17) ∧
        run B (3 * Y - 17) = none ∧ run P (3 * Y - 17) = none ∧
        terminal F Y ∧ sOf (endX F Y) = s ∧
        ∃ m : ℕ, run (sourceWord F r t s) (nOf r w) = some m ∧
          run (headWord F r t s) (hOf (nOf r w)) = some m ∧
          ∀ pre : List Letter, pre <+: sourceWord F r t s → pre ≠ [] →
            ∃ y : ℕ, run pre (nOf r w) = some y ∧ nOf r w < y

/-- The full claim. -/
def statement : Prop :=
  (∀ F : Family, (F = fam1 ∨ F = fam2) →
    reductionPart F ∧ mergerPart F ∧ compositionPart F) ∧ densityPart

end Collatz.L8258
