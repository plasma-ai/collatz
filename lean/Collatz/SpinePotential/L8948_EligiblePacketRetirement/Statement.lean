/-
Collatz/SpinePotential/L8948_EligiblePacketRetirement/Statement.lean -- the
statement of claim L8948 (eligible packet retirement).

Wiki claim: wiki/theory/spine_potential/L8948_eligible_packet_retirement.
Statement field: For u,K of L8945 set F(y)=sup_(T^t(n)=y,3^(5o_t(n))<=(y+1)^12)u(n)lambda_t(n)^(1/4), f=F^4, a(x)=3/2 for odd x and 1/2 for even x, and D={x:a(x)f(x)>f(Tx)}. Then v<=F<=K and F(y)<=13*2^(1/4)(y+1)^(9/80). Every source has a first eligibility exit sigma(n)<=15log_2(n+1)+1; z_n=T^sigma(n)(n) satisfies z_n+1<=(3/2)(n+1)^10. For x in D, choose the least source and then least time attaining F(x). Different x have different chosen sources n, x is their first-exit edge, and r_x=a(x)f(x)=u(n)^4lambda_sigma(n)(n). With z_x=Tx and w(y)=(y+1)^(4/5), sum_(x in D, chosen n>=N)r_x/w(z_x)<=(6/5)13^4N^(-5/2), and the same sum with factor (z_x+1)^(1/8) is at most (16/5)13^4N^(-5/4), for N>=1. These are birth budgets only; no bound on subsequent amplification is asserted.

Rendering notes:

* `T` is `collatzT`; `u`, `v`, `lambda_t(n)`, `o_t(n)` and `K` are `u n`,
  `v n`, `lam t n`, `oddCount t n` of claim L8943 and `K y` of claim L8945,
  whose conventions are inherited; the sources `n` and the sources of the
  pairs `(n, t)` are the positive integers (`1 ≤ n`), and `val (n, t)` is
  `u(n) lambda_t(n)^(1/4)` of L8945.
* A pair `(n, t)` is eligible, `Eligible n t`, when
  `3^(5 o_t(n)) ≤ (T^t(n) + 1)^12` (an inequality in `ℕ`). `eligSet y` is
  the set of the values `val (n, t)` over the eligible pairs with `1 ≤ n`
  and `T^t(n) = y`, and `F y` is its real supremum `sSup`; for `y = 0` the
  set is empty and `F 0 = 0`. `f = F^4`, `a` is `a`, and `D` is the set
  `{x | f(Tx) < a(x) f(x)}`. The inequalities `v ≤ F ≤ K` and the bound
  on `F` are stated for every `y`, with real powers.
* The first exit of a source is `IsFirstExit n σ`: the time `σ` is
  ineligible and every earlier time is eligible, so `σ` is the least
  ineligible time (it is unique and `σ ≥ 1` for `n ≥ 1`). The bounds
  `σ ≤ 15 log_2(n+1) + 1` (`Real.logb 2`) and
  `z_n + 1 ≤ (3/2)(n+1)^10` with `z_n = T^σ(n)` are stated in `ℝ`.
* "Choose the least source and then least time attaining `F(x)`" is
  `IsChosen x p`: `p = (n, t)` is an eligible pair with `1 ≤ n`,
  `T^t(n) = x` and `val p = F x`, least among such pairs in the
  lexicographic order (`n` first, then `t`). The claim asserts that a
  chosen pair exists for every `x ∈ D` (it is then unique, by leastness),
  and `chosenPair x` is a chosen pair (`Classical.epsilon`, chosen
  pair whenever one exists). "Chosen source" is `(chosenPair x).1`.
* "`x` is the first-exit edge of `n`" is: `σ(n) = t + 1`
  (`IsFirstExit n (t + 1)`), `T^t(n) = x`, and `T^(t+1)(n) = T x = z_x`
  (so `z_x = z_n`). `r_x` is `r x = a(x) f(x)`, and the displayed
  identity is `r x = u(n)^4 lambda_σ(n)(n)` with `σ(n) = t + 1`.
  "Different `x` have different chosen sources" is that `x ↦
  (chosenPair x).1` is injective on `D`.
* `w` is `w y = (y+1)^(4/5)` (real power). The two sums run over
  `x : ℕ` in the extended nonnegative reals, as the sum over `x ∈ D`
  with chosen source `≥ N` (an indicator of the set
  `D ∩ {x | N ≤ (chosenPair x).1}`) of
  `ofReal (r_x / w(z_x))` respectively
  `ofReal (r_x / w(z_x) * (z_x + 1)^(1/8))`, with `z_x = T x`; their
  bounds are `ofReal` of the displayed constants times `N^(-5/2)` and
  `N^(-5/4)` (real powers of `N : ℕ` cast to `ℝ`), for every `N ≥ 1`.
  Being `≤ ofReal _` they are finite.
