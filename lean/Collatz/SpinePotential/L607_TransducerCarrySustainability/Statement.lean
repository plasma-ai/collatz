/-
Collatz/SpinePotential/L607_TransducerCarrySustainability/Statement.lean --
the statement of claim L607 (carry sustainability on the base-3/2
halving machine).

Wiki claim: wiki/theory/spine_potential/L607_transducer_carry_sustainability.
Statement field: on the base-3/2 halving machine (canonical AFS tape,
LSD first), along a positive shortcut orbit, exactly
`ell(x_t) = ell(x_0) + O(t) - sum_{i <= E(t)} delta_i` with
`delta_i = len ⟨c_i⟩` the doubling terminal carry's length; with the
scale bound `log_r(x) - log_r 2 <= ell(x) <= log_r(x) + 1` the orbit
diverges (kernel sense) iff the deficit `Delta(t)` tends to infinity;
L527 is EQUIVALENT to: no positive orbit has both H1 in L577(E)'s
TENDING form and `Delta -> infinity`; on every divergent orbit the
mean offset tends to `log_r 2` (the terminal cycle's `A_N -> 1`
witnesses necessity); consecutive-halving offsets `1,1` occur exactly
at `4 -> 2 -> 1`; across odd steps the `11`-ban binds once the second
output has length at least four (the terminal cycle witnesses the
fence); and the realized-side laws of derivation sections D1-D6,
N1-N21.1 hold, each at its stated fence and rung. [map: T]

Rendering notes:

* The vocabulary (`afsDigits`, `afsLen`, `afsClassStart`, the doubling
  and halving runs, the pass enumeration, the real phase coordinates,
  occupancy counts, boundary sets) is `Machine.lean`, shared with L608
  and L609; its header states every convention and junk value.
* "Diverges (kernel sense)" is `L529.DivergentOrbit`. H1 appears in
  both forms the prose uses: L527's `PdDepthsTendToInfinity` (checkpoint
  depths tend to infinity along pd times) and L577(E)'s anchor
  clearance form `H1AnchorTending` (`Q_r -> infinity` along pd
  anchors, `Q_r = D3(x_{e(r)})`); the restatement is given for each.
* The statement is the conjunction of one named part per derivation
  section (or section group), in the derivation's order. The parts
  render every result the derivation states at proof rung in D1-D6 and
  N1-N21.1: the candidate theorem, lemma and corollary boxes, the exact
  finite statements at their computed scales and heights (D5's `k = 4`
  automaton, D6's `k = 3..8` table, N3's exact relation through height
  300), N14's computed table and `11` clause, and N20.3's unconditional
  inequality. Not rendered, as the derivation labels them evidence or
  conditional: N3's tightness on the evidence corpus, N4's forced block
  density, N5's measured deviation counts, N7 (computational evidence),
  N17.C (finite census), the rate remarks of N14 and N20 and N20.3's
  irrationality-measure clause; and the Sturmian facts N5 cites without
  claiming.
* "Sum = infinity" for a nonnegative real series is `¬ Summable`;
  `liminf/limsup` bands are rendered as eventual two-sided bounds for
  every `ε > 0`; "infinitely often" is `Set.Infinite` or `∃ᶠ`.
