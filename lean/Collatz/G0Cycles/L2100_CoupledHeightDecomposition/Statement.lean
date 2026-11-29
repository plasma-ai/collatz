/-
Collatz/G0Cycles/L2100_CoupledHeightDecomposition/Statement.lean -- the
statement of claim L2100 (coupled height decomposition).

Wiki claim: wiki/theory/g0_cycles/L2100_coupled_height_decomposition.
Statement field: Let w be a positive exponent word of length 2t and total 2a, with
D=2^a-3^t>0 and M=2^a+3^t. Let x be its rational literal +1 cycle,
h_i=sum_(j=0)^(t-1) w_(i+j)-a, H_i=|h_i|, m_i=min(h_i,0),
S_i=2^(-m_i)(x_i+2^h_i x_(i+t)), U_i=2^(-m_i)(x_i-2^h_i x_(i+t)),
alpha_i=w_i+m_(i+1)-m_i, and beta_i=alpha_i+H_(i+1)-H_i.
Both alpha and beta are positive t-periodic words of total a.
Choose s_i=sign(h_i) at nonzero heights and any antiperiodic signs at zero.
For g=alpha,beta, let z^g be the unique t-periodic solution with forcing 1,
and y^g the unique antiperiodic solution with forcing s_i.
Then S_i=z^alpha_i+2^H_i z^beta_i and
U_i=y^alpha_i-2^H_i y^beta_i. In particular,
D S_0=rho(alpha)+2^H_0 rho(beta) and
M U_0=-rho_s(alpha)+2^H_0 rho_s(beta).
These identities do not require integrality of the rational source.

Rendering notes:

* Words and sequences are read cyclically as functions `ℕ → _`:
  `w : ℕ → ℕ` with `w (i + 2t) = w i`, positive letters, and
  `∑ i < 2t, w i = 2a`; `D > 0` is `3 ^ t < 2 ^ a` and, as rational
  numbers, `D = 2 ^ a - 3 ^ t`, `M = 2 ^ a + 3 ^ t`.
* "Its rational literal +1 cycle" is the rational sequence
  `x : ℕ → ℚ` with `x (i + 2t) = x i` and
  `2 ^ w_i * x_(i+1) = 3 * x_i + 1` (`Rec w 1 x`); the statement
  quantifies over every such `x` (it is unique because
  `2^(2a) ≠ 3^(2t)`), and nothing is assumed about its integrality.
* `h_i` is `height` (an integer), `H_i` is `absHeight`, `m_i` is
  `lowHeight`; `2 ^ (-m_i)` and `2 ^ h_i` are integer powers in `ℚ`.
  `alpha`, `beta` are integer-valued sequences; the "positive
  t-periodic words of total a" clause is `IsPosPerWord`.
* The recurrence "unrolled" in the prose, `2^g_i v_(i+1) = 3 v_i + c_i`,
  is `Rec g c v`. "The unique t-periodic solution with forcing 1" is
  `IsPerSol t g z` (`z_(i+t) = z_i`, forcing `1`); "the unique
  antiperiodic solution with forcing s_i" is `IsAntiSol t s g y`
  (`y_(i+t) = - y_i`, forcing `s_i`). Existence and uniqueness are
  both stated (`∃!`), and the two identities are stated for every
  such solution.
* The signs `s` are `s : ℕ → ℤ` with values in `{1, -1}`,
  `s_i = Int.sign h_i` at nonzero heights, and `s_(i+t) = - s_i`
  (at zero heights `h_(i+t) = 0` too, so the antiperiodic choice is
  free there).
* `rho_c(g) = ∑_{j<n} 3^(n-1-j) 2^(G_j) c_j` with `G_j = ∑_{k<j} g_k`
  and `n = t` the period is `rhoForced g c t`; `rho(g) = rho_1(g)` is
  forcing `1` and `rho_s(g)` is forcing `s`.
-/
import Mathlib.Algebra.BigOperators.Intervals
import Mathlib.Algebra.Order.Group.Int
import Mathlib.Data.Rat.Defs
import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Algebra.GroupWithZero.Basic

namespace Collatz.L2100

/-- The signed height `h_i = ∑_{j<t} w_(i+j) - a`. -/
def height (w : ℕ → ℕ) (t a i : ℕ) : ℤ :=
  (∑ j ∈ Finset.range t, (w (i + j) : ℤ)) - a

/-- The absolute height `H_i = |h_i|`. -/
def absHeight (w : ℕ → ℕ) (t a i : ℕ) : ℤ :=
  |height w t a i|

/-- The negative part `m_i = min(h_i, 0)`. -/
def lowHeight (w : ℕ → ℕ) (t a i : ℕ) : ℤ :=
  min (height w t a i) 0

/-- The sum half coordinate `S_i = 2^(-m_i)(x_i + 2^h_i x_(i+t))`. -/
def sumHalf (w : ℕ → ℕ) (x : ℕ → ℚ) (t a i : ℕ) : ℚ :=
  2 ^ (-lowHeight w t a i) * (x i + 2 ^ height w t a i * x (i + t))

