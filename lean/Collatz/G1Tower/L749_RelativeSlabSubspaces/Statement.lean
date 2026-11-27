/-
Collatz/G1Tower/L749_RelativeSlabSubspaces/Statement.lean -- the
statement of claim L749 (relative slab subspaces).

Wiki claim: wiki/theory/g1_tower/L749_relative_slab_subspaces.
Statement field: Let M>=4, L<M, D,x,a be positive integers with x=2^a and
1/8<q=x/D<1/4. Put h=ceil((2M+2)/a), V=L-h+1,
r=M-L-1 and suppose V>0. For any c_0=1,
c_(i+1)/c_i in {1,2}, i<M-1, put H_M=sum_(i<M)c_i z^i,
G=(Dz-x+1)^h, B=2^(M-1)(D+x-1)^h,
J=D^floor(M/4), and
E=floor(r log(2VB+1)/log(J+1)).
There is a real linear subspace of integer contact pairs
(P,Q), by which is meant a subspace spanned by such pairs,
of dimension at least max(0,V-r-E), spanned by pairs with
deg P,deg Q<=L, QH_M-P=0 mod z^M, Q divisible by G,
and coefficient height at most VJB. Every nonzero real pair
in the entire contact space with Q divisible by G satisfies
|Q(q)|/N(Q)<4^(-M)/4, where N(Q)=sum_j |Q_j|2^(-j).
It therefore fails |Q(q)|>N(Q)(2q)^M/(1-2q).
That failure persists after removing common z powers with
their contact loss and common Dz-x factors.
At k=2^n, d=n+6, D=3^d, a=floor(log_2 D)-2,
M=ceil(16k/d), L=floor(5M/8), the dimension lower bound
is 2L+2-M-O(M/d), and VJB<=D^(M/4)exp(O(M)),
uniformly in the word, for sufficiently large n.
At these scales, multiplying each spanning pair by c_(L+1)
also gives Q_j=beta_j W_j with integer W_j and
beta_j=c_(L+1)/c_(L+1-j), with the same span and the
same asymptotic coefficient bound.

Rendering notes:

* `M, L, D, x, a` are natural numbers; `Hyp` collects `M ≥ 4`, `L < M`,
  `D, x, a > 0`, `x = 2^a`, `1/8 < q < 1/4` for the real `q = x/D`
  (`qpt`), and `V > 0`. `h` is `hExp` (`Nat.ceil` of the rational
  `(2M+2)/a`), `V = L - h + 1` is the integer `Vdim`, `r = M - L - 1` is
  the natural number `rows` (no truncation, since `L < M`), `B` is `Bnd`,
  `J` is `Jbox` (ℕ division is the floor), and `E` is `Eexp`, the floor
  of the real number `r log(2VB+1) / log(J+1)` with natural logarithms
  (the card fixes one common base). `max(0, V-r-E)` is `dimBound`.
* The word is `c : ℕ → ℕ` with `IsWord M c`: `c_0 = 1` and
  `c_(i+1) ∈ {c_i, 2 c_i}` for `i < M - 1` (with `c_0 = 1` this is the
  ratio condition; values beyond index `M - 1` play no role). `H_M` is
  `Hpoly`, `G = (Dz - x + 1)^h` is `Gpoly`, both real polynomials.
* Pairs `(P, Q)` are `R = (R.1, R.2)` of real polynomials. A contact pair
  (`IsContactPair`) has `natDegree P, natDegree Q ≤ L` and
  `z^M ∣ Q H_M - P`; the entire contact space is the set of all such real
  pairs. Integer pairs are `IsIntRow` (both entries are images of integer
  polynomials) and coefficient height at most `T` is `HeightLE`: every
  coefficient of either polynomial has absolute value at most `T`.
* "A real linear subspace ... spanned by such pairs" is the real span of
  a set `S` of pairs (`SpanningFamily`): every member of `S` is an integer
  contact pair with `G ∣ Q` and height at most `VJB`, and
  `max(0, V-r-E) ≤ finrank (span S)`, compared in ℤ.
