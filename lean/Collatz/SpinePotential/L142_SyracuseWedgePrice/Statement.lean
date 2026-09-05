/-
Collatz/SpinePotential/L142_SyracuseWedgePrice/Statement.lean -- the
statement of claim L142 (Syracuse wedge price + 5x+1 reversal).

Wiki claim: collatz/theory/spine_potential/L142_syracuse_wedge_price.
Statement field, clauses (i)-(iv): with
Syr(x) = (a x + b)/2^{v(x)} on odd x and Collatz (a, b) = (3, 1),
a span is a window of p >= 1 consecutive Syracuse blocks of a
positive orbit with values x_0, ..., x_p and total halvings
e = v_0 + ... + v_{p-1}; non-descending means x_p >= x_0; off-base
means x_j >= 3 for all j < p. Then: (i) CLEARED SPAN IDENTITY:
2^e x_p prod_{j<p} x_j = x_0 prod_{j<p} (a x_j + b), exactly and in
integers, over any span of any (a, b) block map. (ii) QUARTER-BIT
DEFICIT, (a, b) = (3, 1): every off-base non-descending span
satisfies 4e <= 7p - 1; contrapositive: an off-base span with
e >= 2p descends strictly. (iii) 5x+1 REVERSAL, (a, b) = (5, 1):
every span with e <= 2p grows geometrically (4^p x_p > 5^p x_0);
off-base non-descending spans admit halvings up to 2e <= 5p - 1; and
the believed-divergent 5x+1 orbit of 7 realizes an above-natural
non-descending span with all values >= 3. (iv) COMPOSITION WITH THE
EPISODE BUDGET: on any off-base non-descending (3, 1) span
containing block-disjoint completed episodes with entry depths d_i
and exit residuals r_i in the sense of L112 (iv),
sum_i (d_i - r_i) <= e <= (7p - 1)/4. [map: Syr, 5n+1 mirror
in-statement]

Rendering notes:

* A span is rendered by its block data: all values odd (ℕ-oddness
  forces positivity) with block equations `2^(v j)·x_{j+1} = a·x_j + b`.
  Oddness of `x_{j+1}` pins each `v j` as the EXACT 2-adic valuation
  of `a·x_j + b`, so spans are exactly windows of `p` consecutive
  Syracuse blocks; the fidelity file proves this pinning and the
  bridge identifying `IsSpan 3 1` windows with windows of the core
  `syracuse` orbits (and exhibits the (5, 1) block map as
  `oddPart (5x + 1)`). The prose's `x_j` is `x ⟨j⟩`, 0-indexed.
