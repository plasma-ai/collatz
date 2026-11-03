/-
Collatz/G2Divergence/L949_IntegralDefectPositionQuotient/Statement.lean -- the
statement of claim L949 (the complete integral quotient for a moving defect).

Wiki claim: wiki/theory/g2_divergence/L949_integral_defect_position_quotient.
Statement field: Let r>=2 and F0,G,J be integer polynomials with deg F0<=3r,
deg G=e=r+1, G(0)=1, leading coefficient of G equal to 1 or -1,
G(1)=0, deg J<=e, G and J coprime over Q[X], and
GF0=J modulo X^(3r+1). For 0<=h<=r-1 and a nonzero integer
delta, put N=3r-h, Fh=F0+delta X^N and
Kh={Q in Z[X]:deg Q<=2r, [QFh]_j=0 for 2r+1<=j<=3r}.
Write trunc_h for truncation through degree h and rem_G for the
degree-below-e remainder. Put U_h=rem_G(X^N J^(-1)), let d>0
be its least common denominator and u_h=d U_h. For
z=(k_0,...,k_h,b) in Z^(h+2), define A_z=sum k_j X^j,
B_z=-delta trunc_h(G A_z)+bX^(h+1), and
L_h={z:rem_G(u_h B_z) has every coefficient divisible by d}.
For z in L_h define W_z=rem_G(u_h B_z)/d and
Q_z=W_z+G trunc_h((A_z-W_z)/G), using integral formal division.
Then every member of Kh has the unique form
Q_z+X^(h+1)G S, z in L_h, S in Z[X] of degree<=r-h-2;
a negative degree allowance means S=0. The lattice L_h has full
rank h+2, d is independent of h, deg Q_z<=e+h and
J(1)Q_z(1)=B_z(1). Its exact basis can be constructed by the
successive one-congruence unimodular updates in the proof.
If Q* is an integer polynomial of degree<=2r in the kernel for
F0+delta0 X^(3r), delta0 is nonzero, and epsilon=delta0/delta
is integral, then
Q_h=Q*+G trunc_h((epsilon Q*(0)X^h-Q*)/G)
belongs to Kh and Q_h(1)=Q*(1). With H the coefficient infinity
norm, W(G) the coefficient 1-norm and
I_h=sum_(j=0)^h |[1/G]_j|, its entire height is at most
H(Q*)[1+W(G)(|epsilon|+I_h)]. No small seed or reciprocal
bound is asserted for an arbitrary sign window.

Rendering notes:

* Integer polynomials are `ℤ[X]`; `toQ` maps them to `ℚ[X]`, where
  `J^(-1)`, `rem_G` and `U_h` live. "Coprime over Q[X]" is `IsCoprime`
  of the two images; `GF0=J modulo X^(3r+1)` is
  `X ^ (3r+1) ∣ G * F0 - J` in `ℤ[X]`. Degrees are `natDegree`
  (the zero polynomial satisfies every upper bound, as `deg` does).
* `Kh` is `kernelSet r h δ F0`: `natDegree ≤ 2r` and the coefficients of
  `Q * (F0 + δ X^(3r-h))` in degrees `2r+1, ..., 3r` vanish. The kernel
  "for F0+delta0 X^(3r)" in the transport is `kernelSet r 0 δ0 F0`.
* `J^(-1)` is the inverse of `J` modulo `G` from the Euclidean algorithm
  in `ℚ[X]`: `gcdA J G` scaled by the inverse of the (constant) gcd.
  Any two inverses agree modulo `G`, so `U_h = rem_G(X^N J^(-1))` does
  not depend on this choice. `rem_G` is `%` by the image of `G` in
  `ℚ[X]`, the remainder of degree below `e`.
* "Least common denominator" is the least positive natural `m` with
  `m * U_h` integral (`lcd`, an `sInf`); `0 < d` is stated as a part.
  `d` depends on `h` only through `N`, so "d is independent of h" is
  `dOf r h G J = dOf r h' G J` for all `h, h' ≤ r-1`.
