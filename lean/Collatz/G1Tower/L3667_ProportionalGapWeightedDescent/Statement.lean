/-
Collatz/G1Tower/L3667_ProportionalGapWeightedDescent/Statement.lean -- the
statement of claim L3667 (proportional-gap weighted descent).

Wiki claim: wiki/theory/g1_tower/L3667_proportional_gap_weighted_descent.
Statement field: For odd a>=3 and eta=+/-1, use F=Q(t), t^20=2, the projection pi and two-source
auxiliary of L3663, with ell=2 and m=4h+4, h>=1. The conditions pi(A_U t^e)=pi(t^e)pi(A_U),
e=3,8,11,15,16, define a saturated rank-55 integer lattice S_h in Z^60 and give
Q_U(x)=D(pi(A_U)x-pi(C_U)) in Z[x], where D=2^d a^(28h+60), d=ceil((234h^2+804h+78)/20).
Every Q_U has dyadic value at least K=d+ceil((65h^2+890h+622)/20), allowing zero.
The rational real-tail majorant in the proof controls its complete coefficient norm.
At a=3, with p_h=13h^2+80h and E_h(U)=(2^p_h U,c_1(U)), Minkowski supplies a nonzero
input whose output norm is at most 2^((3862/275)h^2+O(h)). If that output is nonzero,
its raw value-height surplus is at least (997/1100)h^2-O(h). Nonzero output or integer
escape is not asserted.

Rendering notes:

* `a : ℕ` with `3 ≤ a` and `Odd a`; `η : ℤ` with `η = 1 ∨ η = -1`; `h : ℕ` with
  `1 ≤ h`. `ℓ = 2` and `m = 4h + 4` (`mm h`) are fixed throughout. `F = ℚ(t)`, `π`
  (`proj`), `r`, `z_s`, `b`, `H`, `A_U = A_U(1)` (`AU`) and `C_U` (`CU`) are L3663's
  definitions (`Collatz.L3663`), read at `ℓ = 2`, `m = 4h + 4`.
* An input `U = u_0 + u_1 v + u_2 v^2` with `u_j ∈ ℤ[t]` is its vector of sixty
  integer coordinates `x : Fin 3 × Fin 20 → ℤ` on the basis `t^i v^j` (`uPoly`), so
  `Z^60` is `Fin 3 × Fin 20 → ℤ`.
* `S_h` (`Sh`) is the set of inputs satisfying the five equations
  `π(A_U t^e) = π(t^e) π(A_U)`, `e = 3, 8, 11, 15, 16`. "A saturated rank-55
  integer lattice" is: `S_h` equals its `ℤ`-span (it is a subgroup), it is
  saturated (`n x ∈ S_h` with `n > 0` gives `x ∈ S_h`), and its span has `ℤ`-rank
  55.
* "Give `Q_U(x) = D(π(A_U) x - π(C_U))` in `Z[x]`" is: for every `U ∈ S_h` there
  is an integer pair `c` with `c.1 = D π(A_U)` and `c.2 = -D π(C_U)` (`IsForm`),
  so `Q_U(x) = c.1 x + c.2`. `D = 2^d a^(28h+60)` is `DD`, `d` is `dd`, the
  `ℕ`-ceiling of the rational `(234h^2 + 804h + 78)/20`.
* "Dyadic value at least `K`, allowing zero" is `‖Q_U(ρ)‖ ≤ 2^(-K)` in `ℚ_[2]`,
  with `ρ` L3650's bank `Collatz.L3650.rho a η` (L3663's `ρ = π(X)`), so the zero
  value is included. `K` is `KK`, with the ceiling taken in `ℚ`.
* The real-tail part is read from the proof's section "Real tail bound":
  `ρ_ℝ` (`rhoR`) is the real sum of the same rational series,
  `η a^(-10) (∑_k (π(Θ_k(z_0)) - b π(Θ_k(z_1))) + b)` with `Θ_k(z) = r^(k(k-1)/2) z^k`
  (`thetaCoeff`). The part asserts that this series is summable and
  `|ρ_ℝ| < 1`, and the two bounds (1) of the proof for every `U ∈ S_h`:
  `|Q_U(ρ_ℝ)| ≤ R_h(B)` and `‖Q_U‖_1 = |c.1| + |c.2| ≤ 2 |c.1| + R_h(B)`, where
  `R_h(B)` is `Rmaj`, the proof's rational majorant with `r_+ = 5/(2a)`,
  `z_+ = 2^14/a^10`, and `B` (`coordMax`) is the largest absolute integer
  coordinate of `U`.
