/-
Collatz/G1Tower/L942_BinaryHankelWeighting/Statement.lean -- the
statement of claim L942 (binary Hankel weighting).

Wiki claim: wiki/theory/g1_tower/L942_binary_hankel_weighting.
Statement field: Let h>=3, 0<=u<=41, M=42h+u, alpha=2^(h-1),
T=alpha z^h and G_j(T)=sum_(i<j)T^i. Define
A_h=1+z+sum_(i=2)^(h-1)2^(i-1)z^i,
Q=G_7(T)(1-T^9), and
P=A_h G_7(T)G_9(T)+z[T^6 G_9(T)+T^8 G_7(T)].
The pair is coprime, Q(0)=1, deg Q=s=15h,
deg P=s-1, and height(P,Q)<=9 alpha^15.
The Taylor coefficients c_i of P/Q, for 0<=i<M,
satisfy c_0=1 and c_(i+1)/c_i in {1,2}. Its first
nonbinary transition is at coefficient 62h+1, with ratio 3.
Let s<=L and L+s<M. Let Lambda be the integer pairs
(B_0,B_1) of degree at most L satisfying
B_1 sum_(i<M)c_i z^i-B_0=0 mod z^M, and let S_H be
the real span of all rows in Lambda of ordinary joint height
at most H. For every H>=9 alpha^15, S_H is the full
real contact space, with saturated integer basis
z^j(P,Q), 0<=j<=L-s. Its dimension is L-s+1.
Every nonzero evaluated pair at 0<q<1/4 has the same
comparison 1<P(q)/Q(q)<2. If q=x/D is reduced, adjoining
z(B_0,B_1)/(Dz-x) for individual zero-evaluated rows
preserves this formal line and the common comparison.
Put N=M-2s+1, K_(i,j)=c_(i+j),
K_N_(i,j)=c_(N+i+j), 0<=i,j<s, and U=K^(-1)K_N.
Then K is nonsingular. With W=diag(2^i)_(i=0)^(s-1),
||W U W^(-1)||_F^2<=225h 4^N<=9^N. If h>27+2u,
U has an entry of magnitude alpha^25>4^N, so
||U||_F>4^N. Thus an automatic unweighted bound
||U||_F<=beta^N with a fixed beta<4 is false for this
complete family, whereas its dyadically weighted version
holds with beta=3.
At k=2^n,d=n+6,D=3^d,M=ceil(16k/d), take
h=floor(M/42), u=M-42h and L=floor(5M/8)+Delta.
For every nonnegative Delta=o(M) and every positive H
with log_2 H=(M/4)log_2 D+o(Md), all the conclusions,
including the strict unweighted failure, hold eventually.
They apply to every real V between S_H and S_(F H),
for every F>=1, since these spaces already equal the full
contact space. The finite binary windows can occupy every
sufficiently late dyadic-start window of one infinite binary
word. In particular the common comparison is bounded at
q=2^(floor(log_2 D)-2)/D throughout this counterfamily.

Rendering notes:

* `P`, `Q`, `A_h`, `T` are the integer polynomials `Ppoly`, `Qpoly`,
  `Apoly`, `Tpoly`, with `alpha` the natural number `2^(h-1)` and
  `G_j(T)` the geometric sum `Gsum j T`; `PR`, `QR` are their real
  images. "Coprime" is `IsCoprime` of their rational images in `ℚ[X]`;
  `Q(0)` is `eval 0`; `deg` is `natDegree`; `height(P,Q)` is the largest
  absolute coefficient of the two, so the bound is stated for every
  coefficient.
* The Taylor coefficients `c_i` are `coeffC h i`, the coefficients of
  the rational power series `P * Q⁻¹` (`Q(0) = 1`, so `Q` is a unit).
  The ratios are rational divisions. "First nonbinary transition at
  coefficient `62h+1`, with ratio `3`" is: every ratio
  `c_(i+1)/c_i` with `i < 62h` lies in `{1,2}`, and
  `c_(62h+1)/c_(62h) = 3`.