* `N(Q) = sum_j |Q_j| 2^(-j)` is `normN`; the slab inequality
  `|Q(q)| > N(Q)(2q)^K/(1-2q)` is `Escapes q K Q`. `4^(-M)/4` is the real
  `4 ^ (-M : ℤ) / 4`. `RelativeParts` states, for every nonzero real
  contact pair with `G ∣ Q`, the bound `|Q(q)|/N(Q) < 4^(-M)/4`, its
  failure `¬ Escapes q M Q`, and persistence: for every factorization
  `P = z^v (Dz-x)^w P'`, `Q = z^v (Dz-x)^w Q'` of the pair (any common
  `z` power and any common power of `Dz - x`, separately or together),
  `¬ Escapes q (M - v) Q'`, the contact being lowered from `M` to `M - v`.
* The scales are `Mfam`, `Lfam`, `Dfam`, `afam`, `xfam` (`x = 2^a` as in
  the hypotheses, `d = n + 6` written out), with `log_2` read as
  `Nat.log 2` on the natural number `D`. The statement adds that `Hyp`
  holds for all sufficiently large `n`, which the card's use of the
  constructions at these scales presupposes.
* "The dimension lower bound is 2L+2-M-O(M/d)" is
  `max(0,V-r-E) - (2L+2-M) =O[atTop] M/d`; "VJB ≤ D^(M/4) exp(O(M))" is
  one real constant `C₀` with `VJB ≤ D^(M/4) exp(C₀ M)` eventually, `D^(M/4)`
  the real power. Both quantities do not involve the word, so they are
  uniform in it.
* The last sentences are `ScaledFamily`: for one real constant `C₀`, for
  all large `n` and every word, some spanning family `S` of the first part
  exists whose scaled pairs `c_(L+1) R` have `Q_j = beta_j W_j` with integer
  `W_j` for every `j ≤ L` (`deg Q ≤ L`), `beta_j = c_(L+1)/c_(L+1-j)`
  (`betaCoef`), the same real span as `S`, and height at most
  `D^(M/4) exp(C₀ M)`.
-/
import Mathlib

namespace Collatz.L749

open Polynomial Filter Asymptotics

noncomputable section

/-- `h = ceil((2M+2)/a)`. -/
def hExp (M a : ℕ) : ℕ := ⌈((2 * M + 2 : ℕ) : ℚ) / a⌉₊

/-- `V = L - h + 1`, an integer. -/
def Vdim (M L a : ℕ) : ℤ := (L : ℤ) - hExp M a + 1

/-- `r = M - L - 1`. -/
def rows (M L : ℕ) : ℕ := M - L - 1

/-- `B = 2^(M-1) (D + x - 1)^h`. -/
def Bnd (M D x a : ℕ) : ℕ := 2 ^ (M - 1) * (D + x - 1) ^ hExp M a

/-- `J = D^floor(M/4)`. -/
def Jbox (M D : ℕ) : ℕ := D ^ (M / 4)

/-- `E = floor(r log(2VB+1) / log(J+1))`. -/
def Eexp (M L D x a : ℕ) : ℤ :=
  ⌊(rows M L : ℝ) * Real.log (2 * (Vdim M L a : ℝ) * (Bnd M D x a : ℝ) + 1) /
    Real.log ((Jbox M D : ℝ) + 1)⌋

/-- The dimension lower bound `max(0, V - r - E)`. -/
def dimBound (M L D x a : ℕ) : ℤ :=
  max 0 (Vdim M L a - rows M L - Eexp M L D x a)

/-- The point `q = x/D`. -/
def qpt (D x : ℕ) : ℝ := (x : ℝ) / D

/-- The standing hypotheses: `M ≥ 4`, `L < M`, `D, x, a` positive,
`x = 2^a`, `1/8 < q < 1/4` and `V > 0`. -/
def Hyp (M L D x a : ℕ) : Prop :=
  4 ≤ M ∧ L < M ∧ 0 < D ∧ 0 < x ∧ 0 < a ∧ x = 2 ^ a ∧
    (1 / 8 : ℝ) < qpt D x ∧ qpt D x < 1 / 4 ∧ 0 < Vdim M L a

