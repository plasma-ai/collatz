/-
Collatz/G2Divergence/L4314_BalancedSplitImage/Statement.lean -- the
statement of claim L4314 (exact evaluation ideal and content of a
balanced branch split).

Wiki claim: wiki/theory/g2_divergence/L4314_balanced_split_image.
Statement field: Let distinct integers w_i include at least two even and two odd
values, T(w)=3w/2 for even w and (w+1)/2 for odd w, and
K={c in Z^n: sum c_i=sum c_i w_i=0}. Set S(c)=sum c_i T(w_i),
g=gcd_i(w_i-w_0), and let Delta be the gcd of the three-row minors
of columns (1,w_i,T(w_i)). If h is the minimum within-parity
contact valuation, then S(K)=(Delta/g)Z and v2(Delta/g)=h-1.
Moreover 2^h divides Y_E=sum_(w_i even)c_i; if Y_E!=0 then
||c||_1>=2^(h+1). For four values e_1,e_2,o_1,o_2, put
delta_E=e_1-e_2, delta_O=o_1-o_2, g_*=gcd(delta_E,delta_O).
The primitive vector (delta_O,-delta_O,-delta_E,delta_E)/g_*
has zero mass on each branch, S=delta_E delta_O/g_*!=0 and
v2(S)=max(v2(delta_E),v2(delta_O)). For actual same-source
prefixes aligned at scale 2^M, let U,V be the two original
difference pairs. The complete first-failure pair is
F=3(delta_O/g_*)U-(delta_E/g_*)V. Write U=g_U u,V=g_V v
with u,v primitive, alpha=3(delta_O/g_*)g_U,
beta=-(delta_E/g_*)g_V, D=det(u,v), and choose l,m with
l*u_A+m*u_B=1. Its full coefficient content is
gcd(alpha+beta*(l*v_A+m*v_B), beta*D).

Rendering notes:

* The values `w_i` are `w : Fin n → ℤ`, injective, with `NeZero n` so
  that `w 0` exists; "at least two even and two odd" is a lower bound
  on the cardinalities of the two parity classes. `T` is `shortcut`
  (integer division is exact on the branch it is used on).
* `K` is `kernelSet w`, `S(c)` is `splitValue w c`. `g` is `diffGcd w`,
  the `Finset.gcd` over `i` of `w i - w 0` (normalized, so `g ≥ 0`).
  `Delta` is `minorGcd w`, the `Finset.gcd` of the determinants of the
  3 x 3 matrices with columns `(1, w_i, T(w_i))`, over all ordered
  triples `(i, j, k)` (repeated or permuted triples give 0 or a sign
  and do not change the gcd).
* "The minimum within-parity contact valuation" is `contactVal w`: the
  least `v2(w_i - w_j)` over pairs `i ≠ j` of one parity (the contact
  valuation of two values is the 2-adic valuation of their difference).
  `v2` is `padicValInt 2`. `v2(Delta/g) = h - 1` is read in ℤ and
  `S(K) = (Delta/g)Z` is `splitValue w '' kernelSet w =
  zmultiples (Delta/g)`; the clause `g ∣ Delta` records that `Delta/g`
  is an integer.
* `Y_E` is `evenMass w c`; `||c||_1` is `∑ |c i|`.
* The four values `e_1, e_2, o_1, o_2` are integers of the stated
  parities with `e_1 ≠ e_2` and `o_1 ≠ o_2` (so `g_*` is nonzero);
  "primitive" is `Finset.gcd` of the entries `= 1`; "zero mass on each
  branch" is that the two even entries sum to 0 and the two odd entries
  sum to 0; the total value `∑ κ_i w_i = 0` (in the proof) is also
  stated. `g_*` is `Int.gcd` cast to ℤ.
* "Actual same-source prefixes": the integer `z_0` has the shifted
  shortcut orbit `orbit z₀ t` and its prefix forms `H_t = (P_t, R_t)`
  with `z_t = P_t z_0 + R_t` are `prefixForm z₀ t` (`H_0 = (1,0)`, an
  even step multiplies by `3/2`, an odd step is `(P/2, (R+1)/2)`). Any
  `z₀ : ℤ` is allowed. The four prefixes are at four times `t i`
  (`i = 0, 1` even value, `i = 2, 3` odd value) with values
  `e_1 e_2 o_1 o_2 = orbit z₀ (t i)`.
* "Aligned at scale 2^M": `U, V : ℤ × ℤ` are the integer pairs
  `2^M (H_(t 0) - H_(t 1))` and `2^M (H_(t 2) - H_(t 3))` (the
  hypothesis that these rational pairs are integral). "The complete
  first-failure pair" is the actual next full pair
  `firstFailure`, the aligned combination
  `2^(M+1) ∑ κ_i H_(t_i + 1)`; the statement asserts it equals the
  integer pair `3(delta_O/g_*)U - (delta_E/g_*)V`, and that its value
  at `z_0` is `2^(M+1) delta_E delta_O/g_*`.
