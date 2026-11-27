/-
Collatz/ModelsComputation/L1006_GeneratedMomentSmoothing/Statement.lean -- the
statement of claim L1006 (moment contraction from generated-field smoothing).

Wiki claim: wiki/theory/models_computation/L1006_generated_moment_smoothing.
Statement field: Let p(b)=(b-1)2^(-b), b>=2, phi(t)=7/8+cos(2*pi*t)/8, and
K_m g(s)=sum_b p(b)g(s*2^(-b) mod 3^m). For m>=1, integer p>=2, and a nonzero
nonnegative function f on the units modulo 3^m, put R=sum_units f^p,
sigma=sum_units(K_m f)^p/R, a=7/8 and W_p=1-a^p-p*a^(p-1)/8. If f is lifted
to the units modulo 3^(m+2), then
sum_units(K_(m+2)[phi*f])^p <= [9*a^p+W_p*(153/98)*sigma^(1-2/p)]R. For the
field F_0=1, F_m=K_m[phi*F_(m-2)] with terminal child 1 at m=1,2, eventual
sigma_(m,64)<=3/5 consequently implies R_(n,64)<=C*(31/32)^(n/2), uniform
exponential decay of F_n on units, and the joint mixing estimate (H) through
L1171. The eventual smoothing premise is not proved.

Rendering notes:

* `pairLaw b` is `p(b)`, set to zero for `b < 2`, so `K_m` sums over all
  `b : ℕ` with the prose's range `b >= 2`. `K_m` is `opK m`, acting on real
  functions on the units `(ZMod (3 ^ m))ˣ`; `2^(-b)` is the `b`-th power of
  the inverse of the unit `twoUnit m` (the residue 2).
* "f lifted to the units modulo 3^(m+2)" is `f ∘ lift m (m + 2)`, the
  reduction of units modulo `3^(m+2)` to units modulo `3^m`. In `phi*f`
  the phase is evaluated at `r/3^(m+2)` with `r` the representative
  `(r : ZMod (3^(m+2))).val` in `[0, 3^(m+2))` (`phased`), as the card's
  prose fixes.
* All sums are unnormalized sums over the units. `sigma^(1-2/p)` is the real
  power `Real.rpow`; at `p = 2` its exponent is zero and its value one, as
  the card's prose fixes.
* The field `F_n` is `field n`, rendered on the units modulo `3^n`: `K_m`
  maps unit residues to unit residues, so its restriction to the units is
  exactly the recursion on all residues, and every assertion about it (the
  moments `R_(n,p) = moment n p`, the smoothing ratios
  `sigma_(m,p) = smoothing m p`, the decay) is on units. The terminal child
  `1` at `m = 1, 2` is the constant function `1`.
* "Eventual sigma_(m,64) <= 3/5" is `∃ M, ∀ m ≥ M, smoothing m 64 ≤ 3/5`.
  `R_(n,64) <= C*(31/32)^(n/2)` holds for all `n` with one constant `C`,
  `n/2` read in ℝ. "Uniform exponential decay of F_n on units" is
  `∃ C δ, 0 < δ ∧ ∀ n r, field n r ≤ C * exp (-δ n)`.
* "(H)" is the size-twisted exponential Fourier hypothesis of the corpus
  notation page wiki/theory/models_computation/tao_power_rate/notation:
  `∃ C γ, 0 < γ` with `|E exp(-2πi ξ X_n/3^n + iτ A_n)| ≤ C e^(-γ n)` for all
  `n ≥ 1`, all `ξ` with `3 ∤ ξ`, and all real `τ` (`jointMixingH`). The
  letters `a_1, ..., a_n` are independent with `P(a = l) = 2^(-l)` for
  `l >= 1`; a word is `a : Fin n → ℕ` with letter `a i + 1`, of weight
  `∏ i, (1/2)^(a i + 1)`, and the expectation is the `tsum` over words
  (`jointLaw`). `A_j` is `prefixHeight a j`, and
  `X_n = sum_(j=1)^n 3^(j-1) 2^(-A_j)` is `offset n a` in `ZMod (3^n)`,
  entering the character through its representative `.val`. "Through
  L1171" names the route; the implication to (H) is proved in full in the
  proof module.
* "The eventual smoothing premise is not proved" is a remark on the
  standing, not a mathematical assertion; the premise is a hypothesis of
  `conditionalConsequence`.
-/
import Mathlib

namespace Collatz.L1006

open Real

/-- The paired height law `p(b) = (b-1) 2^(-b)` for `b ≥ 2`, and zero below. -/
noncomputable def pairLaw (b : ℕ) : ℝ :=
  if 2 ≤ b then ((b : ℝ) - 1) / 2 ^ b else 0

/-- The phase factor `phi(t) = 7/8 + cos(2 pi t)/8`. -/
noncomputable def phi (t : ℝ) : ℝ :=
  7 / 8 + Real.cos (2 * π * t) / 8

/-- The residue 2 as a unit modulo `3^m`. -/
def twoUnit (m : ℕ) : (ZMod (3 ^ m))ˣ :=
  ZMod.unitOfCoprime 2 (Nat.Coprime.pow_right m (by norm_num))

/-- `K_m g(s) = sum_b p(b) g(s 2^(-b) mod 3^m)` on the units modulo `3^m`. -/
noncomputable def opK (m : ℕ) (g : (ZMod (3 ^ m))ˣ → ℝ) (s : (ZMod (3 ^ m))ˣ) : ℝ :=
  ∑' b : ℕ, pairLaw b * g (s * (twoUnit m)⁻¹ ^ b)