* Rows are pairs `R = (B_0, B_1) = (R.1, R.2)` of real polynomials, as
  in L941: the full real contact space is `kernelK h M L` (degrees at
  most `L`, `X^M ∣ B_1 H_M - B_0` with `H_M = sum_(i<M) c_i z^i`),
  `Lambda` is its set of integral rows (`IsIntRow`), and `S_H` is
  `spanS`, the real span of the integral rows of height at most `H`
  (`HeightLE`). "Saturated integer basis z^j(P,Q), 0<=j<=L-s" is: the
  shifts `shiftRow h j` are integral rows of `kernelK` of height at most
  `9 alpha^15`, they are linearly independent, they span `kernelK`, and
  every integral row of `kernelK` is an integer combination of them
  (saturation). The dimension is `Module.finrank`.
* The comparison of a row at `q` is `B_0(q)/B_1(q)`; "nonzero evaluated"
  is `B_0(q) != 0 ∨ B_1(q) != 0`. Such a row of `kernelK` has
  `B_1(q) != 0` and comparison `P(q)/Q(q)`, and `1 < P(q)/Q(q) < 2`.
* "q = x/D reduced" is `x, D` natural with `D > 0` and `gcd(x,D) = 1`,
  inside `0 < q < 1/4`. Adjoining `z(B_0,B_1)/(Dz-x)` for a
  zero-evaluated integral row `R` is the existence of an integral row
  `R'` of `kernelK` with `(Dz - x) R' = z R`; "preserves this formal
  line" is `R' = g (P, Q)` for a polynomial `g`, and "the common
  comparison" is the comparison statement for `R'`.
* `K`, `K_N`, `W`, `U` are real `s × s` matrices on `Fin (15 h)`
  (`hankelK`, `hankelKN`, `weightW`, `stateU`), with `N = M - 2s + 1`
  (`Nexp`, positive here) and the matrix inverse `⁻¹`. "Nonsingular" is
  `det ≠ 0`. The Frobenius norm `frob` is the square root of the sum of
  the squared entries. "Magnitude" is absolute value. "The automatic
  unweighted bound with fixed `beta < 4` is false" is `beta^N < ||U||_F`
  for every `0 <= beta < 4` (a norm bound `beta^N` with `beta >= 0`);
  "the weighted version holds with `beta = 3`" is
  `||W U W^(-1)||_F <= 3^N`.
* The conclusions for given `(h, u, L, H)` are packaged as `PolyFacts`,
  `LatticeFacts` (including every real subspace `V` with
  `S_H <= V <= S_(F H)`, `F >= 1`), `HankelFacts` and
  `UnweightedFailure`; the hypotheses `s <= L`, `L + s < M`,
  `H >= 9 alpha^15` and `h > 27 + 2u` gate the parts that use them.
* The family is `Mfam` (`ceil` over `ℚ`, as in L941), `hfam`, `ufam`,
  `Lfam` (ℕ division is the floor), and `qfam` with
  `floor(log_2 D) = Nat.log 2 D`. `FamilyHyp` renders the growth
  hypotheses: `H > 0`, `Delta = o(M)` and
  `log_2 H - (M/4) log_2 D = o(M d)` along `atTop`. "All the
  conclusions hold eventually" is: for all sufficiently large `n`, the
  standing hypotheses (`h >= 3`, `u <= 41`, `M = 42h + u`, `s <= L`,
  `L + s < M`, `H >= 9 alpha^15`, `h > 27 + 2u`) and every conclusion
  hold at `(h_n, u_n, L_n, H_n)`, with `0 < q_n < 1/4` and the bounded
  common comparison at `q_n`.
* The windows mirror L941: the dyadic-start windows
  `[2^n, 2^n + M_n - 1)` are eventually disjoint, and one infinite word
  `w : ℕ → Bool` carries, for all sufficiently large `n`, the transition
  letters `transBit (h_n) i` (`true` when `c_(i+1) = 2 c_i`) for
  `i < M_n - 1`.
-/
import Mathlib

open Polynomial Filter Asymptotics

namespace Collatz.L942

noncomputable section

/-- `alpha = 2^(h-1)`. -/
def alpha (h : ℕ) : ℕ := 2 ^ (h - 1)

/-- `T = alpha z^h`. -/
def Tpoly (h : ℕ) : ℤ[X] := C (alpha h : ℤ) * X ^ h

