/-
Collatz/G2Divergence/L330_EntryCrossingRunLedger/Statement.lean -- the statement of
claim L330 (entry/crossing ledger and the run reformulation).

Wiki claim: wiki/theory/g2_divergence/div/L330_entry_crossing_run_ledger.
Statement field: Setting as in L329: T(x) = (3x+1)/2 for odd x, x/2 for even x; odd
points in Syracuse form with step x -> (3x+1)/2^v, v = v_2(3x+1);
B_j = [2^j, 2^{j+1}); j-runs, dwell, and j(run) per L329's setting.
(a) RUN-MASS IDENTITY, universal on positive orbits (the dyadic
bracket needs no value floor):
(1/2) sum_runs dwell(run) 2^{-j(run)} <= sum_{odd points} 1/x
<= sum_runs dwell(run) 2^{-j(run)}, the left strict when the run
mass is finite; hence the reciprocal-sum floor
(DIV-CLOSE) holds on an orbit iff its run mass
sum_runs dwell 2^{-j(run)} converges. (b) UP-ENTRY LEMMA (exact):
if a j-run's entry x_1 has previous odd point x_0 < 2^j ("entry
from below"), then v(x_0) = 1, x_0 in [(2^{j+1}-1)/3, 2^j), and
x_1 lands in the bottom band [2^j, (3 2^j + 1)/2) (a v >= 2 step
from below 2^j stays below 2^j, since 3x_0 + 1 < 2^{j+2}).
Corollary (band capacity + distinctness + the mod-3 lemma
L325(b)): on a positive orbit with pairwise distinct values the
number of entries-from-below into B_j over the whole orbit is
U_j <= 2^{j-1}/3 + 4 -- density about 1/6 of block integers
against block capacity about 1/3: up-entries carry at most half of
a full block. (c) CROSSING CALCULUS: on a divergent orbit (distinct
values, hence finitely many odd points below every threshold), for
every j both crossing counts of 2^j (crossings between consecutive
odd points) are finite and #upward crossings = #downward crossings
+ 1 when the initial odd point is below 2^j (equal otherwise); an
upward crossing never skips: from odd x < 2^j the next odd point is
<= (3x+1)/2 < (3 2^j + 1)/2 < 2^{j+1}, so every upward crossing of
2^j lands in B_j and IS an entry-from-below (U_j = #excursions
below 2^j, an excursion a maximal segment of odd points below 2^j,
the initial one included when the initial odd point is below 2^j);
descents CAN skip blocks. (d) LANDING PARITY RIGIDITY
(mod 3): an entry-from-above x_1 in B_j with drop v >= 2 has odd
predecessor x_0 = (2^v x_1 - 1)/3, which requires
2^v x_1 == 1 (mod 3), i.e. (-1)^v x_1 == 1 (mod 3): x_1 == 1
(mod 3) admits only EVEN drops v and x_1 == 2 (mod 3) only ODD
drops (x_1 == 0 (mod 3) is never a landing; multiples of 3 occur
only as the initial odd point, at most once, by L325(b)). Half of
all (landing residue, drop parity) pairs are arithmetically
impossible. (e) CONDITIONAL HOVER KILL (exact exponent gap): if a
divergent orbit's hover runs (L329(e)) satisfy the sub-capacity
dwell cap dwell <= 2^{beta j} in B_j for all j >= some j_1, with
any fixed beta < 18/25, then the hover mass of the blocks j >= j_1
is at most
sum_{j >= j_1} 6 2^{(7/25)(j+1)} 2^{beta j} 2^{-j} < infinity
(exponent 7/25 + beta - 1 < 0; e.g. beta = 7/10 is certified by
7/25 + 7/10 = 49/50 < 1), the finitely many blocks j < j_1
contribute finitely, and so the total hover mass
sum_{hover runs} dwell 2^{-j} is finite. No such cap is proved
WITHIN THIS CLAIM; L329(f) shows it cannot come from word
combinatorics alone.
[map: T; odd points in Syracuse form; runs, dwell, and hover runs
per L329's setting]

Rendering notes:

* Setting. Odd points, runs and dwell are L329's: the odd points of the orbit of
  `x₀` are `synSeq x₀ k`, a `j`-run is named by its entry index (`IsRunEntry`),
  `B_j` is `block j`, `vexp` is `v_2(3x+1)`, `syracuse` is Core's Syracuse map.
  L329's `Lstar` and `runsGE x₀ j L` (runs of dwell at least `L`) give the hover
  runs of (e): the `j`-runs of dwell at least `L*(j)`. "Positive orbit" is
  `0 < x₀`; "positive orbit with pairwise distinct values" is L329's
  `DistinctOrbit`; "divergent orbit" is L325's `TOrbitDiverges` (the `T`-orbit
  tends to infinity) with `0 < x₀`, from which the proof derives distinct values.
