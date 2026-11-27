/-
Collatz/G1Tower/L941_ProperBinaryContactSpans/Statement.lean -- the
statement of claim L941 (proper binary contact spans).

Wiki claim: wiki/theory/g1_tower/L941_proper_binary_contact_spans.
Statement field: Let h>=2, alpha=2^h, p=2h+1, M>=2p-1,
L_0=M-p+1, delta>=0 and L=L_0+delta<M be integers.
Let c_0=1 and c_(i+1)/c_i follow the periodic binary
transition word 1^h 0^(h+1), and put H_M=sum_(i<M)c_i z^i.
Define P=sum_(j<p)min(2^j,alpha)z^j, Q=1-alpha z^p,
C=(2^(h(h+1))-1)/[(alpha-1)(2alpha-1)],
e=floor((M+h+2)/p), and H_*=8(p+1)alpha^(e+2).
Let K be the real space of pairs R=(A,B) of degree at most L
with BH_M-A=0 mod z^M, and let S_T span all integral such
pairs of ordinary joint coefficient height at most T.
For T>=H_* satisfying 2(p+2)alpha^(delta+2)T<C,
S_T is exactly the hyperplane in K defined by E_R(alpha)=0,
where E_R=z^(-M)(PB-QA) is a polynomial of degree at most
delta+1. The dimensions are dim K=2L-M+2 and
dim S_T=2L-M+1. The span S_T has formal rank two and
evaluated rank two at every real q other than 0 and alpha.
In fact integral rows R_0=(P,Q), R_1 of degrees p,L_0,
heights at most H_*, and full contact M satisfy
det(R_0,R_1)=alpha^e z^M(z-alpha).
Consequently these conclusions hold for every real V with
S_H subset V subset S_(F H), whenever F>=1, H>=H_* and
2(p+2)alpha^(delta+2)F H<C.
At k=2^n,d=n+6,M=ceil(16k/d), choose L_0 as the largest
integer <=floor(5M/8) with the parity of M, and h=(M-L_0)/2.
For every nonnegative delta=o(M), every positive F and H
with log_2 F=O(M), and log_2 H=(M/4)log_2(3^d)+o(Md),
H>=H_* and 2(p+2)alpha^(delta+2)F H<C hold for all
sufficiently large n. The
indicated finite words can occupy all sufficiently late disjoint
dyadic-start windows of one infinite binary word. Thus completeness,
formal rank two and the full permitted asymptotic price
do not imply affordability of the whole kernel. This family
still supplies direct signed literal separation at the
prescribed q=2^(floor(log_2(3^d))-2)/3^d, and the row R_0
has the independent bounded comparison 1<=P(q)/Q(q)<2.

Rendering notes:

* Rows are pairs `R = (A, B) = (R.1, R.2)` of real polynomials; `K` is
  `kernelK` and `S_T` is `spanS`, the real span of the integral rows of
  `K` of joint coefficient height at most `T` (`IsIntRow`, `HeightLE`).
  `E_R` is `Epoly`, the exact quotient `(P B - Q A) /ₘ z^M`, and the
  card's `z^M E_R = P B - Q A` with `deg E_R <= delta + 1` is stated
  for every row of `K`.
* Formal rank is `formalRank`, the dimension over `RatFunc ℝ` of the
  span of the rows; evaluated rank at `q` is `evalRank`, the dimension
  of the image `{(A(q), B(q))}`. `HyperplaneConclusions` packages the
  conclusions on a space `V`: the hyperplane description `E_R(alpha) = 0`
  inside `K`, `dim V = 2L - M + 1` (an integer equation), formal rank
  two, and evaluated rank two at every real `q` other than `0` and
  `alpha`.
* The standing hypotheses `h >= 2`, `M >= 2p - 1`, `L = L_0 + delta < M`
  are `Admissible`; the integer constants are `L0`, `eExp`, and the
  real constants `Cconst`, `Hstar`. The coefficients `c_i` are `cseq`,
  driven by the transition letters `transBit` of the word `1^h 0^(h+1)`.
* `PricedPair` is the pair of integral rows `R_0 = (P, Q)`, `R_1` of
  degrees `p`, `L_0` (`rowDeg`), heights at most `H_*`, and full contact
  `M` (`Contact`); the determinant identity is stated as
  `P B_1 - Q A_1 = alpha^e z^M (z - alpha)`.
* The sandwich clause quantifies over all real `F`, `H` and every real
  subspace `V` with `S_H <= V <= S_(F H)`, with `F >= 1`.
