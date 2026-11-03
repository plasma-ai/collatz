/-
Collatz/G1Tower/L756_RenewalDegreePrice/Statement.lean -- the statement of
claim L756 (renewal degree price).

Wiki claim: wiki/theory/g1_tower/L756_renewal_degree_price.
Statement field: For every integer M>=64 put L=floor(5M/8), r=M-L-1, c_0=1,
c_(i+1)=2^(b_i)c_i for arbitrary b_i in {0,1}, and
S_M=sum_(i=1)^(M-1)(2c_(i-1)-c_i)z^i.
If s is a nonnegative integer and R=r+s<=L-1, put u=R+1.
For every integer H>=1
with H^(s+1)>(2u)^r 2^[r(r-1)/2], there is a nonzero integer
renewal row V S_M-U=0 mod z^M with deg U<=L, deg V<=R.
Its associated contact pair P=V-U, Q=(1-2z)V has joint
coefficient height at most (u+1)c_(L+1)H.
At k=2^n, d=n+6, M=ceil(16k/d), s=ceil(M/d),
at all sufficiently late n this gives
log_2 height(P,Q)<=9Md/128+O(M), uniformly in the word.
It does not assert relative escape for this row.
Conversely let h be the largest odd integer at most r/2,
let t>=4 be a power of two with t<=h and p=2h+t<=L-1,
and put ell=h+t. For every cyclic phase of the repeated word
1^h 0^ell, for every 0<=v<L each nonzero integer contact pair
of order K=M-v and degree at most m=L-v that does not share
the period rational function has final primitive height C satisfying
log_2 C>(h^2-h)/t-h-2-log_2(p+2), even after arbitrary common
polynomial cancellation with its contact loss. In particular
this applies to every renewal row with denominator degree
below both m and p. Taking t to be
the largest power of two at most M/(64d) forces every row
below renewal degree p to exceed D^(M/4)exp(cM), D=3^d,
for every fixed c at all sufficiently late scales. Every
affordable original contact pair then shares the period
function; at order M their coefficient span has dimension
exactly L-p+1. Thus an affordable renewal selector can require at least
M/(128d)-3 extra degrees beyond r. On the same windows the
period renewal denominator of degree p gives, after cancelling
1-2z, a primitive pair of height 2^h and relative escape for
every 0<q<=1/4. The lower bound therefore rejects bounded
retries and does not obstruct the full relative supplier.

Rendering notes:

* The statement is the conjunction `statement` of seven parts:
  `upperPart` (the integer pigeonhole row at every `M >= 64`),
  `asympPart` (its logarithmic-scale form), `lowerPart` (the lower
  height bound for pairs not sharing the period function),
  `lowerRenewalPart` (its application to renewal rows), `windowPart`
  (the `D^(M/4) exp(cM)` exceedance and the `M/(128 d) - 3` degree
  surplus), `spanPart` (sharing and the span dimension) and
  `cheapPart` (the period pair with relative escape). The sentence
  "It does not assert relative escape for this row" and the closing
  remarks about retries and the relative supplier assert nothing and
  have no part.
* Words are `b : ℕ → ℕ` with `b i ≤ 1`, with `c_0 = 1` and
  `c_(i+1) = 2^(b_i) c_i` as `cSeq`; `S_M` is `sPoly`. `L = floor(5M/8)`
  and `r = M - L - 1` are `winL`, `winR` (natural division and
  truncated subtraction, exact for `M >= 64`). `V S_M - U = 0 mod z^K`
  with `V` nonzero is `IsContactRow b K U V`; the associated contact
  pair `P = V - U`, `Q = (1 - 2z) V` is written out at each use.
  "Joint coefficient height at most `Y`" is `HeightLE`, a bound on the
  absolute value of every coefficient of both entries; the upper
  height is `(R + 2) c_(L+1) H` with `R = r + s`, i.e. `(u + 1) c_(L+1) H`.
* Affordability cap. "Affordable" is a coefficient bound by the real
  `affordCap c n M = (3^d)^(M/4) exp(c M)`, `D = 3^d` and `d = n + 6`,
  with `M/4` the real quotient; `affordableSet T M h t s` is the set of
  integer pairs `(P, Q)`, not both zero, of degree at most `L` with
  `z^M | P - Q G` for `G` the order-`M` truncation `gPoly` of the
  periodic word, all of whose coefficients (in both entries) are at most
  `T` in absolute value.
