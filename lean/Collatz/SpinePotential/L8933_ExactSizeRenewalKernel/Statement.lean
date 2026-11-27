/-
Collatz/SpinePotential/L8933_ExactSizeRenewalKernel/Statement.lean -- the
statement of claim L8933 (exact size renewal kernel).

Wiki claim: wiki/theory/spine_potential/L8933_exact_size_renewal_kernel.
Statement field: For the shortcut map T(x)=x/2 for even x and T(x)=(3x+1)/2 for odd x on the
positive integers, let o_t(x) be the number of odd inputs among the first t
steps from x and lambda_t(x)=3^o_t(x)/2^t. Put s=1/4, alpha=5/4,
a(x)=2^v_3(x+1), v(x)=a(x)/(x+1)^alpha, tau(x)=max(1,floor(log_2 x)),
R(x)=T^tau(x)(x) and Lambda(x)=lambda_tau(x)(x)^s. For m>=1 put x_n=R^n(m),
T_0=0, T_(n+1)=T_n+tau(x_n) and L_n(m)=lambda_(T_n)(m)^s. For h>=0 put
(Ph)(y)=sum_(x:R(x)=y)Lambda(x)h(x), and let D be the restriction of P to the
exterior E={3,4,...}. (i) The ordinary-time Green sum has the exact truncated
renewal partition: for every m>=1 and J>=0, sum_(t=0)^J
lambda_t(m)^s=sum_(n:T_n<=J)L_n(m)sum_(0<=j<min(tau(x_n),J-T_n+1))lambda_j(x_n)^s,
and the infinite identity holds as an equality of extended nonnegative sums.
(ii) For every n>=0 and h>=0, P^n h(y)=sum_(m:R^n(m)=y)h(m)L_n(m) as extended
nonnegative sums. (iii) Let y>=3 and o=floor(log_3 y). For positive integers
e_1,...,e_o set u_0=y, u_i=(2^e_i u_(i-1)-1)/3, E_i=e_1+...+e_i, k=E_o and
z=u_o, and call the choice admissible when every u_i is a positive integer,
u_i is not divisible by 3 for i<o, z>=3 is odd and floor(log_2 z)=k. The
R-preimages of y are exactly the integers 2^j z with j>=0 and z from an
admissible choice, and each arises from exactly one admissible choice and one
j. For each admissible choice the R-step from z has exactly o odd inputs among
its k=tau(z) steps, so Lambda(z)=3^(so)2^(-sk); moreover z/2^k=[y-sum_(i=1)^o
3^(i-1)2^(-E_i)]/3^o, and R(2^j z)=y and Lambda(2^j z)=2^(-sj)Lambda(z) for
every j>=0. (iv) For y in E, (Dh)(y)=sum_admissible
3^(so)2^(-sk)sum_(j>=0)2^(-sj)h(2^j z); if h(x)=(x+1)^(-5/4)g(x), each tower
term is 2^(-sj)h(2^j z)=(z+1)^(-5/4)2^(-3j/2)[2^j(z+1)/(2^j z+1)]^(5/4)g(2^j
z). (v) For x>=2, the renewal coefficient satisfies
lambda_tau(x)(x)>=(6/7)R(x)/x.

Rendering notes:

* `T` is `collatzT`; `o_t(x)` is `oddCount t x` (the odd inputs among the
  steps `T^i x`, `i < t`), `lambda_t(x)` is the real `lam t x`, and
  `s = 1/4`, `alpha = 5/4` are `sExp`, `alphaExp`. The functions `a`, `v`
  of the prose setup occur in none of the parts (i)-(v) and are not
  introduced.
* `tau`, `R`, `Lambda` are `tau`, `R`, `Lam` (`Nat.log 2` is the floor of
  `log_2`); `x_n = R^n(m)` is `R^[n] m`, `T_n` is `TT m n` and `L_n(m)` is
  `LL m n`.
