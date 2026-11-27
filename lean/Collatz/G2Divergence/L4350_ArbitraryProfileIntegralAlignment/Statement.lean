/-
Collatz/G2Divergence/L4350_ArbitraryProfileIntegralAlignment/Statement.lean -- the
statement of claim L4350 (integral alignment for arbitrary shortcut profiles).

Wiki claim: wiki/theory/g2_divergence/L4350_arbitrary_profile_integral_alignment.
Statement field: Let x_t be one positive integer shortcut 3x+1 orbit, z_t=x_t+1,
epsilon_t=x_t mod 2 and O(t)=sum_(j<t) epsilon_j. For starts
0=t_0<...<t_n=T, set O_i(s)=O(t_i+s)-O(t_i),
Omega_s=max_i O_i(s), lambda_(i,s)=3^(Omega_s-O_i(s)), and
P_s=3^(Omega_(s+1)-Omega_s). For integral gamma_i,mu define
N_s=sum_i gamma_i lambda_(i,s) z_(t_i+s)+mu and
delta_s=sum_i gamma_i lambda_(i,s+1)(1-epsilon_(t_i+s))+mu(2-P_s).
Then P_s is 1 or 3, 0<=Omega_s-O_i(s)<=T, and
2N_(s+1)=P_s N_s+delta_s. If delta_s=0 for s<m and delta_m is odd,
v_2(N_0)=m. Write 2^t z_t=3^O(t)z_0+E_t and
A=sum_i gamma_i 3^O(t_i)2^(T-t_i),
B=sum_i gamma_i E_(t_i)2^(T-t_i)+mu 2^T.
Then 2^T N_0=A x_0+(A+B). If g=gcd(A,B)=2^e h with h odd,
the primitive pair (A/g,(A+B)/g) has nonzero evaluation of exact
valuation m+T-e and precision minus log_2 height at least
m-1-log_2 W+log_2 h, where W=sum_i |gamma_i|(3/2)^t_i+|mu|.
No equality of local odd counts, bounded return gap or interior-depth
bound is required. For consecutive starts and n>=m+1, an odd leading
order-(m+1) parity Hankel determinant supplies such an integral
odd-next vector; these orders are cofinal if the positive orbit diverges.
This last existence statement gives no height bound.

Rendering notes:

* The orbit is the shortcut map `collatzT` iterated from a positive
  integer `x0 ≥ 1`; `x_t = orbit x0 t`, `z_t = z x0 t`,
  `epsilon_t = eps x0 t` and `O(t) = oddCount x0 t`, all natural
  numbers, as in L4361.
* The starts are `t : Fin (n + 1) → ℕ` with `t 0 = 0` and `StrictMono t`;
  `T = t (Fin.last n)`. The coefficients are `gamma : Fin (n + 1) → ℤ`
  and `mu : ℤ`, with no further restriction.
* `O_i(s)` is `localCount`, the natural difference
  `O(t_i + s) - O(t_i)` (exact, as `O` is nondecreasing); `Omega_s` is
  `clock`, the supremum of the `n + 1` local counts (a maximum, the
  index set being nonempty). `lambda_(i,s)` and `P_s` are the integer
  powers `3 ^ (Omega_s - O_i(s))` and `3 ^ (Omega_(s+1) - Omega_s)` with
  natural exponents. Part `clockBounds` also states
  `O_i(s) ≤ Omega_s` and `Omega_s ≤ Omega_(s+1)`, so both natural
  differences are the integer ones, and "P_s is 1 or 3" pins the
  exponent `Omega_(s+1) - Omega_s` to 0 or 1.
* `N_s` is `alignN`, `delta_s` is `defect`, both in ℤ.
* `v_2(N_0) = m` is `N_0 ≠ 0 ∧ padicValInt 2 N_0 = m`.
* `E_t` is `deposit x0 t`, defined in ℤ by the displayed identity
  `E_t = 2^t z_t - 3^O(t) z_0`; `A` and `B` are `coefA` and `coefB`.
  The identity `2^T N_0 = A x_0 + (A+B)` holds for all coefficients.