/-- Reduction of the units modulo `3^n` to the units modulo `3^m`, `m ≤ n`. -/
def lift (m n : ℕ) (h : m ≤ n) : (ZMod (3 ^ n))ˣ →* (ZMod (3 ^ m))ˣ :=
  Units.map (ZMod.castHom (pow_dvd_pow 3 h) (ZMod (3 ^ m))).toMonoidHom

/-- `phi * child` at modulus `3^n`: the phase is evaluated at `r/3^n`, with
`r` the representative of the residue in `[0, 3^n)`. -/
noncomputable def phased (n : ℕ) (child : (ZMod (3 ^ n))ˣ → ℝ) (r : (ZMod (3 ^ n))ˣ) : ℝ :=
  phi (((r : ZMod (3 ^ n)).val : ℝ) / 3 ^ n) * child r

/-- The generated field `F_0 = 1`, `F_n = K_n[phi * F_(n-2)]`, with terminal
child `1` at `n = 1, 2`, on the units modulo `3^n`. -/
noncomputable def field : (n : ℕ) → (ZMod (3 ^ n))ˣ → ℝ
  | 0 => fun _ => 1
  | 1 => opK 1 (phased 1 fun _ => 1)
  | 2 => opK 2 (phased 2 fun _ => 1)
  | n + 3 => opK (n + 3) (phased (n + 3) fun r => field (n + 1) (lift (n + 1) (n + 3) (by omega) r))

/-- `R_(n,p) = sum_units F_n^p`. -/
noncomputable def moment (n p : ℕ) : ℝ :=
  ∑ r : (ZMod (3 ^ n))ˣ, field n r ^ p

/-- `sigma_(m,p) = sum_units (K_m F_m)^p / R_(m,p)`. -/
noncomputable def smoothing (m p : ℕ) : ℝ :=
  (∑ r : (ZMod (3 ^ m))ˣ, opK m (field m) r ^ p) / moment m p

/-- The height `A_k = a_1 + ... + a_k` after the first `k` letters of a word
whose letters are `a i + 1`. -/
def prefixHeight {n : ℕ} (a : Fin n → ℕ) (k : ℕ) : ℕ :=
  ∑ i : Fin n, if (i : ℕ) < k then a i + 1 else 0

/-- The offset `X_n = sum_(j=1)^n 3^(j-1) 2^(-A_j)` modulo `3^n`. -/
noncomputable def offset (n : ℕ) (a : Fin n → ℕ) : ZMod (3 ^ n) :=
  ∑ j : Fin n, 3 ^ (j : ℕ) * (((twoUnit n)⁻¹ : (ZMod (3 ^ n))ˣ) : ZMod (3 ^ n)) ^ prefixHeight a (j + 1)

/-- The joint law `E exp(-2 pi i xi X_n/3^n + i tau A_n)` under independent
letters with `P(a = l) = 2^(-l)`, `l ≥ 1`. -/
noncomputable def jointLaw (n : ℕ) (ξ : ℤ) (τ : ℝ) : ℂ :=
  ∑' a : Fin n → ℕ, (((∏ i, (1 / 2 : ℝ) ^ (a i + 1)) : ℝ) : ℂ) *
    Complex.exp (-2 * π * Complex.I * ξ * ((offset n a).val : ℝ) / 3 ^ n +
      Complex.I * τ * (prefixHeight a n : ℝ))

/-- The size-twisted exponential Fourier hypothesis (H). -/
def jointMixingH : Prop :=
  ∃ C γ : ℝ, 0 < γ ∧ ∀ n : ℕ, 1 ≤ n → ∀ ξ : ℤ, ¬ (3 : ℤ) ∣ ξ → ∀ τ : ℝ,
    ‖jointLaw n ξ τ‖ ≤ C * Real.exp (-γ * n)

/-- The operator inequality: for `m ≥ 1`, integer `p ≥ 2` and a nonzero
nonnegative `f` on the units modulo `3^m`,
`sum_units (K_(m+2)[phi * f])^p ≤ [9 a^p + W_p (153/98) sigma^(1-2/p)] R`. -/
def operatorInequality : Prop :=
  ∀ m : ℕ, 1 ≤ m → ∀ p : ℕ, 2 ≤ p → ∀ f : (ZMod (3 ^ m))ˣ → ℝ, (∀ s, 0 ≤ f s) → (∃ s, f s ≠ 0) →
    ∑ r : (ZMod (3 ^ (m + 2)))ˣ,
        opK (m + 2) (phased (m + 2) fun r => f (lift m (m + 2) (by omega) r)) r ^ p ≤
      (9 * (7 / 8 : ℝ) ^ p + (1 - (7 / 8 : ℝ) ^ p - p * (7 / 8 : ℝ) ^ (p - 1) / 8) * (153 / 98) *
          (((∑ s, opK m f s ^ p) / ∑ s, f s ^ p) ^ (1 - 2 / (p : ℝ)))) *
        ∑ s, f s ^ p

/-- Eventual 64th-moment smoothing of the generated field implies the moment
decay, uniform exponential decay of the field on units, and (H). -/
def conditionalConsequence : Prop :=
  (∃ M : ℕ, ∀ m : ℕ, M ≤ m → smoothing m 64 ≤ 3 / 5) →
    (∃ C : ℝ, ∀ n : ℕ, moment n 64 ≤ C * (31 / 32 : ℝ) ^ ((n : ℝ) / 2)) ∧
    (∃ C δ : ℝ, 0 < δ ∧ ∀ n : ℕ, ∀ r : (ZMod (3 ^ n))ˣ, field n r ≤ C * Real.exp (-δ * n)) ∧
    jointMixingH

/-- The full claim: the operator inequality and its conditional consequence. -/
def statement : Prop :=
  operatorInequality ∧ conditionalConsequence

end Collatz.L1006