* `z ∈ Z^(h+2)` is `z : Fin (h+2) → ℤ`, with `k_j = z j` for
  `j ≤ h` and `b = z (Fin.last (h+1))`.
* `trunc_h` keeps the coefficients of degrees `0, ..., h`
  (`PowerSeries.trunc (h+1)`); the formal quotient `P/G` is the power
  series `P * G^(-1)` over `ℤ` (`PowerSeries.invOfUnit G 1`, the
  integral formal division the statement names, which inverts `G`
  since `G(0)=1`). `[1/G]_j` is the `j`-th coefficient of that series.
* "every coefficient divisible by d" is: each rational coefficient of
  `rem_G(u_h B_z)` is `d` times an integer. `W_z` is the integer
  polynomial whose coefficient in degree `i < e` is that integer
  (`Rat.num` of the coefficient over `d`, exact for `z ∈ L_h`); the
  remainder has no coefficient in degree `≥ e`.
* "every member of Kh has the unique form" is `∃!` of the pair `(z, S)`
  with `z ∈ L_h`, `S.degree < r-h-1` (degree `≤ r-h-2`; for `h = r-1`
  this forces `S = 0`). The converse, that every such form lies in
  `Kh`, is stated as well (`formsInKernel`).
* "full rank h+2" is `Module.finrank ℤ (span L_h) = h+2`; `L_h` is a
  subgroup of `Z^(h+2)`, so its span is itself.
* The basis construction is `basisRun`: `C` is the `e × (h+2)` matrix
  whose column `j` holds the coefficients of `rem_G(u_h B_{e_j})`
  (integral, read through `Rat.num`); row `i` is `cRow i`. A run starts
  at `B = 1` and processes rows `0, ..., e-1` in order by
  `unimodularUpdate`: with `w = cB`, leave `B` unchanged when every
  entry of `w` is divisible by `d`, and otherwise replace `B` by
  `B V diag(d/gcd(d,s),1,...,1)` for a unimodular `V` (`IsUnit det V`)
  with `wV = (s,0,...,0)`, `s = gcd(w)` (`Finset.gcd`, nonnegative).
  The claim is that a run exists and that the final matrix of every run
  is an exact basis: its columns span `L_h` (`z ∈ L_h ↔ ∃ y, B y = z`)
  and `det B ≠ 0`. The optional reduction of `w` modulo `d` and the
  optional Hermite reductions the proof permits are not part of a run.
* `epsilon=delta0/delta is integral` is `δ ∣ δ0`, with `ε = δ0 / δ`.
  `Q*(0)` is the constant coefficient. `H` is `hgt` (largest
  coefficient absolute value), `W(G)` is `wt G` (sum of coefficient
  absolute values), `I_h` is `invWeight h G`; the height bound is read
  in `ℤ`.
* "No small seed or reciprocal bound is asserted for an arbitrary sign
  window" asserts nothing and has no rendering.
-/
import Mathlib

namespace Collatz.L949

open Polynomial

/-- The image of an integer polynomial in `ℚ[X]`. -/
noncomputable abbrev toQ (p : ℤ[X]) : ℚ[X] :=
  p.map (Int.castRingHom ℚ)

/-- `trunc_h`: the truncation of an integer power series through degree
`h`. -/
noncomputable def truncThrough (h : ℕ) (f : PowerSeries ℤ) : ℤ[X] :=
  PowerSeries.trunc (h + 1) f

/-- `trunc_h(P/G)`, using integral formal division by `G`
(`G(0)=1`). -/
noncomputable def fdivTrunc (h : ℕ) (P G : ℤ[X]) : ℤ[X] :=
  truncThrough h ((P : PowerSeries ℤ) * PowerSeries.invOfUnit (G : PowerSeries ℤ) 1)