/-- The word: `c_0 = 1` and `c_(i+1)/c_i ∈ {1, 2}` for `i < M - 1`. -/
def IsWord (M : ℕ) (c : ℕ → ℕ) : Prop :=
  c 0 = 1 ∧ ∀ i, i < M - 1 → c (i + 1) = c i ∨ c (i + 1) = 2 * c i

/-- `H_M = ∑_{i<M} c_i z^i`. -/
def Hpoly (M : ℕ) (c : ℕ → ℕ) : ℝ[X] :=
  ∑ i ∈ Finset.range M, C (c i : ℝ) * X ^ i

/-- `G = (Dz - x + 1)^h`. -/
def Gpoly (M D x a : ℕ) : ℝ[X] :=
  (C (D : ℝ) * X - C (x : ℝ) + 1) ^ hExp M a

/-- `N(Q) = ∑_j |Q_j| 2^(-j)`. -/
def normN (V : ℝ[X]) : ℝ :=
  ∑ j ∈ Finset.range (V.natDegree + 1), |V.coeff j| / 2 ^ j

/-- A contact pair `(P, Q)`: `deg P, deg Q ≤ L` and `Q H_M - P = 0 mod z^M`. -/
def IsContactPair (M L : ℕ) (c : ℕ → ℕ) (R : ℝ[X] × ℝ[X]) : Prop :=
  R.1.natDegree ≤ L ∧ R.2.natDegree ≤ L ∧ X ^ M ∣ R.2 * Hpoly M c - R.1

/-- A pair of polynomials with integer coefficients. -/
def IsIntRow (R : ℝ[X] × ℝ[X]) : Prop :=
  ∃ A B : ℤ[X], R = (A.map (Int.castRingHom ℝ), B.map (Int.castRingHom ℝ))

/-- Coefficient height at most `T`. -/
def HeightLE (R : ℝ[X] × ℝ[X]) (T : ℝ) : Prop :=
  ∀ i, |R.1.coeff i| ≤ T ∧ |R.2.coeff i| ≤ T

/-- The spanning pairs: integer contact pairs with `G ∣ Q` and height at
most `VJB`, whose real span has dimension at least `max(0, V - r - E)`. -/
def SpanningFamily (M L D x a : ℕ) (c : ℕ → ℕ) (S : Set (ℝ[X] × ℝ[X])) : Prop :=
  (∀ R ∈ S, IsIntRow R ∧ IsContactPair M L c R ∧ Gpoly M D x a ∣ R.2 ∧
      HeightLE R ((Vdim M L a : ℝ) * (Jbox M D : ℝ) * (Bnd M D x a : ℝ))) ∧
    dimBound M L D x a ≤ (Module.finrank ℝ (Submodule.span ℝ S) : ℤ)

/-- The relative slab inequality `|Q(q)| > N(Q) (2q)^K / (1 - 2q)`. -/
def Escapes (q : ℝ) (K : ℕ) (Q : ℝ[X]) : Prop :=
  |Q.eval q| > normN Q * (2 * q) ^ K / (1 - 2 * q)

/-- Every nonzero real contact pair with `G ∣ Q` has `|Q(q)|/N(Q) < 4^(-M)/4`,
fails the slab inequality, and still fails it after removing a common `z^v`
(contact `M - v`) and a common power of `Dz - x`. -/
def RelativeParts (M L D x a : ℕ) (c : ℕ → ℕ) : Prop :=
  ∀ R : ℝ[X] × ℝ[X], IsContactPair M L c R → Gpoly M D x a ∣ R.2 → R ≠ 0 →
    |R.2.eval (qpt D x)| / normN R.2 < (4 : ℝ) ^ (-(M : ℤ)) / 4 ∧
    ¬ Escapes (qpt D x) M R.2 ∧
    ∀ (v w : ℕ) (P' Q' : ℝ[X]),
      R.1 = X ^ v * (C (D : ℝ) * X - C (x : ℝ)) ^ w * P' →
      R.2 = X ^ v * (C (D : ℝ) * X - C (x : ℝ)) ^ w * Q' →
      ¬ Escapes (qpt D x) (M - v) Q'

