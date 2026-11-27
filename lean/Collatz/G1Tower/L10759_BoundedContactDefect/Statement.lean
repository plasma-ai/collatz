/-
Collatz/G1Tower/L10759_BoundedContactDefect/Statement.lean -- the statement
of claim L10759 (bounded contact defect).

Wiki claim: wiki/theory/g1_tower/L10759_bounded_contact_defect.
Statement field: Let G in Q[X] have degree less than T, n<T, and let j Q-linearly
independent pairs v_i=(Q_i,R_i) have grade max(deg Q_i,deg R_i+1)<=n
and Q_iG-R_i divisible by X^T. If their Q[X]-span has rank two and
gcd_(i<l)det(v_i,v_l)=X^T F up to a nonzero rational unit, then
deg F<=2n+1-T-j. For the one-flip family of L10758, taking
b=r+C+1, n=(T+1)/2+b<T and j=2b+2-C guarantees rank two and
deg F<=C for every nonnegative integer C. At a rational w=A/B with 0<A<B,
gcd(A,B)=1, at most ord_(BX-A)F exact root divisions produce a
specialized independent pair of integral contact pairs. If
W=(H V-J U)/(BX-A) with H,J integral, H(w)!=0 and the numerator
vanishing componentwise at w, then W is integral with unchanged
contact, grade at most n+max(deg H,deg J)-1, and coefficient norm
at most (norm(H)norm(V)+norm(J)norm(U))/(B-A). No uniform bound
on the required relation coefficients is asserted.

Rendering notes:

* A pair `v_i = (Q_i, R_i)` is `v i : Q[X] x Q[X]`; `grade` is
  `max (deg Q) (deg R + 1)` in `WithBot Nat`; "contact" is `Contact G T v`,
  `X^T ∣ Q G - R`; `det(u, v)` is `cross u v = Q_u R_v - Q_v R_u`.
  "`j` Q-linearly independent pairs" is `LinearIndependent Q v` for
  `v : Fin j -> Q[X] x Q[X]`.
* "Rank two" of the `Q[X]`-span is literally
  `Module.finrank Q[X] (Submodule.span Q[X] (Set.range v)) = 2`
  (`RankTwo`).
* "`gcd_(i<l) det(v_i, v_l) = X^T F` up to a nonzero rational unit" is
  `IsCrossGcd v (X^T * F)`: a polynomial divides `X^T * F` exactly when it
  divides every cross `det(v_i, v_l)`, `i < l`. Being a gcd is determined
  up to a unit of `Q[X]`, that is up to a nonzero rational, and `F` carries
  the unit; `deg F` is unchanged by it.
* `deg F <= 2n + 1 - T - j` is stated as `deg F + T + j <= 2n + 1` in
  `WithBot Nat`, which is the same inequality without truncated
  subtraction (and says `F = 0` when the right side is negative).
* The hypotheses `deg G < T` and `n < T` of the general bound are carried
  as hypotheses of `degreeBound`.
* The one-flip family is `Collatz.L10758.G r alpha` mapped to `Q[X]`
  with `T = Collatz.L10758.T r`, `r >= 4` and `alpha` generating
  `F_(2^r)^*` (every nonzero element is a natural power of `alpha`). Its
  contact pairs of grade `<= n` are the rational pairs `(Q, R)` with
  `deg Q <= n`, `deg R < n` and `X^T ∣ Q G - R`. `b`, `n`, `j` are
  `b = r + C + 1`, `n = (T + 1) / 2 + b` (natural division) and
  `j = 2 b + 2 - C` (natural subtraction, never truncating here), with
  `n < T` a hypothesis. The conclusion is `RankTwo v` and, for every `F`
  with `IsCrossGcd v (X^T * F)`, `deg F <= C`.
* An integral pair is `Z[X] x Z[X]`, `toQ` maps it to `Q[X] x Q[X]`; an
  integral contact pair is one whose `toQ` satisfies `Contact G T`.
  `rootPoly A B` is `B X - A`; the clock is `w = A / B` in `Q`, with
  `A B : Nat`, `0 < A < B`, `Nat.Coprime A B`.
* `ord_(BX-A) F` is `Polynomial.rootMultiplicity w F`.
* "Exact root divisions" are the steps of `DivStep`: dividing a
  component pair by `BX - A` when it specializes to zero (`DivStep.left`,
  `DivStep.right`: `U = (BX-A) U'`), or replacing `V` by
  `W = (H V - J U) / (BX - A)` for integral `H`, `J` with `H(w) != 0`
  and the division exact in `Z[X]` (`DivStep.comb`); `DivSteps k` is a
  chain of `k` of them. "At most `ord F` divisions produce a specialized
  independent pair of integral contact pairs" is: for the given data there
  are two of the integral rescalings (by nonzero rationals) of two of the
  `v_i` from which a chain of `k <= ord F` steps leads to integral
  contact pairs `U'`, `V'` whose specialization at `w` is independent
  (`specCross w U' V' != 0`, the cross of the values at `w`).
