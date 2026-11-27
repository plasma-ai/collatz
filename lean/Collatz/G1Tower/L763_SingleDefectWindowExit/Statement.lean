/-
Collatz/G1Tower/L763_SingleDefectWindowExit/Statement.lean -- the
statement of claim L763 (single-defect window exit).

Wiki claim: wiki/theory/g1_tower/L763_single_defect_window_exit.
Statement field: Let M>=8, L=floor(5M/8), and p=M-L. Suppose the M-1
binary choices defining c_0=1, c_(i+1)=2^b_i c_i differ in at most
one position from a p-periodic binary word. There is an offset
0<=t<=floor(M/2) and a length K>=ceil(M/2), with t+K<=M,
for which the normalized coefficient segment c_(t+i)/c_t
agrees with a periodic coefficient series A(z)/B(z),
B=1-2^h z^p, deg A=p-1, and 0<=h<=p. The row (A,B)
has order-K contact, degree p<K and coefficient height at
most 2^p. For a>d>=1, D=3^d, x=2^a and 0<q=x/D<1/4,
its value xi=-(1-2^d/D)A(q)/B(q) satisfies -2<xi<-1.
If y=A_y/B_y is reduced, 0<B_y<=2^d, and v_2(y+1)=d,
then xi differs from y. Equivalently, the degree-p cleared
form B_y(D-2^d)A^h+A_y D B^h is nonzero, where the
superscripts denote homogenization to degree p. With
N(B)=sum_j |B_j|2^(-j), the row also has relative ratio
eta=|B(q)|/[N(B)(2q)^K/(1-2q)]
strictly greater than 2^(K-3).

Rendering notes:

* The choices are `b : ℕ → Bool` (`true` is the choice 1); only
  `b_0, …, b_(M-2)` enter `c_0, …, c_(M-1)`, and only these are compared
  with the periodic word. `c_i` is the natural number `coef b i`, and
  `p = M - floor(5M/8)` is `per M` (ℕ division is the floor).
* "A p-periodic binary word" is `w : ℕ → Bool` with `w (i + p) = w i`;
  "differ in at most one position" is that at most one `i < M - 1` has
  `b i ≠ w i` (`NearPeriodic`).
* The row is chosen from the word alone, before the analytic part: one
  `t, K, h, A` serves every admissible `a, d` and every seed `y`. The
  ranges are `t ≤ M / 2` (floor), `(M + 1) / 2 ≤ K` (ceiling) and
  `t + K ≤ M`.
* `A` is an integer polynomial with `degree A = p - 1` (so `A ≠ 0`), and
  `B = 1 - 2^h z^p` is `rowB p h`; `h` is a natural number, so `0 ≤ h`
  is automatic. "Agrees with a periodic coefficient series A(z)/B(z)" is
  that the power series `A · B⁻¹` in `ℚ⟦z⟧` (`B` has constant term 1)
  has `[z^i] (A/B) = c_(t+i)/c_t` for every `i < K`.
* "Order-K contact" is `z^K ∣ B H - A` in `ℚ[z]`, with
  `H = ∑_(i<K) (c_(t+i)/c_t) z^i` the normalized segment (`segH`). The
  row's "degree p" is `natDegree B = p` (with `deg A = p - 1` this is
  the row degree), and `p < K` is stated. "Coefficient height at most
  2^p" is `|A_j| ≤ 2^p` and `|B_j| ≤ 2^p` for every `j`.
* The real quantities `q = 2^a/3^d`, `2^d/D`, `xi`, `A(q)`, `B(q)`,
  `N(B)` and `eta` are rational numbers and are rendered exactly in
  `ℚ`; `A(q), B(q)` are `Polynomial.aeval` at `q`. `0 < q` holds for all
  `a, d`, so only `q < 1/4` is a hypothesis, with `1 ≤ d < a`.
