/-
Collatz/G1Tower/L11745_OneFlipPartnerDefect/Statement.lean -- the
statement of claim L11745 (one-flip partner defect).

Wiki claim: wiki/theory/g1_tower/L11745_one_flip_partner_defect.
Statement field: For the central one-flip source of L11743, use h=c+2k+21,
 rho=T-h and R_k=4k+42. In Z[X]/(X^T-1), with star(X)=X^(-1),
 G G^*=T+1+K, where K=4-Phi-2s_c(X^(-c)G_0+X^c G_0^*)
 and Phi=sum_(i=0)^(T-1)X^i. The complete pair lattice satisfies
 log2 covol(K_h)<=1+rho log2(2^(k-1)+1)
 +(R_k/2)log2(1+(h+1)^2), whose quotient by R_k is (T/8)(1+o(1)).
 For Q in K_h's Q-coordinate lattice, let Y=GQ mod (X^T-1)
 and T_h(Q)=rev_(h-1)Y. Then G T_h(Q)=(T+1+K)X^(-1)rev_h Q
 in the cyclic ring, including the forbidden term (T+1)q_h X^(T-1).
 If g=h-e and 0<=j<=e, X^j T_g(Q)=T_h(X^(e-j)Q).
 For the retained trace realization at T=255, the forbidden-row map
 Q -> [G T_h(Q)/2]_[h,T-1] has rank 58 on the complete rank-58
 contact kernel. Its rational partner image has zero intersection with
 the Q-coordinate contact space.

Rendering notes:

* The central one-flip source of L11743 is `L10758.G (2 * k) α` for
  `k >= 3` and `α` generating `F_(2^(2k))^*` (`GaloisField 2 (2 * k)`):
  `G = sum_(i<T) epsilon_i X^i` with `epsilon_i = (-1)^(Tr(alpha^i)+1_(i=c))`
  and `s_i = (-1)^(Tr(alpha^i))` (`sgn`). `T = 4^k - 1` is `T k`
  (`= 2^(2k) - 1`), `c = (T-1)/2` is `c k`, `h = c+2k+21` is `h k`,
  `rho = T - h` is `rho k` and `R_k = 4k+42` is `Rk k`.
* "In Z[X]/(X^T-1)" is the quotient ring `CycRing k` and `P` is
  carried as `Ideal.Quotient.mk _ P`; `X^(-1)` is `X^(T-1)` (`xinv k`)
  and `star` is `P ↦ P(X^(-1))` (`starC`, `aeval` at `xinv k`);
  `G_0 = sum s_i X^i` is `G0`, `Phi` is `Phi`, and `K` is `Kcor`.
  `T+1` is the natural number `T k + 1` cast into the ring. The
  autocorrelation identity is `corrIdentity`.
* `K_h` is the integer pair lattice `pairModule`: coefficient vectors
  `(Q, R)` (the polynomials `pairQ v`, `pairR v`, `deg Q <= h`,
  `deg R < h`) with `X^T | Q G - R`; its coordinates are the
  coefficients of `Q` and of `R` (the Euclidean norm of every
  coefficient of both). Its covolume is `sqrt (gramDet b)` for any
  `Z`-basis `b`, the square root of the Gram determinant of the basis
  rows, so that the claim is stated for every basis; `covolPart` also
  records that the lattice rank is `R_k`.
  The bound is `covolBound k`. "Whose quotient by `R_k` is
  `(T/8)(1+o(1))`" is `covolAsymptotic`: the ratio of `covolBound k / R_k`
  to `T k / 8` tends to `1` as `k -> infinity`.
* "Q in K_h's Q-coordinate lattice" is `q ∈ L10758.contactModule (2 * k) α n`
  with `n = h` (the coefficient vectors of the integer contact
  kernel, `Q = qpoly n q`). `Y = G Q mod (X^T-1)` is `Yc` (a representative
  of degree `< T`, by `modByMonic`) and `rev_d Y = sum_(i<=d) Y_(d-i) X^i`
  is `revPoly d`; `T_g(Q) = rev_(g-1) Y` is `Tmap k α g Q`, for `g >= 1`.
  `rev_h Q` is `revPoly h Q`. The partner identity `partnerIdentity` is
  the identity in `CycRing k` (the wrapped term `(T+1) q_h X^(T-1)` is the
  `i = 0` term of `X^(-1) rev_h Q` multiplied by `T+1`, which the ring
  identity includes).
* The window identity `windowIdentity` takes `g = h - e` with `e < h` (so
  that `g >= 1` and `T_g` is defined), `0 <= j <= e`, and `Q` in the
  Q-coordinate contact lattice of grade `g`; the identity is an equality
  of polynomials in `Z[X]`.
