/-
Collatz/G2Divergence/L804_FirstFailureModularSelector/Statement.lean -- the
statement of claim L804 (a first failure of a minimal difference recurrence
gives an integral modular escape at its actual jump).

Wiki claim: wiki/theory/g2_divergence/L804_first_failure_modular_selector.
Statement field: Let a_n be signs for n>=0 and F=sum a_n X^n. Write g_n=a_n-a_(n-1)
for n>=2, and let L_g(m) be the linear complexity over F_23 of
g_2,...,g_(m+1). Let G in Z[X] have degree e>=2, G(0) a unit
modulo23, G(1)=0 and W=||G||_1. Suppose m>=2(e-1), L_g(m)=e-1,
and [GF]_n=0 for e+1<=n<=m+1. If N>=m+2 is the first subsequent
index with [GF]_N nonzero, put r=floor(N/2), s=2r+1-N,
d_j=[GF]_(N+j)/2, d=d_0 and D_0=|d|. Suppose either (A) W<=16,
or (B) r>=4, 1<=D_0<=16, W^2<=2^r, and, for every 1<=i<r,
sum_(j=1)^i |d_j|D_0^(j-1)16^(i-j)<=16^i-D_0^i.
Put M_r[i,k]=a_(2r+1+i-k), 0<=i<r, 0<=k<=2r.
Then N-2 is an actual difference-complexity jump index over23,
with its prescribed level ceil((N-1)/2)=r. Both M_r and its
appended all-ones row have ranks r and r+1 over23. There is an
explicit integral Q in ker M_r with deg Q<=2r, Q(1)=2d^r nonzero
modulo23, and ||Q||_infinity<=2^((9/2)r). In case (A) its height
is at most2W^r<=2^(4r+1). In case (B) it is at most
2D_0^r+W16^(r-1).
Its formula is Q=2d^r-X^s G sum_(j=0)^(r-1) v_j X^j,
where D[i,j]=[GF]_(N+i-j)/2 is lower triangular with diagonal d,
h_i=a_(2r+1+i), and v=adj(D)h. For a source that is not eventually
periodic, N always exists. If the stated input prefixes and one of
their first-failure budgets (A) or (B) occur at unbounded lengths m
in one such source, the constructed actual levels are unbounded and
give the fixed rate c=9/2. If its signed-agreement
scores E_r<r/10 eventually, these selected levels also satisfy that
condition. In case (A), replacing23 by5 is valid when W<=8 and the same input
complexity hypothesis holds over5.

Rendering notes:

* The sign source is `a : ℕ → ℤ` with every `a j` equal to `1` or `-1`;
  "not eventually periodic" is the negation of `EventuallyPeriodic a`
  (some period `P ≥ 1` holds from some index on). `F` is the formal power
  series `PowerSeries.mk a`, `G` is a polynomial coerced into power series,
  and `[GF]_n` is `gf a G n`, the `n`-th coefficient of their product.
* `L_g(m)` is `Lg p a m`, the `sInf` of the orders of normalized recurrences
  (`e 0 = 1`, coefficients `e 1 ... e h`) on the `m` terms `g_2, ..., g_{m+1}`;
  the equation at zero-based term `k ≥ h` is `∑_{i ≤ h} e_i g_{k-i+2} = 0`
  over `ZMod p` (the convention of the sibling claims L805 and L811).
* The prime is carried as `p`: the card's prime is `p = 23`, and the card's
  closing sentence (replace 23 by 5 in case (A) when `W ≤ 8`, with the input
  complexity hypothesis and the unit condition on `G(0)` taken over 5) is
  the alternative `p = 5 ∧ W ≤ 8` of `Adm`; the alternative `p = 23`
  carries (A) `W ≤ 16` or (B). Every part of the statement is asserted for
  both admissible primes. "`G(0)` a unit modulo `p`" is `¬ (p : ℤ) ∣ G.coeff 0`.
* The input prefix is `Input p a G e m`: degree `e ≥ 2`, `G(0)` a unit,
  `G(1) = 0`, `m ≥ 2(e - 1)`, `L_g(m) = e - 1` and `[GF]_n = 0` for
  `e + 1 ≤ n ≤ m + 1`. "`N ≥ m + 2` is the first subsequent index with
  `[GF]_N` nonzero" is `FirstFailure a G m N`.
* The quantities `d_j = [GF]_{N+j}/2` are kept rational (`dq`), and so are
  `D`, `v` and `Q`, so that integrality is a genuine conclusion. The
  sum in (B), `∑_{j=1}^i |d_j| D_0^{j-1} 16^{i-j}`, is over `Finset.Icc 1 i`.
  The level is `r = N / 2` and `s = 2r + 1 - N`; `M_r` is `Mr a r` over `ℤ`,
  and `M_r e_0` appears as `Mr` applied to `Pi.single 0 1`.