* `y = A_y/B_y` is given by integers with `0 < B_y ≤ 2^d` and
  `gcd(A_y, B_y) = 1`, and `v_2(y+1) = d` is
  `padicValRat 2 (A_y/B_y + 1) = d` (`SeedAdmissible`). Both forms of the
  conclusion are stated: `xi ≠ y` and the nonvanishing of the cleared
  form.
* The homogenization to degree `p` is evaluated at `(x, D)`:
  `F^h = ∑_(j ≤ p) F_j x^j D^(p-j)` (`homog`), so the cleared form
  `B_y (D - 2^d) A^h + A_y D B^h` (`cleared`) is an integer.
* `N(B)` sums `|B_j| / 2^j` over `j ≤ natDegree B`, which is every
  nonzero term. The bound `eta > 2^(K-3)` uses natural subtraction,
  exact here since `K ≥ ceil(M/2) ≥ 4`.
-/
import Mathlib

namespace Collatz.L763

open Polynomial

/-- `p = M - L` with `L = floor(5M/8)`. -/
def per (M : ℕ) : ℕ := M - 5 * M / 8

/-- `c_0 = 1`, `c_(i+1) = 2^(b_i) c_i`. -/
def coef (b : ℕ → Bool) : ℕ → ℕ
  | 0 => 1
  | i + 1 => 2 ^ (b i).toNat * coef b i

/-- The choices `b_0, …, b_(M-2)` differ in at most one position from a
`p`-periodic binary word. -/
def NearPeriodic (M p : ℕ) (b : ℕ → Bool) : Prop :=
  ∃ w : ℕ → Bool, (∀ i, w (i + p) = w i) ∧
    ((Finset.range (M - 1)).filter (fun i => b i ≠ w i)).card ≤ 1

/-- `B = 1 - 2^h z^p`. -/
noncomputable def rowB (p h : ℕ) : ℤ[X] :=
  1 - C ((2 : ℤ) ^ h) * X ^ p

/-- The normalized segment `H = ∑_(i<K) (c_(t+i)/c_t) z^i`. -/
noncomputable def segH (b : ℕ → Bool) (t K : ℕ) : ℚ[X] :=
  ∑ i ∈ Finset.range K, C ((coef b (t + i) : ℚ) / coef b t) * X ^ i

/-- `q = x/D = 2^a/3^d`. -/
noncomputable def q (a d : ℕ) : ℚ := (2 : ℚ) ^ a / 3 ^ d

/-- The row value `xi = -(1 - 2^d/D) A(q)/B(q)`. -/
noncomputable def xi (a d p h : ℕ) (A : ℤ[X]) : ℚ :=
  -(1 - (2 : ℚ) ^ d / 3 ^ d) * aeval (q a d) A / aeval (q a d) (rowB p h)

/-- `N(F) = ∑_j |F_j| 2^(-j)`. -/
noncomputable def normN (F : ℤ[X]) : ℚ :=
  ∑ j ∈ Finset.range (F.natDegree + 1), |(F.coeff j : ℚ)| / 2 ^ j

/-- The relative ratio `eta = |B(q)| / [N(B) (2q)^K / (1-2q)]`. -/
noncomputable def eta (a d p h K : ℕ) : ℚ :=
  |aeval (q a d) (rowB p h)| /
    (normN (rowB p h) * (2 * q a d) ^ K / (1 - 2 * q a d))

/-- The homogenization of `F` to degree `p`, evaluated at `(x, D)`:
`F^h = ∑_(j ≤ p) F_j x^j D^(p-j)`. -/
noncomputable def homog (a d p : ℕ) (F : ℤ[X]) : ℤ :=
  ∑ j ∈ Finset.range (p + 1), F.coeff j * ((2 : ℤ) ^ a) ^ j * ((3 : ℤ) ^ d) ^ (p - j)

