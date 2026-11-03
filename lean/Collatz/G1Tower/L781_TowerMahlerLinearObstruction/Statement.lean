/-
Collatz/G1Tower/L781_TowerMahlerLinearObstruction/Statement.lean -- the
statement of claim L781 (the tower series satisfies no finite linear Mahler
relation).

Wiki claim: wiki/theory/g1_tower/L781_tower_mahler_linear_obstruction.
Statement field: Define the cascade tower runs as follows. For each i>=1 put
L_i=2^(i+4), kappa_i=25(i+1), u_0=3L_i; while u_(h-1)>kappa_i,
set D_h=floor((u_(h-1)-3)/5) and u_h=u_(h-1)-2D_h-2,
stopping at r_i. Concatenate (D_(r_i),...,D_1,L_i), in that order,
over i=1,2,..., to obtain d_0,d_1,... . Put S_-1=0,
S_j=sum_(h=0)^j d_h and H_*(x)=sum_(j>=0) 2^j x^(S_j).
For every pair of integers b>=2, m>=0 and P_0,...,P_m,Q in Q[x], the
formal identity sum_(a=0)^m P_a(x)H_*(x^(b^a))=Q(x) implies
P_0=...=P_m=Q=0. In particular the order-4, degree-64 dyadic box
contains no nonzero relation.

More generally, this implication holds for H(x)=sum_(j>=0)2^j x^(S_j)
whenever S_j are strictly increasing positive integers,
S_(j+1)-S_j tends to infinity, and there exist indices k_i tending
to infinity such that S_(k_i+R)/S_(k_i) tends to 1 for every fixed
integer R>=0.

Consequently there is no finite vector G of formal Laurent series
over Q, integer b>=2, rational-function matrix A and vector P,
rational-function row R and scalar r satisfying
G(x)=P(x)+A(x)G(x^b) and H_*(x)=r(x)+R(x)G(x).
This excludes every finite common-base affine exponent grammar,
preserving its signed coefficients and recovering the grouped total
rational-linearly, for q consecutive tower blocks, for every fixed
q>=1 and every residue-class start. The block telescope and the
meaning of this class are given in the Conventions paragraph.
This is a formal-series obstruction, not a statement that the
2-adic number H_*(2/3) or the tower seed is irrational or nonintegral.

Rendering notes:

* Series live in `LaurentSeries ℚ` (formal Laurent series over ℚ);
  polynomials and rational functions enter through the coercions `polyL`
  and `ratL`, and `x ↦ x^b` is the dilation ring homomorphism `dil b`
  (the identity at `b = 0`, a case the statement never uses).
* `H(x) = sum_j 2^j x^(S_j)` is `Hser S`, with the coefficient of `x^n`
  the finite sum `∑ᶠ j, if S j = n then 2 ^ j else 0`.
* The cascade tower is rendered by the recursion `headroom` for the
  `u_h` (frozen once `u_h <= kappa_i`, so the stopping index `numRuns`
  is the least `h` with `u_h <= kappa_i`), the run lengths `windowRun`,
  the block words `blockWord`, and their concatenation `towerRun`;
  `towerRun j` is `d_j`, `Spre j` is `S_(j-1)` and `Stower j` is `S_j`.
* The relation clause is `NoMahlerRelation`, over all `b >= 2` and all
  orders `m`; the order-4, degree-64 box is the second conjunct of
  `statement` (five coefficients `P_0, ..., P_4`, each of `natDegree`
  at most 64, base 2); the support-clustering generalization is the
  third conjunct, with `SupportHyp` stating the card's hypotheses on
  the exponents (the clustering indices `k_i` as a function `k`, the
  limit in `ℝ`).
* The affine-system exclusion is `AffineRepr`: a finite vector `G` of
  Laurent series, an integer base `b >= 2`, a rational-function matrix
  `A` and vector `P`, a row `R` and scalar `r`, with `G i = P i + sum_k
  A i k * G k (x^b)` and the target equal to `r + sum_i R i * G i`.
