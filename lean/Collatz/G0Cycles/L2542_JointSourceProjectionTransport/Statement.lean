/-
Collatz/G0Cycles/L2542_JointSourceProjectionTransport/Statement.lean --
the statement of claim L2542 (joint source projection transport).

Wiki claim: wiki/theory/g0_cycles/L2542_joint_source_projection_transport.
Statement field: Let m>=3 be odd, b be a nonzero odd integer, and let
positive exponent words w,v have the same length K and sum A, with
D=2^A-m^K nonzero and closed literal phases x,y for mx+b. Extend prefix
sums by S(j+K)=S(j)+A and H(j+K)=H(j)+A. Suppose beta_t>=0, not all
zero, and periodic integer carries c_j satisfy sigma(j)=j-c_j bijective
modulo K and Z_j=sum_(t=0)^(K-1) beta_t 2^S(j-t)=m^c_j 2^H(j-c_j). Set
k=-c_0 modulo K, alpha=(sum_t beta_t m^(-t))/Z_0, and gamma=y_k-alpha*x_0.
With f_i=v_(k+i), the recursion alpha_(i+1)=alpha_i 2^(w_i-f_i),
gamma_(i+1)=(m gamma_i+b(1-alpha_i))/2^f_i from (alpha,gamma) gives
closed affine states h_i satisfying F_(f_i) h_i=h_(i+1) F_(w_i) and
h_i(x_i)=y_(k+i). Moreover y_sigma(j)=sum_t omega_(j,t) x_(j-t)+b E_j,
where omega_(j,t)=beta_t 2^S(j-t)/Z_j and E_j belongs to Z[1/(2m)]. If
the reduced denominators of alpha and gamma are coprime to D, the target
conductor divides the source conductor. In particular an ordinary source
yields an ordinary target. This joint condition does not require every
beta_t denominator to be coprime to D.

Rendering notes:

* Words and phases are cyclic sequences indexed by `ℤ` and periodic
  under `j ↦ j + K` (`w j = w (j + K)`, likewise `v`, `x`, `y`, `c`);
  only the values on one period are the words of length `K`. The
  common sum is a variable `A` with both letter sums equal to it, and
  `D = 2 ^ A - m ^ K` is the integer `(2 : ℤ) ^ A - m ^ K`. "Positive
  exponent words" is `1 ≤ w j`, `1 ≤ v j`.
* "Closed literal phases for `mx + b`" are rational sequences with
  `m * x j + b = 2 ^ (w j) * x (j + 1)` (the step `x_j -> x_(j+1) =
  (m x_j + b) / 2^(w_j)` with exact exponent) and `x (j + K) = x j`;
  `y` the same along `v`. The phases are rational, the setting in
  which the denominators and conductors of the statement exist.
* `prefixSum K w` is the extended prefix sum: for `j = q K + r` with
  `0 ≤ r < K` it is `q * A + w 0 + ... + w (r - 1)`, so
  `S (j + K) = S j + A` and `S (j + 1) = S j + w j`. `S` is
  `prefixSum K w` and `H` is `prefixSum K v`.
* The coefficients `beta_t` are rational, indexed `t < K` (`β : ℕ → ℚ`,
  only `t < K` is read); "not all zero" is `∃ t < K, β t ≠ 0`.
  `Z_j` is `convSum K w β j`, and the convolution hypothesis is
  `Z_j = m ^ (c j) * 2 ^ (H (j - c j))` with integer powers in `ℚ`.
* "`sigma(j) = j - c_j` bijective modulo K" is injectivity of
  `j ↦ j - c j` on residues together with surjectivity onto residues:
  `bijMod`.
* `k = -c_0 modulo K` is `startIndex K c = (-c 0) % K` (the
  representative in `[0, K)`). `alpha`, `gamma` are `alphaInit`,
  `gammaInit`; `alpha` and `gamma` are rational, as their reduced
  denominators are used. The recursion is `stateSeq`, giving the pair
  `(alpha_i, gamma_i)` for `i : ℕ`, and `h_i` is the affine map
  `z ↦ alpha_i z + gamma_i` (`stateMap`), `F_a` is `affineMap m b a`.
  `F_(f_i) h_i = h_(i+1) F_(w_i)` is the equality of functions of
  `z : ℚ` (composition `F_(f_i) ∘ h_i = h_(i+1) ∘ F_(w_i)`, the order
  in which both sides carry `x_i` to `y_(k+i+1)`). "Closed" is
  `stateSeq (i + K) = stateSeq i`, the coefficients are `K`-periodic.