/-- `D = 3^d` with `d = n + 6`. -/
def Dfam (n : ℕ) : ℕ := 3 ^ (n + 6)

/-- `a = floor(log_2 D) - 2`. -/
def afam (n : ℕ) : ℕ := Nat.log 2 (Dfam n) - 2

/-- `x = 2^a`. -/
def xfam (n : ℕ) : ℕ := 2 ^ afam n

/-- `M = ceil(16k/d)` with `k = 2^n`, `d = n + 6`. -/
def Mfam (n : ℕ) : ℕ := ⌈(16 * 2 ^ n : ℚ) / (n + 6)⌉₊

/-- `L = floor(5M/8)`. -/
def Lfam (n : ℕ) : ℕ := 5 * Mfam n / 8

/-- `beta_j = c_(L+1) / c_(L+1-j)`. -/
def betaCoef (L : ℕ) (c : ℕ → ℕ) (j : ℕ) : ℝ := (c (L + 1) : ℝ) / (c (L + 1 - j) : ℝ)

/-- The pairs of `S` multiplied by `c_(L+1)` have `Q_j = beta_j W_j` with
integer `W_j`, the same real span as `S`, and height at most `T`. -/
def ScaledFamily (L : ℕ) (c : ℕ → ℕ) (S : Set (ℝ[X] × ℝ[X])) (T : ℝ) : Prop :=
  (∀ R ∈ (fun R => (c (L + 1) : ℝ) • R) '' S, ∀ j ≤ L,
      ∃ W : ℤ, R.2.coeff j = betaCoef L c j * W) ∧
    Submodule.span ℝ ((fun R => (c (L + 1) : ℝ) • R) '' S) = Submodule.span ℝ S ∧
    ∀ R ∈ (fun R => (c (L + 1) : ℝ) • R) '' S, HeightLE R T

/-- The full claim: the affordable bad subspace and the relative bound with
its persistence for every admissible parameter set and word, and the
asymptotic dimension, height and normalization statements at the scales
`k = 2^n`. -/
def statement : Prop :=
  -- the general construction and the relative bound
  (∀ M L D x a : ℕ, Hyp M L D x a → ∀ c : ℕ → ℕ, IsWord M c →
    (∃ S : Set (ℝ[X] × ℝ[X]), SpanningFamily M L D x a c S) ∧
      RelativeParts M L D x a c) ∧
  -- the scales `k = 2^n`
  (∀ᶠ n in atTop, Hyp (Mfam n) (Lfam n) (Dfam n) (xfam n) (afam n)) ∧
  ((fun n => (dimBound (Mfam n) (Lfam n) (Dfam n) (xfam n) (afam n) : ℝ) -
      (2 * (Lfam n : ℝ) + 2 - (Mfam n : ℝ))) =O[atTop]
    (fun n => (Mfam n : ℝ) / ((n : ℝ) + 6))) ∧
  (∃ C₀ : ℝ, ∀ᶠ n in atTop,
    (Vdim (Mfam n) (Lfam n) (afam n) : ℝ) * (Jbox (Mfam n) (Dfam n) : ℝ) *
        (Bnd (Mfam n) (Dfam n) (xfam n) (afam n) : ℝ) ≤
      (Dfam n : ℝ) ^ ((Mfam n : ℝ) / 4) * Real.exp (C₀ * Mfam n)) ∧
  (∃ C₀ : ℝ, ∀ᶠ n in atTop, ∀ c : ℕ → ℕ, IsWord (Mfam n) c →
    ∃ S : Set (ℝ[X] × ℝ[X]),
      SpanningFamily (Mfam n) (Lfam n) (Dfam n) (xfam n) (afam n) c S ∧
      ScaledFamily (Lfam n) c S
        ((Dfam n : ℝ) ^ ((Mfam n : ℝ) / 4) * Real.exp (C₀ * Mfam n)))

end

end Collatz.L749
