/-
Collatz/G0Cycles/L167_MarfNoDecreaseCertificate/Statement.lean -- the
statement of claim L167 (MARF no-decrease certificate).

Wiki claim: wiki/theory/g0_cycles/L167_marf_no_decrease_certificate.
Statement field: Honest 2-branch map T (T(n) = (3n+1)/2 for n odd,
n/2 for n even). Fix a template tau = (K, m, U): window length K >= 1,
modulus exponent m >= 0, and a finite set U of integer linear forms
u(x) = c*x + a with c odd >= 1. The MARF class of tau is R(x) =
alpha*log2 x + sum_{u in U} beta_u nu2(u(x)) + gamma_{x mod 2^m}
with real alpha, beta_u and a table gamma on Z/2^m; R is
delta-valid above n0 if R(T^K(x)) - R(x) <= -delta for every
x >= n0. Theorem: for every template (K, m, U) there is NO
(R, delta > 0, n0) with R delta-valid above n0 -- the decrease
condition alone is infeasible, uniformly in n0, so the patched
validity notion (decrease AND coercivity) dies a fortiori. The
kill is by the climb-entry jump (the unbounded upward jump of
trailing-ones potentials entering a deep climb), closes at K = 1
via a compound five-family certificate absorbing the shifted-
observable coupling nu2(3x+1) = nu2(T(x)) + 1, extends to adaptive
window schedules k(x) <= K_max (Proposition 2), and
mirrors to the 3n-1 twin: the class cannot certify the twin's
conjectured basin descent either (itself open, observed
computationally), so this is an expressiveness death of
the certificate language, not a sign statement. Genericity
scoping for general finite U: the pinned-reads argument covers U
whose forms' roots and preimages are scale-independent of the
window length; window-length-tuned forms (u = c(x + 2^K)) need a
per-form family augmentation, which restores the kill.
Mechanical: 32/32 exact Farkas certificates (grid K in
{2, 3, 4, 6, 8, 10, 12} x m in {0,2,4} with U_PRIMARY = {x, x+1,
x-1, x+3, 3x+1}, K = 1 at U = {x, x+1}, K = 1 compound closure,
twin mirrors), every sign decided by the enclosure
84/53 < log2 3 < 485/306 from integer-power witnesses.
[map: honest 2-branch T]

Rendering notes:

* The honest map is the Core shortcut map `collatzT`; the 3n-1 twin
  is `twinT` (`(3n-1)/2` for odd `n`, `n/2` for even `n`). Windows
  are iterates `f^[K]`.
* Points are natural numbers: `x` and the threshold `n0` range over
  ℕ (the orbits of positive integers). Since the kill produces, for
  every `n0`, a failing positive `x ≥ n0`, it also kills any
  certificate posed over integer thresholds.
* A linear form `u(x) = c*x + a` is the pair `(c, a) : ℤ × ℤ`; `U`
  is a `Finset (ℤ × ℤ)` whose members satisfy `LegalForms` (`c` odd,
  `c ≥ 1`). No other restriction is put on `U`: window-length-tuned
  forms such as `c(x + 2^K)` are included, which is the card's
  "per-form family augmentation ... restores the kill".
* A MARF potential on `(m, U)` is `Marf m`: real `α`, a coefficient
  function `β : ℤ × ℤ → ℝ` (only its values on `U` enter), and a
  table `γ : ZMod (2^m) → ℝ`; `Marf.eval U R x` is
  `α·log₂ x + Σ_{u∈U} β_u·ν₂(u(x)) + γ(x mod 2^m)` with
  `Real.logb 2` and `padicValInt 2`. At a root of a form Mathlib's
  `padicValInt 2 0 = 0` is a junk value; the kill never relies on it.
* "δ-valid above n0" is `DeltaValid f K U R δ n0`; the theorem for a
  template is `noCertificate f` (every `K ≥ 1`, `m`, legal `U`, no
  `(R, δ > 0, n0)`), uniform in `n0` by its quantifier shape.
* "The patched validity notion (decrease AND coercivity) dies a
  fortiori" is `noPatchedCertificate f`, with coercivity read as
  `R(x) → +∞` along `x → ∞` (`Coercive`).
* "Extends to adaptive window schedules k(x) <= K_max" is
  `noAdaptiveCertificate f`: no `(R, δ > 0, n0)` such that every
  `x ≥ n0` has some window length `k ≤ K_max` with
  `R(f^[k] x) - R(x) ≤ -δ`, for every `K_max`, `m` and legal `U`.
* "Mirrors to the 3n-1 twin" is the same three kill parts for
  `twinT`. That the class cannot certify the twin's conjectured
  basin descent is the twin kill at the relevant thresholds; the
  conjecture itself is not stated.
* The shifted-observable coupling `ν₂(3x+1) = ν₂(T(x)) + 1` is
  stated for odd `x` (`shiftedCoupling`), and the enclosure
  `84/53 < log₂ 3 < 485/306` as `log2ThreeEnclosure`.
* The K = 1 compound certificate, the climb-entry mechanism and the
  32 exact Farkas certificates of the mechanical clause are proof
  and evidence routes; their conclusions at the listed template
  cells are instances of `noCertificate`, and the certificates
  themselves are not separate parts. "Expressiveness death ... not a
  sign statement" is commentary.
