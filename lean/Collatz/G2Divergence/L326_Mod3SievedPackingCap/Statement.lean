/-
Collatz/G2Divergence/L326_Mod3SievedPackingCap/Statement.lean -- the
statement of claim L326 (the mod-3 sieved packing cap).

Wiki claim: wiki/theory/g2_divergence/div/L326_mod3_sieved_packing_cap.
Statement field: Let (x_j) be the odd points of a positive T-orbit
(T(x) = (3x+1)/2 for odd x, x/2 for even x; odd points in Syracuse
form as in L325) with pairwise distinct values (e.g. any divergent
orbit), and P_k = prod_{j<k} (1 + 1/(3 x_j)). GLOBAL CAP: for every
k >= 1, P_k <= (10/9) e^{1/3} (3k-2)^{1/9} < (1552/1000)(3k-2)^{1/9},
i.e. ln P_k <= ln(10/9) + 1/3 + (1/9) ln(3k-2). WINDOW FORM (>= 41): a
window of O odd points, pairwise distinct, all >= 41, at most one
divisible by 3, has dividend
Q_w <= (136/135) e^{1/120} ((3O+37)/40)^{1/9}. COROLLARIES:
(i) on divergent orbits y_p <= x_0 (10/9) e^{1/3} (3p-2)^{1/9}
= O(p^{1/9}); (ii) sum_{j<p} 1/x_j <= (18/5) ln P_p <
1581/1000 + (2/5) ln(3p-2) -- the reciprocal-sum banking rate is
<= (2/5) ln; (iii) for p >= 2, max_{j<p} x_j >= 3p-5, and at that
argmax time R_j = x_j/y_j >=
(3p-5) / (x_0 (10/9) e^{1/3} (3p-2)^{1/9}) -- corridor exponent
8/9 (display: > 1.7 p^{8/9}/x_0 for large p); (iv) NINTH-POWER
PEAK LAW (window form): a window with all odd values >= 41, at
most one divisible by 3, and dividend >= r has peak
M >= 40 (135/136)^9 e^{-3/40} r^9 - 5 >= (347/10) r^9 - 5; the
minimal peak reaching dividend 2 under the sieve is exactly 18775
(vs 2571 unsieved); (v) DOUBLING PRICE: at least O* = 6247
distinct odd values >= 41 (at most one divisible by 3) are needed
for a window dividend >= 2 -- the exact minimum of the sieved
extremal packing (6676 if the window holds no 3-multiple) --
vs the unsieved >= 41 packing price 1266 (a 4.93x lift); and
SEPARATELY, 1266 pairwise-distinct odd values >= 41 with at most
one divisible by 3 reach dividend at most 1687/1000 < 2, so the
unsieved packing price is unreachable by actual orbit windows.
All displayed constants are certified by exact integer power
comparisons (e-bracket = partial factorial sum to 12 + tail;
e^{1/3} < 1396/1000; e^{3/40} < 1078/1000). [map: T; odd points
in Syracuse form; the >= 41 window scope of (iv), (v) and the
final cap is load-bearing -- small-odd packings double far
cheaper]

Rendering notes:

* The odd points of the orbit of `n` are `oddPointNat n j` (L325),
  and `P_k`, `y_p`, `R_j` are L325's `divcloseP`, `divcloseY`,
  `divcloseR`. "Pairwise distinct values" is `Function.Injective
  (oddPointNat n)`; "divergent" is `TOrbitDiverges n`.
* The window statements (the window form, (iv), (v)) are stated for an
  arbitrary finite set `S` of odd naturals -- the values of a window,
  pairwise distinct by being a set -- which contains every orbit
  window. The dividend `Q_w` is `dividend S`; the window hypotheses
  are `Sieved41` (odd, all >= 41, at most one multiple of 3),
  `Unsieved41` (odd, all >= 41) and `NoThree41` (odd, all >= 41, no
  multiple of 3); the peak `M` is `IsPeak S M`.