/-- The difference half coordinate `U_i = 2^(-m_i)(x_i - 2^h_i x_(i+t))`. -/
def difHalf (w : ℕ → ℕ) (x : ℕ → ℚ) (t a i : ℕ) : ℚ :=
  2 ^ (-lowHeight w t a i) * (x i - 2 ^ height w t a i * x (i + t))

/-- The first normalized exponent `alpha_i = w_i + m_(i+1) - m_i`. -/
def alpha (w : ℕ → ℕ) (t a i : ℕ) : ℤ :=
  w i + lowHeight w t a (i + 1) - lowHeight w t a i

/-- The second normalized exponent
`beta_i = alpha_i + H_(i+1) - H_i`. -/
def beta (w : ℕ → ℕ) (t a i : ℕ) : ℤ :=
  alpha w t a i + absHeight w t a (i + 1) - absHeight w t a i

/-- `Rec g c v`: `2^g_i v_(i+1) = 3 v_i + c_i` for all `i`. -/
def Rec (g : ℕ → ℤ) (c v : ℕ → ℚ) : Prop :=
  ∀ i, 2 ^ g i * v (i + 1) = 3 * v i + c i

/-- `v` is a `t`-periodic solution of the recurrence of `g` with
forcing `1`. -/
def IsPerSol (t : ℕ) (g : ℕ → ℤ) (v : ℕ → ℚ) : Prop :=
  (∀ i, v (i + t) = v i) ∧ Rec g (fun _ => 1) v

/-- `v` is a `t`-antiperiodic solution of the recurrence of `g` with
forcing `s`. -/
def IsAntiSol (t : ℕ) (s : ℕ → ℤ) (g : ℕ → ℤ) (v : ℕ → ℚ) : Prop :=
  (∀ i, v (i + t) = -v i) ∧ Rec g (fun i => (s i : ℚ)) v

/-- A positive `t`-periodic word of total `a`. -/
def IsPosPerWord (t a : ℕ) (g : ℕ → ℤ) : Prop :=
  (∀ i, 0 < g i) ∧ (∀ i, g (i + t) = g i) ∧ ∑ i ∈ Finset.range t, g i = a

/-- `rho_c(g) = ∑_{j<n} 3^(n-1-j) 2^(G_j) c_j` with
`G_j = ∑_{k<j} g_k`. -/
def rhoForced (g : ℕ → ℤ) (c : ℕ → ℚ) (n : ℕ) : ℚ :=
  ∑ j ∈ Finset.range n, 3 ^ (n - 1 - j) * 2 ^ (∑ k ∈ Finset.range j, g k) * c j

/-- The full claim: for every positive exponent word `w` of length `2t` and
total `2a` with `D > 0`, every rational literal `+1` cycle `x` and every
admissible choice of signs `s`: `alpha`, `beta` are positive `t`-periodic
words of total `a`, the four normalized solutions exist and are unique,
`S_i`, `U_i` decompose through them, and the numerator identities hold. -/
def statement : Prop :=
  ∀ (t a : ℕ) (w : ℕ → ℕ) (x : ℕ → ℚ) (s : ℕ → ℤ),
    (∀ i, 1 ≤ w i) → (∀ i, w (i + 2 * t) = w i) →
    ∑ i ∈ Finset.range (2 * t), w i = 2 * a →
    3 ^ t < 2 ^ a →
    (∀ i, x (i + 2 * t) = x i) → Rec (fun i => (w i : ℤ)) (fun _ => 1) x →
    (∀ i, s i = 1 ∨ s i = -1) →
    (∀ i, height w t a i ≠ 0 → s i = Int.sign (height w t a i)) →
    (∀ i, s (i + t) = -s i) →
    IsPosPerWord t a (alpha w t a) ∧ IsPosPerWord t a (beta w t a) ∧
    (∃! z, IsPerSol t (alpha w t a) z) ∧ (∃! z, IsPerSol t (beta w t a) z) ∧
    (∃! y, IsAntiSol t s (alpha w t a) y) ∧ (∃! y, IsAntiSol t s (beta w t a) y) ∧
    ∀ zα zβ yα yβ : ℕ → ℚ,
      IsPerSol t (alpha w t a) zα → IsPerSol t (beta w t a) zβ →
      IsAntiSol t s (alpha w t a) yα → IsAntiSol t s (beta w t a) yβ →
      (∀ i, sumHalf w x t a i = zα i + 2 ^ absHeight w t a i * zβ i) ∧
      (∀ i, difHalf w x t a i = yα i - 2 ^ absHeight w t a i * yβ i) ∧
      ((2 : ℚ) ^ a - 3 ^ t) * sumHalf w x t a 0 =
        rhoForced (alpha w t a) (fun _ => 1) t +
          2 ^ absHeight w t a 0 * rhoForced (beta w t a) (fun _ => 1) t ∧
      ((2 : ℚ) ^ a + 3 ^ t) * difHalf w x t a 0 =
        -rhoForced (alpha w t a) (fun i => (s i : ℚ)) t +
          2 ^ absHeight w t a 0 * rhoForced (beta w t a) (fun i => (s i : ℚ)) t

end Collatz.L2100