* `omega_(j,t)` is `weight K w β j t`, and the sum over `t` runs over
  `t < K`. "`E_j` belongs to `Z[1/(2m)]`" is membership in the subring
  `Algebra.adjoin ℤ {(2 m)⁻¹}` of `ℚ`; `E_j` is existentially
  quantified (it is determined by the identity because `b ≠ 0`). The
  indices `j` range over all integers (equivalently all residues).
* The "conductor" of a periodic phase sequence is the least common
  multiple of the reduced denominators of its values over one period
  (`conductor K x`): the least `q` with `q x_j` an integer for all `j`.
  An "ordinary" sequence has conductor `1` (all phases are integers).
  "The reduced denominators of alpha and gamma are coprime to D" is
  `Nat.Coprime alpha.den D.natAbs`, `Nat.Coprime gamma.den D.natAbs`;
  the conclusion is `conductor K y ∣ conductor K x` and, in particular,
  `conductor K x = 1 → conductor K y = 1`.
* The closing sentence ("does not require every beta_t denominator to
  be coprime to D") is a remark about the hypotheses: no hypothesis on
  the denominators of the `beta_t` is imposed in `statement`, which
  quantifies over every rational `β` satisfying the displayed
  conditions.
-/
import Mathlib

namespace Collatz.L2542

/-- The prefix sum of a periodic word `w` extended by
`S (j + K) = S j + A`, `A = w 0 + ... + w (K - 1)`: for `j = q K + r`,
`0 ≤ r < K`, it is `q A + w 0 + ... + w (r - 1)`. -/
def prefixSum (K : ℕ) (w : ℤ → ℕ) (j : ℤ) : ℤ :=
  (j / (K : ℤ)) * ∑ i ∈ Finset.range K, (w (i : ℤ) : ℤ) +
    ∑ i ∈ Finset.range (j % (K : ℤ)).toNat, (w (i : ℤ) : ℤ)

/-- `Z_j = sum_(t<K) beta_t 2^S(j-t)`. -/
def convSum (K : ℕ) (w : ℤ → ℕ) (β : ℕ → ℚ) (j : ℤ) : ℚ :=
  ∑ t ∈ Finset.range K, β t * (2 : ℚ) ^ (prefixSum K w (j - (t : ℤ)))

/-- `omega_(j,t) = beta_t 2^S(j-t) / Z_j`. -/
def weight (K : ℕ) (w : ℤ → ℕ) (β : ℕ → ℚ) (j : ℤ) (t : ℕ) : ℚ :=
  β t * (2 : ℚ) ^ (prefixSum K w (j - (t : ℤ))) / convSum K w β j

/-- `sigma(j) = j - c_j` is bijective modulo `K`: injective on
residues and onto the residues. -/
def bijMod (K : ℕ) (c : ℤ → ℤ) : Prop :=
  (∀ j j' : ℤ, ((j - c j : ℤ) : ZMod K) = ((j' - c j' : ℤ) : ZMod K) →
      (j : ZMod K) = (j' : ZMod K)) ∧
    ∀ r : ZMod K, ∃ j : ℤ, ((j - c j : ℤ) : ZMod K) = r

/-- `k = -c_0 modulo K`, the representative in `[0, K)`. -/
def startIndex (K : ℕ) (c : ℤ → ℤ) : ℤ :=
  (-c 0) % (K : ℤ)

/-- `alpha = (sum_t beta_t m^(-t)) / Z_0`. -/
def alphaInit (m : ℤ) (K : ℕ) (w : ℤ → ℕ) (β : ℕ → ℚ) : ℚ :=
  (∑ t ∈ Finset.range K, β t * (m : ℚ) ^ (-(t : ℤ))) / convSum K w β 0

/-- `gamma = y_k - alpha x_0`. -/
def gammaInit (m : ℤ) (K : ℕ) (w : ℤ → ℕ) (β : ℕ → ℚ) (x y : ℤ → ℚ)
    (c : ℤ → ℤ) : ℚ :=
  y (startIndex K c) - alphaInit m K w β * x 0

/-- The recursion
`alpha_(i+1) = alpha_i 2^(w_i - f_i)`,
`gamma_(i+1) = (m gamma_i + b (1 - alpha_i)) / 2^f_i` with
`f_i = v_(k+i)`, from the initial pair `(alpha, gamma)`. -/
def stateSeq (m b : ℤ) (w v : ℤ → ℕ) (k : ℤ) (α γ : ℚ) : ℕ → ℚ × ℚ
  | 0 => (α, γ)
  | i + 1 =>
    ((stateSeq m b w v k α γ i).1 *
        (2 : ℚ) ^ ((w (i : ℤ) : ℤ) - (v (k + (i : ℤ)) : ℤ)),
      (m * (stateSeq m b w v k α γ i).2 +
          b * (1 - (stateSeq m b w v k α γ i).1)) /
        2 ^ (v (k + (i : ℤ))))

/-- The affine state `h_i : z ↦ alpha_i z + gamma_i`. -/
def stateMap (m b : ℤ) (w v : ℤ → ℕ) (k : ℤ) (α γ : ℚ) (i : ℕ) (z : ℚ) : ℚ :=
  (stateSeq m b w v k α γ i).1 * z + (stateSeq m b w v k α γ i).2

/-- The map `F_a (z) = (m z + b) / 2^a`. -/
def affineMap (m b : ℤ) (a : ℕ) (z : ℚ) : ℚ :=
  (m * z + b) / 2 ^ a

/-- The conductor of a periodic phase sequence: the least common
multiple of the reduced denominators over one period. -/
def conductor (K : ℕ) (x : ℤ → ℚ) : ℕ :=
  (Finset.range K).lcm (fun j => (x (j : ℤ)).den)

/-- Claim L2542: the joint source projection transport. -/
def statement : Prop :=
  ∀ (m b : ℤ) (K A : ℕ) (w v : ℤ → ℕ) (x y : ℤ → ℚ) (β : ℕ → ℚ)
    (c : ℤ → ℤ),
    3 ≤ m → Odd m → b ≠ 0 → Odd b →
    (∀ j, 1 ≤ w j) → (∀ j, 1 ≤ v j) →
    (∀ j, w (j + K) = w j) → (∀ j, v (j + K) = v j) →
    ∑ i ∈ Finset.range K, w (i : ℤ) = A →
    ∑ i ∈ Finset.range K, v (i : ℤ) = A →
    (2 : ℤ) ^ A - m ^ K ≠ 0 →
    (∀ j, x (j + K) = x j) → (∀ j, y (j + K) = y j) →
    (∀ j, (m : ℚ) * x j + b = 2 ^ (w j) * x (j + 1)) →
    (∀ j, (m : ℚ) * y j + b = 2 ^ (v j) * y (j + 1)) →
    (∀ t < K, 0 ≤ β t) → (∃ t < K, β t ≠ 0) →
    (∀ j, c (j + K) = c j) → bijMod K c →
    (∀ j, convSum K w β j =
      (m : ℚ) ^ (c j) * (2 : ℚ) ^ (prefixSum K v (j - c j))) →
    (∀ i : ℕ,
        (∀ z : ℚ,
          affineMap m b (v (startIndex K c + (i : ℤ)))
              (stateMap m b w v (startIndex K c) (alphaInit m K w β)
                (gammaInit m K w β x y c) i z) =
            stateMap m b w v (startIndex K c) (alphaInit m K w β)
              (gammaInit m K w β x y c) (i + 1)
              (affineMap m b (w (i : ℤ)) z)) ∧
        stateMap m b w v (startIndex K c) (alphaInit m K w β)
            (gammaInit m K w β x y c) i (x (i : ℤ)) =
          y (startIndex K c + (i : ℤ)) ∧
        stateSeq m b w v (startIndex K c) (alphaInit m K w β)
            (gammaInit m K w β x y c) (i + K) =
          stateSeq m b w v (startIndex K c) (alphaInit m K w β)
            (gammaInit m K w β x y c) i) ∧
    (∀ j : ℤ, ∃ E ∈ Algebra.adjoin ℤ {((2 * (m : ℚ))⁻¹)},
        y (j - c j) =
          ∑ t ∈ Finset.range K, weight K w β j t * x (j - (t : ℤ)) + b * E) ∧
    (Nat.Coprime (alphaInit m K w β).den ((2 : ℤ) ^ A - m ^ K).natAbs →
      Nat.Coprime (gammaInit m K w β x y c).den
        ((2 : ℤ) ^ A - m ^ K).natAbs →
      conductor K y ∣ conductor K x ∧
        (conductor K x = 1 → conductor K y = 1))

end Collatz.L2542
