/-
Collatz/G0Cycles/L1090_FullTailHeadNonvanishing/Statement.lean -- the
statement of claim L1090 (actual full-tail heads cannot vanish).

Wiki claim: wiki/theory/g0_cycles/L1090_full_tail_head_nonvanishing.
Statement field: Let 2<=K<A and 0=q_0<...<q_(K-1)<A define the actual
rational shortcut-map cycle y_i. Set C_i=floor(Ai/K), C_K=A,
g=gcd(A,K), choose 1<=h<K and u with Ah-Ku=g, and let
Uv_i=2^(C_(i+1)-C_i)v_(i+1) cyclically. With a_i=2^(q_i-C_i),
v_i=a_i y_i, S=2^(-min_i(q_i-C_i)), M=2^u U^(-h), b=2S(1-M)a and
x=2S(1-M)v, put Q=(sum_i b_i 3^(K-1-i)2^C_i)/(2^A-3^K). Then Q=x_0 and
each head (3Q+b_0)3^j+sum_(i=1)^j b_i3^(j-i)2^C_i equals
2^C_(j+1)x_(j+1) and is nonzero, for 0<=j<K, using C_K=A and x_K=x_0.

Rendering notes:

* Indices are `Fin K` (with `[NeZero K]`; `2 ≤ K` is a hypothesis),
  so `i + 1` is the cyclic successor and vectors are `Fin K → ℚ`.
  `C_i` is `Cw K A i = A * i / K` (ℕ division is the floor), defined
  on all of ℕ so that `C_K = Cw K A K = A` holds by computation and
  `C_(i+1)` for `i = K-1` is `A`. The side `q_K = A` of the cycle is
  `qExt` (the extension of `q` by `A` at `K`).
* "The actual rational shortcut-map cycle y_i": `y : Fin K → ℚ` is the
  odd-entry sequence of the orbit, given by its defining composition
  equations `2^(q_(i+1)-q_i) y_(i+1) = 3 y_i + 1` cyclically, with
  `q_K = A` closing the cycle (the exponent `qExt (i+1) - q i` is a
  positive natural number by `StrictMono` and `q i < A`). Since
  `2^A ≠ 3^K` this linear system has the unique solution
  `y_i = rho_i/(2^A - 3^K)`; the proof derives that every `y_i` has
  2-adic valuation zero, which is the parity content of "actual".
* `U` is `Uop`, `(Uv)_i = 2^(C_(i+1)-C_i) v_(i+1)` with the cyclic
  successor; `a_i = 2^(q_i-C_i)` is `aVec` (integer power of two,
  `zpow` in ℚ), `v_i = a_i y_i`.
* `M = 2^u U^(-h)` is the function `M` characterized by
  `M (U^h w) = 2^u w` for all `w` (`Uop^[h]` is the `h`-fold iterate);
  since `U` is invertible this determines `M` uniquely, so quantifying
  over all such `M` is quantifying over `2^u U^(-h)`. `u : ℤ` is any
  integer with `A h - K u = gcd(A, K)`, and `1 ≤ h < K`.
* `S = 2^(-m)` with `m = min_i (q_i - C_i)`: `m` is given by the
  hypothesis `IsLeast (Set.range fun i => q_i - C_i) m` (integers).
* `2S(1-M)w` is `sVec S M w`; `b` and `x` are `sVec S M a` and
  `sVec S M v`. `Q` is `Qval`. The head for `j` is `head`, its sum
  running over `1 ≤ i ≤ j`; `x_(j+1)` is `x (j + 1)` with the cyclic
  successor (so `x_K = x_0`) and `2^C_(j+1)` is `2 ^ Cw K A (j + 1)`.
* The conclusion for each `j : Fin K` (that is `0 ≤ j < K`) is
  `head = 2^C_(j+1) x_(j+1)` and `head ≠ 0`; `Q = x_0` is stated once.
-/
import Mathlib

namespace Collatz.L1090

