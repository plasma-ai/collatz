/-
Collatz/G1Tower/L832_InverseSpineLocalization/Statement.lean -- the
statement of claim L832 (inverse spine localization).

Wiki claim: wiki/theory/g1_tower/L832_inverse_spine_localization.
Statement field: Let T(z)=(3z+1)/2 for odd positive z and T(z)=z/2 for even z.
Let U(z)=(3z+1)/2^v2(3z+1) on positive odd integers.
All step counts and exponents are integers.
Let y,N be odd integers with 3<=N<=y,
let 1<=D<v2(y+1), and put x=T^D(y). For a positive odd z and
k>=0 write J_k(z;N)={positive odd m<N : U^k(m)=z}.
Define r0=min{r>=0 : 3^r(N-1)>=2^r(y+1)}. For s>=0 let
H_s=max({0} union {h>=1 : 3*2^(2h+s)<2*3^(h+s)}).
Then J_k(x;N) is empty for k<D+r0, and, for every r>=r0
and s>=r-r0,
J_(D+r)(x;N)=union_(0<=h<=min(D,H_s)) J_(h+r)(T^h(y);N).
H_0=H_1=0, and 2H_s<3(s-1) for s>=2. More precisely, on any
actual positive odd inverse path z_0=x,
z_i=(2^b_i*z_(i-1)-1)/3, with b_i>=1 and z_(D+r)=m<N,
write B_i=sum_(j<=i)b_j, S_i=B_i-i, u=(y+1)/2^D.
For i<=D the numbers q_i=2^B_i*3^(D-i)*u-z_i are positive
odd integers, with q_0=1, q_i=(2^b_i*q_(i-1)+1)/3 and
q_i<=2^S_i. If the first b_i>1 occurs at i0<=D, put
h=D-i0+1 and S=S_D. Then q_i>1 after departure, those h
values are distinct, 2^S>=3*(4/3)^h,
2^r*(2^S*y+2)<=3^r*(N-1), and
2^(r+1)*(y*(h+1)+1)<=3^r*(N-1).
If there is no departure in the first D steps, z_D=y.
Independently, J_(D+r)(x;N) is empty whenever
0<=r<=max(v3(y),v3(y-1)).
All statements concern finite actual integer paths; no H1 or
convergence assertion is made. [map: shortcut T and accelerated U]

Rendering notes:

* `T` is Core's `collatzT` and `U` is `syracuse` (used only at odd
  inputs). Natural numbers carry all quantities except the signed
  shadow `q`, which lives in `ℤ`.
* `r0` and `H` are `sInf` / `sSup` of the defining sets (`r0`,
  `Hset`); the statement also asserts that each set defining `H s` is
  bounded (`BddAbove (Hset s)`), so `H s` is a genuine maximum.
* An inverse path is a sequence `z` of positive odd numbers with
  exponents `b` satisfying `3 * z i + 1 = 2 ^ b i * z (i - 1)`, the
  integral form of `z_i = (2^b_i z_(i-1) - 1)/3`. `B b i` sums
  `b 1, ..., b i`.
-/
import Mathlib
import Collatz.Core

namespace Collatz.L832

/-- `J_k(z;N)`: positive odd `m < N` with `U^k(m) = z`. -/
def J (k z N : ℕ) : Set ℕ :=
  {m | 0 < m ∧ Odd m ∧ m < N ∧ syracuse^[k] m = z}

/-- `r0 = min{r ≥ 0 : 3^r (N-1) ≥ 2^r (y+1)}`. -/
noncomputable def r0 (y N : ℕ) : ℕ :=
  sInf {r : ℕ | 2 ^ r * (y + 1) ≤ 3 ^ r * (N - 1)}

/-- The set whose maximum is `H_s`. -/
def Hset (s : ℕ) : Set ℕ :=
  {h : ℕ | h = 0 ∨ (1 ≤ h ∧ 3 * 2 ^ (2 * h + s) < 2 * 3 ^ (h + s))}

