/-
Collatz/G1Tower/L840_PostSupportPdProfileCompletion/Statement.lean -- the
statement of claim L840 (post-support pd profile completion).

Wiki claim: wiki/theory/g1_tower/L840_post_support_pd_profile_completion.
Statement field: Let T(n)=(3n+1)/2 for odd positive integers n and T(n)=n/2
for even n, and put d(n)=v_2(n+1). A time p is pd when
3d(T^(p+j)n)<=3d(T^p n)+2j for every j>=0.
Let v be any Boolean word of length L>=1 beginning with one,
with one-count O. Put H=3O+3, M=L+H, and define its carry by
C_0=0, C_(i+1)=3^(v_i)C_i+v_i*2^i, C=C_L.
Let y_0=[-C*(3^O)^(-1)]_(2^M), and set y=y_0 if 3 does
not divide y_0, or y=y_0+2^M otherwise. Then y is a positive
odd integer prime to three, y<2^(M+1), and its actual parity
word begins v 0^H. Its endpoint q=T^M(y) satisfies
1<=q<=2*3^O, and for every k>=0,
2^(3d(T^k q)-2(H+k)) <= (27/64)^(O+1)*(27/32)^k < 1.
There exist a positive odd integer n and a time s with
bitlength(n)<=s<=7(M+1)<=28L+28 and T^s(n)=y.
Write r_i for the number of consecutive ones beginning at
i in v followed by a zero, including r_L=0. For every
p in [0,L], time s+p is pd on the full infinite orbit of n
if and only if 3r_k-2k<=3r_p-2p for all k in [p,L].
Every binary digit of n at a position at least s is zero.
In particular s+L is pd of depth zero. No convergence
assertion or full-H1 witness is supplied.
[map: shortcut T]

Rendering notes:

* `T` is Core's `collatzT`, `d` is `depth` (`padicValNat 2 (n + 1)`),
  and "time p is pd on the orbit of n" is `IsPd n p`, quantifying over
  every `j : ℕ` of the actual infinite orbit.
* The word is `v : List Bool` (`true` is the letter one); "length
  L >= 1 beginning with one" is `v.head? = some true`, so `L` is
  `v.length` and `O` is `v.count true`. The letter `v_i` as a number is
  `(v.getD i false).toNat`; the carry `carry v i` is `C_i`, and only
  `C = carry v v.length` enters the statement.
* `H` is `pad v`, `M` is `modExp v`. `y_0` is the least nonnegative
  residue (`ZMod.val`) of `-C * (3^O)^(-1)` in `ZMod (2^M)`, where the
  inverse is the genuine inverse since `3^O` is prime to `2^M`; `y` is
  `target v`.
* "Prime to three" is `Nat.Coprime 3 y`. "Its actual parity word
  begins v 0^H" is stated letter by letter with Core's `parityVec`:
  the letter `v_i` for `i < L` and `0` for `L <= i < M`.
* The endpoint is `endpoint v = T^M(y)`. The power of two has the
  integer exponent `3 d(T^k q) - 2 (H + k)` (`zpow` in `ℝ`), and both
  displayed inequalities are stated for every `k`.
* `bitlength(n)` is `Nat.size n`; the chain `size n <= s <= 7(M+1) <=
  28L+28` is stated link by link. "Every binary digit of n at a position
  at least s is zero" is `n.testBit i = false` for `s <= i`.
* `r_i` is `runLen v i`, the length of the maximal block of ones of `v`
  starting at `i` (`takeWhile` on `v.drop i`), so `r_L = 0`; the score
  comparison `3 r_k - 2 k <= 3 r_p - 2 p` is read in `ℤ`.
* "In particular s+L is pd of depth zero" is
  `IsPd n (s + L) ∧ depth (T^(s+L) n) = 0`. The closing sentence
  ("No convergence assertion or full-H1 witness is supplied") is a
  scope remark and asserts nothing.
-/
import Mathlib
import Collatz.Core

namespace Collatz.L840

