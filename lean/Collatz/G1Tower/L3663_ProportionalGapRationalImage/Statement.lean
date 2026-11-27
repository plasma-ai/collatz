/-
Collatz/G1Tower/L3663_ProportionalGapRationalImage/Statement.lean -- the
statement of claim L3663 (proportional-gap rational image).

Wiki claim: wiki/theory/g1_tower/L3663_proportional_gap_rational_image.
Statement field: For odd a>=3, eta in {1,-1}, t^20=2, r=t^26/a, z0=t^295/a^11,
z1=z0*a/2 and b=(a/2)^10, use the Q-linear projection pi specified in
the proof and L3650's original bank rho. Let h>=1, ell>=0 and m>=2h+ell be integers; put N=2h and H(v)=product_(s=0,1;k=m+1..m+h)(v-r^(-k)/zs).
For U in Z[t][v] of degree <=ell, define A_U and C_U as in the proof,
and impose A_U(1) in Q. The exact common denominator of the rationality
and output matrix is D=2^d*a^b0, where d=ceil((52hm+26h^2+596h+
13ell(ell+1))/20), b0=max(0,m(m+21)/2+10-N(m+11)). Every resulting
integer affine form Q=D*(A_U(1)*x-pi(C_U)) has
v2(Q(rho))>=d+ceil((26*(k(k-1)/2-kL)+275*(k-L)-203)/20),
where k=m+h+1 and L=N+ell. The integer image has rank two if ell>=1.
These statements include zero output forms in the value inequality and
supply no cofinal norm estimate.

Rendering notes:

* `a : ℕ` with `3 ≤ a` and `Odd a`; `η : ℤ` with `η = 1 ∨ η = -1`; `h ℓ m : ℕ`
  with `1 ≤ h` and `2 * h + ℓ ≤ m`; `N = 2h`.
* `𝓕 = ℚ(t)` is `Fld`, the quotient ring `ℚ[X]/(X^20 - 2)` with `t = tt` the
  class of `X`. Inverses are `Ring.inverse`: `r^(-k)/z_s` is
  `rootVal a k s = (r^k z_s)⁻¹`, `r^(-p)` is `rInvPow a p`. The roots of `H`
  are `rootVal a k s`, `s = 0, 1`, `k = m+1 .. m+h`, and `H` is `Hpoly`.
* The projection `π` is read from the proof's definition on the power basis
  `1, t, …, t^19`: `coord x i` is the coordinate of `x` on `t^i`
  (`AdjoinRoot.modByMonicHom`), and `proj` sums the coordinates with the
  weights `projWeight`, `π(1) = π(t^3) = 1`, `π(t^8) = π(t^11) = π(t^15) =
  π(t^16) = 2`, zero on the other basis elements. It is `ℚ`-linear.
* `U ∈ ℤ[t][v]` of degree `≤ ℓ` is `U : ℤ[X][X]` with `U.natDegree ≤ ℓ`,
  coefficients mapped by `X ↦ t` (`liftU`); the input `t^e v^j` is `rowU e j`.
* `A_U(1)` is `AU`: with `HU = ∑ f_i v^i` (`Hpoly * U`), the sum of
  `f_i r^(-i(i+1)/2)` over `i ≤ deg(HU)`. `B_{s,U}(1)` is `BU`: the truncation
  `[A_U(z) Θ(z_s z)]_(≤ m)` at `z = 1`, the double sum over `i + n ≤ m` of
  `f_i r^(-i(i+1)/2) r^(n(n-1)/2) z_s^n`. `C_U` is `CU`:
  `η a^(-10) (B_{0,U}(1) - b B_{1,U}(1) + b A_U(1))`, `b = (a/2)^10` (`bb a`).
* "Impose `A_U(1) ∈ ℚ`" is the hypothesis `AU a h m (liftU U) = algebraMap ℚ Fld q`
  for a rational `q`.
