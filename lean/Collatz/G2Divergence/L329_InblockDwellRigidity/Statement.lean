/-
Collatz/G2Divergence/L329_InblockDwellRigidity/Statement.lean -- the statement of
claim L329 (in-block dwell rigidity).

Wiki claim: wiki/theory/g2_divergence/div/L329_inblock_dwell_rigidity.
Statement field: Setting: T(x) = (3x+1)/2 for odd x, x/2 for even x; the odd points
of a positive T-orbit are its Syracuse sequence, with step
x -> (3x+1)/2^v, v = v_2(3x+1). B_j = [2^j, 2^{j+1}) for j >= 2
(the finitely many odd points in B_0, B_1 are carried as an
explicit exceptional prefix). A j-run of an orbit with pairwise
distinct values is a maximal set of consecutive odd points lying
in B_j; its dwell L >= 1 is the number of odd points in it; its
internal word is the sequence of v-values of its L-1 internal odd
steps. (a) LETTER DICHOTOMY: let b_j = floor((2^{j+2}-2)/3); for
odd x in B_j the v=1 step (3x+1)/2 lands in B_j iff x <= b_j (else
in B_{j+1}); the v=2 step (3x+1)/4 lands in B_j iff x > b_j (else
in B_{j-1}); every v >= 3 step lands below 2^j. The two in-block
conditions are exact complements ("3x+1 >= 2^{j+2}" is "x >= b_j+1"
for both parities of j), so the continuing letter is forced by
position: 1 on the low region x <= b_j, 2 on the high region
x > b_j. (b) SUBWORD EXCLUSIONS + v-SUM BRACKET: internal words
contain no 11 (after an in-block 1-letter, (3x+1)/2 > b_j exactly:
9 2^j + 3 > 8 2^j - 4) and no 222 (a fourth in-block point would
need 27x + 37 >= 2^{j+6}, impossible for j >= 1); hence with
m = L - 1 internal letters, a = #1s <= ceil(m/2),
b = #2s <= ceil(2m/3), and the v-sum E = m + b satisfies
E_min(L) := m + floor(m/2) <= E <= m + ceil(2m/3); the run's
internal T-length is exactly N = E. (c) RESIDUE PINNING: Lemma T
(Terras bijection): for every N >= 1 the map
x mod 2^N -> (parity of T^i(x), 0 <= i < N) is a bijection of
Z/2^N onto {0,1}^N. Consequently entries of same-B_j runs sharing
a length-m internal-word prefix agree mod 2^{E(prefix)}; with
W(m) := #{words over {1,2} of length m with no 11, no 222}
(W(0..7) = 1,2,3,4,5,7,9,12; W(m) = W(m-2) + W(m-3) for m >= 4;
W(m) <= 2 (4/3)^m), every distinct-values orbit satisfies, for
L >= 2, R_j(L) := #{j-runs with dwell >= L}
<= W(L-1) max(1, 2^{j+1-E_min(L)}). (d) PER-BLOCK LONG-DWELL
SUPPRESSION: in the sub-modulus regime E_min(L) <= j+1 the two
factors give R_j(L) <= 2^{j+5/2} (sqrt2/3)^{L-1} (per-letter ratio
q = (4/3) 2^{-3/2} = sqrt2/3, certificate q^2 = 2/9 < 1/4), and
with L*(j) := min{L : E_min(L) >= j+1} the block-j odd-point mass
of runs with L_0 <= dwell < L*(j) obeys
2^{-j} sum_{such runs} dwell <= delta(L_0) :=
2^{5/2} (L_0+1) (sqrt2/3)^{L_0-1}, UNIFORMLY in j (delta(10) <
8/100, delta(15) < 1/400, delta(20) < 1/10000). This is a
per-block density suppression only -- summed over blocks it bounds
nothing. (e) HOVER COUNT CAP: a hover run is a j-run with dwell
>= L*(j) (its word pin exceeds the block width, so its entry is
the unique representative of its word's residue class in B_j);
H_j := #{hover runs in B_j} <= W(L*(j) - 1) < 6 2^{(7/25)(j+1)}
(integer certificate 2^79 < 3^50), an exponent-gap rarity of
2^{-(18/25) j} against block capacity; an individual hover run's
dwell is NOT bounded here. (f) WORD-LEVEL FENCE: for every j,
arbitrarily long in-block letter words have nonempty real-interval
realizer sets (greedy region-forced induction; the letter sequence is
the width-1 log2-corridor coding of the circle map
t -> t + (log2 3 - 1) + log2(1 + 2^{-(j+t)}/3) mod 1, t = log2 x - j:
a rotation by log2(3) - 1 perturbed at each step by a positive
correction of at most log2(1 + 2^{-j}/3), so not an exact rotation
coding), so NO absolute dwell cap holds at word level -- bounded-dwell
results must come from integer realizability, which is exactly what
(c) prices. GUARD (carried on the claim): sub-L3
strip-language results for full T-orbits (the L320 lane) do NOT
cap odd-point block dwells -- the odd-only corridor sits at the
width-L3 Sturmian boundary stratum, where infinite words exist at
every phase; nothing in this claim consumes L320.
[map: T; odd points in Syracuse form; runs, dwell, and internal
words per the setting above]

Rendering notes:

* Orbits. A "positive T-orbit with pairwise distinct values" is `x₀` with
  `DistinctOrbit x₀`: `0 < x₀` and `n ↦ collatzT^[n] x₀` injective, so the orbit
  is infinite; finite orbit segments are not stated. The odd points are
  `synSeq x₀ k = T^[oddTime x₀ k] x₀`, where `oddTime x₀ k` is the `k`-th
  natural `n` (from 0) with `T^n(x₀)` odd (`Nat.nth`). `vexp x = v_2(3x+1)`;
  the Syracuse step is Core's `syracuse x = (3x+1)/2^{vexp x}`. `B_j` is `block j`
  (naturals) and `rblock j` (reals); every statement quantifies over `j ≥ 2`
  (`B_0`, `B_1` and their exceptional prefix are not stated), except
  `27x+37 < 2^{j+6}` which is stated for `j ≥ 1` as in the card.
* Runs. A `j`-run is named by its entry index `a`: `IsRunEntry x₀ j a` says
  the `a`-th odd point lies in `B_j` and the previous one (if any) does not; its
  dwell is `dwell x₀ j a`, the least `L` whose `(a+L)`-th odd point leaves `B_j`
  (it exists for distinct-values orbits); `runWord x₀ j a` is the list of
  `vexp` of the `L-1` internal odd points. `R_j(L)` is `(runsGE x₀ j L).ncard`;
  finiteness of every counted set is stated beside the bound.
* (a). The `v = 1` step is the map `(3x+1)/2` on every odd `x ∈ B_j`; the
  `v = 2` step is `(3x+1)/4` under `vexp x = 2`; `v ≥ 3` is
  `(3x+1)/2^{vexp x} < 2^j`. The complement identity is stated for every
  natural `x`. The forced letter is: if `syracuse x ∈ B_j` (the run continues)
  then the letter `vexp x` is `1` for `x ≤ b_j` and `2` for `x > b_j`.
  `b_j = (2^{j+2}-2)/3` is ℕ division, the floor.
* (b). `ceil(m/2)` and `ceil(2m/3)` are the ℕ expressions `(m+1)/2` and
  `(2m+2)/3`; `E_min` is `Emin` with `floor(m/2) = m/2` in ℕ; `a`, `b` are
  `List.count 1`, `List.count 2` of the internal word; `E` is its sum; "internal
  T-length exactly E" is `oddTime x₀ (a+m) = oddTime x₀ a + E`. The no-`11`
  inequality `b_j < (3x+1)/2` is stated for every odd `x ∈ B_j`, the no-`222`
  inequality for every odd `x ∈ B_j`. "No 11, no 222" is `AdmWord`: letters in
  `{1,2}` and neither `[1,1]` nor `[2,2,2]` is an infix.
* (c). Lemma T: the map is read through Core's `parityVec`; the first
  conjunct says `x ≡ y (mod 2^N)` iff the parity vectors of `x`, `y` agree
  (the map is well defined and injective on `Z/2^N`), the second that every
  vector in `{0,1}^N` occurs (surjective). `prefixPin` takes two distinct-values
  orbits (the same orbit included). `W(m)` is `wordCount m`, the cardinality of
  the set of `AdmWord`s of length `m`; its values, recurrence and bound are
  stated in `wordCountLaw`. The run-count law reads `max(1, 2^{j+1-E_min(L)})`
  as a real with integer exponent (`zpow`).
* (d). `delta` uses real powers (`rpow`) and `Real.sqrt`. `L` ranges over
  positive integers in the `R_j(L) <= 2^{j+5/2} q^{L-1}` bound (`L = 1`
  included, `R_j(1) <= 2^{j-1}`), and `L_0` over positive integers in the mass
  bound. The block-`j` mass is a `finsum` over the finite set of runs with
  `L_0 <= dwell < L*(j)`, divided by `2^j`. The certificates are
  `(4/3) 2^{-3/2} = sqrt2/3`, `q^2 = 2/9`, `2/9 < 1/4`. "Summed over blocks it
  bounds nothing" is rendered as: the constant `delta L₀` is not summable over
  `j`.
* (e). A hover run is an entry with `Lstar j <= dwell`. The unique-representative
  clause is: two hover runs of one block with the same length-`(L*(j)-1)`
  prefix have the same entry value. `H_j` is `(runsGE x₀ j (Lstar j)).ncard`;
  the "rarity of `2^{-(18/25) j}` against block capacity" is the real identity
  `6 2^{(7/25)(j+1)} / 2^j = 6 2^{7/25} 2^{-(18/25) j}`; the integer
  certificate is `2^79 < 3^50`. "An individual hover run's dwell is NOT bounded
  here" is the content of (f), not a separate statement.
* (f). A letter word `w` is realized by a real `x` when all `|w|+1` points
  `x, step_{w_0} x, ...` lie in `rblock j` (`realizes`); the word fence says
  arbitrarily long words over `{1,2}` have an open interval of realizers. The
  region-forced letter, the coding by the perturbed circle map (`circleMap`,
  `t = log2 x - j`, letter `1 +` the wrap count `floor(t + (log2 3 - 1) +
  corr)`) and the correction bound `0 < corr <= log2(1 + 2^{-j}/3)` are stated
  for every real in-block step (`corridorCoding`), `cj j` being the real
  threshold `(2^{j+2}-1)/3`. "Not an exact rotation coding" is
  `notRotationCoding`: for each `j` there is `n₀` such that no realized word of
  length `>= n₀` equals the first letters `rotWord θ n` of the corridor coding
  of the rotation by `log2 3 - 1` from any real phase `θ`.
* The GUARD sentence (strip-language results of the L320 lane do not cap odd-point
  block dwells, and nothing in the claim consumes L320) is a statement about
  another lane's results and the claim's own dependencies, not a mathematical
  assertion about the objects above; it is not rendered. Its mathematical
  content is the width-1 corridor of (f).
-/
import Mathlib
import Collatz.Core

namespace Collatz.L329

open Real

/-! The setting: blocks, Syracuse sequence of a positive orbit, runs -/

/-- `B_j = [2^j, 2^{j+1})` as a set of naturals. -/
def block (j : ℕ) : Set ℕ :=
  Set.Ico (2 ^ j) (2 ^ (j + 1))

/-- `b_j = floor((2^{j+2} - 2)/3)` (ℕ division is the floor). -/
def bj (j : ℕ) : ℕ :=
  (2 ^ (j + 2) - 2) / 3

/-- The step exponent `v = v_2(3x+1)` of the Syracuse step
`x -> (3x+1)/2^v`. -/
def vexp (x : ℕ) : ℕ :=
  padicValNat 2 (3 * x + 1)

/-- The orbit time of the `k`-th odd point (counting from `k = 0`) of the
`T`-orbit of `x₀`: the `k`-th natural `n` with `T^n(x₀)` odd. -/
noncomputable def oddTime (x₀ k : ℕ) : ℕ :=
  Nat.nth (fun n => collatzT^[n] x₀ % 2 = 1) k

/-- The Syracuse sequence of the orbit of `x₀`: its `k`-th odd point. -/
noncomputable def synSeq (x₀ k : ℕ) : ℕ :=
  collatzT^[oddTime x₀ k] x₀

/-- A positive `T`-orbit with pairwise distinct values. -/
def DistinctOrbit (x₀ : ℕ) : Prop :=
  0 < x₀ ∧ Function.Injective fun n => collatzT^[n] x₀

/-- `a` is the entry index of a `j`-run: the `a`-th odd point lies in `B_j`
and the previous odd point (if any) does not, so the run is the maximal
stretch of consecutive odd points in `B_j` starting at `a`. -/
def IsRunEntry (x₀ j a : ℕ) : Prop :=
  synSeq x₀ a ∈ block j ∧ (0 < a → synSeq x₀ (a - 1) ∉ block j)

/-- The dwell `L` of the run entered at `a`: the number of consecutive odd
points in `B_j` from `a` on (the least `L` whose `(a+L)`-th odd point leaves
`B_j`; the junk value `0` of `sInf ∅` is not met for distinct-values
orbits). -/
noncomputable def dwell (x₀ j a : ℕ) : ℕ :=
  sInf {L | synSeq x₀ (a + L) ∉ block j}

/-- The internal word of the run of dwell `L` entered at `a`: the
`v`-values of its `L - 1` internal odd steps. -/
noncomputable def internalWord (x₀ a L : ℕ) : List ℕ :=
  (List.range (L - 1)).map fun i => vexp (synSeq x₀ (a + i))

/-- The internal word of the `j`-run entered at `a`. -/
noncomputable def runWord (x₀ j a : ℕ) : List ℕ :=
  internalWord x₀ a (dwell x₀ j a)

/-- The entry indices of `j`-runs of dwell at least `L`; `R_j(L)` is its
cardinality. -/
def runsGE (x₀ j L : ℕ) : Set ℕ :=
  {a | IsRunEntry x₀ j a ∧ L ≤ dwell x₀ j a}

/-- Words over `{1,2}` with no `11` and no `222`. -/
def AdmWord (w : List ℕ) : Prop :=
  (∀ v ∈ w, v = 1 ∨ v = 2) ∧ ¬ [1, 1] <:+: w ∧ ¬ [2, 2, 2] <:+: w

/-- `W(m)`: the number of words over `{1,2}` of length `m` with no `11` and
no `222`. -/
noncomputable def wordCount (m : ℕ) : ℕ :=
  {w : List ℕ | w.length = m ∧ AdmWord w}.ncard

/-- `E_min(L) = m + floor(m/2)` with `m = L - 1`. -/
def Emin (L : ℕ) : ℕ :=
  (L - 1) + (L - 1) / 2

/-- `L*(j) = min{L : E_min(L) >= j+1}`. -/
noncomputable def Lstar (j : ℕ) : ℕ :=
  sInf {L | j + 1 ≤ Emin L}

/-- `delta(L_0) = 2^{5/2} (L_0+1) (sqrt2/3)^{L_0-1}`. -/
noncomputable def delta (L₀ : ℕ) : ℝ :=
  (2 : ℝ) ^ ((5 : ℝ) / 2) * ((L₀ : ℝ) + 1) * (√2 / 3) ^ (L₀ - 1)

/-! The real in-block dynamics of part (f) -/

/-- `B_j = [2^j, 2^{j+1})` as a set of reals. -/
def rblock (j : ℕ) : Set ℝ :=
  Set.Ico ((2 : ℝ) ^ j) ((2 : ℝ) ^ (j + 1))

/-- The real letter step `x -> (3x+1)/2^v`. -/
noncomputable def realStep (v : ℕ) (x : ℝ) : ℝ :=
  (3 * x + 1) / 2 ^ v

/-- `x` realizes the letter word `w` in `B_j`: all `|w| + 1` points
`x, step_{w_0} x, ...` lie in `B_j`. -/
noncomputable def realizes (j : ℕ) : List ℕ → ℝ → Prop
  | [], x => x ∈ rblock j
  | v :: w, x => x ∈ rblock j ∧ realizes j w (realStep v x)

/-- The real threshold `c_j = (2^{j+2} - 1)/3`. -/
noncomputable def cj (j : ℕ) : ℝ :=
  ((2 : ℝ) ^ (j + 2) - 1) / 3

/-- The correction `log2(1 + 1/(3x))`. -/
noncomputable def corr (x : ℝ) : ℝ :=
  logb 2 (1 + 1 / (3 * x))

/-- The perturbed circle map
`t -> t + (log2 3 - 1) + log2(1 + 2^{-(j+t)}/3) mod 1`. -/
noncomputable def circleMap (j : ℕ) (t : ℝ) : ℝ :=
  Int.fract (t + (logb 2 3 - 1) + logb 2 (1 + (2 : ℝ) ^ (-((j : ℝ) + t)) / 3))

/-- The first `n` letters of the width-1 corridor coding (`1 +` the number of
wraps in each step) of the rotation by `log2 3 - 1` from phase `θ`. -/
noncomputable def rotWord (θ : ℝ) (n : ℕ) : List ℕ :=
  (List.range n).map fun i : ℕ =>
    (⌊θ + ((i : ℝ) + 1) * (logb 2 3 - 1)⌋ - ⌊θ + (i : ℝ) * (logb 2 3 - 1)⌋ + 1).toNat

/-! The six parts -/

/-- (a) LETTER DICHOTOMY. -/
def letterDichotomy : Prop :=
  (∀ j : ℕ, 2 ≤ j → ∀ x : ℕ, Odd x → x ∈ block j →
      ((3 * x + 1) / 2 ∈ block j ↔ x ≤ bj j) ∧
      (¬ x ≤ bj j → (3 * x + 1) / 2 ∈ block (j + 1)) ∧
      (vexp x = 2 → ((3 * x + 1) / 4 ∈ block j ↔ bj j < x)) ∧
      (vexp x = 2 → x ≤ bj j → (3 * x + 1) / 4 ∈ block (j - 1)) ∧
      (3 ≤ vexp x → (3 * x + 1) / 2 ^ vexp x < 2 ^ j)) ∧
  (∀ j : ℕ, 2 ≤ j → ∀ x : ℕ, 2 ^ (j + 2) ≤ 3 * x + 1 ↔ bj j + 1 ≤ x) ∧
  (∀ j : ℕ, 2 ≤ j → ∀ x : ℕ, Odd x → x ∈ block j → syracuse x ∈ block j →
      (x ≤ bj j → vexp x = 1) ∧ (bj j < x → vexp x = 2))

/-- (b) SUBWORD EXCLUSIONS + v-SUM BRACKET. -/
def subwordExclusions : Prop :=
  (∀ j : ℕ, 2 ≤ j → ∀ x : ℕ, Odd x → x ∈ block j → bj j < (3 * x + 1) / 2) ∧
  (∀ j : ℕ, 1 ≤ j → ∀ x : ℕ, Odd x → x ∈ block j → 27 * x + 37 < 2 ^ (j + 6)) ∧
  ∀ x₀ : ℕ, DistinctOrbit x₀ → ∀ j : ℕ, 2 ≤ j → ∀ a : ℕ, IsRunEntry x₀ j a →
    AdmWord (runWord x₀ j a) ∧
    (runWord x₀ j a).count 1 ≤ ((dwell x₀ j a - 1) + 1) / 2 ∧
    (runWord x₀ j a).count 2 ≤ (2 * (dwell x₀ j a - 1) + 2) / 3 ∧
    Emin (dwell x₀ j a) ≤ (runWord x₀ j a).sum ∧
    (runWord x₀ j a).sum ≤ (dwell x₀ j a - 1) + (2 * (dwell x₀ j a - 1) + 2) / 3 ∧
    oddTime x₀ (a + (dwell x₀ j a - 1)) = oddTime x₀ a + (runWord x₀ j a).sum

/-- (c) RESIDUE PINNING: Lemma T. -/
def lemmaT : Prop :=
  ∀ N : ℕ, 1 ≤ N →
    (∀ x y : ℕ, x ≡ y [MOD 2 ^ N] ↔ ∀ i : Fin N, parityVec x i = parityVec y i) ∧
    (∀ v : Fin N → Fin 2, ∃ x : ℕ, ∀ i : Fin N, parityVec x i = (v i : ℕ))

/-- (c) entries of runs sharing a length-`k` internal-word prefix agree
modulo `2^{E(prefix)}`. -/
def prefixPin : Prop :=
  ∀ x₀ x₁ : ℕ, DistinctOrbit x₀ → DistinctOrbit x₁ → ∀ j : ℕ, 2 ≤ j →
    ∀ a b : ℕ, IsRunEntry x₀ j a → IsRunEntry x₁ j b → ∀ k : ℕ,
      k ≤ dwell x₀ j a - 1 → k ≤ dwell x₁ j b - 1 →
      (runWord x₀ j a).take k = (runWord x₁ j b).take k →
      synSeq x₀ a ≡ synSeq x₁ b [MOD 2 ^ ((runWord x₀ j a).take k).sum]

/-- (c) the word count `W`: its values, its recurrence and its bound. -/
def wordCountLaw : Prop :=
  (wordCount 0 = 1 ∧ wordCount 1 = 2 ∧ wordCount 2 = 3 ∧ wordCount 3 = 4 ∧
    wordCount 4 = 5 ∧ wordCount 5 = 7 ∧ wordCount 6 = 9 ∧ wordCount 7 = 12) ∧
  (∀ m : ℕ, 4 ≤ m → wordCount m = wordCount (m - 2) + wordCount (m - 3)) ∧
  (∀ m : ℕ, (wordCount m : ℝ) ≤ 2 * (4 / 3 : ℝ) ^ m)

/-- (c) the run-count law `R_j(L) <= W(L-1) max(1, 2^{j+1-E_min(L)})`. -/
def runCountLaw : Prop :=
  ∀ x₀ : ℕ, DistinctOrbit x₀ → ∀ j : ℕ, 2 ≤ j → ∀ L : ℕ, 2 ≤ L →
    (runsGE x₀ j L).Finite ∧
    ((runsGE x₀ j L).ncard : ℝ) ≤
      (wordCount (L - 1) : ℝ) * max 1 ((2 : ℝ) ^ ((j : ℤ) + 1 - (Emin L : ℤ)))

/-- (d) PER-BLOCK LONG-DWELL SUPPRESSION. -/
def dwellSuppression : Prop :=
  (∀ x₀ : ℕ, DistinctOrbit x₀ → ∀ j : ℕ, 2 ≤ j → ∀ L : ℕ, 1 ≤ L → Emin L ≤ j + 1 →
      ((runsGE x₀ j L).ncard : ℝ) ≤ (2 : ℝ) ^ ((j : ℝ) + 5 / 2) * (√2 / 3) ^ (L - 1)) ∧
  ((4 / 3 : ℝ) * (2 : ℝ) ^ (-(3 / 2 : ℝ)) = √2 / 3 ∧ (√2 / 3 : ℝ) ^ 2 = 2 / 9 ∧
    (2 / 9 : ℝ) < 1 / 4) ∧
  (∀ x₀ : ℕ, DistinctOrbit x₀ → ∀ j : ℕ, 2 ≤ j → ∀ L₀ : ℕ, 1 ≤ L₀ →
      {a | IsRunEntry x₀ j a ∧ L₀ ≤ dwell x₀ j a ∧ dwell x₀ j a < Lstar j}.Finite ∧
      (∑ᶠ a ∈ {a | IsRunEntry x₀ j a ∧ L₀ ≤ dwell x₀ j a ∧ dwell x₀ j a < Lstar j},
          (dwell x₀ j a : ℝ)) / 2 ^ j ≤ delta L₀) ∧
  (delta 10 < 8 / 100 ∧ delta 15 < 1 / 400 ∧ delta 20 < 1 / 10000) ∧
  (∀ L₀ : ℕ, 1 ≤ L₀ → ¬ Summable fun _ : ℕ => delta L₀)

/-- (e) HOVER COUNT CAP. -/
def hoverCap : Prop :=
  (∀ x₀ : ℕ, DistinctOrbit x₀ → ∀ j : ℕ, 2 ≤ j → ∀ a b : ℕ,
      IsRunEntry x₀ j a → Lstar j ≤ dwell x₀ j a →
      IsRunEntry x₀ j b → Lstar j ≤ dwell x₀ j b →
      (runWord x₀ j a).take (Lstar j - 1) = (runWord x₀ j b).take (Lstar j - 1) →
      synSeq x₀ a = synSeq x₀ b) ∧
  (∀ x₀ : ℕ, DistinctOrbit x₀ → ∀ j : ℕ, 2 ≤ j →
      (runsGE x₀ j (Lstar j)).Finite ∧
      (runsGE x₀ j (Lstar j)).ncard ≤ wordCount (Lstar j - 1)) ∧
  (∀ j : ℕ, 2 ≤ j →
      (wordCount (Lstar j - 1) : ℝ) < 6 * (2 : ℝ) ^ ((7 / 25 : ℝ) * ((j : ℝ) + 1))) ∧
  (∀ j : ℕ, 6 * (2 : ℝ) ^ ((7 / 25 : ℝ) * ((j : ℝ) + 1)) / 2 ^ j =
      6 * (2 : ℝ) ^ (7 / 25 : ℝ) * (2 : ℝ) ^ (-(18 / 25 : ℝ) * (j : ℝ))) ∧
  (2 : ℕ) ^ 79 < 3 ^ 50

/-- (f) WORD-LEVEL FENCE: arbitrarily long in-block letter words have
nonempty real-interval realizer sets. -/
def wordFence : Prop :=
  ∀ j : ℕ, 2 ≤ j → ∀ M : ℕ, ∃ w : List ℕ, M ≤ w.length ∧ (∀ v ∈ w, v = 1 ∨ v = 2) ∧
    ∃ a b : ℝ, a < b ∧ ∀ x ∈ Set.Ioo a b, realizes j w x

/-- (f) the region-forced letter of a real in-block step and its coding by
the perturbed circle map: `t = log2 x - j` moves to `circleMap j t`, the
letter is `1 +` the wrap count, and the correction lies in
`(0, log2(1 + 2^{-j}/3)]`. -/
def corridorCoding : Prop :=
  ∀ j : ℕ, 2 ≤ j → ∀ (x : ℝ) (v : ℕ), x ∈ rblock j → realStep v x ∈ rblock j →
    (v = 1 ∨ v = 2) ∧ (x < cj j ↔ v = 1) ∧
    logb 2 (realStep v x) - j = circleMap j (logb 2 x - j) ∧
    ((v : ℤ) - 1 = ⌊(logb 2 x - j) + (logb 2 3 - 1) + corr x⌋) ∧
    0 < corr x ∧ corr x ≤ logb 2 (1 + 1 / (3 * (2 : ℝ) ^ j))

/-- (f) the letter sequence is not a coding of the rotation by `log2 3 - 1`:
for long enough in-block words, no phase's rotation coding is a realized
word. -/
def notRotationCoding : Prop :=
  ∀ j : ℕ, 2 ≤ j → ∃ n₀ : ℕ, ∀ w : List ℕ, n₀ ≤ w.length → (∃ x : ℝ, realizes j w x) →
    ∀ θ : ℝ, w ≠ rotWord θ w.length

/-- The full claim: parts (a) to (f). -/
def statement : Prop :=
  letterDichotomy ∧ subwordExclusions ∧
  (lemmaT ∧ prefixPin ∧ wordCountLaw ∧ runCountLaw) ∧
  dwellSuppression ∧ hoverCap ∧ (wordFence ∧ corridorCoding ∧ notRotationCoding)

end Collatz.L329