* The closing sentence ("birth budgets only; no bound on subsequent
  amplification is asserted") is a remark on the scope of the claim and
  has no formal content.
-/
import Mathlib
import Collatz.Core
import Collatz.SpinePotential.L8943_AllOddSourceTransport.Statement
import Collatz.SpinePotential.L8945_DominantStreamPartition.Statement

open scoped ENNReal

namespace Collatz.L8948

open Collatz.L8943 Collatz.L8945

/-- The pair `(n, t)` is eligible: `3^(5 o_t(n)) <= (T^t(n) + 1)^12`. -/
def Eligible (n t : ℕ) : Prop :=
  3 ^ (5 * oddCount t n) ≤ (collatzT^[t] n + 1) ^ 12

/-- The values `u(n) lambda_t(n)^(1/4)` of the eligible pairs `(n, t)`,
`n ≥ 1`, with endpoint `T^t(n) = y`. -/
def eligSet (y : ℕ) : Set ℝ :=
  {x | ∃ n t : ℕ, 1 ≤ n ∧ collatzT^[t] n = y ∧ Eligible n t ∧ x = val (n, t)}

/-- `F(y) = sup_(T^t(n)=y, 3^(5 o_t(n)) <= (y+1)^12) u(n) lambda_t(n)^(1/4)`. -/
noncomputable def F (y : ℕ) : ℝ := sSup (eligSet y)

/-- `f = F^4`. -/
noncomputable def f (y : ℕ) : ℝ := F y ^ 4

/-- `a(x) = 3/2` for odd `x` and `1/2` for even `x`. -/
noncomputable def a (x : ℕ) : ℝ := if x % 2 = 1 then 3 / 2 else 1 / 2

/-- `D = {x : a(x) f(x) > f(Tx)}`. -/
def D : Set ℕ := {x | f (collatzT x) < a x * f x}

/-- `r_x = a(x) f(x)`. -/
noncomputable def r (x : ℕ) : ℝ := a x * f x

/-- `w(y) = (y+1)^(4/5)`. -/
noncomputable def w (y : ℕ) : ℝ := ((y : ℝ) + 1) ^ (4 / 5 : ℝ)

/-- The first eligibility exit of the source `n`: the least ineligible
time `σ`. -/
def IsFirstExit (n σ : ℕ) : Prop :=
  ¬ Eligible n σ ∧ ∀ t : ℕ, t < σ → Eligible n t

/-- An eligible pair attaining `F(x)` at `x`. -/
def IsEligMaximizer (x : ℕ) (p : ℕ × ℕ) : Prop :=
  1 ≤ p.1 ∧ collatzT^[p.2] p.1 = x ∧ Eligible p.1 p.2 ∧ val p = F x

/-- The chosen pair of `x`: least source, then least time, among the
eligible maximizing pairs. -/
def IsChosen (x : ℕ) (p : ℕ × ℕ) : Prop :=
  IsEligMaximizer x p ∧
    ∀ q : ℕ × ℕ, IsEligMaximizer x q → p.1 < q.1 ∨ (p.1 = q.1 ∧ p.2 ≤ q.2)

/-- A chosen pair of `x` (the chosen pair whenever one exists). -/
noncomputable def chosenPair (x : ℕ) : ℕ × ℕ := Classical.epsilon (IsChosen x)

/-- Claim L8948: `v ≤ F ≤ K` with the power bound on `F`; the first
eligibility exit of every source with its bounds; the chosen pair of
every defect, its first-exit edge identities and injective ownership; and
the two summable packet-birth budgets. -/
def statement : Prop :=
  (∀ y : ℕ, v y ≤ F y ∧ F y ≤ K y) ∧
  (∀ y : ℕ, F y ≤ 13 * (2 : ℝ) ^ (1 / 4 : ℝ) * ((y : ℝ) + 1) ^ (9 / 80 : ℝ)) ∧
  (∀ n : ℕ, 1 ≤ n → ∃ σ : ℕ, IsFirstExit n σ ∧
    (σ : ℝ) ≤ 15 * Real.logb 2 ((n : ℝ) + 1) + 1 ∧
    ((collatzT^[σ] n : ℕ) : ℝ) + 1 ≤ 3 / 2 * ((n : ℝ) + 1) ^ 10) ∧
  (∀ x ∈ D, ∃ p : ℕ × ℕ, IsChosen x p) ∧
  (∀ x ∈ D, IsFirstExit (chosenPair x).1 ((chosenPair x).2 + 1) ∧
    collatzT^[(chosenPair x).2] (chosenPair x).1 = x ∧
    collatzT^[(chosenPair x).2 + 1] (chosenPair x).1 = collatzT x ∧
    r x = u (chosenPair x).1 ^ 4 * lam ((chosenPair x).2 + 1) (chosenPair x).1) ∧
  (∀ x ∈ D, ∀ x' ∈ D, (chosenPair x).1 = (chosenPair x').1 → x = x') ∧
  (∀ N : ℕ, 1 ≤ N →
    ∑' x : ℕ, (D ∩ {x | N ≤ (chosenPair x).1}).indicator
        (fun x => ENNReal.ofReal (r x / w (collatzT x))) x ≤
      ENNReal.ofReal (6 / 5 * 13 ^ 4 * (N : ℝ) ^ (-(5 / 2 : ℝ)))) ∧
  (∀ N : ℕ, 1 ≤ N →
    ∑' x : ℕ, (D ∩ {x | N ≤ (chosenPair x).1}).indicator
        (fun x => ENNReal.ofReal
          (r x / w (collatzT x) * (((collatzT x : ℕ) : ℝ) + 1) ^ (1 / 8 : ℝ))) x ≤
      ENNReal.ofReal (16 / 5 * 13 ^ 4 * (N : ℝ) ^ (-(5 / 4 : ℝ))))

end Collatz.L8948