* The displayed constants are `partConstants`: the e-bracket
  `e < 2232105163/821145600`, `e^{1/3} < 1396/1000` and
  `e^{3/40} < 1078/1000`.
-/
import Collatz.G2Divergence.L325_DivcloseEquivalencePackage.Content

namespace Collatz.L326

open scoped BigOperators

/-- The dividend `Q_w = prod (1 + 1/(3x))` of a window with value set `S`. -/
noncomputable def dividend (S : Finset ℕ) : ℝ :=
  ∏ x ∈ S, (1 + 1 / (3 * (x : ℝ)))

/-- A sieved `>= 41` window: odd values all `>= 41`, at most one divisible
by `3`. -/
def Sieved41 (S : Finset ℕ) : Prop :=
  (∀ x ∈ S, Odd x ∧ 41 ≤ x) ∧ (S.filter (fun x => 3 ∣ x)).card ≤ 1

/-- An unsieved `>= 41` window: odd values all `>= 41`. -/
def Unsieved41 (S : Finset ℕ) : Prop :=
  ∀ x ∈ S, Odd x ∧ 41 ≤ x

/-- A `>= 41` window holding no multiple of `3`. -/
def NoThree41 (S : Finset ℕ) : Prop :=
  ∀ x ∈ S, Odd x ∧ 41 ≤ x ∧ ¬ 3 ∣ x

/-- `M` is the peak (maximum value) of the window `S`. -/
def IsPeak (S : Finset ℕ) (M : ℕ) : Prop :=
  M ∈ S ∧ ∀ x ∈ S, x ≤ M

/-- The displayed exact constants. -/
def partConstants : Prop :=
  Real.exp 1 < 2232105163 / 821145600 ∧
    Real.exp (1 / 3) < 1396 / 1000 ∧
    Real.exp (3 / 40) < 1078 / 1000

/-- The global cap, in product and logarithmic form. -/
def partGlobalCap : Prop :=
  ∀ n : ℕ, 1 ≤ n → Function.Injective (oddPointNat n) →
    ∀ k : ℕ, 1 ≤ k →
      divcloseP n k ≤
          10 / 9 * Real.exp (1 / 3) * (3 * (k : ℝ) - 2) ^ (1 / 9 : ℝ) ∧
        10 / 9 * Real.exp (1 / 3) * (3 * (k : ℝ) - 2) ^ (1 / 9 : ℝ) <
          1552 / 1000 * (3 * (k : ℝ) - 2) ^ (1 / 9 : ℝ) ∧
        Real.log (divcloseP n k) ≤
          Real.log (10 / 9) + 1 / 3 + 1 / 9 * Real.log (3 * (k : ℝ) - 2)

/-- The window form. -/
def partWindow : Prop :=
  ∀ S : Finset ℕ, Sieved41 S →
    dividend S ≤
      136 / 135 * Real.exp (1 / 120) *
        ((3 * (S.card : ℝ) + 37) / 40) ^ (1 / 9 : ℝ)

/-- Corollary (i): renormalized growth `y_p = O(p^{1/9})` on divergent
orbits. -/
def partI : Prop :=
  ∀ n : ℕ, 1 ≤ n → TOrbitDiverges n →
    (∀ p : ℕ, 1 ≤ p →
      divcloseY n p ≤
        oddPointValue n 0 *
          (10 / 9 * Real.exp (1 / 3) * (3 * (p : ℝ) - 2) ^ (1 / 9 : ℝ))) ∧
    ∃ C : ℝ, ∀ p : ℕ, 1 ≤ p → divcloseY n p ≤ C * (p : ℝ) ^ (1 / 9 : ℝ)

