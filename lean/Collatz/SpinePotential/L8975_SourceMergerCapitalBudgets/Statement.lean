/-
Collatz/SpinePotential/L8975_SourceMergerCapitalBudgets/Statement.lean --
the statement of claim L8975 (source merger capital budgets).

Wiki claim: wiki/theory/spine_potential/L8975_source_merger_capital_budgets.
Statement field: For the positive shortcut map T(x)=x/2 for even x and (3x+1)/2 for odd x
on the positive integers, let s=1/4, lambda_t(x)=3^o_t(x)/2^t with o_t(x)
the number of odd states among x,...,T^(t-1)(x),
v(x)=2^v_3(x+1)/(x+1)^(5/4), ell(x)=max(1,floor(log_2 x)),
R(x)=T^ell(x)(x), r(x)=lambda_ell(x)(x)^s and
(Ga)(y)=sum_(R(x)=y)r(x)a(x). For p>1 put
b_g(x)=(G^g v)(x)/x^s, d(x)=r(x)(x/R(x))^s<=1, Z=sum_x b_0(x),
(Q_p b)(y)=(sum_(R(x)=y)d(x)^p b(x)^p)^(1/p),
D_g(y)=b_(g+1)(y)^p-(Q_p b_g)(y)^p and delta_g(y)=b_(g+1)(y)-(Q_p b_g)(y).
Then sum_(g,y)D_g(y)<=Z^p-sum_x b_0(x)^p and
sum_(g,y)delta_g(y)<=(1-1/p)[Z log Z-sum_x b_0(x)log b_0(x)]<infinity.
The same inequalities hold for every finite original-source restriction,
with its unchanged prices. These are unweighted injection budgets, not Green bounds.

Rendering notes:

* Positive integers are `ℕ+`; the map `T` is Core's `collatzT` on the
  underlying natural numbers. `R x` is `Nat.toPNat'` of the orbit point
  `T^ell(x)(x)` (always positive, so the junk value of `toPNat'` at 0 is
  never used). `ell x` is `max 1 (Nat.log 2 x)`, the floor of `log_2 x`.
* `o_t(x)` is `oddStates t x`, the number of `i < t` with `T^i(x)` odd;
  `lambda_t(x)` is `lam t x`; `s = 1/4` is written out as `(1/4 : ℝ)`.
  `v` is `vw`, with `2 ^ v_3(x+1)` and `(x+1)^(5/4)` read in ℝ.
* `(G a)(y)` is a real `tsum` over the fibre `{x // R x = y}`. A real
  `tsum` of a non-summable family is 0, so `Budgets` records, as its
  first two parts, that every series entering `G^g`, and every series
  entering `Q_p b_g`, is summable (the sums "sum_(R(x)=y)" are finite).
* `b_g` is `b g w` for a source weight `w` (`w = vw` for the full claim,
  so `b g vw x = (G^g v)(x) / x^s`); `G^[g]` is the `g`-fold iterate.
  `d` is `d`; the card's displayed `d(x) <= 1` is the first conjunct of
  `statement`. `Z` is `sum_x b_0(x)`, a `tsum`.
* "sum_(g,y)" is the `tsum` over `ℕ × ℕ+`. Each inequality is stated
  together with the summability of its left family (a real `tsum` of a
  non-summable family would be 0), and "<infinity" for the entropy
  bound is the summability of `x ↦ b_0(x) log b_0(x)` (so that the
  bracket is a finite real number), together with `Z < infinity`, the
  summability of `b_0`; the summability of `b_0^p` is stated too.
  `Real.log 0 = 0` realises the convention `0 log 0 = 0`.
* The quantifier "p > 1" is a real `p` with `1 < p`; powers with real
  exponent are `Real.rpow`, and `(Q_p b)(y)^p` is the card's `p`-th power
  of the `p`-norm.
* "Every finite original-source restriction" is `restrict F vw` for every
  `F : Finset ℕ+`: the source weight `v` is replaced by `v` on `F` and 0
  off `F`, while `R`, `r` and `d` (the prices) are unchanged; then
  `b_0`, `Z`, `b_g`, `D_g`, `delta_g` are all recomputed from the
  restricted weight by the same definitions. The same predicate
  `Budgets p w` is applied to `w = vw` and `w = restrict F vw`.
-/
import Mathlib
import Collatz.Core

namespace Collatz.L8975

/-- `o_t(x)`: the number of odd states among `x, …, T^(t-1)(x)`. -/
def oddStates (t x : ℕ) : ℕ :=
  ((Finset.range t).filter (fun i => collatzT^[i] x % 2 = 1)).card

/-- `lambda_t(x) = 3^(o_t(x)) / 2^t`. -/
noncomputable def lam (t x : ℕ) : ℝ :=
  (3 : ℝ) ^ oddStates t x / (2 : ℝ) ^ t

