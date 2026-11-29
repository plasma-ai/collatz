/-
Collatz/G0Cycles/L9073_VariableHeightDivisorTransport/Statement.lean -- the
statement of claim L9073 (variable-height divisor transport).

Wiki claim: wiki/theory/g0_cycles/L9073_variable_height_divisor_transport.
Statement field: Let e be a nonempty positive-exponent word, K its length, A its total,
D=2^A-3^K>0, N its cyclic numerator, G=gcd(N,D), delta=D/G,
and X_i=N(rotation_i(e))/G. Fix L>=1, q=2^L, cyclic heights
0<=h_i<=L, and positive target exponents f_i=e_i+h_(i+1)-h_i.
Writing S_i=sum_(j<i)e_j and r_i=3^(K-1-i)2^S_i, put
M=sum_i 2^h_i r_i and P=qN-M. Then M=2^h_0 N(f), and
G|N(f) iff G|M iff G|P. Under this full-divisor condition,
Y_i=N(rotation_i(f))/G are positive odd integers and
C_i=qX_i-2^h_i Y_i obey
2^e_i C_(i+1)=3C_i+delta(q-2^h_i).
If some h_i<L, then 0<C_i<qX_i at every phase.
Conversely, a positive closed integer carry with 0<C_0<qX_0,
exact divisions, decoded heights h(C)=v_2(C) when v_2(C)<L,
h(C)=L when v_2(C)>L or C=0, forbidden v_2(C)=L,
and f_i>=1 gives exactly such a positive same-cell target.
Its full gcd is gcd(N(f),D)=G*gcd(Y_0,delta). Ordinary closure
is therefore preserved when the complete source has actual delta=1.

Rendering notes:

* Words and cyclic sequences are functions `ℕ → ℕ` that are `K`-periodic
  (`e (i + K) = e i`), so "cyclic" indices, `rotation_i` and the phase
  `i + 1` wrap by periodicity; "nonempty" is `0 < K`, "positive exponent"
  is `0 < e i`. Phases `i` range over all of `ℕ`, which is the same
  statement as `i < K` by periodicity; the sums defining `A`, `N`, `M`
  run over `i < K`. The hypothesis "some `h_i < L`" is `∃ i < K`.
* `N`, `D`, `G`, `delta`, `X_i`, `Y_i`, `r_i`, `M` are natural-number
  quantities pinned by defining equations (`Source`, the equations of
  `forward`); `D = 2^A - 3^K` is the truncated difference, exact under
  `3^K < 2^A`. `X_i = N(rotation_i(e)) / G` and `Y_i` are natural
  divisions; that they are exact is part of the conclusion
  (`G ∣ N(rotation_i f)`). `P` and the carries `C_i` live in `ℤ`.
* Heights are `K`-periodic with `h_i ≤ L`; `f_i = e_i + h_{i+1} - h_i`
  is rendered without truncation as `f i + h i = e i + h (i + 1)`
  with `0 < f i`.
* "Then M = 2^h_0 N(f), and G|N(f) iff G|M iff G|P" is the first
  conjunct; "Under this full-divisor condition" is the hypothesis
  `G ∣ N(f)` of the second; "Y_i are positive odd integers" is
  `G ∣ N(rotation_i f) ∧ Odd (Y i) ∧ 0 < Y i`.
* Converse: "closed integer carry" is a `K`-periodic `C : ℕ → ℤ`;
  "exact divisions" is the recurrence `2^e_i C_(i+1) = 3 C_i +
  delta (q - 2^h_i)` in `ℤ` with the decoded heights; "positive" is
  `0 < C_0` (positivity at every phase is a consequence). The decoder
  is `decodeHeight` (`C = 0` and `v_2(C) > L` give `L`), `v_2` is
  `padicValInt 2`, and "forbidden v_2(C) = L" is the hypothesis on
  nonzero `C i`. "A positive same-cell target" is: heights at most
  `L`, total `A`, `G ∣ N(f)`, and the positive odd `Y_i` with
  `C_i = q X_i - 2^h_i Y_i`. "Its full gcd" is
  `gcd(N(f), D) = G * gcd(Y_0, delta)`, with `N(f) = G Y_0`;
  "ordinary closure is preserved when delta = 1" is `D ∣ N(f)`.
-/
import Mathlib.NumberTheory.Padics.PadicVal.Basic
import Mathlib.Algebra.BigOperators.Intervals

namespace Collatz.L9073

open Finset

/-- `S_i = SUM_{j<i} w_j`, the prefix sum of the letters of `w`. -/
def partialSum (w : ℕ → ℕ) (i : ℕ) : ℕ :=
  ∑ j ∈ range i, w j

/-- The cyclic numerator `N(w) = SUM_{i<K} 3^{K-1-i} 2^{S_i}` of the
length-`K` word read off `w`. -/
def cyclicNumerator (K : ℕ) (w : ℕ → ℕ) : ℕ :=
  ∑ i ∈ range K, 3 ^ (K - 1 - i) * 2 ^ partialSum w i

/-- `rotation_i(w)`, the cyclic shift of `w` by `i` places. -/
def rotation (w : ℕ → ℕ) (i : ℕ) : ℕ → ℕ :=
  fun j => w (i + j)

/-- The decoded height `h(C)` at level `L`: `v_2(C)` when
`v_2(C) < L`, and `L` when `v_2(C) > L` or `C = 0` (the value
`v_2(C) = L` is excluded by a hypothesis of the converse, the
decoder returns `L` on it as well). -/
def decodeHeight (L : ℕ) (C : ℤ) : ℕ :=
  if C ≠ 0 ∧ padicValInt 2 C < L then padicValInt 2 C else L

