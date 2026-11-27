/-
Collatz/SpinePotential/L10866_ExactInheritedImageTransfer/Statement.lean
-- the statement of claim L10866 (exact inherited-image transfer: the
two-lift parity-image recurrence).

Wiki claim: wiki/theory/spine_potential/L10866_exact_inherited_image_transfer.
Statement field: For the positive shortcut map extended to nonnegative
integers and integers H,o>=0, let
f_(H,o)(b) count a in [0,2^H) with o odd inputs in its first H steps
and T^H(a)=b, with value zero when this set is empty.
Then b ranges over 0<=b<3^o, the mass at o is
binom(H,o), and the corresponding source z=2^H+a has T^H(z)=3^o+b.
Starting with f_(0,0)(0)=1, each state (o,b) has exactly the two
source-bit extensions (o+epsilon,T(b+t3^o)), t=0,1,
epsilon=(b+t3^o) mod 2. Equivalently, for o>=1,
f_(H+1,o)(b)=f_(H,o)(2b mod 3^o)
+1_(b=2 mod 3)f_(H,o-1)(((2b-1)/3) mod 3^(o-1)).
The o=0 boundary is given by the two-lift recurrence.

Rendering notes:

* The shortcut map is `collatzT` (`T(n) = n/2` or `(3n+1)/2`), total
  on ℕ, so "extended to nonnegative integers" is the type ℕ (with
  `T(0) = 0`). `T^H` is `collatzT^[H]`.
* "`o` odd inputs in its first `H` steps" is `oddInputs a H`, the
  number of `i < H` with `T^i(a)` odd. `f H o b` is the cardinality of
  the filtered `Finset.range (2 ^ H)`, which is zero when the set is
  empty.
* "`b` ranges over `0 <= b < 3^o`" is the support clause: `f H o b > 0`
  forces `b < 3 ^ o`. The mass clause sums `f H o b` over
  `b < 3 ^ o` and equals `Nat.choose H o` (zero for `o > H`).
* "the corresponding source `z = 2^H + a`" is stated for every
  `a < 2 ^ H` with `o` odd inputs in `H` steps and `b = T^H(a)`:
  `T^H(2^H + a) = 3^o + T^H(a)`.
* "each state `(o,b)` has exactly the two source-bit extensions" is
  read for every source `a < 2 ^ H` with state
  `(o, b) = (oddInputs a H, T^H a)`: its two lifts `a + t * 2^H`
  (`t = 0, 1`) have, after `H+1` steps, `oddInputs = o + eps` and
  `T^(H+1) = T(b + t * 3^o)` with `eps = (b + t * 3^o) % 2`, and
  `(a, t) -> a + t * 2^H` is a bijection from
  `[0, 2^H) x {0, 1}` onto `[0, 2^(H+1))`.
* The recurrence for `o >= 1` is stated for `0 <= b < 3^o` (outside
  that range the left side is zero and the right side is not
  meant). `(2b-1)/3` is natural division, used only when `b % 3 = 2`;
  `1_(b = 2 mod 3)` is an `if`.
* "The `o = 0` boundary is given by the two-lift recurrence" is the
  pushforward identity of the two lifts, for all `o'` including `0`:
  `f (H+1) o' b'` is the sum of `f H o b` over the states `(o, b)`
  (`o <= H`, `b < 3^o`) and `t < 2` whose extension
  `(o + eps, T(b + t * 3^o))` is `(o', b')`. Together with
  `f 0 0 0 = 1` it determines every `f`, in particular `o' = 0`.
-/
import Collatz.Core
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Nat.Choose.Basic

namespace Collatz.L10866

open Finset

/-- The number of odd inputs among the first `H` steps of the shortcut
map from `a`: the number of `i < H` with `T^i(a)` odd. -/
def oddInputs (a H : ℕ) : ℕ :=
  ∑ i ∈ range H, (collatzT^[i] a) % 2

/-- `f_(H,o)(b)`: the number of `a` in `[0, 2^H)` with `o` odd inputs in
its first `H` steps and `T^H(a) = b`. -/
def f (H o b : ℕ) : ℕ :=
  ((range (2 ^ H)).filter fun a => oddInputs a H = o ∧ collatzT^[H] a = b).card

/-- Exact inherited-image transfer. -/
def statement : Prop :=
  -- support: `b` ranges over `0 <= b < 3^o`
  (∀ H o b : ℕ, 0 < f H o b → b < 3 ^ o) ∧
  -- mass at `o` is `binom(H, o)`
  (∀ H o : ℕ, ∑ b ∈ range (3 ^ o), f H o b = Nat.choose H o) ∧
  -- the source `z = 2^H + a` has `T^H(z) = 3^o + b`
  (∀ H o a : ℕ, a < 2 ^ H → oddInputs a H = o →
    collatzT^[H] (2 ^ H + a) = 3 ^ o + collatzT^[H] a) ∧
  -- the starting value
  f 0 0 0 = 1 ∧
  -- the two source-bit extensions of a state `(o, b)`
  (∀ H a : ℕ, a < 2 ^ H → ∀ t : ℕ, t < 2 →
    oddInputs (a + t * 2 ^ H) (H + 1) =
      oddInputs a H + (collatzT^[H] a + t * 3 ^ oddInputs a H) % 2 ∧
    collatzT^[H + 1] (a + t * 2 ^ H) =
      collatzT (collatzT^[H] a + t * 3 ^ oddInputs a H)) ∧
  (∀ H a' : ℕ, a' < 2 ^ (H + 1) →
    ∃! p : ℕ × ℕ, p.1 < 2 ^ H ∧ p.2 < 2 ∧ a' = p.1 + p.2 * 2 ^ H) ∧
  -- the recurrence for `o >= 1`
  (∀ H o b : ℕ, 1 ≤ o → b < 3 ^ o →
    f (H + 1) o b = f H o (2 * b % 3 ^ o) +
      (if b % 3 = 2 then f H (o - 1) (((2 * b - 1) / 3) % 3 ^ (o - 1)) else 0)) ∧
  -- the two-lift recurrence, including the `o = 0` boundary
  (∀ H o' b' : ℕ, f (H + 1) o' b' =
    ∑ o ∈ range (H + 1), ∑ b ∈ range (3 ^ o), ∑ t ∈ range 2,
      if o + (b + t * 3 ^ o) % 2 = o' ∧ collatzT (b + t * 3 ^ o) = b'
      then f H o b else 0)

end Collatz.L10866