/-- `J^(-1)` modulo `G` in `ℚ[X]`: the Euclidean Bezout coefficient
`gcdA J G` scaled by the inverse of the constant gcd. -/
noncomputable def invModG (G J : ℤ[X]) : ℚ[X] :=
  C ((EuclideanDomain.gcd (toQ J) (toQ G)).coeff 0)⁻¹ *
    EuclideanDomain.gcdA (toQ J) (toQ G)

/-- `rem_G`: the remainder of degree below `e = deg G` in `ℚ[X]`. -/
noncomputable def remG (G : ℤ[X]) (p : ℚ[X]) : ℚ[X] :=
  p % toQ G

/-- `U_h = rem_G(X^N J^(-1))`, `N = 3r - h`. -/
noncomputable def U (r h : ℕ) (G J : ℤ[X]) : ℚ[X] :=
  remG G (X ^ (3 * r - h) * invModG G J)

/-- The least common denominator of a rational polynomial: the least
positive `m` making `m * p` integral. -/
noncomputable def lcd (p : ℚ[X]) : ℕ :=
  sInf {m : ℕ | 0 < m ∧ ∀ i, ∃ k : ℤ, (m : ℚ) * p.coeff i = k}

/-- `d`, the least common denominator of `U_h`. -/
noncomputable def dOf (r h : ℕ) (G J : ℤ[X]) : ℕ :=
  lcd (U r h G J)

/-- `u_h = d U_h`. -/
noncomputable def u (r h : ℕ) (G J : ℤ[X]) : ℚ[X] :=
  C (dOf r h G J : ℚ) * U r h G J

/-- `A_z = sum_(j<=h) k_j X^j`. -/
noncomputable def Az (h : ℕ) (z : Fin (h + 2) → ℤ) : ℤ[X] :=
  ∑ j : Fin (h + 1), C (z j.castSucc) * X ^ (j : ℕ)

/-- `B_z = -delta trunc_h(G A_z) + b X^(h+1)`. -/
noncomputable def Bz (h : ℕ) (δ : ℤ) (G : ℤ[X]) (z : Fin (h + 2) → ℤ) : ℤ[X] :=
  -C δ * truncThrough h ((G * Az h z : ℤ[X]) : PowerSeries ℤ) + C (z (Fin.last (h + 1))) * X ^ (h + 1)

/-- `rem_G(u_h B_z)`. -/
noncomputable def Rz (r h : ℕ) (δ : ℤ) (G J : ℤ[X]) (z : Fin (h + 2) → ℤ) : ℚ[X] :=
  remG G (u r h G J * toQ (Bz h δ G z))

/-- `L_h`: every coefficient of `rem_G(u_h B_z)` is divisible by `d`. -/
def Lset (r h : ℕ) (δ : ℤ) (G J : ℤ[X]) : Set (Fin (h + 2) → ℤ) :=
  {z | ∀ i, ∃ m : ℤ, (Rz r h δ G J z).coeff i = (dOf r h G J : ℚ) * m}

/-- `W_z = rem_G(u_h B_z)/d`, as an integer polynomial of degree below
`e = r + 1`. -/
noncomputable def Wz (r h : ℕ) (δ : ℤ) (G J : ℤ[X]) (z : Fin (h + 2) → ℤ) : ℤ[X] :=
  ∑ i ∈ Finset.range (r + 1),
    C (((Rz r h δ G J z).coeff i / (dOf r h G J : ℚ)).num) * X ^ i

/-- `Q_z = W_z + G trunc_h((A_z - W_z)/G)`. -/
noncomputable def Qz (r h : ℕ) (δ : ℤ) (G J : ℤ[X]) (z : Fin (h + 2) → ℤ) : ℤ[X] :=
  Wz r h δ G J z + G * fdivTrunc h (Az h z - Wz r h δ G J z) G

