/-
Collatz/G2Divergence/L4315_CofinalGenuinePdForks/Statement.lean -- the
statement of claim L4315 (cofinal genuine balanced forks on a divergent
H2 history).

Wiki claim: wiki/theory/g2_divergence/L4315_cofinal_genuine_pd_forks.
Statement field: Let z_0>=2 be one ordinary integer whose shifted shortcut orbit
z_(t+1)=3z_t/2 for even z_t, (z_t+1)/2 for odd z_t diverges.
Write d_t=v2(z_t); t is pd if 3d_(t+h)-2h<=3d_t for every h>=0.
Suppose infinitely many pd times have d_t<=V. Then some fixed
d<=V has cofinally many adjacent pd pairs (a,a+1) of depths (d+1,d).
Beyond any cutoff, and for every K, three such starts a<b<c can
be selected so that e_i=z_(i+d) have contacts
r=v2(e_a-e_b)=v2(e_a-e_c)>=max(K,2) and s=v2(e_b-e_c)>=r+2.
Put tau=(a,b,b+1,c+1), N=c+1, M=N+d,
delta_E=e_a-e_b, delta_O=3(e_b-e_c)/2, g=gcd(delta_E,delta_O),
alpha=delta_O/g, beta=delta_E/g and kappa=(alpha,-alpha,-beta,beta).
This is a primitive balanced integer relation on the actual pd bank.
For H_t=(P_t,R_t), z_t=P_t z_0+R_t, its original initial form
2^N sum kappa_i H_(tau_i)=lambda(1,-z_0) has odd nonzero lambda.
Every full shifted pair F_j=2^(N+d+j) sum kappa_i H_(tau_i+d+j),
j>=0, has odd leading coefficient and odd complete content.
The first failure satisfies F_1(z_0)=2^(M+1)delta_E delta_O/g!=0
and has exact primitive precision M+s. Also
||kappa||_1>=2^(s-r)+2. There is no primitive-height conclusion.

Rendering notes:

* The orbit, the prefix forms `H_t = (P_t, R_t)` (`prefixForm`, with
  `z_t = P_t z_0 + R_t`) and the shortcut are those of claim L4314
  (`Collatz.L4314.orbit`, `prefixForm`, `shortcut`); `z_0 : ℤ`.
* "Diverges" is read as `Diverges z₀`: the orbit is unbounded above
  (`∀ B, ∃ t, B < z_t`). This is implied by `z_t → ∞`, so the
  statement covers both readings.
* `d_t = v2(z_t)` is `depth z₀ t = padicValInt 2 (z_t)` (a natural
  number; `z_t ≥ 1` along the orbit of `z_0 ≥ 2`). `t` is pd is
  `IsPd z₀ t`: `3 d_(t+h) - 2h ≤ 3 d_t` in ℤ for every `h : ℕ`.
* `V : ℕ`; "infinitely many pd times have `d_t ≤ V`" is
  `{t | IsPd z₀ t ∧ depth z₀ t ≤ V}.Infinite`.
* "Adjacent pd pair `(a, a+1)` of depths `(d+1, d)`" is `IsStart z₀ d a`;
  "cofinally many" is `∀ T, ∃ a, T ≤ a ∧ IsStart z₀ d a`.
* "Beyond any cutoff, and for every `K`" is `∀ T K`, with `a ≥ T`,
  `K : ℕ`. The selected starts satisfy `a < b < c`, `IsStart` each;
  `e_i = z_(i+d)` is `e z₀ d i`. `r, s : ℕ` are the stated valuations
  (they are the `padicValInt 2` of nonzero differences, nonzeroness
  being forced by `r ≥ 2`, `s ≥ r + 2`).
* `tau = (a, b, b+1, c+1)` is `tau a b c`, `N = c + 1`, `M = N + d`.
  `delta_O = 3 (e_b - e_c) / 2` is integer division (exact: both `e`
  are even); `g` is `Int.gcd` cast to ℤ (nonzero since `delta_E ≠ 0`);
  `alpha`, `beta` are exact quotients; `kappa = kappa ...`.