* Functions `h >= 0` are `h : ℕ → ℝ≥0∞` (the sums are extended
  nonnegative); `P h (y)` and `D h (y)` sum over the positive integers
  `x` (resp. `x` in `E`, `3 <= x`) with `R x = y`; the sums over `x`, `m`,
  `n`, `j` and admissible choices are `tsum`s in `ℝ≥0∞`.
* (i): the finite identity is stated in `ℝ` with the index set
  `{n | T_n <= J}` written as `n < J + 1` with `T_n <= J` (`T_n >= n`, so
  nothing is lost); the infinite identity is the `ℝ≥0∞` identity whose
  inner sum is the full sum over `0 <= j < tau(x_n)`.
* (ii) is stated for every `y >= 1` (positive integers) and `n >= 0`;
  `P^n` is `Nat.iterate`.
* (iii): a choice `(e_1, ..., e_o)` is the list `e = [e_1, ..., e_o]`;
  `u_i` is `uSeq y (e.take i)`, computed in `ℚ` so that integrality is
  a condition (`uSeq` folds `u -> (2^e u - 1)/3`), `E_i` is
  `(e.take i).sum`, `k = e.sum` and `z = seed y e` (the floor of the
  rational `uSeq y e`, which is the integer `u_o` for an admissible
  choice). `Admissible` lists: `e.length = o`, positive letters, every
  `u_i` (`0 <= i <= o`) a positive integer, `u_i` not divisible by `3` for
  `0 <= i < o`, and `z >= 3` odd with `floor(log_2 z) = k`. A uniqueness
  clause `∃!` over the pair (choice, `j`) renders "each arises from
  exactly one admissible choice and one j"; the preimages are the
  positive integers `x` with `R x = y`.
* (iii), per admissible choice: the `R`-step from `z` is `tau z = k`
  steps with `oddCount (tau z) z = o`; `Lambda(z) = 3^(so) 2^(-sk)` is
  `3 ^ (s * o) * 2 ^ (-(s * k))` with real powers; the identity for
  `z / 2^k` is in `ℚ` with `2^(-E_i)` written `(2 ^ E_i)⁻¹` and
  `sum_(i=1)^o 3^(i-1) 2^(-E_i)` as the sum over `i < o` of
  `3^i (2 ^ (E_(i+1)))⁻¹`.
* (iv): `sum_admissible` is the `tsum` over the subtype of admissible
  choices; the tower identity is stated for every `g : ℕ → ℝ≥0∞` and
  `h` with `h x = (x+1)^(-alpha) g x`, with the constants carried by
  `ENNReal.ofReal`, and for every admissible choice, `j` and `y >= 3`.
* (v): `lambda_tau(x)(x) >= (6/7) R(x)/x` in `ℝ` for every `x >= 2`.
-/
import Mathlib
import Collatz.Core

open scoped ENNReal

namespace Collatz.L8933

/-- `s = 1/4`. -/
noncomputable def sExp : ℝ := 1 / 4

/-- `alpha = 5/4`. -/
noncomputable def alphaExp : ℝ := 5 / 4

/-- `o_t(x)`: the number of odd inputs among the first `t` steps of the
shortcut map from `x`. -/
def oddCount (t x : ℕ) : ℕ :=
  ((Finset.range t).filter fun i => collatzT^[i] x % 2 = 1).card

/-- `lambda_t(x) = 3^(o_t(x)) / 2^t`. -/
noncomputable def lam (t x : ℕ) : ℝ := (3 : ℝ) ^ oddCount t x / 2 ^ t

/-- `tau(x) = max(1, floor(log_2 x))`. -/
def tau (x : ℕ) : ℕ := max 1 (Nat.log 2 x)

/-- `R(x) = T^tau(x)(x)`. -/
def R (x : ℕ) : ℕ := collatzT^[tau x] x

/-- `Lambda(x) = lambda_tau(x)(x)^s`. -/
noncomputable def Lam (x : ℕ) : ℝ := lam (tau x) x ^ sExp

