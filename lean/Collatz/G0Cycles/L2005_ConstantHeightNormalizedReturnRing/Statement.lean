/-
Collatz/G0Cycles/L2005_ConstantHeightNormalizedReturnRing/Statement.lean --
the statement of claim L2005 (constant-height normalized return ring).

Wiki claim: wiki/theory/g0_cycles/L2005_constant_height_normalized_return_ring.
Statement field: Let alpha be a positive integer word of length t and total a, let H>=1,
and choose an odd number r of reversal positions, with alpha_i>H there.
Form w=e+f by e_i=f_i=alpha_i at normal positions and
(e_i,f_i)=(alpha_i+s_i H,alpha_i-s_i H) at reversals, where s starts
at +1 and flips at each reversal. Assume D=2^a-3^t>0; set M=2^a+3^t,
B=2^H, C=B^2-1, G=gcd(B+1,D)gcd(B-1,M), F=C/G.
Let x_i=rho(rotation_i(w))/(DM), with rho(w)=sum_j 3^(len(w)-1-j)
2^(sum_(k<j)w_k). Orient the paired values as (l_i,sigma_i)=(x_i,x_(i+t))
for s_i=+1, and interchange them for s_i=-1. Partition alpha cyclically
into runs starting after one reversal and ending with the next. On run k
write q_k for its length, A_k for its total, E_k=A_k-H, R_k=rho(run k),
and c_k=(l_k-sigma_k)/(F 2^E_k) at its start.
Then G=gcd(C,2^a+B3^t), every c_k is positive with numerator and
denominator prime to six, and
2^(A_k+A_(k+1))c_(k+1)=3^(q_(k-1)+q_k)c_(k-1)+G R_k.
The inverse values are sigma_k=(2^E_k c_k+3^q_(k-1)c_(k-1))/G and
l_k=(2^(E_k+2H)c_k+3^q_(k-1)c_(k-1))/G.
Every c_k has exactly the common reduced denominator of all x_i.
Consequently one integral c_k is equivalent to every x_i being a
positive ordinary odd integer. For an integral source, F divides every
paired difference and v_2(l_k-sigma_k)=E_k at each run start.

Rendering notes:

* The data of the first sentence is the structure `Source`: the word
  alpha is a function `ℕ → ℕ` of which only the indices `< t` are used
  (positivity is required only there), `H ≥ 1`, the reversal set `R`
  is a finset of positions `< t` of odd cardinality `r` with
  `H < alpha_i` on it, and `D > 0` is the field `D_pos`
  (`3 ^ t < 2 ^ a`). The statement quantifies over all `Source`s.
* `a, D, M, B, C, G` are the card's quantities in ℕ; `F = C / G` is ℕ
  division, exact because both gcd factors of `G` divide `B ± 1`
  respectively, so `G ∣ C`.
* `rho` is the card's prefix-sum display on `List ℕ`; `rotation_i(w)` is
  `List.rotate`, `w = e + f` is the concatenation `e ++ f` of length
  `2t` (so `x_i`, `i < 2t`, are the `2t` cycle points and the
  denominator is `D M = 2^(2a) - 3^(2t)`), and `x i` is the rational
  `rho / (D M)`.
* The sign `s_i` is the sign in force at position `i`, i.e. `+1`
  iff an even number of reversals lie strictly before `i`
  (`pos i`); a reversal position uses the sign before it flips.
  `e_i, f_i` are ℕ-valued; the subtraction `alpha_i - H` is exact
  because `H < alpha_i` on reversals.
* `l i, sig i` orient the pair at positions `i < t` as the card says.
* Reversal times: `rv k` is the `(k mod r)`-th smallest element of `R`
  (the increasing enumeration `orderEmbOfFin`, extended cyclically in
  `k`), and `T m = rv m + (m / r) t` is the `m`-th reversal in unrolled
  time. Run `k` (the card's cyclic run index, `k` any natural,
  periodic mod `r`) starts right after the reversal `k - 1` and ends
  with reversal `k`: it starts at time `start k = T (k + r - 1) + 1`
  (position `st k = start k mod t`), has length `q k = T (k + r) -
  T (k + r - 1)`, and is the word `run k` of the letters `alpha` at the
  positions `start k, ..., start k + q k - 1` modulo `t`. The card's
  `k - 1` is written `k + r - 1`.
