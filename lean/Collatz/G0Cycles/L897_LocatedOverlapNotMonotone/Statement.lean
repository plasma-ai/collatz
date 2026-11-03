/-
Collatz/G0Cycles/L897_LocatedOverlapNotMonotone/Statement.lean -- the
statement of claim L897 (located overlap not monotone).

Wiki claim: wiki/theory/g0_cycles/L897_located_overlap_not_monotone.
Statement field: Define S(w)=sum_{i:w_i=1} 2^i 3^{sum_{h>i}w_h} and
T(w)=2S(w)-3(2^{|w|}-3^{|w|_1}). For A=2a, Delta=2^A-3^K>0,
N=binom(A,K), let f_j be the law of 3^{K-j}T(u) modulo Delta
on uniform length-a weight-j words, and g_j the law of
-2^a T(v) modulo Delta on uniform length-a weight-(K-j) words.
Put p_j=binom(a,j)binom(a,K-j)/N and, for a partition P of
{0,...,Delta-1}, Q(P)=Delta sum_j p_j sum_{I in P}
f_j(I)g_j(I)/|I|. For P_0 consisting of the whole residue set
and P_1 its two intervals of lengths floor(Delta/2) and
ceil(Delta/2), at (A,K)=(22,13) one has Q(P_0)=1 and
Q(P_1)=140322590112394027/140104585628461300>1.
The same failure occurs in a central fiber: at (A,K)=(30,18),
the functional Q_c(P)=Delta sum_{I in P} f_9(I)g_9(I)/|I|
has Q_c(P_0)=1 and
Q_c(P_1)=46308990820275318442/46308822592514664897>1.
Both cells satisfy 4/7<K/A<log_3(2) and Delta>=2^{A-1}.
These are actual unshifted carry laws, with their local conductor
offsets retained. [map: shortcut T]

Rendering notes:

* Words, weight and carry are L889's `Word`, `wt`, `S` (claim L889's
  statement module): a length-`a` word is `Fin a -> Bool` with first bit
  `w_0`, `wt` is `|w|_1`, and `S` is the card's carry sum. `half a k` is
  the set of length-`a` words of weight `k`. `T` is the card's `T` on
  length-`a` words, in ℤ.
* `A = 2a` is written `a + a`, so the cells `(A,K) = (22,13)` and
  `(30,18)` are `(a,K) = (11,13)` and `(15,18)`. `Delta` is the integer
  `2^A - 3^K`; "modulo Delta" is `Int.emod`, whose residues lie in
  `{0, ..., Delta-1}` since `Delta > 0` in both cells. The residue maps
  are `fRes` (`3^(K-j) T(u) mod Delta`) and `gRes`
  (`(-2^a) T(v) mod Delta`); "actual unshifted carry laws, with their
  local conductor offsets retained" is that `T` keeps the offset
  `-3(2^a - 3^weight)` and no translate of these maps is taken.
* A law is a measure on residues: `f_j(I)` is the probability that the
  residue of a uniform word of `half a j` lies in the residue set `I`,
  `#{u : fRes u ∈ I} / |half a j|` (`law`), and likewise `g_j(I)` on
  `half a (K - j)`. All laws, weights and functionals are exact
  rationals (ℚ), and `|I|` is the cardinality of `I`.
* A partition is a `Finset (Finset ℤ)` of residue sets; `Q` and `Q_c`
  are defined for any such family and evaluated at `P_0`, `P_1`.
  `sum_j` runs over `j = 0, ..., K` (so `K - j` is a genuine
  difference); the terms with an empty fiber (`j > a` or `K - j > a`)
  have `p_j = 0`. `P_0` is `{Ico 0 Delta}`. `P_1` is
  `{Ico 0 (Delta/2), Ico (Delta/2) Delta}` with `Delta/2` the floor
  (`Int.ediv`): the lower interval has length `floor(Delta/2)` and the
  upper one `ceil(Delta/2)`, the order the proof's `d_0 = floor(Delta/2)`
  and the retained checker's cut `x < Delta // 2` fix (`Delta` is odd,
  so the order matters).
* `Q_c` at `(A,K) = (30,18)` is `Qc 15 18 9`, the central fiber `j = 9`.
* The strip `4/7 < K/A < log_3(2)` is stated over ℝ with
  `Real.logb 3 2`; `Delta >= 2^(A-1)` is stated over ℤ, together with
  the setup's `Delta > 0` (`cellStrip`).
-/
import Collatz.G0Cycles.L889_CentralBalancedCarryEnvelope.Statement