/-- `G_j(T) = sum_(i<j) T^i`. -/
def Gsum (j : ℕ) (T : ℤ[X]) : ℤ[X] := ∑ i ∈ Finset.range j, T ^ i

/-- `A_h = 1 + z + sum_(i=2)^(h-1) 2^(i-1) z^i`. -/
def Apoly (h : ℕ) : ℤ[X] :=
  1 + X + ∑ i ∈ Finset.Ico 2 h, C ((2 : ℤ) ^ (i - 1)) * X ^ i

/-- `Q = G_7(T) (1 - T^9)`. -/
def Qpoly (h : ℕ) : ℤ[X] := Gsum 7 (Tpoly h) * (1 - Tpoly h ^ 9)

/-- `P = A_h G_7(T) G_9(T) + z [T^6 G_9(T) + T^8 G_7(T)]`. -/
def Ppoly (h : ℕ) : ℤ[X] :=
  Apoly h * Gsum 7 (Tpoly h) * Gsum 9 (Tpoly h) +
    X * (Tpoly h ^ 6 * Gsum 9 (Tpoly h) + Tpoly h ^ 8 * Gsum 7 (Tpoly h))

/-- The real image of `P`. -/
def PR (h : ℕ) : ℝ[X] := (Ppoly h).map (Int.castRingHom ℝ)

/-- The real image of `Q`. -/
def QR (h : ℕ) : ℝ[X] := (Qpoly h).map (Int.castRingHom ℝ)

/-- The Taylor coefficients `c_i` of `P/Q`: the coefficients of the
rational power series `P * Q⁻¹`. -/
def coeffC (h i : ℕ) : ℚ :=
  PowerSeries.coeff i
    (((Ppoly h).map (Int.castRingHom ℚ) : PowerSeries ℚ) *
      ((Qpoly h).map (Int.castRingHom ℚ) : PowerSeries ℚ)⁻¹)

/-- `H_M = sum_(i<M) c_i z^i`. -/
def Hpoly (h M : ℕ) : ℝ[X] := ∑ i ∈ Finset.range M, C ((coeffC h i : ℚ) : ℝ) * X ^ i

/-- The pair `R = (B_0, B_1)` has full contact `M`: `B_1 H_M - B_0 = 0 mod z^M`. -/
def Contact (h M : ℕ) (R : ℝ[X] × ℝ[X]) : Prop :=
  X ^ M ∣ R.2 * Hpoly h M - R.1

/-- The full real contact space: pairs `R = (B_0, B_1)` of degree at most `L`
with `B_1 H_M - B_0 = 0 mod z^M`. -/
def kernelK (h M L : ℕ) : Submodule ℝ (ℝ[X] × ℝ[X]) where
  carrier := {R | R.1.natDegree ≤ L ∧ R.2.natDegree ≤ L ∧ Contact h M R}
  add_mem' := by
    rintro R R' ⟨h1, h2, h3⟩ ⟨h1', h2', h3'⟩
    refine ⟨natDegree_add_le_of_degree_le h1 h1', natDegree_add_le_of_degree_le h2 h2', ?_⟩
    have := dvd_add h3 h3'
    unfold Contact at *
    convert this using 1
    simp only [Prod.fst_add, Prod.snd_add]
    ring
  zero_mem' := by
    refine ⟨by simp, by simp, ?_⟩
    simp [Contact]
  smul_mem' := by
    rintro c R ⟨h1, h2, h3⟩
    refine ⟨(natDegree_smul_le c R.1).trans h1, (natDegree_smul_le c R.2).trans h2, ?_⟩
    unfold Contact at *
    have := h3.mul_left (C c)
    convert this using 1
    simp only [Prod.smul_fst, Prod.smul_snd, Polynomial.smul_eq_C_mul]
    ring

/-- A pair of polynomials with integer coefficients. -/
def IsIntRow (R : ℝ[X] × ℝ[X]) : Prop :=
  ∃ A B : ℤ[X], R = (A.map (Int.castRingHom ℝ), B.map (Int.castRingHom ℝ))

/-- Ordinary joint coefficient height at most `T`. -/
def HeightLE (R : ℝ[X] × ℝ[X]) (T : ℝ) : Prop :=
  ∀ i, |R.1.coeff i| ≤ T ∧ |R.2.coeff i| ≤ T

