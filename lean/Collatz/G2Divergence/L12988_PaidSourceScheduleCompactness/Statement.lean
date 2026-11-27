/-
Collatz/G2Divergence/L12988_PaidSourceScheduleCompactness/Statement.lean --
the statement of claim L12988 (paid source exchanges and finite branching).

Wiki claim: wiki/theory/g2_divergence/L12988_paid_source_schedule_compactness.
Statement field: Fix n>=1 and its ordinary shortcut-three orbit X_t. Set s_t to the odd count,
2^t X_t=3^s_t n+C_t, and P_t=3^s_t/2^t. A primitive original (A,B) with
A>0 and An+B>0 corresponds to q=(An+B)/A. Its complete local value is
y_t=P_t q and leading coefficient a_t=den(P_t q). For q=2^e 3^f U/V
with U,V positive, coprime to each other and to6,
a_t=V 2^max(t-e,0) 3^max(-s_t-f,0).
For distinct q,q' with q'/q=R/S reduced, their primitive comparison triple
is (S,-R,R-S), up to overall sign. Writing CS=non6(RS(R-S)), their complete
price is Jstar=P_t q CS/S and Jstar/max(P_t q,P_t q')=CS/max(R,S).
The new non6 denominator divides V iff S0=non6(S) divides U; in that case
V'=V/gcd(V,R0), U'=U R0/(S0 gcd(V,R0)), where R0=non6(R).
Fix one initial row and payment cut, and fixed positive constants C_a,C_v.
Every tree of finite schedules at strictly increasing integer cuts, requiring
both rows of each edge to have leading <=C_a X_t^(3/2) and value in
(0,C_v X_t], is finitely branching. Any further exact edge restrictions are
allowed. This tree has arbitrarily long finite paths iff it has an infinite
cofinal path, with the same initial row and constants. No extension is asserted.

Rendering notes:

* `X n t` is the `collatzT`-orbit (`collatzT^[t] n`), `oddCount n t` is
  `s_t`, and `Cconst n t` is the integer `C_t` fixed by
  `2^t X_t = 3^s_t n + C_t`; `P n t = 3^s_t / 2^t` is a rational.
* A primitive original `(A, B)` is `IsOriginal n A B`
  (`A > 0`, `gcd(A, B) = 1`, `A n + B > 0`); `origQ` is
  `q = (A n + B) / A`. Rows are integer pairs `(A, B)`, not rationals.
* The transported row at cut `t` is `localRow`, the primitive form of
  `(2^t A, 3^s_t B - A C_t)` (division by the positive gcd; the leading
  coefficient is positive since `A > 0`). Its leading coefficient is
  `(localRow ..).1` and its value is `X_t + b/a`. Part
  `localPart` states that the value is `P_t q`, that the leading
  coefficient is `den(P_t q)` and the exponent formula for
  `q = 2^e 3^f U/V` (`e, f : ℤ`, `U, V` positive naturals coprime to
  each other and to 6; `max(t - e, 0)` and `max(-s_t - f, 0)` are
  integer maxima converted by `Int.toNat`).
* `non6 z = |z| / (2^v2 3^v3)` with `padicValNat` on `|z|`; it is applied
  to integers and, for the denominator/numerator of a rational, to the
  cast of `den` / to `num`.
* The comparison triple of two local rows `(a, b), (c, d)` at the same
  cut is the proof's `(cN, -aM, aM - cN) / g` with `N = aX_t + b`,
  `M = cX_t + d`, `g = gcd(cN, aM)` (`compTriple`); with `g > 0` it is
  exactly `(S, -R, R - S)` (the "up to overall sign" is not needed).
  Its complete price is `compPrice`, as in the proof: the product of the
  three `non6` coordinates times `g / (a c)`. `R / S` is a reduced
  fraction of positive naturals equal to `q' / q`; `q != q'` is `R != S`
  (hypothesis `q ≠ q'`). `CS = non6(R S (R - S))`.
* The admission part (`admissionPart`) takes `q = 2^e 3^f U/V` and
  `q' = q R / S` as rationals; `U', V'` are `non6` of the numerator and
  denominator of `q'` (so `q' = 2^e' 3^f' U'/V'` with `U', V'` coprime
  and prime to 6), `S0, R0` the `non6` of `S, R`; the displayed
  quotients are natural-number division (exact in that case).
* "Tree of finite schedules at strictly increasing integer cuts" is a
  prefix-closed set `T` of nonempty lists of vertices `(t, A, B)`
  (cut, row), starting at the fixed root `(t0, A0, B0)` and linked by
  `edgeOK`: an edge `(t, row) -> (t', row')` has `t < t'` and BOTH rows
  paid at the new cut `t'` (`rowPaid`): original, leading coefficient
  `<= C_a X_(t')^(3/2)` (real power), value in `(0, C_v X_(t')]`.
  `T` may be any such tree, which covers every further exact edge or
  history restriction. Finite branching is that every vertex of `T` has
  finitely many children in `T`. An "infinite cofinal path" is an
  infinite chain `f` from the root, all of whose finite prefixes lie in
  `T`, with cut times tending to infinity (automatic from strict
  increase); "arbitrarily long finite paths" is `∀ N, ∃ l ∈ T`,
  `N ≤ l.length`. The root need not itself satisfy `rowPaid`; it is
  required to be a primitive original.
-/
import Mathlib
import Collatz.Core

namespace Collatz.L12988

/-- The ordinary shortcut-three orbit `X_t` of `n`. -/
def X (n t : ℕ) : ℕ := collatzT^[t] n

/-- `s_t`: the number of odd orbit points among `X_0, ..., X_(t-1)`. -/
def oddCount (n t : ℕ) : ℕ := ∑ i ∈ Finset.range t, X n i % 2

/-- `C_t`, fixed by `2^t X_t = 3^s_t n + C_t`. -/
def Cconst (n t : ℕ) : ℤ := 2 ^ t * (X n t : ℤ) - 3 ^ oddCount n t * (n : ℤ)

/-- `P_t = 3^s_t / 2^t`. -/
def P (n t : ℕ) : ℚ := 3 ^ oddCount n t / 2 ^ t

/-- A primitive original `(A, B)`: `A > 0`, `gcd(A, B) = 1`, `A n + B > 0`. -/
def IsOriginal (n : ℕ) (A B : ℤ) : Prop :=
  0 < A ∧ Int.gcd A B = 1 ∧ 0 < A * n + B

/-- `q = (A n + B) / A`. -/
def origQ (n : ℕ) (A B : ℤ) : ℚ := ((A * n + B : ℤ) : ℚ) / (A : ℚ)

/-- The transported row at cut `t`: `(2^t A, 3^s_t B - A C_t)` divided by its
positive gcd. -/
def localRow (n t : ℕ) (A B : ℤ) : ℤ × ℤ :=
  let u : ℤ := 2 ^ t * A
  let v : ℤ := 3 ^ oddCount n t * B - A * Cconst n t
  (u / (Int.gcd u v : ℤ), v / (Int.gcd u v : ℤ))

/-- `non6 z = |z| / (2^v2(z) 3^v3(z))`. -/
def non6 (z : ℤ) : ℕ :=
  z.natAbs / (2 ^ padicValNat 2 z.natAbs * 3 ^ padicValNat 3 z.natAbs)

/-- The gcd `g = gcd(cN, aM)` of two local rows `(a, b), (c, d)` at value
`x = X_t`, with `N = a x + b`, `M = c x + d`. -/
def compGcd (a b c d x : ℤ) : ℕ := Int.gcd (c * (a * x + b)) (a * (c * x + d))

/-- The primitive comparison triple `(cN, -aM, aM - cN) / g`. -/
def compTriple (a b c d x : ℤ) : ℤ × ℤ × ℤ :=
  (c * (a * x + b) / (compGcd a b c d x : ℤ),
    -(a * (c * x + d)) / (compGcd a b c d x : ℤ),
    (a * (c * x + d) - c * (a * x + b)) / (compGcd a b c d x : ℤ))

/-- The complete price: the product of the three `non6` coordinates of the
triple, times `g / (a c)`. -/
def compPrice (a b c d x : ℤ) : ℚ :=
  ((compGcd a b c d x : ℚ) / ((a : ℚ) * c)) *
    ((non6 (compTriple a b c d x).1 * non6 (compTriple a b c d x).2.1 *
      non6 (compTriple a b c d x).2.2 : ℕ) : ℚ)

/-- Local rows, complete values, leading coefficients, and the exponent
formula for `a_t`. -/
def localPart : Prop :=
  ∀ n : ℕ, 1 ≤ n → ∀ (t : ℕ) (A B : ℤ), IsOriginal n A B →
    ((X n t : ℚ) + (localRow n t A B).2 / (localRow n t A B).1 =
        P n t * origQ n A B ∧
      (localRow n t A B).1 = ((P n t * origQ n A B).den : ℤ)) ∧
    ∀ (e f : ℤ) (U V : ℕ), 0 < U → 0 < V → Nat.Coprime U V → Nat.Coprime U 6 →
      Nat.Coprime V 6 → origQ n A B = (2 : ℚ) ^ e * 3 ^ f * U / V →
        (localRow n t A B).1 =
          (V : ℤ) * 2 ^ (max ((t : ℤ) - e) 0).toNat *
            3 ^ (max (-(oddCount n t : ℤ) - f) 0).toNat

/-- Comparison triple and complete price of two distinct originals at one cut. -/
def pricePart : Prop :=
  ∀ n : ℕ, 1 ≤ n → ∀ (t : ℕ) (A B A' B' : ℤ), IsOriginal n A B →
    IsOriginal n A' B' → origQ n A B ≠ origQ n A' B' →
    ∀ R S : ℕ, 0 < R → 0 < S → Nat.Coprime R S →
      origQ n A' B' / origQ n A B = (R : ℚ) / S →
      let a := (localRow n t A B).1
      let b := (localRow n t A B).2
      let c := (localRow n t A' B').1
      let d := (localRow n t A' B').2
      compTriple a b c d (X n t) = ((S : ℤ), -(R : ℤ), (R : ℤ) - S) ∧
        compPrice a b c d (X n t) =
          P n t * origQ n A B * non6 ((R : ℤ) * S * ((R : ℤ) - S)) / S ∧
        compPrice a b c d (X n t) /
            max (P n t * origQ n A B) (P n t * origQ n A' B') =
          (non6 ((R : ℤ) * S * ((R : ℤ) - S)) : ℚ) / max R S

/-- Admission of a new denominator. -/
def admissionPart : Prop :=
  ∀ (e f : ℤ) (U V : ℕ), 0 < U → 0 < V → Nat.Coprime U V → Nat.Coprime U 6 →
    Nat.Coprime V 6 → ∀ (q' : ℚ) (R S : ℕ), 0 < R → 0 < S → Nat.Coprime R S →
      q' = (2 : ℚ) ^ e * 3 ^ f * U / V * ((R : ℚ) / S) →
        (non6 (q'.den : ℤ) ∣ V ↔ non6 (S : ℤ) ∣ U) ∧
          (non6 (S : ℤ) ∣ U →
            non6 (q'.den : ℤ) = V / Nat.gcd V (non6 (R : ℤ)) ∧
              non6 q'.num =
                U * non6 (R : ℤ) / (non6 (S : ℤ) * Nat.gcd V (non6 (R : ℤ))))

/-- The row `(A, B)` at cut `t` is paid: it is original, its leading
coefficient is at most `C_a X_t^(3/2)` and its value lies in
`(0, C_v X_t]`. -/
def rowPaid (n : ℕ) (Ca Cv : ℝ) (t : ℕ) (A B : ℤ) : Prop :=
  IsOriginal n A B ∧
    ((localRow n t A B).1 : ℝ) ≤ Ca * (X n t : ℝ) ^ ((3 : ℝ) / 2) ∧
    0 < ((P n t * origQ n A B : ℚ) : ℝ) ∧
    ((P n t * origQ n A B : ℚ) : ℝ) ≤ Cv * (X n t : ℝ)

/-- A vertex is a cut with a row: `(t, A, B)`. -/
abbrev Vertex : Type := ℕ × ℤ × ℤ

/-- An edge `(t, row) -> (t', row')` of a schedule: `t < t'` and both rows
are paid at the new cut `t'`. -/
def edgeOK (n : ℕ) (Ca Cv : ℝ) (v w : Vertex) : Prop :=
  v.1 < w.1 ∧ rowPaid n Ca Cv w.1 v.2.1 v.2.2 ∧ rowPaid n Ca Cv w.1 w.2.1 w.2.2

/-- `T` is a tree of finite schedules from `root`: nonempty chains of edges
starting at `root`, closed under nonempty prefixes. -/
def IsScheduleTree (n : ℕ) (Ca Cv : ℝ) (root : Vertex) (T : Set (List Vertex)) :
    Prop :=
  (∀ l ∈ T, l.head? = some root ∧ List.IsChain (edgeOK n Ca Cv) l) ∧
    ∀ l ∈ T, ∀ l' : List Vertex, l' ≠ [] → l' <+: l → l' ∈ T

/-- Finite branching of every schedule tree, and arbitrarily long finite
paths iff an infinite cofinal path. -/
def compactnessPart : Prop :=
  ∀ n : ℕ, 1 ≤ n → ∀ Ca Cv : ℝ, 0 < Ca → 0 < Cv → ∀ (t0 : ℕ) (A0 B0 : ℤ),
    IsOriginal n A0 B0 → ∀ T : Set (List Vertex),
      IsScheduleTree n Ca Cv (t0, A0, B0) T →
        (∀ l ∈ T, {v : Vertex | l ++ [v] ∈ T}.Finite) ∧
          ((∀ N : ℕ, ∃ l ∈ T, N ≤ l.length) ↔
            ∃ f : ℕ → Vertex, f 0 = (t0, A0, B0) ∧
              (∀ i, edgeOK n Ca Cv (f i) (f (i + 1))) ∧
              Filter.Tendsto (fun i => (f i).1) Filter.atTop Filter.atTop ∧
              ∀ k, (List.range (k + 1)).map f ∈ T)

/-- The full claim: local rows and prices, comparison triples, admission of
a new denominator, and the finite-branching compactness. -/
def statement : Prop :=
  localPart ∧ pricePart ∧ admissionPart ∧ compactnessPart

end Collatz.L12988
