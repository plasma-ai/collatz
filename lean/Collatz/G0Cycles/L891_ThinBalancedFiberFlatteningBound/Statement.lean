/-
Collatz/G0Cycles/L891_ThinBalancedFiberFlatteningBound/Statement.lean -- the
statement of claim L891 (thin balanced fiber flattening bound).

Wiki claim: wiki/theory/g0_cycles/L891_thin_balanced_fiber_flattening_bound.
Statement field: For each integer n>=1 take A=24n, K=14n, a=b=12n, j=2n+1,
alpha=3^(12n-1), W=2^(12n), and M=33n. For independent uniform
half-words u,v of weights 2n+1,12n-1 define X=floor(alpha*S(u)/W),
Y=S(v), where S is the literal shortcut carry. Both factors are
nonsingleton, X is uniform on binom(12n,2n+1) distinct atoms, Y is
uniform on 12n atoms, and floor(S(uv)/W)=X+Y. After division by
2^(21n), both factors and their sum lie in [0,1), without wrapping.
The conductor D=2^(24n)-3^(14n) exceeds 2^(24n-1), and K/A=7/12.
For every 1<q<infinity, q'=q/(q-1),
||law(X+Y)||_q >= (12n)^(-1/q')*||law(X)||_q.
Hence no fixed epsilon>0 and starting n can make the bound
||law(X+Y)||_q <= 2^(-epsilon*21n)*||law(X)||_q hold on this
entire family, even when 21n is required to be a multiple of any
prescribed integer block length. For example it fails whenever
n>=max(16,ceil((4/(21*epsilon*q'))^2)).

Rendering notes:

* Words `b_0 b_1 ... b_(L-1)` are `Fin L -> Bool`; the first bit is
  `b_0`. The literal shortcut carry is the carry of the companion claim
  L889, `S(w) = sum_(i : b_i = 1) 2^i * 3^(sum_(h > i) b_h)`, the affine
  numerator of the shortcut map along the word read in chronological
  order (`T^L(x) = (3^wt(w) x + S(w)) / 2^L` on the parity cylinder of
  `w`).
  The concatenation `uv` of the two half-words is `Fin.append u v`
  (`cat`), a word of length `a + b = 24n`.
* The half-words have length `a = b = 12n`, `u` of weight `j = 2n+1` and
  `v` of weight `12n-1 = K - j`; independence and uniformity are the
  uniform measure on the pair space `half (12n) (2n+1) x half (12n) (12n-1)`
  (`pairs`), and every law is the pushforward of that measure (`law`).
  `alpha`, `W`, `M` are `alpha`, `W`, `M`; `A`, `K` enter through `D` and
  `K/A`.
* "Both factors are nonsingleton" is that the atom sets (images of `X`,
  `Y` on the pair space) have more than one element; "X is uniform on
  binom(12n,2n+1) distinct atoms" is that its atom set has exactly that
  many elements, each of law `1/binom(12n,2n+1)`, and likewise `Y` with
  `12n` atoms of law `1/(12n)`. The floors are ℕ division.
* "After division by 2^(21n), both factors and their sum lie in [0,1),
  without wrapping" is stated for every pair: `X/2^(21n)`, `Y/2^(21n)` and
  the real sum `X/2^(21n) + Y/2^(21n)` lie in `[0,1)`, so the sum needs no
  reduction modulo 1. The role of `M = 33n` (normalization of the carry
  by `2^M` before coarsening at `W` gives the grid `2^(-21n)`) is
  rendered as the bound `S(uv) < 2^M` on every pair.
* `D` is an integer; `K/A = 7/12` is an equality of rationals.
* The `l^q` norm is the counting norm `(sum_x rho(x)^q)^(1/q)` over the
  atoms (`lpNorm`), with real powers `Real.rpow`, `q' = q/(q-1)`, and
  `law(X+Y)` the law of the sum `X + Y` on the pair space.
* The proposed bound at `(n, q, epsilon)` is `flatGain`. "No fixed
  epsilon > 0 and starting n can make the bound hold on the entire
  family, even when 21n is required to be a multiple of any prescribed
  integer block length" is read for each `1 < q`: for every
  `epsilon > 0`, starting index `n_0` and block length `B >= 1` some
  `n >= max(n_0, 1)` with `B | 21n` violates the bound. The explicit
  failure range is `max(16, ceil((4/(21 epsilon q'))^2)) <= n`, with the
  ceiling `Nat.ceil`.
-/
import Mathlib

namespace Collatz.L891

/-- A binary word of length `L`: `b_0 b_1 ... b_(L-1)`. -/
abbrev Word (L : ℕ) : Type := Fin L → Bool

/-- The weight (number of ones). -/
def wt {L : ℕ} (w : Word L) : ℕ := ∑ i, if w i = true then 1 else 0

/-- The literal shortcut carry `S(w) = ∑_{i : b_i = 1} 2^i * 3^(∑_{h > i} b_h)`. -/
def S {L : ℕ} (w : Word L) : ℕ :=
  ∑ i : Fin L, if w i = true then
    2 ^ (i : ℕ) * 3 ^ (∑ h : Fin L, if i < h ∧ w h = true then 1 else 0) else 0

/-- Concatenation `uv` of two words. -/
def cat {a b : ℕ} (u : Word a) (v : Word b) : Word (a + b) := Fin.append u v

/-- The half-words of length `a` and weight `k`. -/
def half (a k : ℕ) : Finset (Word a) := Finset.univ.filter fun u => wt u = k

/-- The law of `f` under the uniform measure on `s`. -/
noncomputable def law {β : Type*} (s : Finset β) (f : β → ℕ) (x : ℕ) : ℝ :=
  ((s.filter fun b => f b = x).card : ℝ) / s.card

/-- The counting `ℓ^q` norm `(∑_x ρ(x)^q)^(1/q)` of the law of `f` on `s`. -/
noncomputable def lpNorm {β : Type*} (s : Finset β) (f : β → ℕ) (q : ℝ) : ℝ :=
  (∑ x ∈ s.image f, law s f x ^ q) ^ (1 / q)

/-- `alpha = 3^(12n-1)`. -/
def alpha (n : ℕ) : ℕ := 3 ^ (12 * n - 1)

/-- The coarse window `W = 2^(12n)`. -/
def W (n : ℕ) : ℕ := 2 ^ (12 * n)

/-- The normalization exponent `M = 33n`. -/
def M (n : ℕ) : ℕ := 33 * n

/-- The pair space of independent uniform half-words `u, v` of length
`a = b = 12n` and weights `2n+1`, `12n-1`. -/
def pairs (n : ℕ) : Finset (Word (12 * n) × Word (12 * n)) :=
  half (12 * n) (2 * n + 1) ×ˢ half (12 * n) (12 * n - 1)

/-- The left factor `X = floor(alpha * S(u) / W)`. -/
def X (n : ℕ) (p : Word (12 * n) × Word (12 * n)) : ℕ := alpha n * S p.1 / W n

/-- The right factor `Y = S(v)`. -/
def Y (n : ℕ) (p : Word (12 * n) × Word (12 * n)) : ℕ := S p.2

/-- The proposed uniform gain at `(n, q, epsilon)`:
`||law(X+Y)||_q <= 2^(-epsilon*21n) * ||law(X)||_q`. -/
def flatGain (n : ℕ) (q ε : ℝ) : Prop :=
  lpNorm (pairs n) (fun p => X n p + Y n p) q ≤
    (2 : ℝ) ^ (-ε * ((21 * n : ℕ) : ℝ)) * lpNorm (pairs n) (X n) q

/-- The thin balanced fiber at each `n >= 1`: nonsingleton uniform factors,
the exact quotient identity, the no-wrap grid, the conductor and slope, and
the convolution lower bound. -/
def thinFiber : Prop :=
  ∀ n : ℕ, 1 ≤ n →
    let A := 24 * n
    let K := 14 * n
    let C := (12 * n).choose (2 * n + 1)
    let P := pairs n
    let D : ℤ := 2 ^ A - 3 ^ K
    (1 < (P.image (X n)).card ∧ 1 < (P.image (Y n)).card) ∧
    ((P.image (X n)).card = C ∧ ∀ x ∈ P.image (X n), law P (X n) x = 1 / (C : ℝ)) ∧
    ((P.image (Y n)).card = 12 * n ∧
      ∀ y ∈ P.image (Y n), law P (Y n) y = 1 / ((12 * n : ℕ) : ℝ)) ∧
    (∀ p ∈ P, S (cat p.1 p.2) / W n = X n p + Y n p) ∧
    (∀ p ∈ P, S (cat p.1 p.2) < 2 ^ M n ∧
      (X n p : ℝ) / 2 ^ (21 * n) ∈ Set.Ico (0 : ℝ) 1 ∧
      (Y n p : ℝ) / 2 ^ (21 * n) ∈ Set.Ico (0 : ℝ) 1 ∧
      (X n p : ℝ) / 2 ^ (21 * n) + (Y n p : ℝ) / 2 ^ (21 * n) ∈ Set.Ico (0 : ℝ) 1) ∧
    (2 : ℤ) ^ (A - 1) < D ∧ (K : ℚ) / A = 7 / 12 ∧
    ∀ q : ℝ, 1 < q →
      ((12 * n : ℕ) : ℝ) ^ (-(1 / (q / (q - 1)))) * lpNorm P (X n) q ≤
        lpNorm P (fun p => X n p + Y n p) q

/-- "Hence no fixed epsilon>0 and starting n can make the bound hold on this
entire family, even when 21n is required to be a multiple of any prescribed
integer block length". -/
def noUniformGain : Prop :=
  ∀ q : ℝ, 1 < q → ∀ ε : ℝ, 0 < ε → ∀ n₀ B : ℕ, 1 ≤ B →
    ∃ n : ℕ, n₀ ≤ n ∧ 1 ≤ n ∧ B ∣ 21 * n ∧ ¬ flatGain n q ε

/-- "For example it fails whenever n>=max(16,ceil((4/(21*epsilon*q'))^2))". -/
def explicitFailure : Prop :=
  ∀ q : ℝ, 1 < q → ∀ ε : ℝ, 0 < ε → ∀ n : ℕ,
    max 16 ⌈(4 / (21 * ε * (q / (q - 1)))) ^ 2⌉₊ ≤ n → ¬ flatGain n q ε

/-- The wiki statement of claim L891. -/
def statement : Prop :=
  thinFiber ∧ noUniformGain ∧ explicitFailure

end Collatz.L891
