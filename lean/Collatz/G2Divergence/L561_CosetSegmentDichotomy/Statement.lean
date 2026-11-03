/-
Collatz/G2Divergence/L561_CosetSegmentDichotomy/Statement.lean -- the
statement of claim L561 (coset-segment dichotomy).

Wiki claim: wiki/theory/g2_divergence/L561_coset_segment_dichotomy.
Statement field: Fix n>=2 and put U_n=(Z/3^n Z)^*. If q>=2 and z is a
unit modulo q, rep_q(z) denotes the unique integer r with 1<=r<q and
r==z (mod q). Negative exponents denote inverses in the displayed unit
group. For every integer k put M_n(k)=rep_{3^n}(2^{-1}8^{-k}) and
P_n=2*3^{n-2}. Then:
(a) ORDER AND CUBE SUBGROUP. ord_{3^n}(8)=P_n, so M_n(k) depends only
on k modulo P_n. Moreover <8>={u^3:u in U_n} is exactly the cube
subgroup of U_n, has order P_n, and has index 3.
(b) MOD-9 LOCALIZATION. Reduction modulo 9 sends <8> onto {1,8} and
sends the coset 2^{-1}<8> onto exactly {4,5}. Equivalently, M_n(k)
mod 9 is in {4,5} for every integer k.
(c) FULL-PERIOD MINIMUM. On every complete period,
min_{0<=k<P_n} M_n(k)=4, and the minimizer is unique: M_n(k)=4 iff
k==-1 (mod P_n). Thus the unique minimizer in 0<=k<P_n is k=P_n-1.
(d) NO CONDUCTOR-GROWING FLOOR ON FULL PERIODS. The full-period
minimum is the constant 4 for every n>=2. Consequently there is no
real sequence b_n tending to +infinity for which, for all sufficiently
large n, M_n(k)>=b_n for every 0<=k<P_n.
(e) EXACT DYADIC--TRIADIC DUALITY. For the canonical representative
0<=k<P_n, put e=3k+1 and t=rep_{2^e}(-3^{-n}), where 3^{-n} means the
inverse of 3^n modulo 2^e. Then 0<t<2^e and, as an equality of
ordinary positive integers, 2^e M_n(k)=1+3^n t,
M_n(k)=(1+3^n t)/2^e. The exponent e and representative t are
attached to k in this canonical window; unlike M_n(k), they are not
periodic in k.
FENCES. Clauses (c)--(d) concern complete periods only. Beyond the
constant pointwise floor M_n(k)>=4, this claim gives no
conductor-growing lower bound for the minimum over an arbitrary
proper, in particular short, segment of k. Only a proper segment can
evade the full-period obstruction; whether any useful bound holds
there is outside the assertion. Nothing here proves or implies Collatz
divergence.
[map: none -- a finite statement about units modulo 3^n; the coset
object is identified, not asserted, by L548 and L557]

Rendering notes:

* The statement is a single `Prop` over `n : ℕ` with `2 ≤ n` for
  clauses (a)-(c) and (e); the claim's fence "n >= 2" is that guard.
  Clause (d) is the final conjunct: it states the negation of a
  conductor-growing floor and carries no `n` of its own.
* `rep q z` is `ZMod.val` of the unit `z`; for a unit modulo `q ≥ 2`
  this is the unique integer in `[1, q)` congruent to `z`.
* `U_n` is `(ZMod (3 ^ n))ˣ`; `2` and `8` are the units `u2 n`,
  `u8 n` (`ZMod.unitOfCoprime`), and `2^{-1} 8^{-k}` is
  `(u2 n)⁻¹ * (u8 n)⁻¹ ^ k` with an integer exponent `k : ℤ`, so
  negative exponents are inverses in the unit group, as in the card.
* `⟨8⟩` is `Subgroup.zpowers (u8 n)`, and "the cube subgroup" is the
  range of the cubing homomorphism `powMonoidHom 3` on `U_n`; "has
  order P_n" is `Nat.card` of the subgroup and "index 3" its
  `Subgroup.index`.
* "M_n(k) depends only on k modulo P_n" is rendered as
  `k ≡ k' [ZMOD P_n] → M n k = M n k'` for integer `k, k'`.
* Clause (b) states the image of `⟨8⟩` as the set of residues
  `rep % 9` over its elements (`= {1, 8}`), the image of the coset
  `2^{-1}⟨8⟩` likewise (`= {4, 5}`), and the equivalent statement
  `M n k % 9 = 4 ∨ M n k % 9 = 5` for every `k : ℤ`.
* Clause (c) is the full-period minimum as `IsLeast` of the set of
  values `M n k` over `k < P_n` at `4`, the iff over all integers
  `k ≡ -1 [ZMOD P_n]`, and the iff over `k < P_n` with minimizer
  `k = P_n - 1`.
