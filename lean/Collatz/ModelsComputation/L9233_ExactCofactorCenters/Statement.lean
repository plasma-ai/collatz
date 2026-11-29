/-
Collatz/ModelsComputation/L9233_ExactCofactorCenters/Statement.lean -- the
statement of claim L9233 (exact cofactor centers and actual successors).

Wiki claim: wiki/theory/models_computation/L9233_exact_cofactor_centers.
Statement field: Let A_h(u)=(9^(2^h u)-1)/2^(h+3), L=lim A_h(1),
lambda=4L, and eta be the unique even 2-adic root of 3^(eta+3)L=-1. For
even integers h>=2 and positive integers u congruent to 1 modulo 8, put
E(z)=(exp(z)-1)/z, z=2^(h+3)uL, eta(u)=eta-log(u)/lambda, and
x*=eta(u)-log(E(z))/lambda. Then s(h,u)=v2(3^(h+3)A_h(u)+1)-2 equals
v2(h-x*), and v2(x*-eta(u))=h. If k=v2(h-eta(u)), then s=k for k<h, s=h
for k>h, and s>=h+1 for k=h, with equality attained. The actual even
successor after this odd run is 3^s w-1 with
w=(3^(h+3)A_h(u)+1)/2^(s+2). For any positive even B=3^s w-1 with s>=0
and positive odd w, epsilon=1 when B=0 modulo 4 and 0 otherwise gives the
next boundary pair t=v2(3^(s+epsilon)w+1)-2 and
w_next=(3^(s+epsilon)w+1)/2^(t+2).

Rendering notes:

* The ambient field is `ℚ_[2]`. "Even 2-adic" is `‖x‖ ≤ 1/2`, i.e.
  `x ∈ 2ℤ_2`; every quantity the statement forms from such an element
  stays in `ℤ_2`. `padicExp z = ∑ z^n/n!` and
  `padicLog y = ∑ (-1)^n (y-1)^(n+1)/(n+1)` are the standard 2-adic
  power series (`tsum`, so junk where the series does not converge); the
  statement evaluates them only at `z`, `y-1` of norm at most `1/8`,
  where they converge.
* `A_h(u)` is `Aseq h u`, the natural-number quotient; that the division
  is exact is the first conjunct of part 3, so the quotient is the
  rational `(9^(2^h u)-1)/2^(h+3)`. It is cast into `ℚ_[2]` where needed.
  `s(h,u)` is `padicValNat 2 N - 2` with `N = 3^(h+3) A_h(u) + 1`
  (natural subtraction; the claim shows `2 <= v2 N`).
* `L = lim A_h(1)` is `Tendsto (Aseq · 1) atTop (𝓝 L)`; part 1 asserts the
  limit exists and the later parts quantify over every such `L` (it is
  unique). `lambda = 4L` is written `4 * L` in `etaOf` and `xStar`.
* `3^x` for `x ∈ ℤ_2` is `pow3`, by the card's parity branches: for
  even `x` it is `9^(x/2) = exp(x · log(9)/2)` and for odd `x` it is
  `3 · 3^(x-1)`. Its logarithm constant `log(9)/2 = log(-3)` is the
  card's `lambda`.
* "The unique even 2-adic root `eta`" is part 2: `∃!` over
  `IsEvenRoot L η` (`‖η‖ ≤ 1/2` and `pow3 (η+3) * L = -1`); part 3 then
  quantifies over every `η` with `IsEvenRoot L η`.
* `v2 : ℚ_[2] → WithTop ℤ` is the 2-adic valuation with `v2 0 = ⊤`.
  `s` and `h` are compared with `v2` values through the casts
  `ℕ → WithTop ℤ`, so `k = ⊤` falls under "k > h", and `k = v2 (h - η(u))`
  is `v2 ((h : ℚ_[2]) - etaOf L η u)`.
* "With equality attained" is part 3's existential `AttainsTie`: some
  admissible `(h, u)` has `k = h` and `s = h + 1`.
* "Even integers `h ≥ 2` and positive integers `u ≡ 1 (8)`" is
  `Even h`, `2 ≤ h`, `0 < u`, `u % 8 = 1`.