/-- `T_n` of the orbit of `m`: `T_0 = 0`, `T_(n+1) = T_n + tau(x_n)` with
`x_n = R^n(m)`. -/
def TT (m : ℕ) : ℕ → ℕ
  | 0 => 0
  | n + 1 => TT m n + tau (R^[n] m)

/-- `L_n(m) = lambda_(T_n)(m)^s`. -/
noncomputable def LL (m n : ℕ) : ℝ := lam (TT m n) m ^ sExp

/-- `(P h)(y) = sum_(x : R(x) = y) Lambda(x) h(x)`, over the positive
integers `x`. -/
noncomputable def P (h : ℕ → ℝ≥0∞) (y : ℕ) : ℝ≥0∞ :=
  ∑' x : ℕ, if 1 ≤ x ∧ R x = y then ENNReal.ofReal (Lam x) * h x else 0

/-- `D`, the restriction of `P` to the exterior `E = {3, 4, ...}`. -/
noncomputable def D (h : ℕ → ℝ≥0∞) (y : ℕ) : ℝ≥0∞ :=
  ∑' x : ℕ, if 3 ≤ x ∧ R x = y then ENNReal.ofReal (Lam x) * h x else 0

/-- `u` after the stages `e_1, ..., e_i` (the fold of
`u -> (2^e u - 1)/3` from `u_0 = y` over the list `e`), in `ℚ`. -/
def uSeq (y : ℕ) (e : List ℕ) : ℚ :=
  e.foldl (fun u ei => (2 ^ ei * u - 1) / 3) (y : ℚ)

/-- `z = u_o` of the choice `e`: the integer value of `uSeq y e`. -/
def seed (y : ℕ) (e : List ℕ) : ℕ := ⌊uSeq y e⌋₊

/-- An admissible choice `e = [e_1, ..., e_o]` for `y`: `o = floor(log_3 y)`
positive integers, every `u_i` a positive integer, `u_i` not divisible by
`3` for `i < o`, and `z >= 3` odd with `floor(log_2 z) = k = e_1 + ... +
e_o`. -/
def Admissible (y : ℕ) (e : List ℕ) : Prop :=
  e.length = Nat.log 3 y ∧ (∀ ei ∈ e, 1 ≤ ei) ∧
    (∀ i ≤ e.length, ∃ n : ℕ, 0 < n ∧ uSeq y (e.take i) = n) ∧
    (∀ i < e.length, ∀ n : ℕ, uSeq y (e.take i) = n → ¬ 3 ∣ n) ∧
    3 ≤ seed y e ∧ Odd (seed y e) ∧ Nat.log 2 (seed y e) = e.sum

/-- (i) The truncated renewal partition of the ordinary-time Green sum,
and the infinite identity as an equality of extended nonnegative sums. -/
def renewalPartition : Prop :=
  (∀ m : ℕ, 1 ≤ m → ∀ J : ℕ,
    ∑ t ∈ Finset.range (J + 1), lam t m ^ sExp =
      ∑ n ∈ (Finset.range (J + 1)).filter (fun n => TT m n ≤ J),
        LL m n * ∑ j ∈ Finset.range (min (tau (R^[n] m)) (J - TT m n + 1)),
          lam j (R^[n] m) ^ sExp) ∧
  (∀ m : ℕ, 1 ≤ m →
    ∑' t : ℕ, ENNReal.ofReal (lam t m ^ sExp) =
      ∑' n : ℕ, ENNReal.ofReal (LL m n) *
        ∑ j ∈ Finset.range (tau (R^[n] m)),
          ENNReal.ofReal (lam j (R^[n] m) ^ sExp))

/-- (ii) `P^n h (y) = sum_(m : R^n(m) = y) h(m) L_n(m)`. -/
def powerFormula : Prop :=
  ∀ (n : ℕ) (h : ℕ → ℝ≥0∞) (y : ℕ), 1 ≤ y →
    P^[n] h y =
      ∑' m : ℕ, if 1 ≤ m ∧ R^[n] m = y then h m * ENNReal.ofReal (LL m n) else 0

