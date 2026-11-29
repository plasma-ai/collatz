/-
Collatz/G1Tower/L11697_TernaryGuardedSourceCoset/Statement.lean -- the
statement of claim L11697 (ternary guarded source coset).

Wiki claim: wiki/theory/g1_tower/L11697_ternary_guarded_source_coset.
Statement field: Use d=16, m=3r, n=2r, L=m+n+1, c_i, F, z and E as in L11696.
Let h_j=j(m+n-j), q_j=2^(mj)a_j/3^h_j, Q=sum_(j=0)^n q_j X^j,
P=[QF]_(<=m), and Lambda={a in Z^(n+1):
v2([X^k]QF)+(d+2)k>=E for all k>m}.
Set H=max_(0<=j<=n)[h_j+c_(m-j)+(d+1)m], H_Q=n(m+d+1)-d,
G=H-H_Q, ell(a)=3^H P(z), and
Xi_r={a in Lambda:a_0=1, ell(a)=3^(G-1) modulo 3^G}.
For every integer r>=1, G>0 and Xi_r is nonempty.
For every a in Xi_r, put (Araw,Braw)=(3^(H+d)Q(z),3^H P(z)),
g=gcd(Araw,Braw)>0, and (A,B)=(Araw/g,Braw/g).
Then g is odd, 3 divides A, 3 does not divide B, and Au+B is nonzero
for every ordinary integer u. With W=sum_(j=0)^n abs(q_j)z^j,
max(abs(A),abs(B))<=3^[n(m+d+1)+1]W.
Every ordinary source realizing the complete L-row native prefix satisfies
v2(Au_0+B)>=E. Thus its precision-height gain is at least
E-(log2 3)[n(m+d+1)+1]-log2 W.
No cofinal upper bound on W in this specified coset is asserted.

Rendering notes:

* The objects "as in L11696" are the L11696 statement-module definitions
  (`dd`, `cexp`, `fcoef`, `zz`, `Eex`, `alpha`, `coeffQ`, `gcoef`,
  `truncProd`, `Realizes`, `v2Ge`), imported unchanged; `m = 3r`,
  `n = 2r`, `L = m + n + 1 = 5r + 1`. `Q` is `coeffQ m n a` (its jth
  coefficient is `q_j = 2^(mj) a_j / 3^(h_j)`), `P` is
  `truncProd m (coeffQ m n a)` and `[X^k]QF` is `gcoef (coeffQ m n a) k`.
* An integer vector `a in Z^(n+1)` is `a : ℕ → ℤ`; only `a j` with
  `j ≤ n` enter `Q`, so the coordinates beyond `n` are irrelevant.
* `h_j` is `hh m n j`; `H` is `Hmax r`, the maximum (`Finset.sup` over
  `j ∈ [0, n]`, natural-number valued, with `m - j` exact since `j ≤ n ≤ m`);
  `H_Q` is `HQ r` and `G = H - H_Q` is `Gex r`, both natural numbers with
  truncated subtraction (the conjunct `0 < Gex r` then says `H_Q < H`).
* `v2(x) + (d+2)k >= E` with `v2(0) = infinity` is `v2GeQ x (E - (d+2)k)`:
  `x = 0` or `E - (d+2)k ≤ padicValRat 2 x`. `Lambda` is `Lam r a`.
* `ell(a) = 3^H P(z)` is `ell r a`, a rational. "`ell(a) = 3^(G-1)` modulo
  `3^G`" is: `ell r a` is an integer `t` with `t ≡ 3^(G-1) [ZMOD 3^G]`.
  `Xi_r` is the predicate `Xi r a`; "`Xi_r` is nonempty" is `∃ a, Xi r a`.
* "Put `(Araw, Braw) = (3^(H+d) Q(z), 3^H P(z))`" asserts that these two
  rationals are integers: `Result r a` says there are integers `Araw`,
  `Braw` equal to them. `g`, `A`, `B` are then any integers with
  `g = gcd(Araw, Braw)`, `A = Araw / g`, `B = Braw / g` (exact division).
* `W = ∑_{j ≤ n} |q_j| z^j` is the real number `Wsum r a`. `log2` is
  `Real.logb 2` and `log2 3` is `alpha`.
* "Every ordinary source realizing the complete L-row native prefix" is
  `Realizes (3r + 2r + 1) u0` (an arbitrary integer source `u0`, as in
  L11696). "Its precision-height gain is at least ..." is read as the
  inequality `E - alpha*[n(m+d+1)+1] - log2 W ≤ E - log2 max(|A|,|B|)`,
  the certified precision `E` minus the logarithmic height, stated for each
  such source together with its `v2` bound.