* The primitive-pair clause is read under the hypotheses of the
  valuation clause (`delta_s = 0` for `s < m`, `delta_m` odd), which
  give its `m`. `g = gcd(A,B)` is `gcdAB`, the natural `Int.gcd A B`;
  for every `e, h` with `g = 2^e h` and `h` odd, the pair
  `a = A/g`, `b = (A+B)/g` (`primA`, `primB`, integer division, which
  is exact) is asserted primitive (`Int.gcd a b = 1`); its evaluation is
  `a x_0 + b`, asserted nonzero, with `e ≤ m + T` and
  `padicValInt 2 (a x_0 + b) = m + T - e` (so the natural difference is
  exact). "Precision" is this exact valuation; "height" is the
  `ℓ¹` height `|a| + |b|` (which bounds the max-height, so the bound
  for it implies the max-height reading); `log_2` is `Real.logb 2`;
  `W` is the real `weightW`.
* "No equality of local odd counts, bounded return gap or
  interior-depth bound is required" records that the parts carry no
  such hypotheses; it adds nothing to `statement`.
* "Consecutive starts" are `t_i = i` (`consecutive`), so `T = n`. The
  "leading order-(m+1) parity Hankel determinant" is the integer
  determinant `det (epsilon_(i+j))_(0 ≤ i,j ≤ m)` (`hankelDet`); "odd"
  is `Odd`. "Supplies such an integral odd-next vector" is: there are
  integral `gamma, mu` with `delta_s = 0` for `s < m` and `delta_m`
  odd.
* "These orders are cofinal if the positive orbit diverges": if the
  orbit is unbounded (`∀ K, ∃ t, K < x_t`, which a divergent orbit
  is), then for every `M` there is `m ≥ M` with `hankelDet x0 m` odd.
* "This last existence statement gives no height bound" adds nothing
  to `statement`.
-/
import Mathlib
import Collatz.Core

namespace Collatz.L4350

/-- The shortcut orbit `x_t = T^t(x_0)`. -/
def orbit (x0 t : ℕ) : ℕ := collatzT^[t] x0

/-- `z_t = x_t + 1`. -/
def z (x0 t : ℕ) : ℕ := orbit x0 t + 1

/-- The parity bit `epsilon_t = x_t mod 2`. -/
def eps (x0 t : ℕ) : ℕ := orbit x0 t % 2

/-- `O(t) = sum_(j<t) epsilon_j`. -/
def oddCount (x0 t : ℕ) : ℕ := ∑ j ∈ Finset.range t, eps x0 j

/-- The local odd count `O_i(s) = O(t_i + s) - O(t_i)`. -/
def localCount (x0 n : ℕ) (t : Fin (n + 1) → ℕ) (i : Fin (n + 1)) (s : ℕ) : ℕ :=
  oddCount x0 (t i + s) - oddCount x0 (t i)

/-- The clock `Omega_s = max_i O_i(s)`. -/
def clock (x0 n : ℕ) (t : Fin (n + 1) → ℕ) (s : ℕ) : ℕ :=
  Finset.univ.sup fun i => localCount x0 n t i s

/-- The alignment factor `lambda_(i,s) = 3^(Omega_s - O_i(s))`. -/
def lam (x0 n : ℕ) (t : Fin (n + 1) → ℕ) (i : Fin (n + 1)) (s : ℕ) : ℤ :=
  3 ^ (clock x0 n t s - localCount x0 n t i s)

/-- The clock step `P_s = 3^(Omega_(s+1) - Omega_s)`. -/
def clockStep (x0 n : ℕ) (t : Fin (n + 1) → ℕ) (s : ℕ) : ℤ :=
  3 ^ (clock x0 n t (s + 1) - clock x0 n t s)

/-- `N_s = sum_i gamma_i lambda_(i,s) z_(t_i+s) + mu`. -/
def alignN (x0 n : ℕ) (t : Fin (n + 1) → ℕ) (gamma : Fin (n + 1) → ℤ) (mu : ℤ)
    (s : ℕ) : ℤ :=
  ∑ i, gamma i * lam x0 n t i s * (z x0 (t i + s) : ℤ) + mu

/-- `delta_s = sum_i gamma_i lambda_(i,s+1) (1 - epsilon_(t_i+s)) + mu (2 - P_s)`. -/
def defect (x0 n : ℕ) (t : Fin (n + 1) → ℕ) (gamma : Fin (n + 1) → ℤ) (mu : ℤ)
    (s : ℕ) : ℤ :=
  ∑ i, gamma i * lam x0 n t i (s + 1) * (1 - (eps x0 (t i + s) : ℤ)) +
    mu * (2 - clockStep x0 n t s)