* "The exact common denominator of the rationality and output matrix is `D`"
  is read from the proof's matrix: the rows are the inputs `t^e v^j`
  (`e < 20`, `0 ≤ j ≤ ℓ`), the columns are the nineteen nonconstant
  coordinates of `A_U(1)`, the output `-π(C_U)`, and the constant coordinate
  of `A_U(1)` (`ratVec`, indices `c < 21`). `D = 2^d a^b0` (`denomD`) is the
  exact common denominator: for every positive integer `D'`, every `D'`-multiple
  of every entry is an integer iff `D ∣ D'`. Here `d` is `dExp`, the `ℕ`-ceiling
  of the rational `(52hm + 26h² + 596h + 13ℓ(ℓ+1))/20`, and `b0` is `b0Exp`,
  `max(0, m(m+21)/2 + 10 - N(m+11))` computed in `ℤ` (`m(m+21)` is even).
* "Every resulting integer affine form" is the pair `p = (Q1, Q0)` of integers
  with `Q1 = D A_U(1)`, `Q0 = -D π(C_U)` (`IsForm`), so `Q(x) = Q1 x + Q0`;
  that these are integers is part of the assertion. "`v2(Q(ρ)) ≥ B`" is read
  as `‖Q(ρ)‖ ≤ 2^(-B)` in `ℚ_[2]`, so that the zero form is included (value
  `∞`). `ρ` is `Collatz.L3650.rho a η`. `B` is `lowerVal`, with the ceiling
  `⌈·⌉` taken in `ℚ`, `k = m + h + 1`, `L = 2h + ℓ`, and `k(k-1)/2` the
  rational `k(k-1)/2`.
* "The integer image" is `integerImage`, the set of these pairs over all
  admissible `U` of degree `≤ ℓ`; "rank two" is `Module.finrank ℤ` of its
  `ℤ`-span in `ℤ × ℤ` equal to `2`, asserted for `1 ≤ ℓ`.
* The remark that no cofinal norm estimate is supplied is not a mathematical
  assertion and is not stated. The normalization `v_2(t) = 1/20` of the proof
  enters only through the dyadic bound on `Q(ρ)`, where `Q(ρ) ∈ ℚ_[2]`.
-/
import Mathlib
import Collatz.G1Tower.L3650_ProportionalGapNormalization.Statement

namespace Collatz.L3663

open Polynomial

/-- `X^20 - 2`, the defining polynomial of `t`. -/
noncomputable abbrev tPoly : ℚ[X] := X ^ 20 - C 2

/-- The field `𝓕 = ℚ(t)`, `t^20 = 2`, as the quotient ring `ℚ[X]/(X^20 - 2)`. -/
abbrev Fld : Type := AdjoinRoot tPoly

/-- The root `t`, `t^20 = 2`. -/
noncomputable def tt : Fld := AdjoinRoot.root tPoly

/-- The coordinate of `x` on `t^i` in the power basis `1, t, …, t^19`. -/
noncomputable def coord (x : Fld) (i : ℕ) : ℚ :=
  (AdjoinRoot.modByMonicHom (monic_X_pow_sub_C (2 : ℚ) (by norm_num : (20 : ℕ) ≠ 0)) x).coeff i

/-- The values of `π` on the power basis: `π(1) = π(t^3) = 1`,
`π(t^8) = π(t^11) = π(t^15) = π(t^16) = 2`, zero on the other basis elements. -/
def projWeight (i : ℕ) : ℚ :=
  if i = 0 ∨ i = 3 then 1 else if i = 8 ∨ i = 11 ∨ i = 15 ∨ i = 16 then 2 else 0

/-- The `ℚ`-linear projection `π : 𝓕 → ℚ`. -/
noncomputable def proj (x : Fld) : ℚ :=
  ∑ i ∈ Finset.range 20, projWeight i * coord x i

/-- `r = t^26 / a`. -/
noncomputable def rr (a : ℕ) : Fld := algebraMap ℚ Fld ((a : ℚ)⁻¹) * tt ^ 26

/-- `z_0 = t^295 / a^11`. -/
noncomputable def z0 (a : ℕ) : Fld := algebraMap ℚ Fld (((a : ℚ) ^ 11)⁻¹) * tt ^ 295

