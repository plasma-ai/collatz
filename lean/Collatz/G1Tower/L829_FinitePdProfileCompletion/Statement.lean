/-
Collatz/G1Tower/L829_FinitePdProfileCompletion/Statement.lean -- the
statement of claim L829 (finite pd profile completion).

Wiki claim: wiki/theory/g1_tower/L829_finite_pd_profile_completion.
Statement field: Let T(n)=(3n+1)/2 for positive odd integers n and T(n)=n/2
for positive even integers n, and let d(n)=v_2(n+1). A time p
on an orbit is pd if 3d(T^(p+j)n)<=3d(T^p n)+2j for every j>=0.
Let v be a Boolean word of length L, beginning with 1, with
one-count O>=3. Define C_0=0, C_(i+1)=3^(v_i)C_i+v_i*2^i,
C=C_L, H=3O, M=L+H, and
n=[-C*(3^O)^(-1)]_(2^M), using the least nonnegative residue.
Then 0<n<2^M, the actual parity word of n begins v 0^H, and
q=T^M(n)=(3^O*n+C)/2^M satisfies 1<=q<=3^O. For every k>=0,
2^(3d(T^k q)-2(H+k)) <=
8*(27/64)^O*(27/32)^k < 1.
Write r_i for the number of consecutive ones beginning at i
in v followed by a zero, for 0<=i<=L, so r_L=0. For every
p in [0,L], p is pd on the full infinite orbit of n if and
only if 3r_k-2k<=3r_p-2p for all k in [p,L].
In particular L is pd of depth zero, and n has at most
M<=4L binary digits. No convergence assertion is made.
[map: shortcut T]

Rendering notes:

* `T` is Core's `collatzT`, which agrees with the card's map on
  positive integers (the orbit of the positive seed stays positive);
  `d` is `depth` (`padicValNat 2 (n + 1)`), and "p is pd on the full
  infinite orbit of n" is `IsPd n p`, quantifying over every `j : ℕ`.
* The word is `v : List Bool` (`true` is the letter 1); "beginning with
  1" is `v.head? = some true`, so `L` is `v.length` (and `L >= 1`), and
  "one-count O >= 3" is `3 <= v.count true`. The letter `v_i` as a
  number is `(v.getD i false).toNat`; `carry v i` is `C_i`, and only
  `C = carry v v.length` enters the statement.
* `H` is `pad v`, `M` is `modExp v`. `n` is `seed v`, the least
  nonnegative residue (`ZMod.val`) of `-C * (3^O)^(-1)` in
  `ZMod (2^M)`, where the inverse is the genuine inverse since `3^O` is
  prime to `2^M`.
* "The actual parity word of n begins v 0^H" is stated letter by letter
  with Core's `parityVec`: the letter `v_i` for `i < L` and `0` for
  `L <= i < M`.
* `q` is `endpoint v = T^M(n)`; the identity `q = (3^O n + C)/2^M` is
  stated in `ℚ`, so it also asserts that the division is exact.
* The power of two has the integer exponent `3 d(T^k q) - 2 (H + k)`
  (`zpow` in `ℝ`), and both displayed inequalities are stated for every
  `k`.
* `r_i` is `runLen v i`, the length of the maximal block of ones of `v`
  starting at `i` (`takeWhile` on `v.drop i`); the word ends there or at
  a zero, which is the reading of "followed by a zero" (`v` is followed
  by the padding zeros). `r_L = 0` is stated as a conjunct; the score
  comparison `3 r_k - 2 k <= 3 r_p - 2 p` is read in `ℤ`.
* "L is pd of depth zero" is `IsPd n L ∧ depth (T^L n) = 0`. "n has at
  most M binary digits" is `Nat.size n <= M`, and `M <= 4L` is a
  separate conjunct. The closing sentence ("No convergence assertion is
  made") is a scope remark and asserts nothing.
-/
import Mathlib
import Collatz.Core

namespace Collatz.L829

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

/-- `H = 3 O`. -/
def pad (v : List Bool) : ℕ := 3 * v.count true

/-- `M = L + H`. -/
def modExp (v : List Bool) : ℕ := v.length + pad v

/-- `n = [-C (3^O)^(-1)]_(2^M)`, the least nonnegative residue. -/
def seed (v : List Bool) : ℕ :=
  ((-(carry v v.length : ZMod (2 ^ modExp v))) *
    ((3 ^ v.count true : ℕ) : ZMod (2 ^ modExp v))⁻¹).val

/-- The endpoint `q = T^M(n)`. -/
def endpoint (v : List Bool) : ℕ := collatzT^[modExp v] (seed v)

/-- `r_i`: the number of consecutive ones of `v` beginning at `i`
(`r_L = 0`). -/
def runLen (v : List Bool) (i : ℕ) : ℕ := ((v.drop i).takeWhile (fun b => b)).length

/-- The full claim: the seed's range and parity prefix `v 0^H`, the
endpoint identity and bounds, the uniform bound on every later score,
the finite suffix-score decision of every pd flag through time `L`, and
the binary-length bound. -/
def statement : Prop :=
  ∀ v : List Bool, v.head? = some true → 3 ≤ v.count true →
    0 < seed v ∧ seed v < 2 ^ modExp v ∧
    (∀ i (h : i < v.length), parityVec (seed v) i = v[i].toNat) ∧
    (∀ i, v.length ≤ i → i < modExp v → parityVec (seed v) i = 0) ∧
    (endpoint v : ℚ) = (3 ^ v.count true * seed v + carry v v.length) / 2 ^ modExp v ∧
    1 ≤ endpoint v ∧ endpoint v ≤ 3 ^ v.count true ∧
    (∀ k : ℕ,
      (2 : ℝ) ^ (((3 * depth (collatzT^[k] (endpoint v)) : ℕ) : ℤ) -
          ((2 * (pad v + k) : ℕ) : ℤ)) ≤
        8 * (27 / 64 : ℝ) ^ v.count true * (27 / 32 : ℝ) ^ k ∧
      8 * (27 / 64 : ℝ) ^ v.count true * (27 / 32 : ℝ) ^ k < 1) ∧
    runLen v v.length = 0 ∧
    (∀ p, p ≤ v.length →
      (IsPd (seed v) p ↔
        ∀ k, p ≤ k → k ≤ v.length →
          3 * (runLen v k : ℤ) - 2 * k ≤ 3 * (runLen v p : ℤ) - 2 * p)) ∧
    IsPd (seed v) v.length ∧ depth (collatzT^[v.length] (seed v)) = 0 ∧
    Nat.size (seed v) ≤ modExp v ∧ modExp v ≤ 4 * v.length

end Collatz.L829
