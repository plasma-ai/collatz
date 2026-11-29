/-
Collatz/G0Cycles/L865_ExactRepeatedWordExits/Statement.lean -- the
statement of claim L865 (exact repeated word exits).

Wiki claim: wiki/theory/g0_cycles/L865_exact_repeated_word_exits.
Statement field: For the shortcut map T, let w be a binary word beginning with 1 and
ending with 0, of length a and with k ones. Write its formal affine map
as F_w(x)=(p*x+c)/q, where p=3^k, q=2^a, and put d=p-q and
N_w(x)=d*x+c. For every odd integer x with N_w(x) nonzero, the first
ar actual parities are w repeated r times and T^(ar)(x) is odd if and
only if v_2(N_w(x)) >= ar+1. Thus the maximal number of complete copies
with an odd endpoint is floor((v_2(N_w(x))-1)/a). At its exit y the
residual valuation v_2(N_w(y)) lies in {1,...,a}, and
N_w(y)=p^r*N_w(x)/q^r. If N_w(x)=0, x is an actual periodic point
following w indefinitely. This exception is impossible when x>0 and
p>q. If x>0, N_w(x) is nonzero and r complete copies with an odd
endpoint are actual, then 2^(ar+1)<3^a*(x+1). In particular, two
copies with 2^(2a+1)>=3^a*(x+1) force N_w(x)=0.
For a maximal run type sigma=(k,e), set
d_sigma=3^k-2^(k+e), c_sigma=3^k-2^k and
N_sigma(x)=d_sigma*x+c_sigma. At a switch to a distinct type
tau=(l,f), let D=d_sigma*c_tau-d_tau*c_sigma. Then
d_sigma*N_tau(y)=d_tau*N_sigma(y)+D, and
v_2(N_sigma(y))=v_2(D), where v_2(D)=min(k,l) if k differs
from l, and v_2(D)=k+min(e,f) otherwise. The switch statement
assumes finite exact runs and a finite maximal repetition of sigma.

Rendering notes:

* T is `shortcut` on ℤ (either sign), by `%`/`/` on ℤ; the division is
  exact on odd inputs. A word is a `List Bool` (`true` is the letter
  1, an odd step); "beginning with 1 and ending with 0" is
  `IsShapedWord`. `parityWord x n` is the list of the actual parities
  of `x, T x, …, T^(n-1) x`; "the first `ar` actual parities are `w`
  repeated `r` times" is `parityWord x (a*r) = copies w r`.
* The formal affine map `F_w` is `formalMap w` on ℚ, the composition of
  `t ↦ t/2` and `t ↦ (3t+1)/2` along `w` (first letter applied first).
  "Write it as `F_w(x) = (p*x+c)/q`" is stated as the existence of an
  integer `c` with `IsWordConst w c` (`c` is then unique), and every
  later clause quantifies over each such `c`; `p = 3^k`, `q = 2^a`,
  `k = w.count true`, `a = w.length`, `d = p - q`, `N_w` is `wordN`.
* "T^(ar)(x) is odd" is `shortcut^[a*r] x % 2 = 1`. `actualCopies w x r`
  is the conjunction "the first `ar` actual parities are `w^r` and
  `T^(ar)(x)` is odd" (its content for `r = 0` is that `x` is odd). The
  "if and only if" is read as `actualCopies w x r ↔ a*r+1 ≤ v_2(N_w(x))`
  for every `r`, as the proof (its display (2)) supports.
* The maximal number of copies is `IsGreatest` of the set of `r` with
  `actualCopies w x r` at `(v_2(N_w(x)) - 1)/a` (ℕ division is the
  floor). The exit `y` is `T^(a*r)(x)` at that `r`; `v_2` is
  `padicValInt 2`, so `1 ≤ v_2(N_w(y))` also says `N_w(y) ≠ 0`.
  `N_w(y) = p^r*N_w(x)/q^r` is stated cleared of the division,
  `N_w(y)*q^r = p^r*N_w(x)`.