/-- `z_1 = z_0 a / 2`. -/
noncomputable def z1 (a : ℕ) : Fld := z0 a * algebraMap ℚ Fld ((a : ℚ) / 2)

/-- The two sources `z_s`, `s = 0, 1`. -/
noncomputable def zSrc (a : ℕ) : Fin 2 → Fld := ![z0 a, z1 a]

/-- `b = (a/2)^10`. -/
noncomputable def bb (a : ℕ) : ℚ := ((a : ℚ) / 2) ^ 10

/-- The root `r^(-k) / z_s` of `H`. -/
noncomputable def rootVal (a : ℕ) (k : ℕ) (s : Fin 2) : Fld :=
  Ring.inverse (rr a ^ k * zSrc a s)

/-- `H(v) = ∏_(s = 0,1; k = m+1 .. m+h) (v - r^(-k)/z_s)`. -/
noncomputable def Hpoly (a h m : ℕ) : Fld[X] :=
  ∏ s : Fin 2, ∏ k ∈ Finset.Icc (m + 1) (m + h), (X - C (rootVal a k s))

/-- `r^(-p)`. -/
noncomputable def rInvPow (a : ℕ) (p : ℕ) : Fld := Ring.inverse (rr a ^ p)

/-- `A_U(1) = ∑_i f_i r^(-i(i+1)/2)` for `H U = ∑_i f_i v^i`. -/
noncomputable def AU (a h m : ℕ) (U : Fld[X]) : Fld :=
  ∑ i ∈ Finset.range ((Hpoly a h m * U).natDegree + 1),
    (Hpoly a h m * U).coeff i * rInvPow a (i * (i + 1) / 2)

/-- The coefficient `r^(n(n-1)/2) z_s^n` of `Θ(z_s z)` at `z^n`. -/
noncomputable def thetaCoeff (a : ℕ) (s : Fin 2) (n : ℕ) : Fld :=
  rr a ^ (n * (n - 1) / 2) * zSrc a s ^ n

/-- `B_{s,U}(1) = [A_U(z) Θ(z_s z)]_(≤ m)` at `z = 1`. -/
noncomputable def BU (a h m : ℕ) (s : Fin 2) (U : Fld[X]) : Fld :=
  ∑ i ∈ Finset.range (m + 1), (Hpoly a h m * U).coeff i * rInvPow a (i * (i + 1) / 2) *
    ∑ n ∈ Finset.range (m + 1 - i), thetaCoeff a s n

/-- `C_U = η a^(-10) (B_{0,U}(1) - b B_{1,U}(1) + b A_U(1))`. -/
noncomputable def CU (a : ℕ) (η : ℤ) (h m : ℕ) (U : Fld[X]) : Fld :=
  algebraMap ℚ Fld ((η : ℚ) / (a : ℚ) ^ 10) *
    (BU a h m 0 U - algebraMap ℚ Fld (bb a) * BU a h m 1 U + algebraMap ℚ Fld (bb a) * AU a h m U)

/-- The image `U(t, v)` in `𝓕[v]` of `U ∈ ℤ[t][v]`, with `ℤ[t]` realized as `ℤ[X]` mapped by
`X ↦ t`. -/
noncomputable def liftU (U : ℤ[X][X]) : Fld[X] :=
  U.map (↑(aeval tt : ℤ[X] →ₐ[ℤ] Fld) : ℤ[X] →+* Fld)

/-- The input `t^e v^j`. -/
noncomputable def rowU (e j : ℕ) : Fld[X] := C (tt ^ e) * X ^ j

/-- The `c`-th matrix entry of an input `U`: for `c < 19` the coordinate of `A_U(1)` on
`t^(c+1)`, for `c = 19` the output `-π(C_U)`, for `c = 20` the coordinate of `A_U(1)` on `1`. -/
noncomputable def ratVec (a : ℕ) (η : ℤ) (h m : ℕ) (U : Fld[X]) (c : ℕ) : ℚ :=
  if c < 19 then coord (AU a h m U) (c + 1)
  else if c = 19 then -proj (CU a η h m U)
  else coord (AU a h m U) 0