* The family at `k = 2^n`, `d = n + 6` is `Mfam`, `L0fam` (via
  `Nat.findGreatest`), `hfam`, `qfam`. `FamilyHyp` renders the growth
  hypotheses on `delta`, `F`, `H`: `F` and `H` are positive sequences,
  `delta = o(M)`, `log_2 F = O(M)` and
  `log_2 H - (M/4) log_2(3^d) = o(M d)`, all along `atTop`.
* The "paid rows" of the logarithmic family are the pair `(R_0, R_1)`
  of `PricedPair`. Direct signed literal separation at `q` is the
  displayed disjunction, for every real `y` and `u != 1`, over the two
  rows; the bounded comparison is `1 <= P(q)/Q(q) < 2`. The rows lie in
  `S_H` for the stated `delta`.
* The windows are the existence of `N` with
  `2^m + (M_m - 1) <= 2^n` for `N <= m < n` (disjoint dyadic-start
  windows) and of one infinite word `w : ℕ → Bool` agreeing with
  `transBit (hfam n)` on the window `[2^n, 2^n + M_n - 1)` for all
  sufficiently large `n`.
-/
import Mathlib

open Polynomial Filter Asymptotics

namespace Collatz.L941

/-- Transition letter `i` of the periodic word `1^h 0^(h+1)`: `true` means the
coefficient doubles. -/
def transBit (h i : ℕ) : Bool := decide (i % (2 * h + 1) < h)

/-- The coefficients `c_i`: `c_0 = 1`, `c_(i+1) / c_i` follows the word. -/
def cseq (h : ℕ) : ℕ → ℕ
  | 0 => 1
  | i + 1 => cseq h i * (if transBit h i then 2 else 1)

noncomputable section

/-- `H_M = ∑_{i<M} c_i z^i`. -/
def Hpoly (h M : ℕ) : ℝ[X] := ∑ i ∈ Finset.range M, C (cseq h i : ℝ) * X ^ i

/-- `P = ∑_{j<p} min(2^j, α) z^j`, with `p = 2h+1`, `α = 2^h`. -/
def Ppoly (h : ℕ) : ℝ[X] :=
  ∑ j ∈ Finset.range (2 * h + 1), C ((min (2 ^ j) (2 ^ h) : ℕ) : ℝ) * X ^ j

/-- `Q = 1 - α z^p`. -/
def Qpoly (h : ℕ) : ℝ[X] := 1 - C ((2 : ℝ) ^ h) * X ^ (2 * h + 1)

/-- `L_0 = M - p + 1`. -/
def L0 (h M : ℕ) : ℕ := M - (2 * h + 1) + 1

/-- `C = (2^(h(h+1)) - 1) / ((α - 1)(2α - 1))`. -/
def Cconst (h : ℕ) : ℝ :=
  ((2 : ℝ) ^ (h * (h + 1)) - 1) / (((2 : ℝ) ^ h - 1) * (2 * (2 : ℝ) ^ h - 1))

/-- `e = floor((M + h + 2) / p)`. -/
def eExp (h M : ℕ) : ℕ := (M + h + 2) / (2 * h + 1)

/-- `H_* = 8 (p + 1) α^(e+2)`. -/
def Hstar (h M : ℕ) : ℝ :=
  8 * (((2 * h + 1 : ℕ) : ℝ) + 1) * ((2 : ℝ) ^ h) ^ (eExp h M + 2)

/-- The pair `R = (A, B)` has full contact `M`: `B H_M - A = 0 mod z^M`. -/
def Contact (h M : ℕ) (R : ℝ[X] × ℝ[X]) : Prop :=
  X ^ M ∣ R.2 * Hpoly h M - R.1

/-- The real space `K` of pairs `R = (A, B)` of degree at most `L` with
`B H_M - A = 0 mod z^M`. -/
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

/-- The degree of a row: the larger degree of its two entries. -/
def rowDeg (R : ℝ[X] × ℝ[X]) : ℕ := max R.1.natDegree R.2.natDegree

/-- `S_T`: the real span of all integral pairs of `K` of height at most `T`. -/
def spanS (h M L : ℕ) (T : ℝ) : Submodule ℝ (ℝ[X] × ℝ[X]) :=
  Submodule.span ℝ {R | R ∈ kernelK h M L ∧ IsIntRow R ∧ HeightLE R T}