* "`N - 2` is an actual jump index with level `⌈(N-1)/2⌉ = r`" is
  `L_g(N-2) < L_g(N-1)` together with `⌈((N-2+1 : ℕ) : ℚ)/2⌉₊ = r`.
  For the unbounded part the level of a jump at length `n ≥ 1`
  (`L_g(n-1) < L_g(n)`) is `⌈n/2⌉₊` (`ActualLevel`).
* "`D[i,j] = [GF]_{N+i-j}/2` is lower triangular with diagonal `d`" is the
  entrywise identity `Dmat i j = [GF]_{N+i-j}/2` for all `i, j < r`, where
  `Dmat` is defined with zeros above the diagonal and `d_{i-j}` on and
  below it; together with the integrality of the `d_i` and of `Q`.
* "`Q(1) = 2d^r` nonzero modulo `p`" is `Q.eval 1 = 2 d^r` together with
  `Q.eval 1` being an integer not divisible by `p`. "`M_r Q = 0`" is the
  `mulVec` of `M_r` with the coefficient vector on `0, ..., 2r`. The
  heights `‖Q‖_∞` are bounds on every coefficient; the bounds of (A) and
  (B) are asserted under the respective hypothesis.
* The ranks are `Matrix.rank` over `ZMod p` of `M_r` reduced mod `p` and of
  `MrOnes p a r`, `M_r` with an appended all-ones row.
* "Unbounded lengths `m`" is `∀ M, ∃ m ≥ M`, and the occurring input,
  first failure and budget are `Input`, `FirstFailure` and `Adm` for some
  `G`, `e`, `N`. The constructed levels `r = N / 2` are asserted to be
  unbounded actual levels, each carrying the same-level data of `Level`:
  ranks `r` and `r + 1` and an integral `Q` in `ker M_r` with `deg Q ≤ 2r`,
  `Q(1)` not divisible by `p` and height at most `2 ^ ((9/2) r)` (the fixed
  rate `c = 9/2`, independent of `G`, `e`, `m`, `N` and the source).
* `beta` is `Real.logb 2 (243 / 128)` and `E_r` is `score a r`, the `sSup`
  of the set `scoreSet a r` of the values `7R - beta(i+k)` over
  `i, k, R ≥ 1`, `σ ∈ {-1, 1}`, `i+k+R-1 ≤ 3r` and
  `a_{i+j} = σ a_{i+k+j}` for `0 ≤ j < R` (the set is finite and nonempty
  for `r ≥ 1`, so the `sSup` is its maximum). "`E_r < r/10` eventually" is
  `∃ R₀, ∀ r ≥ R₀, score a r < r / 10`; the selected levels are asserted to
  be unbounded and to satisfy `score a r < r / 10`.
-/
import Mathlib
import Collatz.Core

open Polynomial

namespace Collatz.L804

/-- `g_j = a_j - a_{j-1}`. -/
def g (a : ℕ → ℤ) (j : ℕ) : ℤ := a j - a (j - 1)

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

/-- The sequence `a` is eventually periodic: some period `P ≥ 1` holds from
some index on. -/
def EventuallyPeriodic (a : ℕ → ℤ) : Prop :=
  ∃ N P : ℕ, 1 ≤ P ∧ ∀ n, N ≤ n → a (n + P) = a n

/-- `[GF]_n`: the `n`-th coefficient of the product of `G` with the power
series `F = ∑ a_n X^n`. -/
noncomputable def gf (a : ℕ → ℤ) (G : ℤ[X]) (n : ℕ) : ℤ :=
  PowerSeries.coeff n ((G : PowerSeries ℤ) * PowerSeries.mk a)

/-- `W = ‖G‖₁`. -/
def W (G : ℤ[X]) : ℤ := ∑ j ∈ Finset.range (G.natDegree + 1), |G.coeff j|

/-- `d_i = [GF]_{N+i} / 2`, as a rational number. -/
noncomputable def dq (a : ℕ → ℤ) (G : ℤ[X]) (N i : ℕ) : ℚ :=
  ((gf a G (N + i) : ℤ) : ℚ) / 2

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
  C (2 * dq a G N 0 ^ r) - X ^ s * G.map (Int.castRingHom ℚ) *
    ∑ j : Fin r, C ((Dmat (dq a G N) r).adjugate.mulVec
      (((Mr a r).map (Int.cast : ℤ → ℚ)).mulVec (Pi.single 0 1)) j) * X ^ (j : ℕ)