* The letters `o(x) = (3x+1)/2`, `u(x) = 3x/4`, `p(x) = (x-2)/4` are
  `oStep`, `uStep`, `pStep` on `ℕ` (every use is at an argument where the
  division is exact). "The actual even successor after this odd run" is
  read from the card's frame: after the `u` letter at
  `Z = 3^(h+2) A_h(u) - 1`, exactly `s` odd letters (each applied to an
  odd number) reach `3^s w - 1`; `w` is `N / 2^(s+2)`, and `2^(s+2) w = N`
  with `w` odd (hence positive) records that the division is exact and
  `w` is positive odd.
* Part 4 (the boundary pair) is independent of `L`, `η`: for positive even
  `B = 3^s w - 1` with positive odd `w`, with `ε = 1` if `4 ∣ B` and `0`
  otherwise, it states that `N = 3^(s+ε) w + 1` is divisible by 4,
  `t = padicValNat 2 N - 2`, `w_next = N / 2^(t+2)` is odd with
  `2^(t+2) w_next = N`, and that the actual even letter at `B` (`uStep`
  when `4 ∣ B`, `pStep` otherwise) followed by exactly `t` odd letters
  reaches `3^t w_next - 1`.
-/
import Mathlib

open Filter Topology

namespace Collatz.L9233

/-- The 2-adic exponential series `exp(z) = ∑ z^n / n!`. -/
noncomputable def padicExp (z : ℚ_[2]) : ℚ_[2] :=
  ∑' n : ℕ, z ^ n / (n.factorial : ℚ_[2])

/-- The 2-adic logarithm series `log(y) = ∑_{n ≥ 1} (-1)^(n+1) (y-1)^n / n`,
indexed from `n = 0` by `n + 1`. -/
noncomputable def padicLog (y : ℚ_[2]) : ℚ_[2] :=
  ∑' n : ℕ, (-1) ^ n * (y - 1) ^ (n + 1) / ((n + 1 : ℕ) : ℚ_[2])

open scoped Classical in
/-- The 2-adic valuation `v2` with `v2 0 = +∞`. -/
noncomputable def v2 (x : ℚ_[2]) : WithTop ℤ :=
  if x = 0 then ⊤ else ((Padic.valuation x : ℤ) : WithTop ℤ)

/-- `A_h(u) = (9^(2^h u) - 1) / 2^(h+3)` (exact division). -/
def Aseq (h u : ℕ) : ℕ := (9 ^ (2 ^ h * u) - 1) / 2 ^ (h + 3)

/-- `3^x` for a 2-adic integer `x`, by parity branches: `9^(x/2)` for even
`x` and `3 · 3^(x-1)` for odd `x`, where `9^a = exp(a · log 9)` and
`log(9)/2 = log(-3)`. -/
noncomputable def pow3 (x : ℚ_[2]) : ℚ_[2] :=
  if ‖x‖ ≤ 1 / 2 then padicExp (x * padicLog 9 / 2)
  else 3 * padicExp ((x - 1) * padicLog 9 / 2)

/-- The letter `o(x) = (3x+1)/2` on odd `x`. -/
def oStep (x : ℕ) : ℕ := (3 * x + 1) / 2

/-- The letter `u(x) = 3x/4` on `x` divisible by 4. -/
def uStep (x : ℕ) : ℕ := 3 * x / 4

/-- The letter `p(x) = (x-2)/4` on `x ≡ 2 (mod 4)`. -/
def pStep (x : ℕ) : ℕ := (x - 2) / 4

/-- `z = 2^(h+3) u L`. -/
noncomputable def zArg (L : ℚ_[2]) (h u : ℕ) : ℚ_[2] := 2 ^ (h + 3) * u * L

/-- `E(z) = (exp(z) - 1) / z`. -/
noncomputable def expRatio (z : ℚ_[2]) : ℚ_[2] := (padicExp z - 1) / z

/-- `eta(u) = eta - log(u) / lambda` with `lambda = 4L`. -/
noncomputable def etaOf (L η : ℚ_[2]) (u : ℕ) : ℚ_[2] := η - padicLog u / (4 * L)

/-- `x* = eta(u) - log(E(z)) / lambda` with `lambda = 4L`. -/
noncomputable def xStar (L η : ℚ_[2]) (h u : ℕ) : ℚ_[2] :=
  etaOf L η u - padicLog (expRatio (zArg L h u)) / (4 * L)