/-- `C_i = floor(A i / K)`; `Cw K A K = A`. -/
def Cw (K A n : ℕ) : ℕ := A * n / K

/-- `q` extended by `q_K = A`. -/
def qExt (K A : ℕ) (q : Fin K → ℕ) (n : ℕ) : ℕ :=
  if h : n < K then q ⟨n, h⟩ else A

/-- `a_i = 2^(q_i - C_i)`. -/
def aVec (K A : ℕ) (q : Fin K → ℕ) : Fin K → ℚ :=
  fun i => (2 : ℚ) ^ ((q i : ℤ) - (Cw K A i : ℤ))

/-- `(Uv)_i = 2^(C_(i+1) - C_i) v_(i+1)`, cyclically. -/
def Uop (K A : ℕ) [NeZero K] (v : Fin K → ℚ) : Fin K → ℚ :=
  fun i => (2 : ℚ) ^ ((Cw K A (i.val + 1) : ℤ) - (Cw K A i.val : ℤ)) * v (i + 1)

/-- `2S(1-M)w`. -/
def sVec (K : ℕ) (S : ℚ) (M : (Fin K → ℚ) → (Fin K → ℚ)) (w : Fin K → ℚ) :
    Fin K → ℚ :=
  fun i => 2 * S * (w i - M w i)

/-- `Q = (sum_i b_i 3^(K-1-i) 2^C_i)/(2^A - 3^K)`. -/
def Qval (K A : ℕ) (b : Fin K → ℚ) : ℚ :=
  (∑ i : Fin K, b i * 3 ^ (K - 1 - i.val) * 2 ^ Cw K A i.val) /
    (2 ^ A - 3 ^ K)

/-- The head `(3Q+b_0)3^j + sum_(i=1)^j b_i 3^(j-i) 2^C_i`. -/
def head (K A : ℕ) [NeZero K] (b : Fin K → ℚ) (Q : ℚ) (j : Fin K) : ℚ :=
  (3 * Q + b 0) * 3 ^ j.val +
    ∑ i ∈ Finset.univ.filter (fun i : Fin K => 1 ≤ i.val ∧ i ≤ j),
      b i * 3 ^ (j.val - i.val) * 2 ^ Cw K A i.val

/-- The statement of claim L1090. -/
def statement : Prop :=
  ∀ (K : ℕ) [NeZero K] (A : ℕ), 2 ≤ K → K < A →
  ∀ q : Fin K → ℕ, q 0 = 0 → StrictMono q → (∀ i, q i < A) →
  ∀ y : Fin K → ℚ,
    (∀ i : Fin K, (2 : ℚ) ^ (qExt K A q (i.val + 1) - q i) * y (i + 1) =
      3 * y i + 1) →
  ∀ (h : ℕ) (u : ℤ), 1 ≤ h → h < K →
    (A : ℤ) * h - K * u = (Nat.gcd A K : ℤ) →
  ∀ M : (Fin K → ℚ) → (Fin K → ℚ),
    (∀ w : Fin K → ℚ, M ((Uop K A)^[h] w) = (2 : ℚ) ^ u • w) →
  ∀ (m : ℤ) (S : ℚ),
    IsLeast (Set.range fun i : Fin K => (q i : ℤ) - (Cw K A i.val : ℤ)) m →
    S = (2 : ℚ) ^ (-m) →
    Qval K A (sVec K S M (aVec K A q)) =
        sVec K S M (fun i => aVec K A q i * y i) 0 ∧
    ∀ j : Fin K,
      head K A (sVec K S M (aVec K A q)) (Qval K A (sVec K S M (aVec K A q))) j =
          2 ^ Cw K A (j.val + 1) *
            sVec K S M (fun i => aVec K A q i * y i) (j + 1) ∧
      head K A (sVec K S M (aVec K A q)) (Qval K A (sVec K S M (aVec K A q))) j
        ≠ 0

end Collatz.L1090