/-- The prefix deposit `E_t`, from `2^t z_t = 3^O(t) z_0 + E_t`. -/
def deposit (x0 t : ℕ) : ℤ := 2 ^ t * (z x0 t : ℤ) - 3 ^ oddCount x0 t * (z x0 0 : ℤ)

/-- `A = sum_i gamma_i 3^O(t_i) 2^(T - t_i)`. -/
def coefA (x0 n : ℕ) (t : Fin (n + 1) → ℕ) (gamma : Fin (n + 1) → ℤ) : ℤ :=
  ∑ i, gamma i * 3 ^ oddCount x0 (t i) * 2 ^ (t (Fin.last n) - t i)

/-- `B = sum_i gamma_i E_(t_i) 2^(T - t_i) + mu 2^T`. -/
def coefB (x0 n : ℕ) (t : Fin (n + 1) → ℕ) (gamma : Fin (n + 1) → ℤ) (mu : ℤ) : ℤ :=
  ∑ i, gamma i * deposit x0 (t i) * 2 ^ (t (Fin.last n) - t i) + mu * 2 ^ t (Fin.last n)

/-- `g = gcd(A, B)`. -/
def gcdAB (x0 n : ℕ) (t : Fin (n + 1) → ℕ) (gamma : Fin (n + 1) → ℤ) (mu : ℤ) : ℕ :=
  Int.gcd (coefA x0 n t gamma) (coefB x0 n t gamma mu)

/-- The first entry `A/g` of the primitive pair. -/
def primA (x0 n : ℕ) (t : Fin (n + 1) → ℕ) (gamma : Fin (n + 1) → ℤ) (mu : ℤ) : ℤ :=
  coefA x0 n t gamma / gcdAB x0 n t gamma mu

/-- The second entry `(A+B)/g` of the primitive pair. -/
def primB (x0 n : ℕ) (t : Fin (n + 1) → ℕ) (gamma : Fin (n + 1) → ℤ) (mu : ℤ) : ℤ :=
  (coefA x0 n t gamma + coefB x0 n t gamma mu) / gcdAB x0 n t gamma mu

/-- `W = sum_i |gamma_i| (3/2)^(t_i) + |mu|`. -/
noncomputable def weightW (n : ℕ) (t : Fin (n + 1) → ℕ) (gamma : Fin (n + 1) → ℤ)
    (mu : ℤ) : ℝ :=
  ∑ i, |(gamma i : ℝ)| * (3 / 2 : ℝ) ^ t i + |(mu : ℝ)|

/-- The consecutive starts `t_i = i`. -/
def consecutive (n : ℕ) : Fin (n + 1) → ℕ := fun i => (i : ℕ)

/-- The leading order-`(m+1)` parity Hankel determinant
`det (epsilon_(i+j))_(0 ≤ i,j ≤ m)`. -/
def hankelDet (x0 m : ℕ) : ℤ :=
  (Matrix.of fun i j : Fin (m + 1) => (eps x0 ((i : ℕ) + j) : ℤ)).det

/-- "P_s is 1 or 3, 0 <= Omega_s - O_i(s) <= T", with the order facts
that make the natural differences exact. -/
def clockBounds : Prop :=
  ∀ x0 : ℕ, 0 < x0 → ∀ n : ℕ, ∀ t : Fin (n + 1) → ℕ, t 0 = 0 → StrictMono t →
    ∀ s : ℕ,
      (clock x0 n t s ≤ clock x0 n t (s + 1) ∧
        (clockStep x0 n t s = 1 ∨ clockStep x0 n t s = 3)) ∧
      ∀ i : Fin (n + 1), localCount x0 n t i s ≤ clock x0 n t s ∧
        clock x0 n t s - localCount x0 n t i s ≤ t (Fin.last n)

/-- "2N_(s+1) = P_s N_s + delta_s". -/
def transport : Prop :=
  ∀ x0 : ℕ, 0 < x0 → ∀ n : ℕ, ∀ t : Fin (n + 1) → ℕ, t 0 = 0 → StrictMono t →
    ∀ (gamma : Fin (n + 1) → ℤ) (mu : ℤ) (s : ℕ),
      2 * alignN x0 n t gamma mu (s + 1) =
        clockStep x0 n t s * alignN x0 n t gamma mu s + defect x0 n t gamma mu s

