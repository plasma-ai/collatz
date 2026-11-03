/-
Collatz/G1Tower/L944_UnboundedBinaryDenominatorCoefficients/Statement.lean -- the
statement of claim L944 (uniform coefficient envelopes fail on complete
binary contact lines).

Wiki claim: wiki/theory/g1_tower/L944_unbounded_binary_denominator_coefficients.
Statement field: Put k=2^n, d=n+6, D=3^d, M=ceil(16k/d),
q=2^(floor(log_2 D)-2)/D and H_0=D^floor(M/4).
There exists one infinite binary transition word such that, at every
sufficiently late window starting at k, its normalized coefficients
c_0=1, c_(i+1)/c_i in {1,2} admit coprime integer P_n,Q_n
with Q_n(0)=1, contact at least M, and joint degree
p_n=M/3+o(M). For every nonnegative Delta_n=o(M), put
L=floor(5M/8)+Delta_n. The entire integer contact-M lattice
at cap L has basis z^j(P_n,Q_n), 0<=j<=L-p_n, and every
basis row has joint height at most H_0 eventually. Thus every
complete priced span containing all height-H_0 rows is the whole
contact space. Its primitive common model has (Q_n)_2 tending
to infinity. For every fixed A>0 it eventually violates
|(Q_n)_j|<=|(Q_n)_0| A^j, already at j=2.
Nevertheless every reciprocal root of Q_n has modulus sqrt(2),
and for all 0<q<1/4 one has 1<P_n(q)/Q_n(q)<2,
|H_M(q)-P_n(q)/Q_n(q)|<1 and
Q_n(q)/N(Q_n)>7/(12 times 2^r_n),
where N(Q)=sum_j |Q_j|2^(-j), r_n tends to infinity and
r_n=O(log M). The same full-contact model row realizes these
bounds within the original price. Individual integral removal
of common evaluation zeros preserves the formal contact line.

Rendering notes:

* The word is `w : ℕ → Bool` (`true` means the coefficient doubles).
  The window starting at `k = 2^n` has the normalized coefficients
  `cwin w k`: `c_0 = 1` and `c_(i+1) = c_i * (2 if w (k + i) else 1)`,
  so every ratio is 1 or 2; `H_M = Hwin w k M = ∑_{i<M} c_i z^i`. The
  constants are `Mfam` (`M = ceil(16 * 2^n / (n + 6))`), `Dfam`
  (`D = 3^(n+6)`), `qfam` and `H0fam` (`H_0 = D^floor(M/4)`), with
  ℕ division as the floor and `Nat.log 2` as `floor(log_2)`.