/-- `S_H`: the real span of all integral pairs of the contact space of height
at most `H`. -/
def spanS (h M L : ℕ) (H : ℝ) : Submodule ℝ (ℝ[X] × ℝ[X]) :=
  Submodule.span ℝ {R | R ∈ kernelK h M L ∧ IsIntRow R ∧ HeightLE R H}

/-- The shift `z^j (P, Q)`. -/
def shiftRow (h j : ℕ) : ℝ[X] × ℝ[X] := (X ^ j * PR h, X ^ j * QR h)

/-- `N = M - 2s + 1` with `M = 42h + u`, `s = 15h`. -/
def Nexp (h u : ℕ) : ℕ := (42 * h + u) - 2 * (15 * h) + 1

/-- `K_(i,j) = c_(i+j)`, `0 <= i, j < s`. -/
def hankelK (h : ℕ) : Matrix (Fin (15 * h)) (Fin (15 * h)) ℝ :=
  fun i j => ((coeffC h (i + j) : ℚ) : ℝ)

/-- `K_N_(i,j) = c_(N+i+j)`, `0 <= i, j < s`. -/
def hankelKN (h u : ℕ) : Matrix (Fin (15 * h)) (Fin (15 * h)) ℝ :=
  fun i j => ((coeffC h (Nexp h u + i + j) : ℚ) : ℝ)

/-- `U = K^(-1) K_N`. -/
def stateU (h u : ℕ) : Matrix (Fin (15 * h)) (Fin (15 * h)) ℝ :=
  (hankelK h)⁻¹ * hankelKN h u

/-- `W = diag(2^i)_(i=0)^(s-1)`. -/
def weightW (h : ℕ) : Matrix (Fin (15 * h)) (Fin (15 * h)) ℝ :=
  Matrix.diagonal fun i => (2 : ℝ) ^ (i : ℕ)

/-- The Frobenius norm: the square root of the sum of the squared entries. -/
def frob {n : ℕ} (A : Matrix (Fin n) (Fin n) ℝ) : ℝ :=
  Real.sqrt (∑ i, ∑ j, A i j ^ 2)

/-- The polynomial and coefficient conclusions at `(h, u)`, `M = 42h + u`. -/
def PolyFacts (h u : ℕ) : Prop :=
  IsCoprime ((Ppoly h).map (Int.castRingHom ℚ)) ((Qpoly h).map (Int.castRingHom ℚ)) ∧
  (Qpoly h).eval 0 = 1 ∧
  (Qpoly h).natDegree = 15 * h ∧
  (Ppoly h).natDegree = 15 * h - 1 ∧
  (∀ i, |((Ppoly h).coeff i : ℝ)| ≤ 9 * (alpha h : ℝ) ^ 15 ∧
    |((Qpoly h).coeff i : ℝ)| ≤ 9 * (alpha h : ℝ) ^ 15) ∧
  coeffC h 0 = 1 ∧
  (∀ i, i + 1 < 42 * h + u →
    coeffC h (i + 1) / coeffC h i = 1 ∨ coeffC h (i + 1) / coeffC h i = 2) ∧
  (∀ i, i < 62 * h →
    coeffC h (i + 1) / coeffC h i = 1 ∨ coeffC h (i + 1) / coeffC h i = 2) ∧
  coeffC h (62 * h + 1) / coeffC h (62 * h) = 3