* Error scales `eps_H = log_r(1 + 1/n_H)` are used at `H ≥ 1` only
  (`n_0 = 0` is junk, and Lean's `1/0 = 0`).
* Where the prose places an unused hypothesis in an implication (H1 in
  N19's three-arm composition), the binder is kept as `_h1`.
-/
import Collatz.SpinePotential.L607_TransducerCarrySustainability.Machine
import Collatz.SpinePotential.L527_G1TowerKill.Statement
import Mathlib.Topology.Algebra.InfiniteSum.Real
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.NumberTheory.Real.Irrational
import Mathlib.Algebra.Order.Round

namespace Collatz.L607

open Filter

/-! ### D1-D3: growth, scale, the L527 restatement, the block form -/

/-- **D1 (exact growth law).** The doubling run's terminal carry on a
positive value is `1` or `2`, and the doubling run followed by the
carry's own expansion is the canonical doubled tape (C1(G)); the odd
step prepends the forced digit `1` (the append-1 law); hence along a
positive orbit, exactly,
`ell(x_t) = ell(x_0) + O(t) - sum_{i<E(t)} delta_i`. -/
def growthLaw : Prop :=
  (∀ m : ℕ, 1 ≤ m → afsTermCarry m = 1 ∨ afsTermCarry m = 2) ∧
  (∀ m : ℕ, afsDigits (2 * m) =
      (afsDoubleRun 0 (afsDigits m)).1 ++ afsDigits (afsTermCarry m)) ∧
  (∀ x : ℕ, x % 2 = 1 → afsDigits (collatzT x) = 1 :: afsDigits x) ∧
  (∀ n : ℕ, 1 ≤ n → ∀ t : ℕ,
    (afsLen (collatzT^[t] n) : ℤ) =
      afsLen n + afsOddCount n t - afsOffsetSpend n t)

/-- **D2 (scale is height).** C1(10): `r^(m-1) ≤ x ≤ 2 r^m - 2` for
`x > 0`, `m = ell(x)`; its log form (2); tending to infinity is
invariant under `ell`; hence divergence iff the deficit tends to
infinity. -/
def scaleLaw : Prop :=
  (∀ x : ℕ, 1 ≤ x →
    ((3 : ℝ) / 2) ^ (afsLen x - 1) ≤ x ∧ (x : ℝ) ≤ 2 * ((3 : ℝ) / 2) ^ afsLen x - 2) ∧
  (∀ x : ℕ, 1 ≤ x →
    Real.logb (3 / 2) x - Real.logb (3 / 2) 2 ≤ afsLen x ∧
      (afsLen x : ℝ) ≤ Real.logb (3 / 2) x + 1) ∧
  (∀ y : ℕ → ℕ, Tendsto y atTop atTop ↔ Tendsto (fun t => afsLen (y t)) atTop atTop) ∧
  (∀ n : ℕ, 1 ≤ n →
    (L529.DivergentOrbit n ↔ Tendsto (afsDeficit n) atTop atTop))

/-- An **anchor** of the orbit of `n` (L577): a maximal-odd-run start,
`x_r` odd and (`r = 0` or `x_{r-1}` even). -/
def IsAnchor (n r : ℕ) : Prop :=
  collatzT^[r] n % 2 = 1 ∧ (r = 0 ∨ collatzT^[r - 1] n % 2 = 0)

/-- The anchor's even exit `e(r) = r + a_r`, `a_r = v_2(x_r + 1)` its
checkpoint depth (the odd run's length). -/
def anchorExit (n r : ℕ) : ℕ :=
  r + padicValNat 2 (collatzT^[r] n + 1)

/-- The clearance `Q_r = D3(x_{e(r)})` (L577(B)). -/
noncomputable def clearance (n r : ℕ) : ℤ :=
  L527.d3 (collatzT^[anchorExit n r] n)

/-- **H1 in L577(E)'s TENDING form**: `Q_r -> infinity` along pd
anchors -- for every `V`, past some index every pd anchor has
clearance above `V`. -/
def H1AnchorTending (n : ℕ) : Prop :=
  ∀ V : ℤ, ∃ R : ℕ, ∀ r : ℕ, R ≤ r → IsAnchor n r →
    L527.IsPd (collatzT^[r] n) → V < clearance n r

/-- **D3 (the exact L527 restatement).** L527 holds iff no positive
orbit has both H1 (TENDING form) and a terminal-carry deficit tending
to infinity -- with H1 as L527 states it, and as L577(E) restates it
on the anchor stream. An equivalence, never a reduction. -/
def l527Restatement : Prop :=
  (L527.statement ↔ ¬ ∃ n : ℕ, 1 ≤ n ∧ L527.PdDepthsTendToInfinity n ∧
      Tendsto (afsDeficit n) atTop atTop) ∧
  (L527.statement ↔ ¬ ∃ n : ℕ, 1 ≤ n ∧ H1AnchorTending n ∧
      Tendsto (afsDeficit n) atTop atTop)

/-- The time of the `j`-th anchor (0-indexed). -/
noncomputable def anchorTime (n j : ℕ) : ℕ :=
  Nat.nth (IsAnchor n) j

/-- `h_j`: the odd-run length of block `j` (its anchor's depth). -/
noncomputable def blockRun (n j : ℕ) : ℕ :=
  padicValNat 2 (collatzT^[anchorTime n j] n + 1)

/-- `S_j`: the offsets spent by the even passes of block `j`'s gap
(source times in `[anchor_j, anchor_{j+1})`). -/
noncomputable def blockSpend (n j : ℕ) : ℕ :=
  ∑ s ∈ (Finset.Ico (anchorTime n j) (anchorTime n (j + 1))).filter
      (fun s => collatzT^[s] n % 2 = 0),
    afsOffset (collatzT^[s] n)

/-- **D3 (the block form).** On a positive orbit anchors recur; block
`j` is `h_j` odd steps followed by `g_j ≥ 1` even passes up to the next
anchor; at the end of the first `J` blocks
`ell = ell_at_first_anchor + sum_{j<J} (h_j - S_j)` (4); and within a
block the length never drops below the smaller endpoint length, so
endpoint tending is all-time tending. -/
def blockForm : Prop :=
  ∀ n : ℕ, 1 ≤ n →
    {r : ℕ | IsAnchor n r}.Infinite ∧
    (∀ j s : ℕ, anchorTime n j ≤ s → s < anchorTime n (j + 1) →
      (collatzT^[s] n % 2 = 1 ↔ s < anchorTime n j + blockRun n j)) ∧
    (∀ j : ℕ, anchorTime n j + blockRun n j < anchorTime n (j + 1)) ∧
    (∀ J : ℕ, (afsLen (collatzT^[anchorTime n J] n) : ℤ) =
      afsLen (collatzT^[anchorTime n 0] n) +
        ∑ j ∈ Finset.range J, ((blockRun n j : ℤ) - blockSpend n j)) ∧
    (∀ j t : ℕ, anchorTime n j ≤ t → t ≤ anchorTime n (j + 1) →
      min (afsLen (collatzT^[anchorTime n j] n))
          (afsLen (collatzT^[anchorTime n (j + 1)] n)) ≤ afsLen (collatzT^[t] n))

/-! ### D4-D6: the top-window automata -/

/-- The top (most-significant) `k` letters of an LSD-first word. -/
def topWindow (k : ℕ) (w : List ℕ) : List ℕ :=
  w.drop (w.length - k)

/-- `W_k`: the canonical AFS words of length exactly `k`. -/
def canonWindows (k : ℕ) : Set (List ℕ) :=
  {w | ∃ u : ℕ, afsDigits u = w ∧ w.length = k}

/-- The number of terminal (most-significant-end) zeros of a word. -/
def trailingZeros (V : List ℕ) : ℕ :=
  (V.reverse.takeWhile (· = 0)).length

/-- **The freed top-window edge** (D4, display (5)): from window `W`,
some arriving carry `c ∈ {0,1,2}` drives the raw halving run over `W`
to carry `0` with exactly `delta ∈ {1,2}` terminal zeros; deleting them
and refilling `delta` free letters `R` from below gives
`W' = R ++ V[:-delta]`, retained when it is canonical of length `k`. -/
def WindowEdge (k : ℕ) (W : List ℕ) (δ : ℕ) (W' : List ℕ) : Prop :=
  W ∈ canonWindows k ∧ W' ∈ canonWindows k ∧ (δ = 1 ∨ δ = 2) ∧
    ∃ c : ℕ, c ≤ 2 ∧ (afsHalfRun c W).2 = 0 ∧
      trailingZeros (afsHalfRun c W).1 = δ ∧
      ∃ R : List ℕ, R.length = δ ∧ (∀ a ∈ R, a ≤ 2) ∧
        W' = R ++ (afsHalfRun c W).1.take (k - δ)

/-- The edge set of the window automaton at scale `k`, as triples. -/
def windowEdgeSet (k : ℕ) : Set (List ℕ × ℕ × List ℕ) :=
  {e | WindowEdge k e.1 e.2.1 e.2.2}

/-- A path from `q` to `q'` labeled `w` in the scale-`k` automaton. -/
def WindowPath (k : ℕ) (q : List ℕ) (w : List ℕ) (q' : List ℕ) : Prop :=
  ∃ σ : ℕ → List ℕ, σ 0 = q ∧ σ w.length = q' ∧
    ∀ i (h : i < w.length), WindowEdge k (σ i) w[i] (σ (i + 1))

/-- `L_k`: the label language of the scale-`k` automaton, every state
initial and final. -/
def windowLang (k : ℕ) : Set (List ℕ) :=
  {w | ∃ q q' : List ℕ, q ∈ canonWindows k ∧ WindowPath k q w q'}

/-- **D4 (the sound top-window transition law).** Top windows of
canonical tapes are exactly `W_k`; for `k ≥ 3` every realized even pass
whose output has length at least `k` is an edge; odd steps leave the
top window unchanged at length at least `k`; hence every run of passes
whose outputs all have length at least `k` reads a path label. -/
def windowSoundness : Prop :=
  (∀ k u : ℕ, k ≤ afsLen u → topWindow k (afsDigits u) ∈ canonWindows k) ∧
  (∀ k : ℕ, ∀ w ∈ canonWindows k, ∃ u : ℕ, afsLen u = k ∧ topWindow k (afsDigits u) = w) ∧
  (∀ k x : ℕ, 3 ≤ k → x % 2 = 0 → k ≤ afsLen (x / 2) →
    WindowEdge k (topWindow k (afsDigits x)) (afsOffset x) (topWindow k (afsDigits (x / 2)))) ∧
  (∀ k x : ℕ, x % 2 = 1 → k ≤ afsLen x →
    topWindow k (afsDigits (collatzT x)) = topWindow k (afsDigits x)) ∧
  (∀ k n i N : ℕ, 3 ≤ k → 1 ≤ n →
    (∀ j, i ≤ j → j < i + N → k ≤ afsLen (afsPassHalf n j)) →
    afsPassWord n i N ∈ windowLang k)

/-- **D5 (the exact `k = 4` theorem).** `W_4 = {1012, 0212, 2212}`, the
complete edge table, the language is exactly the `11`-free offset
words, terminal carry 1 never recurs at consecutive passes once the
second output has length at least four, and every run of `N` passes
whose later outputs have length at least four spends at least
`floor(3N/2)`. -/
def k4Theorem : Prop :=
  canonWindows 4 = {[1, 0, 1, 2], [0, 2, 1, 2], [2, 2, 1, 2]} ∧
  windowEdgeSet 4 =
    {([1, 0, 1, 2], 2, [1, 0, 1, 2]), ([1, 0, 1, 2], 2, [0, 2, 1, 2]),
     ([1, 0, 1, 2], 2, [2, 2, 1, 2]), ([0, 2, 1, 2], 1, [1, 0, 1, 2]),
     ([0, 2, 1, 2], 2, [1, 0, 1, 2]), ([0, 2, 1, 2], 2, [0, 2, 1, 2]),
     ([0, 2, 1, 2], 2, [2, 2, 1, 2]), ([2, 2, 1, 2], 1, [1, 0, 1, 2])} ∧
  windowLang 4 = {w | IsAfsOffsetWord w ∧ ¬ [1, 1] <:+: w} ∧
  (∀ n i : ℕ, 1 ≤ n → afsPassOffset n i = 1 → afsPassOffset n (i + 1) = 1 →
    afsLen (afsPassHalf n (i + 1)) < 4) ∧
  (∀ n i N : ℕ, 1 ≤ n → (∀ j, i < j → j < i + N → 4 ≤ afsLen (afsPassHalf n j)) →
    3 * N / 2 ≤ ∑ j ∈ Finset.range N, afsPassOffset n (i + j))

/-- The states reached from the full initial set after reading `w`
(the subset construction from all states). -/
def subsetAfter (k : ℕ) (w : List ℕ) : Set (List ℕ) :=
  {q' | ∃ q ∈ canonWindows k, WindowPath k q w q'}

/-- The reachable states of the determinized automaton (subsets reached
from the full initial set over offset words; the empty rejecting sink
included when reached). -/
def reachableSubsets (k : ℕ) : Set (Set (List ℕ)) :=
  {S | ∃ w : List ℕ, IsAfsOffsetWord w ∧ S = subsetAfter k w}

/-- The residual languages `w⁻¹ L` over offset words: their number is
the size of the minimal complete DFA of `L`. -/
def residuals (L : Set (List ℕ)) : Set (Set (List ℕ)) :=
  {R | ∃ w : List ℕ, IsAfsOffsetWord w ∧ R = {v | IsAfsOffsetWord v ∧ w ++ v ∈ L}}

/-- The minimal forbidden factors of `L` through length `m`: offset
words of length `1..m` outside `L` whose proper prefix and suffix of
length one less both lie in `L` (length-one words need only be
outside). -/
def minForbidden (L : Set (List ℕ)) (m : ℕ) : Set (List ℕ) :=
  {w | IsAfsOffsetWord w ∧ 1 ≤ w.length ∧ w.length ≤ m ∧ w ∉ L ∧
    (w.length = 1 ∨ (w.dropLast ∈ L ∧ w.tail ∈ L))}

/-- A nonempty closed walk labeled `w` (a cycle) in the scale-`k`
automaton. -/
def WindowCycle (k : ℕ) (w : List ℕ) : Prop :=
  w ≠ [] ∧ ∃ q : List ℕ, q ∈ canonWindows k ∧ WindowPath k q w q

/-- The mean label `(sum w)/|w|`. -/
noncomputable def meanLabel (w : List ℕ) : ℝ :=
  (w.sum : ℝ) / w.length

/-- **D6 (exact `k = 3..8` refinement and cycle forcing).** The table
of state, edge, reachable-DFA and minimal-DFA counts; the language
chain `L_8 ⊂ L_7 ⊂ L_6 = L_5 = L_4 ⊂ L_3 = {1,2}*` with shortest
separating words `11`, `12121`, `121`; the minimal forbidden factors
through length 12; and at `k = 8` every cycle mean lies in
`[5/3, 7/4]`, both ends attained (`221`, `2221`), so every infinite
path's mean offset is eventually within any `ε` of the band. -/
def automataTable : Prop :=
  ((canonWindows 3).encard = 2 ∧ (windowEdgeSet 3).encard = 6 ∧
    (reachableSubsets 3).encard = 1 ∧ (residuals (windowLang 3)).encard = 1) ∧
  ((canonWindows 4).encard = 3 ∧ (windowEdgeSet 4).encard = 8 ∧
    (reachableSubsets 4).encard = 3 ∧ (residuals (windowLang 4)).encard = 3) ∧
  ((canonWindows 5).encard = 4 ∧ (windowEdgeSet 5).encard = 12 ∧
    (reachableSubsets 5).encard = 3 ∧ (residuals (windowLang 5)).encard = 3) ∧
  ((canonWindows 6).encard = 6 ∧ (windowEdgeSet 6).encard = 18 ∧
    (reachableSubsets 6).encard = 4 ∧ (residuals (windowLang 6)).encard = 3) ∧
  ((canonWindows 7).encard = 9 ∧ (windowEdgeSet 7).encard = 28 ∧
    (reachableSubsets 7).encard = 6 ∧ (residuals (windowLang 7)).encard = 6) ∧
  ((canonWindows 8).encard = 14 ∧ (windowEdgeSet 8).encard = 42 ∧
    (reachableSubsets 8).encard = 10 ∧ (residuals (windowLang 8)).encard = 10)

/-- D6's language chain and shortest separating words. -/
def languageChain : Prop :=
  windowLang 3 = {w | IsAfsOffsetWord w} ∧
  windowLang 5 = windowLang 4 ∧ windowLang 6 = windowLang 4 ∧
  windowLang 4 ⊂ windowLang 3 ∧ windowLang 7 ⊂ windowLang 6 ∧
  windowLang 8 ⊂ windowLang 7 ∧
  ([1, 1] ∈ windowLang 3 \ windowLang 4 ∧
    ∀ w ∈ windowLang 3 \ windowLang 4, 2 ≤ w.length) ∧
  ([1, 2, 1, 2, 1] ∈ windowLang 6 \ windowLang 7 ∧
    ∀ w ∈ windowLang 6 \ windowLang 7, 5 ≤ w.length) ∧
  ([1, 2, 1] ∈ windowLang 7 \ windowLang 8 ∧
    ∀ w ∈ windowLang 7 \ windowLang 8, 3 ≤ w.length) ∧
  minForbidden (windowLang 3) 12 = ∅ ∧
  minForbidden (windowLang 4) 12 = {[1, 1]} ∧
  minForbidden (windowLang 5) 12 = {[1, 1]} ∧
  minForbidden (windowLang 6) 12 = {[1, 1]} ∧
  minForbidden (windowLang 7) 12 = {[1, 1], [1, 2, 1, 2, 1]} ∧
  minForbidden (windowLang 8) 12 =
    {[1, 1], [1, 2, 1], [2, 2, 2, 2, 2], [2, 2, 2, 2, 1, 2, 2, 2, 2]}

/-- D6's cycle band at `k = 8`. -/
def cycleBand : Prop :=
  (∀ w : List ℕ, WindowCycle 8 w → 5 / 3 ≤ meanLabel w ∧ meanLabel w ≤ 7 / 4) ∧
  WindowCycle 8 [2, 2, 1] ∧ WindowCycle 8 [2, 2, 2, 1] ∧
  (∀ δ : ℕ → ℕ, (∃ σ : ℕ → List ℕ, ∀ i, WindowEdge 8 (σ i) (δ i) (σ (i + 1))) →
    ∀ ε : ℝ, 0 < ε → ∀ᶠ N : ℕ in atTop,
      5 / 3 - ε ≤ (∑ i ∈ Finset.range N, (δ i : ℝ)) / N ∧
        (∑ i ∈ Finset.range N, (δ i : ℝ)) / N ≤ 7 / 4 + ε)

/-! ### N1-N8: length classes, the offset law, the exact relation, the
rotation -/

/-- **N1.** `ell(n) = k` iff `n_k ≤ n < n_{k+1}` (`n ≥ 1`). -/
def lengthClasses : Prop :=
  ∀ n : ℕ, 1 ≤ n → ∀ k : ℕ,
    (afsLen n = k ↔ afsClassStart k ≤ n ∧ n < afsClassStart (k + 1))

/-- **N2 (the exact offset criterion).** For even `x ≥ 2` with
`k = ell(x)`: `delta = ell(x) - ell(x/2)`, and `delta = 1` iff
`x ≥ 2 n_{k-1}`, `delta = 2` otherwise. -/
def offsetCriterion : Prop :=
  ∀ x : ℕ, x % 2 = 0 → 2 ≤ x →
    afsOffset x + afsLen (x / 2) = afsLen x ∧
    (afsOffset x = 1 ↔ 2 * afsClassStart (afsLen x - 1) ≤ x) ∧
    (afsOffset x = 1 ∨ afsOffset x = 2)

/-- The digit-recursion remainder map `R(m) = ⌊2m/3⌋`. -/
def remainderMap (m : ℕ) : ℕ :=
  2 * m / 3

/-- The realized pass relation at source height `ell`: triples (source
window, offset, output window) over even sources of height `ell` whose
output has length at least `k`. -/
def exactRelAt (k ell : ℕ) : Set (List ℕ × ℕ × List ℕ) :=
  {e | ∃ x : ℕ, x % 2 = 0 ∧ afsLen x = ell ∧ k ≤ afsLen (x / 2) ∧
    e = (topWindow k (afsDigits x), afsOffset x, topWindow k (afsDigits (x / 2)))}

/-- `E_k` computed through height `H`: the union over `k < ell ≤ H`. -/
def exactRel (k H : ℕ) : Set (List ℕ × ℕ × List ℕ) :=
  {e | ∃ ell : ℕ, k < ell ∧ ell ≤ H ∧ e ∈ exactRelAt k ell}

/-- The label language of `E_k` (through height `H`), every window
initial and final. -/
def exactLang (k H : ℕ) : Set (List ℕ) :=
  {w | ∃ σ : ℕ → List ℕ, ∀ i (h : i < w.length), (σ i, w[i], σ (i + 1)) ∈ exactRel k H}

/-- **N3 (the exact height-indexed window relation).** For `k ≥ 3`,
height `ell > k` and `u` of length `k`: the sources at height `ell`
with top window `⟨u⟩` are exactly `R^{-(ell-k)}({u}) ∩ [n_ell,
n_{ell+1})`, with `R^{-1}({u}) = [⌈3u/2⌉, ⌈3(u+1)/2⌉ - 1]`; top
windows are `R`-iterates; `R`-iterates of integer intervals are
contiguous ranges. Computed for `k = 3..8` through height 300: the
edge counts of `E_k`, `E_k ⊆` the freed automaton with the stated
slack, `|W_k| = n_{k+1} - n_k`, completeness by height
10/10/10/15/15/16, the minimal forbidden factors through length 12,
and the `k = 8` through-12 language as the `{11, 121, 2222}`-avoidance
language. Claimed for the computed range only. -/
def exactRelation : Prop :=
  (∀ k ell u : ℕ, 3 ≤ k → k < ell → afsLen u = k →
    {x | afsLen x = ell ∧ topWindow k (afsDigits x) = afsDigits u} =
      {x | afsClassStart ell ≤ x ∧ x < afsClassStart (ell + 1) ∧
        remainderMap^[ell - k] x = u}) ∧
  (∀ u m : ℕ, remainderMap m = u ↔ (3 * u + 1) / 2 ≤ m ∧ m + 1 ≤ (3 * (u + 1) + 1) / 2) ∧
  (∀ k v : ℕ, k ≤ afsLen v →
    topWindow k (afsDigits v) = afsDigits (remainderMap^[afsLen v - k] v)) ∧
  (∀ j a b : ℕ, a ≤ b →
    (fun m => remainderMap^[j] m) '' Set.Icc a b =
      Set.Icc (remainderMap^[j] a) (remainderMap^[j] b)) ∧
  ((exactRel 3 300).encard = 4 ∧ (exactRel 4 300).encard = 6 ∧
    (exactRel 5 300).encard = 8 ∧ (exactRel 6 300).encard = 12 ∧
    (exactRel 7 300).encard = 18 ∧ (exactRel 8 300).encard = 28) ∧
  (∀ k : ℕ, 3 ≤ k → k ≤ 8 → exactRel k 300 ⊆ windowEdgeSet k ∧
    (canonWindows k).encard = (afsClassStart (k + 1) - afsClassStart k : ℕ)) ∧
  ((windowEdgeSet 3 \ exactRel 3 300).encard = 2 ∧
    (windowEdgeSet 4 \ exactRel 4 300).encard = 2 ∧
    (windowEdgeSet 5 \ exactRel 5 300).encard = 4 ∧
    (windowEdgeSet 6 \ exactRel 6 300).encard = 6 ∧
    (windowEdgeSet 7 \ exactRel 7 300).encard = 10 ∧
    (windowEdgeSet 8 \ exactRel 8 300).encard = 14) ∧
  (exactRel 3 10 = exactRel 3 300 ∧ exactRel 4 10 = exactRel 4 300 ∧
    exactRel 5 10 = exactRel 5 300 ∧ exactRel 6 15 = exactRel 6 300 ∧
    exactRel 7 15 = exactRel 7 300 ∧ exactRel 8 16 = exactRel 8 300) ∧
  (minForbidden (exactLang 3 300) 12 = {[1, 1]} ∧
    minForbidden (exactLang 4 300) 12 = {[1, 1]} ∧
    minForbidden (exactLang 5 300) 12 = {[1, 1]} ∧
    minForbidden (exactLang 6 300) 12 = {[1, 1], [1, 2, 1], [2, 2, 2, 2, 2]} ∧
    minForbidden (exactLang 7 300) 12 =
      {[1, 1], [1, 2, 1], [2, 2, 2, 2, 2], [2, 2, 2, 2, 1, 2, 2, 2, 2]} ∧
    minForbidden (exactLang 8 300) 12 = {[1, 1], [1, 2, 1], [2, 2, 2, 2]}) ∧
  (∀ w : List ℕ, w.length ≤ 12 →
    (w ∈ exactLang 8 300 ↔ IsAfsOffsetWord w ∧
      ¬ [1, 1] <:+: w ∧ ¬ [1, 2, 1] <:+: w ∧ ¬ [2, 2, 2, 2] <:+: w))

/-- **N3 (block form).** An infinite offset word avoiding
`{11, 121, 2222}` is, from its first `1` (at index below four), the
concatenation of blocks `122` and `1222`: its `1`s sit at a strictly
increasing sequence of positions with gaps `3` or `4`; and conversely.
The block means are `5/3` and `7/4`. -/
def blockCharacterisation : Prop :=
  (∀ δ : ℕ → ℕ, (∀ i, δ i = 1 ∨ δ i = 2) →
    ((∀ i, ¬ (δ i = 1 ∧ δ (i + 1) = 1)) ∧
      (∀ i, ¬ (δ i = 1 ∧ δ (i + 1) = 2 ∧ δ (i + 2) = 1)) ∧
      (∀ i, ¬ (δ i = 2 ∧ δ (i + 1) = 2 ∧ δ (i + 2) = 2 ∧ δ (i + 3) = 2)) ↔
    ∃ s : ℕ → ℕ, s 0 < 4 ∧ (∀ j, s (j + 1) = s j + 3 ∨ s (j + 1) = s j + 4) ∧
      (∀ i, i < s 0 → δ i = 2) ∧ (∀ i, s 0 ≤ i → (δ i = 1 ↔ ∃ j, s j = i)))) ∧
  meanLabel [1, 2, 2] = 5 / 3 ∧ meanLabel [1, 2, 2, 2] = 7 / 4

/-- **N4 (the mean pin).** Even passes recur on every positive orbit;
on every divergent orbit the mean offset tends to `log_r 2`; the
terminal cycle's tail has mean `1` (the divergence hypothesis is
necessary); every family of offset sequences containing a tail of each
divergent orbit's offset word contains one with mean `log_r 2` when a
divergent orbit exists; and `log_r 2 ∈ (5/3, 7/4)`. -/
def meanPin : Prop :=
  (∀ n : ℕ, 1 ≤ n → Tendsto (afsEvenCount n) atTop atTop) ∧
  (∀ n : ℕ, 1 ≤ n → L529.DivergentOrbit n →
    Tendsto (fun N : ℕ => (∑ i ∈ Finset.range N, (afsPassOffset n i : ℝ)) / N)
      atTop (nhds afsBeta)) ∧
  Tendsto (fun N : ℕ => (∑ i ∈ Finset.range N, (afsPassOffset 1 i : ℝ)) / N)
    atTop (nhds 1) ∧
  (∀ P : Set (ℕ → ℕ),
    (∀ n : ℕ, 1 ≤ n → L529.DivergentOrbit n →
      ∃ i₀ : ℕ, (fun i => afsPassOffset n (i₀ + i)) ∈ P) →
    (∃ n : ℕ, 1 ≤ n ∧ L529.DivergentOrbit n) →
    ∃ δ ∈ P, Tendsto (fun N : ℕ => (∑ i ∈ Finset.range N, (δ i : ℝ)) / N)
      atTop (nhds afsBeta)) ∧
  5 / 3 < afsBeta ∧ afsBeta < 7 / 4

/-- The ideal log coordinate `y(x) = log_r x + C`, `C = -log_r M`. -/
noncomputable def idealCoord (x : ℕ) : ℝ :=
  Real.logb (3 / 2) x - Real.logb (3 / 2) afsM

/-- **N5 (the rotation).** `n_k / r^k` increases to `M`, so
`n_k = M r^k - theta_k` with `theta_k ∈ [0, 1)` (`k ≥ 1`) and `M > 1`;
an odd step adds `1 + log_r(1 + 1/(3x))` to `y`; an even step advances
`frac y` by `alpha`; and wherever the length function equals
`floor y` at both ends, the offset is `1` iff `frac y ≥ 1 - alpha` --
the offset word is the coding of the irrational rotation by `alpha`. -/
def rotationCoding : Prop :=
  Monotone (fun k : ℕ => (afsClassStart k : ℝ) / (3 / 2) ^ k) ∧
  Tendsto (fun k : ℕ => (afsClassStart k : ℝ) / (3 / 2) ^ k) atTop (nhds afsM) ∧
  (∀ k : ℕ, 1 ≤ k → 0 ≤ afsTheta k ∧ afsTheta k < 1) ∧ 1 < afsM ∧
  (∀ x : ℕ, x % 2 = 1 →
    idealCoord (collatzT x) = idealCoord x + 1 + Real.logb (3 / 2) (1 + 1 / (3 * x))) ∧
  (∀ x : ℕ, x % 2 = 0 → 2 ≤ x →
    Int.fract (idealCoord (x / 2)) = Int.fract (idealCoord x + afsAlpha)) ∧
  (∀ x : ℕ, x % 2 = 0 → 2 ≤ x → (afsLen x : ℤ) = ⌊idealCoord x⌋ →
    (afsLen (x / 2) : ℤ) = ⌊idealCoord (x / 2)⌋ →
    (afsOffset x = 1 ↔ 1 - afsAlpha ≤ Int.fract (idealCoord x))) ∧
  Irrational afsAlpha

/-- **N6 (the consecutive-halving `11` ban).** Among consecutive
halvings, offsets `1, 1` occur exactly at `4 -> 2 -> 1`; across an odd
step the terminal cycle realizes `1, 1` below length four (the
height fence of D5 is necessary). -/
def consecutiveHalvingBan : Prop :=
  (∀ x : ℕ, x % 2 = 0 → (x / 2) % 2 = 0 →
    (afsOffset x = 1 ∧ afsOffset (x / 2) = 1 ↔ x = 4)) ∧
  afsPassOffset 2 0 = 1 ∧ afsPassOffset 2 1 = 1 ∧ afsPassRun 2 0 = 1 ∧
  afsLen (afsPassHalf 2 1) < 4

/-- The Sturmian coding of the rotation by `alpha` from intercept
`phi`: letter `1` iff `frac(phi + i alpha) ≥ 1 - alpha`. -/
noncomputable def sturmCoding (φ : ℝ) (i : ℕ) : ℕ :=
  if 1 - afsAlpha ≤ Int.fract (φ + i * afsAlpha) then 1 else 2

/-- The Sturmian factor language of slope `alpha`: the finite factors
of the rotation codings. -/
def sturmLang : Set (List ℕ) :=
  {w | ∃ φ : ℝ, ∀ i (h : i < w.length), w[i] = sturmCoding φ i}

/-- **N8 (bounded discrepancy).** Every Sturmian offset word has
`|sum_{i<N} delta_i - N log_r 2| ≤ 1`. -/
def sturmDiscrepancy : Prop :=
  ∀ (φ : ℝ) (N : ℕ),
    |(∑ i ∈ Finset.range N, (sturmCoding φ i : ℝ)) - N * afsBeta| ≤ 1

/-! ### N9-N15: the phase engine, the short-factor bans, the LP fence,
the jitter -/

/-- **N9 (the lifted-phase engine).** `0 ≤ theta_k ≤ 1`; along a
positive orbit, with `h_i` odd steps between passes: the height law
`ell(x_{i+1}) = ell(x_i) - delta_i + h_i`; (N9.1)
`x_{i+1} = r^h y (1 + (1 - r^{-h})/y)`; (N9.2)
`p_{i+1} = p_i + delta_i - beta + d_i` with `d_i ≥ 0`; (N9.3)
`-log_r(1 + 1/x_i) ≤ p_i < 1`; (N9.4) `delta_i = 2 → p_i < t`; (N9.5)
`delta_i = 1 → p_i ≥ t - log_r(1 + 1/y_i)`; and at output height at
least `H ≥ 1` every error term is at most `eps_H`. -/
def phaseEngine : Prop :=
  (∀ k : ℕ, 1 ≤ k → 0 ≤ afsTheta k ∧ afsTheta k ≤ 1) ∧
  ∀ n : ℕ, 1 ≤ n → ∀ i : ℕ,
    (afsPassOffset n i = 1 ∨ afsPassOffset n i = 2) ∧
    (afsLen (afsPassSource n (i + 1)) : ℤ) =
      afsLen (afsPassSource n i) - afsPassOffset n i + afsPassRun n i ∧
    (afsPassSource n (i + 1) : ℝ) =
      ((3 : ℝ) / 2) ^ afsPassRun n i * afsPassHalf n i *
        (1 + (1 - ((3 : ℝ) / 2) ^ (-(afsPassRun n i : ℤ))) / afsPassHalf n i) ∧
    afsPhase n (i + 1) = afsPhase n i + afsPassOffset n i - afsBeta + afsDrift n i ∧
    0 ≤ afsDrift n i ∧
    afsPhase n i < 1 ∧
    -Real.logb (3 / 2) (1 + 1 / (afsPassSource n i : ℝ)) ≤ afsPhase n i ∧
    (afsPassOffset n i = 2 → afsPhase n i < afsCut) ∧
    (afsPassOffset n i = 1 →
      afsCut - Real.logb (3 / 2) (1 + 1 / (afsPassHalf n i : ℝ)) ≤ afsPhase n i) ∧
    (∀ H : ℕ, 1 ≤ H → H ≤ afsLen (afsPassHalf n i) →
      Real.logb (3 / 2) (1 + 1 / (afsPassHalf n i : ℝ)) ≤ afsEps H ∧
      Real.logb (3 / 2) (1 + 1 / (afsPassSource n i : ℝ)) ≤ afsEps H ∧
      afsDrift n i ≤ afsEps H)

/-- **N10 (the `121` fence).** No `121` occurrence has all three
outputs at height at least 10; the even sources beginning an
occurrence are exactly `{6, 10, 16, 24, 26, 40}`, each with minimum
output height at most 4. -/
def ban121 : Prop :=
  (∀ n i : ℕ, 1 ≤ n → afsPassWord n i 3 = [1, 2, 1] →
    ∃ j < 3, afsLen (afsPassHalf n (i + j)) < 10) ∧
  {x : ℕ | x % 2 = 0 ∧ 2 ≤ x ∧ afsPassWord x 0 3 = [1, 2, 1]} = {6, 10, 16, 24, 26, 40} ∧
  (∀ x ∈ ({6, 10, 16, 24, 26, 40} : Set ℕ), ∃ j < 3, afsLen (afsPassHalf x j) ≤ 4)

/-- **N11.** `2222` is globally forbidden. -/
def ban2222 : Prop :=
  ∀ n i : ℕ, 1 ≤ n → afsPassWord n i 4 ≠ [2, 2, 2, 2]

/-- **N12.** `2221222` is globally forbidden. -/
def ban2221222 : Prop :=
  ∀ n i : ℕ, 1 ≤ n → afsPassWord n i 7 ≠ [2, 2, 2, 1, 2, 2, 2]

/-- **N13 (the `1221221221` fence and the through-12 corollary).** No
occurrence has all ten outputs at height at least 14; exactly 30 even
sources begin an occurrence, all below `n_30 = 207381`, each with
minimum output height at most 5; and every realized factor of length
at most 12 with all outputs at height at least 14 is Sturmian. -/
def ban1221221221 : Prop :=
  (∀ n i : ℕ, 1 ≤ n → afsPassWord n i 10 = [1, 2, 2, 1, 2, 2, 1, 2, 2, 1] →
    ∃ j < 10, afsLen (afsPassHalf n (i + j)) < 14) ∧
  {x : ℕ | x % 2 = 0 ∧ 2 ≤ x ∧
    afsPassWord x 0 10 = [1, 2, 2, 1, 2, 2, 1, 2, 2, 1]}.encard = 30 ∧
  afsClassStart 30 = 207381 ∧
  (∀ x : ℕ, x % 2 = 0 → 2 ≤ x → afsPassWord x 0 10 = [1, 2, 2, 1, 2, 2, 1, 2, 2, 1] →
    x < 207381 ∧ ∃ j < 10, afsLen (afsPassHalf x j) ≤ 5) ∧
  (∀ n i m : ℕ, 1 ≤ n → m ≤ 12 → (∀ j < m, 14 ≤ afsLen (afsPassHalf n (i + j))) →
    afsPassWord n i m ∈ sturmLang)

/-- `c_i = S_i - i beta` for a word (`S_i` the sum of the first `i`
letters). -/
noncomputable def lpPrefix (w : List ℕ) (i : ℕ) : ℝ :=
  ((w.take i).sum : ℝ) - i * afsBeta

/-- `A(w) = max(0, max_{delta_i = 1} (t - c_i))`. -/
noncomputable def lpA (w : List ℕ) : ℝ :=
  ((List.range w.length).filter (fun i => w[i]? = some 1)).foldl
    (fun a i => max a (afsCut - lpPrefix w i)) 0

/-- `B(w) = min(1, min_{delta_i = 2} (t - c_i))`. -/
noncomputable def lpB (w : List ℕ) : ℝ :=
  ((List.range w.length).filter (fun i => w[i]? = some 2)).foldl
    (fun b i => min b (afsCut - lpPrefix w i)) 1

/-- The LP gap `g(w) = A(w) - B(w)`. -/
noncomputable def lpGap (w : List ℕ) : ℝ :=
  lpA w - lpB w

/-- `G(m) = min_{1 ≤ k ≤ m} ||k beta||` (meaningful for `m ≥ 1`). -/
noncomputable def lpFloor (m : ℕ) : ℝ :=
  (List.range m).foldl (fun g j => min g (afsDistZ (((j : ℝ) + 1) * afsBeta)))
    (afsDistZ afsBeta)

/-- `M(H) = max{m ≥ 1 : m eps_H ≤ G(m)}` (`0` when no `m` qualifies). -/
noncomputable def fenceLen (H : ℕ) : ℕ :=
  sSup {m : ℕ | 1 ≤ m ∧ m * afsEps H ≤ lpFloor m}

/-- The least height `H ≥ 1` with `m eps_H ≤ G(m)`. -/
noncomputable def fenceHeight (m : ℕ) : ℕ :=
  sInf {H : ℕ | 1 ≤ H ∧ m * afsEps H ≤ lpFloor m}

/-- **N14 (one certificate for every non-Sturmian factor).** (1) an
offset word is Sturmian iff `A(w) < B(w)`; (2) a realized occurrence
with all outputs at height at least `H` has `g(w) < m eps_H`, so
`(1 + 1/n_H)^m ≤ r^{g(w)}` bans it; (3) every non-Sturmian word has
`g(w) ≥ G(m) > 0`; (4) every realized factor of length at most `m`
with `m eps_H ≤ G(m)` at height at least `H` is Sturmian, and
`M(H) -> infinity`. -/
def lpFence : Prop :=
  (∀ w : List ℕ, IsAfsOffsetWord w → (w ∈ sturmLang ↔ lpA w < lpB w)) ∧
  (∀ (n i H : ℕ) (w : List ℕ), 1 ≤ n → 1 ≤ H → afsPassWord n i w.length = w →
    (∀ j < w.length, H ≤ afsLen (afsPassHalf n (i + j))) →
    lpGap w < w.length * afsEps H) ∧
  (∀ (n i H : ℕ) (w : List ℕ), 1 ≤ n → 1 ≤ H →
    (1 + 1 / (afsClassStart H : ℝ)) ^ w.length ≤ Real.rpow (3 / 2) (lpGap w) →
    (∀ j < w.length, H ≤ afsLen (afsPassHalf n (i + j))) →
    afsPassWord n i w.length ≠ w) ∧
  (∀ w : List ℕ, IsAfsOffsetWord w → 1 ≤ w.length → w ∉ sturmLang →
    0 < lpFloor w.length ∧ lpFloor w.length ≤ lpGap w) ∧
  (∀ H m : ℕ, 1 ≤ H → 1 ≤ m → m * afsEps H ≤ lpFloor m →
    ∀ n i m' : ℕ, 1 ≤ n → m' ≤ m → (∀ j < m', H ≤ afsLen (afsPassHalf n (i + j))) →
      afsPassWord n i m' ∈ sturmLang) ∧
  Tendsto fenceLen atTop atTop

/-- N14's certificates, its `11` clause, and its exact computed
table. `r^{g(w)}` reproduces each hand certificate of N10-N13 and
`11`'s `32/27`; `11` is impossible with both outputs at height at
least 6 and its sources are exactly `{2, 4}`, each with minimum output
height 1; the values of `G`, the least fence heights by length, and
`M(H)`. -/
def lpTable : Prop :=
  Real.rpow (3 / 2) (lpGap [1, 1]) = 32 / 27 ∧
  Real.rpow (3 / 2) (lpGap [1, 2, 1]) = 256 / 243 ∧
  Real.rpow (3 / 2) (lpGap [2, 2, 2, 2]) = 2187 / 2048 ∧
  Real.rpow (3 / 2) (lpGap [2, 2, 2, 1, 2, 2, 2]) = 531441 / 524288 ∧
  Real.rpow (3 / 2) (lpGap [1, 2, 2, 1, 2, 2, 1, 2, 2, 1]) = 2 ^ 27 / 3 ^ 17 ∧
  (∀ n i : ℕ, 1 ≤ n → afsPassWord n i 2 = [1, 1] →
    ∃ j < 2, afsLen (afsPassHalf n (i + j)) < 6) ∧
  {x : ℕ | x % 2 = 0 ∧ 2 ≤ x ∧ afsPassWord x 0 2 = [1, 1]} = {2, 4} ∧
  (∀ x ∈ ({2, 4} : Set ℕ), ∃ j < 2, afsLen (afsPassHalf x j) = 1) ∧
  lpFloor 2 = 2 - afsBeta ∧ lpFloor 3 = 3 * afsBeta - 5 ∧ lpFloor 4 = 3 * afsBeta - 5 ∧
  (∀ m : ℕ, 7 ≤ m → m ≤ 20 → lpFloor m = 12 - 7 * afsBeta) ∧
  lpFloor 24 = 24 * afsBeta - 41 ∧ lpFloor 31 = 53 - 31 * afsBeta ∧
  fenceHeight 2 = 7 ∧ fenceHeight 3 = 10 ∧ fenceHeight 4 = 11 ∧ fenceHeight 7 = 16 ∧
  fenceHeight 12 = 17 ∧ fenceHeight 20 = 18 ∧ fenceHeight 24 = 19 ∧ fenceHeight 31 = 24 ∧
  fenceLen 10 = 3 ∧ fenceLen 12 = 6 ∧ fenceLen 16 = 9 ∧ fenceLen 17 = 14 ∧
  fenceLen 18 = 21 ∧ fenceLen 20 = 30 ∧ fenceLen 24 = 38 ∧ fenceLen 25 = 57

/-- **N14.1 (the subshift ceiling).** On every divergent orbit every
word occurring infinitely often in the offset word is Sturmian, and
every limit point of the shift orbit of the offset word lies in the
Sturmian subshift. -/
def subshiftCeiling : Prop :=
  ∀ n : ℕ, 1 ≤ n → L529.DivergentOrbit n →
    (∀ w : List ℕ, {i : ℕ | afsPassWord n i w.length = w}.Infinite → w ∈ sturmLang) ∧
    (∀ u : ℕ → ℕ, (∀ m : ℕ, ∃ᶠ i in atTop, ∀ j < m, afsPassOffset n (i + j) = u j) →
      ∀ i m : ℕ, (List.range m).map (fun j => u (i + j)) ∈ sturmLang)

/-- **N15.0 (the jitter is interior).** `0 < theta_k < 1` for `k ≥ 1`;
the first odd boundary at or after `k` has index `k + v_2(n_k)` and
the first even one `k + v_2(n_k + 1)`. -/
def jitterInterior : Prop :=
  (∀ k : ℕ, 1 ≤ k → 0 < afsTheta k ∧ afsTheta k < 1) ∧
  (∀ k : ℕ, 1 ≤ k →
    (∀ j, k ≤ j → j < k + padicValNat 2 (afsClassStart k) → afsClassStart j % 2 = 0) ∧
    afsClassStart (k + padicValNat 2 (afsClassStart k)) % 2 = 1) ∧
  (∀ k : ℕ, 1 ≤ k →
    (∀ j, k ≤ j → j < k + padicValNat 2 (afsClassStart k + 1) → afsClassStart j % 2 = 1) ∧
    afsClassStart (k + padicValNat 2 (afsClassStart k + 1)) % 2 = 0)

/-- **N15 (the discrepancy set is the doubled class boundary).** For an
even source `x` of height `k`, the realized test `y ≥ n_{k-1}` and the
ideal test `y ≥ M r^{k-1}` disagree iff `y = n_{k-1}`, always realized
`1` against ideal `2`; the disagreement set is `{2 n_{k-1} : k ≥ 2}`,
one source per class. -/
def thresholdDiscrepancy : Prop :=
  (∀ x : ℕ, x % 2 = 0 → 2 ≤ x →
    (Xor (afsClassStart (afsLen x - 1) ≤ x / 2)
        (afsM * (3 / 2) ^ (afsLen x - 1) ≤ (x / 2 : ℕ)) ↔
      x / 2 = afsClassStart (afsLen x - 1)) ∧
    (x / 2 = afsClassStart (afsLen x - 1) →
      afsOffset x = 1 ∧ ¬ afsM * (3 / 2) ^ (afsLen x - 1) ≤ (x / 2 : ℕ))) ∧
  {x : ℕ | x % 2 = 0 ∧ 2 ≤ x ∧
    Xor (afsClassStart (afsLen x - 1) ≤ x / 2)
      (afsM * (3 / 2) ^ (afsLen x - 1) ≤ (x / 2 : ℕ))} =
    {v | ∃ k : ℕ, 2 ≤ k ∧ v = 2 * afsClassStart (k - 1)} ∧
  (∀ k : ℕ, 2 ≤ k → afsLen (2 * afsClassStart (k - 1)) = k)

/-! ### N16-N21.1: conservation, return set, occupancy, intercept -/

/-- **N16 (discrepancy-drift conservation) and N16.2.** On a positive
orbit `D_N + Drift_N = p_N - p_0`, inside the window
`(-1 - log_r(1 + 1/x_N), 1 + log_r(1 + 1/x_0))`; `D` is bounded iff the
drift is, bounded below iff the drift is; `D_N < 2` always; and on the
terminal cycle every pass balances (`delta - beta = -t`, `d = t`). -/
def conservation : Prop :=
  (∀ n : ℕ, 1 ≤ n →
    (∀ N : ℕ, afsDiscrepancy n N + afsDriftSum n N = afsPhase n N - afsPhase n 0) ∧
    (∀ N : ℕ,
      -1 - Real.logb (3 / 2) (1 + 1 / (afsPassSource n N : ℝ)) <
          afsDiscrepancy n N + afsDriftSum n N ∧
        afsDiscrepancy n N + afsDriftSum n N <
          1 + Real.logb (3 / 2) (1 + 1 / (afsPassSource n 0 : ℝ))) ∧
    (BddAbove (Set.range fun N => |afsDiscrepancy n N|) ↔
      BddAbove (Set.range (afsDriftSum n))) ∧
    (BddBelow (Set.range (afsDiscrepancy n)) ↔ BddAbove (Set.range (afsDriftSum n))) ∧
    (∀ N : ℕ, afsDiscrepancy n N < 2)) ∧
  (∀ i : ℕ, (afsPassOffset 1 i : ℝ) - afsBeta = -afsCut ∧ afsDrift 1 i = afsCut)

/-- **N17.1 (the exact excursion).** A thin hit `2 n_j` lands at `n_j`;
from `n_j` the boundary climbs `s = v_2(n_j + 1)` odd rungs to the even
boundary `n_{j+s}`; `n_a = 2 n_b` only at `(a, b) = (2, 1)`, so halving
an even boundary leaves `B` except at `n_2 = 2`. -/
def excursion : Prop :=
  (∀ j : ℕ, 1 ≤ j → collatzT (2 * afsClassStart j) = afsClassStart j) ∧
  (∀ j : ℕ, 1 ≤ j →
    (∀ l, l < padicValNat 2 (afsClassStart j + 1) →
      afsClassStart (j + l) % 2 = 1 ∧
        collatzT (afsClassStart (j + l)) = afsClassStart (j + l + 1)) ∧
    afsClassStart (j + padicValNat 2 (afsClassStart j + 1)) % 2 = 0) ∧
  (∀ a b : ℕ, 1 ≤ a → 1 ≤ b → (afsClassStart a = 2 * afsClassStart b ↔ a = 2 ∧ b = 1)) ∧
  (∀ a : ℕ, 1 ≤ a → afsClassStart a % 2 = 0 →
    (collatzT (afsClassStart a) ∈ afsBoundarySet ↔ a = 2))

/-- **N17.2 (boundary entry).** An arrival `T(z) = n_j` is exactly one
of: a thin source `z = 2 n_j`, or the next excursion rung
`z = n_{j-1}` odd (`j ≥ 2`). -/
def boundaryEntry : Prop :=
  ∀ j z : ℕ, 1 ≤ j → collatzT z = afsClassStart j →
    Xor (z % 2 = 0 ∧ z = 2 * afsClassStart j)
      (2 ≤ j ∧ z % 2 = 1 ∧ afsClassStart (j - 1) % 2 = 1 ∧ z = afsClassStart (j - 1))

/-- The pass index of the `l`-th thin hit (0-indexed). -/
noncomputable def hitPass (n l : ℕ) : ℕ :=
  Nat.nth (fun i => afsPassSource n i ∈ afsThinSet) l

/-- The pass-gap `M_l = m_l + 1` from the exit after hit `l` (pass
`hitPass n l + 1`) to the next hit. -/
noncomputable def hitGap (n l : ℕ) : ℕ :=
  hitPass n (l + 1) - hitPass n l

/-- **N17 (the return-set reduction).** On a divergent orbit:
infinitely many thin hits iff, after a finite prefix, the orbit is a
boundary seed's forward orbit visiting `B` infinitely often; distinct
hits land at distinct boundary values, each later landing in the
forward orbit of every earlier one, with landing indices tending to
infinity; hence (N17.1R) the boundary-hit arm is exactly the
boundary-seed return question. -/
def returnSet : Prop :=
  (∀ n : ℕ, 1 ≤ n → L529.DivergentOrbit n →
    ({i : ℕ | afsPassSource n i ∈ afsThinSet}.Infinite ↔
      ∃ t₀ j : ℕ, 1 ≤ j ∧ collatzT^[t₀] n = afsClassStart j ∧
        {t : ℕ | collatzT^[t] n ∈ afsBoundarySet}.Infinite) ∧
    Set.InjOn (afsPassHalf n) {i : ℕ | afsPassSource n i ∈ afsThinSet} ∧
    ({i : ℕ | afsPassSource n i ∈ afsThinSet}.Infinite →
      (∀ l l' : ℕ, l ≤ l' →
        ∃ s : ℕ, collatzT^[s] (afsPassHalf n (hitPass n l)) = afsPassHalf n (hitPass n l')) ∧
      Tendsto (fun l => afsLen (afsPassHalf n (hitPass n l))) atTop atTop)) ∧
  ((∃ n : ℕ, 1 ≤ n ∧ L529.DivergentOrbit n ∧ L527.PdDepthsTendToInfinity n ∧
      {i : ℕ | afsPassSource n i ∈ afsThinSet}.Infinite) ↔
    ∃ j : ℕ, 1 ≤ j ∧ L529.DivergentOrbit (afsClassStart j) ∧
      L527.PdDepthsTendToInfinity (afsClassStart j) ∧
      {t : ℕ | collatzT^[t] (afsClassStart j) ∈ afsBoundarySet}.Infinite)

/-- The drift-carrying reciprocal series term `1/y_i` (`h_i ≥ 1`), else
`0`. -/
noncomputable def driftReciprocal (n i : ℕ) : ℝ :=
  if 1 ≤ afsPassRun n i then 1 / (afsPassHalf n i : ℝ) else 0

/-- The occupancy fraction `W_k / s_k` (`W_k` finite on divergent
orbits). -/
noncomputable def occupancyFraction (n k : ℕ) : ℝ :=
  ((afsPassOccupancy n k).toNat : ℝ) / afsClassSize k

/-- **N18 (drift is non-summable class occupancy).** `s_k = ⌈n_k/2⌉`
with `s_k ≤ n_k ≤ 2 s_k`; `d_i = 0` iff `h_i = 0`, else
`1/(3 y_i) ≤ d_i < 3/y_i`; drift is summable iff `sum 1/y_i` over
drift-carrying passes is; on a divergent orbit the `y_i` are distinct,
`W_k ≤ s_k`, that series is summable iff `sum W_k/s_k` is, and the
orbit lies in exactly one regime: (a) `D` bounded and `sum W_k/s_k`
finite, or (b) `D -> -infinity` and `sum W_k/s_k` infinite. -/
def driftOccupancy : Prop :=
  (∀ k : ℕ, 1 ≤ k → afsClassSize k = (afsClassStart k + 1) / 2 ∧
    afsClassSize k ≤ afsClassStart k ∧ afsClassStart k ≤ 2 * afsClassSize k) ∧
  ∀ n : ℕ, 1 ≤ n →
    (∀ i : ℕ, (afsDrift n i = 0 ↔ afsPassRun n i = 0) ∧
      (1 ≤ afsPassRun n i →
        1 / (3 * (afsPassHalf n i : ℝ)) ≤ afsDrift n i ∧
          afsDrift n i < 3 / (afsPassHalf n i : ℝ))) ∧
    (Summable (afsDrift n) ↔ Summable (driftReciprocal n)) ∧
    (L529.DivergentOrbit n →
      Function.Injective (afsPassHalf n) ∧
      (∀ k : ℕ, afsPassOccupancy n k ≤ afsClassSize k) ∧
      (Summable (driftReciprocal n) ↔ Summable (occupancyFraction n)) ∧
      Xor
        (BddAbove (Set.range fun N => |afsDiscrepancy n N|) ∧ Summable (occupancyFraction n))
        (Tendsto (afsDiscrepancy n) atTop atBot ∧ ¬ Summable (occupancyFraction n)))

/-- **N19 (the three-arm composition).** Every divergent H1 orbit has
(1) finitely many thin hits and finite drift, or (2) a boundary-seed
tail returning to `B` infinitely often, or (3) `sum W_k/s_k = infinity`.
In arm 1, past the last hit, with `s_i = sum_{j ≥ i} d_j -> 0` and
`q_i = p_i + s_i`: `q_{i+1} = q_i + delta_i - beta`,
`frac q_{i+1} = frac(q_i + alpha)`, and `delta_i = 1` iff
`q_i - s_i ≥ t`. -/
def threeArm : Prop :=
  (∀ n : ℕ, 1 ≤ n → L529.DivergentOrbit n → (_h1 : L527.PdDepthsTendToInfinity n) →
    ({i : ℕ | afsPassSource n i ∈ afsThinSet}.Finite ∧ Summable (afsDrift n)) ∨
    (∃ t₀ j : ℕ, 1 ≤ j ∧ collatzT^[t₀] n = afsClassStart j ∧
      {t : ℕ | collatzT^[t] n ∈ afsBoundarySet}.Infinite) ∨
    ¬ Summable (occupancyFraction n)) ∧
  (∀ n : ℕ, 1 ≤ n → L529.DivergentOrbit n → (_h1 : L527.PdDepthsTendToInfinity n) →
    {i : ℕ | afsPassSource n i ∈ afsThinSet}.Finite → Summable (afsDrift n) →
    ∃ i₀ : ℕ, (∀ i, i₀ ≤ i → afsPassSource n i ∉ afsThinSet) ∧
      Tendsto (fun i => ∑' j, afsDrift n (i + j)) atTop (nhds 0) ∧
      ∀ i, i₀ ≤ i →
        (afsPhase n (i + 1) + ∑' j, afsDrift n (i + 1 + j)) =
            (afsPhase n i + ∑' j, afsDrift n (i + j)) + afsPassOffset n i - afsBeta ∧
        Int.fract (afsPhase n (i + 1) + ∑' j, afsDrift n (i + 1 + j)) =
            Int.fract ((afsPhase n i + ∑' j, afsDrift n (i + j)) + afsAlpha) ∧
        (afsPassOffset n i = 1 ↔ afsCut ≤ afsPhase n i))

/-- The hit-side jitter `tau_k = -log_r(1 - theta_{k-1} r^{-(k-1)}/M)`. -/
noncomputable def tauHit (k : ℕ) : ℝ :=
  -Real.logb (3 / 2) (1 - afsTheta (k - 1) * ((3 : ℝ) / 2) ^ (-((k : ℤ) - 1)) / afsM)

/-- The pinning constant `C = 3/(M ln r)`. -/
noncomputable def pinConst : ℝ :=
  3 / (afsM * Real.log (3 / 2))

/-- **N20.1 and N20 (the excursion pins the intercept; the master
relation).** At an exit `x_i = n_a`, `p_i = log_r(1 - theta_a r^{-a}/M)
∈ (-2r^{-a}/(M ln r), 0)`; at a thin hit `x_i = 2 n_{k-1}`,
`p_i = t - tau_k` with `0 < tau_k < 3 r^{-k}/(M ln r)`; between an exit
and a later hit, `(m+1) alpha + G ≡ tau~_a - tau_k (mod 1)` with
`|tau~_a - tau_k| ≤ C r^{-min(a,k)}`, `C < 8`, the guard
`|tau~_a - tau_k| < 1/2` automatic at `k ≥ 3` (via `(9M/8)^2 < 3/2`),
and under the guard `||(m+1) alpha + G|| = |tau~_a - tau_k|` and
`||(m+1) alpha|| ≤ G + C r^{-min(a,k)}`. -/
def interceptPinning : Prop :=
  (∀ n i a : ℕ, 1 ≤ n → afsPassSource n i = afsClassStart a →
    afsLen (afsPassSource n i) = a ∧
    afsPhase n i =
      Real.logb (3 / 2) (1 - afsTheta a * ((3 : ℝ) / 2) ^ (-(a : ℤ)) / afsM) ∧
    -2 * ((3 : ℝ) / 2) ^ (-(a : ℤ)) / (afsM * Real.log (3 / 2)) < afsPhase n i ∧
    afsPhase n i < 0) ∧
  (∀ n i k : ℕ, 1 ≤ n → 2 ≤ k → afsPassSource n i = 2 * afsClassStart (k - 1) →
    afsPhase n i = afsCut - tauHit k ∧ 0 < tauHit k ∧
    tauHit k < 3 * ((3 : ℝ) / 2) ^ (-(k : ℤ)) / (afsM * Real.log (3 / 2))) ∧
  (∀ n i i' a k : ℕ, 1 ≤ n → i < i' → 2 ≤ k →
    afsPassSource n i = afsClassStart a → afsPassSource n i' = 2 * afsClassStart (k - 1) →
    0 ≤ ∑ j ∈ Finset.Ico i i', afsDrift n j ∧ 0 < -afsPhase n i ∧
    (∃ z : ℤ, ((i' - i : ℕ) + 1 : ℝ) * afsAlpha + ∑ j ∈ Finset.Ico i i', afsDrift n j =
      -afsPhase n i - tauHit k + z) ∧
    |-afsPhase n i - tauHit k| ≤ pinConst * ((3 : ℝ) / 2) ^ (-(min a k : ℤ)) ∧
    (3 ≤ k → |-afsPhase n i - tauHit k| < 1 / 2) ∧
    (|-afsPhase n i - tauHit k| < 1 / 2 →
      afsDistZ (((i' - i : ℕ) + 1 : ℝ) * afsAlpha + ∑ j ∈ Finset.Ico i i', afsDrift n j) =
        |-afsPhase n i - tauHit k| ∧
      afsDistZ (((i' - i : ℕ) + 1 : ℝ) * afsAlpha) ≤
        ∑ j ∈ Finset.Ico i i', afsDrift n j + pinConst * ((3 : ℝ) / 2) ^ (-(min a k : ℤ)))) ∧
  pinConst < 8 ∧ (9 * afsM / 8) ^ 2 < 3 / 2

/-- **N20.2 (gap sparsity) and N20.3 (its unconditional form under
exponential growth).** On a divergent orbit with infinitely many thin
hits, the pass after each hit is an even boundary exit, and if the
drift is summable then `sum_l ||M_l alpha|| < infinity`; if moreover
`y_j ≥ A rho^j` (`A > 0`, `rho > 1`) the drift is summable and
`||M_l alpha|| ≤ C' rho^{-i_l}` with `i_l` the exit's pass index. -/
def gapSparsity : Prop :=
  (∀ n : ℕ, 1 ≤ n → L529.DivergentOrbit n →
    {i : ℕ | afsPassSource n i ∈ afsThinSet}.Infinite →
    (∀ l : ℕ, afsPassSource n (hitPass n l + 1) ∈ afsBoundarySet ∧
      afsPassSource n (hitPass n l + 1) ∉ afsThinSet) ∧
    (Summable (afsDrift n) →
      Summable (fun l => afsDistZ ((hitGap n l : ℝ) * afsAlpha)))) ∧
  (∀ (n : ℕ) (A ρ : ℝ), 1 ≤ n → L529.DivergentOrbit n →
    {i : ℕ | afsPassSource n i ∈ afsThinSet}.Infinite → 0 < A → 1 < ρ →
    (∀ j : ℕ, A * ρ ^ j ≤ (afsPassHalf n j : ℝ)) →
    Summable (afsDrift n) ∧
    ∃ C' : ℝ, ∀ l : ℕ,
      afsDistZ ((hitGap n l : ℝ) * afsAlpha) ≤ C' * ρ ^ (-((hitPass n l + 1 : ℕ) : ℤ)))

/-- **N21 (the drift arm forces a critically slow orbit).** On a
divergent orbit with infinite drift, for every positive summable
`(c_k)` infinitely many classes have `W_k ≥ c_k s_k`; infinitely many
have `V_k ≥ W_k ≥ s_k/k^2`; `s_k/k^2 ≥ (M r^k - 1)/(2k^2)` always;
infinitely many times have `x_t = O(t (log t)^2)`; and
`liminf (log x_t)/t = 0`. -/
def criticalSlowness : Prop :=
  (∀ k : ℕ, 1 ≤ k →
    (afsM * (3 / 2) ^ k - 1) / (2 * (k : ℝ) ^ 2) ≤ (afsClassSize k : ℝ) / (k : ℝ) ^ 2) ∧
  ∀ n : ℕ, 1 ≤ n → L529.DivergentOrbit n → ¬ Summable (afsDrift n) →
    (∀ c : ℕ → ℝ, (∀ k, 0 < c k) → Summable c →
      ∃ᶠ k in atTop, c k * afsClassSize k ≤ ((afsPassOccupancy n k).toNat : ℝ)) ∧
    (∃ᶠ k in atTop, (afsClassSize k : ℝ) / (k : ℝ) ^ 2 ≤ ((afsPassOccupancy n k).toNat : ℝ) ∧
      afsPassOccupancy n k ≤ afsClassVisits n k) ∧
    (∃ C : ℝ, ∃ᶠ t in atTop,
      (collatzT^[t] n : ℝ) ≤ C * ((t : ℝ) + 1) * Real.log ((t : ℝ) + 2) ^ 2) ∧
    (∀ ε : ℝ, 0 < ε → ∃ᶠ t in atTop, Real.log (collatzT^[t] n : ℝ) ≤ ε * t)

/-- **N21.1 (the deficit is the height gain).** `Delta(t) = ell_t -
ell_0`, so the deficit tends to infinity iff `ell_t` does iff the orbit
diverges. -/
def deficitHeight : Prop :=
  ∀ n : ℕ, 1 ≤ n →
    (∀ t : ℕ, afsDeficit n t = (afsLen (collatzT^[t] n) : ℤ) - afsLen n) ∧
    (Tendsto (afsDeficit n) atTop atTop ↔
      Tendsto (fun t => afsLen (collatzT^[t] n)) atTop atTop) ∧
    (Tendsto (fun t => afsLen (collatzT^[t] n)) atTop atTop ↔ L529.DivergentOrbit n)

/-- **L607 (carry sustainability on the halving machine).** -/
def statement : Prop :=
  growthLaw ∧ scaleLaw ∧ l527Restatement ∧ blockForm ∧
  windowSoundness ∧ k4Theorem ∧ automataTable ∧ languageChain ∧ cycleBand ∧
  lengthClasses ∧ offsetCriterion ∧ exactRelation ∧ blockCharacterisation ∧
  meanPin ∧ rotationCoding ∧ consecutiveHalvingBan ∧ sturmDiscrepancy ∧
  phaseEngine ∧ ban121 ∧ ban2222 ∧ ban2221222 ∧ ban1221221221 ∧
  lpFence ∧ lpTable ∧ subshiftCeiling ∧ jitterInterior ∧ thresholdDiscrepancy ∧
  conservation ∧ excursion ∧ boundaryEntry ∧ returnSet ∧ driftOccupancy ∧
  threeArm ∧ interceptPinning ∧ gapSparsity ∧ criticalSlowness ∧ deficitHeight

end Collatz.L607