/-- The input prefix: `G` of degree `e ≥ 2` with `G(0)` a unit modulo `p` and
`G(1) = 0`, `m ≥ 2(e-1)`, `L_g(m) = e - 1` over `F_p`, and `[GF]_n = 0` for
`e + 1 ≤ n ≤ m + 1`. -/
def Input (p : ℕ) (a : ℕ → ℤ) (G : ℤ[X]) (e m : ℕ) : Prop :=
  G.natDegree = e ∧ 2 ≤ e ∧ ¬ (p : ℤ) ∣ G.coeff 0 ∧ G.eval 1 = 0 ∧ 2 * (e - 1) ≤ m ∧
    Lg p a m = e - 1 ∧ ∀ n, e + 1 ≤ n → n ≤ m + 1 → gf a G n = 0

/-- `N ≥ m + 2` is the first index after the prefix with `[GF]_N ≠ 0`. -/
def FirstFailure (a : ℕ → ℤ) (G : ℤ[X]) (m N : ℕ) : Prop :=
  m + 2 ≤ N ∧ gf a G N ≠ 0 ∧ ∀ n, m + 2 ≤ n → n < N → gf a G n = 0

/-- Budget (B), at the level `r = N / 2`. -/
def BudgetB (a : ℕ → ℤ) (G : ℤ[X]) (N : ℕ) : Prop :=
  4 ≤ N / 2 ∧ 1 ≤ |dq a G N 0| ∧ |dq a G N 0| ≤ 16 ∧ W G ^ 2 ≤ 2 ^ (N / 2) ∧
    ∀ i, 1 ≤ i → i < N / 2 →
      ∑ j ∈ Finset.Icc 1 i, |dq a G N j| * |dq a G N 0| ^ (j - 1) * 16 ^ (i - j) ≤
        16 ^ i - |dq a G N 0| ^ i

/-- The admissible budgets: for `p = 23`, (A) `W ≤ 16` or (B); for `p = 5`,
case (A) with `W ≤ 8`. -/
def Adm (p : ℕ) (a : ℕ → ℤ) (G : ℤ[X]) (N : ℕ) : Prop :=
  (p = 23 ∧ (W G ≤ 16 ∨ BudgetB a G N)) ∨ (p = 5 ∧ W G ≤ 8)

/-- The standing hypotheses of the construction. -/
def Setting (p : ℕ) (a : ℕ → ℤ) (G : ℤ[X]) (e m N : ℕ) : Prop :=
  Input p a G e m ∧ FirstFailure a G m N ∧ Adm p a G N

/-- The conclusions of the construction at the first failure `N`, level
`r = N / 2` and shift `s = 2r + 1 - N`. -/
def Conclusion (p : ℕ) (a : ℕ → ℤ) (G : ℤ[X]) (N : ℕ) : Prop :=
  (∀ i j : Fin (N / 2), Dmat (dq a G N) (N / 2) i j = ((gf a G (N + i - j) : ℤ) : ℚ) / 2) ∧
  (∀ i, i < N / 2 → ∃ z : ℤ, dq a G N i = z) ∧
  (∃ z : ℤ, dq a G N 0 = z ∧ ¬ (p : ℤ) ∣ z) ∧
  Lg p a (N - 2) < Lg p a (N - 1) ∧ ⌈(((N - 2 + 1 : ℕ) : ℚ)) / 2⌉₊ = N / 2 ∧
  ((Mr a (N / 2)).map (Int.cast : ℤ → ZMod p)).rank = N / 2 ∧
  (MrOnes p a (N / 2)).rank = N / 2 + 1 ∧
  (∀ k, ∃ z : ℤ, (Q a (N / 2) G N (2 * (N / 2) + 1 - N)).coeff k = z) ∧
  (Q a (N / 2) G N (2 * (N / 2) + 1 - N)).natDegree ≤ 2 * (N / 2) ∧
  ((Mr a (N / 2)).map (Int.cast : ℤ → ℚ)).mulVec
    (fun k : Fin (2 * (N / 2) + 1) => (Q a (N / 2) G N (2 * (N / 2) + 1 - N)).coeff k) = 0 ∧
  (Q a (N / 2) G N (2 * (N / 2) + 1 - N)).eval 1 = 2 * dq a G N 0 ^ (N / 2) ∧
  (∃ z : ℤ, (Q a (N / 2) G N (2 * (N / 2) + 1 - N)).eval 1 = z ∧ ¬ (p : ℤ) ∣ z) ∧
  (∀ k, (((|(Q a (N / 2) G N (2 * (N / 2) + 1 - N)).coeff k| : ℚ)) : ℝ) ≤
    (2 : ℝ) ^ ((9 / 2 : ℝ) * (N / 2 : ℕ))) ∧
  (W G ≤ 16 → ∀ k, |(Q a (N / 2) G N (2 * (N / 2) + 1 - N)).coeff k| ≤ 2 * (W G : ℚ) ^ (N / 2) ∧
    2 * (W G : ℚ) ^ (N / 2) ≤ 2 ^ (4 * (N / 2) + 1)) ∧
  (BudgetB a G N → ∀ k, |(Q a (N / 2) G N (2 * (N / 2) + 1 - N)).coeff k| ≤
    2 * |dq a G N 0| ^ (N / 2) + (W G : ℚ) * 16 ^ (N / 2 - 1))

