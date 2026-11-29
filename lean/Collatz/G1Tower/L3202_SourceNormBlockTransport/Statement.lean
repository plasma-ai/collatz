/-
Collatz/G1Tower/L3202_SourceNormBlockTransport/Statement.lean -- the
statement of claim L3202 (source norm block transport).

Wiki claim: wiki/theory/g1_tower/L3202_source_norm_block_transport.
Statement field: At two normal carry cuts N=2n and N'=2m, let h_j be the full
rational coefficient norm of L3200 in original-x coordinates.
Choose H_j>=1 and rho_j in Z/2^{H_j}Z, set Q_j=2^{H_j}
and
let B_j have rows (1,0) and (-rho_j,Q_j), and choose U_j in GL_2(Z) whose first
row is (1,0) modulo 2. Put g_j(w)=h_j(B_j U_j w)/Q_j.
Let sigma_2(g) be the minimum of max(g(u),g(v)) over independent
primitive integer u,v with odd first coordinate, and G_j=1/sigma_2(g_j).
Then C_{n,m}=max_{w!=0}g_m(w)/g_n(w) satisfies G_m>=G_n/C_{n,m}.
These constants are submultiplicative across any three cuts.
If g_j(w)=||T_j w||_1, C_{n,m} is the maximum ratio on the
directions (t_2,-t_1) for nonzero rows t of T_n.
If T_m has d rows and d T_m^t T_m <= 2^{-2k} T_n^t T_n in
positive-semidefinite order, then C_{n,m}<=2^{-k}.
Clearing the unique rational lift of any transported primitive
image z by L gives full image gcd L and primitive cost h_j(z).

Rendering notes:

* The series `f` is any nonrational `PowerSeries ℚ` (the vocabulary of
  L3200, imported as `Collatz.L3200`); "normal carry cuts" are the
  normal cuts `N = 2n`, `N' = 2m` of L3200 (`NormalCut f n` with
  `1 ≤ n`), for arbitrary `n` and `m` (they may coincide, and no order
  between them is assumed). The three cuts of the submultiplicativity
  clause are three such cuts of the same `f`.
* `h_j` is `hNorm f n`: the quotient norm of L3200,
  `h(z) = min {D(P) : P ∈ K, π(P) = z}` for `z ∈ ℚ²`, written as the
  infimum in `ℝ` of that set (L3200 proves the set has a least element,
  `D(P_z)`). "Original-x coordinates" are the coordinates of `π`
  itself, so nothing further is applied.
* A chart datum (`Chart`) is `H ≥ 1`, an integer `ρ` representing the
  residue (every integer representative is allowed, so every choice of
  `ρ` in `ℤ/2^Hℤ` is covered), and an integer matrix `U` of unit
  determinant (so `U ∈ GL₂(ℤ)`) whose first row is `(1,0)` modulo `2`.
  `Chart.B` is the integer matrix with rows `(1,0)` and `(-ρ, 2^H)`, and
  `Q = 2^H`. Each cut carries its own chart.
* `g_j` is `gNorm f n c : ℚ × ℚ → ℝ`, `w ↦ h(B U w) / 2^H`, with `B U w`
  the product of the integer matrix `B * U` with the rational vector
  `w` (`applyZ`). Vectors `w` are rational: `g_j` is defined on the
  rational vectors where `h_j` is.
* "Independent primitive integer `u, v` with odd first coordinate"
  (`Admissible`, `Indep`): `Int.gcd u.1 u.2 = 1`, `u.1 % 2 = 1`, and the
  determinant `u.1 v.2 - u.2 v.1` is nonzero; `u, v` are evaluated as
  rational vectors. `σ₂ g` is the infimum `sigma2 g` of the set
  `sigmaSet g` of the values `max (g u) (g v)`, and the statement also
  records that this set has a least element (`IsLeast`), so that the
  infimum is the minimum. `G = 1 / σ₂` (`gain`).
* `C_{n,m}` is `cConst (g_n) (g_m)`, the supremum of `g_m w / g_n w` over
  nonzero rational `w`; the statement records that the supremum is a
  maximum (`IsGreatest`). The gain inequality is
  `gain g_m ≥ gain g_n / C_{n,m}`. Submultiplicativity across cuts
  `n, m, p` is `C_{n,p} ≤ C_{n,m} C_{m,p}`.
* "`g_j(w) = ||T_j w||_1`" is `∀ w : ℚ × ℚ, g_j w = l1 T_j (w.1, w.2)`
  for a real matrix `T_j : Matrix (Fin d_j) (Fin 2) ℝ` (`l1` is the sum
  of the absolute values of the entries of `T_j w`); the number of rows
  of `T_n` and `T_m` is arbitrary in the maximum-ratio clause. The
  clause says that `C_{n,m}` is the greatest of the ratios
  `l1 T_m w_t / l1 T_n w_t` at the directions `w_t = (t_2, -t_1)` over
  the nonzero rows `t = (t_1, t_2)` of `T_n` (rows `T_n i`, repeated
  rows allowed).