/-- `H_s = max({0} ∪ {h ≥ 1 : 3·2^(2h+s) < 2·3^(h+s)})`. -/
noncomputable def H (s : ℕ) : ℕ := sSup (Hset s)

/-- `B_i = b_1 + ... + b_i`. -/
def B (b : ℕ → ℕ) (i : ℕ) : ℕ := ∑ j ∈ Finset.Icc 1 i, b j

/-- `S_i = B_i - i`. -/
def S (b : ℕ → ℕ) (i : ℕ) : ℕ := B b i - i

/-- The signed shadow `q_i = 2^B_i · 3^(D-i) · u - z_i`, in `ℤ`. -/
def q (b z : ℕ → ℕ) (D u i : ℕ) : ℤ :=
  2 ^ B b i * 3 ^ (D - i) * (u : ℤ) - (z i : ℤ)

/-- The full claim: boundedness of the sets defining `H s`, the values
`H 0 = H 1 = 0` and the bound `2 H s < 3 (s - 1)`, and, for every
admissible `y, N, D`, the emptiness below `D + r0`, the localization
of `J (D + r)` onto the first `min D (H s)` forward steps, the
signed-shadow description of actual inverse paths, and the ternary
emptiness bound. -/
def statement : Prop :=
  (∀ s : ℕ, BddAbove (Hset s)) ∧ H 0 = 0 ∧ H 1 = 0 ∧
  (∀ s : ℕ, 2 ≤ s → 2 * H s < 3 * (s - 1)) ∧
  ∀ y N D : ℕ, Odd y → Odd N → 3 ≤ N → N ≤ y → 1 ≤ D → D < padicValNat 2 (y + 1) →
    ∀ x : ℕ, x = collatzT^[D] y →
      (∀ k : ℕ, k < D + r0 y N → J k x N = ∅) ∧
      (∀ r : ℕ, r0 y N ≤ r → ∀ s : ℕ, r - r0 y N ≤ s →
        J (D + r) x N =
          ⋃ h ∈ {h : ℕ | h ≤ min D (H s)}, J (h + r) (collatzT^[h] y) N) ∧
      (∀ (r : ℕ) (b z : ℕ → ℕ), z 0 = x →
        (∀ i, i ≤ D + r → 0 < z i ∧ Odd (z i)) →
        (∀ i, 1 ≤ i → i ≤ D + r → 1 ≤ b i ∧ 3 * z i + 1 = 2 ^ b i * z (i - 1)) →
        z (D + r) < N →
        let u := (y + 1) / 2 ^ D
        (q b z D u 0 = 1 ∧
          ∀ i, i ≤ D → 0 < q b z D u i ∧ Odd (q b z D u i) ∧ q b z D u i ≤ 2 ^ S b i) ∧
        (∀ i, 1 ≤ i → i ≤ D → 3 * q b z D u i = 2 ^ b i * q b z D u (i - 1) + 1) ∧
        (∀ i0, 1 ≤ i0 → i0 ≤ D → 1 < b i0 → (∀ j, 1 ≤ j → j < i0 → b j = 1) →
          (∀ i, i0 ≤ i → i ≤ D → 1 < q b z D u i) ∧
          Set.InjOn (q b z D u) {i | i0 ≤ i ∧ i ≤ D} ∧
          3 * 4 ^ (D - i0 + 1) ≤ 2 ^ S b D * 3 ^ (D - i0 + 1) ∧
          2 ^ r * (2 ^ S b D * y + 2) ≤ 3 ^ r * (N - 1) ∧
          2 ^ (r + 1) * (y * ((D - i0 + 1) + 1) + 1) ≤ 3 ^ r * (N - 1)) ∧
        ((∀ i, 1 ≤ i → i ≤ D → b i = 1) → z D = y)) ∧
      (∀ r : ℕ, r ≤ max (padicValNat 3 y) (padicValNat 3 (y - 1)) → J (D + r) x N = ∅)

end Collatz.L832
