/-
Collatz/G0Cycles/L10595_RotationMinimumReturn/Statement.lean -- the
statement of claim L10595 (rotation-minimum literal return).

Wiki claim: wiki/theory/g0_cycles/L10595_rotation_minimum_return.
Statement field: Let m>=3 and b be odd integers and let one positive odd
rational cycle x satisfy 2^e_i x_(i+1)=m x_i+b, with positive cyclic word
e of length K and sum A. Put S(i)=sum_(l<i)e_l for 0<=i<=K,
extend S by S(i+K)=S(i)+A, and put
H^j_i=S(i+j)-S(i)-floor(jA/K). For a nonempty set J of rotations
and integers c_j, put h_i=min_(j in J)(H^j_i+c_j). The word
v_i=e_i+h_(i+1)-h_i is positive and has a positive literal rational
cycle y of total exponent A and presented length K. If h differs
from every selected shifted profile, max y<max x; otherwise y is
the corresponding source rotation. Admission with conductor dividing
a positive odd Q remains exactly D | b Q C_h after a common height shift
to nonnegative entries, where D=2^A-m^K and
C_h=sum_i m^(K-1-i)2^(S(i)+h_i). For arbitrary integer h, membership
in the class of all such minima is equivalent to h_i=min_j(H^j_i+c_j*)
for every i, where c_j*=max_l(h_l-H^j_l). If K=d t and A=d a
for positive integers d,t,a,
the choice J={0,t,...,(d-1)t}, c_j=0 yields a word of period
dividing t and t-step total a, without asserting its integrality.

Rendering notes:

* Cyclic words and cycles are `ℕ`-indexed `K`-periodic sequences
  (`e (i + K) = e i`, `x (i + K) = x i`), with `0 < K`; the word has
  letters `1 ≤ e i` and `A` is its period sum. `S e i` is the prefix
  sum over `range i`; the extension `S(i+K) = S(i) + A` is automatic
  for a periodic word. The cycle `x` consists of positive rationals
  with odd numerator and odd denominator, `m b : ℤ`, `3 ≤ m`, both
  odd; its equations are the cyclic `2^e_i x_(i+1) = m x_i + b`.
* `H K A e j i` is `H^j_i`, with the floor `⌊jA/K⌋` the integer floor
  of the rational `j * A / K`. A "set of rotations" is a `Finset ℕ`
  of indices `j < K`; the integers `c_j` are `c : ℕ → ℤ`, and `h` is
  an `ℕ → ℤ` function.
* "`h_i = min_{j ∈ J}(H^j_i + c_j)`" is the predicate
  `IsRotationMin`: for each `i`, `h i` bounds every selected value
  `H^j_i + c_j` from below and equals one of them. The "class of all
  such minima" is `IsRotationMinClass` (some nonempty `J ⊆ [0,K)` and
  some `c`). `V e h` is the word `v_i = e_i + h_(i+1) - h_i`.
* "Positive" for `v` is `1 ≤ v i`; "total exponent `A`, presented
  length `K`" is `v (i + K) = v i` and `∑_{i<K} v_i = A`. A "positive
  literal rational cycle" `y` of `v` is `IsCycle`: positive rationals,
  `K`-periodic, with the literal equations `2^v_i y_(i+1) = m y_i + b`
  (an integer power of 2, `v_i ≥ 1`). The statement asserts that such
  a `y` exists and then states the remaining parts for every such `y`.
* "`max y < max x`" is the strict inequality of the maxima over one
  period `range K` (`Finset.sup'`). "`h` differs from every selected
  shifted profile" is `h ≠ (fun i => H^j_i + c_j)` for each `j ∈ J`
  as functions on `ℕ`; "otherwise `y` is the corresponding source
  rotation" is: if `h` equals the profile of `j ∈ J`, then
  `y i = x (i + j)` for every `i`.
* "Admission with conductor dividing `Q`" for the positive odd
  integer `Q` is that every `Q y_i` is an odd integer. The "common
  height shift to nonnegative entries" is an integer `s` with
  `0 ≤ h i + s` for all `i`; `C_h` is `Ch m K e g` for the shifted
  height `g = h + s`, an integer (the exponent `S(i) + g_i` is
  nonnegative, written with `Int.toNat`). `D | b Q C_h` is integer
  divisibility of `2^A - m^K` into `b * Q * Ch ..`.
* The membership part quantifies over an arbitrary `h : ℕ → ℤ`, and
  over integers `cs j` for `j < K` that are the maxima
  `max_{l<K}(h_l - H^j_l)` (`h l - H j l ≤ cs j` for all `l < K`,
  with equality at some `l < K`); the test is `IsRotationMin` over all
  rotations `range K` with the constants `cs`.
* The fold part: for positive naturals `d t a` with `K = d * t` and
  `A = d * a`, and any `h` that is the `IsRotationMin` of
  `J = {0, t, ..., (d-1)t}` (`(range d).image (· * t)`) with all
  `c_j = 0`: the word `V e h` has `t` as a period
  (`v (i + t) = v i`) and every window of `t` consecutive letters
  sums to `a`. Integrality is not asserted.
-/
import Mathlib

open Finset

namespace Collatz.L10595