* The positive-semidefinite clause takes `T_n` and `T_m` with the same
  number `d` of rows, `k : ℤ`, and the hypothesis that
  `2^{-2k} T_nᵀ T_n - d T_mᵀ T_m` is positive semidefinite
  (`Matrix.PosSemidef`); the conclusion is `C_{n,m} ≤ 2^{-k}`.
* The final clause is stated for every normal cut `n` (the cost is
  `h_j(z)`), under the integrality hypothesis of L3200 on `f`: for every
  primitive integer pair `z` there is a unique lift `P_z ∈ K` with
  `π(P_z) = z`, and for every positive integer `L` clearing it (every
  coefficient of `L P_z` an integer) the row `L P_z` is an integral
  kernel row (it lies in `K` and both components of its module row
  `(L P_z, [L P_z f]_{≤n})` have integer coefficients), `π(L P_z) = L z`,
  the gcd of the two integer coordinates of `π(L P_z)` is `L`, and
  `D(L P_z) / L = h(z)`. This covers the transported primitive images
  `B_j U_j w` of admissible `w`, which are among the primitive integer
  pairs `z`.
-/
import Mathlib
import Collatz.G1Tower.L3200_NormalCutQuotientNorm.Statement

namespace Collatz.L3202

open Polynomial

/-- The full rational coefficient norm `h_n` of L3200: the infimum of the
costs `D(P)` of the kernel polynomials `P ∈ K` with `π(P) = z`. -/
noncomputable def hNorm (f : PowerSeries ℚ) (n : ℕ) (z : ℚ × ℚ) : ℝ :=
  sInf {r : ℝ | ∃ P : ℚ[X], P ∈ L3200.kernelK f n ∧ L3200.piMap f n P = z ∧
    ((L3200.normD n P : ℚ) : ℝ) = r}

/-- A chart datum: `H ≥ 1`, an integer representative `ρ` of a residue
modulo `2^H`, and `U ∈ GL₂(ℤ)` with first row `(1,0)` modulo `2`. -/
structure Chart where
  H : ℕ
  one_le_H : 1 ≤ H
  ρ : ℤ
  U : Matrix (Fin 2) (Fin 2) ℤ
  det_unit : IsUnit U.det
  first_row : U 0 0 % 2 = 1 ∧ U 0 1 % 2 = 0

/-- The matrix `B` with rows `(1,0)` and `(-ρ, Q)`, `Q = 2^H`. -/
def Chart.B (c : Chart) : Matrix (Fin 2) (Fin 2) ℤ :=
  !![1, 0; -c.ρ, 2 ^ c.H]

/-- The product of an integer matrix with a rational vector. -/
def applyZ (M : Matrix (Fin 2) (Fin 2) ℤ) (w : ℚ × ℚ) : ℚ × ℚ :=
  ((M 0 0 : ℚ) * w.1 + (M 0 1 : ℚ) * w.2, (M 1 0 : ℚ) * w.1 + (M 1 1 : ℚ) * w.2)

/-- `g(w) = h(B U w) / Q`. -/
noncomputable def gNorm (f : PowerSeries ℚ) (n : ℕ) (c : Chart) (w : ℚ × ℚ) : ℝ :=
  hNorm f n (applyZ (c.B * c.U) w) / 2 ^ c.H

/-- A primitive integer vector with odd first coordinate. -/
def Admissible (u : ℤ × ℤ) : Prop :=
  Int.gcd u.1 u.2 = 1 ∧ u.1 % 2 = 1

/-- Two integer vectors are linearly independent. -/
def Indep (u v : ℤ × ℤ) : Prop :=
  u.1 * v.2 - u.2 * v.1 ≠ 0

/-- The values `max (g u) (g v)` over independent admissible `u, v`. -/
def sigmaSet (g : ℚ × ℚ → ℝ) : Set ℝ :=
  {r | ∃ u v : ℤ × ℤ, Admissible u ∧ Admissible v ∧ Indep u v ∧
    r = max (g ((u.1 : ℚ), (u.2 : ℚ))) (g ((v.1 : ℚ), (v.2 : ℚ)))}

/-- `σ₂(g)`. -/
noncomputable def sigma2 (g : ℚ × ℚ → ℝ) : ℝ :=
  sInf (sigmaSet g)

/-- `G = 1 / σ₂(g)`. -/
noncomputable def gain (g : ℚ × ℚ → ℝ) : ℝ :=
  1 / sigma2 g

/-- The ratios `g_m(w) / g_n(w)` over nonzero rational `w`. -/
def ratioSet (gn gm : ℚ × ℚ → ℝ) : Set ℝ :=
  {r | ∃ w : ℚ × ℚ, w ≠ 0 ∧ r = gm w / gn w}

/-- `C_{n,m} = max_{w ≠ 0} g_m(w) / g_n(w)`. -/
noncomputable def cConst (gn gm : ℚ × ℚ → ℝ) : ℝ :=
  sSup (ratioSet gn gm)

/-- `‖T w‖₁` for a real matrix with `d` rows and two columns. -/
noncomputable def l1 {d : ℕ} (T : Matrix (Fin d) (Fin 2) ℝ) (w : ℝ × ℝ) : ℝ :=
  ∑ i, |T i 0 * w.1 + T i 1 * w.2|