* `U = g_U u`, `V = g_V v` with `u, v` primitive (`Int.gcd` of the two
  coordinates is 1); `g_U, g_V` are arbitrary integers (nothing
  restricts their sign, which only strengthens the claim). The pair
  coordinates are `(A, B) = (.1, .2)`; `D = det(u, v) = u_A v_B - u_B
  v_A`. "Full coefficient content" is `Int.gcd` of the two coordinates
  of `F`.
-/
import Mathlib

namespace Collatz.L4314

/-- The shifted shortcut `T(w) = 3w/2` for even `w`, `(w+1)/2` for odd
`w`. -/
def shortcut (w : ℤ) : ℤ :=
  if Even w then 3 * w / 2 else (w + 1) / 2

/-- The shifted shortcut orbit of `z₀`. -/
def orbit (z₀ : ℤ) : ℕ → ℤ
  | 0 => z₀
  | t + 1 => shortcut (orbit z₀ t)

/-- The prefix form `H_t = (P_t, R_t)` of the orbit, with
`z_t = P_t z_0 + R_t`. -/
def prefixForm (z₀ : ℤ) : ℕ → ℚ × ℚ
  | 0 => (1, 0)
  | t + 1 =>
    if Even (orbit z₀ t) then
      (3 / 2 * (prefixForm z₀ t).1, 3 / 2 * (prefixForm z₀ t).2)
    else
      ((prefixForm z₀ t).1 / 2, ((prefixForm z₀ t).2 + 1) / 2)

/-- The value `P z₀ + R` of a form `(P, R)` at `z₀`. -/
def formValue (z₀ : ℤ) (H : ℚ × ℚ) : ℚ :=
  H.1 * z₀ + H.2

/-- `K = {c in Z^n : sum c_i = sum c_i w_i = 0}`. -/
def kernelSet {n : ℕ} (w : Fin n → ℤ) : Set (Fin n → ℤ) :=
  {c | ∑ i, c i = 0 ∧ ∑ i, c i * w i = 0}

/-- `S(c) = sum c_i T(w_i)`. -/
def splitValue {n : ℕ} (w : Fin n → ℤ) (c : Fin n → ℤ) : ℤ :=
  ∑ i, c i * shortcut (w i)

/-- `g = gcd_i (w_i - w_0)`. -/
def diffGcd {n : ℕ} [NeZero n] (w : Fin n → ℤ) : ℤ :=
  Finset.univ.gcd fun i => w i - w 0

/-- The three-row minor of the columns `(1, w_i, T(w_i))`, `(1, w_j,
T(w_j))`, `(1, w_k, T(w_k))`. -/
def minor3 {n : ℕ} (w : Fin n → ℤ) (i j k : Fin n) : ℤ :=
  Matrix.det !![1, w i, shortcut (w i); 1, w j, shortcut (w j);
    1, w k, shortcut (w k)]

/-- `Delta`, the gcd of the three-row minors. -/
def minorGcd {n : ℕ} (w : Fin n → ℤ) : ℤ :=
  Finset.univ.gcd fun t : Fin n × Fin n × Fin n => minor3 w t.1 t.2.1 t.2.2

/-- `h`, the minimum within-parity contact valuation `v2(w_i - w_j)`. -/
noncomputable def contactVal {n : ℕ} (w : Fin n → ℤ) : ℕ :=
  sInf {k | ∃ i j, i ≠ j ∧ (Even (w i) ↔ Even (w j)) ∧
    padicValInt 2 (w i - w j) = k}

/-- `Y_E = sum_(w_i even) c_i`. -/
def evenMass {n : ℕ} (w : Fin n → ℤ) (c : Fin n → ℤ) : ℤ :=
  ∑ i, if Even (w i) then c i else 0

/-- The canonical vector `(delta_O, -delta_O, -delta_E, delta_E) / g_*`
on the four values `e_1, e_2, o_1, o_2`. -/
def splitVector (e₁ e₂ o₁ o₂ : ℤ) : Fin 4 → ℤ :=
  let g : ℤ := Int.gcd (e₁ - e₂) (o₁ - o₂)
  ![(o₁ - o₂) / g, -((o₁ - o₂) / g), -((e₁ - e₂) / g), (e₁ - e₂) / g]

/-- The actual first-failure pair: the aligned combination
`2^(M+1) sum kappa_i H_(t_i + 1)` of the next prefix forms. -/
def firstFailure (z₀ : ℤ) (M : ℕ) (t : Fin 4 → ℕ) (κ : Fin 4 → ℤ) : ℚ × ℚ :=
  ∑ i, ((2 : ℚ) ^ (M + 1) * κ i) • prefixForm z₀ (t i + 1)

/-- The evaluation ideal and the parity-mass bounds for distinct
values with two even and two odd. -/
def evaluationIdeal : Prop :=
  ∀ (n : ℕ) [NeZero n] (w : Fin n → ℤ), Function.Injective w →
    2 ≤ (Finset.univ.filter fun i => Even (w i)).card →
    2 ≤ (Finset.univ.filter fun i => Odd (w i)).card →
    (splitValue w '' kernelSet w =
        (AddSubgroup.zmultiples (minorGcd w / diffGcd w) : Set ℤ) ∧
      diffGcd w ∣ minorGcd w ∧
      (padicValInt 2 (minorGcd w / diffGcd w) : ℤ) = (contactVal w : ℤ) - 1) ∧
    ∀ c ∈ kernelSet w,
      (2 : ℤ) ^ contactVal w ∣ evenMass w c ∧
      (evenMass w c ≠ 0 → (2 : ℤ) ^ (contactVal w + 1) ≤ ∑ i, |c i|)