* Clause (e) quantifies over `k < P_n`; `3^{-n}` modulo `2^e` is the
  inverse of the unit `u3 n e`, so `t n e = rep (2 ^ e) (-(u3 n e)⁻¹)`.
  The equality `2^e M_n(k) = 1 + 3^n t` is stated in ℕ; the quotient
  form `M_n(k) = (1 + 3^n t)/2^e` is its equivalent division form and
  is not restated.
* Clause (d) is `¬ ∃ b : ℕ → ℝ`, `b` tending to `atTop`, such that
  from some `N` on, every `n ≥ 2` and every `k < P_n` has
  `b n ≤ M n k`. The fences are prose scope statements and are not
  formalized.
-/
import Mathlib

namespace Collatz.L561

/-- `rep_q(z)`: the representative of the unit `z` modulo `q` in
`[1, q)`. -/
def rep (q : ℕ) (z : (ZMod q)ˣ) : ℕ := (z : ZMod q).val

/-- The unit `2` modulo `3^n`. -/
def u2 (n : ℕ) : (ZMod (3 ^ n))ˣ :=
  ZMod.unitOfCoprime 2 (Nat.Coprime.pow_right n (by norm_num))

/-- The unit `8` modulo `3^n`. -/
def u8 (n : ℕ) : (ZMod (3 ^ n))ˣ :=
  ZMod.unitOfCoprime 8 (Nat.Coprime.pow_right n (by norm_num))

/-- `M_n(k) = rep_{3^n}(2⁻¹ 8⁻ᵏ)`. -/
def M (n : ℕ) (k : ℤ) : ℕ := rep (3 ^ n) ((u2 n)⁻¹ * (u8 n)⁻¹ ^ k)

/-- `P_n = 2 * 3^(n-2)`. -/
def P (n : ℕ) : ℕ := 2 * 3 ^ (n - 2)

/-- The unit `3^n` modulo `2^e`. -/
def u3 (n e : ℕ) : (ZMod (2 ^ e))ˣ :=
  ZMod.unitOfCoprime (3 ^ n) (Nat.Coprime.pow n e (by norm_num))

/-- `t = rep_{2^e}(-3^{-n})`. -/
def t (n e : ℕ) : ℕ := rep (2 ^ e) (-(u3 n e)⁻¹)

/-- The full claim: clauses (a)-(c) and (e) for every `n ≥ 2`, and
clause (d), the absence of a conductor-growing full-period floor. -/
def statement : Prop :=
  (∀ n : ℕ, 2 ≤ n →
    -- (a) order and cube subgroup
    (orderOf (u8 n) = P n ∧
      (∀ k k' : ℤ, k ≡ k' [ZMOD (P n : ℤ)] → M n k = M n k') ∧
      Subgroup.zpowers (u8 n) = (powMonoidHom 3 : (ZMod (3 ^ n))ˣ →* (ZMod (3 ^ n))ˣ).range ∧
      Nat.card (Subgroup.zpowers (u8 n)) = P n ∧
      (Subgroup.zpowers (u8 n)).index = 3) ∧
    -- (b) mod-9 localization
    ({x : ℕ | ∃ w ∈ Subgroup.zpowers (u8 n), (w : ZMod (3 ^ n)).val % 9 = x} = {1, 8} ∧
      {x : ℕ | ∃ w ∈ Subgroup.zpowers (u8 n), rep (3 ^ n) ((u2 n)⁻¹ * w) % 9 = x} = {4, 5} ∧
      ∀ k : ℤ, M n k % 9 = 4 ∨ M n k % 9 = 5) ∧
    -- (c) full-period minimum
    (IsLeast {m : ℕ | ∃ k : ℕ, k < P n ∧ M n k = m} 4 ∧
      (∀ k : ℤ, M n k = 4 ↔ k ≡ -1 [ZMOD (P n : ℤ)]) ∧
      (∀ k : ℕ, k < P n → (M n k = 4 ↔ k = P n - 1))) ∧
    -- (e) exact dyadic-triadic duality
    (∀ k : ℕ, k < P n →
      0 < t n (3 * k + 1) ∧ t n (3 * k + 1) < 2 ^ (3 * k + 1) ∧
        2 ^ (3 * k + 1) * M n k = 1 + 3 ^ n * t n (3 * k + 1))) ∧
  -- (d) no conductor-growing floor on full periods
  ¬ ∃ b : ℕ → ℝ, Filter.Tendsto b Filter.atTop Filter.atTop ∧
    ∃ N : ℕ, ∀ n : ℕ, N ≤ n → 2 ≤ n → ∀ k : ℕ, k < P n → b n ≤ (M n k : ℝ)

end Collatz.L561
