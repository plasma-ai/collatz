/-
Collatz/G1Tower/L12372_LiteralRootTripleContent/Statement.lean -- the
statement of claim L12372 (literal root triple content).

Wiki claim: wiki/theory/g1_tower/L12372_literal_root_triple_content.
Statement field: Let a positive shortcut orbit start at x0, put C=x0+1 and w=2/3, and
let F_N be the complete literal source through N>=1 odd steps, each preceded
by its entire even block. Let E_N be the number of those even steps and x_N
the endpoint immediately after the last odd step. For 1<=n<=N let integral
Q,R satisfy deg Q<=n, deg R<n, QF_N-R=z^N S, CQ(w)+R(w)=0 and Q(w)!=0.
Set g0=gcd(3,2^E_N(x_N+1),C), P=(3,2^E_N(x_N+1),-C)/g0,
g=gcd(3^n Q(w),3^(n-1)S(w),3^(n-1)R(w)),
M=max(|Q(w)|,|S(w)|,|R(w)|) and L3(P)=max(|P1|,3|P2|,3|P3|).
The primitive evaluated triple is P up to sign; its content is
g=(g0/3)gcd(3^n Q(w),3^n R(w)); and g/M=3^n/L3(P), where
L3(P)=(3/g0)(3/2)^N(C+F_N(w)). If the N positive odd states are distinct,
C+F_N(w)<=(8*x0/3)(N+1)^(1/6). Thus at N=2n+O(1),
log2(g/M)>=(2-log2(3))n-O_C(log(n+1)).

Rendering notes:

* The shortcut map is x -> x/2 on even x and x -> (3x+1)/2 on odd x
  (the exact `(3x+1)/2^e` dynamics with the even steps counted one by
  one, as the prose's "even steps" and "odd steps" require). `state x0
  j = (x_j, E_j)` is the endpoint after `j` odd steps (each preceded by
  its whole even block) and the number of even steps taken so far; the
  block before the `(j+1)`st odd step has length `r_j =
  padicValNat 2 x_j` and the odd state it exposes is `x_j / 2^r_j`
  (`oddState`). So `x_N = endpoint x0 N`, `E_N = evenCount x0 N`.
* The literal source is `F_N = sum_{j<N} c_j z^j` with the block
  coefficient `c_j = 2^(E_j) (2^(r_j) - 1)` the proof displays
  (`blockCoeff`, `source`), a polynomial over ℤ; the constant term of
  the source carries the first odd step. `C = x0 + 1` is `rootConst`.
  `w = 2/3` and evaluation is `evalW`, evaluation in ℚ.
* "Positive" orbit is `0 < x0`; "the N positive odd states are
  distinct" is `Distinct x0 N`: the odd states `oddState x0 j`, `j < N`,
  are pairwise different.
* `Q, R` are integral polynomials; `S` is the quotient, a polynomial
  in ℤ[z] (it is integral automatically). The hypotheses `deg Q <= n`,
  `deg R < n`, `Q F_N - R = z^N S`, `C Q(w) + R(w) = 0`, `Q(w) != 0`
  and `1 <= n <= N` are `Contact` together with the side conditions
  of `statement`. `g0 = Nat.gcd 3 (gcd B C)` with `B = 2^(E_N)(x_N+1)`
  (`bound`), `P = dirP`, and the entries `P_i` are the exact
  quotients of the integers by `g0` (`g0` divides all three).
* The entries `3^n Q(w)`, `3^(n-1) S(w)`, `3^(n-1) R(w)` are rationals;
  `g` is `content` of the triple, the gcd of the numerators, which is
  their gcd exactly when they are integers. The statement asserts
  integrality of the triple (denominators equal to 1), as the prose
  does, and also of `3^n R(w)`. "The primitive evaluated triple is `P`
  up to sign" is: `P` is primitive (gcd of its entries is 1) and the
  triple equals `g P` or `-g P` entrywise. The content identity is
  `g = (g0/3) gcd(3^n Q(w), 3^n R(w))` in ℚ, with that gcd again
  `content`-style (numerators; both entries asserted integral).
* `M` is `evalMax`, `L3` is `L3`, and `g/M = 3^n / L3(P)` and
  `L3(P) = (3/g0)(3/2)^N (C + F_N(w))` are rational identities;
  `M > 0` holds because `Q(w) != 0`.
* The distinct-state bound is a separate conjunct (it does not involve
  `Q, R`), read in ℝ with the real sixth root `(N+1)^(1/6)`; it holds
  for every `N >= 1`.
* The asymptotic sentence "at N = 2n + O(1) ... >= (2 - log2 3) n -
  O_C(log(n+1))" is read as: for each start `x0` and each offset bound
  `d`, there is a real constant `K` (depending on `x0` and `d` only)
  such that for every `1 <= n <= N` with `|N - 2n| <= d`, distinct odd
  states and every contact triple `(Q, R, S)`,
  `log2 (g/M) >= (2 - log2 3) n - K log(n+1)`. Distinctness is the
  hypothesis of the bound the sentence follows from ("Thus"), and is
  kept. `O_C` is the dependence on `C = x0 + 1`, i.e. on `x0`.
-/
import Mathlib

namespace Collatz.L12372

open Polynomial

/-- The endpoint `x_j` after `j` odd steps and the count `E_j` of even
steps taken before the `(j+1)`st odd step; the even block before the
next odd step has length `padicValNat 2 x_j`. -/
def state (x0 : ℕ) : ℕ → ℕ × ℕ
  | 0 => (x0, 0)
  | j + 1 =>
    ((3 * ((state x0 j).1 / 2 ^ padicValNat 2 (state x0 j).1) + 1) / 2,
      (state x0 j).2 + padicValNat 2 (state x0 j).1)

/-- The endpoint `x_j` immediately after the `j`th odd step. -/
def endpoint (x0 j : ℕ) : ℕ := (state x0 j).1

/-- The number `E_j` of even steps in the first `j` complete blocks. -/
def evenCount (x0 j : ℕ) : ℕ := (state x0 j).2

/-- The length of the even block preceding the `(j+1)`st odd step. -/
def blockLen (x0 j : ℕ) : ℕ := padicValNat 2 (endpoint x0 j)

/-- The odd state exposed by the block preceding the `(j+1)`st odd
step. -/
def oddState (x0 j : ℕ) : ℕ := endpoint x0 j / 2 ^ blockLen x0 j

/-- The literal coefficient `c_j = 2^E (2^r - 1)` of the `j`th complete
even block, with `E` earlier even steps and `r` new ones. -/
def blockCoeff (x0 j : ℕ) : ℤ := 2 ^ evenCount x0 j * (2 ^ blockLen x0 j - 1)

/-- The complete literal source `F_N` through `N` odd steps. -/
noncomputable def source (x0 N : ℕ) : ℤ[X] :=
  ∑ j ∈ Finset.range N, C (blockCoeff x0 j) * X ^ j

/-- The root constant `C = x0 + 1`. -/
def rootConst (x0 : ℕ) : ℕ := x0 + 1

/-- Evaluation at `w = 2/3`. -/
noncomputable def evalW (p : ℤ[X]) : ℚ := aeval (2 / 3 : ℚ) p

/-- The boundary integer `B_N = 2^(E_N) (x_N + 1)`. -/
def bound (x0 N : ℕ) : ℕ := 2 ^ evenCount x0 N * (endpoint x0 N + 1)

/-- `g0 = gcd(3, 2^(E_N)(x_N + 1), C)`. -/
def g0 (x0 N : ℕ) : ℕ := Nat.gcd 3 (Nat.gcd (bound x0 N) (rootConst x0))

/-- The direction `P = (3, 2^(E_N)(x_N + 1), -C) / g0`. -/
def dirP (x0 N : ℕ) : ℤ × ℤ × ℤ :=
  (((3 / g0 x0 N : ℕ) : ℤ), ((bound x0 N / g0 x0 N : ℕ) : ℤ),
    -((rootConst x0 / g0 x0 N : ℕ) : ℤ))

/-- The weighted height `L3(P) = max(|P1|, 3|P2|, 3|P3|)`. -/
def L3 (P : ℤ × ℤ × ℤ) : ℤ := max |P.1| (max (3 * |P.2.1|) (3 * |P.2.2|))

/-- The content of a triple of integer-valued rationals: the gcd of their
numerators. -/
def content (a b c : ℚ) : ℕ := Int.gcd a.num (Int.gcd b.num c.num : ℤ)

/-- `M = max(|Q(w)|, |S(w)|, |R(w)|)`. -/
noncomputable def evalMax (Q R S : ℤ[X]) : ℚ :=
  max |evalW Q| (max |evalW S| |evalW R|)

/-- The `N` positive odd states are distinct. -/
def Distinct (x0 N : ℕ) : Prop :=
  ∀ i j, i < N → j < N → i ≠ j → oddState x0 i ≠ oddState x0 j

/-- The actual-root contact hypotheses on `(Q, R, S)`. -/
def Contact (x0 N n : ℕ) (Q R S : ℤ[X]) : Prop :=
  Q.degree ≤ n ∧ R.degree < n ∧ Q * source x0 N - R = X ^ N * S ∧
    (rootConst x0 : ℚ) * evalW Q + evalW R = 0 ∧ evalW Q ≠ 0

/-- The exact conclusions on the evaluated triple. -/
def TripleContent (x0 N n : ℕ) (Q R S : ℤ[X]) : Prop :=
  let a : ℚ := 3 ^ n * evalW Q
  let b : ℚ := 3 ^ (n - 1) * evalW S
  let c : ℚ := 3 ^ (n - 1) * evalW R
  let r : ℚ := 3 ^ n * evalW R
  let g : ℕ := content a b c
  let P := dirP x0 N
  -- the triple and the pair entry are integral
  (a.den = 1 ∧ b.den = 1 ∧ c.den = 1 ∧ r.den = 1) ∧
  -- `P` is primitive and the triple is `P` up to sign, times `g`
  Int.gcd P.1 (Int.gcd P.2.1 P.2.2 : ℤ) = 1 ∧
  ((a = g * P.1 ∧ b = g * P.2.1 ∧ c = g * P.2.2) ∨
    (a = -(g * P.1) ∧ b = -(g * P.2.1) ∧ c = -(g * P.2.2))) ∧
  -- the content
  (g : ℚ) = (g0 x0 N / 3 : ℚ) * (Int.gcd a.num r.num : ℕ) ∧
  -- the weighted height
  (g : ℚ) / evalMax Q R S = 3 ^ n / (L3 (dirP x0 N) : ℚ) ∧
  (L3 (dirP x0 N) : ℚ) =
    3 / (g0 x0 N : ℚ) * (3 / 2 : ℚ) ^ N * ((rootConst x0 : ℚ) + evalW (source x0 N))

/-- The statement of claim L12372. -/
def statement : Prop :=
  (∀ x0 N : ℕ, 0 < x0 → 1 ≤ N → Distinct x0 N →
    (((rootConst x0 : ℚ) + evalW (source x0 N) : ℚ) : ℝ) ≤
      8 * (x0 : ℝ) / 3 * ((N : ℝ) + 1) ^ ((1 : ℝ) / 6)) ∧
  (∀ x0 N n : ℕ, 0 < x0 → 1 ≤ n → n ≤ N → ∀ Q R S : ℤ[X],
    Contact x0 N n Q R S → TripleContent x0 N n Q R S) ∧
  (∀ x0 d : ℕ, 0 < x0 → ∃ K : ℝ, ∀ N n : ℕ, 1 ≤ n → n ≤ N →
    |(N : ℤ) - 2 * n| ≤ d → Distinct x0 N → ∀ Q R S : ℤ[X],
    Contact x0 N n Q R S →
    (2 - Real.logb 2 3) * n - K * Real.log ((n : ℝ) + 1) ≤
      Real.logb 2 (((content (3 ^ n * evalW Q) (3 ^ (n - 1) * evalW S)
        (3 ^ (n - 1) * evalW R) : ℕ) : ℚ) / evalMax Q R S : ℚ))

end Collatz.L12372