* "x is an actual periodic point following w indefinitely" is
  `actualCopies w x r` for every `r` together with `T^(a*r)(x) = x`.
  Every clause about `x` for the fixed word is for odd integers `x`;
  the positivity clauses add `0 < x`.
* "`p>q`" is `2^a < 3^k`. "two copies" is `actualCopies w x 2`.
* A run type is a pair of positive naturals `(k, e)`; `runWord k e` is
  `1^k 0^e`. `IsRunType x k e` is "`x` begins an exact run of type
  `(k, e)` with an odd endpoint": its first `k+e` actual parities are
  `runWord k e` and `T^(k+e)(x)` is odd. `runD`, `runC`, `runN` are
  `d_sigma`, `c_sigma`, `N_sigma`, and `switchD` is `D`.
* The switch clause quantifies over odd `x`, a type `sigma` with a
  maximal repetition count `r` (`actualCopies (runWord k e) x r`, and
  every `r'` with that property is at most `r`), and a distinct
  type `tau` that the exit `y = T^((k+e)*r)(x)` begins as an exact
  run (`IsRunType y l f`): the "finite exact runs and a finite maximal
  repetition". "`tau` distinct" is `k ≠ l ∨ e ≠ f`. Besides the
  identity and the valuation formula it states `D ≠ 0` and
  `N_sigma(y) ≠ 0`, so that the valuations are of nonzero integers.
-/
import Mathlib

namespace Collatz.L865

/-- The shortcut map `T` on ℤ: `x/2` for even `x`, `(3x+1)/2` for odd `x`. -/
def shortcut (x : ℤ) : ℤ :=
  if x % 2 = 0 then x / 2 else (3 * x + 1) / 2

/-- The actual parities (`true` = odd) of `x, T x, …, T^(n-1) x`. -/
def parityWord (x : ℤ) (n : ℕ) : List Bool :=
  (List.range n).map fun i => decide (shortcut^[i] x % 2 = 1)

/-- The formal branch `f_1(t) = (3t+1)/2` (`true`) or `f_0(t) = t/2`
(`false`) on ℚ. -/
def stepMap (b : Bool) (t : ℚ) : ℚ :=
  if b then (3 * t + 1) / 2 else t / 2

/-- The formal map `F_w` of a word: the branches composed along `w`,
first letter first. -/
def formalMap : List Bool → ℚ → ℚ
  | [], t => t
  | b :: w, t => formalMap w (stepMap b t)

/-- `c` is the constant of the formal map `F_w(t) = (3^k t + c)/2^a`,
`k` the number of ones and `a` the length of `w`. -/
def IsWordConst (w : List Bool) (c : ℤ) : Prop :=
  ∀ t : ℚ, formalMap w t = (3 ^ w.count true * t + c) / 2 ^ w.length

/-- A word beginning with 1 and ending with 0. -/
def IsShapedWord (w : List Bool) : Prop :=
  w.head? = some true ∧ w.getLast? = some false

/-- The affine coordinate `N_w(x) = d x + c` with `d = 3^k - 2^a`. -/
def wordN (w : List Bool) (c : ℤ) (x : ℤ) : ℤ :=
  (3 ^ w.count true - 2 ^ w.length) * x + c

/-- The word `w` repeated `r` times. -/
def copies (w : List Bool) (r : ℕ) : List Bool :=
  (List.replicate r w).flatten

/-- The first `a r` actual parities of `x` are `w` repeated `r` times and
`T^(a r)(x)` is odd. -/
def actualCopies (w : List Bool) (x : ℤ) (r : ℕ) : Prop :=
  parityWord x (w.length * r) = copies w r ∧ shortcut^[w.length * r] x % 2 = 1

/-- The run word `1^k 0^e` of the type `(k, e)`. -/
def runWord (k e : ℕ) : List Bool :=
  List.replicate k true ++ List.replicate e false

/-- `x` begins an exact run of type `(k, e)` with an odd endpoint. -/
def IsRunType (x : ℤ) (k e : ℕ) : Prop :=
  parityWord x (k + e) = runWord k e ∧ shortcut^[k + e] x % 2 = 1