/-- The degree-`p` cleared form `B_y (D - 2^d) A^h + A_y D B^h`. -/
noncomputable def cleared (a d p h : ℕ) (A : ℤ[X]) (Ay By : ℤ) : ℤ :=
  By * ((3 : ℤ) ^ d - 2 ^ d) * homog a d p A + Ay * 3 ^ d * homog a d p (rowB p h)

/-- The seed hypotheses: `y = A_y/B_y` is reduced with `0 < B_y ≤ 2^d`,
and `v_2(y+1) = d`. -/
def SeedAdmissible (d : ℕ) (Ay By : ℤ) : Prop :=
  0 < By ∧ By ≤ 2 ^ d ∧ Int.gcd Ay By = 1 ∧ padicValRat 2 ((Ay : ℚ) / By + 1) = d

/-- "There is an offset 0<=t<=floor(M/2) and a length K>=ceil(M/2), with
t+K<=M, for which the normalized coefficient segment c_(t+i)/c_t agrees
with a periodic coefficient series A(z)/B(z), B=1-2^h z^p, deg A=p-1,
and 0<=h<=p. The row (A,B) has order-K contact, degree p<K and
coefficient height at most 2^p." -/
def SegmentRow (M : ℕ) (b : ℕ → Bool) (t K h : ℕ) (A : ℤ[X]) : Prop :=
  t ≤ M / 2 ∧ (M + 1) / 2 ≤ K ∧ t + K ≤ M ∧ h ≤ per M ∧
    A.degree = ((per M - 1 : ℕ) : WithBot ℕ) ∧
    (∀ i < K, PowerSeries.coeff i
        (((A.map (Int.castRingHom ℚ) : ℚ[X]) : PowerSeries ℚ) *
          ((((rowB (per M) h).map (Int.castRingHom ℚ) : ℚ[X]) : PowerSeries ℚ))⁻¹) =
        (coef b (t + i) : ℚ) / coef b t) ∧
    X ^ K ∣ (rowB (per M) h).map (Int.castRingHom ℚ) * segH b t K -
      A.map (Int.castRingHom ℚ) ∧
    (rowB (per M) h).natDegree = per M ∧ per M < K ∧
    (∀ j, |A.coeff j| ≤ 2 ^ per M ∧ |(rowB (per M) h).coeff j| ≤ 2 ^ per M)

/-- "For a>d>=1, D=3^d, x=2^a and 0<q=x/D<1/4, its value
xi=-(1-2^d/D)A(q)/B(q) satisfies -2<xi<-1. If y=A_y/B_y is reduced,
0<B_y<=2^d, and v_2(y+1)=d, then xi differs from y. Equivalently, the
degree-p cleared form B_y(D-2^d)A^h+A_y D B^h is nonzero ... the row also
has relative ratio eta=|B(q)|/[N(B)(2q)^K/(1-2q)] strictly greater than
2^(K-3)." -/
def ValueExit (M K h : ℕ) (A : ℤ[X]) : Prop :=
  ∀ a d : ℕ, 1 ≤ d → d < a → q a d < 1 / 4 →
    (-2 < xi a d (per M) h A ∧ xi a d (per M) h A < -1) ∧
    (∀ Ay By : ℤ, SeedAdmissible d Ay By →
      xi a d (per M) h A ≠ (Ay : ℚ) / By ∧ cleared a d (per M) h A Ay By ≠ 0) ∧
    (2 : ℚ) ^ (K - 3) < eta a d (per M) h K

/-- The full claim: every choice word of length `M - 1 ≥ 7` within one
defect of a `p`-periodic word admits a recentered periodic row with the
stated range, contact, degree and height, whose value lies in `(-2,-1)`,
exits every exact-depth seed of denominator at most `2^d`, and has
relative ratio above `2^(K-3)`. -/
def statement : Prop :=
  ∀ M : ℕ, 8 ≤ M → ∀ b : ℕ → Bool, NearPeriodic M (per M) b →
    ∃ t K h : ℕ, ∃ A : ℤ[X], SegmentRow M b t K h A ∧ ValueExit M K h A

end Collatz.L763