* Coefficient span over `ℚ`. The span of the affordable pairs is the
  `ℚ`-linear span, inside `ℚ^(2(L+1))`, of the coefficient vectors
  `coeffVec L P Q` (the `L + 1` coefficients of `P` followed by those of
  `Q`); its dimension is `Module.finrank ℚ` of that span, claimed equal
  to `L - p + 1`. "Share the period function" is the cross-multiplied
  identity `P B = Q A_s` for the period numerator `perNum` and
  denominator `perDen`.
* Renewal row. A renewal row of the periodic word at order `K = M - v`
  is `IsContactRow (perWord h t s) (M - v) U V` read through
  `U.natDegree ≤ L - v`; "denominator degree below both `m` and `p`" is
  `V.natDegree < min (L - v) p`; its contact pair is `P = V - U`,
  `Q = (1 - 2z) V`, and the final primitive height is bounded through
  `FinalHeight` for the quantified cancellation. The lower bound for
  general pairs requires `P ≠ 0 ∨ Q ≠ 0`, degrees at most `L - v`, order
  `M - v` contact with the word, and `P B ≠ Q A_s`. In `cheapPart` the
  renewal row of the period denominator is `U = B - (1 - 2z) A_s`,
  `V = B`, at the full order `M`.
* Phase range. A cyclic phase is `s : ℕ`; `perWord h t s i` reads the
  repeated word `1^h 0^ell` at position `(i + s) mod p`, so every
  natural `s` is a cyclic phase and each phase mod `p` occurs. The
  loss `v` ranges over `v < L` (natural numbers `0 <= v < L`), and in
  `spanPart` and `cheapPart` the phase `s` is likewise arbitrary.
* "Final primitive height `C`" with arbitrary common polynomial
  cancellation is `FinalHeight bd P Q`: for every nonzero `F` with
  `P = F P'`, `Q = F Q'` and `(P', Q')` primitive (no integer constant
  divisor other than a unit), every height bound `Y` of `(P', Q')`
  satisfies `bd Y`; `lowerBd` is
  `(h^2 - h)/t - h - 2 - log_2 (p + 2) < log_2 Y`. `LowerData` is
  "`h` the largest odd integer at most `r/2`, `t >= 4` a power of two
  with `t <= h`, `p = 2h + t <= L - 1`".
* "At all sufficiently late `n`" is `∃ n₀, ∀ n ≥ n₀`; "`O(M)`" is the
  existential `C₀`, uniform in the word; `scaleM`, `scaleS`, `scaleD`
  are `M = ceil(16 * 2^n / d)`, `s = ceil(M / d)`, `d = n + 6`
  (real ceilings). `Windows n M t h` is `M = scaleM n`, `t` the largest
  power of two with `64 d t <= M`, and `h` the largest odd integer at
  most `r/2`.
* Relative escape is `RelEscape M q Q`: `|Q(q)| > N(Q) (2q)^M / (1 - 2q)`
  with `N(Q) = sum_i |Q_i| 2^(-i)` (`normHalf`), the form used by the
  corpus. The `cheapPart` height `2^h` is attained by `B`
  (`∃ i, |B.coeff i| = 2^h`), and primitivity is over `ℤ` plus
  coprimality over `ℚ`.
-/
import Mathlib

namespace Collatz.L756

open Polynomial

/-- `c_0 = 1`, `c_(i+1) = 2^(b_i) c_i`. -/
def cSeq (b : ℕ → ℕ) : ℕ → ℕ
  | 0 => 1
  | i + 1 => 2 ^ b i * cSeq b i

/-- `S_M = sum_(i=1)^(M-1) (2 c_(i-1) - c_i) z^i`. -/
noncomputable def sPoly (b : ℕ → ℕ) (M : ℕ) : ℤ[X] :=
  ∑ i ∈ Finset.Ico 1 M, C ((2 * cSeq b (i - 1) : ℤ) - cSeq b i) * X ^ i