* The closing sentence (no cofinal upper bound on `W` is asserted) is a
  non-assertion and is not stated.
-/
import Collatz.G1Tower.L11696_ModularSourceImage.Statement

namespace Collatz.L11697

open Collatz.L11696 Polynomial

/-- `h_j = j(m+n-j)`. -/
def hh (m n j : ℕ) : ℕ := j * (m + n - j)

/-- `H = max_(0<=j<=n) [h_j + c_(m-j) + (d+1)m]` at `m = 3r`, `n = 2r`. -/
def Hmax (r : ℕ) : ℕ :=
  (Finset.range (2 * r + 1)).sup fun j =>
    hh (3 * r) (2 * r) j + cexp (3 * r - j) + (dd + 1) * (3 * r)

/-- `H_Q = n(m+d+1) - d` at `m = 3r`, `n = 2r`. -/
def HQ (r : ℕ) : ℕ := 2 * r * (3 * r + dd + 1) - dd

/-- `G = H - H_Q`. -/
def Gex (r : ℕ) : ℕ := Hmax r - HQ r

/-- `v2(x) >= e` for a rational `x`, with `v2(0) = infinity`. -/
def v2GeQ (x : ℚ) (e : ℤ) : Prop := x = 0 ∨ e ≤ padicValRat 2 x

/-- `Lambda`: `v2([X^k]QF) + (d+2)k >= E` for all `k > m`. -/
def Lam (r : ℕ) (a : ℕ → ℤ) : Prop :=
  ∀ k : ℕ, 3 * r < k →
    v2GeQ (gcoef (coeffQ (3 * r) (2 * r) a) k)
      ((Eex (3 * r) (2 * r) : ℤ) - ((dd : ℤ) + 2) * k)

/-- `ell(a) = 3^H P(z)`. -/
noncomputable def ell (r : ℕ) (a : ℕ → ℤ) : ℚ :=
  (3 : ℚ) ^ Hmax r * (truncProd (3 * r) (coeffQ (3 * r) (2 * r) a)).eval zz

/-- `Xi_r`: the unit-head coset `a_0 = 1`, `ell(a) = 3^(G-1)` modulo `3^G`. -/
def Xi (r : ℕ) (a : ℕ → ℤ) : Prop :=
  Lam r a ∧ a 0 = 1 ∧
    ∃ t : ℤ, ell r a = t ∧ t ≡ 3 ^ (Gex r - 1) [ZMOD 3 ^ Gex r]

/-- `W = ∑_(j<=n) |q_j| z^j`. -/
noncomputable def Wsum (r : ℕ) (a : ℕ → ℤ) : ℝ :=
  ((∑ j ∈ Finset.range (2 * r + 1),
    |(coeffQ (3 * r) (2 * r) a).coeff j| * zz ^ j : ℚ) : ℝ)

/-- The conclusions for a member `a` of `Xi_r`. -/
def Result (r : ℕ) (a : ℕ → ℤ) : Prop :=
  ∃ Araw Braw : ℤ,
    (Araw : ℚ) = (3 : ℚ) ^ (Hmax r + dd) * (coeffQ (3 * r) (2 * r) a).eval zz ∧
    (Braw : ℚ) = (3 : ℚ) ^ Hmax r * (truncProd (3 * r) (coeffQ (3 * r) (2 * r) a)).eval zz ∧
    ∀ g A B : ℤ, g = (Int.gcd Araw Braw : ℤ) → A = Araw / g → B = Braw / g →
      0 < g ∧ Odd g ∧ 3 ∣ A ∧ ¬ 3 ∣ B ∧ (∀ u : ℤ, A * u + B ≠ 0) ∧
      ((max |A| |B| : ℤ) : ℝ) ≤ (3 : ℝ) ^ (2 * r * (3 * r + dd + 1) + 1) * Wsum r a ∧
      ∀ u0 : ℤ, Realizes (3 * r + 2 * r + 1) u0 →
        v2Ge (A * u0 + B) (Eex (3 * r) (2 * r) : ℤ) ∧
        (Eex (3 * r) (2 * r) : ℝ) - alpha * ((2 * r * (3 * r + dd + 1) + 1 : ℕ) : ℝ)
            - Real.logb 2 (Wsum r a)
          ≤ (Eex (3 * r) (2 * r) : ℝ) - Real.logb 2 ((max |A| |B| : ℤ) : ℝ)

/-- The full claim. -/
def statement : Prop :=
  ∀ r : ℕ, 1 ≤ r →
    0 < Gex r ∧ (∃ a, Xi r a) ∧ ∀ a, Xi r a → Result r a

end Collatz.L11697
