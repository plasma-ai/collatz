/-
Collatz/ModelsComputation/L10906_BoundaryRunContent/Statement.lean -- the
statement of claim L10906 (exact boundary content and completed-run price).

Wiki claim: wiki/theory/models_computation/L10906_boundary_run_content.
Statement field: For every switched complete-root native history in Conventions,
the unnormalized signed endpoint tuple has gcd q^f p^l and is nondegenerate.
U is odd, v3(U)<=4, V is 3-free, M=max(A,D), and P=U_*V_*.
Let alpha=v3(U), beta=v2(V), eta=D/A, theta=max(1,eta),
Z=M^2/(4096^r P^3) and W=q^(3B+f)/(a^4 p^(B-l)4096^r).
Then Z/W=theta^2 eta^(-3) 3^(3alpha)2^(3beta).
Appending floor(beta/7) copies of the last digit is legal and preserves
the entire primitive tuple, M,P,Z. On the completed history beta<=6 and
(243/244)W<=Z<=(243/242)^3 3^12 2^18 W.
For e>0,C>=1, M<=C 2^(kappa r)P^(1+e) implies
(1+2e)log2(a)>=(7-e ell)B+7ef+(7+ell)el-kappa r-log2(C)-(1+e),
where ell=log2(p/q).

Rendering notes:

* Conventions (the card body): p = 243, q = 128, R = 115 are written as
  numerals. A native history of depth `B` is `History` with `t 0, ..., t B`
  and `d 0, ..., d (B-1)`; `IsNative` demands `t j > 0`, `d j in {8, 9}`,
  and `q t_(j+1) = p t_j - d_j` (as `128 * t (j+1) + d j = 243 * t j`).
  "t_0 = s the first point of its complete unique inverse history" is the
  root condition: no `e in {8, 9}` has `243 ∣ 128 * s + e`, i.e. `s` has
  no positive-integer predecessor `(q s + e) / p`.
* "Switched" is `(Delta H).Nonempty`, `Delta = {j : 1 <= j < B, d_j != d_(j-1)}`;
  `r = |Delta|`, `f = min Delta`, `l = B - max Delta`.
* `a, b, U, V, A, D, M, P` are naturals (`a = R s - d_0` and `b = R t_B - d_(B-1)`
  are positive, so ℕ subtraction is exact); `U = a / q^f`, `V = b / p^l` is ℕ
  division, and the integrality `q^f ∣ a`, `p^l ∣ b` is stated as part of the
  claim. `z_j` is an integer, with `j - f` and `B - l - j` natural
  subtractions that are exact for `j ∈ Delta`.
* `M` is the coefficient maximum of the signed primitive tuple
  `(A, -D, (z_j)_(j in Delta))` (maximum of absolute values), so `M = max(A, D)`
  is a stated assertion. `P = U_* V_*` is the definition; `x_*` removes the entire
  powers of 2 and 3.
* Tuples are indexed by `Fin 2 ⊕ ℕ`: `inl 0`, `inl 1` the two endpoint entries
  `p^B a` and `-q^B b` (resp. `A` and `-D`), `inr j` for `j ∈ Delta` the switch
  entries; `indexSet` is `univ ⊕ Delta`. The gcd is `Finset.gcd` over `indexSet`.
  "Nondegenerate" is read as: no nonempty proper subfamily of the tuple has sum zero
  (the whole tuple sums to zero by telescoping).
* `Z, W, eta, theta` are rationals; the identity is stated in ℚ with `eta ^ (-3)`
  as an integer power.
* "Appending floor(beta/7) copies of the last digit" is `append H (beta / 7)`: new
  digits `d_(B-1)` and new points `t_(j+1) = (p t_j - d_(B-1)) / q` (ℕ division, so
  legality is the assertion `IsNative (append H k)`, which includes exactness).
  "Preserves the entire primitive tuple" is: same index set and equal entries on it,
  the quantities of the appended history being read for the appended history
  itself (its own `f, l, B`). The completed-history bounds are read for that
  appended history.
* The last implication is for every real `e > 0`, `C >= 1` and every real `kappa`;
  `2^(kappa r)` and `P^(1+e)` are real powers, `ell = log2(p/q)`, `log2 = Real.logb 2`.