/-- The truncation `sum_(i<K) c_i z^i` of the generating function of the word;
`P`, `Q` have contact of order `K` with the word when `z^K` divides
`P - Q * gPoly b K`. -/
noncomputable def gPoly (b : ℕ → ℕ) (K : ℕ) : ℤ[X] :=
  ∑ i ∈ Finset.range K, C (cSeq b i : ℤ) * X ^ i

/-- `L = floor(5M/8)`. -/
def winL (M : ℕ) : ℕ := 5 * M / 8

/-- `r = M - L - 1`. -/
def winR (M : ℕ) : ℕ := M - winL M - 1

/-- `d = n + 6` (at `k = 2^n`). -/
def scaleD (n : ℕ) : ℕ := n + 6

/-- `M = ceil(16k/d)` at `k = 2^n`. -/
noncomputable def scaleM (n : ℕ) : ℕ := ⌈(16 * 2 ^ n : ℝ) / scaleD n⌉₊

/-- `s = ceil(M/d)`. -/
noncomputable def scaleS (n : ℕ) : ℕ := ⌈(scaleM n : ℝ) / scaleD n⌉₊

/-- `V S_K - U = 0 mod z^K` with `V` nonzero. -/
def IsContactRow (b : ℕ → ℕ) (K : ℕ) (U V : ℤ[X]) : Prop :=
  V ≠ 0 ∧ X ^ K ∣ V * sPoly b K - U

/-- Joint coefficient height of the pair `P`, `Q` is at most `Y`. -/
def HeightLE (P Q : ℤ[X]) (Y : ℕ) : Prop :=
  ∀ i, |P.coeff i| ≤ Y ∧ |Q.coeff i| ≤ Y

/-- The word `1^h 0^ell`, `ell = h + t`, repeated forever and read from the
cyclic phase `s`; the period is `p = h + ell = 2h + t`. -/
def perWord (h t s : ℕ) (i : ℕ) : ℕ := if (i + s) % (2 * h + t) < h then 1 else 0

/-- The period numerator `A_s = sum_(i<p) c_i^(s) z^i`. -/
noncomputable def perNum (h t s : ℕ) : ℤ[X] := gPoly (perWord h t s) (2 * h + t)

/-- The period denominator `B = 1 - 2^h z^p`. -/
noncomputable def perDen (h t : ℕ) : ℤ[X] := 1 - C (2 ^ h : ℤ) * X ^ (2 * h + t)

/-- `h` is the largest odd integer at most `r/2`. -/
def IsLargestOdd (r h : ℕ) : Prop :=
  Odd h ∧ 2 * h ≤ r ∧ ∀ h', Odd h' → 2 * h' ≤ r → h' ≤ h

/-- `t >= 4` is a power of two with `t <= h` and `p = 2h + t <= L - 1`. -/
def LowerData (M h t : ℕ) : Prop :=
  IsLargestOdd (winR M) h ∧ (∃ j, t = 2 ^ j) ∧ 4 ≤ t ∧ t ≤ h ∧ 2 * h + t ≤ winL M - 1

/-- The lower bound `(h^2 - h)/t - h - 2 - log_2(p + 2) < log_2 Y`. -/
noncomputable def lowerBd (h t Y : ℕ) : Prop :=
  ((h : ℝ) ^ 2 - h) / t - h - 2 - Real.logb 2 ((2 * h + t : ℕ) + 2) < Real.logb 2 Y

/-- Every final primitive pair `P'`, `Q'` obtained from `P`, `Q` by cancelling an
arbitrary common polynomial factor `F` has every height bound `Y` satisfying `bd`. -/
def FinalHeight (bd : ℕ → Prop) (P Q : ℤ[X]) : Prop :=
  ∀ F P' Q' : ℤ[X], F ≠ 0 → P = F * P' → Q = F * Q' →
    (∀ g : ℤ, C g ∣ P' → C g ∣ Q' → IsUnit g) →
    ∀ Y : ℕ, HeightLE P' Q' Y → bd Y