/-- Part 1: `L = lim A_h(1)` exists in `ℚ_[2]`. -/
def LimitExists : Prop :=
  ∃ L : ℚ_[2], Tendsto (fun h : ℕ => (Aseq h 1 : ℚ_[2])) atTop (𝓝 L)

/-- `η` is an even 2-adic root of `3^(η+3) L = -1`. -/
def IsEvenRoot (L η : ℚ_[2]) : Prop := ‖η‖ ≤ 1 / 2 ∧ pow3 (η + 3) * L = -1

/-- `(h, u)` is admissible: `h` even with `h ≥ 2`, `u` positive with
`u ≡ 1 (mod 8)`. -/
def Admissible (h u : ℕ) : Prop := Even h ∧ 2 ≤ h ∧ 0 < u ∧ u % 8 = 1

/-- The tie lower bound `s ≥ h + 1` is attained: some admissible `(h, u)` has
`k = h` and `s = h + 1`. -/
def AttainsTie (L η : ℚ_[2]) : Prop :=
  ∃ h u : ℕ, Admissible h u ∧ v2 ((h : ℚ_[2]) - etaOf L η u) = (h : WithTop ℤ) ∧
    ((padicValNat 2 (3 ^ (h + 3) * Aseq h u + 1) - 2 : ℕ) : WithTop ℤ) = ((h + 1 : ℕ) : WithTop ℤ)

/-- Part 3 for one admissible `(h, u)`: exactness of `A_h(u)`, the exact
center `x*`, the three cases for `s`, and the actual successor after the odd
run. -/
def CenterAndSuccessor (L η : ℚ_[2]) (h u : ℕ) : Prop :=
  let A : ℕ := Aseq h u
  let N : ℕ := 3 ^ (h + 3) * A + 1
  let s : ℕ := padicValNat 2 N - 2
  let w : ℕ := N / 2 ^ (s + 2)
  let Z : ℕ := 3 ^ (h + 2) * A - 1
  let k : WithTop ℤ := v2 ((h : ℚ_[2]) - etaOf L η u)
  2 ^ (h + 3) * A = 9 ^ (2 ^ h * u) - 1 ∧
  (s : WithTop ℤ) = v2 ((h : ℚ_[2]) - xStar L η h u) ∧
  v2 (xStar L η h u - etaOf L η u) = (h : WithTop ℤ) ∧
  (k < (h : WithTop ℤ) → (s : WithTop ℤ) = k) ∧
  ((h : WithTop ℤ) < k → s = h) ∧
  (k = (h : WithTop ℤ) → h + 1 ≤ s) ∧
  2 ^ (s + 2) * w = N ∧ Odd w ∧
  4 ∣ Z ∧ (∀ j < s, Odd (oStep^[j] (uStep Z))) ∧ oStep^[s] (uStep Z) = 3 ^ s * w - 1

/-- Part 4: the next boundary pair after an actual even letter at a positive
even `B = 3^s w - 1`. -/
def BoundaryPair : Prop :=
  ∀ s w B : ℕ, Odd w → 0 < B → Even B → B = 3 ^ s * w - 1 →
    let ε : ℕ := if 4 ∣ B then 1 else 0
    let N : ℕ := 3 ^ (s + ε) * w + 1
    let t : ℕ := padicValNat 2 N - 2
    let wNext : ℕ := N / 2 ^ (t + 2)
    let x : ℕ := if 4 ∣ B then uStep B else pStep B
    4 ∣ N ∧ 2 ^ (t + 2) * wNext = N ∧ Odd wNext ∧
    (∀ j < t, Odd (oStep^[j] x)) ∧ oStep^[t] x = 3 ^ t * wNext - 1

/-- The statement of claim L9233. -/
def statement : Prop :=
  LimitExists ∧
  (∀ L : ℚ_[2], Tendsto (fun h : ℕ => (Aseq h 1 : ℚ_[2])) atTop (𝓝 L) →
    (∃! η : ℚ_[2], IsEvenRoot L η) ∧
    ∀ η : ℚ_[2], IsEvenRoot L η →
      AttainsTie L η ∧ ∀ h u : ℕ, Admissible h u → CenterAndSuccessor L η h u) ∧
  BoundaryPair

end Collatz.L9233