/-- Corollary (ii): the reciprocal-sum banking rate. -/
def partII : Prop :=
  ∀ n : ℕ, 1 ≤ n → Function.Injective (oddPointNat n) →
    ∀ p : ℕ, 1 ≤ p →
      (∑ j ∈ Finset.range p, (oddPointValue n j)⁻¹) ≤
          18 / 5 * Real.log (divcloseP n p) ∧
        18 / 5 * Real.log (divcloseP n p) <
          1581 / 1000 + 2 / 5 * Real.log (3 * (p : ℝ) - 2)

/-- Corollary (iii): corridor exponent `8/9`. -/
def partIII : Prop :=
  ∃ P₀ : ℕ, ∀ n : ℕ, 1 ≤ n → Function.Injective (oddPointNat n) →
    ∀ p : ℕ, 2 ≤ p →
      ∃ j : ℕ, j < p ∧
        (∀ i : ℕ, i < p → oddPointNat n i ≤ oddPointNat n j) ∧
        3 * (p : ℝ) - 5 ≤ oddPointValue n j ∧
        (3 * (p : ℝ) - 5) /
            (oddPointValue n 0 *
              (10 / 9 * Real.exp (1 / 3) * (3 * (p : ℝ) - 2) ^ (1 / 9 : ℝ))) ≤
          divcloseR n j ∧
        (P₀ ≤ p →
          17 / 10 * (p : ℝ) ^ (8 / 9 : ℝ) / oddPointValue n 0 <
            divcloseR n j)

/-- Corollary (iv): the ninth-power peak law and the exact minimal peaks. -/
def partIV : Prop :=
  (∀ S : Finset ℕ, Sieved41 S → ∀ r : ℝ, 0 < r → r ≤ dividend S →
    ∀ M : ℕ, IsPeak S M →
      40 * (135 / 136) ^ 9 * Real.exp (-3 / 40) * r ^ 9 - 5 ≤ (M : ℝ) ∧
        347 / 10 * r ^ 9 - 5 ≤ (M : ℝ)) ∧
    ((∀ S : Finset ℕ, Sieved41 S → 2 ≤ dividend S →
        ∀ M : ℕ, IsPeak S M → 18775 ≤ M) ∧
      ∃ S : Finset ℕ, Sieved41 S ∧ 2 ≤ dividend S ∧ IsPeak S 18775) ∧
    ((∀ S : Finset ℕ, Unsieved41 S → 2 ≤ dividend S →
        ∀ M : ℕ, IsPeak S M → 2571 ≤ M) ∧
      ∃ S : Finset ℕ, Unsieved41 S ∧ 2 ≤ dividend S ∧ IsPeak S 2571)

/-- Corollary (v): the doubling prices and the orbit-realizability cap. -/
def partV : Prop :=
  ((∀ S : Finset ℕ, Sieved41 S → 2 ≤ dividend S → 6247 ≤ S.card) ∧
      ∃ S : Finset ℕ, Sieved41 S ∧ 2 ≤ dividend S ∧ S.card = 6247) ∧
    ((∀ S : Finset ℕ, NoThree41 S → 2 ≤ dividend S → 6676 ≤ S.card) ∧
      ∃ S : Finset ℕ, NoThree41 S ∧ 2 ≤ dividend S ∧ S.card = 6676) ∧
    ((∀ S : Finset ℕ, Unsieved41 S → 2 ≤ dividend S → 1266 ≤ S.card) ∧
      ∃ S : Finset ℕ, Unsieved41 S ∧ 2 ≤ dividend S ∧ S.card = 1266) ∧
    (493 / 100 : ℝ) < 6247 / 1266 ∧
    ∀ S : Finset ℕ, Sieved41 S → S.card = 1266 →
      dividend S ≤ 1687 / 1000 ∧ (1687 / 1000 : ℝ) < 2

/-- **L326 (the mod-3 sieved packing cap).** -/
def statement : Prop :=
  partConstants ∧ partGlobalCap ∧ partWindow ∧ partI ∧ partII ∧ partIII ∧
    partIV ∧ partV

end Collatz.L326