/-- The scale `n`: `M = ceil(16 * 2^n / d)`, `t` the largest power of two at most
`M / (64 d)`, `h` the largest odd integer at most `r / 2`. -/
def Windows (n M t h : ℕ) : Prop :=
  M = scaleM n ∧
    ((∃ j, t = 2 ^ j) ∧ 64 * scaleD n * t ≤ M ∧ M < 64 * scaleD n * (2 * t)) ∧
    IsLargestOdd (winR M) h

/-- The affordability cap `D^(M/4) exp(c M)`, `D = 3^d`. -/
noncomputable def affordCap (c : ℝ) (n M : ℕ) : ℝ :=
  ((3 : ℝ) ^ scaleD n) ^ ((M : ℝ) / 4) * Real.exp (c * M)

/-- Nonzero integer contact pairs of order `M` and degree at most `L` with the
periodic word of phase `s`, all of whose coefficients are at most `T`. -/
def affordableSet (T : ℝ) (M h t s : ℕ) : Set (ℤ[X] × ℤ[X]) :=
  {pq | (pq.1 ≠ 0 ∨ pq.2 ≠ 0) ∧ pq.1.natDegree ≤ winL M ∧ pq.2.natDegree ≤ winL M ∧
    X ^ M ∣ pq.1 - pq.2 * gPoly (perWord h t s) M ∧
    ∀ i, ((|pq.1.coeff i| : ℤ) : ℝ) ≤ T ∧ ((|pq.2.coeff i| : ℤ) : ℝ) ≤ T}

/-- The coefficient vector of a pair of degree at most `L`. -/
def coeffVec (L : ℕ) (P Q : ℤ[X]) : Fin (L + 1) ⊕ Fin (L + 1) → ℚ :=
  Sum.elim (fun i => (P.coeff i : ℚ)) (fun i => (Q.coeff i : ℚ))

/-- `N(Q) = sum_i |Q_i| 2^(-i)`. -/
noncomputable def normHalf (Q : ℤ[X]) : ℝ :=
  ∑ i ∈ Finset.range (Q.natDegree + 1), |(Q.coeff i : ℝ)| * (1 / 2) ^ i

/-- Relative escape of the denominator `Q` at `q`, contact `M`:
`|Q(q)| > N(Q) (2q)^M / (1 - 2q)` (as in the corpus: L749, L750, L755). -/
noncomputable def RelEscape (M : ℕ) (q : ℝ) (Q : ℤ[X]) : Prop :=
  normHalf Q * ((2 * q) ^ M / (1 - 2 * q)) < |aeval q Q|

/-- Upper bound: an affordable renewal row after degree slack. -/
def upperPart : Prop :=
  ∀ M : ℕ, 64 ≤ M → ∀ b : ℕ → ℕ, (∀ i, b i ≤ 1) → ∀ s : ℕ,
    winR M + s ≤ winL M - 1 → ∀ H : ℕ, 1 ≤ H →
    (2 * (winR M + s + 1)) ^ winR M * 2 ^ (winR M * (winR M - 1) / 2) < H ^ (s + 1) →
    ∃ U V : ℤ[X], IsContactRow b M U V ∧ U.natDegree ≤ winL M ∧
      V.natDegree ≤ winR M + s ∧
      HeightLE (V - U) ((1 - 2 * X) * V) ((winR M + s + 2) * cSeq b (winL M + 1) * H)

/-- The upper bound at the logarithmic scales, uniformly in the word. -/
def asympPart : Prop :=
  ∃ C₀ : ℝ, ∃ n₀ : ℕ, ∀ n ≥ n₀, ∀ M : ℕ, M = scaleM n → ∀ b : ℕ → ℕ, (∀ i, b i ≤ 1) →
    winR M + scaleS n ≤ winL M - 1 ∧
    ∃ U V : ℤ[X], IsContactRow b M U V ∧ U.natDegree ≤ winL M ∧
      V.natDegree ≤ winR M + scaleS n ∧
      ∃ Y : ℕ, HeightLE (V - U) ((1 - 2 * X) * V) Y ∧
        Real.logb 2 Y ≤ 9 * M * scaleD n / 128 + C₀ * M