/-- `d = ceil((52hm + 26h^2 + 596h + 13 ell (ell+1)) / 20)`. -/
noncomputable def dExp (h ℓ m : ℕ) : ℕ :=
  ⌈((52 * h * m + 26 * h ^ 2 + 596 * h + 13 * ℓ * (ℓ + 1) : ℕ) : ℚ) / 20⌉₊

/-- `b0 = max(0, m(m+21)/2 + 10 - N(m+11))` with `N = 2h`. -/
def b0Exp (h m : ℕ) : ℕ :=
  (max 0 (((m * (m + 21) / 2 : ℕ) : ℤ) + 10 - 2 * h * (m + 11))).toNat

/-- `D = 2^d a^b0`. -/
noncomputable def denomD (a h ℓ m : ℕ) : ℕ := 2 ^ dExp h ℓ m * a ^ b0Exp h m

/-- The lower value `d + ceil((26 (k(k-1)/2 - kL) + 275 (k - L) - 203)/20)`,
`k = m + h + 1`, `L = 2h + ell`. -/
noncomputable def lowerVal (h ℓ m : ℕ) : ℤ :=
  (dExp h ℓ m : ℤ) +
    ⌈(26 * (((m + h + 1 : ℕ) : ℚ) * ((m + h + 1 : ℕ) - 1) / 2 -
        ((m + h + 1 : ℕ) : ℚ) * ((2 * h + ℓ : ℕ) : ℚ)) +
      275 * (((m + h + 1 : ℕ) : ℚ) - ((2 * h + ℓ : ℕ) : ℚ)) - 203) / 20⌉

/-- The integer affine form `Q = D (A_U(1) x - π(C_U))` is `(p.1) x + p.2`. -/
noncomputable def IsForm (a : ℕ) (η : ℤ) (h ℓ m : ℕ) (U : ℤ[X][X]) (q : ℚ) (p : ℤ × ℤ) : Prop :=
  AU a h m (liftU U) = algebraMap ℚ Fld q ∧
    (p.1 : ℚ) = denomD a h ℓ m * q ∧
    (p.2 : ℚ) = -(denomD a h ℓ m : ℚ) * proj (CU a η h m (liftU U))

/-- The integer image: the integer affine forms of the admissible inputs. -/
noncomputable def integerImage (a : ℕ) (η : ℤ) (h ℓ m : ℕ) : Set (ℤ × ℤ) :=
  {p | ∃ U : ℤ[X][X], U.natDegree ≤ ℓ ∧ ∃ q : ℚ, IsForm a η h ℓ m U q p}

/-- The full claim. -/
def statement : Prop :=
  ∀ a : ℕ, 3 ≤ a → Odd a → ∀ η : ℤ, (η = 1 ∨ η = -1) →
    ∀ h ℓ m : ℕ, 1 ≤ h → 2 * h + ℓ ≤ m →
      (∀ D' : ℕ, 0 < D' →
        ((∀ e < 20, ∀ j ≤ ℓ, ∀ c < 21,
            ∃ z : ℤ, (D' : ℚ) * ratVec a η h m (rowU e j) c = z) ↔
          denomD a h ℓ m ∣ D')) ∧
      (∀ U : ℤ[X][X], U.natDegree ≤ ℓ → ∀ q : ℚ,
        AU a h m (liftU U) = algebraMap ℚ Fld q →
          ∃ p : ℤ × ℤ, IsForm a η h ℓ m U q p ∧
            ‖(p.1 : ℚ_[2]) * Collatz.L3650.rho a η + (p.2 : ℚ_[2])‖ ≤
              (2 : ℝ) ^ (-(lowerVal h ℓ m))) ∧
      (1 ≤ ℓ → Module.finrank ℤ (Submodule.span ℤ (integerImage a η h ℓ m)) = 2)

end Collatz.L3663