* "A primitive balanced integer relation on the actual pd bank" is
  stated as: every cut `tau_i` is pd, with depths `(d+1, d+1, d, d)`;
  `gcd kappa_i = 1`; zero mass on each branch (the two even entries
  `kappa_0 + kappa_1 = 0`, the two odd entries `kappa_2 + kappa_3 = 0`);
  and zero total value `sum kappa_i w_i = 0` on the bank values
  `w = (e_a, e_b, 3 e_b / 2, 3 e_c / 2)` (`bankValue`).
* "Its original initial form `2^N sum kappa_i H_(tau_i)`" is
  `initialForm`; it equals `(lambda, -lambda z_0)` for an integer
  `lambda` that is odd and nonzero (`lambda (1, -z_0)`).
* `F_j` is `shiftedForm ... j` (a pair in ℚ × ℚ); "odd leading
  coefficient and odd complete content" is that it equals an integer
  pair `(p, q)` with `p` odd and `Int.gcd p q` odd (the content of
  `p Z + q`).
* "The first failure" is `F_1` (`j = 1`); `F_1(z_0) = p z_0 + q` equals
  `2^(M+1) delta_E delta_O / g` (integer division, exact), is nonzero,
  and "exact primitive precision `M + s`" is that
  `v2(F_1(z_0) / content) = M + s`, content `= Int.gcd p q`.
* `||kappa||_1 = ∑ |kappa_i|`; the bound is in ℤ.
* The closing sentence "There is no primitive-height conclusion" is a
  non-assertion and has no clause.
-/
import Collatz.G2Divergence.L4314_BalancedSplitImage.Statement

namespace Collatz.L4315

open Collatz.L4314

/-- `d_t = v2(z_t)`. -/
def depth (z₀ : ℤ) (t : ℕ) : ℕ :=
  padicValInt 2 (orbit z₀ t)

/-- The orbit of `z₀` is unbounded above. -/
def Diverges (z₀ : ℤ) : Prop :=
  ∀ B : ℤ, ∃ t, B < orbit z₀ t

/-- `t` is pd: `3 d_(t+h) - 2h ≤ 3 d_t` for every `h ≥ 0`. -/
def IsPd (z₀ : ℤ) (t : ℕ) : Prop :=
  ∀ h : ℕ, 3 * (depth z₀ (t + h) : ℤ) - 2 * h ≤ 3 * (depth z₀ t : ℤ)

/-- `a` is the start of an adjacent pd pair of depths `(d+1, d)`. -/
def IsStart (z₀ : ℤ) (d a : ℕ) : Prop :=
  IsPd z₀ a ∧ IsPd z₀ (a + 1) ∧ depth z₀ a = d + 1 ∧ depth z₀ (a + 1) = d

/-- `e_i = z_(i+d)`. -/
def e (z₀ : ℤ) (d i : ℕ) : ℤ :=
  orbit z₀ (i + d)

/-- `delta_E = e_a - e_b`. -/
def deltaE (z₀ : ℤ) (d a b : ℕ) : ℤ :=
  e z₀ d a - e z₀ d b

/-- `delta_O = 3 (e_b - e_c) / 2`. -/
def deltaO (z₀ : ℤ) (d b c : ℕ) : ℤ :=
  3 * (e z₀ d b - e z₀ d c) / 2

/-- `g = gcd(delta_E, delta_O)`. -/
def gStar (z₀ : ℤ) (d a b c : ℕ) : ℤ :=
  Int.gcd (deltaE z₀ d a b) (deltaO z₀ d b c)

/-- `kappa = (alpha, -alpha, -beta, beta)` with `alpha = delta_O / g`,
`beta = delta_E / g`. -/
def kappa (z₀ : ℤ) (d a b c : ℕ) : Fin 4 → ℤ :=
  ![deltaO z₀ d b c / gStar z₀ d a b c, -(deltaO z₀ d b c / gStar z₀ d a b c),
    -(deltaE z₀ d a b / gStar z₀ d a b c), deltaE z₀ d a b / gStar z₀ d a b c]