-/
import Mathlib
import Collatz.Core

namespace Collatz.L167

/-- The 3n-1 twin `T'`: `T'(n) = n/2` for even `n`, `(3n-1)/2` for odd
`n`. -/
def twinT (n : ℕ) : ℕ :=
  if n % 2 = 0 then n / 2 else (3 * n - 1) / 2

/-- The form set of a template: every `u = (c, a)`, read as
`u(x) = c*x + a`, has `c` odd and `c ≥ 1`. -/
def LegalForms (U : Finset (ℤ × ℤ)) : Prop :=
  ∀ u ∈ U, Odd u.1 ∧ 1 ≤ u.1

/-- The coefficients of a MARF potential with modulus exponent `m`:
real `α`, coefficients `β_u` (read on the template's forms) and a
table `γ` on `Z/2^m`. -/
structure Marf (m : ℕ) where
  α : ℝ
  β : ℤ × ℤ → ℝ
  γ : ZMod (2 ^ m) → ℝ

/-- `R(x) = α log₂ x + Σ_{u ∈ U} β_u ν₂(u(x)) + γ_{x mod 2^m}`. -/
noncomputable def Marf.eval {m : ℕ} (U : Finset (ℤ × ℤ)) (R : Marf m) (x : ℕ) : ℝ :=
  R.α * Real.logb 2 x + ∑ u ∈ U, R.β u * (padicValInt 2 (u.1 * x + u.2) : ℝ) +
    R.γ (x : ZMod (2 ^ m))

/-- `R` is δ-valid above `n0` for the map `f` at window length `K`:
`R(f^K(x)) - R(x) ≤ -δ` for every `x ≥ n0`. -/
def DeltaValid (f : ℕ → ℕ) (K : ℕ) {m : ℕ} (U : Finset (ℤ × ℤ)) (R : Marf m)
    (δ : ℝ) (n0 : ℕ) : Prop :=
  ∀ x : ℕ, n0 ≤ x → R.eval U (f^[K] x) - R.eval U x ≤ -δ

/-- Coercivity of a potential: `R(x) → +∞` as `x → ∞`. -/
def Coercive {m : ℕ} (U : Finset (ℤ × ℤ)) (R : Marf m) : Prop :=
  Filter.Tendsto (R.eval U) Filter.atTop Filter.atTop

/-- "For every template (K, m, U) there is NO (R, delta > 0, n0) with R
delta-valid above n0", for the map `f`. -/
def noCertificate (f : ℕ → ℕ) : Prop :=
  ∀ K m : ℕ, ∀ U : Finset (ℤ × ℤ), 1 ≤ K → LegalForms U →
    ¬ ∃ (R : Marf m) (δ : ℝ) (n0 : ℕ), 0 < δ ∧ DeltaValid f K U R δ n0

/-- "The patched validity notion (decrease AND coercivity) dies a
fortiori", for the map `f`. -/
def noPatchedCertificate (f : ℕ → ℕ) : Prop :=
  ∀ K m : ℕ, ∀ U : Finset (ℤ × ℤ), 1 ≤ K → LegalForms U →
    ¬ ∃ (R : Marf m) (δ : ℝ) (n0 : ℕ), 0 < δ ∧ DeltaValid f K U R δ n0 ∧ Coercive U R

/-- "Extends to adaptive window schedules k(x) <= K_max": no
`(R, δ > 0, n0)` lets every `x ≥ n0` choose a window length
`k ≤ K_max` with `R(f^k(x)) - R(x) ≤ -δ`, for the map `f`. -/
def noAdaptiveCertificate (f : ℕ → ℕ) : Prop :=
  ∀ Kmax m : ℕ, ∀ U : Finset (ℤ × ℤ), LegalForms U →
    ¬ ∃ (R : Marf m) (δ : ℝ) (n0 : ℕ), 0 < δ ∧
      ∀ x : ℕ, n0 ≤ x → ∃ k : ℕ, k ≤ Kmax ∧ R.eval U (f^[k] x) - R.eval U x ≤ -δ

/-- "The shifted-observable coupling nu2(3x+1) = nu2(T(x)) + 1", for
odd `x`. -/
def shiftedCoupling : Prop :=
  ∀ x : ℕ, x % 2 = 1 → padicValNat 2 (3 * x + 1) = padicValNat 2 (collatzT x) + 1

/-- "The enclosure 84/53 < log2 3 < 485/306". -/
def log2ThreeEnclosure : Prop :=
  (84 / 53 : ℝ) < Real.logb 2 3 ∧ Real.logb 2 3 < 485 / 306

/-- The full claim: the fixed-window kill, its a-fortiori patched form
and the adaptive-window extension for the honest map `T`, the same
three for the 3n-1 twin, the shifted-observable coupling, and the
log₂ 3 enclosure. -/
def statement : Prop :=
  noCertificate collatzT ∧ noPatchedCertificate collatzT ∧
    noAdaptiveCertificate collatzT ∧
    noCertificate twinT ∧ noPatchedCertificate twinT ∧ noAdaptiveCertificate twinT ∧
    shiftedCoupling ∧ log2ThreeEnclosure

end Collatz.L167