/-- The complete source: a nonempty positive-exponent word `e` of
length `K` (a `K`-periodic sequence), its total `A`, `D = 2^A - 3^K > 0`,
its cyclic numerator `N`, `G = gcd(N, D)`, `delta = D / G`, and the
labels `X_i = N(rotation_i(e)) / G`. -/
structure Source (K : ℕ) (e : ℕ → ℕ) (A D N G δ : ℕ) (X : ℕ → ℕ) : Prop where
  K_pos : 0 < K
  periodic : ∀ i, e (i + K) = e i
  pos : ∀ i, 0 < e i
  total : A = ∑ i ∈ range K, e i
  D_pos : 3 ^ K < 2 ^ A
  denom : D = 2 ^ A - 3 ^ K
  numer : N = cyclicNumerator K e
  gcd : G = Nat.gcd N D
  delta : δ = D / G
  label : ∀ i, X i = cyclicNumerator K (rotation e i) / G

/-- The forward direction: for cyclic heights `h_i ≤ L` (a
`K`-periodic sequence) and positive target exponents
`f_i = e_i + h_{i+1} - h_i`, the weighted numerator
`M = SUM_i 2^{h_i} r_i` equals `2^{h_0} N(f)`, the three divisibilities
agree, and under `G | N(f)` the labels `Y_i` of the target are positive
odd integers whose carries `C_i = q X_i - 2^{h_i} Y_i` obey the
recurrence, with `0 < C_i < q X_i` when some `h_i < L`. -/
def forward : Prop :=
  ∀ (K : ℕ) (e : ℕ → ℕ) (A D N G δ : ℕ) (X : ℕ → ℕ),
    Source K e A D N G δ X →
    ∀ (L q : ℕ) (h f r : ℕ → ℕ) (M : ℕ) (P : ℤ),
      1 ≤ L → q = 2 ^ L →
      (∀ i, h (i + K) = h i) → (∀ i, h i ≤ L) →
      (∀ i, 0 < f i) → (∀ i, f i + h i = e i + h (i + 1)) →
      (∀ i, r i = 3 ^ (K - 1 - i) * 2 ^ partialSum e i) →
      M = ∑ i ∈ range K, 2 ^ h i * r i → P = (q : ℤ) * N - M →
      (M = 2 ^ h 0 * cyclicNumerator K f ∧
        (G ∣ cyclicNumerator K f ↔ G ∣ M) ∧ (G ∣ M ↔ (G : ℤ) ∣ P)) ∧
      (G ∣ cyclicNumerator K f →
        ∀ (Y : ℕ → ℕ) (C : ℕ → ℤ),
          (∀ i, Y i = cyclicNumerator K (rotation f i) / G) →
          (∀ i, C i = (q : ℤ) * X i - 2 ^ h i * Y i) →
          (∀ i, G ∣ cyclicNumerator K (rotation f i) ∧ Odd (Y i) ∧ 0 < Y i) ∧
          (∀ i, 2 ^ e i * C (i + 1) = 3 * C i + δ * ((q : ℤ) - 2 ^ h i)) ∧
          ((∃ i < K, h i < L) → ∀ i, 0 < C i ∧ C i < (q : ℤ) * X i))

/-- The converse: a positive closed integer carry `C` (`K`-periodic)
with `0 < C_0 < q X_0`, exact divisions (`2^{e_i} C_{i+1} = 3 C_i +
delta (q - 2^{h_i})` in the integers), decoded heights `h_i = h(C_i)`,
forbidden `v_2(C_i) = L` and target exponents `f_i >= 1` gives exactly
such a positive same-cell target: heights at most `L`, total `A`,
the full divisor condition `G | N(f)` with every `Y_i` a positive odd
integer carrying `C_i = q X_i - 2^{h_i} Y_i`, `N(f) = G Y_0`, the full
gcd `gcd(N(f), D) = G gcd(Y_0, delta)`, and `D | N(f)` when
`delta = 1`. -/
def converse : Prop :=
  ∀ (K : ℕ) (e : ℕ → ℕ) (A D N G δ : ℕ) (X : ℕ → ℕ),
    Source K e A D N G δ X →
    ∀ (L q : ℕ) (C : ℕ → ℤ) (h f : ℕ → ℕ),
      1 ≤ L → q = 2 ^ L →
      (∀ i, C (i + K) = C i) →
      (∀ i, 2 ^ e i * C (i + 1) = 3 * C i + δ * ((q : ℤ) - 2 ^ h i)) →
      (∀ i, h i = decodeHeight L (C i)) →
      (∀ i, C i ≠ 0 → padicValInt 2 (C i) ≠ L) →
      0 < C 0 → C 0 < (q : ℤ) * X 0 →
      (∀ i, 0 < f i) → (∀ i, f i + h i = e i + h (i + 1)) →
      (∀ i, h i ≤ L) ∧ (∑ i ∈ range K, f i = A) ∧ G ∣ cyclicNumerator K f ∧
      ∀ Y : ℕ → ℕ, (∀ i, Y i = cyclicNumerator K (rotation f i) / G) →
        (∀ i, G ∣ cyclicNumerator K (rotation f i) ∧ Odd (Y i) ∧ 0 < Y i) ∧
        (∀ i, C i = (q : ℤ) * X i - 2 ^ h i * Y i) ∧
        cyclicNumerator K f = G * Y 0 ∧
        Nat.gcd (cyclicNumerator K f) D = G * Nat.gcd (Y 0) δ ∧
        (δ = 1 → D ∣ cyclicNumerator K f)

/-- The full claim: the forward transport and its exact converse. -/
def statement : Prop :=
  forward ∧ converse

end Collatz.L9073