* The retained trace realization at `T = 255` is the field
  `F_2[x]/(x^8+x^4+x^3+x^2+1)` (bit mask `0x11D`) with `alpha = x`,
  built by explicit bit arithmetic (`gfMul`, `gfTrace`, `signBit`),
  `epsilon` (`eps255`) flips the sign at `c = 127`. With `h = 156`
  the contact matrix `contact255` has rows `i = h..T-1` and columns
  `j = 0..h`, entries `epsilon_(i-j)`; the Q-coordinate contact space is
  its kernel over `Q` (spanned by the integer kernel `K_h`). The
  partner `T_h(Q)/2` (`partner255`, an `h+1 = 157` coordinate vector
  of degree `< h`) is the reversal of the cyclic product `G Q`, halved
  in `Q`; the forbidden-row map is `Q -> [G T_h(Q)/2]_[h,T-1]`
  (`forbidden255`, cyclic product, rows `i = h..T-1`). `finite255`
  states: the contact kernel has rank 58, the forbidden-row map has
  rank 58 on it (the dimension of the image), and the span of the
  partner images `partner255 '' kernel` meets the kernel only in `0`.
-/
import Mathlib
import Collatz.G1Tower.L10758_OneFlipContactBorder.Statement

namespace Collatz.L11745

open Polynomial Filter

/-- `T = 4^k - 1 = 2^(2k) - 1`. -/
def T (k : ℕ) : ℕ := L10758.T (2 * k)

/-- `c = (T-1)/2`. -/
def c (k : ℕ) : ℕ := L10758.c (2 * k)

/-- `h = c + 2k + 21`. -/
def h (k : ℕ) : ℕ := c k + 2 * k + 21

/-- `rho = T - h`. -/
def rho (k : ℕ) : ℕ := T k - h k

/-- `R_k = 4k + 42`. -/
def Rk (k : ℕ) : ℕ := 4 * k + 42

/-- `s_i = (-1)^(Tr(alpha^i))`. -/
noncomputable def sgn (k : ℕ) (α : GaloisField 2 (2 * k)) (i : ℕ) : ℤ :=
  (-1) ^ (Algebra.trace (ZMod 2) (GaloisField 2 (2 * k)) (α ^ i)).val

/-- `G_0 = sum_(i<T) s_i X^i`. -/
noncomputable def G0 (k : ℕ) (α : GaloisField 2 (2 * k)) : ℤ[X] :=
  ∑ i ∈ Finset.range (T k), C (sgn k α i) * X ^ i

/-- The cyclic ring `Z[X]/(X^T - 1)`. -/
abbrev CycRing (k : ℕ) : Type := ℤ[X] ⧸ Ideal.span {(X ^ T k - 1 : ℤ[X])}

/-- `X^(-1) = X^(T-1)` in the cyclic ring. -/
noncomputable def xinv (k : ℕ) : CycRing k := (Ideal.Quotient.mk _ X) ^ (T k - 1)

/-- `star P = P(X^(-1))` in the cyclic ring. -/
noncomputable def starC (k : ℕ) (P : ℤ[X]) : CycRing k := aeval (xinv k) P

/-- `Phi = sum_(i<T) X^i`. -/
noncomputable def Phi (k : ℕ) : CycRing k :=
  Ideal.Quotient.mk _ (∑ i ∈ Finset.range (T k), (X : ℤ[X]) ^ i)

/-- `K = 4 - Phi - 2 s_c (X^(-c) G_0 + X^c G_0^*)`. -/
noncomputable def Kcor (k : ℕ) (α : GaloisField 2 (2 * k)) : CycRing k :=
  4 - Phi k - 2 * ((sgn k α (c k) : ℤ) : CycRing k) *
    (xinv k ^ c k * Ideal.Quotient.mk _ (G0 k α) +
      (Ideal.Quotient.mk _ X) ^ c k * starC k (G0 k α))

/-- `G G^* = T + 1 + K` in `Z[X]/(X^T-1)`. -/
noncomputable def corrIdentity (k : ℕ) (α : GaloisField 2 (2 * k)) : Prop :=
  Ideal.Quotient.mk _ (L10758.G (2 * k) α) * starC k (L10758.G (2 * k) α) =
    ((T k + 1 : ℕ) : CycRing k) + Kcor k α

/-- The pair polynomial `Q` of a coefficient vector. -/
noncomputable def pairQ (k : ℕ) (v : Fin (h k + 1) ⊕ Fin (h k) → ℤ) : ℤ[X] :=
  ∑ j : Fin (h k + 1), C (v (Sum.inl j)) * X ^ (j : ℕ)

/-- The pair polynomial `R` of a coefficient vector. -/
noncomputable def pairR (k : ℕ) (v : Fin (h k + 1) ⊕ Fin (h k) → ℤ) : ℤ[X] :=
  ∑ i : Fin (h k), C (v (Sum.inr i)) * X ^ (i : ℕ)

