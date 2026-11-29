/-
Collatz/G1Tower/L3899_MaximalDegreeShadowQuotient/Statement.lean -- the
statement of claim L3899 (maximal-degree shadow quotient).

Wiki claim: wiki/theory/g1_tower/L3899_maximal_degree_shadow_quotient.
Statement field: Let a>=3 be odd, eta in {1,-1}, e_j>=0 integers, J_j=sum_(i=0..j)e_i,
J_-1=0, f_j=eta*2^J_(j-1)*(2^e_j-1), q=2/a, and theta=-sum_(j>=0)f_j q^j
in Z_2. Fix N>=2, H=N-1, and suppose some f_j with 1<=j<=H is nonzero.
For integer polynomials P of degree at most H put C=[Pf]_(<=H),
iota(P)=a^H(P(q),C(q)), and ||P||_H^2=sum_l (2^l a^(H-l)P_l)^2.
Let Lambda be the complete odd saturation of the integer image and Q
its minimum real-lift metric. Set F_j=sum_(k<=j)f_k q^k,
S=sum_(k<=H)|f_k|q^k, T=S-|f_0|>0, K=1+2|f_0|/T,
E=N+J_0, M=2^E, and
h=min{|A|+bS: A in Z, b>=1 integer, A=b theta mod M}.
Then Lambda={(u,v) in Z^2: theta u+v=0 mod M}, and
Q^(-1) has entries D_11=N, D_12=D_21=sum_(j<=H)F_j,
and D_22=sum_(j<=H)F_j^2.
Its second successive minimum lambda_2 satisfies lambda_2>=M/(sqrt(N)h).
If S<=M, then lambda_2<=sqrt(20/3) K M/h. In particular
0<=log2(lambda_2 sqrt(N)h/M)<=log2(K)+log2(20N/3)/2.
The maximum of 2^e/(sqrt(N)(|A|+bS)) over 1<=e<=E and
A=b theta mod 2^e is attained at e=E and equals M/(sqrt(N)h).
If theta=Y in Z and M*T>N*(|Y|+S)^2, then h=|Y|+S,
the shortest lattice direction is (1,-Y), and lambda_2 equals
the shortest norm among images with Yu+v nonzero.
For one fixed source with S_(N-1)=O(N^C) for some constant C,
and a nonzero deposit after index zero, put N=2n and
r_n=log2(lambda_2/(a^n*2^J_0))/n. If theta is rational,
r_n tends to 2-log2(a). If theta is irrational,
liminf r_n=1-log2(a). In particular at a=3, infinitely many
r_n<=2/5 is equivalent to irrationality of theta under this
polynomial-growth hypothesis; no irrationality is asserted.
Every image in Lambda admits odd-denominator contact lifts approaching its
real minimum. No integer orbit, source irrationality, or H1 size supplier
is assumed.

Rendering notes:

* A source is a `Source` (`a`, `η`, `e`); the hypotheses "a >= 3 odd,
  eta in {1,-1}" are the first three hypotheses of `statement`, and
  `e_j >= 0` is the type `ℕ`. `J_(j-1)` is `Jprev s j`
  (the sum of `e_i` over `i < j`, so `J_(-1) = 0`), and `f_j` is `f s j`.
* `theta` is the convergent series in `ℚ_[2]` (it lies in `ℤ_[2]`, its
  terms having norm at most `2^(-j)`); congruence `A = b theta mod 2^e`
  is `Shadow s e A b`, i.e. `‖A - b theta‖ ≤ (1/2)^e`, the
  2-adic form of `A - b theta ∈ 2^e ℤ_2`, and
  `theta u + v = 0 mod M` is `‖u theta + v‖ ≤ (1/2)^E`. "Theta is
  rational" is `∃ r : ℚ, theta s = r` in `ℚ_[2]`.
* The order is the number of coefficients `N`, with `H = N - 1`, so
  sums over `k <= H` are sums over `Finset.range N`; `S`, `T`, `K`,
  `F_j`, `D` are `Ssum s N`, `Tval s N`, `Kval s N`, `Fpart s j`,
  `Dmat s N`; `E = N + J_0` is `N + s.e 0` and `M = 2^E` is
  read in `ℝ` where compared with real quantities.
* Polynomials `P` of degree at most `H` are coefficient vectors
  `Fin N → ℤ` (integer) or `Fin N → ℝ` (real). `C` is the truncated
  product, `iotaR s N P = a^H (P(q), C(q))` with `q = 2/a` real, and
  `normSq` is `||P||_H^2`. The integer image of `P` is the `ℤ`-vector
  with real image `iotaR`; `Lat s N` is its complete odd saturation,
  the integer vectors `z` with `iota P = m z` for an odd `m` and an
  integer `P`.
