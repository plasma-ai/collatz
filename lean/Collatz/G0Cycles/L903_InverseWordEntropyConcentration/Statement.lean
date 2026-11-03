/-
Collatz/G0Cycles/L903_InverseWordEntropyConcentration/Statement.lean -- the
statement of claim L903 (inverse-word entropy concentration).

Wiki claim: wiki/theory/g0_cycles/L903_inverse_word_entropy_concentration.
Statement field: Let 0<b<1/2, p=1-b, sigma=-log_2(b), rho=(3/4)^sigma,
and B(b)=1+rho/(2(sigma-1)(1-rho)). For an integer m>=0 and
a positive odd integer n congruent to -1 modulo 3^m, let
Pi_(m,n,b) be the probability
law on all length-m exponent words a_i>=1 for which successive
R_a(x)=(2^a x-1)/3 are integers, assigning each word probability
proportional to b^(a_1+...+a_m-m). All its intermediate values
are positive odd integers. For every integer 0<=t<=m, the probability that
a_1=...=a_(m-t)=1 is at least
1-rho^(t+1)/(2(sigma-1)(1-rho)). For b<b'<1/2 and
D=a_1+...+a_m-m, its exponential moment satisfies
E[(b'/b)^D]<=B(b'). Its Shannon entropy, using natural logarithms,
is at most log B(b)+log(1/b) log B(b')/log(b'/b), independently
of m and n in the specified class. In particular n_m=2*3^m-1
is an actual positive family with bounded total word entropy;
for every fixed k the probability of a_1=...=a_k=1 tends to one.

Rendering notes:

* `sigma b = -Real.logb 2 b`, `rho b = (3/4) ^ sigma b` (real power) and
  `bigB b` is `B(b)`. The parameter `p = 1 - b` names no quantity any
  clause uses (it is the proof's cancelled factor `(3p)^m`), so it is not
  rendered.
* A length-`m` exponent word is `a : Fin m → ℕ`, with `a_(i+1) = a i`;
  `List.ofFn a` lists it in order. `invStep a x = (2^a x - 1) / 3` is
  `R_a(x)` in ℤ, and `Admissible w x` demands, letter by letter from the
  front, `a ≥ 1` and that `2^a x - 1` be divisible by 3 (so each `R_a` is
  an integer and the ℤ division is exact). `walk w x` is the value after
  the word; the intermediate values are `walk ((List.ofFn a).take j) n`
  for `j ≤ m` (`j = 0` is `n` itself).
* `deficit a = ∑ i, a i - m` is `D = a_1+...+a_m-m` (exact, since the
  support has every `a_i ≥ 1`). The law is `wordLaw`: an admissible word
  has weight `b ^ deficit a`, every other word weight `0`, normalized by
  the complete mass `mass m n b = ∑' a, weight m n b a`. That this is a
  probability law is part of `rootClaims`: the weight is summable with
  positive mass.
* "The probability that a_1=...=a_k=1" is `prefixProb m n b k`, the law's
  mass on `allOnePrefix k` (every letter of index `< k` equals 1); the
  bound is stated for `k = m - t`, `t ≤ m`.
* `E[(b'/b)^D]` is `tiltedMoment`, and the Shannon entropy is
  `entropy m n b = ∑' a, -(π a * log π a)` (natural logarithm; off the
  support `π a = 0` contributes 0). Both are infinite sums over all
  words, so their summability is stated with the bounds; the entropy
  bound holds for every `b'` with `b < b' < 1/2`, the `b'` of the moment
  clause. "Independently of m and n" is the quantifier order: the bound
  names only `b` and `b'`.
* The class of roots is `InClass m n`: `0 < n`, `n` odd and
  `n ≡ -1 [ZMOD 3^m]`. The family is `familyRoot m = 2 * 3^m - 1`;
  "an actual positive family" is `InClass m (familyRoot m)` for every `m`,
  "bounded total word entropy" is one constant bounding every
  `entropy m (familyRoot m) b`, and "tends to one" is
  `Filter.Tendsto` to `1` in `m` of `prefixProb m (familyRoot m) b k` for
  each fixed `k`. Every clause is stated for each `b` with `0 < b < 1/2`.
-/
import Mathlib

namespace Collatz.L903

/-- `sigma = -log_2(b)`. -/
noncomputable def sigma (b : ℝ) : ℝ :=
  -Real.logb 2 b

/-- `rho = (3/4)^sigma`. -/
noncomputable def rho (b : ℝ) : ℝ :=
  (3 / 4 : ℝ) ^ sigma b

/-- `B(b) = 1 + rho/(2(sigma-1)(1-rho))`. -/
noncomputable def bigB (b : ℝ) : ℝ :=
  1 + rho b / (2 * (sigma b - 1) * (1 - rho b))

/-- The inverse branch `R_a(x) = (2^a x - 1)/3` in ℤ (exact on admissible
inputs). -/
def invStep (a : ℕ) (x : ℤ) : ℤ :=
  (2 ^ a * x - 1) / 3

/-- `Admissible w x`: every exponent of `w` is at least 1 and the
successive values `R_a(x)` along `w`, from the front, are integers. -/
def Admissible : List ℕ → ℤ → Prop
  | [], _ => True
  | a :: w, x => 1 ≤ a ∧ (3 : ℤ) ∣ 2 ^ a * x - 1 ∧ Admissible w (invStep a x)

/-- The value reached from `x` after the inverse branches of `w`. -/
def walk : List ℕ → ℤ → ℤ
  | [], x => x
  | a :: w, x => walk w (invStep a x)

/-- `D = a_1 + ... + a_m - m`. -/
def deficit {m : ℕ} (a : Fin m → ℕ) : ℕ :=
  ∑ i, a i - m

open Classical in
/-- The unnormalized weight of a length-`m` word at the root `n`:
`b^D` on admissible words, `0` elsewhere. -/
noncomputable def weight (m : ℕ) (n : ℤ) (b : ℝ) (a : Fin m → ℕ) : ℝ :=
  if Admissible (List.ofFn a) n then b ^ deficit a else 0

/-- The complete mass of the weights over all length-`m` words. -/
noncomputable def mass (m : ℕ) (n : ℤ) (b : ℝ) : ℝ :=
  ∑' a : Fin m → ℕ, weight m n b a

/-- `Pi_(m,n,b)`: the probability of a word. -/
noncomputable def wordLaw (m : ℕ) (n : ℤ) (b : ℝ) (a : Fin m → ℕ) : ℝ :=
  weight m n b a / mass m n b

/-- The event `a_1 = ... = a_k = 1`. -/
def allOnePrefix {m : ℕ} (k : ℕ) (a : Fin m → ℕ) : Prop :=
  ∀ i : Fin m, (i : ℕ) < k → a i = 1

open Classical in
/-- The probability of `a_1 = ... = a_k = 1` under `Pi_(m,n,b)`. -/
noncomputable def prefixProb (m : ℕ) (n : ℤ) (b : ℝ) (k : ℕ) : ℝ :=
  ∑' a : Fin m → ℕ, if allOnePrefix k a then wordLaw m n b a else 0

/-- `E[(b'/b)^D]` under `Pi_(m,n,b)`. -/
noncomputable def tiltedMoment (m : ℕ) (n : ℤ) (b b' : ℝ) : ℝ :=
  ∑' a : Fin m → ℕ, wordLaw m n b a * (b' / b) ^ deficit a

/-- The Shannon entropy of `Pi_(m,n,b)`, in natural logarithms. -/
noncomputable def entropy (m : ℕ) (n : ℤ) (b : ℝ) : ℝ :=
  ∑' a : Fin m → ℕ, -(wordLaw m n b a * Real.log (wordLaw m n b a))

/-- "a positive odd integer n congruent to -1 modulo 3^m". -/
def InClass (m : ℕ) (n : ℤ) : Prop :=
  0 < n ∧ Odd n ∧ n ≡ -1 [ZMOD 3 ^ m]

/-- The family `n_m = 2*3^m - 1`. -/
def familyRoot (m : ℕ) : ℤ :=
  2 * 3 ^ m - 1

/-- The claims at one root `n` of the class: the law is a probability law,
its intermediate values are positive odd integers, the all-one prefix
bound for every `0 ≤ t ≤ m`, the exponential moment bound and the entropy
bound for every `b < b' < 1/2`. -/
def rootClaims (b : ℝ) (m : ℕ) (n : ℤ) : Prop :=
  (Summable (weight m n b) ∧ 0 < mass m n b) ∧
  (∀ a : Fin m → ℕ, Admissible (List.ofFn a) n → ∀ j : ℕ, j ≤ m →
    0 < walk ((List.ofFn a).take j) n ∧ Odd (walk ((List.ofFn a).take j) n)) ∧
  (∀ t : ℕ, t ≤ m →
    1 - rho b ^ (t + 1) / (2 * (sigma b - 1) * (1 - rho b)) ≤ prefixProb m n b (m - t)) ∧
  (∀ b' : ℝ, b < b' → b' < 1 / 2 →
    Summable (fun a : Fin m → ℕ => wordLaw m n b a * (b' / b) ^ deficit a) ∧
    tiltedMoment m n b b' ≤ bigB b') ∧
  Summable (fun a : Fin m → ℕ => -(wordLaw m n b a * Real.log (wordLaw m n b a))) ∧
  (∀ b' : ℝ, b < b' → b' < 1 / 2 →
    entropy m n b ≤
      Real.log (bigB b) + Real.log (1 / b) * Real.log (bigB b') / Real.log (b' / b))

/-- "In particular": the roots `n_m = 2*3^m - 1` lie in the class, their
word entropies are bounded uniformly in `m`, and for every fixed `k` the
all-one prefix probability tends to one. -/
def familyClaims (b : ℝ) : Prop :=
  (∀ m : ℕ, InClass m (familyRoot m)) ∧
  (∃ C : ℝ, ∀ m : ℕ, entropy m (familyRoot m) b ≤ C) ∧
  (∀ k : ℕ, Filter.Tendsto (fun m : ℕ => prefixProb m (familyRoot m) b k)
    Filter.atTop (nhds 1))

/-- The full claim, for every `0 < b < 1/2`. -/
def statement : Prop :=
  ∀ b : ℝ, 0 < b → b < 1 / 2 →
    (∀ m : ℕ, ∀ n : ℤ, InClass m n → rootClaims b m n) ∧ familyClaims b

end Collatz.L903