/-- The complete integer pair lattice `K_h`: pairs `(Q, R)`, `deg Q <= h`,
`deg R < h`, with `X^T | Q G - R`. -/
noncomputable def pairModule (k : ℕ) (α : GaloisField 2 (2 * k)) :
    Submodule ℤ (Fin (h k + 1) ⊕ Fin (h k) → ℤ) where
  carrier := {v | (X ^ T k : ℤ[X]) ∣ pairQ k v * L10758.G (2 * k) α - pairR k v}
  zero_mem' := by simp [pairQ, pairR]
  add_mem' := by
    intro v w hv hw
    have : pairQ k (v + w) * L10758.G (2 * k) α - pairR k (v + w)
        = (pairQ k v * L10758.G (2 * k) α - pairR k v) +
          (pairQ k w * L10758.G (2 * k) α - pairR k w) := by
      simp only [pairQ, pairR, Pi.add_apply, C_add, add_mul, Finset.sum_add_distrib]; ring
    change (X ^ T k : ℤ[X]) ∣ _ at hv hw ⊢
    rw [this]
    exact dvd_add hv hw
  smul_mem' := by
    intro a v hv
    have : pairQ k (a • v) * L10758.G (2 * k) α - pairR k (a • v)
        = C a * (pairQ k v * L10758.G (2 * k) α - pairR k v) := by
      simp only [pairQ, pairR, Pi.smul_apply, smul_eq_mul, C_mul, Finset.mul_sum, mul_sub,
        Finset.sum_mul]
      congr 1 <;> refine Finset.sum_congr rfl fun i _ => by ring
    change (X ^ T k : ℤ[X]) ∣ _ at hv ⊢
    rw [this]
    exact Dvd.dvd.mul_left hv _

/-- The Gram determinant of the rows of an integer family. -/
noncomputable def gramDet {ι : Type} [Fintype ι] {m : ℕ} (b : Fin m → ι → ℤ) : ℝ :=
  Matrix.det (Matrix.of fun i j : Fin m => ∑ t, (b i t : ℝ) * (b j t : ℝ))

/-- The bound `1 + rho log2(2^(k-1)+1) + (R_k/2) log2(1+(h+1)^2)`. -/
noncomputable def covolBound (k : ℕ) : ℝ :=
  1 + (rho k : ℝ) * Real.logb 2 ((2 : ℝ) ^ (k - 1) + 1) +
    (Rk k : ℝ) / 2 * Real.logb 2 (1 + ((h k : ℝ) + 1) ^ 2)

/-- The complete pair lattice has rank `R_k` and, for every basis, covolume
(the square root of the Gram determinant) at most `2^(covolBound k)`. -/
noncomputable def covolPart (k : ℕ) (α : GaloisField 2 (2 * k)) : Prop :=
  Module.finrank ℤ (pairModule k α) = Rk k ∧
    ∀ b : Module.Basis (Fin (Rk k)) ℤ (pairModule k α),
      Real.logb 2 (Real.sqrt (gramDet fun i => ((b i : pairModule k α) :
        Fin (h k + 1) ⊕ Fin (h k) → ℤ))) ≤ covolBound k

/-- The quotient of the bound by `R_k` is `(T/8)(1+o(1))`. -/
def covolAsymptotic : Prop :=
  Tendsto (fun k : ℕ => covolBound k / (Rk k : ℝ) / ((T k : ℝ) / 8)) atTop (nhds 1)

/-- `Y = G Q mod (X^T - 1)`, the representative of degree `< T`. -/
noncomputable def Yc (k : ℕ) (α : GaloisField 2 (2 * k)) (Q : ℤ[X]) : ℤ[X] :=
  (Q * L10758.G (2 * k) α) %ₘ (X ^ T k - 1)

/-- `rev_d P = sum_(i<=d) P_(d-i) X^i`. -/
noncomputable def revPoly (d : ℕ) (P : ℤ[X]) : ℤ[X] :=
  ∑ i ∈ Finset.range (d + 1), C (P.coeff (d - i)) * X ^ i

/-- `T_g(Q) = rev_(g-1) Y`. -/
noncomputable def Tmap (k : ℕ) (α : GaloisField 2 (2 * k)) (g : ℕ) (Q : ℤ[X]) : ℤ[X] :=
  revPoly (g - 1) (Yc k α Q)

/-- `G T_h(Q) = (T+1+K) X^(-1) rev_h Q` in the cyclic ring, for `Q` in the
Q-coordinate contact lattice. -/
noncomputable def partnerIdentity (k : ℕ) (α : GaloisField 2 (2 * k)) : Prop :=
  ∀ q ∈ L10758.contactModule (2 * k) α (h k),
    Ideal.Quotient.mk _ (L10758.G (2 * k) α *
        Tmap k α (h k) (L10758.qpoly (h k) q)) =
      (((T k + 1 : ℕ) : CycRing k) + Kcor k α) * xinv k *
        Ideal.Quotient.mk _ (revPoly (h k) (L10758.qpoly (h k) q))