* `A k` is the letter sum of `run k`, `E k = A k - H` (exact: the run
  ends with a reversal letter `> H`), `Rk k = rho (run k)`, and
  `c k = (l_k - sigma_k) / (F 2^E_k)` with `l_k, sigma_k` taken at the
  run start position `st k`. The `ℚ`-valued parts are cast from ℕ.
* "Every `c_k` positive with numerator and denominator prime to six" is
  `0 < c`, `Nat.Coprime c.num.natAbs 6`, `Nat.Coprime c.den 6`.
* "`c_k` has exactly the common reduced denominator of all `x_i`"
  is: there is `d` with `(x i).den = d` for all `i < 2t` and
  `(c k).den = d` for all `k`.
* "One integral `c_k` is equivalent to every `x_i` being a positive
  ordinary odd integer" is stated for every `k` (so also for any one);
  an "integral source" is `x i ∈ ℤ` for all `i < 2t`; "`F` divides every
  paired difference" is `l i - sig i ∈ F ℤ` for `i < t`; the 2-adic
  valuation is `padicValRat 2`.
-/
import Mathlib

namespace Collatz.L2005

/-- The card's `rho(w) = sum_j 3^(len(w)-1-j) 2^(sum_(k<j) w_k)`. -/
def rho (w : List ℕ) : ℕ :=
  ∑ j ∈ Finset.range w.length, 3 ^ (w.length - 1 - j) * 2 ^ (w.take j).sum

/-- The data of the claim: a positive word `α` of length `t`, a height
`H ≥ 1`, an odd set `R` of reversal positions with `H < α_i` there, and
`D = 2^a - 3^t > 0`. -/
structure Source where
  t : ℕ
  α : ℕ → ℕ
  H : ℕ
  R : Finset ℕ
  α_pos : ∀ i < t, 0 < α i
  H_pos : 1 ≤ H
  R_sub : R ⊆ Finset.range t
  R_odd : Odd R.card
  R_gt : ∀ i ∈ R, H < α i
  D_pos : 3 ^ t < 2 ^ (∑ i ∈ Finset.range t, α i)

namespace Source

variable (S : Source)

/-- Total `a` of the word. -/
def a : ℕ := ∑ i ∈ Finset.range S.t, S.α i

/-- `D = 2^a - 3^t`. -/
def D : ℕ := 2 ^ S.a - 3 ^ S.t

/-- `M = 2^a + 3^t`. -/
def M : ℕ := 2 ^ S.a + 3 ^ S.t

/-- `B = 2^H`. -/
def B : ℕ := 2 ^ S.H

/-- `C = B^2 - 1`. -/
def C : ℕ := S.B ^ 2 - 1

/-- `G = gcd(B+1, D) gcd(B-1, M)`. -/
def G : ℕ := Nat.gcd (S.B + 1) S.D * Nat.gcd (S.B - 1) S.M

/-- `F = C / G` (exact division). -/
def F : ℕ := S.C / S.G

/-- The number `r` of reversal positions. -/
abbrev r : ℕ := S.R.card

/-- The sign `s_i` at position `i`: `true` (that is `+1`) iff an even
number of reversals lie strictly before `i`. -/
def pos (i : ℕ) : Bool := (S.R.filter (· < i)).card % 2 == 0

/-- `e_i`. -/
def e (i : ℕ) : ℕ :=
  if i ∈ S.R then (if S.pos i then S.α i + S.H else S.α i - S.H) else S.α i

/-- `f_i`. -/
def f (i : ℕ) : ℕ :=
  if i ∈ S.R then (if S.pos i then S.α i - S.H else S.α i + S.H) else S.α i

/-- `w = e + f`, of length `2t`. -/
def w : List ℕ := (List.range S.t).map S.e ++ (List.range S.t).map S.f

