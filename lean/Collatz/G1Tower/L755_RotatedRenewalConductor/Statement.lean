/-
Collatz/G1Tower/L755_RotatedRenewalConductor/Statement.lean -- the
statement of claim L755 (rotated renewal conductor).

Wiki claim: wiki/theory/g1_tower/L755_rotated_renewal_conductor.
Statement field: For every integer M>=64 put L=floor(5M/8), p=M-L, and choose
coprime h,ell>=2 with h+ell=p as follows: h=(p-1)/2 when p
is odd, h=p/2-1 when p=0 mod 4, and h=p/2-2 when p=2 mod 4;
put ell=p-h. There is an explicitly constructed cyclic phase s
of the repeating binary word 1^h 0^ell such that, for its first
M coefficients c_0=1, c_(i+1)=2^(b_i)c_i and
S_M=sum_(n=1)^(M-1)(2c_(n-1)-c_n)z^n, the rational solution
space of V S_M-U=0 mod z^M, deg U<=L, deg V<p is
one-dimensional. Its primitive integer generator (U,V), oriented
by V(0)>0, has |V_j|<=2^j V(0). The associated integer pair
P=V-U, Q=(1-2z)V is primitive and coprime, deg P=L,
deg Q<=p, has QH_M-P=0 mod z^M, and obeys
sum_(j>=1)|Q_j|7^(-j)<(4/5)Q(0) and
|Q(q)|>N(Q)(2q)^M/(1-2q) for every 0<q<=1/4, where
H_M=sum_(i<M)c_i z^i and N(Q)=sum_j |Q_j|2^(-j).
Nevertheless D_*=(2^(h ell)-1)/[(2^h-1)(2^ell-1)] divides
its nonzero coefficient P_L, so its joint height is greater
than 2^(h ell-h-ell). On the same word the primitive period
pair (A_s,1-2^h z^p), A_s=sum_(i<p)c_i z^i, has degrees
at most p, height 2^h, and passes relative escape for every
0<q<=1/4. Thus accepting the unique row with deg V<p merely
because it passes the weak cone does not give the uniform
height D^(M/4)exp(O(M)) at k=2^n, d=n+6, D=3^d,
M=ceil(16k/d). Its quadratic logarithmic cost survives joint
content, common monomial and common polynomial cancellation.

Rendering notes:

* The statement is the conjunction `statement` of two parts, both
  phrased through `Good M T`, the full package at scale `M` whose row
  has joint height above `T`: the first part is `Good M (2^(h ell - h - ell))`
  for every `M >= 64` (together with the facts that `h, ell >= 2` are
  coprime with `h + ell = p`, for the cases of the card's rule `winH`),
  and the closing sentence is the second part, `Good (scaleM n) T` with
  `T = D^(M/4) exp(c M)` for every `c` at all sufficiently late `n`.
  The latter says that the same row (same phase, generator and package)
  exceeds `D^(M/4) exp(c M)` for every fixed `c`, which is the negation
  of the uniform height `D^(M/4) exp(O(M))`. The "explicitly
  constructed" phase is an existential `s < p`; the construction itself
  is not part of the formal statement.
* `L = floor(5M/8)`, `p = M - L`, `h`, `ell` are `winL`, `winP`, `winH`,
  `winEll` (natural division, exact for the stated cases). The word is
  `perWord h ell s i = 1` iff `(s + i) mod p < h` (the repeating word
  `1^h 0^ell` read from the cyclic phase `s`); `c_0 = 1`,
  `c_(i+1) = 2^(b_i) c_i` is `cSeq`, `S_M` is `sPoly` and `H_M` is
  `hPoly`; `A_s` and `1 - 2^h z^p` are `perNum` and `perDen`.
* The solution space `{(U, V) | deg U <= L, deg V < p, z^M | V S_M - U}`
  over `ℚ` is the submodule `contactSpace`; "one-dimensional" is
  `Module.finrank ℚ = 1` and the generator `(U, V)` is an element of it
  (the generator is nonzero since it is jointly primitive, so it spans).
  `(U, V)`, `P`, `Q` are integer polynomials, and `V S_M - U = 0 mod z^M`
  is read in `ℚ[z]` after casting.
* "Primitive" for a pair is `JointPrimitive`: the only integer dividing
  every coefficient of both entries is a unit (joint content one);
  "coprime" for `P, Q` is `IsCoprime` in `ℚ[z]`, i.e. no common
  polynomial factor, which together with primitivity covers the common
  monomial and common polynomial cancellation. `deg P = L` is
  `P.degree = L` and `deg Q <= p` is `Q.degree <= p`.
* `|V_j| <= 2^j V(0)` is stated for every `j` (the coefficients vanish
  from `j = p` on). The cone `sum_(j>=1) |Q_j| 7^(-j)` is the real sum
  over `1 <= j <= deg Q`. Relative escape is `RelEscape M q Q`, with
  `N(Q) = sum_i |Q_i| 2^(-i)` (`normHalf`) and `q` real.
* `D_*` is an integer `D` with `D (2^h - 1)(2^ell - 1) = 2^(h ell) - 1`;
  "`D_*` divides `P_L`" is `D ∣ P.coeff L`, and `P_L ≠ 0` is stated. "Joint
  height" is `jointHeight`, the largest absolute value of a coefficient
  of either entry, so "joint height greater than `T`" is `T < jointHeight`;
  `2^(h ell - h - ell)` is a real power with a natural exponent
  (`h ell >= h + ell`, so the truncated subtraction is exact).
* The period pair is `(perNum, perDen)` with joint content one, degrees
  at most `p` (`PeriodPair`), joint height exactly `2^h`, and relative
  escape `RelEscape M q (perDen)` for every `0 < q <= 1/4` (the
  denominator plays the role of `Q`).
* The scales are `scaleM n = ceil(16 * 2^n / (n + 6))` with `k = 2^n`,
  `d = n + 6` and `D = 3^d`; `affordCap c n M = D^(M/4) exp(c M)`
  with `M/4` the real quotient and `exp(O(M))` made explicit as
  `exp(c M)` for every real `c`. "At all sufficiently late scales" is
  `∃ n₀, ∀ n ≥ n₀`. The remark that the cost survives joint content,
  common monomial and common polynomial cancellation is carried by
  the primitivity and coprimality of `(P, Q)` inside `Good`.
-/
import Mathlib

namespace Collatz.L755

open Polynomial

/-- `L = floor(5M/8)`. -/
def winL (M : ℕ) : ℕ := 5 * M / 8

/-- `p = M - L`. -/
def winP (M : ℕ) : ℕ := M - winL M

/-- `h = (p-1)/2` for odd `p`, `p/2 - 1` for `p = 0 mod 4`, `p/2 - 2` for
`p = 2 mod 4`. -/
def winH (M : ℕ) : ℕ :=
  if winP M % 2 = 1 then (winP M - 1) / 2
  else if winP M % 4 = 0 then winP M / 2 - 1 else winP M / 2 - 2

/-- `ell = p - h`. -/
def winEll (M : ℕ) : ℕ := winP M - winH M

/-- `c_0 = 1`, `c_(i+1) = 2^(b_i) c_i`. -/
def cSeq (b : ℕ → ℕ) : ℕ → ℕ
  | 0 => 1
  | i + 1 => 2 ^ b i * cSeq b i

/-- `S_M = sum_(n=1)^(M-1) (2 c_(n-1) - c_n) z^n`. -/
noncomputable def sPoly (b : ℕ → ℕ) (M : ℕ) : ℤ[X] :=
  ∑ i ∈ Finset.Ico 1 M, C ((2 * cSeq b (i - 1) : ℤ) - cSeq b i) * X ^ i

/-- `H_M = sum_(i<M) c_i z^i`. -/
noncomputable def hPoly (b : ℕ → ℕ) (M : ℕ) : ℤ[X] :=
  ∑ i ∈ Finset.range M, C (cSeq b i : ℤ) * X ^ i

/-- The word `1^h 0^ell`, repeated forever and read from the cyclic phase
`s`; the period is `p = h + ell`. -/
def perWord (h ell s : ℕ) (i : ℕ) : ℕ := if (s + i) % (h + ell) < h then 1 else 0

/-- The period numerator `A_s = sum_(i<p) c_i z^i` of phase `s`. -/
noncomputable def perNum (h ell s : ℕ) : ℤ[X] := hPoly (perWord h ell s) (h + ell)

/-- The period denominator `1 - 2^h z^p`. -/
noncomputable def perDen (h ell : ℕ) : ℤ[X] := 1 - C (2 ^ h : ℤ) * X ^ (h + ell)

/-- `N(Q) = sum_j |Q_j| 2^(-j)`. -/
noncomputable def normHalf (Q : ℤ[X]) : ℝ :=
  ∑ i ∈ Finset.range (Q.natDegree + 1), |(Q.coeff i : ℝ)| * (1 / 2) ^ i

/-- Relative escape of the denominator `Q` at `q`, contact `M`:
`|Q(q)| > N(Q) (2q)^M / (1 - 2q)`. -/
noncomputable def RelEscape (M : ℕ) (q : ℝ) (Q : ℤ[X]) : Prop :=
  normHalf Q * ((2 * q) ^ M / (1 - 2 * q)) < |aeval q Q|

/-- The only integer dividing every coefficient of both `P` and `Q` is a
unit (joint content one). -/
def JointPrimitive (P Q : ℤ[X]) : Prop :=
  ∀ d : ℤ, (∀ i, d ∣ P.coeff i) → (∀ i, d ∣ Q.coeff i) → IsUnit d

/-- The joint height: the largest absolute value of a coefficient of `P` or
`Q`. -/
def jointHeight (P Q : ℤ[X]) : ℕ :=
  (P.support ∪ Q.support).sup fun i => max (P.coeff i).natAbs (Q.coeff i).natAbs

/-- The rational solution space `{(U, V) | deg U <= L, deg V < p,
z^M | V S - U}`. -/
def contactSpace (M L p : ℕ) (S : ℚ[X]) : Submodule ℚ (ℚ[X] × ℚ[X]) where
  carrier := {UV | UV.1.degree ≤ L ∧ UV.2.degree < p ∧ (X : ℚ[X]) ^ M ∣ UV.2 * S - UV.1}
  zero_mem' := by simp
  add_mem' := by
    rintro ⟨U, V⟩ ⟨U', V'⟩ ⟨h1, h2, h3⟩ ⟨h1', h2', h3'⟩
    refine ⟨degree_add_le_of_degree_le h1 h1',
      lt_of_le_of_lt (degree_add_le _ _) (max_lt h2 h2'), ?_⟩
    have := dvd_add h3 h3'
    convert this using 1
    simp only [Prod.fst_add, Prod.snd_add]
    ring
  smul_mem' := by
    rintro r ⟨U, V⟩ ⟨h1, h2, h3⟩
    refine ⟨(degree_smul_le r U).trans h1, (degree_smul_le r V).trans_lt h2, ?_⟩
    have := Dvd.dvd.mul_left h3 (C r)
    convert this using 1
    simp only [Prod.smul_fst, Prod.smul_snd, smul_eq_C_mul]
    ring

/-- One row of the rotated renewal family at scale `M` and phase `s`: the
primitive integer generator `(U, V)` of the one-dimensional solution space
with the associated pair `(P, Q)` and its cone and relative escape. -/
def IsRow (M s : ℕ) (U V P Q : ℤ[X]) : Prop :=
  Module.finrank ℚ (contactSpace M (winL M) (winP M)
      ((sPoly (perWord (winH M) (winEll M) s) M).map (Int.castRingHom ℚ))) = 1 ∧
  (U.map (Int.castRingHom ℚ), V.map (Int.castRingHom ℚ)) ∈
    contactSpace M (winL M) (winP M)
      ((sPoly (perWord (winH M) (winEll M) s) M).map (Int.castRingHom ℚ)) ∧
  JointPrimitive U V ∧ 0 < V.coeff 0 ∧ (∀ j, |V.coeff j| ≤ 2 ^ j * V.coeff 0) ∧
  P = V - U ∧ Q = (1 - 2 * X) * V ∧ JointPrimitive P Q ∧
  IsCoprime (P.map (Int.castRingHom ℚ)) (Q.map (Int.castRingHom ℚ)) ∧
  P.degree = winL M ∧ Q.degree ≤ winP M ∧
  X ^ M ∣ Q * hPoly (perWord (winH M) (winEll M) s) M - P ∧
  ∑ j ∈ Finset.Icc 1 Q.natDegree, |(Q.coeff j : ℝ)| / 7 ^ j < 4 / 5 * (Q.coeff 0 : ℝ) ∧
  ∀ q : ℝ, 0 < q → q ≤ 1 / 4 → RelEscape M q Q

/-- The primitive period pair `(A_s, 1 - 2^h z^p)` on the same word. -/
def PeriodPair (M s : ℕ) : Prop :=
  JointPrimitive (perNum (winH M) (winEll M) s) (perDen (winH M) (winEll M)) ∧
  (perNum (winH M) (winEll M) s).degree ≤ winP M ∧
  (perDen (winH M) (winEll M)).degree ≤ winP M ∧
  jointHeight (perNum (winH M) (winEll M) s) (perDen (winH M) (winEll M)) = 2 ^ winH M ∧
  ∀ q : ℝ, 0 < q → q ≤ 1 / 4 → RelEscape M q (perDen (winH M) (winEll M))

/-- The full package at scale `M`: a phase `s < p`, a row whose coefficient
`P_L` is nonzero and divisible by `D_*` with joint height above `T`, and the
cheap period pair. -/
def Good (M : ℕ) (T : ℝ) : Prop :=
  ∃ s < winP M, (∃ U V P Q : ℤ[X], IsRow M s U V P Q ∧
      (∃ D : ℤ, D * ((2 ^ winH M - 1) * (2 ^ winEll M - 1)) = 2 ^ (winH M * winEll M) - 1 ∧
        D ∣ P.coeff (winL M)) ∧
      P.coeff (winL M) ≠ 0 ∧ T < jointHeight P Q) ∧
    PeriodPair M s

/-- `d = n + 6` (at `k = 2^n`). -/
def scaleD (n : ℕ) : ℕ := n + 6

/-- `M = ceil(16k/d)` at `k = 2^n`. -/
noncomputable def scaleM (n : ℕ) : ℕ := ⌈(16 * 2 ^ n : ℝ) / scaleD n⌉₊

/-- The affordability cap `D^(M/4) exp(c M)`, `D = 3^d`. -/
noncomputable def affordCap (c : ℝ) (n M : ℕ) : ℝ :=
  ((3 : ℝ) ^ scaleD n) ^ ((M : ℝ) / 4) * Real.exp (c * M)

/-- Claim L755. -/
def statement : Prop :=
  (∀ M : ℕ, 64 ≤ M →
    (Nat.Coprime (winH M) (winEll M) ∧ 2 ≤ winH M ∧ 2 ≤ winEll M ∧
      winH M + winEll M = winP M) ∧
    Good M ((2 : ℝ) ^ (winH M * winEll M - winH M - winEll M))) ∧
  ∀ c : ℝ, ∃ n₀ : ℕ, ∀ n ≥ n₀, Good (scaleM n) (affordCap c n (scaleM n))

end Collatz.L755
