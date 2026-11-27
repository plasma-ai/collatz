/-
Collatz/G0Cycles/L2731_CyclicDenominator/Statement.lean -- the statement of
claim L2731 (exact cyclic denominator of the shifted gcd).

Wiki claim: wiki/theory/g0_cycles/shifted_gcd/L2731_cyclic_denominator.
Statement field: Let w=(e_0,...,e_(K-1)) have positive integer exponents, E=sum e_i and D=2^E-3^K>0. Put H=gcd_i(e_i-1)>0, M=2^H-1, t_i=(2^(e_i-1)-1)/M, S_j=sum_(i<j)e_i, C_0=sum_(j=0)^(K-1)3^(K-1-j)2^S_j and T_0=sum_(j=0)^(K-1)3^(K-1-j)2^S_j t_j, with C_i and T_i defined by rotation. The positive rational literal-unit 3x+1 cycle of this word is x_i=C_i/D, with 2^e_i x_(i+1)=3x_i+1 cyclically; write x_i=n_i/q with one common reduced positive odd denominator q and odd positive numerators n_i, and put G=gcd_i(n_i+q). Then tau=gcd(D,T_0)=gcd_i T_i, d=D/tau, U_i=T_i/tau, and G/(2q)=M/d. Moreover gcd_i U_i=1, 2^e_i U_(i+1)=3U_i+d t_i cyclically, q=d/gcd(M,d) and G/2=M/gcd(M,d). A failure d<M automatically has every cycle value greater than one; any counterexample to G<=2q therefore has H>=2 and log_2(3)<E/K<2.

Rendering notes:

* A word is `e : Fin K → ℕ` with `[NeZero K]`; `K ≥ 1` is already forced by
  `D > 0` (for `K = 0` the quantity `D` is `0`), so the instance adds no
  restriction. Indices `i + 1` are `Fin K` addition, which wraps, so
  "cyclically" is literal. Positivity of the exponents is the hypothesis
  `∀ i, 0 < e i`, `D > 0` is `0 < D e` (`D e` is the truncated natural
  difference, which is the true difference exactly when it is positive),
  and `H > 0` is `0 < H e`.
* `H e` is `Finset.univ.gcd (fun i => e i - 1)`; `t e i` uses ℕ division,
  exact because `H e ∣ e i - 1` gives `M e ∣ 2 ^ (e i - 1) - 1`.
* `S_j = sum_(i<j) e_i` is `partialSum`, `C_0` is `affineNumerator`, `T_0` is
  `shiftedNumerator`; "defined by rotation" is `rotate`: `C e i` and `T e i`
  apply `C_0` and `T_0` to the word `(e_i, e_(i+1), ...)` read cyclically,
  with `t` rotated alongside (`t` itself is a function of `e_i` and the
  global `M`, so it rotates with the word).
* `cycleValue e i` is `x_i = C_i / D` in ℚ. The statement asserts that these
  are positive and satisfy `2^e_i x_(i+1) = 3 x_i + 1`.
* "write x_i = n_i / q with one common reduced positive odd denominator q and
  odd positive numerators n_i" is `Reduced e q n`: `q` positive and odd, each
  `n i` positive and odd with `n i / q = x_i` and `gcd (n i) q = 1`. The
  statement asserts that such `q`, `n` exist and that every such pair
  satisfies the conclusions (the reduced pair is unique, so this is the
  phrase "write").
* `G` is `Finset.univ.gcd (fun i => n i + q)`, `tau e = gcd(D, T_0)`,
  `dd e = d = D / tau`, `U e i = T_i / tau`, all with ℕ division. The
  conclusion states `tau = gcd_i T_i`, that every `U_i` is positive
  (`U_i` is an ordinary integer since `tau ∣ T_i`), `gcd_i U_i = 1`, the
  cyclic recurrence, `G/(2q) = M/d` and `G/2 = M/gcd(M,d)` in ℚ, and
  `q = d / gcd(M,d)` (ℕ division, exact since `gcd(M,d) ∣ d`).
* "A failure d < M automatically has every cycle value greater than one" is
  `dd e < M e → ∀ i, 1 < cycleValue e i`. "any counterexample to G <= 2q
  therefore has H >= 2 and log_2(3) < E/K < 2" is
  `2 * q < G → 2 ≤ H e ∧ logb 2 3 < E/K ∧ E/K < 2` with `E/K` in ℝ.
-/
import Mathlib

namespace Collatz.L2731

/-- The word `w` read cyclically from phase `i`: `(w_i, w_(i+1), ...)`. -/
def rotate {K : ℕ} [NeZero K] (w : Fin K → ℕ) (i : Fin K) : Fin K → ℕ :=
  fun m => w (i + m)

/-- The prefix sum `S_j = sum_(i<j) w_i`. -/
def partialSum {K : ℕ} [NeZero K] (w : Fin K → ℕ) (j : Fin K) : ℕ :=
  ∑ i ∈ Finset.univ.filter (· < j), w i