* `Q` is the real-lift metric `Qmin s N z`, the infimum of
  `||P||_H^2` over real lifts `P` of `z` (a minimum when it exists, which
  the statement's conclusion that `Qmin` is the quadratic form of
  `D⁻¹` guarantees); "`Q^(-1)` has entries `D`" is `det D ≠ 0` together
  with `Qmin z = z^T D⁻¹ z` for every real `z`. The norm of an element of
  `Λ` is `qnorm = sqrt Q`.
* `lambda_2` is `lam2`, the infimum of radii `r` such that two linearly
  independent (over `ℤ`, i.e. nonzero determinant) elements of `Λ` have
  norm at most `r`. `h` is `hmin`, the infimum of the heights `|A| + bS`
  over shadows with `b >= 1` (a minimum, attained, as the proof shows).
* "The maximum ... is attained at e = E and equals `M/(sqrt N h)`" is
  `IsGreatest` of the value set, with the value `M/(sqrt N h)` realised at
  `e = E` by some admissible `(A, b)`.
* "The shortest lattice direction is `(1,-Y)`" is: `(1,-Y)` lies in `Λ`
  and no nonzero element of `Λ` is shorter than it, equal length occurring
  only for `±(1,-Y)`. "Images" are elements of `Λ`. The shortest norm
  among images with `Yu+v` nonzero is the infimum of `qnorm` over those.
* The odd-denominator contact lifts are rational coefficient vectors
  `P` with a common odd denominator, with the same image `z` exactly and
  `||P||^2 < Qmin z + ε` for every `ε > 0`.
* The asymptotic part takes the polynomial growth `S_(N-1) = O(N^C)` as
  `∃ C c N0, ∀ N ≥ N0, Ssum s N ≤ c N^C` (real exponent, `rpow`), the
  nonzero deposit after index zero as `∃ j ≥ 1, f s j ≠ 0`, and
  `r_n` as `rate s n` (at `N = 2 n`). "liminf" is `Filter.liminf` in `ℝ`,
  "tends" is `Filter.Tendsto`, and "infinitely many" is `∃ᶠ`.
-/
import Mathlib

namespace Collatz.L3899

open Filter Topology Matrix

/-- The data `a`, `η`, `(e_j)` of a source. -/
structure Source where
  a : ℕ
  η : ℤ
  e : ℕ → ℕ

/-- `J_(j-1) = ∑_{i<j} e_i` (so `J_(-1) = 0`). -/
def Jprev (s : Source) (j : ℕ) : ℕ := ∑ i ∈ Finset.range j, s.e i

/-- `f_j = η 2^(J_(j-1)) (2^(e_j) - 1)`. -/
def f (s : Source) (j : ℕ) : ℤ := s.η * 2 ^ Jprev s j * (2 ^ s.e j - 1)

/-- `q = 2/a` at the real place. -/
noncomputable def q (s : Source) : ℝ := 2 / s.a

/-- `theta = -∑_(j≥0) f_j q^j`, evaluated in `ℚ_[2]` (it lies in `ℤ_[2]`). -/
noncomputable def theta (s : Source) : ℚ_[2] :=
  -∑' j : ℕ, (f s j : ℚ_[2]) * (2 / (s.a : ℚ_[2])) ^ j

/-- `F_j = ∑_(k≤j) f_k q^k`. -/
noncomputable def Fpart (s : Source) (j : ℕ) : ℝ :=
  ∑ k ∈ Finset.range (j + 1), (f s k : ℝ) * q s ^ k

/-- `S = ∑_(k≤H) |f_k| q^k` for the order `N`, `H = N - 1`. -/
noncomputable def Ssum (s : Source) (N : ℕ) : ℝ :=
  ∑ k ∈ Finset.range N, |(f s k : ℝ)| * q s ^ k

/-- `T = S - |f_0|`. -/
noncomputable def Tval (s : Source) (N : ℕ) : ℝ := Ssum s N - |(f s 0 : ℝ)|

/-- `K = 1 + 2|f_0|/T`. -/
noncomputable def Kval (s : Source) (N : ℕ) : ℝ := 1 + 2 * |(f s 0 : ℝ)| / Tval s N

/-- The shadow congruence `A = b theta mod 2^e`, as `‖A - b theta‖ ≤ 2^(-e)`. -/
def Shadow (s : Source) (e : ℕ) (A b : ℤ) : Prop :=
  ‖(A : ℚ_[2]) - (b : ℚ_[2]) * theta s‖ ≤ (1 / 2 : ℝ) ^ e