/-- `d_sigma = 3^k - 2^(k+e)`. -/
def runD (k e : ℕ) : ℤ :=
  3 ^ k - 2 ^ (k + e)

/-- `c_sigma = 3^k - 2^k`. -/
def runC (k _e : ℕ) : ℤ :=
  3 ^ k - 2 ^ k

/-- `N_sigma(x) = d_sigma x + c_sigma`. -/
def runN (k e : ℕ) (x : ℤ) : ℤ :=
  runD k e * x + runC k e

/-- `D = d_sigma c_tau - d_tau c_sigma` for `sigma = (k, e)`,
`tau = (l, f)`. -/
def switchD (k e l f : ℕ) : ℤ :=
  runD k e * runC l f - runD l f * runC k e

/-- Part one: the exact repetition counts, the exit valuation and the
zero-coordinate and size clauses, for every word beginning with 1 and
ending with 0. -/
def wordExits : Prop :=
  ∀ w : List Bool, IsShapedWord w →
    (∃ c : ℤ, IsWordConst w c) ∧
    ∀ c : ℤ, IsWordConst w c → ∀ x : ℤ, x % 2 = 1 →
      (wordN w c x ≠ 0 →
        (∀ r : ℕ, actualCopies w x r ↔
          w.length * r + 1 ≤ padicValInt 2 (wordN w c x)) ∧
        IsGreatest {r : ℕ | actualCopies w x r}
          ((padicValInt 2 (wordN w c x) - 1) / w.length) ∧
        (1 ≤ padicValInt 2
            (wordN w c
              (shortcut^[w.length * ((padicValInt 2 (wordN w c x) - 1) / w.length)] x)) ∧
          padicValInt 2
            (wordN w c
              (shortcut^[w.length * ((padicValInt 2 (wordN w c x) - 1) / w.length)] x)) ≤
            w.length ∧
          wordN w c
              (shortcut^[w.length * ((padicValInt 2 (wordN w c x) - 1) / w.length)] x) *
            (2 ^ w.length) ^ ((padicValInt 2 (wordN w c x) - 1) / w.length) =
            (3 ^ w.count true) ^ ((padicValInt 2 (wordN w c x) - 1) / w.length) *
              wordN w c x)) ∧
      (wordN w c x = 0 →
        ∀ r : ℕ, actualCopies w x r ∧ shortcut^[w.length * r] x = x) ∧
      (0 < x → 2 ^ w.length < 3 ^ w.count true → wordN w c x ≠ 0) ∧
      (0 < x → wordN w c x ≠ 0 → ∀ r : ℕ, actualCopies w x r →
        2 ^ (w.length * r + 1) < 3 ^ w.length * (x + 1)) ∧
      (0 < x → actualCopies w x 2 → 3 ^ w.length * (x + 1) ≤ 2 ^ (2 * w.length + 1) →
        wordN w c x = 0)

/-- Part two: the determinant identity and the exact binary depth at a
switch between distinct maximal run types. -/
def runSwitch : Prop :=
  ∀ k e l f : ℕ, 0 < k → 0 < e → 0 < l → 0 < f → (k ≠ l ∨ e ≠ f) →
    ∀ x : ℤ, x % 2 = 1 → ∀ r : ℕ,
      actualCopies (runWord k e) x r →
      (∀ r' : ℕ, actualCopies (runWord k e) x r' → r' ≤ r) →
      IsRunType (shortcut^[(k + e) * r] x) l f →
        runD k e * runN l f (shortcut^[(k + e) * r] x) =
            runD l f * runN k e (shortcut^[(k + e) * r] x) + switchD k e l f ∧
          switchD k e l f ≠ 0 ∧
          runN k e (shortcut^[(k + e) * r] x) ≠ 0 ∧
          padicValInt 2 (runN k e (shortcut^[(k + e) * r] x)) =
            padicValInt 2 (switchD k e l f) ∧
          padicValInt 2 (switchD k e l f) =
            (if k ≠ l then min k l else k + min e f)

/-- The full claim. -/
def statement : Prop :=
  wordExits ∧ runSwitch

end Collatz.L865