/-- `X^j T_g(Q) = T_h(X^(e-j) Q)` for `g = h - e`, `0 <= j <= e`. -/
noncomputable def windowIdentity (k : ℕ) (α : GaloisField 2 (2 * k)) : Prop :=
  ∀ e : ℕ, e < h k → ∀ j : ℕ, j ≤ e →
    ∀ q ∈ L10758.contactModule (2 * k) α (h k - e),
      (X : ℤ[X]) ^ j * Tmap k α (h k - e) (L10758.qpoly (h k - e) q) =
        Tmap k α (h k) (X ^ (e - j) * L10758.qpoly (h k - e) q)

/-- Multiplication by `x` in `F_2[x]/(x^8+x^4+x^3+x^2+1)`, on bit masks. -/
def gfXtimes (a : ℕ) : ℕ := if 128 ≤ a then (2 * a) ^^^ 0x11D else 2 * a

/-- Multiplication in `F_2[x]/(x^8+x^4+x^3+x^2+1)` on bit masks. -/
def gfMulAux : ℕ → ℕ → ℕ → ℕ → ℕ
  | 0, acc, _, _ => acc
  | n + 1, acc, a, b => gfMulAux n (if b % 2 = 1 then acc ^^^ a else acc) (gfXtimes a) (b / 2)

/-- Multiplication in `F_2[x]/(x^8+x^4+x^3+x^2+1)`. -/
def gfMul (a b : ℕ) : ℕ := gfMulAux 8 0 a b

/-- The field trace `y + y^2 + ... + y^(2^7)` of a bit mask (`0` or `1`). -/
def gfTrace (y : ℕ) : ℕ :=
  (List.range 8).foldl (fun (p : ℕ × ℕ) _ => (p.1 ^^^ p.2, gfMul p.2 p.2)) (0, y) |>.1

/-- `alpha^i`, with `alpha = x`, as a bit mask. -/
def gfPowX (i : ℕ) : ℕ := gfXtimes^[i] 1

/-- `s_i = (-1)^(Tr(alpha^i))` for the retained realization. -/
def signBit (i : ℕ) : ℤ := 1 - 2 * (gfTrace (gfPowX i) : ℤ)

/-- `epsilon_j` for the retained realization at `T = 255`: the sign
sequence with the sign at `c = 127` flipped. -/
def eps255 (j : ℕ) : ℤ := if j % 255 = 127 then - signBit (j % 255) else signBit (j % 255)

/-- The contact matrix at `T = 255`, `h = 156`: rows `i = 156..254`,
columns `j = 0..156`, entries `epsilon_(i-j)`. -/
def contact255 : Matrix (Fin 99) (Fin 157) ℚ :=
  Matrix.of fun a j => (eps255 (156 + a - j) : ℚ)

/-- The partner `T_h(Q)/2` as a linear map on the `157` coordinates of `Q`:
the reversal of the cyclic product `G Q` (coefficients `0..h-1`), halved. -/
def partner255 : Matrix (Fin 157) (Fin 157) ℚ :=
  Matrix.of fun i j => if (i : ℕ) < 156 then (1 / 2 : ℚ) * eps255 (155 - i + 255 - j) else 0

/-- The forbidden-row map `Q -> [G T_h(Q)/2]_[h,T-1]`: rows `i = 156..254` of
the cyclic product of `G` with the partner. -/
def forbidden255 : Matrix (Fin 99) (Fin 157) ℚ :=
  Matrix.of fun a j => ∑ t : Fin 157, (eps255 (156 + a + 255 - t) : ℚ) * partner255 t j

/-- The rank-58 contact kernel, the rank-58 forbidden-row map on it, and
zero intersection of the rational partner image with it. -/
def finite255 : Prop :=
  Module.finrank ℚ (LinearMap.ker contact255.mulVecLin) = 58 ∧
    Module.finrank ℚ ((LinearMap.ker contact255.mulVecLin).map forbidden255.mulVecLin) = 58 ∧
    Disjoint ((LinearMap.ker contact255.mulVecLin).map partner255.mulVecLin)
      (LinearMap.ker contact255.mulVecLin)

/-- The full claim of L11745. -/
def statement : Prop :=
  (∀ k : ℕ, 3 ≤ k → ∀ α : GaloisField 2 (2 * k),
      (∀ x : GaloisField 2 (2 * k), x ≠ 0 → ∃ n : ℕ, α ^ n = x) →
        corrIdentity k α ∧ covolPart k α ∧ partnerIdentity k α ∧ windowIdentity k α) ∧
    covolAsymptotic ∧ finite255

end Collatz.L11745