/-- `h = min{|A| + bS : b ≥ 1, A = b theta mod M}`, `M = 2^(N + J_0)`. -/
noncomputable def hmin (s : Source) (N : ℕ) : ℝ :=
  sInf {x : ℝ | ∃ A b : ℤ, 1 ≤ b ∧ Shadow s (N + s.e 0) A b ∧
    x = |(A : ℝ)| + b * Ssum s N}

/-- The extension of a coefficient vector `P` by zero to all degrees. -/
def ext {R : Type} [Zero R] {N : ℕ} (P : Fin N → R) (i : ℕ) : R :=
  if h : i < N then P ⟨i, h⟩ else 0

/-- The coefficient `C_l = ∑_(i+j=l) P_i f_j` of the product `P f`. -/
noncomputable def coefC (s : Source) {N : ℕ} (P : Fin N → ℝ) (l : ℕ) : ℝ :=
  ∑ i ∈ Finset.range (l + 1), ext P i * (f s (l - i) : ℝ)

/-- `iota(P) = a^H (P(q), C(q))` with `C = [P f]_(≤H)`. -/
noncomputable def iotaR (s : Source) (N : ℕ) (P : Fin N → ℝ) : ℝ × ℝ :=
  ((s.a : ℝ) ^ (N - 1) * ∑ l ∈ Finset.range N, ext P l * q s ^ l,
   (s.a : ℝ) ^ (N - 1) * ∑ l ∈ Finset.range N, coefC s P l * q s ^ l)

/-- `||P||_H^2 = ∑_l (2^l a^(H-l) P_l)^2`. -/
noncomputable def normSq (s : Source) (N : ℕ) (P : Fin N → ℝ) : ℝ :=
  ∑ l : Fin N, (2 ^ (l : ℕ) * (s.a : ℝ) ^ (N - 1 - l) * P l) ^ 2

/-- `Λ`, the complete odd saturation of the integer image. -/
def Lat (s : Source) (N : ℕ) : Set (ℤ × ℤ) :=
  {z | ∃ m : ℕ, Odd m ∧ ∃ P : Fin N → ℤ,
    iotaR s N (fun l => (P l : ℝ)) = ((m : ℝ) * z.1, (m : ℝ) * z.2)}

/-- The minimum real-lift metric `Q(z)`. -/
noncomputable def Qmin (s : Source) (N : ℕ) (z : ℝ × ℝ) : ℝ :=
  sInf {t : ℝ | ∃ P : Fin N → ℝ, iotaR s N P = z ∧ t = normSq s N P}

/-- The matrix `D = Q⁻¹`: `D_11 = N`, `D_12 = ∑ F_j`, `D_22 = ∑ F_j^2`. -/
noncomputable def Dmat (s : Source) (N : ℕ) : Matrix (Fin 2) (Fin 2) ℝ :=
  !![(N : ℝ), ∑ j ∈ Finset.range N, Fpart s j;
     ∑ j ∈ Finset.range N, Fpart s j, ∑ j ∈ Finset.range N, Fpart s j ^ 2]

/-- The `Q`-norm of an element of `Λ`. -/
noncomputable def qnorm (s : Source) (N : ℕ) (z : ℤ × ℤ) : ℝ :=
  Real.sqrt (Qmin s N ((z.1 : ℝ), (z.2 : ℝ)))

/-- The second successive minimum of `Λ` for the metric `Q`. -/
noncomputable def lam2 (s : Source) (N : ℕ) : ℝ :=
  sInf {r : ℝ | ∃ u ∈ Lat s N, ∃ v ∈ Lat s N, u.1 * v.2 ≠ u.2 * v.1 ∧
    qnorm s N u ≤ r ∧ qnorm s N v ≤ r}

