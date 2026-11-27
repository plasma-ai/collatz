/-
Collatz/G1Tower/L3200_NormalCutQuotientNorm/Statement.lean -- the
statement of claim L3200 (normal-cut quotient norm).

Wiki claim: wiki/theory/g1_tower/L3200_normal_cut_quotient_norm.
Statement field: Let f be a nonrational formal power series over Q in q. In the reduced two-row module
M_N={(P,B) in Q[q]^2: Pf-B=0 mod q^N}, with distinct leading
positions and row degrees summing to N, call a cut N=2n with n>=1
normal when both row degrees equal n. Normal cuts are cofinal. At each normal cut,
K={P in Q[q]: deg P<=n, [Pf]_k=0 for n<k<2n} has dimension two,
and pi(P)=3^n(P(2/3),P(2/3)+[Pf]_{<=n}(2/3)) is an isomorphism
onto Q^2. Put D(P)=sum_{i=0}^n 2^i 3^(n-i)|p_i|. For every
z in Q^2 the quotient norm h(z)=min_{pi(P)=z}D(P) equals D(P_z),
where P_z is the unique rational preimage. If f has integer
coefficients, z is a primitive integer pair, and L is any positive
integer clearing P_z, then LP_z is an integral kernel row,
pi(LP_z)=Lz, gcd(pi(LP_z))=L, and D(LP_z)/L=h(z).

Rendering notes:

* Formal power series over Q are `PowerSeries ℚ`, polynomials `ℚ[X]`
  (`X` is `q`); `f` is rational (`IsRational`) when `Q f = P` for
  polynomials `P, Q` with `Q ≠ 0`, and "nonrational" is `¬ IsRational f`.
* `M_N` is the set of pairs `m = (P, B)` with `q^N ∣ P f - B` in
  `ℚ⟦q⟧` (`InMod`). A row of `M_N` is such a pair; its degree is
  `rowDeg` (the larger of the two `natDegree`s, so it is read for nonzero
  rows) and its leading position `leadPos` is `1` when the first
  component has strictly larger degree and `2` otherwise (ties go to the
  second component; a different tie rule gives the same set of normal
  cuts, because rows of equal degree can be exchanged by row operations).
* A reduced basis (`IsReduced f N r s`) is a basis of `M_N` as a `ℚ[q]`-module
  (`IsBasis`: every element of `M_N` is `A • r + B • s`, every such
  combination lies in `M_N`, and `A • r + B • s = 0` forces `A = B = 0`)
  whose rows have distinct leading positions and degrees summing to `N`.
* A cut `N = 2n` is normal (`NormalCut f n`) when `M_(2n)` has a reduced
  basis whose two rows both have degree `n`. "Normal cuts are cofinal" is
  `∀ n₀, ∃ n, n₀ ≤ n ∧ 1 ≤ n ∧ NormalCut f n`; "at each normal cut" is
  `∀ n, 1 ≤ n → NormalCut f n → …`.
* `K` is `kernelK f n`, a `ℚ`-subspace of `ℚ[q]`; `[Pf]_k` is the
  coefficient of `q^k` in `P f`, and `[Pf]_{≤n}` is the truncation
  `PowerSeries.trunc (n+1) (P f)`, a polynomial. "Has dimension two" is
  `Module.finrank ℚ K = 2`.
* `π` is `piMap f n`, a `ℚ`-linear map `ℚ[q] → ℚ × ℚ`; "an isomorphism onto
  `Q^2`" is that its restriction to `K` is bijective onto `ℚ × ℚ`.
* `D` is `normD n`, valued in `ℚ`, with `p_i` the coefficient of `q^i`.
* The quotient norm `h(z) = min_{π(P)=z} D(P)` ranges over `P ∈ K`, since
  `π` is the map on `K`. "Equals `D(P_z)`" together with "the unique
  rational preimage" is: there is `P_z ∈ K` with `π P_z = z`, every `P ∈ K`
  with `π P = z` is `P_z`, and `D P_z` is the least element of the set
  `{D P : P ∈ K, π P = z}` (`IsLeast`). That least element is `h(z)`.
