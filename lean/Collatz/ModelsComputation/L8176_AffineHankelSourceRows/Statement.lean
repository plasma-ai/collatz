/-
Collatz/ModelsComputation/L8176_AffineHankelSourceRows/Statement.lean --
the statement of claim L8176 (Hankel determinants retain affine
dependence on the original source).

Wiki claim: wiki/theory/models_computation/growing_burst_arithmetic/L8176_affine_hankel_source_rows.
Statement field: For complete bursts of a positive odd original n_0, write
n_t+1=2^{k_t}v_t, e_t=v_2(3^{k_t}v_t-1), K_t=sum_{j<t}k_j,
a_t=sum_{j<t}(e_j+k_{j+1}), V=v_0, and
q_t=sum_{j<t}(2^{e_j}-1)2^{a_j}/3^{K_{j+1}}. Then
W_t=V+q_t=2^{a_t}v_t/3^{K_t}. For r>=1 and b>=0 the polynomial
D_{r,b}(X)=det(X+q_{b+i+j})_{0<=i,j<r} has degree at most one. Write
D=AX+B. If D is not identically zero, let m be the least common
denominator of A,B, g=gcd(mA,mB)>0, (a,c)=(mA/g,mB/g),
eta=gcd(a,a+2^{k_0}c), and L(n)=(a/eta)n+(a+2^{k_0}c)/eta. Then m is a
power of three, eta is a power of two, and L is a primitive integer row.
Set nu=min_pi sum_{i<r} a_{b+i+pi(i)} and
H=|a/eta|+|(a+2^{k_0}c)/eta|. If D(V) is nonzero, then
v_2(L(n_0))>=nu+k_0-v_2(g)-v_2(eta) and 2^{v_2(L(n_0))}/H<=n_0. Thus the
source exponent is one at every determinant order; no unbounded
precision-minus-height gain is asserted.

Rendering notes:

* "Complete burst" is the card's own recurrence
  n_{t+1} = (3^{k_t} v_t - 1) / 2^{e_t} with n_t + 1 = 2^{k_t} v_t and
  e_t = v_2(3^{k_t} v_t - 1): `burst` maps n to that odd number, all in
  ℕ (`kExp`, `vOdd`, `eExp`; `padicValNat 2` is v_2, ℕ division is
  exact there), and `orbit n0 t` is the t-th iterate, so n_t, k_t, v_t,
  e_t are `orbit n0 t`, `kSeq`, `vSeq`, `eSeq`. The orbit of a positive
  odd n_0 stays positive odd (Proof.lean), which the raw definitions do
  not impose.
* `bigK`, `aSeq` and `qSeq` are K_t, a_t (ℕ sums over `range t`) and
  q_t (a ℚ sum over `range t`). V is `(vSeq n0 0 : ℚ)`; the identity
  W_t = V + q_t = 2^{a_t} v_t / 3^{K_t} is asserted in ℚ for every t.
* `hankelPoly n0 r b` is D_{r,b}, the determinant over `ℚ[X]` of the
  `Fin r × Fin r` matrix with entries `X + C q_{b+i+j}`. "Degree at
  most one" is `natDegree ≤ 1`; "Write D = AX+B" is the hypothesis
  `D = C A * X + C B` on rationals A, B; "not identically zero" is
  `D ≠ 0`.
* "The least common denominator m of A, B" is `IsLeast` of the set of
  positive naturals m with mA and mB integers (the set is nonempty, so
  the hypothesis is satisfiable). MA, MB are the integers mA, mB;
  `g = Int.gcd MA MB`, and the conclusion `0 < g` is part of the
  statement; (a, c) are the integers with MA = g a, MB = g c
  (equivalently the divisions MA/g, MB/g, g being positive).
  `eta = Int.gcd a (a + 2^{k_0} c)`.
* "L is a primitive integer row" is: eta divides a and a + 2^{k_0} c
  (integer coefficients) and the two integer quotients (ℤ division,
  exact) have gcd one. "m is a power of three" and "eta is a power of
  two" are `∃ s, m = 3 ^ s`, `∃ s, eta = 2 ^ s`.
* nu is `IsLeast` of the set of the values sum_i a_{b+i+pi(i)} over
  permutations pi of `Fin r`; H is the natural number
  |a/eta| + |(a+2^{k_0}c)/eta|; L(n_0) is
  `(a/eta) * n0 + (a + 2^{k_0} c)/eta` in ℤ.
* "D(V) is nonzero" is `eval V D ≠ 0`. The valuation v_2(L(n_0)) is
  `padicValInt 2`, v_2(g), v_2(eta) are `padicValNat 2`, and the first
  inequality is stated in ℤ, since nu + k_0 - v_2(g) - v_2(eta) may be
  negative. The second is `2 ^ v_2(L(n_0)) / H ≤ n_0` in ℚ.