/-- Lower bound for contact pairs not sharing the period function. -/
def lowerPart : Prop :=
  ∀ M h t : ℕ, 64 ≤ M → LowerData M h t → ∀ s v : ℕ, v < winL M →
    ∀ P Q : ℤ[X], (P ≠ 0 ∨ Q ≠ 0) → P.natDegree ≤ winL M - v → Q.natDegree ≤ winL M - v →
    X ^ (M - v) ∣ P - Q * gPoly (perWord h t s) (M - v) →
    P * perDen h t ≠ Q * perNum h t s →
    FinalHeight (lowerBd h t) P Q

/-- The lower bound applies to every renewal row of denominator degree below
both `m` and `p`. -/
def lowerRenewalPart : Prop :=
  ∀ M h t : ℕ, 64 ≤ M → LowerData M h t → ∀ s v : ℕ, v < winL M →
    ∀ U V : ℤ[X], IsContactRow (perWord h t s) (M - v) U V →
    U.natDegree ≤ winL M - v → V.natDegree < min (winL M - v) (2 * h + t) →
    FinalHeight (lowerBd h t) (V - U) ((1 - 2 * X) * V)

/-- Every row below renewal degree `p` exceeds `D^(M/4) exp(cM)`, and `p` exceeds
`r` by more than `M/(128 d) - 3`. -/
def windowPart : Prop :=
  ∀ c : ℝ, ∃ n₀ : ℕ, ∀ n ≥ n₀, ∀ M t h : ℕ, Windows n M t h →
    LowerData M h t ∧
    ((winR M : ℝ) + M / (128 * scaleD n) - 3 < ((2 * h + t : ℕ) : ℝ)) ∧
    ∀ s v : ℕ, v < winL M →
      ∀ U V : ℤ[X], IsContactRow (perWord h t s) (M - v) U V →
      U.natDegree ≤ winL M - v → V.natDegree < min (winL M - v) (2 * h + t) →
      FinalHeight (fun Y => affordCap c n M < Y) (V - U) ((1 - 2 * X) * V)

/-- Affordable original contact pairs share the period function, and their
coefficient span has dimension `L - p + 1`. -/
def spanPart : Prop :=
  ∀ c : ℝ, ∃ n₀ : ℕ, ∀ n ≥ n₀, ∀ M t h : ℕ, Windows n M t h → ∀ s : ℕ,
    (∀ pq ∈ affordableSet (affordCap c n M) M h t s,
      pq.1 * perDen h t = pq.2 * perNum h t s) ∧
    Module.finrank ℚ (Submodule.span ℚ
      ((fun pq : ℤ[X] × ℤ[X] => coeffVec (winL M) pq.1 pq.2) ''
        affordableSet (affordCap c n M) M h t s)) = winL M - (2 * h + t) + 1

/-- The period renewal denominator of degree `p`, after cancelling `1 - 2z`,
gives a primitive coprime pair of height `2^h` with exact contact and relative
escape for every `0 < q <= 1/4`. -/
def cheapPart : Prop :=
  ∀ M h t : ℕ, 64 ≤ M → LowerData M h t → ∀ s : ℕ,
    IsContactRow (perWord h t s) M (perDen h t - (1 - 2 * X) * perNum h t s) (perDen h t) ∧
    (perDen h t - (1 - 2 * X) * perNum h t s).natDegree ≤ winL M ∧
    (perDen h t).natDegree = 2 * h + t ∧ 2 * h + t ≤ winL M ∧
    (∀ g : ℤ, C g ∣ perNum h t s → C g ∣ perDen h t → IsUnit g) ∧
    IsCoprime ((perNum h t s).map (Int.castRingHom ℚ)) ((perDen h t).map (Int.castRingHom ℚ)) ∧
    HeightLE (perNum h t s) (perDen h t) (2 ^ h) ∧ (∃ i, |(perDen h t).coeff i| = 2 ^ h) ∧
    (∀ K : ℕ, X ^ K ∣ perNum h t s - perDen h t * gPoly (perWord h t s) K) ∧
    ∀ q : ℝ, 0 < q → q ≤ 1 / 4 → RelEscape M q (perDen h t)

/-- Claim L756. -/
def statement : Prop :=
  upperPart ∧ asympPart ∧ lowerPart ∧ lowerRenewalPart ∧ windowPart ∧ spanPart ∧ cheapPart

end Collatz.L756
