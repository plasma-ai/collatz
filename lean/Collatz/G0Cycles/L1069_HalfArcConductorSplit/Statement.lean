/-
Collatz/G0Cycles/L1069_HalfArcConductorSplit/Statement.lean -- the
statement of claim L1069 (half-arc conductor split).

Wiki claim: wiki/theory/g0_cycles/L1069_half_arc_conductor_split.
Statement field: Let w=(e_0,...,e_(2t-1)) be a word of positive integers
of total 2a, with cyclic indices. For a word u=(u_0,...,u_(l-1)) put
rho(u)=sum_(j<l)3^(l-1-j)2^(u_0+...+u_(j-1)), and let T^u apply the
odd-step branches x->(3x+1)/2^(u_j) for j=0,1,...,l-1 in turn.
Put D=2^a-3^t, M=2^a+3^t, Delta=DM, rho_k=rho(e_k,...,e_(k+2t-1))
and x_k=rho_k/Delta, so that x_(k+1)=(3x_k+1)/2^(e_k): the x_k are
the rational odd-step cycle values of w, the original cycle.
Let S_k=e_k+...+e_(k+t-1), h_k=S_k-a,
R_k=x_k-2^h_k*x_(k+t), and s_k=x_k+2^h_k*x_(k+t).
Then 2^e_k*R_(k+1)=3R_k+1-2^h_k and
2^e_k*s_(k+1)=3s_k+1+2^h_k, while
R_(k+t)=-2^(-h_k)*R_k and s_(k+t)=2^(-h_k)*s_k.
At a cut with h_0>=0, put P=(e_0,...,e_(t-1)), Q=(e_t,...,e_(2t-1)),
p=rho(P) and q=rho(Q). Then R_0=(2^h_0*q-p)/M and
s_0=(p+2^h_0*q)/D. Since gcd(D,M)=1, the original cycle is
integral exactly when both M divides p-2^h_0*q and
D divides p+2^h_0*q. Moreover M divides rho(w) exactly when
every 2^max(0,-h_k)*R_k is integral. The original coordinates
are x_k=(s_k+R_k)/2 and x_(k+t)=(s_k-R_k)/2^(h_k+1).
For y=x_t the literal half word Q has affine return
T^Q(y)=2^h_0*y+R_0 and y=(q-2^(a-h_0)*R_0)/D.

Rendering notes:

* The word is `w : List ℕ` with `w.length = 2 * t`, every letter
  positive and `w.sum = 2 * a`. The word is nonempty, `0 < t`: the
  cyclic indices and the letter `e_0` at the cut presuppose a letter,
  and at `t = 0` the denominator `Delta` is `0`.
* Cyclic indices are `k : ℕ` read modulo `2t`: the letter `e_k` is
  `letter w k`, the `(k mod 2t)`-th letter, and the cyclic segment
  `(e_k, ..., e_(k+l-1))` is `seg w k l`. Every `∀ k` ranges over all
  `k : ℕ`, which covers every phase.
* `rho` is the card's prefix-sum display, with `u_0+...+u_(j-1)` the
  sum of `u.take j`; `T^u` is `wordMap u`, applying the branches in
  order. `D`, `M`, `Delta` are the integers `cycD a t`, `cycM a t`,
  `cycDelta a t`; `rho_k`, `x_k`, `S_k`, `h_k`, `R_k`, `s_k` are
  `rhoK`, `cx`, `halfSum`, `halfExp`, `diffR`, `sumS`. The values
  `x_k`, `R_k`, `s_k` are rational, and every power `2^h` with an
  integer exponent `h` is the rational power `zpow`.
* "Since gcd(D,M)=1" is stated as its own part, `Int.gcd D M = 1`.
* "The original cycle is integral" reads as every cycle value `x_k`
  being an integer. In the two divisibilities, which live in `ℤ`,
  `2^h_0` is `2 ^ (h_0).toNat`, equal to `2^h_0` under `h_0 >= 0`.
* "At a cut with h_0>=0" governs the formulas for `R_0` and `s_0`,
  the integrality equivalence and the affine return of `Q`, which are
  stated under `0 ≤ h_0`; `P = seg w 0 t` and `Q = seg w t t`. The
  normalized-integrality equivalence for `M ∣ rho(w)` and the inverse
  coordinates are stated at every word, without the sign condition:
  neither formula involves the cut's sign, and the proof's phase-wise
  argument holds at every phase.
* "Every 2^max(0,-h_k)*R_k is integral" is "for every `k`, the
  rational `2 ^ max 0 (-h_k) * R_k` equals some integer".
-/
import Mathlib

namespace Collatz.L1069

/-- `rho(u) = sum_(j<l) 3^(l-1-j) 2^(u_0+...+u_(j-1))` for the word
`u` of length `l`; `u.take j` is `(u_0, ..., u_(j-1))`. -/
def rho (u : List ℕ) : ℤ :=
  ∑ j ∈ Finset.range u.length, 3 ^ (u.length - 1 - j) * 2 ^ (u.take j).sum

/-- `T^u`: the odd-step branches `x -> (3x+1)/2^(u_j)` applied for
`j = 0, 1, ..., l-1` in turn, on rationals. -/
def wordMap : List ℕ → ℚ → ℚ
  | [], x => x
  | e :: u, x => wordMap u ((3 * x + 1) / 2 ^ e)

/-- The cyclic letter `e_k`: the letter of `w` at index `k` modulo the
length of `w`. -/
def letter (w : List ℕ) (k : ℕ) : ℕ :=
  w.getD (k % w.length) 0