/-- The finite-order assertions, for a source and an order `N`. -/
def FiniteClaims (s : Source) (N : ℕ) : Prop :=
  -- Λ is the residue lattice
  Lat s N = {z : ℤ × ℤ | ‖(z.1 : ℚ_[2]) * theta s + (z.2 : ℚ_[2])‖ ≤ (1 / 2 : ℝ) ^ (N + s.e 0)} ∧
  -- Q⁻¹ = D
  ((Dmat s N).det ≠ 0 ∧ ∀ z : ℝ × ℝ,
    Qmin s N z = ![z.1, z.2] ⬝ᵥ ((Dmat s N)⁻¹ *ᵥ ![z.1, z.2])) ∧
  -- the lower bound
  (2 : ℝ) ^ (N + s.e 0) / (Real.sqrt N * hmin s N) ≤ lam2 s N ∧
  -- the upper bound and the logarithmic interval
  (Ssum s N ≤ (2 : ℝ) ^ (N + s.e 0) →
    lam2 s N ≤ Real.sqrt (20 / 3) * Kval s N * (2 : ℝ) ^ (N + s.e 0) / hmin s N ∧
    0 ≤ Real.logb 2 (lam2 s N * Real.sqrt N * hmin s N / (2 : ℝ) ^ (N + s.e 0)) ∧
    Real.logb 2 (lam2 s N * Real.sqrt N * hmin s N / (2 : ℝ) ^ (N + s.e 0)) ≤
      Real.logb 2 (Kval s N) + Real.logb 2 (20 * N / 3) / 2) ∧
  -- the maximum over lower precisions
  (IsGreatest {x : ℝ | ∃ (e : ℕ) (A b : ℤ), 1 ≤ e ∧ e ≤ N + s.e 0 ∧ 1 ≤ b ∧
      Shadow s e A b ∧ x = (2 : ℝ) ^ e / (Real.sqrt N * (|(A : ℝ)| + b * Ssum s N))}
    ((2 : ℝ) ^ (N + s.e 0) / (Real.sqrt N * hmin s N)) ∧
   ∃ A b : ℤ, 1 ≤ b ∧ Shadow s (N + s.e 0) A b ∧
    (2 : ℝ) ^ (N + s.e 0) / (Real.sqrt N * hmin s N) =
      (2 : ℝ) ^ (N + s.e 0) / (Real.sqrt N * (|(A : ℝ)| + b * Ssum s N))) ∧
  -- an integer bank
  (∀ Y : ℤ, theta s = (Y : ℚ_[2]) →
    (2 : ℝ) ^ (N + s.e 0) * Tval s N > N * (|(Y : ℝ)| + Ssum s N) ^ 2 →
    hmin s N = |(Y : ℝ)| + Ssum s N ∧
    ((1, -Y) ∈ Lat s N ∧ ∀ z ∈ Lat s N, z ≠ 0 →
      qnorm s N (1, -Y) ≤ qnorm s N z ∧
      (qnorm s N z = qnorm s N (1, -Y) → z = (1, -Y) ∨ z = -(1, -Y))) ∧
    lam2 s N = sInf {x : ℝ | ∃ z ∈ Lat s N, Y * z.1 + z.2 ≠ 0 ∧ x = qnorm s N z}) ∧
  -- odd-denominator lifts
  (∀ z ∈ Lat s N, ∀ ε : ℝ, 0 < ε → ∃ P : Fin N → ℚ,
    (∃ m : ℕ, Odd m ∧ ∀ l, ∃ k : ℤ, P l * m = k) ∧
    iotaR s N (fun l => (P l : ℝ)) = ((z.1 : ℝ), (z.2 : ℝ)) ∧
    normSq s N (fun l => (P l : ℝ)) < Qmin s N ((z.1 : ℝ), (z.2 : ℝ)) + ε)

/-- `r_n = log2(lambda_2 / (a^n 2^(J_0))) / n` at `N = 2 n`. -/
noncomputable def rate (s : Source) (n : ℕ) : ℝ :=
  Real.logb 2 (lam2 s (2 * n) / ((s.a : ℝ) ^ n * 2 ^ s.e 0)) / n

/-- The cofinal rate assertions for one fixed source. -/
def AsymptoticClaims (s : Source) : Prop :=
  (∃ (C c : ℝ) (N0 : ℕ), ∀ N : ℕ, N0 ≤ N → Ssum s N ≤ c * (N : ℝ) ^ C) →
  (∃ j : ℕ, 1 ≤ j ∧ f s j ≠ 0) →
    ((∃ r : ℚ, theta s = (r : ℚ_[2])) →
      Tendsto (rate s) atTop (𝓝 (2 - Real.logb 2 s.a))) ∧
    ((¬ ∃ r : ℚ, theta s = (r : ℚ_[2])) →
      liminf (rate s) atTop = 1 - Real.logb 2 s.a) ∧
    (s.a = 3 → ((∃ᶠ n in atTop, rate s n ≤ 2 / 5) ↔
      ¬ ∃ r : ℚ, theta s = (r : ℚ_[2])))

/-- The claim: for every odd `a ≥ 3`, sign `η` and exponent sequence,
the finite-order assertions hold at every order `N ≥ 2` with a nonzero
`f_j`, `1 ≤ j ≤ H`, and the cofinal rate assertions hold. -/
def statement : Prop :=
  ∀ s : Source, 3 ≤ s.a → Odd s.a → (s.η = 1 ∨ s.η = -1) →
    (∀ N : ℕ, 2 ≤ N → (∃ j : ℕ, 1 ≤ j ∧ j ≤ N - 1 ∧ f s j ≠ 0) → FiniteClaims s N) ∧
    AsymptoticClaims s

end Collatz.L3899
