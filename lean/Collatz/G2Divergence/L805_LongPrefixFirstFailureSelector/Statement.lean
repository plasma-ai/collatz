/-
Collatz/G2Divergence/L805_LongPrefixFirstFailureSelector/Statement.lean -- the
statement of claim L805 (a long exact recurrence prefix suffices for
first-failure selection).

Wiki claim: wiki/theory/g2_divergence/L805_long_prefix_first_failure_selector.
Statement field: Let p be5 or23, L>=1, N>=2L+2, r=floor(N/2), and let
a_0,...,a_(3r) be signs. Set F=sum_(j=0)^(3r) a_j X^j and
g_j=a_j-a_(j-1), j>=2. Write L_g(m) for the least order of a
normalized linear recurrence over F_p on g_2,...,g_(m+1);
an order-h recurrence is required from its h-th zero-based term.
Suppose G in Z[X] has 1<=deg G<=L+1, G(1)=0, p does not divide
G(0), [GF]_j=0 for L+2<=j<N, and p does not divide [GF]_N.
Put s=2r+1-N, W=||G||_1, d_i=[GF]_(N+i)/2 for0<=i<r,
d=d_0, D_0=|d|, and D[i,j]=d_(i-j) for i>=j and0 otherwise.
The d_i are integers and d is a unit modulo p. Suppose either
(A) W<=16, or (B) r>=4, 1<=D_0<=16, W^2<=2^r and the
integers T_0=0, T_i=16T_(i-1)+|d_i|D_0^(i-1) satisfy
T_i<=16^i-D_0^i for every1<=i<r.
For M_r[i,k]=a_(2r+1+i-k), 0<=i<r, 0<=k<=2r,
put h=M_r e_0, v=adj(D)h and
Q=2d^r-X^s G sum_(j=0)^(r-1) v_j X^j.
Then Q is integral, deg Q<=2r, M_r Q=0,
||Q||_infinity<=2^((9/2)r), and Q(1)=2d^r is nonzero modulo p.
Moreover L_g(N-2)<=L<N-1-L<=L_g(N-1), so N_1=N-2 is an actual
jump with prescribed level ceil((N_1+1)/2)=r, and M_r and its
appended all-ones row have F_p ranks r and r+1 at this same level.
No minimality of the supplied recurrence or equality between its
degree and the difference complexity is required.

Rendering notes:

* The sign sequence is `a : ℕ → ℤ`, only `a 0, ..., a (3r)` being
  constrained to be `1` or `-1`; the polynomial `F` is `F a r`.
* The recurrence data over ℚ (`d_i`, `D`, `v`, `Q`) are kept rational,
  as `dq`, `Dmat` and `Q`, so that "the d_i are integers" and "Q is
  integral" are genuine conclusions rather than typing facts.
* `L_g(m)` is `Lg p a m`, the `sInf` of the set of orders of
  normalized recurrences (`e 0 = 1`, coefficients `e 1 ... e h`) on the
  `m` terms `g_2, ..., g_{m+1}`; the equation at zero-based term
  `k ≥ h` is `∑_{i ≤ h} e_i g_{k-i+2} = 0` over `ZMod p`.
* "The d_i are integers and d is a unit modulo p" is the first two
  conjuncts of the conclusion: `dq a r G N i` is an integer for every
  `i < r`, and `dq a r G N 0` is an integer not divisible by `p`.
* The two budget alternatives (A) and (B) are the disjunction `Budget`;
  the recursion `T_0 = 0`, `T_i = 16 T_{i-1} + |d_i| D_0^(i-1)` is `T`.
* `M_r` is `Mr a r`, `h = M_r e_0` is `Mr` applied to `Pi.single 0 1`,
  and `v = adj(D) h` is `Matrix.adjugate` of `Dmat` applied to it.
* "M_r Q = 0" is `mulVec` of `M_r` with the coefficient vector of `Q`
  on indices `0 ... 2r`; "Q is integral" is that every coefficient is
  an integer, and `||Q||_infinity` is the supremum of the absolute
  coefficients, stated as a bound on each coefficient by
  `2 ^ ((9/2) r)` in ℝ.
* "Q(1) = 2 d^r is nonzero modulo p" is `Q.eval 1 = 2 d^r` together
  with `Q.eval 1` being an integer not divisible by `p`.
* "M_r and its appended all-ones row have F_p ranks r and r+1" is the
  `Matrix.rank` over `ZMod p` of `M_r` reduced modulo `p` and of
  `MrOnes p a r`, the same matrix with an all-ones row appended.
* `⌈(N_1+1)/2⌉ = r` at `N_1 = N - 2` is `⌈((N - 2 + 1 : ℕ) : ℚ) / 2⌉₊ = r`.
-/
import Mathlib
import Collatz.Core

open Polynomial

namespace Collatz.L805

/-- `g_j = a_j - a_{j-1}`. -/
def g (a : ℕ → ℤ) (j : ℕ) : ℤ := a j - a (j - 1)

/-- The sign polynomial `F = ∑_{j=0}^{3r} a_j X^j`. -/
noncomputable def F (a : ℕ → ℤ) (r : ℕ) : ℤ[X] :=
  ∑ j ∈ Finset.range (3 * r + 1), C (a j) * X ^ j

/-- A normalized order-`h` linear recurrence over `F_p` on `g_2, …, g_{m+1}`
(the `m` terms with zero-based indices `0, …, m-1`), required from zero-based
term `h`. -/
def HasRec (p : ℕ) (a : ℕ → ℤ) (m h : ℕ) : Prop :=
  ∃ e : ℕ → ZMod p, e 0 = 1 ∧ ∀ k, h ≤ k → k < m →
    ∑ i ∈ Finset.range (h + 1), e i * ((g a (k - i + 2) : ℤ) : ZMod p) = 0