-/
import Mathlib

namespace Collatz.L10906

noncomputable section

/-- A finite sequence of points `t 0, ..., t B` with digits `d 0, ..., d (B-1)`. -/
structure History where
  B : ℕ
  t : ℕ → ℕ
  d : ℕ → ℕ

/-- Native history from its complete root: `t_j` positive, `d_j ∈ {8, 9}`,
`q t_(j+1) = p t_j - d_j`, and `t_0` has no predecessor `(q t_0 + e) / p`. -/
def IsNative (H : History) : Prop :=
  (∀ j ≤ H.B, 0 < H.t j) ∧ (∀ j < H.B, H.d j = 8 ∨ H.d j = 9) ∧
    (∀ j < H.B, 128 * H.t (j + 1) + H.d j = 243 * H.t j) ∧
    (∀ e : ℕ, (e = 8 ∨ e = 9) → ¬ 243 ∣ 128 * H.t 0 + e)

/-- `Delta = {j : 1 <= j < B, d_j != d_(j-1)}`. -/
def Delta (H : History) : Finset ℕ :=
  (Finset.Ico 1 H.B).filter fun j => H.d j ≠ H.d (j - 1)

/-- `r = |Delta|`. -/
def r (H : History) : ℕ := (Delta H).card

/-- `f = min Delta`. -/
def f (H : History) : ℕ := sInf (Delta H : Set ℕ)

/-- `l = B - max Delta`. -/
def l (H : History) : ℕ := H.B - (Delta H).sup id

/-- `a = R s - d_0`. -/
def a (H : History) : ℕ := 115 * H.t 0 - H.d 0

/-- `b = R t_B - d_(B-1)`. -/
def b (H : History) : ℕ := 115 * H.t H.B - H.d (H.B - 1)

/-- `U = a / q^f`. -/
def U (H : History) : ℕ := a H / 128 ^ f H

/-- `V = b / p^l`. -/
def V (H : History) : ℕ := b H / 243 ^ l H

/-- `A = p^(B-l) U`. -/
def A (H : History) : ℕ := 243 ^ (H.B - l H) * U H

/-- `D = q^(B-f) V`. -/
def D (H : History) : ℕ := 128 ^ (H.B - f H) * V H

/-- `z_j = -(d_j - d_(j-1)) q^(j-f) p^(B-l-j)`. -/
def z (H : History) (j : ℕ) : ℤ :=
  -((H.d j : ℤ) - H.d (j - 1)) * 128 ^ (j - f H) * 243 ^ (H.B - l H - j)

/-- The index set of the tuples: the two endpoints and `Delta`. -/
def indexSet (H : History) : Finset (Fin 2 ⊕ ℕ) :=
  (Finset.univ : Finset (Fin 2)).disjSum (Delta H)

/-- The unnormalized signed endpoint tuple
`(p^B a, -q^B b, (-(d_j - d_(j-1)) q^j p^(B-j))_(j in Delta))`. -/
def unnormTuple (H : History) : Fin 2 ⊕ ℕ → ℤ :=
  Sum.elim (fun i => if i = 0 then 243 ^ H.B * (a H : ℤ) else -(128 ^ H.B * (b H : ℤ)))
    (fun j => -((H.d j : ℤ) - H.d (j - 1)) * 128 ^ j * 243 ^ (H.B - j))

/-- The signed primitive tuple `(A, -D, (z_j)_(j in Delta))`. -/
def primTuple (H : History) : Fin 2 ⊕ ℕ → ℤ :=
  Sum.elim (fun i => if i = 0 then (A H : ℤ) else -(D H : ℤ)) (z H)

/-- `M`: the coefficient maximum of the signed primitive tuple. -/
def M (H : History) : ℕ := (indexSet H).sup fun i => (primTuple H i).natAbs

/-- `x_*`: remove the entire powers of 2 and 3 from `x`. -/
def star (x : ℕ) : ℕ := x / (2 ^ padicValNat 2 x * 3 ^ padicValNat 3 x)

/-- `P = U_* V_*`. -/
def P (H : History) : ℕ := star (U H) * star (V H)

/-- `alpha = v3(U)`. -/
def alpha (H : History) : ℕ := padicValNat 3 (U H)