/-- "If delta_s = 0 for s < m and delta_m is odd, v_2(N_0) = m". -/
def exactValuation : Prop :=
  ∀ x0 : ℕ, 0 < x0 → ∀ n : ℕ, ∀ t : Fin (n + 1) → ℕ, t 0 = 0 → StrictMono t →
    ∀ (gamma : Fin (n + 1) → ℤ) (mu : ℤ) (m : ℕ),
      (∀ s < m, defect x0 n t gamma mu s = 0) → Odd (defect x0 n t gamma mu m) →
      alignN x0 n t gamma mu 0 ≠ 0 ∧ padicValInt 2 (alignN x0 n t gamma mu 0) = m

/-- "2^T N_0 = A x_0 + (A + B)". -/
def prefixIdentity : Prop :=
  ∀ x0 : ℕ, 0 < x0 → ∀ n : ℕ, ∀ t : Fin (n + 1) → ℕ, t 0 = 0 → StrictMono t →
    ∀ (gamma : Fin (n + 1) → ℤ) (mu : ℤ),
      2 ^ t (Fin.last n) * alignN x0 n t gamma mu 0 =
        coefA x0 n t gamma * x0 + (coefA x0 n t gamma + coefB x0 n t gamma mu)

/-- "If g = gcd(A,B) = 2^e h with h odd, the primitive pair
(A/g, (A+B)/g) has nonzero evaluation of exact valuation m+T-e and
precision minus log_2 height at least m - 1 - log_2 W + log_2 h". -/
def primitiveHeight : Prop :=
  ∀ x0 : ℕ, 0 < x0 → ∀ n : ℕ, ∀ t : Fin (n + 1) → ℕ, t 0 = 0 → StrictMono t →
    ∀ (gamma : Fin (n + 1) → ℤ) (mu : ℤ) (m : ℕ),
      (∀ s < m, defect x0 n t gamma mu s = 0) → Odd (defect x0 n t gamma mu m) →
      ∀ e h : ℕ, gcdAB x0 n t gamma mu = 2 ^ e * h → Odd h →
        Int.gcd (primA x0 n t gamma mu) (primB x0 n t gamma mu) = 1 ∧
          primA x0 n t gamma mu * x0 + primB x0 n t gamma mu ≠ 0 ∧
          e ≤ m + t (Fin.last n) ∧
          padicValInt 2 (primA x0 n t gamma mu * x0 + primB x0 n t gamma mu) =
            m + t (Fin.last n) - e ∧
          (m : ℝ) - 1 - Real.logb 2 (weightW n t gamma mu) + Real.logb 2 h ≤
            ((m + t (Fin.last n) - e : ℕ) : ℝ) -
              Real.logb 2 (|(primA x0 n t gamma mu : ℝ)| + |(primB x0 n t gamma mu : ℝ)|)

/-- "For consecutive starts and n >= m+1, an odd leading order-(m+1)
parity Hankel determinant supplies such an integral odd-next vector". -/
def hankelSupply : Prop :=
  ∀ x0 : ℕ, 0 < x0 → ∀ n m : ℕ, m + 1 ≤ n → Odd (hankelDet x0 m) →
    ∃ (gamma : Fin (n + 1) → ℤ) (mu : ℤ),
      (∀ s < m, defect x0 n (consecutive n) gamma mu s = 0) ∧
        Odd (defect x0 n (consecutive n) gamma mu m)

/-- "These orders are cofinal if the positive orbit diverges". -/
def hankelCofinal : Prop :=
  ∀ x0 : ℕ, 0 < x0 → (∀ K : ℕ, ∃ t : ℕ, K < orbit x0 t) →
    ∀ M : ℕ, ∃ m : ℕ, M ≤ m ∧ Odd (hankelDet x0 m)

/-- The full claim: the clock bounds, the transport identity, the exact
valuation, the prefix identity, the primitive-pair height accounting,
and the Hankel supply with its cofinality. -/
def statement : Prop :=
  clockBounds ∧ transport ∧ exactValuation ∧ prefixIdentity ∧ primitiveHeight ∧
    hankelSupply ∧ hankelCofinal

end Collatz.L4350