* The closing sentence ("Thus the source exponent is one ...; no
  unbounded precision-minus-height gain is asserted") is a comment on
  the inequality 2^{v_2(L(n_0))} <= H n_0 and asserts nothing further.
-/
import Mathlib

namespace Collatz.L8176

open Polynomial

/-- `k = v_2(n + 1)` for a complete burst from `n`. -/
def kExp (n : ℕ) : ℕ := padicValNat 2 (n + 1)

/-- `v = (n + 1) / 2 ^ k`, the odd part of `n + 1`. -/
def vOdd (n : ℕ) : ℕ := (n + 1) / 2 ^ kExp n

/-- `e = v_2(3 ^ k v - 1)`, the tail valuation of the burst. -/
def eExp (n : ℕ) : ℕ := padicValNat 2 (3 ^ kExp n * vOdd n - 1)

/-- The complete-burst map `n -> (3 ^ k v - 1) / 2 ^ e`. -/
def burst (n : ℕ) : ℕ := (3 ^ kExp n * vOdd n - 1) / 2 ^ eExp n

/-- The sequence `n_t` of complete bursts from `n_0`. -/
def orbit (n0 t : ℕ) : ℕ := burst^[t] n0

/-- `k_t`. -/
def kSeq (n0 t : ℕ) : ℕ := kExp (orbit n0 t)

/-- `v_t`. -/
def vSeq (n0 t : ℕ) : ℕ := vOdd (orbit n0 t)

/-- `e_t`. -/
def eSeq (n0 t : ℕ) : ℕ := eExp (orbit n0 t)

/-- `K_t = sum_{j<t} k_j`. -/
def bigK (n0 t : ℕ) : ℕ := ∑ j ∈ Finset.range t, kSeq n0 j

/-- `a_t = sum_{j<t} (e_j + k_{j+1})`. -/
def aSeq (n0 t : ℕ) : ℕ := ∑ j ∈ Finset.range t, (eSeq n0 j + kSeq n0 (j + 1))

/-- `q_t = sum_{j<t} (2^{e_j} - 1) 2^{a_j} / 3^{K_{j+1}}`. -/
def qSeq (n0 t : ℕ) : ℚ :=
  ∑ j ∈ Finset.range t,
    ((2 : ℚ) ^ eSeq n0 j - 1) * 2 ^ aSeq n0 j / 3 ^ bigK n0 (j + 1)

/-- `D_{r,b}(X) = det (X + q_{b+i+j})_{0<=i,j<r}`. -/
noncomputable def hankelPoly (n0 r b : ℕ) : ℚ[X] :=
  (Matrix.of fun i j : Fin r => X + C (qSeq n0 (b + (i : ℕ) + (j : ℕ)))).det

/-- The statement of claim L8176. -/
def statement : Prop :=
  ∀ n0 : ℕ, Odd n0 →
    (∀ t : ℕ, (vSeq n0 0 : ℚ) + qSeq n0 t
        = 2 ^ aSeq n0 t * vSeq n0 t / 3 ^ bigK n0 t) ∧
    ∀ r b : ℕ, 1 ≤ r →
      (hankelPoly n0 r b).natDegree ≤ 1 ∧
      ∀ A B : ℚ, hankelPoly n0 r b = C A * X + C B → hankelPoly n0 r b ≠ 0 →
      ∀ m : ℕ,
        IsLeast {m : ℕ | 0 < m ∧ (∃ z : ℤ, (m : ℚ) * A = z) ∧
          ∃ z : ℤ, (m : ℚ) * B = z} m →
      ∀ MA MB : ℤ, (m : ℚ) * A = MA → (m : ℚ) * B = MB →
      ∀ g : ℕ, g = Int.gcd MA MB →
        0 < g ∧
        ∀ a c : ℤ, MA = g * a → MB = g * c →
        ∀ eta : ℕ, eta = Int.gcd a (a + 2 ^ kSeq n0 0 * c) →
          (∃ s : ℕ, m = 3 ^ s) ∧ (∃ s : ℕ, eta = 2 ^ s) ∧
          (eta : ℤ) ∣ a ∧ (eta : ℤ) ∣ a + 2 ^ kSeq n0 0 * c ∧
          Int.gcd (a / (eta : ℤ)) ((a + 2 ^ kSeq n0 0 * c) / (eta : ℤ)) = 1 ∧
          ∀ ν : ℕ,
            IsLeast {s : ℕ | ∃ π : Equiv.Perm (Fin r),
              s = ∑ i : Fin r, aSeq n0 (b + (i : ℕ) + (π i : ℕ))} ν →
          ∀ H : ℕ,
            H = (a / (eta : ℤ)).natAbs
              + ((a + 2 ^ kSeq n0 0 * c) / (eta : ℤ)).natAbs →
          (hankelPoly n0 r b).eval (vSeq n0 0 : ℚ) ≠ 0 →
            (ν : ℤ) + kSeq n0 0 - padicValNat 2 g - padicValNat 2 eta
                ≤ padicValInt 2 (a / (eta : ℤ) * n0
                    + (a + 2 ^ kSeq n0 0 * c) / (eta : ℤ)) ∧
            (2 : ℚ) ^ padicValInt 2 (a / (eta : ℤ) * n0
                + (a + 2 ^ kSeq n0 0 * c) / (eta : ℤ)) / H ≤ n0

end Collatz.L8176