/-- The cyclic segment `(e_k, ..., e_(k+l-1))` of `w`. -/
def seg (w : List ℕ) (k l : ℕ) : List ℕ :=
  (List.range l).map fun i => letter w (k + i)

/-- `D = 2^a - 3^t`. -/
def cycD (a t : ℕ) : ℤ :=
  2 ^ a - 3 ^ t

/-- `M = 2^a + 3^t`. -/
def cycM (a t : ℕ) : ℤ :=
  2 ^ a + 3 ^ t

/-- `Delta = D M`. -/
def cycDelta (a t : ℕ) : ℤ :=
  cycD a t * cycM a t

/-- `rho_k = rho(e_k, ..., e_(k+2t-1))`. -/
def rhoK (w : List ℕ) (t k : ℕ) : ℤ :=
  rho (seg w k (2 * t))

/-- The rational cycle value `x_k = rho_k / Delta`. -/
def cx (w : List ℕ) (a t k : ℕ) : ℚ :=
  (rhoK w t k : ℚ) / (cycDelta a t : ℚ)

/-- `S_k = e_k + ... + e_(k+t-1)`. -/
def halfSum (w : List ℕ) (t k : ℕ) : ℕ :=
  (seg w k t).sum

/-- `h_k = S_k - a`, an integer. -/
def halfExp (w : List ℕ) (a t k : ℕ) : ℤ :=
  (halfSum w t k : ℤ) - a

/-- The difference coordinate `R_k = x_k - 2^h_k x_(k+t)`. -/
def diffR (w : List ℕ) (a t k : ℕ) : ℚ :=
  cx w a t k - (2 : ℚ) ^ halfExp w a t k * cx w a t (k + t)

/-- The sum coordinate `s_k = x_k + 2^h_k x_(k+t)`. -/
def sumS (w : List ℕ) (a t k : ℕ) : ℚ :=
  cx w a t k + (2 : ℚ) ^ halfExp w a t k * cx w a t (k + t)

/-- The claim at the cut `h_0 >= 0`, with `P = (e_0, ..., e_(t-1))`,
`Q = (e_t, ..., e_(2t-1))`, `p = rho(P)`, `q = rho(Q)`: the formulas
for `R_0` and `s_0`, the integrality equivalence, and the affine return
of the half word `Q` at `y = x_t`. -/
def cutPart (w : List ℕ) (a t : ℕ) : Prop :=
  0 ≤ halfExp w a t 0 →
    diffR w a t 0 =
        ((2 : ℚ) ^ halfExp w a t 0 * (rho (seg w t t) : ℚ) - (rho (seg w 0 t) : ℚ)) /
          (cycM a t : ℚ) ∧
      sumS w a t 0 =
        ((rho (seg w 0 t) : ℚ) + (2 : ℚ) ^ halfExp w a t 0 * (rho (seg w t t) : ℚ)) /
          (cycD a t : ℚ) ∧
      ((∀ k : ℕ, ∃ n : ℤ, cx w a t k = n) ↔
        cycM a t ∣ rho (seg w 0 t) - 2 ^ (halfExp w a t 0).toNat * rho (seg w t t) ∧
          cycD a t ∣ rho (seg w 0 t) + 2 ^ (halfExp w a t 0).toNat * rho (seg w t t)) ∧
      wordMap (seg w t t) (cx w a t t) =
        (2 : ℚ) ^ halfExp w a t 0 * cx w a t t + diffR w a t 0 ∧
      cx w a t t =
        ((rho (seg w t t) : ℚ) - (2 : ℚ) ^ ((a : ℤ) - halfExp w a t 0) * diffR w a t 0) /
          (cycD a t : ℚ)

/-- The full claim: for every nonempty word of `2t` positive letters
with total `2a`, the coprime conductors, the cycle recurrence, the two
coordinate recurrences and twisted boundaries, the cut formulas and
integrality split, the normalized-integrality equivalence for the
`M`-part, and the inverse coordinates. -/
def statement : Prop :=
  ∀ (t a : ℕ) (w : List ℕ), 0 < t → w.length = 2 * t → (∀ e ∈ w, 0 < e) →
    w.sum = 2 * a →
    Int.gcd (cycD a t) (cycM a t) = 1 ∧
      (∀ k : ℕ, cx w a t (k + 1) = (3 * cx w a t k + 1) / 2 ^ letter w k) ∧
      (∀ k : ℕ, 2 ^ letter w k * diffR w a t (k + 1) =
        3 * diffR w a t k + 1 - (2 : ℚ) ^ halfExp w a t k) ∧
      (∀ k : ℕ, 2 ^ letter w k * sumS w a t (k + 1) =
        3 * sumS w a t k + 1 + (2 : ℚ) ^ halfExp w a t k) ∧
      (∀ k : ℕ, diffR w a t (k + t) = -(2 : ℚ) ^ (-halfExp w a t k) * diffR w a t k ∧
        sumS w a t (k + t) = (2 : ℚ) ^ (-halfExp w a t k) * sumS w a t k) ∧
      cutPart w a t ∧
      (cycM a t ∣ rho w ↔
        ∀ k : ℕ, ∃ n : ℤ, (2 : ℚ) ^ max 0 (-halfExp w a t k) * diffR w a t k = n) ∧
      (∀ k : ℕ, cx w a t k = (sumS w a t k + diffR w a t k) / 2 ∧
        cx w a t (k + t) = (sumS w a t k - diffR w a t k) / (2 : ℚ) ^ (halfExp w a t k + 1))

end Collatz.L1069