* The division formula is stated for integral contact pairs `U`, `V` of
  grade `<= n` and integral `H`, `J`, `H(w) != 0`, with the numerator
  vanishing at `w` in both components. "`W` is integral" is the existence
  of `W : Z[X] x Z[X]` with `H V - J U = (BX - A) W`; the conclusions about
  `W` are contact, `grade W + 1 <= n + max (deg H) (deg J)` (the grade
  `<= n + max - 1` without truncated subtraction) and the norm bound. The
  coefficient norm of a polynomial is its `l1` norm `l1 p = sum |p_i|` and
  of a pair the sum of the two (`pnorm`); the bound is over `Q`.
* The closing sentence ("No uniform bound on the required relation
  coefficients is asserted.") asserts nothing and has no formal content.
-/
import Mathlib
import Collatz.G1Tower.L10758_OneFlipContactBorder.Statement

namespace Collatz.L10759

open Polynomial

/-- The grade `max(deg Q, deg R + 1)` of a rational pair. -/
noncomputable def grade (v : ℚ[X] × ℚ[X]) : WithBot ℕ :=
  max v.1.degree (v.2.degree + 1)

/-- The cross `det(u, v) = Q_u R_v - Q_v R_u` of two pairs. -/
noncomputable def cross (u v : ℚ[X] × ℚ[X]) : ℚ[X] :=
  u.1 * v.2 - v.1 * u.2

/-- A contact pair: `X^T` divides `Q G - R`. -/
def Contact (G : ℚ[X]) (T : ℕ) (v : ℚ[X] × ℚ[X]) : Prop :=
  (X ^ T : ℚ[X]) ∣ v.1 * G - v.2

/-- The `Q[X]`-span of the pairs has rank two. -/
def RankTwo {j : ℕ} (v : Fin j → ℚ[X] × ℚ[X]) : Prop :=
  Module.finrank ℚ[X] (Submodule.span ℚ[X] (Set.range v)) = 2

/-- `D` is a gcd (up to a unit) of the crosses `det(v_i, v_l)`, `i < l`. -/
def IsCrossGcd {j : ℕ} (v : Fin j → ℚ[X] × ℚ[X]) (D : ℚ[X]) : Prop :=
  ∀ e : ℚ[X], e ∣ D ↔ ∀ i l : Fin j, i < l → e ∣ cross (v i) (v l)

/-- The degree bound `deg F <= 2n + 1 - T - j` for the common residual factor. -/
def degreeBound : Prop :=
  ∀ (G : ℚ[X]) (T n j : ℕ), G.degree < T → n < T →
    ∀ v : Fin j → ℚ[X] × ℚ[X], LinearIndependent ℚ v → (∀ i, grade (v i) ≤ n) →
      (∀ i, Contact G T (v i)) → RankTwo v →
        ∀ F : ℚ[X], IsCrossGcd v (X ^ T * F) →
          F.degree + (T : WithBot ℕ) + (j : WithBot ℕ) ≤ ((2 * n + 1 : ℕ) : WithBot ℕ)

/-- The one-flip family: rank two and `deg F <= C`. -/
def oneFlipBound : Prop :=
  ∀ r : ℕ, 4 ≤ r → ∀ α : GaloisField 2 r, (∀ x : GaloisField 2 r, x ≠ 0 → ∃ k : ℕ, α ^ k = x) →
    ∀ C b n j : ℕ, b = r + C + 1 → n = (Collatz.L10758.T r + 1) / 2 + b →
      n < Collatz.L10758.T r → j = 2 * b + 2 - C →
        ∀ v : Fin j → ℚ[X] × ℚ[X], LinearIndependent ℚ v → (∀ i, grade (v i) ≤ n) →
          (∀ i, Contact ((Collatz.L10758.G r α).map (Int.castRingHom ℚ))
            (Collatz.L10758.T r) (v i)) →
            RankTwo v ∧ ∀ F : ℚ[X], IsCrossGcd v (X ^ Collatz.L10758.T r * F) →
              F.degree ≤ (C : WithBot ℕ)

/-- The image of an integral pair in `Q[X] x Q[X]`. -/
noncomputable def toQ (u : ℤ[X] × ℤ[X]) : ℚ[X] × ℚ[X] :=
  (u.1.map (Int.castRingHom ℚ), u.2.map (Int.castRingHom ℚ))

/-- The grade `max(deg Q, deg R + 1)` of an integral pair. -/
noncomputable def igrade (u : ℤ[X] × ℤ[X]) : WithBot ℕ :=
  max u.1.degree (u.2.degree + 1)

/-- `B X - A`. -/
noncomputable def rootPoly (A B : ℕ) : ℤ[X] :=
  C (B : ℤ) * X - C (A : ℤ)

/-- The cross of the specializations at `w` of two integral pairs. -/
noncomputable def specCross (w : ℚ) (U V : ℤ[X] × ℤ[X]) : ℚ :=
  aeval w U.1 * aeval w V.2 - aeval w V.1 * aeval w U.2

/-- The `l1` norm of the coefficients of an integral polynomial. -/
noncomputable def l1 (p : ℤ[X]) : ℤ :=
  ∑ i ∈ p.support, |p.coeff i|

/-- The `l1` norm of an integral pair: the sum over both components. -/
noncomputable def pnorm (u : ℤ[X] × ℤ[X]) : ℤ :=
  l1 u.1 + l1 u.2

/-- One exact root division at `w = A / B`: divide a pair that specializes to
zero by `BX - A`, or replace `V` by `W = (H V - J U) / (BX - A)`. -/
inductive DivStep (A B : ℕ) : (ℤ[X] × ℤ[X]) × (ℤ[X] × ℤ[X]) →
    (ℤ[X] × ℤ[X]) × (ℤ[X] × ℤ[X]) → Prop
  | left (U U' V : ℤ[X] × ℤ[X]) : U = rootPoly A B • U' → DivStep A B (U, V) (U', V)
  | right (U V V' : ℤ[X] × ℤ[X]) : V = rootPoly A B • V' → DivStep A B (U, V) (U, V')
  | comb (U V W : ℤ[X] × ℤ[X]) (H J : ℤ[X]) :
      aeval ((A : ℚ) / B) H ≠ 0 → H • V - J • U = rootPoly A B • W →
        DivStep A B (U, V) (U, W)

/-- A chain of `k` exact root divisions. -/
inductive DivSteps (A B : ℕ) : ℕ → (ℤ[X] × ℤ[X]) × (ℤ[X] × ℤ[X]) →
    (ℤ[X] × ℤ[X]) × (ℤ[X] × ℤ[X]) → Prop
  | refl (s : (ℤ[X] × ℤ[X]) × (ℤ[X] × ℤ[X])) : DivSteps A B 0 s s
  | step (k : ℕ) (s s' s'' : (ℤ[X] × ℤ[X]) × (ℤ[X] × ℤ[X])) :
      DivStep A B s s' → DivSteps A B k s' s'' → DivSteps A B (k + 1) s s''

/-- At most `ord_(BX-A) F` exact root divisions give a specialized independent
pair of integral contact pairs. -/
def divisionCount : Prop :=
  ∀ (G : ℚ[X]) (T n j : ℕ), G.degree < T → n < T →
    ∀ v : Fin j → ℚ[X] × ℚ[X], LinearIndependent ℚ v → (∀ i, grade (v i) ≤ n) →
      (∀ i, Contact G T (v i)) → RankTwo v →
        ∀ F : ℚ[X], IsCrossGcd v (X ^ T * F) →
          ∀ A B : ℕ, 0 < A → A < B → Nat.Coprime A B →
            ∃ i l : Fin j, i < l ∧ ∃ U V : ℤ[X] × ℤ[X],
              (∃ c d : ℚ, c ≠ 0 ∧ d ≠ 0 ∧ toQ U = c • v i ∧ toQ V = d • v l) ∧
              ∃ k : ℕ, k ≤ F.rootMultiplicity ((A : ℚ) / B) ∧ ∃ U' V' : ℤ[X] × ℤ[X],
                DivSteps A B k (U, V) (U', V') ∧ Contact G T (toQ U') ∧ Contact G T (toQ V') ∧
                specCross ((A : ℚ) / B) U' V' ≠ 0

/-- The exact division formula: integrality, contact, grade and norm of
`W = (H V - J U) / (BX - A)`. -/
def divisionFormula : Prop :=
  ∀ (G : ℚ[X]) (T n A B : ℕ), 0 < A → A < B → Nat.Coprime A B →
    ∀ U V : ℤ[X] × ℤ[X], Contact G T (toQ U) → Contact G T (toQ V) →
      igrade U ≤ n → igrade V ≤ n →
        ∀ H J : ℤ[X], aeval ((A : ℚ) / B) H ≠ 0 →
          aeval ((A : ℚ) / B) (H * V.1 - J * U.1) = 0 →
          aeval ((A : ℚ) / B) (H * V.2 - J * U.2) = 0 →
            ∃ W : ℤ[X] × ℤ[X], H • V - J • U = rootPoly A B • W ∧
              Contact G T (toQ W) ∧
              igrade W + 1 ≤ ((n + max H.natDegree J.natDegree : ℕ) : WithBot ℕ) ∧
              (pnorm W : ℚ) ≤ ((l1 H * pnorm V + l1 J * pnorm U : ℤ) : ℚ) / ((B : ℚ) - A)

/-- The full claim of L10759. -/
def statement : Prop :=
  degreeBound ∧ oneFlipBound ∧ divisionCount ∧ divisionFormula

end Collatz.L10759