/-- The lattice conclusions at `(h, u, L, H)`, `M = 42h + u`, `s = 15h`. -/
def LatticeFacts (h u L : ℕ) (H : ℝ) : Prop :=
  -- `S_H` is the full real contact space, of dimension `L - s + 1`
  spanS h (42 * h + u) L H = kernelK h (42 * h + u) L ∧
  Module.finrank ℝ (kernelK h (42 * h + u) L) = L - 15 * h + 1 ∧
  -- every real `V` between `S_H` and `S_(F H)`
  (∀ (F : ℝ) (V : Submodule ℝ (ℝ[X] × ℝ[X])), 1 ≤ F →
    spanS h (42 * h + u) L H ≤ V → V ≤ spanS h (42 * h + u) L (F * H) →
      V = kernelK h (42 * h + u) L ∧ Module.finrank ℝ V = L - 15 * h + 1) ∧
  -- the saturated integer basis `z^j (P, Q)`, `0 <= j <= L - s`
  (∀ j, j ≤ L - 15 * h →
    shiftRow h j ∈ kernelK h (42 * h + u) L ∧ IsIntRow (shiftRow h j) ∧
      HeightLE (shiftRow h j) (9 * (alpha h : ℝ) ^ 15)) ∧
  LinearIndependent ℝ (fun j : Fin (L - 15 * h + 1) => shiftRow h j) ∧
  kernelK h (42 * h + u) L =
    Submodule.span ℝ (Set.range fun j : Fin (L - 15 * h + 1) => shiftRow h j) ∧
  (∀ R ∈ kernelK h (42 * h + u) L, IsIntRow R →
    ∃ a : Fin (L - 15 * h + 1) → ℤ, R = ∑ j, (a j : ℝ) • shiftRow h j) ∧
  -- the common comparison of nonzero evaluated pairs
  (∀ q : ℝ, 0 < q → q < 1 / 4 →
    1 < (PR h).eval q / (QR h).eval q ∧ (PR h).eval q / (QR h).eval q < 2 ∧
    ∀ R ∈ kernelK h (42 * h + u) L, (R.1.eval q ≠ 0 ∨ R.2.eval q ≠ 0) →
      R.2.eval q ≠ 0 ∧ R.1.eval q / R.2.eval q = (PR h).eval q / (QR h).eval q) ∧
  -- adjoining `z (B_0, B_1) / (D z - x)` for zero-evaluated rows
  (∀ x D : ℕ, 0 < D → Nat.Coprime x D → 0 < (x : ℝ) / D → (x : ℝ) / D < 1 / 4 →
    ∀ R ∈ kernelK h (42 * h + u) L, IsIntRow R →
      R.1.eval ((x : ℝ) / D) = 0 → R.2.eval ((x : ℝ) / D) = 0 →
      ∃ R' ∈ kernelK h (42 * h + u) L, IsIntRow R' ∧
        (C (D : ℝ) * X - C (x : ℝ)) * R'.1 = X * R.1 ∧
        (C (D : ℝ) * X - C (x : ℝ)) * R'.2 = X * R.2 ∧
        (∃ g : ℝ[X], R'.1 = g * PR h ∧ R'.2 = g * QR h) ∧
        ((R'.1.eval ((x : ℝ) / D) ≠ 0 ∨ R'.2.eval ((x : ℝ) / D) ≠ 0) →
          R'.2.eval ((x : ℝ) / D) ≠ 0 ∧
          R'.1.eval ((x : ℝ) / D) / R'.2.eval ((x : ℝ) / D) =
            (PR h).eval ((x : ℝ) / D) / (QR h).eval ((x : ℝ) / D)))

/-- The Hankel conclusions at `(h, u)`: `K` is nonsingular and the weighted
bound `||W U W^(-1)||_F^2 <= 225 h 4^N <= 9^N`, so `||W U W^(-1)||_F <= 3^N`. -/
def HankelFacts (h u : ℕ) : Prop :=
  (hankelK h).det ≠ 0 ∧
  frob (weightW h * stateU h u * (weightW h)⁻¹) ^ 2 ≤ 225 * h * (4 : ℝ) ^ Nexp h u ∧
  225 * h * (4 : ℝ) ^ Nexp h u ≤ (9 : ℝ) ^ Nexp h u ∧
  frob (weightW h * stateU h u * (weightW h)⁻¹) ≤ (3 : ℝ) ^ Nexp h u

/-- The strict unweighted failure: an entry of magnitude `alpha^25 > 4^N`, so
`||U||_F > 4^N`, and no bound `||U||_F <= beta^N` with `0 <= beta < 4`. -/
def UnweightedFailure (h u : ℕ) : Prop :=
  (∃ i j, |stateU h u i j| = (alpha h : ℝ) ^ 25) ∧
  (4 : ℝ) ^ Nexp h u < (alpha h : ℝ) ^ 25 ∧
  (4 : ℝ) ^ Nexp h u < frob (stateU h u) ∧
  ∀ β : ℝ, 0 ≤ β → β < 4 → β ^ Nexp h u < frob (stateU h u)