/-- `v(x) = 2^(v_3(x+1)) / (x+1)^(5/4)`. -/
noncomputable def vw (x : ℕ+) : ℝ :=
  (2 : ℝ) ^ padicValNat 3 ((x : ℕ) + 1) / (((x : ℕ) + 1 : ℕ) : ℝ) ^ (5 / 4 : ℝ)

/-- `ell(x) = max(1, floor(log_2 x))`. -/
def ell (x : ℕ+) : ℕ :=
  max 1 (Nat.log 2 (x : ℕ))

/-- `R(x) = T^(ell(x))(x)`. -/
def R (x : ℕ+) : ℕ+ :=
  Nat.toPNat' (collatzT^[ell x] (x : ℕ))

/-- `r(x) = lambda_(ell(x))(x)^s` with `s = 1/4`. -/
noncomputable def r (x : ℕ+) : ℝ :=
  lam (ell x) (x : ℕ) ^ (1 / 4 : ℝ)

/-- `(G a)(y) = sum_(R(x)=y) r(x) a(x)`. -/
noncomputable def G (a : ℕ+ → ℝ) (y : ℕ+) : ℝ :=
  ∑' x : {x : ℕ+ // R x = y}, r x * a x

/-- `b_g(x) = (G^g w)(x) / x^s` for the source weight `w`. -/
noncomputable def b (g : ℕ) (w : ℕ+ → ℝ) (x : ℕ+) : ℝ :=
  (G^[g] w) x / ((x : ℕ) : ℝ) ^ (1 / 4 : ℝ)

/-- `d(x) = r(x) (x / R(x))^s`. -/
noncomputable def d (x : ℕ+) : ℝ :=
  r x * (((x : ℕ) : ℝ) / ((R x : ℕ) : ℝ)) ^ (1 / 4 : ℝ)

/-- `(Q_p b)(y) = (sum_(R(x)=y) d(x)^p b(x)^p)^(1/p)`. -/
noncomputable def Qp (p : ℝ) (f : ℕ+ → ℝ) (y : ℕ+) : ℝ :=
  (∑' x : {x : ℕ+ // R x = y}, (d x * f x) ^ p) ^ (1 / p)

/-- `D_g(y) = b_(g+1)(y)^p - (Q_p b_g)(y)^p`. -/
noncomputable def Dg (p : ℝ) (w : ℕ+ → ℝ) (g : ℕ) (y : ℕ+) : ℝ :=
  b (g + 1) w y ^ p - Qp p (b g w) y ^ p

/-- `delta_g(y) = b_(g+1)(y) - (Q_p b_g)(y)`. -/
noncomputable def delg (p : ℝ) (w : ℕ+ → ℝ) (g : ℕ) (y : ℕ+) : ℝ :=
  b (g + 1) w y - Qp p (b g w) y

/-- The source weight `w` restricted to the finite set `F` of original
sources (the prices `r`, `d`, `R` are unchanged). -/
noncomputable def restrict (F : Finset ℕ+) (w : ℕ+ → ℝ) (x : ℕ+) : ℝ :=
  if x ∈ F then w x else 0

/-- The budgets for the source weight `w` and exponent `p`: well-definedness
of the sums, the capital budget, and the entropy budget. -/
def Budgets (p : ℝ) (w : ℕ+ → ℝ) : Prop :=
  (∀ (g : ℕ) (y : ℕ+),
      Summable (fun x : {x : ℕ+ // R x = y} => r x * (G^[g] w) x)) ∧
  (∀ (g : ℕ) (y : ℕ+),
      Summable (fun x : {x : ℕ+ // R x = y} => (d x * b g w x) ^ p)) ∧
  Summable (b 0 w) ∧
  Summable (fun x => b 0 w x ^ p) ∧
  Summable (fun x => b 0 w x * Real.log (b 0 w x)) ∧
  Summable (fun gy : ℕ × ℕ+ => Dg p w gy.1 gy.2) ∧
  ∑' gy : ℕ × ℕ+, Dg p w gy.1 gy.2 ≤
    (∑' x, b 0 w x) ^ p - ∑' x, b 0 w x ^ p ∧
  Summable (fun gy : ℕ × ℕ+ => delg p w gy.1 gy.2) ∧
  ∑' gy : ℕ × ℕ+, delg p w gy.1 gy.2 ≤
    (1 - 1 / p) * ((∑' x, b 0 w x) * Real.log (∑' x, b 0 w x) -
      ∑' x, b 0 w x * Real.log (b 0 w x))

/-- Claim L8975: `d <= 1`, and the budgets hold for every `p > 1`, for the
full source weight `v` and for every finite original-source restriction
of it. -/
def statement : Prop :=
  (∀ x : ℕ+, d x ≤ 1) ∧
    ∀ p : ℝ, 1 < p → Budgets p vw ∧ ∀ F : Finset ℕ+, Budgets p (restrict F vw)

end Collatz.L8975