/-- The statement of claim L3202. -/
def statement : Prop :=
  ∀ f : PowerSeries ℚ, ¬ L3200.IsRational f →
    (∀ n : ℕ, 1 ≤ n → L3200.NormalCut f n → ∀ c : Chart,
      IsLeast (sigmaSet (gNorm f n c)) (sigma2 (gNorm f n c))) ∧
    (∀ n m : ℕ, 1 ≤ n → 1 ≤ m → L3200.NormalCut f n → L3200.NormalCut f m →
      ∀ cn cm : Chart,
        IsGreatest (ratioSet (gNorm f n cn) (gNorm f m cm))
          (cConst (gNorm f n cn) (gNorm f m cm)) ∧
        gain (gNorm f m cm) ≥ gain (gNorm f n cn) / cConst (gNorm f n cn) (gNorm f m cm)) ∧
    (∀ n m p : ℕ, 1 ≤ n → 1 ≤ m → 1 ≤ p →
      L3200.NormalCut f n → L3200.NormalCut f m → L3200.NormalCut f p →
      ∀ cn cm cp : Chart,
        cConst (gNorm f n cn) (gNorm f p cp) ≤
          cConst (gNorm f n cn) (gNorm f m cm) * cConst (gNorm f m cm) (gNorm f p cp)) ∧
    (∀ n m : ℕ, 1 ≤ n → 1 ≤ m → L3200.NormalCut f n → L3200.NormalCut f m →
      ∀ cn cm : Chart,
        (∀ (dn dm : ℕ) (Tn : Matrix (Fin dn) (Fin 2) ℝ) (Tm : Matrix (Fin dm) (Fin 2) ℝ),
          (∀ w : ℚ × ℚ, gNorm f n cn w = l1 Tn ((w.1 : ℝ), (w.2 : ℝ))) →
          (∀ w : ℚ × ℚ, gNorm f m cm w = l1 Tm ((w.1 : ℝ), (w.2 : ℝ))) →
          IsGreatest
            {r : ℝ | ∃ i : Fin dn, Tn i ≠ 0 ∧
              r = l1 Tm (Tn i 1, -Tn i 0) / l1 Tn (Tn i 1, -Tn i 0)}
            (cConst (gNorm f n cn) (gNorm f m cm))) ∧
        (∀ (d : ℕ) (k : ℤ) (Tn Tm : Matrix (Fin d) (Fin 2) ℝ),
          (∀ w : ℚ × ℚ, gNorm f n cn w = l1 Tn ((w.1 : ℝ), (w.2 : ℝ))) →
          (∀ w : ℚ × ℚ, gNorm f m cm w = l1 Tm ((w.1 : ℝ), (w.2 : ℝ))) →
          ((2 : ℝ) ^ (-2 * k) • (Tn.transpose * Tn) - (d : ℝ) • (Tm.transpose * Tm)).PosSemidef →
          cConst (gNorm f n cn) (gNorm f m cm) ≤ (2 : ℝ) ^ (-k))) ∧
    (∀ n : ℕ, 1 ≤ n → L3200.NormalCut f n →
      (∀ k : ℕ, ∃ m : ℤ, PowerSeries.coeff k f = (m : ℚ)) →
      ∀ z : ℤ × ℤ, Int.gcd z.1 z.2 = 1 →
        ∃ Pz : ℚ[X], Pz ∈ L3200.kernelK f n ∧
          L3200.piMap f n Pz = ((z.1 : ℚ), (z.2 : ℚ)) ∧
          (∀ P : ℚ[X], P ∈ L3200.kernelK f n →
            L3200.piMap f n P = ((z.1 : ℚ), (z.2 : ℚ)) → P = Pz) ∧
          ∀ L : ℕ, 0 < L → (∀ i : ℕ, ∃ m : ℤ, (L : ℚ) * Pz.coeff i = (m : ℚ)) →
            C (L : ℚ) * Pz ∈ L3200.kernelK f n ∧
            (∀ i : ℕ, ∃ m : ℤ, (C (L : ℚ) * Pz).coeff i = (m : ℚ)) ∧
            (∀ i : ℕ, ∃ m : ℤ, (PowerSeries.trunc (n + 1)
              (((C (L : ℚ) * Pz : ℚ[X]) : PowerSeries ℚ) * f)).coeff i = (m : ℚ)) ∧
            L3200.piMap f n (C (L : ℚ) * Pz) = (((L * z.1 : ℤ) : ℚ), ((L * z.2 : ℤ) : ℚ)) ∧
            (∃ w : ℤ × ℤ, L3200.piMap f n (C (L : ℚ) * Pz) = ((w.1 : ℚ), (w.2 : ℚ)) ∧
              Int.gcd w.1 w.2 = L) ∧
            hNorm f n ((z.1 : ℚ), (z.2 : ℚ)) = ((L3200.normD n (C (L : ℚ) * Pz) / L : ℚ) : ℝ))

end Collatz.L3202