/-- `C_0 = sum_(j<K) 3^(K-1-j) 2^S_j`. -/
def affineNumerator {K : ℕ} [NeZero K] (w : Fin K → ℕ) : ℕ :=
  ∑ j : Fin K, 3 ^ (K - 1 - j.val) * 2 ^ partialSum w j

/-- `T_0 = sum_(j<K) 3^(K-1-j) 2^S_j t_j`. -/
def shiftedNumerator {K : ℕ} [NeZero K] (w t : Fin K → ℕ) : ℕ :=
  ∑ j : Fin K, 3 ^ (K - 1 - j.val) * 2 ^ partialSum w j * t j

/-- The letter sum `E`. -/
def E {K : ℕ} [NeZero K] (e : Fin K → ℕ) : ℕ := ∑ i, e i

/-- `D = 2^E - 3^K`. -/
def D {K : ℕ} [NeZero K] (e : Fin K → ℕ) : ℕ := 2 ^ E e - 3 ^ K

/-- `H = gcd_i (e_i - 1)`. -/
def H {K : ℕ} [NeZero K] (e : Fin K → ℕ) : ℕ := Finset.univ.gcd (fun i => e i - 1)

/-- `M = 2^H - 1`. -/
def M {K : ℕ} [NeZero K] (e : Fin K → ℕ) : ℕ := 2 ^ H e - 1

/-- `t_i = (2^(e_i - 1) - 1) / M`. -/
def t {K : ℕ} [NeZero K] (e : Fin K → ℕ) (i : Fin K) : ℕ := (2 ^ (e i - 1) - 1) / M e

/-- `C_i`: `C_0` of the rotation of the word starting at phase `i`. -/
def C {K : ℕ} [NeZero K] (e : Fin K → ℕ) (i : Fin K) : ℕ :=
  affineNumerator (rotate e i)

/-- `T_i`: `T_0` of the rotation of the word and of `t` starting at phase `i`. -/
def T {K : ℕ} [NeZero K] (e : Fin K → ℕ) (i : Fin K) : ℕ :=
  shiftedNumerator (rotate e i) (rotate (t e) i)

/-- The cycle value `x_i = C_i / D`. -/
def cycleValue {K : ℕ} [NeZero K] (e : Fin K → ℕ) (i : Fin K) : ℚ :=
  (C e i : ℚ) / (D e : ℚ)

/-- `tau = gcd(D, T_0)`. -/
def tau {K : ℕ} [NeZero K] (e : Fin K → ℕ) : ℕ := Nat.gcd (D e) (T e 0)

/-- `d = D / tau`. -/
def dd {K : ℕ} [NeZero K] (e : Fin K → ℕ) : ℕ := D e / tau e

/-- `U_i = T_i / tau`. -/
def U {K : ℕ} [NeZero K] (e : Fin K → ℕ) (i : Fin K) : ℕ := T e i / tau e

/-- `x_i = n_i / q` with one common reduced positive odd denominator `q` and
odd positive numerators `n_i`. -/
def Reduced {K : ℕ} [NeZero K] (e : Fin K → ℕ) (q : ℕ) (n : Fin K → ℕ) : Prop :=
  0 < q ∧ Odd q ∧
    ∀ i, 0 < n i ∧ Odd (n i) ∧ (n i : ℚ) / (q : ℚ) = cycleValue e i ∧ Nat.Coprime (n i) q

/-- Claim L2731. -/
def statement : Prop :=
  ∀ (K : ℕ) [NeZero K] (e : Fin K → ℕ), (∀ i, 0 < e i) → 0 < D e → 0 < H e →
    (∀ i, 0 < cycleValue e i ∧
      (2 : ℚ) ^ e i * cycleValue e (i + 1) = 3 * cycleValue e i + 1) ∧
    (∃ (q : ℕ) (n : Fin K → ℕ), Reduced e q n) ∧
    ∀ (q : ℕ) (n : Fin K → ℕ), Reduced e q n →
      tau e = Finset.univ.gcd (T e) ∧
      (∀ i, 0 < U e i) ∧
      ((Finset.univ.gcd (fun i => n i + q) : ℕ) : ℚ) / (2 * (q : ℚ)) = (M e : ℚ) / (dd e : ℚ) ∧
      Finset.univ.gcd (U e) = 1 ∧
      (∀ i, 2 ^ e i * U e (i + 1) = 3 * U e i + dd e * t e i) ∧
      q = dd e / Nat.gcd (M e) (dd e) ∧
      ((Finset.univ.gcd (fun i => n i + q) : ℕ) : ℚ) / 2 = (M e : ℚ) / (Nat.gcd (M e) (dd e) : ℚ) ∧
      (dd e < M e → ∀ i, 1 < cycleValue e i) ∧
      (2 * q < Finset.univ.gcd (fun i => n i + q) →
        2 ≤ H e ∧ Real.logb 2 3 < (E e : ℝ) / K ∧ (E e : ℝ) / K < 2)

end Collatz.L2731