/-- `d(n) = v_2(n+1)`. -/
def depth (n : ℕ) : ℕ := padicValNat 2 (n + 1)

/-- Time `p` is pd on the orbit of `n`:
`3 d(T^(p+j) n) <= 3 d(T^p n) + 2 j` for every `j >= 0`. -/
def IsPd (n p : ℕ) : Prop :=
  ∀ j : ℕ, 3 * depth (collatzT^[p + j] n) ≤ 3 * depth (collatzT^[p] n) + 2 * j

/-- The carry `C_0 = 0`, `C_(i+1) = 3^(v_i) C_i + v_i 2^i`. -/
def carry (v : List Bool) : ℕ → ℕ
  | 0 => 0
  | i + 1 => 3 ^ (v.getD i false).toNat * carry v i + (v.getD i false).toNat * 2 ^ i

/-- `H = 3 O + 3`. -/
def pad (v : List Bool) : ℕ := 3 * v.count true + 3

/-- `M = L + H`. -/
def modExp (v : List Bool) : ℕ := v.length + pad v

/-- `y_0 = [-C (3^O)^(-1)]_(2^M)`, the least nonnegative residue. -/
def yZero (v : List Bool) : ℕ :=
  ((-(carry v v.length : ZMod (2 ^ modExp v))) *
    ((3 ^ v.count true : ℕ) : ZMod (2 ^ modExp v))⁻¹).val

/-- `y = y_0` if `3 ∤ y_0`, and `y = y_0 + 2^M` otherwise. -/
def target (v : List Bool) : ℕ :=
  if 3 ∣ yZero v then yZero v + 2 ^ modExp v else yZero v

/-- The endpoint `q = T^M(y)`. -/
def endpoint (v : List Bool) : ℕ := collatzT^[modExp v] (target v)

/-- `r_i`: the number of consecutive ones of `v` beginning at `i`
(`r_L = 0`). -/
def runLen (v : List Bool) (i : ℕ) : ℕ := ((v.drop i).takeWhile (fun b => b)).length

/-- The full claim: the ternary-unit target, its parity prefix `v 0^H`,
the endpoint bounds, and a positive odd prelude seed `n` with
`T^s(n) = y` whose pd flags at `s + p` are the finite suffix-score
decisions and whose binary digits vanish from position `s` on. -/
def statement : Prop :=
  ∀ v : List Bool, v.head? = some true →
    0 < target v ∧ Odd (target v) ∧ Nat.Coprime 3 (target v) ∧
    target v < 2 ^ (modExp v + 1) ∧
    (∀ i (h : i < v.length), parityVec (target v) i = v[i].toNat) ∧
    (∀ i, v.length ≤ i → i < modExp v → parityVec (target v) i = 0) ∧
    1 ≤ endpoint v ∧ endpoint v ≤ 2 * 3 ^ v.count true ∧
    (∀ k : ℕ,
      (2 : ℝ) ^ (((3 * depth (collatzT^[k] (endpoint v)) : ℕ) : ℤ) -
          ((2 * (pad v + k) : ℕ) : ℤ)) ≤
        (27 / 64 : ℝ) ^ (v.count true + 1) * (27 / 32 : ℝ) ^ k ∧
      (27 / 64 : ℝ) ^ (v.count true + 1) * (27 / 32 : ℝ) ^ k < 1) ∧
    ∃ n s : ℕ, 0 < n ∧ Odd n ∧
      Nat.size n ≤ s ∧ s ≤ 7 * (modExp v + 1) ∧
      7 * (modExp v + 1) ≤ 28 * v.length + 28 ∧
      collatzT^[s] n = target v ∧
      (∀ p, p ≤ v.length →
        (IsPd n (s + p) ↔
          ∀ k, p ≤ k → k ≤ v.length →
            3 * (runLen v k : ℤ) - 2 * k ≤ 3 * (runLen v p : ℤ) - 2 * p)) ∧
      (∀ i, s ≤ i → n.testBit i = false) ∧
      IsPd n (s + v.length) ∧ depth (collatzT^[s + v.length] n) = 0

end Collatz.L840