/-- `k = 2^n`, `d = n + 6`, `M = ceil(16 k / d)`. -/
def Mfam (n : ℕ) : ℕ := ⌈(16 * 2 ^ n : ℚ) / (n + 6)⌉₊

/-- `h = floor(M / 42)`. -/
def hfam (n : ℕ) : ℕ := Mfam n / 42

/-- `u = M - 42 h`. -/
def ufam (n : ℕ) : ℕ := Mfam n - 42 * hfam n

/-- `L = floor(5M/8) + Delta`. -/
def Lfam (Δ : ℕ → ℕ) (n : ℕ) : ℕ := 5 * Mfam n / 8 + Δ n

/-- The prescribed point `q = 2^(floor(log_2 D) - 2) / D`, `D = 3^(n+6)`. -/
def qfam (n : ℕ) : ℝ := (2 : ℝ) ^ (Nat.log 2 (3 ^ (n + 6)) - 2) / 3 ^ (n + 6)

/-- The growth hypotheses: `H > 0`, `Delta = o(M)` and
`log_2 H = (M/4) log_2 D + o(M d)`. -/
def FamilyHyp (Δ : ℕ → ℕ) (H : ℕ → ℝ) : Prop :=
  (∀ n, 0 < H n) ∧
  ((fun n => (Δ n : ℝ)) =o[atTop] (fun n => (Mfam n : ℝ))) ∧
  ((fun n => Real.logb 2 (H n) - (Mfam n : ℝ) / 4 * Real.logb 2 ((3 : ℝ) ^ (n + 6))) =o[atTop]
    (fun n => (Mfam n : ℝ) * ((n : ℝ) + 6)))

/-- Transition letter `i` of the coefficients: `true` when `c_(i+1) = 2 c_i`. -/
def transBit (h i : ℕ) : Bool := decide (coeffC h (i + 1) = 2 * coeffC h i)

/-- The full claim: the conclusions for every `h >= 3`, `0 <= u <= 41`
(with `s <= L`, `L + s < M`, `H >= 9 alpha^15` and `h > 27 + 2u` where used),
the coupled-scale family, and the windows of one infinite binary word. -/
def statement : Prop :=
  -- the conclusions for every admissible `(h, u)`
  (∀ h u : ℕ, 3 ≤ h → u ≤ 41 →
    PolyFacts h u ∧ HankelFacts h u ∧ (27 + 2 * u < h → UnweightedFailure h u) ∧
    ∀ L : ℕ, 15 * h ≤ L → L + 15 * h < 42 * h + u →
      ∀ H : ℝ, 9 * (alpha h : ℝ) ^ 15 ≤ H → LatticeFacts h u L H) ∧
  -- the coupled-scale family: all conclusions hold eventually
  (∀ (Δ : ℕ → ℕ) (H : ℕ → ℝ), FamilyHyp Δ H →
    ∀ᶠ n in atTop,
      3 ≤ hfam n ∧ ufam n ≤ 41 ∧ 42 * hfam n + ufam n = Mfam n ∧
      15 * hfam n ≤ Lfam Δ n ∧ Lfam Δ n + 15 * hfam n < Mfam n ∧
      9 * (alpha (hfam n) : ℝ) ^ 15 ≤ H n ∧ 27 + 2 * ufam n < hfam n ∧
      PolyFacts (hfam n) (ufam n) ∧ HankelFacts (hfam n) (ufam n) ∧
      UnweightedFailure (hfam n) (ufam n) ∧
      LatticeFacts (hfam n) (ufam n) (Lfam Δ n) (H n) ∧
      0 < qfam n ∧ qfam n < 1 / 4 ∧
      1 < (PR (hfam n)).eval (qfam n) / (QR (hfam n)).eval (qfam n) ∧
      (PR (hfam n)).eval (qfam n) / (QR (hfam n)).eval (qfam n) < 2) ∧
  -- the windows of one infinite binary word
  (∃ N : ℕ, ∀ m n : ℕ, N ≤ m → m < n → 2 ^ m + (Mfam m - 1) ≤ 2 ^ n) ∧
  (∃ w : ℕ → Bool, ∀ᶠ n in atTop, ∀ i < Mfam n - 1, w (2 ^ n + i) = transBit (hfam n) i)

end

end Collatz.L942