/-- `E_R = z^(-M) (P B - Q A)`. -/
def Epoly (h M : ℕ) (R : ℝ[X] × ℝ[X]) : ℝ[X] :=
  (Ppoly h * R.2 - Qpoly h * R.1) /ₘ (X ^ M)

/-- Formal rank: the dimension over `ℝ(z)` of the span of the pairs. -/
def formalRank (V : Submodule ℝ (ℝ[X] × ℝ[X])) : ℕ :=
  Module.finrank (RatFunc ℝ) (Submodule.span (RatFunc ℝ)
    ((fun R : ℝ[X] × ℝ[X] =>
      ((algebraMap ℝ[X] (RatFunc ℝ) R.1, algebraMap ℝ[X] (RatFunc ℝ) R.2) :
        RatFunc ℝ × RatFunc ℝ)) '' (V : Set (ℝ[X] × ℝ[X]))))

/-- Evaluated rank at `q`: the dimension of `{(A(q), B(q))}`. -/
def evalRank (q : ℝ) (V : Submodule ℝ (ℝ[X] × ℝ[X])) : ℕ :=
  Module.finrank ℝ (V.map ((Polynomial.leval q).prodMap (Polynomial.leval q)))

/-- The standing hypotheses on `(h, M, δ)`. -/
def Admissible (h M δ : ℕ) : Prop :=
  2 ≤ h ∧ 2 * (2 * h + 1) - 1 ≤ M ∧ L0 h M + δ < M

/-- The conclusions about a space `V`: it is the hyperplane `E_R(α) = 0` of `K`,
of dimension `2L - M + 1`, of formal rank two and of evaluated rank two at every
real `q` other than `0` and `α`. -/
def HyperplaneConclusions (h M δ : ℕ) (V : Submodule ℝ (ℝ[X] × ℝ[X])) : Prop :=
  (∀ R, R ∈ V ↔
      R ∈ kernelK h M (L0 h M + δ) ∧ (Epoly h M R).eval ((2 : ℝ) ^ h) = 0) ∧
    (Module.finrank ℝ V : ℤ) = 2 * ((L0 h M + δ : ℕ) : ℤ) - M + 1 ∧
    formalRank V = 2 ∧
    ∀ q : ℝ, q ≠ 0 → q ≠ (2 : ℝ) ^ h → evalRank q V = 2

/-- Two integral rows of degrees `p` and `L_0`, heights at most `H_*`, and full
contact `M`, the first being `(P, Q)`. -/
def PricedPair (h M : ℕ) (R₀ R₁ : ℝ[X] × ℝ[X]) : Prop :=
  R₀ = (Ppoly h, Qpoly h) ∧ IsIntRow R₀ ∧ IsIntRow R₁ ∧
    rowDeg R₀ = 2 * h + 1 ∧ rowDeg R₁ = L0 h M ∧
    HeightLE R₀ (Hstar h M) ∧ HeightLE R₁ (Hstar h M) ∧
    Contact h M R₀ ∧ Contact h M R₁

/-- `k = 2^n`, `d = n + 6`, `M = ceil(16 k / d)`. -/
def Mfam (n : ℕ) : ℕ := ⌈(16 * 2 ^ n : ℚ) / (n + 6)⌉₊

/-- `L_0`: the largest integer `≤ floor(5M/8)` with the parity of `M`. -/
def L0fam (n : ℕ) : ℕ :=
  Nat.findGreatest (fun x => x % 2 = Mfam n % 2) (5 * Mfam n / 8)

/-- `h = (M - L_0) / 2`. -/
def hfam (n : ℕ) : ℕ := (Mfam n - L0fam n) / 2

/-- The prescribed point `q = 2^(floor(log_2(3^d)) - 2) / 3^d`, `d = n + 6`. -/
def qfam (n : ℕ) : ℝ := (2 : ℝ) ^ (Nat.log 2 (3 ^ (n + 6)) - 2) / 3 ^ (n + 6)

/-- The growth hypotheses on `δ`, `F`, `H`: `F, H > 0`, `δ = o(M)`,
`log_2 F = O(M)`, `log_2 H = (M/4) log_2(3^d) + o(M d)`. -/
def FamilyHyp (δ : ℕ → ℕ) (F H : ℕ → ℝ) : Prop :=
  (∀ n, 0 < F n) ∧ (∀ n, 0 < H n) ∧
  ((fun n => (δ n : ℝ)) =o[atTop] (fun n => (Mfam n : ℝ))) ∧
  ((fun n => Real.logb 2 (F n)) =O[atTop] (fun n => (Mfam n : ℝ))) ∧
  ((fun n => Real.logb 2 (H n) - (Mfam n : ℝ) / 4 * Real.logb 2 ((3 : ℝ) ^ (n + 6))) =o[atTop]
    (fun n => (Mfam n : ℝ) * ((n : ℝ) + 6)))