* "`f` has integer coefficients" is that every coefficient of `f` is the
  cast of an integer; a primitive integer pair is `z : ℤ × ℤ` with
  `Int.gcd z.1 z.2 = 1`, read in `ℚ × ℚ` through the cast; `L` is a natural
  number with `0 < L`; "`L` clears `P_z`" is that every coefficient of
  `L P_z` is the cast of an integer.
* "`L P_z` is an integral kernel row" is that `L P_z ∈ K` and that both
  components of its module row `(L P_z, [L P_z f]_{≤n})` have integer
  coefficients (`P_z` is any preimage of `z` in `K`; by the first part
  it is the unique one). `gcd(π(L P_z))` is the gcd of the two integer
  coordinates of `π(L P_z)`, which exist by the previous clause
  `π(L P_z) = L z`.
-/
import Mathlib

namespace Collatz.L3200

open Polynomial

/-- `f` is rational: `Q f = P` for polynomials `P, Q` with `Q ≠ 0`. -/
def IsRational (f : PowerSeries ℚ) : Prop :=
  ∃ P Q : ℚ[X], Q ≠ 0 ∧ (Q : PowerSeries ℚ) * f = (P : PowerSeries ℚ)

/-- `m = (P, B)` lies in `M_N`: `q^N ∣ P f - B`. -/
def InMod (f : PowerSeries ℚ) (N : ℕ) (m : ℚ[X] × ℚ[X]) : Prop :=
  (PowerSeries.X : PowerSeries ℚ) ^ N ∣ (m.1 : PowerSeries ℚ) * f - (m.2 : PowerSeries ℚ)

/-- `(r, s)` is a `ℚ[q]`-basis of `M_N`. -/
def IsBasis (f : PowerSeries ℚ) (N : ℕ) (r s : ℚ[X] × ℚ[X]) : Prop :=
  (∀ m : ℚ[X] × ℚ[X], InMod f N m ↔ ∃ A B : ℚ[X], m = A • r + B • s) ∧
    ∀ A B : ℚ[X], A • r + B • s = 0 → A = 0 ∧ B = 0

/-- The degree of a row. -/
def rowDeg (r : ℚ[X] × ℚ[X]) : ℕ := max r.1.natDegree r.2.natDegree

/-- The leading position of a row: `1` if the first component has larger
degree, `2` otherwise. -/
def leadPos (r : ℚ[X] × ℚ[X]) : ℕ := if r.2.degree < r.1.degree then 1 else 2

/-- `(r, s)` is a reduced basis of `M_N`: a basis with distinct leading
positions and row degrees summing to `N`. -/
def IsReduced (f : PowerSeries ℚ) (N : ℕ) (r s : ℚ[X] × ℚ[X]) : Prop :=
  IsBasis f N r s ∧ leadPos r ≠ leadPos s ∧ rowDeg r + rowDeg s = N

/-- The cut `N = 2n` is normal: `M_(2n)` has a reduced basis with both row
degrees equal to `n`. -/
def NormalCut (f : PowerSeries ℚ) (n : ℕ) : Prop :=
  ∃ r s : ℚ[X] × ℚ[X], IsReduced f (2 * n) r s ∧ rowDeg r = n ∧ rowDeg s = n

