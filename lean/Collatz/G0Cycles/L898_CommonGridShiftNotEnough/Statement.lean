/-
Collatz/G0Cycles/L898_CommonGridShiftNotEnough/Statement.lean -- the
statement of claim L898 (common grid shift not enough).

Wiki claim: wiki/theory/g0_cycles/L898_common_grid_shift_not_enough.
Statement field: Let A=30, K=18, a=15, D=2^30-3^18=686321335, U=2^30,
N=binom(30,18)=86493225, and T(w)=2S(w)-3(2^{|w|}-3^{|w|_1}),
where S(w)=sum_{i:w_i=1}2^i3^{sum_{h>i}w_h}.
Let f_j be the law of 3^{18-j}T(u) modulo D and g_j the law of
-2^15 T(v) modulo D for independent uniform half-words of weights
j and 18-j. Embed their representatives in {0,...,U-1}.
For an integer t and a width n dividing U, let P_{n,t} be the
cyclic partition obtained by translating the width-n dyadic cells
by t, and put Q_n(t)=D sum_j p_j sum_{I in P_{n,t}}
f_j(I)g_j(I)/n, where p_j=binom(15,j)binom(15,18-j)/N.
Then Q_4(t)>=19609181/9884940>1 for every integer t.
For Q_{c,n}(t)=D sum_{I in P_{n,t}} f_9(I)g_9(I)/n one also
has Q_{c,16}(t)>=19609181/11451440>1 for every integer t.
The cell lies on 4/7<K/A<log_3(2), D>=2^{A-1}.
Translating both laws or their common grid leaves the actual
equality event unchanged. [map: shortcut T]

Rendering notes:

* Words, weight and carry are L889's `Word`, `wt`, `S` (claim L889's
  statement module): a length-`a` word is `Fin a -> Bool` with first bit
  `w_0` (the card's composition order), `wt` is `|w|_1`, and `S` is the
  card's carry sum. `half a k` is the set of length-`a` words of weight
  `k`. `T` is the card's `T` on length-`a` words, in ℤ. The vocabulary
  `T`, `D`, `fRes`, `gRes`, `law`, `f`, `g`, `p` mirrors claim L897's
  statement module.
* The cell is parametrized as in L897: `A = 2a` is written `a + a`, and
  the claim's cell is `(a, K) = (15, 18)`. `D` is the integer
  `2^A - 3^K` and `U` the integer `2^A`; the setup's literal values
  `D = 686321335` and `N = binom(30,18) = 86493225`, and that the two
  widths used divide `U`, are stated as conjuncts.
* "modulo D" is `Int.emod`, whose residues lie in `{0, ..., D-1}` since
  `D > 0`; these representatives already lie in `{0, ..., U-1}`, which is
  the embedding. The residue maps are `fRes` (`3^(K-j) T(u) mod D`) and
  `gRes` (`(-2^a) T(v) mod D`).
* A law is a measure on residues: `f_j(I)` is the probability that the
  residue of a uniform word of `half a j` lies in the residue set `I`,
  `#{u : fRes u ∈ I} / |half a j|` (`law`), and likewise `g_j(I)` on
  `half a (K - j)`. All laws, weights and functionals are exact
  rationals (ℚ).
* The width-`n` dyadic cells are `[k n, (k+1) n)` for `k < U/n`; the
  cell translated by `t` is its image under `y ↦ (y + t) mod U` in
  `{0, ..., U-1}` (`cell`), and `P_{n,t}` is the finite set of these
  `U/n` translated cells (`grid`). `Q` and `Q_c` are defined for every
  width `n` and every integer `t`, and are evaluated at `n = 4` and
  `n = 16`, which divide `U`.
* `sum_j` runs over `j = 0, ..., K` (so `K - j` is a genuine
  difference); the terms with an empty fiber (`j > a` or `K - j > a`)
  have `p_j = 0`. `Q_{c,16}` is `Qc 15 18 9 16`, the central fiber
  `j = 9`.
* The strip `4/7 < K/A < log_3(2)` is stated over ℝ with
  `Real.logb 3 2`; `D >= 2^(A-1)` is stated over ℤ, together with the
  setup's `D > 0` (`cellStrip`).
* "Translating both laws or their common grid leaves the actual
  equality event unchanged" is `translationInvariant`: for every fiber
  `j` and every integer `t`, the set of pairs `(u, v)` whose residues
  agree after the common translation `x ↦ (x + t) mod U` on
  `{0, ..., U-1}` is exactly the set of pairs with equal residues.
  Translating the common grid by `t` moves no residue (a cell of
  `P_{n,t}` contains `x` exactly when the corresponding cell of
  `P_{n,0}` contains `(x - t) mod U`), so it is the common translation
  by `-t`, covered since `t` ranges over all integers; the event
  `x = y` itself does not mention the grid.
-/
import Collatz.G0Cycles.L889_CentralBalancedCarryEnvelope.Statement

namespace Collatz.L898

/-- The centered carry `T(w) = 2 S(w) - 3 (2^|w| - 3^|w|_1)` of a length-`a` word. -/
def T {a : ℕ} (w : L889.Word a) : ℤ := 2 * (L889.S w : ℤ) - 3 * (2 ^ a - 3 ^ L889.wt w)

/-- The conductor `D = 2^A - 3^K` with `A = a + a`. -/
def D (a K : ℕ) : ℤ := 2 ^ (a + a) - 3 ^ K

/-- The padded modulus `U = 2^A` with `A = a + a`. -/
def U (a : ℕ) : ℤ := 2 ^ (a + a)

/-- The left located residue `3^(K-j) T(u) mod D`. -/
def fRes (a K j : ℕ) (u : L889.Word a) : ℤ := 3 ^ (K - j) * T u % D a K

/-- The right located residue `-2^a T(v) mod D`. -/
def gRes (a K : ℕ) (v : L889.Word a) : ℤ := (-(2 ^ a)) * T v % D a K

/-- The law of the residue map `φ` under the uniform measure on `s`,
evaluated on the residue set `I`. -/
def law {a : ℕ} (s : Finset (L889.Word a)) (φ : L889.Word a → ℤ) (I : Finset ℤ) : ℚ :=
  ((s.filter fun w => φ w ∈ I).card : ℚ) / s.card

/-- `f_j(I)`: the law of `3^(K-j) T(u) mod D` on uniform weight-`j` half-words. -/
def f (a K j : ℕ) (I : Finset ℤ) : ℚ := law (L889.half a j) (fRes a K j) I

/-- `g_j(I)`: the law of `-2^a T(v) mod D` on uniform weight-`(K-j)` half-words. -/
def g (a K j : ℕ) (I : Finset ℤ) : ℚ := law (L889.half a (K - j)) (gRes a K) I

/-- The hypergeometric weight `p_j = binom(a,j) binom(a,K-j) / binom(A,K)`. -/
def p (a K j : ℕ) : ℚ := ((a.choose j : ℚ) * a.choose (K - j)) / (a + a).choose K

/-- The width-`n` dyadic cell `[k n, (k+1) n)` translated by `t` on the
cyclic residue set `{0, ..., U-1}`. -/
def cell (a n : ℕ) (t : ℤ) (k : ℕ) : Finset ℤ :=
  (Finset.Ico ((k * n : ℕ) : ℤ) (((k + 1) * n : ℕ) : ℤ)).image fun y => (y + t) % U a

/-- `P_{n,t}`: the `U/n` width-`n` dyadic cells translated by `t`. -/
def grid (a n : ℕ) (t : ℤ) : Finset (Finset ℤ) :=
  (Finset.range (2 ^ (a + a) / n)).image (cell a n t)

/-- The shifted-grid coarse overlap
`Q_n(t) = D sum_j p_j sum_{I in P_{n,t}} f_j(I) g_j(I) / n`. -/
def Q (a K n : ℕ) (t : ℤ) : ℚ :=
  (D a K : ℚ) * ∑ j ∈ Finset.range (K + 1),
    p a K j * ∑ I ∈ grid a n t, f a K j I * g a K j I / n

/-- The fiber functional `Q_{c,n}(t) = D sum_{I in P_{n,t}} f_j(I) g_j(I) / n`. -/
def Qc (a K j n : ℕ) (t : ℤ) : ℚ :=
  (D a K : ℚ) * ∑ I ∈ grid a n t, f a K j I * g a K j I / n

/-- The cell conditions: `D > 0`, the strip `4/7 < K/A < log_3(2)` and
the deep conductor `D >= 2^(A-1)`, with `A = a + a`. -/
def cellStrip (a K : ℕ) : Prop :=
  0 < D a K ∧
    (4 : ℝ) / 7 < (K : ℝ) / ((a + a : ℕ) : ℝ) ∧
    (K : ℝ) / ((a + a : ℕ) : ℝ) < Real.logb 3 2 ∧
    (2 : ℤ) ^ (a + a - 1) ≤ D a K

/-- "Translating both laws or their common grid leaves the actual equality
event unchanged": in every fiber, a common translation `x ↦ (x + t) mod U`
of the two residues keeps exactly the pairs with equal residues. -/
def translationInvariant (a K : ℕ) : Prop :=
  ∀ j : ℕ, ∀ t : ℤ,
    ((L889.half a j ×ˢ L889.half a (K - j)).filter fun uv =>
        (fRes a K j uv.1 + t) % U a = (gRes a K uv.2 + t) % U a) =
      (L889.half a j ×ˢ L889.half a (K - j)).filter fun uv =>
        fRes a K j uv.1 = gRes a K uv.2

/-- The wiki statement of claim L898. -/
def statement : Prop :=
  (D 15 18 = 686321335 ∧ (30 : ℕ).choose 18 = 86493225 ∧
    (4 : ℤ) ∣ U 15 ∧ (16 : ℤ) ∣ U 15) ∧
  ((∀ t : ℤ, (19609181 / 9884940 : ℚ) ≤ Q 15 18 4 t) ∧
    (1 : ℚ) < 19609181 / 9884940) ∧
  ((∀ t : ℤ, (19609181 / 11451440 : ℚ) ≤ Qc 15 18 9 16 t) ∧
    (1 : ℚ) < 19609181 / 11451440) ∧
  cellStrip 15 18 ∧ translationInvariant 15 18

end Collatz.L898