/-- The full claim: the structure theory for every admissible
`(h, M, δ)`, the logarithmic family, and the windows of one infinite
binary word. -/
def statement : Prop :=
  -- the structure theory for every admissible `(h, M, δ)`
  (∀ h M δ : ℕ, Admissible h M δ →
    (∀ R ∈ kernelK h M (L0 h M + δ),
      X ^ M * Epoly h M R = Ppoly h * R.2 - Qpoly h * R.1 ∧
        (Epoly h M R).natDegree ≤ δ + 1) ∧
    (Module.finrank ℝ (kernelK h M (L0 h M + δ)) : ℤ) = 2 * ((L0 h M + δ : ℕ) : ℤ) - M + 2 ∧
    (∀ T : ℝ, Hstar h M ≤ T →
      2 * (((2 * h + 1 : ℕ) : ℝ) + 2) * ((2 : ℝ) ^ h) ^ (δ + 2) * T < Cconst h →
        HyperplaneConclusions h M δ (spanS h M (L0 h M + δ) T)) ∧
    (∃ R₁ : ℝ[X] × ℝ[X], PricedPair h M (Ppoly h, Qpoly h) R₁ ∧
      Ppoly h * R₁.2 - Qpoly h * R₁.1 =
        C (((2 : ℝ) ^ h) ^ eExp h M) * X ^ M * (X - C ((2 : ℝ) ^ h))) ∧
    (∀ (F H : ℝ) (V : Submodule ℝ (ℝ[X] × ℝ[X])), Hstar h M ≤ H → 1 ≤ F →
      2 * (((2 * h + 1 : ℕ) : ℝ) + 2) * ((2 : ℝ) ^ h) ^ (δ + 2) * (F * H) < Cconst h →
      spanS h M (L0 h M + δ) H ≤ V → V ≤ spanS h M (L0 h M + δ) (F * H) →
        HyperplaneConclusions h M δ V)) ∧
  -- the logarithmic family: the inequalities, the prescribed point, the rows
  (∀ (δ : ℕ → ℕ) (F H : ℕ → ℝ), FamilyHyp δ F H →
    ∀ᶠ n in atTop,
      Admissible (hfam n) (Mfam n) (δ n) ∧ L0fam n = L0 (hfam n) (Mfam n) ∧
      Hstar (hfam n) (Mfam n) ≤ H n ∧
      2 * (((2 * hfam n + 1 : ℕ) : ℝ) + 2) * ((2 : ℝ) ^ hfam n) ^ (δ n + 2) * (F n * H n) <
        Cconst (hfam n) ∧
      ∃ R₁ : ℝ[X] × ℝ[X],
        PricedPair (hfam n) (Mfam n) (Ppoly (hfam n), Qpoly (hfam n)) R₁ ∧
        (Ppoly (hfam n), Qpoly (hfam n)) ∈
          spanS (hfam n) (Mfam n) (L0 (hfam n) (Mfam n) + δ n) (H n) ∧
        R₁ ∈ spanS (hfam n) (Mfam n) (L0 (hfam n) (Mfam n) + δ n) (H n) ∧
        (∀ y u : ℝ, u ≠ 1 →
          y * (Qpoly (hfam n)).eval (qfam n) + (1 - u) * (Ppoly (hfam n)).eval (qfam n) ≠ 0 ∨
          y * R₁.2.eval (qfam n) + (1 - u) * R₁.1.eval (qfam n) ≠ 0) ∧
        1 ≤ (Ppoly (hfam n)).eval (qfam n) / (Qpoly (hfam n)).eval (qfam n) ∧
        (Ppoly (hfam n)).eval (qfam n) / (Qpoly (hfam n)).eval (qfam n) < 2) ∧
  -- the windows of one infinite binary word
  (∃ N : ℕ, ∀ m n : ℕ, N ≤ m → m < n → 2 ^ m + (Mfam m - 1) ≤ 2 ^ n) ∧
  (∃ w : ℕ → Bool, ∀ᶠ n in atTop, ∀ i < Mfam n - 1, w (2 ^ n + i) = transBit (hfam n) i)

end

end Collatz.L941