/-- `x_i = rho(rotation_i(w)) / (D M)`. -/
def x (i : ℕ) : ℚ := (rho (S.w.rotate i) : ℚ) / ((S.D * S.M : ℕ) : ℚ)

/-- The oriented pair, first member `l_i`. -/
def l (i : ℕ) : ℚ := if S.pos i then S.x i else S.x (i + S.t)

/-- The oriented pair, second member `sigma_i`. -/
def sig (i : ℕ) : ℚ := if S.pos i then S.x (i + S.t) else S.x i

/-- The `(k mod r)`-th smallest reversal position, cyclic in `k`. -/
def rv (k : ℕ) : ℕ :=
  if h : k % S.R.card < S.R.card then S.R.orderEmbOfFin rfl ⟨k % S.R.card, h⟩ else 0

/-- The `m`-th reversal in unrolled time. -/
def T (m : ℕ) : ℕ := S.rv m + (m / S.r) * S.t

/-- Unrolled start time of run `k`: right after reversal `k - 1`. -/
def start (k : ℕ) : ℕ := S.T (k + S.r - 1) + 1

/-- Start position of run `k`. -/
def st (k : ℕ) : ℕ := S.start k % S.t

/-- Length `q_k` of run `k`. -/
def q (k : ℕ) : ℕ := S.T (k + S.r) - S.T (k + S.r - 1)

/-- The word of run `k`. -/
def run (k : ℕ) : List ℕ :=
  (List.range (S.q k)).map fun j => S.α ((S.start k + j) % S.t)

/-- `A_k`. -/
def A (k : ℕ) : ℕ := (S.run k).sum

/-- `E_k = A_k - H`. -/
def E (k : ℕ) : ℕ := S.A k - S.H

/-- `R_k = rho(run k)`. -/
def Rk (k : ℕ) : ℕ := rho (S.run k)

/-- `c_k = (l_k - sigma_k) / (F 2^E_k)` at the start of run `k`. -/
def c (k : ℕ) : ℚ :=
  (S.l (S.st k) - S.sig (S.st k)) / ((S.F : ℚ) * 2 ^ S.E k)

end Source

/-- The claim: the gcd identity, positivity and prime-to-six of `c_k`,
the return ring, the inverse formulas, the common reduced denominator,
the integrality equivalence, and the integral-source consequences. -/
def statement : Prop :=
  ∀ S : Source,
    (S.G = Nat.gcd S.C (2 ^ S.a + S.B * 3 ^ S.t)) ∧
    (∀ k, 0 < S.c k ∧ Nat.Coprime (S.c k).num.natAbs 6 ∧ Nat.Coprime (S.c k).den 6) ∧
    (∀ k, (2 : ℚ) ^ (S.A k + S.A (k + 1)) * S.c (k + 1) =
        3 ^ (S.q (k + S.r - 1) + S.q k) * S.c (k + S.r - 1) + (S.G : ℚ) * (S.Rk k : ℚ)) ∧
    (∀ k, S.sig (S.st k) =
          (2 ^ S.E k * S.c k + 3 ^ S.q (k + S.r - 1) * S.c (k + S.r - 1)) / (S.G : ℚ) ∧
        S.l (S.st k) =
          (2 ^ (S.E k + 2 * S.H) * S.c k + 3 ^ S.q (k + S.r - 1) * S.c (k + S.r - 1)) /
            (S.G : ℚ)) ∧
    (∃ d : ℕ, (∀ i < 2 * S.t, (S.x i).den = d) ∧ ∀ k, (S.c k).den = d) ∧
    (∀ k, (∃ z : ℤ, S.c k = z) ↔ ∀ i < 2 * S.t, ∃ n : ℕ, 0 < n ∧ Odd n ∧ S.x i = n) ∧
    ((∀ i < 2 * S.t, ∃ z : ℤ, S.x i = z) →
      (∀ i < S.t, ∃ z : ℤ, S.l i - S.sig i = (S.F : ℚ) * z) ∧
      ∀ k, padicValRat 2 (S.l (S.st k) - S.sig (S.st k)) = (S.E k : ℤ))

end Collatz.L2005