* The signed block polynomials are `blockPoly i` over the run indices
  `Ico (blockStart i) (blockStart (i + 1))`, the `q`-fold grouping with
  residue-class start `a` is `groupBlock q a m`, and its total
  `sum_(m>=0) B_m` is `groupedTotal q a`, whose coefficients are the
  finite sums `∑ᶠ m, (groupBlock q a m).coeff n`. The last conjunct
  quantifies `1 <= q`, `1 <= a <= q`.
-/
import Mathlib

open Filter Topology
open scoped RatFunc

namespace Collatz.L781

/-- `f(x) ↦ f(x^b)` on formal Laurent series (`b > 0`). -/
noncomputable def dil (b : ℕ) : LaurentSeries ℚ →+* LaurentSeries ℚ :=
  if hb : 0 < b then
    HahnSeries.embDomainRingHom (AddMonoidHom.mulLeft (b : ℤ))
      (fun x y h => by simpa [hb.ne'] using h)
      (fun x y => by simp [hb])
  else RingHom.id _

/-- A rational function as a formal Laurent series. -/
noncomputable def ratL (f : RatFunc ℚ) : LaurentSeries ℚ :=
  algebraMap (RatFunc ℚ) (LaurentSeries ℚ) f

/-- A polynomial as a formal Laurent series. -/
noncomputable def polyL (P : Polynomial ℚ) : LaurentSeries ℚ :=
  ratL (algebraMap (Polynomial ℚ) (RatFunc ℚ) P)

/-- `sum_j 2^j x^(S_j)` as a formal series. -/
noncomputable def Hser (S : ℕ → ℕ) : LaurentSeries ℚ :=
  HahnSeries.ofPowerSeries ℤ ℚ
    (PowerSeries.mk fun n => ∑ᶠ j : ℕ, if S j = n then (2 : ℚ) ^ j else 0)

/-- No nonzero polynomial relation `sum_a P_a(x) H(x^(b^a)) = Q(x)` at any base `b >= 2`. -/
def NoMahlerRelation (H : LaurentSeries ℚ) : Prop :=
  ∀ b : ℕ, 2 ≤ b → ∀ m : ℕ,
    ∀ (P : Fin (m + 1) → Polynomial ℚ) (Q : Polynomial ℚ),
    ∑ a : Fin (m + 1), polyL (P a) * dil (b ^ (a : ℕ)) H = polyL Q →
      (∀ a, P a = 0) ∧ Q = 0

/-- Support-clustering hypotheses on the exponents `S_j`. -/
def SupportHyp (S : ℕ → ℕ) : Prop :=
  StrictMono S ∧ (∀ j, 0 < S j) ∧
    Tendsto (fun j => S (j + 1) - S j) atTop atTop ∧
    ∃ k : ℕ → ℕ, Tendsto k atTop atTop ∧
      ∀ R : ℕ, Tendsto (fun i => (S (k i + R) : ℝ) / (S (k i) : ℝ)) atTop (𝓝 1)

/-! ### The cascade tower -/

/-- `kappa_i = 25 (i+1)`. -/
def kap (i : ℕ) : ℕ := 25 * (i + 1)

/-- `L_i = 2^(i+4)`. -/
def anchor (i : ℕ) : ℕ := 2 ^ (i + 4)

/-- The headrooms `u_h` of block `i` (frozen once they are `<= kappa_i`). -/
def headroom (i : ℕ) : ℕ → ℕ
  | 0 => 3 * anchor i
  | h + 1 =>
    if kap i < headroom i h then headroom i h - 2 * ((headroom i h - 3) / 5) - 2 else headroom i h

/-- The stopping index `r_i`: first `h` with `u_h <= kappa_i`. -/
noncomputable def numRuns (i : ℕ) : ℕ := sInf {h | headroom i h ≤ kap i}

/-- `D_h = floor((u_(h-1) - 3) / 5)` for block `i`. -/
def windowRun (i h : ℕ) : ℕ := (headroom i (h - 1) - 3) / 5

/-- The word `(D_(r_i), ..., D_1, L_i)` of block `i`. -/
noncomputable def blockWord (i : ℕ) : List ℕ :=
  (List.range (numRuns i)).map (fun s => windowRun i (numRuns i - s)) ++ [anchor i]

/-- The concatenated word `d_0, d_1, ...` over blocks `i = 1, 2, ...`. -/
noncomputable def towerRun (j : ℕ) : ℕ :=
  ((List.range (j + 1)).flatMap (fun i => blockWord (i + 1))).getD j 0

/-- `S_(j-1) = d_0 + ... + d_(j-1)`, with `S_(-1) = 0`. -/
noncomputable def Spre (j : ℕ) : ℕ := ∑ h ∈ Finset.range j, towerRun h

/-- `S_j = d_0 + ... + d_j`. -/
noncomputable def Stower (j : ℕ) : ℕ := Spre (j + 1)

/-- `H_*(x) = sum_j 2^j x^(S_j)`. -/
noncomputable def Hstar : LaurentSeries ℚ := Hser Stower

/-- `a_i`, the first run index of block `i`. -/
noncomputable def blockStart (i : ℕ) : ℕ := ∑ l ∈ Finset.Ico 1 i, (numRuns l + 1)

/-- The signed block polynomial `F_i = sum_(j=a_i)^(b_i) 2^j (x^(S_(j-1)) - x^(S_j))`. -/
noncomputable def blockPoly (i : ℕ) : Polynomial ℚ :=
  ∑ j ∈ Finset.Ico (blockStart i) (blockStart (i + 1)),
    (Polynomial.C ((2 : ℚ) ^ j) *
      ((Polynomial.X : Polynomial ℚ) ^ Spre j - (Polynomial.X : Polynomial ℚ) ^ Stower j))

/-- `B_m = sum_(i=a+mq)^(a+(m+1)q-1) F_i`. -/
noncomputable def groupBlock (q a m : ℕ) : Polynomial ℚ :=
  ∑ i ∈ Finset.Ico (a + m * q) (a + (m + 1) * q), blockPoly i

/-- The total `sum_(m>=0) B_m` of the `q`-fold grouping starting at block `a`. -/
noncomputable def groupedTotal (q a : ℕ) : LaurentSeries ℚ :=
  HahnSeries.ofPowerSeries ℤ ℚ
    (PowerSeries.mk fun n => ∑ᶠ m : ℕ, (groupBlock q a m).coeff n)

/-- `target` is recovered rational-linearly from a finite common-base affine system
`G(x) = P(x) + A(x) G(x^b)` over formal Laurent series. -/
def AffineRepr (target : LaurentSeries ℚ) : Prop :=
  ∃ (d : ℕ) (G : Fin d → LaurentSeries ℚ) (b : ℕ) (_ : 2 ≤ b)
    (A : Matrix (Fin d) (Fin d) (RatFunc ℚ)) (P : Fin d → RatFunc ℚ)
    (R : Fin d → RatFunc ℚ) (r : RatFunc ℚ),
    (∀ i, G i = ratL (P i) + ∑ k, ratL (A i k) * dil b (G k)) ∧
      target = ratL r + ∑ i, ratL (R i) * G i

/-- The full claim: the no-relation conclusion for the cascade tower series, its order-4,
degree-64 dyadic box, the support-clustering generalization, and the exclusion of finite
common-base affine systems for the tower and for every grouped total. -/
def statement : Prop :=
  NoMahlerRelation Hstar ∧
  (∀ (P : Fin 5 → Polynomial ℚ) (Q : Polynomial ℚ), (∀ a, (P a).natDegree ≤ 64) →
    ∑ a : Fin 5, polyL (P a) * dil (2 ^ (a : ℕ)) Hstar = polyL Q →
      (∀ a, P a = 0) ∧ Q = 0) ∧
  (∀ S : ℕ → ℕ, SupportHyp S → NoMahlerRelation (Hser S)) ∧
  ¬ AffineRepr Hstar ∧
  (∀ q a : ℕ, 1 ≤ q → 1 ≤ a → a ≤ q → ¬ AffineRepr (groupedTotal q a))

end Collatz.L781
