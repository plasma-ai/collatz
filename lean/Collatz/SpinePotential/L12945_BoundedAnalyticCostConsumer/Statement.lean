/-
Collatz/SpinePotential/L12945_BoundedAnalyticCostConsumer/Statement.lean --
the statement of claim L12945 (bounded analytic source cost forces
rationality).

Wiki claim: wiki/theory/spine_potential/paid_excursion/L12945_bounded_analytic_cost_consumer.
Statement field: Assume one fixed positive integer source m has sigma(m)=infinity. Fix r>1/16.
For finite integer c with sum_j c_j 3^O_j g_(i+j)=0 for i<h and nonzero
actual source S=sum_j c_j X_j, put B_r(c)=sum_j |c_j|3^O_j r^j/|S|.
If such relations at unbounded h have B_r(c) bounded by one finite constant,
then sum g_n z^n is rational, contrary to survivor nonrationality. Therefore
the infimum of B_r over all finite widths tends to infinity on any
hypothetical positive coefficient survivor. No upper supplier is asserted.

Rendering notes:

* The sequences `sigma`, `X_n = blockX m n`, `O_n = blockO m n` and
  `g_n = seriesG m n` are those of claim L11424
  (`Collatz.L11424`), whose statement fixes them from the shortcut map
  `collatzT`; "one fixed positive integer source m with
  sigma(m)=infinity" is the universally quantified `m` with `0 < m`
  and `sigma m = ⊤`, and "r>1/16" is the universally quantified real
  `r` with `1/16 < r`.
* A "finite integer c" of width `K+1` is a function `c : ℕ → ℤ` of
  which only the entries `c j` with `j ≤ K` are read (sums run over
  `Finset.range (K + 1)`); all finite widths `K` are allowed, so no
  width bound is imposed.
* `IsCarryRelation m h K c` is the relation
  `sum_j c_j 3^(O_j) g_(i+j) = 0` for every `i < h`, read in ℚ.
  `actualSource m K c` is `S = sum_j c_j X_j` in ℚ. A relation is
  admissible (`IsAdmissible`) when it is a relation at height `h` with
  `S ≠ 0`.
* `analyticCost m r K c` is `B_r(c) = (sum_j |c_j| 3^(O_j) r^j) / |S|`
  in ℝ.
* "such relations at unbounded h have B_r(c) bounded by one finite
  constant" is: there is a real `C` such that the set of heights `h`
  admitting an admissible relation with `B_r(c) ≤ C` is infinite
  (unbounded in ℕ). The conclusion "sum g_n z^n is rational" is
  `IsRationalSeries (PowerSeries.mk (seriesG m))` of claim L11424.
* "the infimum of B_r over all finite widths tends to infinity" is
  read as the tendsto of the height-`h` infimum `costInfimum m r h` of
  `B_r(c)` over all widths `K` and all admissible relations `c` at
  height `h`, to `⊤` as `h → ∞`. The infimum is taken in `ℝ≥0∞`
  (with `B_r(c)` as `ENNReal.ofReal (B_r(c))`; `B_r ≥ 0`), so that
  the infimum over an empty family of admissible relations is `⊤`,
  the value the card's "infimum tends to infinity" gives when no
  relation exists at that height.
* The statement is the conjunction, for every such `m` and `r`, of
  the two assertions: the implication "bounded cost at unbounded
  heights ⇒ rational", and the divergence of the infimum. "No upper
  supplier is asserted" makes no assertion. The phrase "contrary to
  survivor nonrationality" refers to the nonrationality theorem of
  claim L11424, which is not part of this statement.
-/
import Mathlib.Topology.Instances.ENNReal.Lemmas
import Collatz.SpinePotential.L11424_NonrationalNormalizedSurvivor.Statement

namespace Collatz.L12945

open Collatz.L11424 Filter Topology

/-- `c` kills the first `h` carry rows at width `K + 1`:
`sum_j c_j 3^(O_j) g_(i+j) = 0` for every `i < h`. -/
def IsCarryRelation (m h K : ℕ) (c : ℕ → ℤ) : Prop :=
  ∀ i < h, ∑ j ∈ Finset.range (K + 1),
    (c j : ℚ) * 3 ^ blockO m j * seriesG m (i + j) = 0

/-- The actual source `S = sum_j c_j X_j`. -/
def actualSource (m K : ℕ) (c : ℕ → ℤ) : ℚ :=
  ∑ j ∈ Finset.range (K + 1), (c j : ℚ) * blockX m j

/-- A relation at height `h` with nonzero actual source. -/
def IsAdmissible (m h K : ℕ) (c : ℕ → ℤ) : Prop :=
  IsCarryRelation m h K c ∧ actualSource m K c ≠ 0

/-- The analytic source cost
`B_r(c) = (sum_j |c_j| 3^(O_j) r^j) / |S|`. -/
noncomputable def analyticCost (m : ℕ) (r : ℝ) (K : ℕ) (c : ℕ → ℤ) : ℝ :=
  (∑ j ∈ Finset.range (K + 1), |(c j : ℝ)| * 3 ^ blockO m j * r ^ j) /
    |(actualSource m K c : ℝ)|

/-- The infimum of `B_r` over all widths and all admissible relations at
height `h`, in `ℝ≥0∞` (so `⊤` when there is none). -/
noncomputable def costInfimum (m : ℕ) (r : ℝ) (h : ℕ) : ENNReal :=
  ⨅ (K : ℕ) (c : ℕ → ℤ) (_ : IsAdmissible m h K c),
    ENNReal.ofReal (analyticCost m r K c)

/-- The full claim: for a positive integer `m` with `sigma(m) = ∞` and
`r > 1/16`, bounded analytic cost at unbounded heights forces
`sum g_n z^n` to be rational, and the infimum of the cost over all
widths tends to infinity with the height. -/
def statement : Prop :=
  ∀ m : ℕ, 0 < m → sigma m = ⊤ → ∀ r : ℝ, 1 / 16 < r →
    ((∃ C : ℝ, {h : ℕ | ∃ (K : ℕ) (c : ℕ → ℤ),
        IsAdmissible m h K c ∧ analyticCost m r K c ≤ C}.Infinite) →
      IsRationalSeries (PowerSeries.mk (seriesG m))) ∧
    Tendsto (costInfimum m r) atTop (𝓝 ⊤)

end Collatz.L12945