/-- `r` is the level of an actual difference-complexity jump at length `n ≥ 1`:
`L_g(n-1) < L_g(n)` and `r = ⌈n/2⌉`. -/
def ActualLevel (p : ℕ) (a : ℕ → ℤ) (r : ℕ) : Prop :=
  ∃ n, 1 ≤ n ∧ Lg p a (n - 1) < Lg p a n ∧ r = ⌈(n : ℚ) / 2⌉₊

/-- The same-level data at level `r`: an actual jump level, the ranks `r` and
`r + 1`, and an integral `Q` in `ker M_r` of degree at most `2r` with `Q(1)`
nonzero modulo `p` and height at most `2 ^ ((9/2) r)`. -/
def Level (p : ℕ) (a : ℕ → ℤ) (r : ℕ) : Prop :=
  ActualLevel p a r ∧
  ((Mr a r).map (Int.cast : ℤ → ZMod p)).rank = r ∧ (MrOnes p a r).rank = r + 1 ∧
  ∃ Q : ℚ[X], (∀ k, ∃ z : ℤ, Q.coeff k = z) ∧ Q.natDegree ≤ 2 * r ∧
    ((Mr a r).map (Int.cast : ℤ → ℚ)).mulVec (fun k : Fin (2 * r + 1) => Q.coeff k) = 0 ∧
    (∃ z : ℤ, Q.eval 1 = z ∧ ¬ (p : ℤ) ∣ z) ∧
    ∀ k, (((|Q.coeff k| : ℚ)) : ℝ) ≤ (2 : ℝ) ^ ((9 / 2 : ℝ) * r)

/-- `beta = log_2(243/128)`. -/
noncomputable def beta : ℝ := Real.logb 2 (243 / 128)

/-- The values `7R - beta(i+k)` over `i, k, R ≥ 1` and `sigma ∈ {-1, 1}` with
`i + k + R - 1 ≤ 3r` and `a_{i+j} = sigma a_{i+k+j}` for `0 ≤ j < R`. -/
def scoreSet (a : ℕ → ℤ) (r : ℕ) : Set ℝ :=
  {x | ∃ i k t : ℕ, 1 ≤ i ∧ 1 ≤ k ∧ 1 ≤ t ∧ i + k + t - 1 ≤ 3 * r ∧
    ∃ σ : ℤ, (σ = 1 ∨ σ = -1) ∧ (∀ j, j < t → a (i + j) = σ * a (i + k + j)) ∧
      x = 7 * (t : ℝ) - beta * ((i : ℝ) + k)}

/-- `E_r`: the maximum of `scoreSet a r`. -/
noncomputable def score (a : ℕ → ℤ) (r : ℕ) : ℝ :=
  sSup (scoreSet a r)

/-- The full claim, for `p = 23` (and `p = 5` in case (A) with `W ≤ 8`), over
every sign source: the construction at a first failure; the existence of `N`
for a source that is not eventually periodic; and, for such a source in which
the input prefixes and budgets occur at unbounded lengths, the unbounded actual
levels with the fixed rate `9/2`, which are also low-score when `E_r < r/10`
eventually. -/
def statement : Prop :=
  (∀ (p : ℕ) (a : ℕ → ℤ) (G : ℤ[X]) (e m N : ℕ), (p = 23 ∨ p = 5) →
    (∀ j, a j = 1 ∨ a j = -1) → Setting p a G e m N → Conclusion p a G N) ∧
  (∀ (p : ℕ) (a : ℕ → ℤ) (G : ℤ[X]) (e m : ℕ), (p = 23 ∨ p = 5) →
    (∀ j, a j = 1 ∨ a j = -1) → ¬ EventuallyPeriodic a → Input p a G e m →
      ∃ N, FirstFailure a G m N) ∧
  (∀ (p : ℕ) (a : ℕ → ℤ), (p = 23 ∨ p = 5) → (∀ j, a j = 1 ∨ a j = -1) →
    ¬ EventuallyPeriodic a →
    (∀ M : ℕ, ∃ m, M ≤ m ∧ ∃ (G : ℤ[X]) (e N : ℕ), Setting p a G e m N) →
      (∀ R : ℕ, ∃ r, R ≤ r ∧ Level p a r) ∧
      ((∃ R₀ : ℕ, ∀ r, R₀ ≤ r → score a r < (r : ℝ) / 10) →
        ∀ R : ℕ, ∃ r, R ≤ r ∧ Level p a r ∧ score a r < (r : ℝ) / 10))

end Collatz.L804