/-- `beta = v2(V)`. -/
def beta (H : History) : ℕ := padicValNat 2 (V H)

/-- `eta = D / A`. -/
def eta (H : History) : ℚ := (D H : ℚ) / A H

/-- `theta = max(1, eta)`. -/
def theta (H : History) : ℚ := max 1 (eta H)

/-- `Z = M^2 / (4096^r P^3)`. -/
def Z (H : History) : ℚ := (M H : ℚ) ^ 2 / (4096 ^ r H * (P H : ℚ) ^ 3)

/-- `W = q^(3B+f) / (a^4 p^(B-l) 4096^r)`. -/
def W (H : History) : ℚ :=
  (128 : ℚ) ^ (3 * H.B + f H) / ((a H : ℚ) ^ 4 * 243 ^ (H.B - l H) * 4096 ^ r H)

/-- The `k`-th point after `t_B` when the last digit `dl` is repeated:
`t_(j+1) = (p t_j - dl) / q`. -/
def extT (dl t0 : ℕ) : ℕ → ℕ
  | 0 => t0
  | n + 1 => (243 * extT dl t0 n - dl) / 128

/-- The history with `k` copies of the last digit appended. -/
def append (H : History) (k : ℕ) : History where
  B := H.B + k
  t := fun j => if j ≤ H.B then H.t j else extT (H.d (H.B - 1)) (H.t H.B) (j - H.B)
  d := fun j => if j < H.B then H.d j else H.d (H.B - 1)

/-- `ell = log2(p/q)`. -/
def ell : ℝ := Real.logb 2 (243 / 128)

/-- The full claim, for every switched complete-root native history. -/
def statement : Prop :=
  ∀ H : History, IsNative H → (Delta H).Nonempty →
    -- integrality of `U`, `V`; the gcd of the unnormalized tuple; nondegeneracy
    ((128 ^ f H ∣ a H ∧ 243 ^ l H ∣ b H) ∧
      (indexSet H).gcd (unnormTuple H) = 128 ^ f H * 243 ^ l H ∧
      (∀ S ⊆ indexSet H, S.Nonempty → S ≠ indexSet H →
        ∑ i ∈ S, unnormTuple H i ≠ 0)) ∧
    -- `U` odd, `v3(U) <= 4`, `V` 3-free, `M = max(A, D)`, `P = U_* V_*`
    (Odd (U H) ∧ alpha H ≤ 4 ∧ ¬ 3 ∣ V H ∧ M H = max (A H) (D H) ∧
      P H = star (U H) * star (V H)) ∧
    -- `Z / W`
    (Z H / W H = theta H ^ 2 * eta H ^ (-3 : ℤ) * 3 ^ (3 * alpha H) * 2 ^ (3 * beta H)) ∧
    -- appending `floor(beta / 7)` copies of the last digit
    (IsNative (append H (beta H / 7)) ∧
      indexSet (append H (beta H / 7)) = indexSet H ∧
      (∀ i ∈ indexSet H, primTuple (append H (beta H / 7)) i = primTuple H i) ∧
      M (append H (beta H / 7)) = M H ∧ P (append H (beta H / 7)) = P H ∧
      Z (append H (beta H / 7)) = Z H) ∧
    -- the completed history
    (beta (append H (beta H / 7)) ≤ 6 ∧
      (243 / 244 : ℚ) * W (append H (beta H / 7)) ≤ Z (append H (beta H / 7)) ∧
      Z (append H (beta H / 7)) ≤
        (243 / 242 : ℚ) ^ 3 * 3 ^ 12 * 2 ^ 18 * W (append H (beta H / 7))) ∧
    -- the conditional height consumer
    (∀ e C κ : ℝ, 0 < e → 1 ≤ C →
      (M H : ℝ) ≤ C * (2 : ℝ) ^ (κ * (r H : ℝ)) * (P H : ℝ) ^ (1 + e) →
      (7 - e * ell) * (H.B : ℝ) + 7 * e * (f H : ℝ) + (7 + ell) * e * (l H : ℝ)
          - κ * (r H : ℝ) - Real.logb 2 C - (1 + e) ≤
        (1 + 2 * e) * Real.logb 2 (a H : ℝ))

end

end Collatz.L10906