* The Minkowski part is read at `a = 3` with an absolute constant `C` for the two
  `O(h)` terms, uniform in `η` and `h`. "With `p_h = 13h^2 + 80h` and
  `E_h(U) = (2^p_h U, c_1(U))`, Minkowski supplies a nonzero input" is read as the
  existence of a nonzero `U ∈ S_h` whose weighted vector `E_h(U)` has sup norm at
  most `2^((3862/275)h^2 + Ch)`: `2^p_h · coordMax U` and `|c_1(U)|` are both at
  most that bound. Here `c_1(U)` is the raw output functional of the proof,
  the leading coefficient `c.1 = D π(A_U)` of `Q_U`. "Whose output norm is at
  most" is the complete coefficient norm `‖Q_U‖_1 = |c.1| + |c.2|` (the proof's
  "full norm bound"). The bound on `E_h(U)` is included because without it the
  output bound alone would be met by any nonzero input with `Q_U = 0`; the
  proof's Minkowski vector satisfies it. The proof uses Minkowski's first
  theorem; any argument producing such an input proves the part.
* "Raw value-height surplus" is `K - log_2 ‖Q_U‖_1` (`Real.logb 2`), asserted at
  least `(997/1100)h^2 - Ch` when the output `Q_U` is nonzero (`c ≠ 0`).
* The closing sentence ("Nonzero output or integer escape is not asserted") is
  a scope remark and is not stated.
-/ -/
import Mathlib
import Collatz.G1Tower.L3663_ProportionalGapRationalImage.Statement

namespace Collatz.L3667

open Polynomial Collatz.L3663

/-- `m = 4h + 4`. -/
def mm (h : ℕ) : ℕ := 4 * h + 4

/-- The input `U = u_0 + u_1 v + u_2 v^2` with `u_j = ∑_i x(j, i) t^i`, from its sixty integer
coordinates. -/
noncomputable def uPoly (x : Fin 3 × Fin 20 → ℤ) : Fld[X] :=
  ∑ p : Fin 3 × Fin 20, C ((x p : Fld) * tt ^ (p.2 : ℕ)) * X ^ (p.1 : ℕ)

/-- The descent equation `π(A_U t^e) = π(t^e) π(A_U)`. -/
noncomputable def descentEq (a h : ℕ) (x : Fin 3 × Fin 20 → ℤ) (e : ℕ) : Prop :=
  proj (AU a h (mm h) (uPoly x) * tt ^ e) = proj (tt ^ e) * proj (AU a h (mm h) (uPoly x))

/-- The lattice `S_h`: the inputs satisfying the five descent equations `e = 3, 8, 11, 15, 16`. -/
noncomputable def Sh (a h : ℕ) : Set (Fin 3 × Fin 20 → ℤ) :=
  {x | ∀ e ∈ ({3, 8, 11, 15, 16} : Finset ℕ), descentEq a h x e}

/-- `d = ceil((234h^2 + 804h + 78)/20)`. -/
noncomputable def dd (h : ℕ) : ℕ := ⌈((234 * h ^ 2 + 804 * h + 78 : ℕ) : ℚ) / 20⌉₊

/-- `D = 2^d a^(28h+60)`. -/
noncomputable def DD (a h : ℕ) : ℕ := 2 ^ dd h * a ^ (28 * h + 60)

/-- `K = d + ceil((65h^2 + 890h + 622)/20)`. -/
noncomputable def KK (h : ℕ) : ℤ :=
  (dd h : ℤ) + ⌈((65 * h ^ 2 + 890 * h + 622 : ℕ) : ℚ) / 20⌉

/-- The form `Q_U(x) = c.1 x + c.2` with `c.1 = D π(A_U)`, `c.2 = -D π(C_U)`. -/
noncomputable def IsForm (a : ℕ) (η : ℤ) (h : ℕ) (x : Fin 3 × Fin 20 → ℤ) (c : ℤ × ℤ) : Prop :=
  (c.1 : ℚ) = DD a h * proj (AU a h (mm h) (uPoly x)) ∧
    (c.2 : ℚ) = -(DD a h : ℚ) * proj (CU a η h (mm h) (uPoly x))