namespace Collatz.L897

/-- The centered carry `T(w) = 2 S(w) - 3 (2^|w| - 3^|w|_1)` of a length-`a` word. -/
def T {a : ℕ} (w : L889.Word a) : ℤ := 2 * (L889.S w : ℤ) - 3 * (2 ^ a - 3 ^ L889.wt w)

/-- The conductor `Delta = 2^A - 3^K` with `A = a + a`. -/
def Delta (a K : ℕ) : ℤ := 2 ^ (a + a) - 3 ^ K

/-- The left located residue `3^(K-j) T(u) mod Delta`. -/
def fRes (a K j : ℕ) (u : L889.Word a) : ℤ := 3 ^ (K - j) * T u % Delta a K

/-- The right located residue `-2^a T(v) mod Delta`. -/
def gRes (a K : ℕ) (v : L889.Word a) : ℤ := (-(2 ^ a)) * T v % Delta a K

/-- The law of the residue map `φ` under the uniform measure on `s`,
evaluated on the residue set `I`. -/
def law {a : ℕ} (s : Finset (L889.Word a)) (φ : L889.Word a → ℤ) (I : Finset ℤ) : ℚ :=
  ((s.filter fun w => φ w ∈ I).card : ℚ) / s.card

/-- `f_j(I)`: the law of `3^(K-j) T(u) mod Delta` on uniform weight-`j` half-words. -/
def f (a K j : ℕ) (I : Finset ℤ) : ℚ := law (L889.half a j) (fRes a K j) I

/-- `g_j(I)`: the law of `-2^a T(v) mod Delta` on uniform weight-`(K-j)` half-words. -/
def g (a K j : ℕ) (I : Finset ℤ) : ℚ := law (L889.half a (K - j)) (gRes a K) I

/-- The hypergeometric weight `p_j = binom(a,j) binom(a,K-j) / binom(A,K)`. -/
def p (a K j : ℕ) : ℚ := ((a.choose j : ℚ) * a.choose (K - j)) / (a + a).choose K

/-- The located coarse overlap
`Q(P) = Delta sum_j p_j sum_{I in P} f_j(I) g_j(I) / |I|`. -/
def Q (a K : ℕ) (P : Finset (Finset ℤ)) : ℚ :=
  (Delta a K : ℚ) * ∑ j ∈ Finset.range (K + 1),
    p a K j * ∑ I ∈ P, f a K j I * g a K j I / I.card

/-- The fiber functional `Q_c(P) = Delta sum_{I in P} f_j(I) g_j(I) / |I|`. -/
def Qc (a K j : ℕ) (P : Finset (Finset ℤ)) : ℚ :=
  (Delta a K : ℚ) * ∑ I ∈ P, f a K j I * g a K j I / I.card

/-- `P_0`: the whole residue set `{0, ..., Delta-1}`. -/
def P0 (a K : ℕ) : Finset (Finset ℤ) := {Finset.Ico 0 (Delta a K)}

/-- `P_1`: the lower interval of length `floor(Delta/2)` and the upper one of
length `ceil(Delta/2)`. -/
def P1 (a K : ℕ) : Finset (Finset ℤ) :=
  {Finset.Ico 0 (Delta a K / 2), Finset.Ico (Delta a K / 2) (Delta a K)}

/-- The cell conditions: `Delta > 0`, the strip `4/7 < K/A < log_3(2)` and
the deep conductor `Delta >= 2^(A-1)`, with `A = a + a`. -/
def cellStrip (a K : ℕ) : Prop :=
  0 < Delta a K ∧
    (4 : ℝ) / 7 < (K : ℝ) / ((a + a : ℕ) : ℝ) ∧
    (K : ℝ) / ((a + a : ℕ) : ℝ) < Real.logb 3 2 ∧
    (2 : ℤ) ^ (a + a - 1) ≤ Delta a K

/-- The wiki statement of claim L897. -/
def statement : Prop :=
  (Q 11 13 (P0 11 13) = 1 ∧
    Q 11 13 (P1 11 13) = 140322590112394027 / 140104585628461300 ∧
    1 < Q 11 13 (P1 11 13)) ∧
  (Qc 15 18 9 (P0 15 18) = 1 ∧
    Qc 15 18 9 (P1 15 18) = 46308990820275318442 / 46308822592514664897 ∧
    1 < Qc 15 18 9 (P1 15 18)) ∧
  cellStrip 11 13 ∧ cellStrip 15 18

end Collatz.L897