/-- `tau = (a, b, b+1, c+1)`. -/
def tau (a b c : ℕ) : Fin 4 → ℕ :=
  ![a, b, b + 1, c + 1]

/-- The bank values `(e_a, e_b, 3 e_b / 2, 3 e_c / 2)` at the split. -/
def bankValue (z₀ : ℤ) (d a b c : ℕ) : Fin 4 → ℤ :=
  ![e z₀ d a, e z₀ d b, 3 * e z₀ d b / 2, 3 * e z₀ d c / 2]

/-- The original initial form `2^N sum kappa_i H_(tau_i)`, `N = c + 1`. -/
def initialForm (z₀ : ℤ) (d a b c : ℕ) : ℚ × ℚ :=
  ∑ i, ((2 : ℚ) ^ (c + 1) * kappa z₀ d a b c i) • prefixForm z₀ (tau a b c i)

/-- The full shifted pair `F_j = 2^(N+d+j) sum kappa_i H_(tau_i+d+j)`. -/
def shiftedForm (z₀ : ℤ) (d a b c j : ℕ) : ℚ × ℚ :=
  ∑ i, ((2 : ℚ) ^ (c + 1 + d + j) * kappa z₀ d a b c i) •
    prefixForm z₀ (tau a b c i + d + j)

/-- The conclusions about the selected starts `a < b < c` of contacts
`r` and `s`. -/
def ForkProperties (z₀ : ℤ) (d a b c r s : ℕ) : Prop :=
  ((∀ i, IsPd z₀ (tau a b c i)) ∧
      (∀ i, depth z₀ (tau a b c i) = ![d + 1, d + 1, d, d] i) ∧
      Finset.univ.gcd (kappa z₀ d a b c) = 1 ∧
      kappa z₀ d a b c 0 + kappa z₀ d a b c 1 = 0 ∧
      kappa z₀ d a b c 2 + kappa z₀ d a b c 3 = 0 ∧
      ∑ i, kappa z₀ d a b c i * bankValue z₀ d a b c i = 0) ∧
    (∃ l : ℤ, Odd l ∧ l ≠ 0 ∧
      initialForm z₀ d a b c = ((l : ℚ), -(l : ℚ) * z₀)) ∧
    (∀ j : ℕ, ∃ p q : ℤ, shiftedForm z₀ d a b c j = ((p : ℚ), (q : ℚ)) ∧
      Odd p ∧ Odd (Int.gcd p q)) ∧
    (∃ p q : ℤ, shiftedForm z₀ d a b c 1 = ((p : ℚ), (q : ℚ)) ∧
      p * z₀ + q =
        2 ^ (c + 1 + d + 1) * (deltaE z₀ d a b * deltaO z₀ d b c / gStar z₀ d a b c) ∧
      p * z₀ + q ≠ 0 ∧
      padicValInt 2 ((p * z₀ + q) / (Int.gcd p q : ℤ)) = c + 1 + d + s) ∧
    (2 : ℤ) ^ (s - r) + 2 ≤ ∑ i, |kappa z₀ d a b c i|

/-- The full claim. -/
def statement : Prop :=
  ∀ z₀ : ℤ, 2 ≤ z₀ → Diverges z₀ → ∀ V : ℕ,
    {t | IsPd z₀ t ∧ depth z₀ t ≤ V}.Infinite →
    ∃ d : ℕ, d ≤ V ∧ (∀ T : ℕ, ∃ a, T ≤ a ∧ IsStart z₀ d a) ∧
      ∀ T K : ℕ, ∃ a b c r s : ℕ, T ≤ a ∧ a < b ∧ b < c ∧
        IsStart z₀ d a ∧ IsStart z₀ d b ∧ IsStart z₀ d c ∧
        r = padicValInt 2 (e z₀ d a - e z₀ d b) ∧
        r = padicValInt 2 (e z₀ d a - e z₀ d c) ∧ max K 2 ≤ r ∧
        s = padicValInt 2 (e z₀ d b - e z₀ d c) ∧ r + 2 ≤ s ∧
        ForkProperties z₀ d a b c r s

end Collatz.L4315