* Rows are pairs `R = (A, B) = (R.1, R.2)` of integer polynomials,
  numerator first; the model row is `(P_n, Q_n)`. Contact `M` is
  `z^M ∣ B H_M - A` (`Contact`), "contact at least M" for the model.
  "Coprime integer P_n, Q_n" is rendered twice: coprime in `ℚ[z]` (no
  common factor of positive degree, the proof's sense) and relatively
  prime in `ℤ[z]` (every common divisor is a unit, which also records
  the primitivity of the pair). `Q_n(0) = 1` is `eval 0`.
* Joint degree is `jointDeg`, the larger `natDegree` of the two
  entries; `p_n = M/3 + o(M)` is `p_n - M/3 = o(M)` over ℝ along
  `atTop`. Joint height at most `T` is `HeightLE` (every coefficient of
  both entries has absolute value at most `T`).
* `Δ_n` is any `Δ : ℕ → ℕ` with `Δ = o(M)`; the cap is
  `capL = floor(5M/8) + Δ_n`. The integer contact-`M` lattice at cap `L`
  is `lattice` (both entries of `natDegree ≤ L`, contact `M`). "Has
  basis `z^j (P_n, Q_n)`, `0 ≤ j ≤ L - p_n`" is: `p_n ≤ L`, every
  `basisRow j` with `j ≤ L - p_n` lies in the lattice, and every
  lattice row is a unique integer combination `∑_j b_j z^j (P_n, Q_n)`
  over `j ∈ Fin (L - p_n + 1)`. The height bound `H_0` is stated for
  every shift `z^j (P_n, Q_n)` (all have the height of the model row).
  All of these hold for all sufficiently large `n`.
* The real contact space at cap `L` is `realContact` (real pairs of
  `natDegree ≤ L` with contact `M`); `spanS T` is the real span of the
  integral lattice rows of height at most `T`. "Every complete priced
  span containing all height-`H_0` rows is the whole contact space" is:
  every real subspace `V` with `spanS H_0 ≤ V` and `V` inside the
  contact space contains the whole contact space.
* "Its primitive common model has `(Q_n)_2` tending to infinity" is
  `Tendsto (Q_n).coeff 2 atTop atTop`; the envelope violation is
  `¬ |(Q_n)_2| ≤ |(Q_n)_0| A^2` for every real `A > 0`, eventually.
* Reciprocal roots: every complex root `z` of `Q_n` has
  `‖z⁻¹‖ = sqrt 2`. Evaluations are `aeval` at real `q` (and complex
  `z`); the bounds are stated for every real `0 < q < 1/4`, a range
  that contains the prescribed point `q` of the first line, recorded as
  the separate conjunct `0 < qfam n < 1/4`. `N(Q)` is `normN`,
  `∑_{j ≤ deg Q} |Q_j| / 2^j`. The sequence `r_n` is existential, with
  `r_n → ∞` and `r_n = O(log M)` (natural log; the base is immaterial).
* "The same full-contact model row realizes these bounds within the
  original price": the bounds are stated for the very `(P_n, Q_n)` of
  contact `M` whose height is at most `H_0` (the price), at every cap.
* Removal of common evaluation zeros: for every lattice row `R` and every
  rational point `x/D` in lowest terms (`D > 0`, `x` and `D` coprime)
  at which both entries of `R` vanish, the integrally divided row `R'`
  with `(D z - x) R' = z R` (the proof's degree-preserving removal)
  lies in the lattice at the same cap and is again a polynomial
  multiple `B (P_n, Q_n)`, i.e. stays on the formal contact line.
-/
import Mathlib

open Polynomial Filter Asymptotics

namespace Collatz.L944

/-- `M = ceil(16 k / d)` with `k = 2^n`, `d = n + 6`. -/
def Mfam (n : ℕ) : ℕ := ⌈(16 * 2 ^ n : ℚ) / (n + 6)⌉₊

/-- `D = 3^d` with `d = n + 6`. -/
def Dfam (n : ℕ) : ℕ := 3 ^ (n + 6)

/-- The prescribed point `q = 2^(floor(log_2 D) - 2) / D`. -/
noncomputable def qfam (n : ℕ) : ℝ := (2 : ℝ) ^ (Nat.log 2 (Dfam n) - 2) / Dfam n

/-- The original price `H_0 = D^floor(M/4)`. -/
def H0fam (n : ℕ) : ℕ := Dfam n ^ (Mfam n / 4)

/-- The cap `L = floor(5M/8) + Δ_n`. -/
def capL (Δ : ℕ → ℕ) (n : ℕ) : ℕ := 5 * Mfam n / 8 + Δ n

/-- The normalized coefficients of the window of `w` starting at `k`:
`c_0 = 1` and `c_(i+1) = c_i * (2 if w (k + i) else 1)`. -/
def cwin (w : ℕ → Bool) (k : ℕ) : ℕ → ℕ
  | 0 => 1
  | i + 1 => cwin w k i * (if w (k + i) then 2 else 1)

/-- `H_M = ∑_{i<M} c_i z^i` for the window starting at `k`. -/
noncomputable def Hwin (w : ℕ → Bool) (k M : ℕ) : ℤ[X] :=
  ∑ i ∈ Finset.range M, C (cwin w k i : ℤ) * X ^ i

/-- The integer row `R = (A, B)` has contact `M`: `B H_M - A = 0 mod z^M`. -/
def Contact (w : ℕ → Bool) (k M : ℕ) (R : ℤ[X] × ℤ[X]) : Prop :=
  X ^ M ∣ R.2 * Hwin w k M - R.1

/-- The integer contact-`M` lattice at cap `L`. -/
def lattice (w : ℕ → Bool) (k M L : ℕ) : Set (ℤ[X] × ℤ[X]) :=
  {R | R.1.natDegree ≤ L ∧ R.2.natDegree ≤ L ∧ Contact w k M R}

/-- The real contact space at cap `L`: real pairs `(A, B)` of degree at most
`L` with `B H_M - A = 0 mod z^M`. -/
def realContact (w : ℕ → Bool) (k M L : ℕ) : Set (ℝ[X] × ℝ[X]) :=
  {R | R.1.natDegree ≤ L ∧ R.2.natDegree ≤ L ∧
    X ^ M ∣ R.2 * (Hwin w k M).map (Int.castRingHom ℝ) - R.1}

/-- An integer row read as a real row. -/
noncomputable def castRow (R : ℤ[X] × ℤ[X]) : ℝ[X] × ℝ[X] :=
  (R.1.map (Int.castRingHom ℝ), R.2.map (Int.castRingHom ℝ))

/-- Ordinary joint coefficient height at most `T`. -/
def HeightLE (R : ℤ[X] × ℤ[X]) (T : ℤ) : Prop :=
  ∀ i, |R.1.coeff i| ≤ T ∧ |R.2.coeff i| ≤ T

/-- The real span of all integral contact rows at cap `L` of height at most
`T`. -/
noncomputable def spanS (w : ℕ → Bool) (k M L : ℕ) (T : ℤ) :
    Submodule ℝ (ℝ[X] × ℝ[X]) :=
  Submodule.span ℝ (castRow '' {R | R ∈ lattice w k M L ∧ HeightLE R T})

/-- The joint degree of a row: the larger degree of its two entries. -/
def jointDeg (R : ℤ[X] × ℤ[X]) : ℕ := max R.1.natDegree R.2.natDegree

/-- The basis row `z^j (P, Q)`. -/
noncomputable def basisRow (P Q : ℤ[X]) (j : ℕ) : ℤ[X] × ℤ[X] := (X ^ j * P, X ^ j * Q)

/-- `N(Q) = ∑_j |Q_j| 2^(-j)`. -/
noncomputable def normN (Q : ℤ[X]) : ℝ :=
  ∑ j ∈ Finset.range (Q.natDegree + 1), |(Q.coeff j : ℝ)| / 2 ^ j

/-- The full claim: one infinite binary word whose late windows carry a
coprime primitive model `(P_n, Q_n)` with the complete contact lattice at
every sublinear cap enlargement, an unbounded second denominator
coefficient, reciprocal roots of modulus `sqrt 2`, bounded comparison and
weighted width, and integral removal of common evaluation zeros. -/
def statement : Prop :=
  -- the prescribed point lies in the range of the evaluation bounds
  (∀ n : ℕ, 0 < qfam n ∧ qfam n < 1 / 4) ∧
  ∃ (w : ℕ → Bool) (P Q : ℕ → ℤ[X]) (r : ℕ → ℕ),
    -- the coprime model with full contact at every late window
    (∀ᶠ n in atTop,
      IsCoprime ((P n).map (Int.castRingHom ℚ)) ((Q n).map (Int.castRingHom ℚ)) ∧
      IsRelPrime (P n) (Q n) ∧ (Q n).eval 0 = 1 ∧
      Contact w (2 ^ n) (Mfam n) (P n, Q n)) ∧
    ((fun n => (jointDeg (P n, Q n) : ℝ) - (Mfam n : ℝ) / 3) =o[atTop]
      fun n => (Mfam n : ℝ)) ∧
    -- the complete lattice, its price, the complete span, and removal
    (∀ Δ : ℕ → ℕ, ((fun n => (Δ n : ℝ)) =o[atTop] fun n => (Mfam n : ℝ)) →
      ∀ᶠ n in atTop,
        jointDeg (P n, Q n) ≤ capL Δ n ∧
        (∀ j ≤ capL Δ n - jointDeg (P n, Q n),
          basisRow (P n) (Q n) j ∈ lattice w (2 ^ n) (Mfam n) (capL Δ n)) ∧
        (∀ R ∈ lattice w (2 ^ n) (Mfam n) (capL Δ n),
          ∃! b : Fin (capL Δ n - jointDeg (P n, Q n) + 1) → ℤ,
            R = ∑ j, b j • basisRow (P n) (Q n) j) ∧
        (∀ j, HeightLE (basisRow (P n) (Q n) j) (H0fam n)) ∧
        (∀ V : Submodule ℝ (ℝ[X] × ℝ[X]),
          spanS w (2 ^ n) (Mfam n) (capL Δ n) (H0fam n) ≤ V →
          (∀ R ∈ V, R ∈ realContact w (2 ^ n) (Mfam n) (capL Δ n)) →
          ∀ R ∈ realContact w (2 ^ n) (Mfam n) (capL Δ n), R ∈ V) ∧
        (∀ R ∈ lattice w (2 ^ n) (Mfam n) (capL Δ n), ∀ x D : ℤ, 0 < D → IsCoprime x D →
          aeval ((x : ℚ) / D) R.1 = 0 → aeval ((x : ℚ) / D) R.2 = 0 →
          ∃ R' ∈ lattice w (2 ^ n) (Mfam n) (capL Δ n),
            (C D * X - C x) * R'.1 = X * R.1 ∧ (C D * X - C x) * R'.2 = X * R.2 ∧
            ∃ B : ℤ[X], R' = (B * P n, B * Q n))) ∧
    -- the unbounded second coefficient and the envelope violation
    Tendsto (fun n => (Q n).coeff 2) atTop atTop ∧
    (∀ A : ℝ, 0 < A → ∀ᶠ n in atTop,
      ¬ |((Q n).coeff 2 : ℝ)| ≤ |((Q n).coeff 0 : ℝ)| * A ^ 2) ∧
    -- stable poles, bounded comparison and weighted width
    Tendsto r atTop atTop ∧
    ((fun n => (r n : ℝ)) =O[atTop] fun n => Real.log (Mfam n)) ∧
    (∀ᶠ n in atTop,
      (∀ z : ℂ, aeval z (Q n) = 0 → ‖z⁻¹‖ = Real.sqrt 2) ∧
      ∀ q : ℝ, 0 < q → q < 1 / 4 →
        1 < aeval q (P n) / aeval q (Q n) ∧ aeval q (P n) / aeval q (Q n) < 2 ∧
        |aeval q (Hwin w (2 ^ n) (Mfam n)) - aeval q (P n) / aeval q (Q n)| < 1 ∧
        7 / (12 * 2 ^ r n) < aeval q (Q n) / normN (Q n))

end Collatz.L944