* The page's "any (a, b) block map" in (i) is rendered at ℤ type:
  `IsSpanZ` carries the same block data with the pair and the values
  in ℤ, and `spanIdentityZ` states the cleared identity there --
  covering maps like (3, -1), which ℕ cannot express. The ℕ part
  `spanIdentity` stays alongside as the positive-orbit form the
  (ii)/(iii) machinery consumes; the fidelity file proves it is an
  instance of the ℤ part (narrowing bridge). Over ℤ, oddness still
  pins each `v j` as the exact 2-adic valuation -- oddness forces
  nonzeroness, pinned in the fidelity file -- but does NOT force
  positivity: (ii)/(iii) remain ℕ-typed on purpose, and the fidelity
  file exhibits the negative `(3, 1)` span at head -3 on which the
  (ii) display fails (the page's positivity fence).
* Clause (iv) consumes L112 (iv) through its LEDGER interface,
  exactly as the page's conventions prescribe ("episode entry depths
  and exit residuals are those of L112's ledger, booked for episodes
  completed inside the span"): a completed episode occupies a
  contiguous block range `[lo, hi)` of the span, consumes exactly its
  own blocks' halvings, enters at depth `d ≥ 2`, and exits either by
  divergence (residual `r = 0` with `consumed ≥ d` -- L112 (i)'s
  exact ledger `consumed = d + (A - B)^+`) or at a tie (residual
  `1 ≤ r ≤ H_max = 5` with `consumed = d - r` exactly -- L112's
  tie-exit accounting, stated ℕ-safely as `d = consumed + r`).
  Episodes are block-disjoint. The germ machinery itself (channels,
  lock-in, depths as 2-adic distances to negative periodic points) is
  L112 content and deliberately NOT rendered here; L112 carries no
  Lean declaration in this tree.
* The page's `p ≥ 1` is carried as an explicit hypothesis on the
  parts that need it ((i) also holds at `p = 0`, a documented
  harmless widening).
* The deficit and ceiling appear in the ℕ-safe forms `4e + 1 ≤ 7p`
  and `2e + 1 ≤ 5p` (the page displays `4e ≤ 7p − 1`, `2e ≤ 5p − 1`;
  the fidelity file pins the subtraction forms). The (iv) chain
  `∑ (dᵢ − rᵢ) ≤ e ≤ (7p − 1)/4` appears as `∑ (dᵢ − rᵢ) ≤ e`
  conjoined with the (ii) cap `4e + 1 ≤ 7p`; the fidelity file pins
  the page's composed division display `∑ (dᵢ − rᵢ) ≤ (7p − 1)/4`.
-/
import Collatz.Core
import Mathlib.Algebra.BigOperators.Fin

namespace Collatz.L142

/-- A **span** of the `(a, b)` block map: values `x 0, …, x p` all
odd (ℕ-oddness forces positivity) with block equations
`2^(v j) · x (j+1) = a · x j + b`. Oddness of `x (j+1)` pins `v j` as
the exact 2-adic valuation of `a · x j + b`, so spans are exactly
windows of `p` consecutive Syracuse blocks. -/
def IsSpan (a b : ℕ) {p : ℕ} (x : Fin (p + 1) → ℕ) (v : Fin p → ℕ) : Prop :=
  (∀ i, Odd (x i)) ∧ ∀ j : Fin p, 2 ^ v j * x j.succ = a * x j.castSucc + b

/-- A **ℤ-typed span** of the `(a, b)` block map: the same block data
as `IsSpan` with the pair and the values at ℤ type -- the page's "any
(a, b) block map" in (i), covering maps like `(3, -1)`. ℤ-oddness
forces nonzeroness (so `v j` is still pinned as the exact 2-adic
valuation of `a·x_j + b` -- see the fidelity file) but NOT positivity;
(ii)/(iii) stay on the ℕ-typed `IsSpan` for exactly that reason. -/
def IsSpanZ (a b : ℤ) {p : ℕ} (x : Fin (p + 1) → ℤ) (v : Fin p → ℕ) : Prop :=
  (∀ i, Odd (x i)) ∧ ∀ j : Fin p, 2 ^ v j * x j.succ = a * x j.castSucc + b

/-- The **total halvings** `e = v_0 + … + v_{p-1}` of a span. -/
def spanHalvings {p : ℕ} (v : Fin p → ℕ) : ℕ :=
  ∑ j, v j

/-- **Off-base**: `x_j ≥ 3` for all `j < p` -- the last value `x_p`
is exempt, exactly as the page defines ("no block of the span starts
at the base value 1"; odd positive values are 1 or ≥ 3). -/
def OffBase {p : ℕ} (x : Fin (p + 1) → ℕ) : Prop :=
  ∀ j : Fin (p + 1), (j : ℕ) < p → 3 ≤ x j

/-- **Non-descending**: `x_p ≥ x_0`. -/
def NonDescending {p : ℕ} (x : Fin (p + 1) → ℕ) : Prop :=
  x 0 ≤ x (Fin.last p)

/-! ### The L112 (iv) episode-ledger vocabulary (for clause (iv))

An episode is a germ-shadow ride of L112; clause (iv) consumes it
through the LEDGER interface only ("entry depths and exit residuals
are those of L112's ledger"): the episode's block range inside the
span, the halvings those blocks consume, the entry depth, and the
exit-residual dichotomy of L112 (i)/(iv). -/

/-- The **blocks** of an episode: the contiguous block range
`[lo, hi)` of a `p`-block span. -/
def episodeBlocks (p lo hi : ℕ) : Finset (Fin p) :=
  Finset.univ.filter fun j => lo ≤ (j : ℕ) ∧ (j : ℕ) < hi

/-- The **halvings consumed** by an episode: the sum of its own
blocks' valuations ("consumed_i counts only halvings of the episode's
own blocks"). -/
def episodeConsumed {p : ℕ} (v : Fin p → ℕ) (lo hi : ℕ) : ℕ :=
  ∑ j ∈ episodeBlocks p lo hi, v j

/-- A **completed episode** in the sense of L112 (iv), by its ledger:
block range `[lo, hi)` inside the span, entry depth `d ≥ 2`, and the
exit dichotomy -- a DIVERGENCE exit books residual `r = 0` with
`consumed ≥ d` (L112 (i): consumed = d + (A - B)^+ ≥ d), a TIE exit
books residual `1 ≤ r ≤ H_max = 5` with `consumed = d - r` exactly
(L112's tie-exit accounting; ℕ-safe as `d = consumed + r`). -/
def IsCompletedEpisode {p : ℕ} (v : Fin p → ℕ) (lo hi d r : ℕ) : Prop :=
  lo ≤ hi ∧ hi ≤ p ∧ 2 ≤ d ∧
    ((r = 0 ∧ d ≤ episodeConsumed v lo hi) ∨
      (1 ≤ r ∧ r ≤ 5 ∧ d = episodeConsumed v lo hi + r))

/-- **Block-disjointness** of a family of episode block ranges: the
ranges `[lo i, hi i)` are pairwise disjoint. -/
def BlockDisjoint {m : ℕ} (lo hi : Fin m → ℕ) : Prop :=
  ∀ i i' : Fin m, i ≠ i' → hi i ≤ lo i' ∨ hi i' ≤ lo i

/-! ### The named statement parts -/

/-- **(i) Cleared span identity**: over any span of any `(a, b)`
block map, exactly and in integers,
`2^e · x_p · Π_{j<p} x_j = x_0 · Π_{j<p} (a·x_j + b)`. -/
def spanIdentity : Prop :=
  ∀ (a b p : ℕ) (x : Fin (p + 1) → ℕ) (v : Fin p → ℕ),
    IsSpan a b x v →
      2 ^ spanHalvings v * x (Fin.last p) * ∏ j : Fin p, x j.castSucc
        = x 0 * ∏ j : Fin p, (a * x j.castSucc + b)

/-- **(i) Cleared span identity, ℤ-typed block-map pair**: the same
identity over any span of any `(a, b)` block map with `a b : ℤ` --
the page's full map-generic (i), covering `(3, -1)` and negative
values; the ℕ part above is its positive-orbit instance (narrowing
bridge in the fidelity file). -/
def spanIdentityZ : Prop :=
  ∀ (a b : ℤ) (p : ℕ) (x : Fin (p + 1) → ℤ) (v : Fin p → ℕ),
    IsSpanZ a b x v →
      2 ^ spanHalvings v * x (Fin.last p) * ∏ j : Fin p, x j.castSucc
        = x 0 * ∏ j : Fin p, (a * x j.castSucc + b)

/-- **(ii) Quarter-bit deficit, `(a, b) = (3, 1)`**: every off-base
non-descending span satisfies `4e + 1 ≤ 7p` (the page's
`4e ≤ 7p − 1`). -/
def wedgeDeficit : Prop :=
  ∀ (p : ℕ) (x : Fin (p + 1) → ℕ) (v : Fin p → ℕ),
    1 ≤ p → IsSpan 3 1 x v → OffBase x → NonDescending x →
      4 * spanHalvings v + 1 ≤ 7 * p

/-- **(ii) contrapositive**: an off-base `(3, 1)` span at or above
the natural halving rate (`e ≥ 2p`) descends STRICTLY (`x_p < x_0`)
-- natural-rate halving forces descent, and on off-base spans
`e ≥ 2p` never coexists with `x_p ≥ x_0`. -/
def naturalRateDescends : Prop :=
  ∀ (p : ℕ) (x : Fin (p + 1) → ℕ) (v : Fin p → ℕ),
    1 ≤ p → IsSpan 3 1 x v → OffBase x → 2 * p ≤ spanHalvings v →
      x (Fin.last p) < x 0

/-- **(iii) 5x+1 reversal, growth**: every `(5, 1)` span with
`e ≤ 2p` grows geometrically -- `4^p · x_p > 5^p · x_0` (in
particular `x_p > x_0`: descent on 5x+1 REQUIRES above-natural
halving). No off-base or non-descending hypothesis. -/
def fiveGrowth : Prop :=
  ∀ (p : ℕ) (x : Fin (p + 1) → ℕ) (v : Fin p → ℕ),
    1 ≤ p → IsSpan 5 1 x v → spanHalvings v ≤ 2 * p →
      5 ^ p * x 0 < 4 ^ p * x (Fin.last p)

/-- **(iii) 5x+1 reversal, ceiling**: off-base non-descending
`(5, 1)` spans admit halvings up to `2e + 1 ≤ 5p` (the page's
`2e ≤ 5p − 1`) -- 5/2 bits per step, strictly ABOVE the 2-bit line:
no deficit is forced on `(5, 1)`, so the (ii) mechanism is
6-specific. -/
def fiveCeiling : Prop :=
  ∀ (p : ℕ) (x : Fin (p + 1) → ℕ) (v : Fin p → ℕ),
    1 ≤ p → IsSpan 5 1 x v → OffBase x → NonDescending x →
      2 * spanHalvings v + 1 ≤ 5 * p

/-- **(iii) 5x+1 reversal, the orbit-of-7 realization**: a `(5, 1)`
span from 7 reaches a head on which an above-natural (`e ≥ 2r + 1`)
non-descending span with all values ≥ 3 sits -- the configuration
the deficit forbids on `(3, 1)` is INHABITED on `(5, 1)`. -/
def fiveOrbitWitness : Prop :=
  ∃ (q : ℕ) (y : Fin (q + 1) → ℕ) (w : Fin q → ℕ),
    IsSpan 5 1 y w ∧ y 0 = 7 ∧
      ∃ (r : ℕ) (z : Fin (r + 1) → ℕ) (u : Fin r → ℕ),
        IsSpan 5 1 z u ∧ z 0 = y (Fin.last q) ∧
          2 * r + 1 ≤ spanHalvings u ∧ NonDescending z ∧
          ∀ i, 3 ≤ z i

/-- **(iv) Composition with the episode budget**: on any off-base
non-descending `(3, 1)` span containing block-disjoint completed
episodes with entry depths `d i` and exit residuals `r i` in the
sense of L112 (iv), the total charge is capped by the total halvings,
`∑ᵢ (dᵢ − rᵢ) ≤ e`, and hence by `(7p − 1)/4` through the (ii) cap
(conjoined here in its ℕ-safe form `4e + 1 ≤ 7p`; the fidelity file
pins the composed division display). -/
def episodeBudgetComposition : Prop :=
  ∀ (p : ℕ) (x : Fin (p + 1) → ℕ) (v : Fin p → ℕ),
    1 ≤ p → IsSpan 3 1 x v → OffBase x → NonDescending x →
      ∀ (m : ℕ) (lo hi d r : Fin m → ℕ),
        (∀ i, IsCompletedEpisode v (lo i) (hi i) (d i) (r i)) →
          BlockDisjoint lo hi →
            (∑ i, (d i - r i)) ≤ spanHalvings v ∧
              4 * spanHalvings v + 1 ≤ 7 * p

/-- **L142 (Syracuse wedge price + 5x+1 reversal)**: the cleared span
identity (i) in its ℕ and ℤ-typed forms, the quarter-bit deficit with
its forced-descent contrapositive (ii), the 5x+1 reversal -- growth,
ceiling, and the orbit-of-7 witness (iii) -- and the episode-budget
composition (iv). -/
def statement : Prop :=
  spanIdentity ∧ spanIdentityZ ∧ wedgeDeficit ∧ naturalRateDescends ∧
    fiveGrowth ∧ fiveCeiling ∧ fiveOrbitWitness ∧ episodeBudgetComposition

end Collatz.L142