/-- The real reset series `ρ_ℝ = η a^(-10) (∑_k π(Θ-terms) + b)`. -/
noncomputable def rhoR (a : ℕ) (η : ℤ) : ℝ :=
  (η : ℝ) / (a : ℝ) ^ 10 *
    (∑' k : ℕ, (((proj (thetaCoeff a 0 k) - bb a * proj (thetaCoeff a 1 k) : ℚ)) : ℝ) +
      (bb a : ℝ))

/-- The rational real-tail majorant `R_h(B)`. -/
noncomputable def Rmaj (a h : ℕ) (B : ℝ) : ℝ :=
  240 * (DD a h : ℝ) / (a : ℝ) ^ 10 * (1 + ((a : ℝ) / 2) ^ 10) * B * (9 / 4 : ℝ) ^ (2 * h) *
    ((5 / (2 * a) : ℝ) ^ (5 * (h * (h + 1) / 2)) * ((2 : ℝ) ^ 14 / (a : ℝ) ^ 10) ^ (3 * h + 3)) /
      (1 - (2 : ℝ) ^ 14 / (a : ℝ) ^ 10)

/-- The largest absolute coordinate of an input. -/
noncomputable def coordMax (x : Fin 3 × Fin 20 → ℤ) : ℝ :=
  Finset.univ.sup' ⟨(0, 0), Finset.mem_univ _⟩ (fun p => |(x p : ℝ)|)

/-- `p_h = 13h^2 + 80h`. -/
def pp (h : ℕ) : ℕ := 13 * h ^ 2 + 80 * h

/-- The full claim. -/
def statement : Prop :=
  (∀ a : ℕ, 3 ≤ a → Odd a → ∀ η : ℤ, (η = 1 ∨ η = -1) → ∀ h : ℕ, 1 ≤ h →
    ((Submodule.span ℤ (Sh a h) : Set (Fin 3 × Fin 20 → ℤ)) = Sh a h ∧
      (∀ (x : Fin 3 × Fin 20 → ℤ) (n : ℕ), 0 < n → n • x ∈ Sh a h → x ∈ Sh a h) ∧
      Module.finrank ℤ (Submodule.span ℤ (Sh a h)) = 55) ∧
    (∀ x ∈ Sh a h, ∃ c : ℤ × ℤ, IsForm a η h x c) ∧
    (∀ x ∈ Sh a h, ∀ c : ℤ × ℤ, IsForm a η h x c →
      ‖(c.1 : ℚ_[2]) * Collatz.L3650.rho a η + (c.2 : ℚ_[2])‖ ≤ (2 : ℝ) ^ (-(KK h))) ∧
    (Summable (fun k : ℕ => (((proj (thetaCoeff a 0 k) - bb a * proj (thetaCoeff a 1 k) : ℚ)) : ℝ)) ∧
      |rhoR a η| < 1) ∧
    (∀ x ∈ Sh a h, ∀ c : ℤ × ℤ, IsForm a η h x c →
      |(c.1 : ℝ) * rhoR a η + c.2| ≤ Rmaj a h (coordMax x) ∧
        |(c.1 : ℝ)| + |(c.2 : ℝ)| ≤ 2 * |(c.1 : ℝ)| + Rmaj a h (coordMax x))) ∧
  (∃ C : ℝ, ∀ η : ℤ, (η = 1 ∨ η = -1) → ∀ h : ℕ, 1 ≤ h →
    ∃ x ∈ Sh 3 h, x ≠ 0 ∧
      (2 : ℝ) ^ pp h * coordMax x ≤ (2 : ℝ) ^ ((3862 / 275 : ℝ) * h ^ 2 + C * h) ∧
      ∀ c : ℤ × ℤ, IsForm 3 η h x c →
        |(c.1 : ℝ)| ≤ (2 : ℝ) ^ ((3862 / 275 : ℝ) * h ^ 2 + C * h) ∧
        |(c.1 : ℝ)| + |(c.2 : ℝ)| ≤ (2 : ℝ) ^ ((3862 / 275 : ℝ) * h ^ 2 + C * h) ∧
        (c ≠ 0 →
          (997 / 1100 : ℝ) * h ^ 2 - C * h ≤
            (KK h : ℝ) - Real.logb 2 (|(c.1 : ℝ)| + |(c.2 : ℝ)|)))

end Collatz.L3667