/-- `Kh`: integer polynomials of degree at most `2r` whose product with
`F0 + delta X^(3r-h)` vanishes in degrees `2r+1, ..., 3r`. -/
def kernelSet (r h : ℕ) (δ : ℤ) (F0 : ℤ[X]) : Set ℤ[X] :=
  {Q | Q.natDegree ≤ 2 * r ∧
    ∀ j, 2 * r + 1 ≤ j → j ≤ 3 * r → (Q * (F0 + C δ * X ^ (3 * r - h))).coeff j = 0}

/-- Row `i` of `C`: the degree-`i` coefficients of `rem_G(u_h B_z)` at
the coordinate unit parameters `z = e_j`. -/
noncomputable def cRow (r h : ℕ) (δ : ℤ) (G J : ℤ[X]) (i : ℕ) : Fin (h + 2) → ℤ :=
  fun j => ((Rz r h δ G J (Pi.single j 1)).coeff i).num

/-- One one-congruence unimodular update of the basis matrix `B` by the
row `c`, with `w = cB`: unchanged when `w = 0 mod d`; otherwise
`B V diag(d/gcd(d,s),1,...,1)` for a unimodular `V` with
`wV = (s,0,...,0)`, `s = gcd(w)`. -/
def unimodularUpdate {n : ℕ} (d : ℕ) (c : Fin (n + 1) → ℤ)
    (B B' : Matrix (Fin (n + 1)) (Fin (n + 1)) ℤ) : Prop :=
  ((∀ j, (d : ℤ) ∣ (Matrix.vecMul c B) j) ∧ B' = B) ∨
  (¬ (∀ j, (d : ℤ) ∣ (Matrix.vecMul c B) j) ∧
    ∃ V : Matrix (Fin (n + 1)) (Fin (n + 1)) ℤ, IsUnit V.det ∧
      Matrix.vecMul (Matrix.vecMul c B) V = Pi.single 0 (Finset.univ.gcd (Matrix.vecMul c B)) ∧
      B' = B * V * Matrix.diagonal (Function.update 1 0
        ((d : ℤ) / (Int.gcd d (Finset.univ.gcd (Matrix.vecMul c B)) : ℤ))))

/-- A run of the basis algorithm: start at the identity and process the
`e = r + 1` rows of `C` in order. -/
def IsRun (r h : ℕ) (δ : ℤ) (G J : ℤ[X]) (Bs : ℕ → Matrix (Fin (h + 2)) (Fin (h + 2)) ℤ) : Prop :=
  Bs 0 = 1 ∧ ∀ i < r + 1, unimodularUpdate (dOf r h G J) (cRow r h δ G J i) (Bs i) (Bs (i + 1))

/-- `H`: the coefficient infinity norm. -/
def hgt (p : ℤ[X]) : ℕ :=
  p.support.sup fun i => (p.coeff i).natAbs

/-- `W(G)`: the coefficient 1-norm. -/
def wt (p : ℤ[X]) : ℕ :=
  ∑ i ∈ p.support, (p.coeff i).natAbs

/-- `I_h = sum_(j=0)^h |[1/G]_j|`. -/
noncomputable def invWeight (h : ℕ) (G : ℤ[X]) : ℕ :=
  ∑ j ∈ Finset.range (h + 1),
    (PowerSeries.coeff j (PowerSeries.invOfUnit (G : PowerSeries ℤ) 1)).natAbs

/-- `Q_h = Q* + G trunc_h((epsilon Q*(0) X^h - Q*)/G)`. -/
noncomputable def Qtrans (h : ℕ) (G Qs : ℤ[X]) (ε : ℤ) : ℤ[X] :=
  Qs + G * fdivTrunc h (C (ε * Qs.coeff 0) * X ^ h - Qs) G

/-- "every member of Kh has the unique form Q_z+X^(h+1)G S, z in L_h,
S in Z[X] of degree<=r-h-2; a negative degree allowance means S=0". -/
def uniqueForm (r h : ℕ) (δ : ℤ) (F0 G J : ℤ[X]) : Prop :=
  ∀ Q ∈ kernelSet r h δ F0, ∃! p : (Fin (h + 2) → ℤ) × ℤ[X],
    p.1 ∈ Lset r h δ G J ∧ p.2.degree < ((r - h - 1 : ℕ) : WithBot ℕ) ∧
      Q = Qz r h δ G J p.1 + X ^ (h + 1) * G * p.2

/-- The converse: every such form is a member of `Kh`. -/
def formsInKernel (r h : ℕ) (δ : ℤ) (F0 G J : ℤ[X]) : Prop :=
  ∀ z ∈ Lset r h δ G J, ∀ S : ℤ[X], S.degree < ((r - h - 1 : ℕ) : WithBot ℕ) →
    Qz r h δ G J z + X ^ (h + 1) * G * S ∈ kernelSet r h δ F0

/-- "The lattice L_h has full rank h+2". -/
def fullRank (r h : ℕ) (δ : ℤ) (G J : ℤ[X]) : Prop :=
  Module.finrank ℤ (Submodule.span ℤ (Lset r h δ G J)) = h + 2

/-- "deg Q_z<=e+h and J(1)Q_z(1)=B_z(1)", for `z ∈ L_h`. -/
def degreeAndCharacter (r h : ℕ) (δ : ℤ) (G J : ℤ[X]) : Prop :=
  ∀ z ∈ Lset r h δ G J, (Qz r h δ G J z).natDegree ≤ r + 1 + h ∧
    J.eval 1 * (Qz r h δ G J z).eval 1 = (Bz h δ G z).eval 1

/-- "Its exact basis can be constructed by the successive one-congruence
unimodular updates": a run exists, and the final matrix of every run has
columns spanning `L_h` and nonzero determinant. -/
def basisRun (r h : ℕ) (δ : ℤ) (G J : ℤ[X]) : Prop :=
  (∃ Bs, IsRun r h δ G J Bs) ∧
    ∀ Bs, IsRun r h δ G J Bs →
      (∀ z, z ∈ Lset r h δ G J ↔ ∃ y, (Bs (r + 1)).mulVec y = z) ∧ (Bs (r + 1)).det ≠ 0

/-- The paid triangular transport of a final-defect kernel element. -/
def transport (r h : ℕ) (δ : ℤ) (F0 G : ℤ[X]) : Prop :=
  ∀ (Qs : ℤ[X]) (δ0 : ℤ), Qs ∈ kernelSet r 0 δ0 F0 → δ0 ≠ 0 → δ ∣ δ0 →
    Qtrans h G Qs (δ0 / δ) ∈ kernelSet r h δ F0 ∧
      (Qtrans h G Qs (δ0 / δ)).eval 1 = Qs.eval 1 ∧
      ((hgt (Qtrans h G Qs (δ0 / δ)) : ℕ) : ℤ) ≤
        (hgt Qs : ℤ) * (1 + (wt G : ℤ) * (|δ0 / δ| + (invWeight h G : ℤ)))

/-- The full claim. -/
def statement : Prop :=
  ∀ (r : ℕ) (F0 G J : ℤ[X]), 2 ≤ r → F0.natDegree ≤ 3 * r → G.natDegree = r + 1 →
    G.coeff 0 = 1 → (G.leadingCoeff = 1 ∨ G.leadingCoeff = -1) → G.eval 1 = 0 →
    J.natDegree ≤ r + 1 → IsCoprime (toQ G) (toQ J) → X ^ (3 * r + 1) ∣ G * F0 - J →
    (∀ h h', h ≤ r - 1 → h' ≤ r - 1 → dOf r h G J = dOf r h' G J) ∧
    ∀ h, h ≤ r - 1 → ∀ δ : ℤ, δ ≠ 0 →
      0 < dOf r h G J ∧ uniqueForm r h δ F0 G J ∧ formsInKernel r h δ F0 G J ∧
        fullRank r h δ G J ∧ degreeAndCharacter r h δ G J ∧ basisRun r h δ G J ∧
        transport r h δ F0 G

end Collatz.L949