* (a). Runs are taken over every block index `j ≥ 0` (every odd point lies in
  exactly one run, `j(run) = Nat.log 2` of its points), the reading under which
  the bracket holds for every positive orbit, `B_0` and `B_1` included. Orbits
  are not assumed to leave a block, so the run length `runLen` is the `ℕ∞`
  number of odd points of the run (`encard`), and the run mass `runMass` and the
  reciprocal sum `oddRecipSum` are `ENNReal` sums in `[0, ∞]`; "converges" is
  `≠ ⊤`. For a run that ends, `runLen` is L329's `dwell`. "(1/2) M <= S <= M" is
  `2⁻¹ * runMass ≤ oddRecipSum ≤ runMass`, "the left strict when the run mass is
  finite" is the strict form under `runMass ≠ ⊤`. The reciprocal-sum floor on an
  orbit is L325's `divcloseOddReciprocalSummable x₀` (summability of the
  reciprocals of its odd points, `oddPointNat x₀ k`, which equal `synSeq x₀ k`);
  the "iff" is stated against it.
* (b). `upEntries x₀ j` indexes an entry-from-below by its previous odd point
  `a`: `a + 1` starts a `j`-run (`IsRunEntry x₀ j (a + 1)`) and `a` is below
  `2^j`; `U_j` is its `ncard`, and its finiteness is stated beside the bound.
  The interval claims are real inequalities. The parenthetical "a `v >= 2` step
  from below `2^j` stays below `2^j`" is the first conjunct, for every natural
  `x`. `2^{j-1}/3` is `2 ^ j / 2 / 3` in ℝ. The "about half of a full block" gloss
  is a density remark and is not rendered.
* (c). A crossing is between consecutive odd points: `upCross x₀ j` and
  `downCross x₀ j` are the indices `k` of the crossing step `k -> k + 1`, counted
  by `ncard` (finiteness stated); `excursionStarts x₀ j` is the set of first
  indices of the maximal segments of odd points below `2^j` (an index below
  `2^j` whose predecessor, if any, is at or above `2^j`), so `#excursions` is its
  `ncard`. The two displayed alternatives are the two cases on the initial odd
  point `synSeq x₀ 0`. The never-skip inequalities are stated for every odd
  point below `2^j`. "Every upward crossing lands in `B_j` and is an
  entry-from-below" is the membership conjunct, and "`U_j` = #upward crossings
  = #excursions" is `upEntries x₀ j = upCross x₀ j` with the `ncard` equation.
  "Descents can skip blocks" is rendered as: for every `m` some odd `x₀` whose
  first Syracuse step lowers the block index by at least `m`.
* (d). The entry-from-above is an entry index `a + 1` whose previous odd point
  `a` is at or above `2^{j+1}`, with drop `v = vexp (synSeq x₀ a) ≥ 2`; the
  predecessor formula is `x_0 = (2^v x_1 - 1)/3` in ℝ, the congruences are read
  in `ZMod 3` (`2^v x_1 = 1` and `(-1)^v x_1 = 1`), and "`x_1 == 1` admits only
  even drops, `x_1 == 2` only odd drops, `x_1 == 0` is never a landing" are the
  last three conjuncts. "Multiples of 3 occur only as the initial odd point" is
  `3 ∣ synSeq x₀ k → k = 0` (so at most once). The summary "half of all pairs are
  impossible" is a count of the table and is not rendered.