/-- The prefix sum `S(i) = ∑_{l<i} e_l` of a word. -/
def S (e : ℕ → ℕ) (i : ℕ) : ℕ :=
  ∑ l ∈ range i, e l

/-- The shifted source-rotation height `H^j_i = S(i+j) - S(i) - ⌊jA/K⌋`. -/
def H (K A : ℕ) (e : ℕ → ℕ) (j i : ℕ) : ℤ :=
  (S e (i + j) : ℤ) - S e i - ⌊(j : ℚ) * A / K⌋

/-- `h_i = min_{j ∈ J}(H^j_i + c_j)` for every `i`: `h i` is a lower
bound of the selected values and attained by one of them. -/
def IsRotationMin (K A : ℕ) (e : ℕ → ℕ) (J : Finset ℕ) (c : ℕ → ℤ)
    (h : ℕ → ℤ) : Prop :=
  ∀ i, (∀ j ∈ J, h i ≤ H K A e j i + c j) ∧ ∃ j ∈ J, h i = H K A e j i + c j

/-- `h` belongs to the class of all minima over nonempty sets of
rotations `J ⊆ [0, K)` and integer constants `c`. -/
def IsRotationMinClass (K A : ℕ) (e : ℕ → ℕ) (h : ℕ → ℤ) : Prop :=
  ∃ J : Finset ℕ, J.Nonempty ∧ (∀ j ∈ J, j < K) ∧
    ∃ c : ℕ → ℤ, IsRotationMin K A e J c h

/-- The height-shifted word `v_i = e_i + h_(i+1) - h_i`. -/
def V (e : ℕ → ℕ) (h : ℕ → ℤ) (i : ℕ) : ℤ :=
  e i + h (i + 1) - h i

/-- `y` is a positive literal rational cycle of the word `v` with
presented length `K`: `2^v_i y_(i+1) = m y_i + b`. -/
def IsCycle (m b : ℤ) (K : ℕ) (v : ℕ → ℤ) (y : ℕ → ℚ) : Prop :=
  (∀ i, 0 < y i) ∧ (∀ i, y (i + K) = y i) ∧
    ∀ i, (2 : ℚ) ^ (v i) * y (i + 1) = m * y i + b

/-- `C_h = ∑_{i<K} m^(K-1-i) 2^(S(i) + g_i)` for a height `g` with
nonnegative entries. -/
def Ch (m : ℤ) (K : ℕ) (e : ℕ → ℕ) (g : ℕ → ℤ) : ℤ :=
  ∑ i ∈ range K, m ^ (K - 1 - i) * 2 ^ (S e i + (g i).toNat)

/-- The statement of claim L10595. -/
def statement : Prop :=
  ∀ (m b : ℤ) (K A : ℕ) (e : ℕ → ℕ) (x : ℕ → ℚ),
    3 ≤ m → Odd m → Odd b → 0 < K → (∀ i, 1 ≤ e i) →
    (∀ i, e (i + K) = e i) → A = ∑ i ∈ range K, e i →
    (∀ i, 0 < x i) → (∀ i, x (i + K) = x i) →
    (∀ i, Odd (x i).num ∧ Odd (x i).den) →
    (∀ i, (2 : ℚ) ^ (e i) * x (i + 1) = m * x i + b) →
    (∀ (J : Finset ℕ) (c : ℕ → ℤ) (h : ℕ → ℤ), J.Nonempty →
        (∀ j ∈ J, j < K) → IsRotationMin K A e J c h →
      ((∀ i, 1 ≤ V e h i) ∧ (∀ i, V e h (i + K) = V e h i) ∧
        ∑ i ∈ range K, V e h i = A) ∧
      (∃ y, IsCycle m b K (V e h) y) ∧
      ∀ y, IsCycle m b K (V e h) y →
        (∀ (hK : 0 < K), (∀ j ∈ J, h ≠ fun i => H K A e j i + c j) →
          (range K).sup' (nonempty_range_iff.2 hK.ne') y <
            (range K).sup' (nonempty_range_iff.2 hK.ne') x) ∧
        (∀ j ∈ J, h = (fun i => H K A e j i + c j) → ∀ i, y i = x (i + j)) ∧
        ∀ Q : ℤ, 0 < Q → Odd Q → ∀ s : ℤ, (∀ i, 0 ≤ h i + s) →
          ((∀ i, ∃ n : ℤ, Odd n ∧ (Q : ℚ) * y i = n) ↔
            (2 ^ A - m ^ K : ℤ) ∣ b * Q * Ch m K e (fun i => h i + s))) ∧
    (∀ (h cs : ℕ → ℤ),
        (∀ j < K, (∀ l < K, h l - H K A e j l ≤ cs j) ∧
          ∃ l < K, h l - H K A e j l = cs j) →
        (IsRotationMinClass K A e h ↔ IsRotationMin K A e (range K) cs h)) ∧
    (∀ d t a : ℕ, 0 < d → 0 < t → 0 < a → K = d * t → A = d * a →
      ∀ h : ℕ → ℤ,
        IsRotationMin K A e ((range d).image (· * t)) (fun _ => 0) h →
        (∀ i, V e h (i + t) = V e h i) ∧
          ∀ i, ∑ l ∈ range t, V e h (i + l) = a)

end Collatz.L10595