/-- `K = {P : deg P ≤ n, [Pf]_k = 0 for n < k < 2n}`. -/
noncomputable def kernelK (f : PowerSeries ℚ) (n : ℕ) : Submodule ℚ ℚ[X] where
  carrier := {P | P.natDegree ≤ n ∧
    ∀ k : ℕ, n < k → k < 2 * n → PowerSeries.coeff k ((P : PowerSeries ℚ) * f) = 0}
  zero_mem' := by simp
  add_mem' := by
    rintro P Q ⟨hP, hP'⟩ ⟨hQ, hQ'⟩
    refine ⟨(natDegree_add_le _ _).trans (max_le hP hQ), fun k hk1 hk2 => ?_⟩
    simp [add_mul, hP' k hk1 hk2, hQ' k hk1 hk2]
  smul_mem' := by
    rintro c P ⟨hP, hP'⟩
    refine ⟨(natDegree_smul_le c P).trans hP, fun k hk1 hk2 => ?_⟩
    have : ((c • P : ℚ[X]) : PowerSeries ℚ) * f = c • ((P : PowerSeries ℚ) * f) := by
      simp
    simp [hP' k hk1 hk2]

/-- `π(P) = 3^n (P(2/3), P(2/3) + [Pf]_{≤n}(2/3))`. -/
noncomputable def piMap (f : PowerSeries ℚ) (n : ℕ) : ℚ[X] →ₗ[ℚ] ℚ × ℚ where
  toFun P := (3 ^ n * P.eval (2 / 3),
    3 ^ n * (P.eval (2 / 3) + (PowerSeries.trunc (n + 1) ((P : PowerSeries ℚ) * f)).eval (2 / 3)))
  map_add' P Q := by
    simp only [Polynomial.eval_add, Polynomial.coe_add, add_mul, map_add, Prod.mk_add_mk]
    ext <;> ring
  map_smul' c P := by
    have : ((c • P : ℚ[X]) : PowerSeries ℚ) * f = c • ((P : PowerSeries ℚ) * f) := by
      simp
    simp only [this, Polynomial.eval_smul, map_smul, smul_eq_mul, RingHom.id_apply, Prod.smul_mk]
    ext <;> simp <;> ring

/-- `D(P) = ∑_{i=0}^n 2^i 3^(n-i) |p_i|`. -/
noncomputable def normD (n : ℕ) (P : ℚ[X]) : ℚ :=
  ∑ i ∈ Finset.range (n + 1), 2 ^ i * 3 ^ (n - i) * |P.coeff i|

/-- The statement of claim L3200. -/
def statement : Prop :=
  ∀ f : PowerSeries ℚ, ¬ IsRational f →
    (∀ n₀ : ℕ, ∃ n : ℕ, n₀ ≤ n ∧ 1 ≤ n ∧ NormalCut f n) ∧
    ∀ n : ℕ, 1 ≤ n → NormalCut f n →
      (Module.finrank ℚ (kernelK f n) = 2 ∧
        Function.Bijective ((piMap f n).domRestrict (kernelK f n)) ∧
        (∀ z : ℚ × ℚ, ∃ Pz : ℚ[X], Pz ∈ kernelK f n ∧ piMap f n Pz = z ∧
          (∀ P : ℚ[X], P ∈ kernelK f n → piMap f n P = z → P = Pz) ∧
          IsLeast {r : ℚ | ∃ P : ℚ[X], P ∈ kernelK f n ∧ piMap f n P = z ∧ normD n P = r}
            (normD n Pz))) ∧
      ((∀ k : ℕ, ∃ m : ℤ, PowerSeries.coeff k f = (m : ℚ)) →
        ∀ z : ℤ × ℤ, Int.gcd z.1 z.2 = 1 →
        ∀ Pz : ℚ[X], Pz ∈ kernelK f n → piMap f n Pz = ((z.1 : ℚ), (z.2 : ℚ)) →
        ∀ L : ℕ, 0 < L → (∀ i : ℕ, ∃ m : ℤ, (L : ℚ) * Pz.coeff i = (m : ℚ)) →
          C (L : ℚ) * Pz ∈ kernelK f n ∧
          (∀ i : ℕ, ∃ m : ℤ, (C (L : ℚ) * Pz).coeff i = (m : ℚ)) ∧
          (∀ i : ℕ, ∃ m : ℤ,
            (PowerSeries.trunc (n + 1) (((C (L : ℚ) * Pz : ℚ[X]) : PowerSeries ℚ) * f)).coeff i = (m : ℚ)) ∧
          piMap f n (C (L : ℚ) * Pz) = (((L * z.1 : ℤ) : ℚ), ((L * z.2 : ℤ) : ℚ)) ∧
          (∃ w : ℤ × ℤ, piMap f n (C (L : ℚ) * Pz) = ((w.1 : ℚ), (w.2 : ℚ)) ∧
            Int.gcd w.1 w.2 = L) ∧
          IsLeast {r : ℚ | ∃ P : ℚ[X], P ∈ kernelK f n ∧ piMap f n P = ((z.1 : ℚ), (z.2 : ℚ)) ∧
              normD n P = r}
            (normD n (C (L : ℚ) * Pz) / L))

end Collatz.L3200