* (e). The dwell cap is `dwell <= 2^{beta j}` (real power) for every hover run
  of every block `j ≥ j₁`, with any real `beta < 18/25`. `hoverMass x₀ j` is the
  block-`j` hover mass `2^{-j} sum dwell` over `runsGE x₀ j (Lstar j)` (a finite
  set; finiteness stated), and `hoverBound β j` is the displayed term
  `6 2^{(7/25)(j+1)} 2^{beta j} 2^{-j}`. The conclusion states: the series over
  `j ≥ j₁` of the terms is summable and a geometric series with ratio
  `2^{7/25 + beta - 1} < 1`; each block `j ≥ j₁` satisfies the bound; the tail
  mass `sum_{j >= j₁}` is at most the series; and the total hover mass over all
  blocks (the finitely many `j < j₁` included, with the exceptional blocks `B_0`,
  `B_1`) is finite, i.e. `hoverMass x₀` is summable over `j`. The certificate
  `7/25 + 7/10 = 49/50 < 1` is the last conjunct. The fence ("no such cap is
  proved within this claim", L329(f)) is a statement about what the claim does
  not assert and is not rendered.
-/
import Mathlib
import Collatz.Core
import Collatz.G2Divergence.L325_DivcloseEquivalencePackage.AnalyticEquivalences
import Collatz.G2Divergence.L329_InblockDwellRigidity.Statement

namespace Collatz.L330

open Collatz.L329

/-! The setting: runs over all blocks, run mass, crossings -/

/-- The number of odd points of the `j`-run entered at `a`: the odd points
`a, a+1, ...` up to the first one outside `B_j`; infinite when the orbit
never leaves `B_j`. -/
noncomputable def runLen (x₀ j a : ℕ) : ℕ∞ :=
  {k : ℕ | a ≤ k ∧ ∀ i : ℕ, a ≤ i → i ≤ k → synSeq x₀ i ∈ block j}.encard

/-- The run mass `sum_runs dwell(run) 2^{-j(run)}` of the orbit of `x₀`, over
all runs (`j(run) = floor(log2 x)` of the run's odd points), in `[0, ∞]`. -/
noncomputable def runMass (x₀ : ℕ) : ENNReal :=
  ∑' r : {a : ℕ // IsRunEntry x₀ (Nat.log 2 (synSeq x₀ a)) a},
    (runLen x₀ (Nat.log 2 (synSeq x₀ r.1)) r.1 : ENNReal) *
      ((2 : ENNReal) ^ Nat.log 2 (synSeq x₀ r.1))⁻¹

/-- The reciprocal sum `sum_{odd points} 1/x` of the orbit of `x₀`, in
`[0, ∞]`. -/
noncomputable def oddRecipSum (x₀ : ℕ) : ENNReal :=
  ∑' k : ℕ, ((synSeq x₀ k : ℕ) : ENNReal)⁻¹

/-- The indices `a` whose next odd point `a + 1` is an entry-from-below into
`B_j`: it starts a `j`-run and its previous odd point `a` is below `2^j`. -/
def upEntries (x₀ j : ℕ) : Set ℕ :=
  {a | IsRunEntry x₀ j (a + 1) ∧ synSeq x₀ a < 2 ^ j}

/-- The upward crossings of `2^j`: indices `k` with the odd point `k` below
`2^j` and the next odd point at or above it. -/
def upCross (x₀ j : ℕ) : Set ℕ :=
  {k | synSeq x₀ k < 2 ^ j ∧ 2 ^ j ≤ synSeq x₀ (k + 1)}

/-- The downward crossings of `2^j`. -/
def downCross (x₀ j : ℕ) : Set ℕ :=
  {k | 2 ^ j ≤ synSeq x₀ k ∧ synSeq x₀ (k + 1) < 2 ^ j}

/-- The first indices of the excursions below `2^j` (maximal segments of odd
points below `2^j`, the initial one included). -/
def excursionStarts (x₀ j : ℕ) : Set ℕ :=
  {k | synSeq x₀ k < 2 ^ j ∧ (0 < k → 2 ^ j ≤ synSeq x₀ (k - 1))}

/-- The hover mass of block `B_j`: `2^{-j}` times the total dwell of its
hover runs (the `j`-runs with dwell at least `L*(j)`). -/
noncomputable def hoverMass (x₀ j : ℕ) : ℝ :=
  (∑ᶠ a ∈ runsGE x₀ j (Lstar j), (dwell x₀ j a : ℝ)) / 2 ^ j

/-- The block-`j` term `6 2^{(7/25)(j+1)} 2^{beta j} 2^{-j}` of the hover
mass bound. -/
noncomputable def hoverBound (β : ℝ) (j : ℕ) : ℝ :=
  6 * (2 : ℝ) ^ ((7 / 25 : ℝ) * ((j : ℝ) + 1)) * (2 : ℝ) ^ (β * (j : ℝ)) / 2 ^ j

/-! The five parts -/

/-- (a) RUN-MASS IDENTITY. -/
def runMassIdentity : Prop :=
  ∀ x₀ : ℕ, 0 < x₀ →
    2⁻¹ * runMass x₀ ≤ oddRecipSum x₀ ∧ oddRecipSum x₀ ≤ runMass x₀ ∧
    (runMass x₀ ≠ ⊤ → 2⁻¹ * runMass x₀ < oddRecipSum x₀) ∧
    (divcloseOddReciprocalSummable x₀ ↔ runMass x₀ ≠ ⊤)

/-- (b) UP-ENTRY LEMMA and the supply cap. -/
def upEntryLemma : Prop :=
  (∀ j x : ℕ, Odd x → x < 2 ^ j → 2 ≤ vexp x → syracuse x < 2 ^ j) ∧
  (∀ x₀ : ℕ, 0 < x₀ → ∀ j a : ℕ, IsRunEntry x₀ j (a + 1) → synSeq x₀ a < 2 ^ j →
      vexp (synSeq x₀ a) = 1 ∧
      ((2 : ℝ) ^ (j + 1) - 1) / 3 ≤ (synSeq x₀ a : ℝ) ∧ (synSeq x₀ a : ℝ) < 2 ^ j ∧
      (2 : ℝ) ^ j ≤ (synSeq x₀ (a + 1) : ℝ) ∧
      (synSeq x₀ (a + 1) : ℝ) < (3 * 2 ^ j + 1) / 2) ∧
  (∀ x₀ : ℕ, DistinctOrbit x₀ → ∀ j : ℕ,
      (upEntries x₀ j).Finite ∧ ((upEntries x₀ j).ncard : ℝ) ≤ 2 ^ j / 2 / 3 + 4)

/-- (c) CROSSING CALCULUS. -/
def crossingCalculus : Prop :=
  (∀ x₀ : ℕ, 0 < x₀ → TOrbitDiverges x₀ → ∀ j : ℕ,
      (upCross x₀ j).Finite ∧ (downCross x₀ j).Finite ∧
      (synSeq x₀ 0 < 2 ^ j → (upCross x₀ j).ncard = (downCross x₀ j).ncard + 1) ∧
      (2 ^ j ≤ synSeq x₀ 0 → (upCross x₀ j).ncard = (downCross x₀ j).ncard) ∧
      (∀ k : ℕ, synSeq x₀ k < 2 ^ j →
        (synSeq x₀ (k + 1) : ℝ) ≤ (3 * (synSeq x₀ k : ℝ) + 1) / 2 ∧
        (3 * (synSeq x₀ k : ℝ) + 1) / 2 < (3 * 2 ^ j + 1) / 2 ∧
        ((3 : ℝ) * 2 ^ j + 1) / 2 < 2 ^ (j + 1)) ∧
      (∀ k ∈ upCross x₀ j,
        synSeq x₀ (k + 1) ∈ block j ∧ IsRunEntry x₀ j (k + 1) ∧ synSeq x₀ k < 2 ^ j) ∧
      upEntries x₀ j = upCross x₀ j ∧
      (excursionStarts x₀ j).Finite ∧
      (upEntries x₀ j).ncard = (excursionStarts x₀ j).ncard) ∧
  (∀ m : ℕ, ∃ x₀ : ℕ, Odd x₀ ∧ Nat.log 2 (synSeq x₀ 1) + m ≤ Nat.log 2 (synSeq x₀ 0))

/-- (d) LANDING PARITY RIGIDITY (mod 3). -/
def landingParity : Prop :=
  (∀ x₀ : ℕ, 0 < x₀ → ∀ j a : ℕ, IsRunEntry x₀ j (a + 1) → 2 ^ (j + 1) ≤ synSeq x₀ a →
      2 ≤ vexp (synSeq x₀ a) →
      (synSeq x₀ a : ℝ) = (2 ^ vexp (synSeq x₀ a) * (synSeq x₀ (a + 1) : ℝ) - 1) / 3 ∧
      (2 : ZMod 3) ^ vexp (synSeq x₀ a) * ((synSeq x₀ (a + 1) : ℕ) : ZMod 3) = 1 ∧
      (-1 : ZMod 3) ^ vexp (synSeq x₀ a) * ((synSeq x₀ (a + 1) : ℕ) : ZMod 3) = 1 ∧
      (synSeq x₀ (a + 1) % 3 = 1 → Even (vexp (synSeq x₀ a))) ∧
      (synSeq x₀ (a + 1) % 3 = 2 → Odd (vexp (synSeq x₀ a))) ∧
      synSeq x₀ (a + 1) % 3 ≠ 0) ∧
  (∀ x₀ : ℕ, 0 < x₀ → ∀ k : ℕ, 3 ∣ synSeq x₀ k → k = 0)

/-- (e) CONDITIONAL HOVER KILL. -/
def hoverKill : Prop :=
  ∀ x₀ : ℕ, 0 < x₀ → TOrbitDiverges x₀ → ∀ β : ℝ, β < 18 / 25 → ∀ j₁ : ℕ,
    (∀ j : ℕ, j₁ ≤ j → ∀ a : ℕ, IsRunEntry x₀ j a → Lstar j ≤ dwell x₀ j a →
      (dwell x₀ j a : ℝ) ≤ (2 : ℝ) ^ (β * (j : ℝ))) →
    (∀ j : ℕ, (runsGE x₀ j (Lstar j)).Finite) ∧
    (∀ j : ℕ, hoverBound β j =
      6 * (2 : ℝ) ^ (7 / 25 : ℝ) * ((2 : ℝ) ^ (7 / 25 + β - 1 : ℝ)) ^ j) ∧
    (2 : ℝ) ^ (7 / 25 + β - 1 : ℝ) < 1 ∧
    Summable (fun i : ℕ => hoverBound β (j₁ + i)) ∧
    (∀ j : ℕ, j₁ ≤ j → hoverMass x₀ j ≤ hoverBound β j) ∧
    ∑' i : ℕ, hoverMass x₀ (j₁ + i) ≤ ∑' i : ℕ, hoverBound β (j₁ + i) ∧
    Summable (hoverMass x₀) ∧
    ((7 / 25 : ℝ) + 7 / 10 = 49 / 50 ∧ (49 / 50 : ℝ) < 1)

/-- The full claim: parts (a) to (e). -/
def statement : Prop :=
  runMassIdentity ∧ upEntryLemma ∧ crossingCalculus ∧ landingParity ∧ hoverKill

end Collatz.L330