/-- The four-value balanced form: primitive, zero mass on each branch,
`S = delta_E delta_O / g_*` nonzero with the stated valuation. -/
def fourValueForm : Prop :=
  ∀ e₁ e₂ o₁ o₂ : ℤ, Even e₁ → Even e₂ → Odd o₁ → Odd o₂ → e₁ ≠ e₂ → o₁ ≠ o₂ →
    (Finset.univ.gcd (splitVector e₁ e₂ o₁ o₂) = 1 ∧
      splitVector e₁ e₂ o₁ o₂ 0 + splitVector e₁ e₂ o₁ o₂ 1 = 0 ∧
      splitVector e₁ e₂ o₁ o₂ 2 + splitVector e₁ e₂ o₁ o₂ 3 = 0 ∧
      ∑ i, splitVector e₁ e₂ o₁ o₂ i * ![e₁, e₂, o₁, o₂] i = 0) ∧
    splitValue ![e₁, e₂, o₁, o₂] (splitVector e₁ e₂ o₁ o₂) =
        (e₁ - e₂) * (o₁ - o₂) / (Int.gcd (e₁ - e₂) (o₁ - o₂) : ℤ) ∧
    (e₁ - e₂) * (o₁ - o₂) / (Int.gcd (e₁ - e₂) (o₁ - o₂) : ℤ) ≠ 0 ∧
    padicValInt 2 ((e₁ - e₂) * (o₁ - o₂) / (Int.gcd (e₁ - e₂) (o₁ - o₂) : ℤ)) =
      max (padicValInt 2 (e₁ - e₂)) (padicValInt 2 (o₁ - o₂))

/-- The complete first-failure pair of actual same-source prefixes and
its full coefficient content. -/
def firstFailureContent : Prop :=
  ∀ (z₀ : ℤ) (M : ℕ) (t : Fin 4 → ℕ),
    Even (orbit z₀ (t 0)) → Even (orbit z₀ (t 1)) →
    Odd (orbit z₀ (t 2)) → Odd (orbit z₀ (t 3)) →
    orbit z₀ (t 0) ≠ orbit z₀ (t 1) → orbit z₀ (t 2) ≠ orbit z₀ (t 3) →
    ∀ U V : ℤ × ℤ,
      ((U.1 : ℚ) = 2 ^ M * ((prefixForm z₀ (t 0)).1 - (prefixForm z₀ (t 1)).1) ∧
        (U.2 : ℚ) = 2 ^ M * ((prefixForm z₀ (t 0)).2 - (prefixForm z₀ (t 1)).2)) →
      ((V.1 : ℚ) = 2 ^ M * ((prefixForm z₀ (t 2)).1 - (prefixForm z₀ (t 3)).1) ∧
        (V.2 : ℚ) = 2 ^ M * ((prefixForm z₀ (t 2)).2 - (prefixForm z₀ (t 3)).2)) →
      let δE : ℤ := orbit z₀ (t 0) - orbit z₀ (t 1)
      let δO : ℤ := orbit z₀ (t 2) - orbit z₀ (t 3)
      let g : ℤ := Int.gcd δE δO
      let F : ℤ × ℤ :=
        (3 * (δO / g) * U.1 - (δE / g) * V.1, 3 * (δO / g) * U.2 - (δE / g) * V.2)
      (firstFailure z₀ M t
          (splitVector (orbit z₀ (t 0)) (orbit z₀ (t 1)) (orbit z₀ (t 2))
            (orbit z₀ (t 3))) = ((F.1 : ℚ), (F.2 : ℚ)) ∧
        formValue z₀ (firstFailure z₀ M t
          (splitVector (orbit z₀ (t 0)) (orbit z₀ (t 1)) (orbit z₀ (t 2))
            (orbit z₀ (t 3)))) = ((2 ^ (M + 1) * (δE * δO / g) : ℤ) : ℚ)) ∧
      ∀ (gU gV : ℤ) (u v : ℤ × ℤ), Int.gcd u.1 u.2 = 1 → Int.gcd v.1 v.2 = 1 →
        U = (gU * u.1, gU * u.2) → V = (gV * v.1, gV * v.2) →
        ∀ l m : ℤ, l * u.1 + m * u.2 = 1 →
          Int.gcd F.1 F.2 =
            Int.gcd (3 * (δO / g) * gU + (-((δE / g) * gV)) * (l * v.1 + m * v.2))
              ((-((δE / g) * gV)) * (u.1 * v.2 - u.2 * v.1))

/-- The full claim: the evaluation ideal and parity-mass bounds, the
four-value balanced form, and the complete first-failure pair with its
coefficient content. -/
def statement : Prop :=
  evaluationIdeal ∧ fourValueForm ∧ firstFailureContent

end Collatz.L4314