/-- (iii) The `R`-preimages of `y >= 3`: the integers `2^j z` over the
admissible choices, each arising once; the `R`-step from `z` has `o` odd
inputs among its `k = tau(z)` steps with `Lambda(z) = 3^(so) 2^(-sk)`; the
formula for `z / 2^k`; and `R`, `Lambda` along the tower `2^j z`. -/
def preimageDescription : Prop :=
  ∀ y : ℕ, 3 ≤ y →
    (∀ x : ℕ, 1 ≤ x →
      (R x = y ↔ ∃ (e : List ℕ) (j : ℕ), Admissible y e ∧ x = 2 ^ j * seed y e)) ∧
    (∀ x : ℕ, 1 ≤ x → R x = y →
      ∃! p : List ℕ × ℕ, Admissible y p.1 ∧ x = 2 ^ p.2 * seed y p.1) ∧
    (∀ e : List ℕ, Admissible y e →
      tau (seed y e) = e.sum ∧
      oddCount (tau (seed y e)) (seed y e) = Nat.log 3 y ∧
      Lam (seed y e) =
        (3 : ℝ) ^ (sExp * (Nat.log 3 y : ℝ)) * (2 : ℝ) ^ (-(sExp * (e.sum : ℝ))) ∧
      (seed y e : ℚ) / 2 ^ e.sum =
        ((y : ℚ) - ∑ i ∈ Finset.range (Nat.log 3 y),
            (3 : ℚ) ^ i * ((2 : ℚ) ^ (e.take (i + 1)).sum)⁻¹) / 3 ^ Nat.log 3 y ∧
      ∀ j : ℕ, R (2 ^ j * seed y e) = y ∧
        Lam (2 ^ j * seed y e) = (2 : ℝ) ^ (-(sExp * (j : ℝ))) * Lam (seed y e))

/-- (iv) The exact kernel `D` on the exterior, and the tower term in the
weight `(x+1)^(-alpha)`. -/
def kernelFormula : Prop :=
  (∀ (h : ℕ → ℝ≥0∞) (y : ℕ), 3 ≤ y →
    D h y = ∑' e : {e : List ℕ // Admissible y e},
      ENNReal.ofReal ((3 : ℝ) ^ (sExp * (Nat.log 3 y : ℝ)) *
          (2 : ℝ) ^ (-(sExp * (e.1.sum : ℝ)))) *
        ∑' j : ℕ, ENNReal.ofReal ((2 : ℝ) ^ (-(sExp * (j : ℝ)))) *
          h (2 ^ j * seed y e.1)) ∧
  (∀ (h g : ℕ → ℝ≥0∞),
    (∀ x : ℕ, h x = ENNReal.ofReal (((x : ℝ) + 1) ^ (-alphaExp)) * g x) →
    ∀ y : ℕ, 3 ≤ y → ∀ e : List ℕ, Admissible y e → ∀ j : ℕ,
      ENNReal.ofReal ((2 : ℝ) ^ (-(sExp * (j : ℝ)))) * h (2 ^ j * seed y e) =
        ENNReal.ofReal (((seed y e : ℝ) + 1) ^ (-alphaExp) *
            (2 : ℝ) ^ (-(3 * (j : ℝ) / 2)) *
            ((2 ^ j * ((seed y e : ℝ) + 1)) /
              (2 ^ j * (seed y e : ℝ) + 1)) ^ alphaExp) *
          g (2 ^ j * seed y e))

/-- (v) `lambda_tau(x)(x) >= (6/7) R(x)/x` for `x >= 2`. -/
def carryBound : Prop :=
  ∀ x : ℕ, 2 ≤ x → 6 / 7 * ((R x : ℝ) / x) ≤ lam (tau x) x

/-- The full claim L8933, parts (i)-(v). -/
def statement : Prop :=
  renewalPartition ∧ powerFormula ∧ preimageDescription ∧ kernelFormula ∧ carryBound

end Collatz.L8933