/-- `L_g(m)`: the least order of a normalized linear recurrence over `F_p` on
`g_2, …, g_{m+1}`. -/
noncomputable def Lg (p : ℕ) (a : ℕ → ℤ) (m : ℕ) : ℕ :=
  sInf {h | HasRec p a m h}

/-- `W = ‖G‖₁`. -/
def W (G : ℤ[X]) : ℤ := ∑ j ∈ Finset.range (G.natDegree + 1), |G.coeff j|

/-- `d_i = [GF]_{N+i} / 2`, as a rational number. -/
noncomputable def dq (a : ℕ → ℤ) (r : ℕ) (G : ℤ[X]) (N i : ℕ) : ℚ :=
  (((G * F a r).coeff (N + i) : ℤ) : ℚ) / 2

/-- `T_0 = 0`, `T_i = 16 T_{i-1} + |d_i| D_0^{i-1}` with `D_0 = |d_0|`. -/
def T (d : ℕ → ℚ) : ℕ → ℚ
  | 0 => 0
  | i + 1 => 16 * T d i + |d (i + 1)| * |d 0| ^ i

/-- The lower triangular Toeplitz matrix `D[i,j] = d_{i-j}` for `i ≥ j`, else `0`. -/
def Dmat (d : ℕ → ℚ) (r : ℕ) : Matrix (Fin r) (Fin r) ℚ :=
  Matrix.of fun i j => if (j : ℕ) ≤ i then d (i - j) else 0

/-- `M_r[i,k] = a_{2r+1+i-k}`, `0 ≤ i < r`, `0 ≤ k ≤ 2r`. -/
def Mr (a : ℕ → ℤ) (r : ℕ) : Matrix (Fin r) (Fin (2 * r + 1)) ℤ :=
  Matrix.of fun i k => a (2 * r + 1 + i - k)

/-- `M_r` modulo `p` with an appended all-ones row. -/
def MrOnes (p : ℕ) (a : ℕ → ℤ) (r : ℕ) : Matrix (Fin r ⊕ Unit) (Fin (2 * r + 1)) (ZMod p) :=
  Matrix.fromRows ((Mr a r).map (Int.cast : ℤ → ZMod p)) (Matrix.of fun _ _ => 1)

/-- `Q = 2 d^r - X^s G ∑_{j<r} v_j X^j` with `v = adj(D) h`, `h = M_r e_0`. -/
noncomputable def Q (a : ℕ → ℤ) (r : ℕ) (G : ℤ[X]) (N s : ℕ) : ℚ[X] :=
  C (2 * dq a r G N 0 ^ r) - X ^ s * G.map (Int.castRingHom ℚ) *
    ∑ j : Fin r, C ((Dmat (dq a r G N) r).adjugate.mulVec
      (((Mr a r).map (Int.cast : ℤ → ℚ)).mulVec (Pi.single 0 1)) j) * X ^ (j : ℕ)

/-- The two alternative budget hypotheses (A) and (B). -/
def Budget (a : ℕ → ℤ) (r : ℕ) (G : ℤ[X]) (N : ℕ) : Prop :=
  W G ≤ 16 ∨
    (4 ≤ r ∧ 1 ≤ |dq a r G N 0| ∧ |dq a r G N 0| ≤ 16 ∧ W G ^ 2 ≤ 2 ^ r ∧
      ∀ i, 1 ≤ i → i < r → T (dq a r G N) i ≤ 16 ^ i - |dq a r G N 0| ^ i)

/-- The full claim: for all admissible data, the integrality, `Q`, height,
jump and rank conclusions hold. -/
def statement : Prop :=
  ∀ (p N L r s : ℕ) (a : ℕ → ℤ) (G : ℤ[X]),
    (p = 5 ∨ p = 23) → 1 ≤ L → 2 * L + 2 ≤ N → r = N / 2 →
    (∀ j, j ≤ 3 * r → a j = 1 ∨ a j = -1) →
    1 ≤ G.natDegree → G.natDegree ≤ L + 1 → G.eval 1 = 0 → ¬ (p : ℤ) ∣ G.coeff 0 →
    (∀ j, L + 2 ≤ j → j < N → (G * F a r).coeff j = 0) →
    ¬ (p : ℤ) ∣ (G * F a r).coeff N →
    s = 2 * r + 1 - N →
    Budget a r G N →
    (∀ i, i < r → ∃ z : ℤ, dq a r G N i = z) ∧
    (∃ z : ℤ, dq a r G N 0 = z ∧ ¬ (p : ℤ) ∣ z) ∧
    (∀ k, ∃ z : ℤ, (Q a r G N s).coeff k = z) ∧
    (Q a r G N s).natDegree ≤ 2 * r ∧
    ((Mr a r).map (Int.cast : ℤ → ℚ)).mulVec (fun k : Fin (2 * r + 1) => (Q a r G N s).coeff k) = 0 ∧
    (∀ k, (((|(Q a r G N s).coeff k| : ℚ)) : ℝ) ≤ (2 : ℝ) ^ ((9 / 2 : ℝ) * r)) ∧
    (Q a r G N s).eval 1 = 2 * dq a r G N 0 ^ r ∧
    (∃ z : ℤ, (Q a r G N s).eval 1 = z ∧ ¬ (p : ℤ) ∣ z) ∧
    Lg p a (N - 2) ≤ L ∧ L < N - 1 - L ∧ N - 1 - L ≤ Lg p a (N - 1) ∧
    ⌈(((N - 2 + 1 : ℕ) : ℚ)) / 2⌉₊ = r ∧
    ((Mr a r).map (Int.cast : ℤ → ZMod p)).rank = r ∧ (MrOnes p a r).rank = r + 1

end Collatz.L805
