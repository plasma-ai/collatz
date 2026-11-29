/-
Collatz/G2Divergence/L4404_IntegerHardyQuotientRationality/Statement.lean --
the statement of claim L4404 (integer polynomial series with a Hardy
numerator and denominator).

Wiki claim: wiki/theory/g2_divergence/L4404_integer_hardy_quotient_rationality.
Statement field: Let f_t(u) belong to Z[u] for every t>=0. Suppose measurable circle
functions h_t(u), g_t(u) satisfy sum_t integral (|h_t|^2+|g_t|^2)<infinity,
g_t=sum_(j=0)^t h_j*f_(t-j) almost everywhere for every t, and
integral log|h_0(u)| > -infinity. Circle measure is normalized.
Then the formal series sum_t f_t(u)*s^t belongs to Q(u)(s).
In particular, if F=sum_t f_t(u)*s^t is analytic on the bidisk,
h is nonzero, and h and h*F both belong to H^2 of the bidisk,
then F belongs to Q(u)(s).

Rendering notes:

* The circle is `UnitAddCircle` (the quotient `ℝ / ℤ`) with its Haar
  measure `volume`, which has total mass 1, so the circle measure is
  normalized; the point `u` of the unit circle at `x` is
  `pt x = exp (2 π i x)` (`fourier 1 x`).
* `f_t ∈ ℤ[u]` is `f t : ℤ[X]`, evaluated at `u = pt x` through `aeval`.
  `h_t, g_t` are functions `UnitAddCircle → ℂ`, measurable, with
  `∑_t ∫ (|h_t|² + |g_t|²) < ∞` read as the `ℝ≥0∞`-valued series of
  lower integrals being different from `⊤`.
* The convolution `g_t = ∑_{j ≤ t} h_j f_{t-j}` holds almost everywhere
  for each `t` separately.
* `∫ log |h_0| > -∞` is read as: `h_0 ≠ 0` almost everywhere and the
  lower integral of the negative part `-log |h_0|` is finite (the
  positive part is automatically integrable by the `L²` bound; the
  separate nonvanishing clause is needed because `Real.log 0 = 0`).
* "`∑_t f_t(u) s^t` belongs to `ℚ(u)(s)`" is: there are polynomials
  `p, q` over the field `RatFunc ℚ = ℚ(u)`, `q ≠ 0`, with
  `(∑ f_t s^t) * q = p` in `ℚ(u)⟦s⟧`; each `f_t` is mapped into `ℚ(u)`
  by `ratImage`.
* `H²` of the bidisk `𝔻²` is the space of functions
  `h : ℂ → ℂ → ℂ` (read on `‖u‖ < 1`, `‖s‖ < 1`) given there by a
  power series `∑ c_{m n} u^m s^n` with square-summable coefficients
  (`IsHardy2`).
* "`F` is analytic on the bidisk and `F = ∑ f_t(u) s^t`" is: `F` is
  jointly analytic on `𝔻 × 𝔻` and `∑_t f_t(u) s^t` converges to
  `F u s` at every point of the bidisk (`IsSeriesSum`); "`h` nonzero" is
  that `h` is not identically zero on the bidisk; "`h * F` belongs to
  `H²`" is `IsHardy2 (fun u s => h u s * F u s)`.
* The statement is the conjunction of the circle-parameter assertion and
  the bidisk assertion, each quantified over all `f`, `F`, `h`, `g`.
-/
import Mathlib

namespace Collatz.L4404

open MeasureTheory Polynomial Metric

/-- The point `u = exp (2 π i x)` of the unit circle at `x`. -/
noncomputable def pt (x : UnitAddCircle) : ℂ := fourier 1 x

/-- An integer polynomial `f_t(u)` seen in `ℚ(u)`. -/
noncomputable def ratImage (p : ℤ[X]) : RatFunc ℚ :=
  algebraMap ℚ[X] (RatFunc ℚ) (p.map (Int.castRingHom ℚ))

/-- The formal series `∑ f_t(u) s^t` belongs to `ℚ(u)(s)`: some nonzero
polynomial `q` in `s` over `ℚ(u)` multiplies it into a polynomial. -/
def InQuotientField (f : ℕ → ℤ[X]) : Prop :=
  ∃ p q : (RatFunc ℚ)[X], q ≠ 0 ∧
    PowerSeries.mk (fun t => ratImage (f t)) * (q : PowerSeries (RatFunc ℚ)) =
      (p : PowerSeries (RatFunc ℚ))

/-- `F` is analytic on the bidisk and equals `∑ f_t(u) s^t` there. -/
def IsSeriesSum (f : ℕ → ℤ[X]) (F : ℂ → ℂ → ℂ) : Prop :=
  AnalyticOnNhd ℂ (fun z : ℂ × ℂ => F z.1 z.2) (ball 0 1 ×ˢ ball 0 1) ∧
    ∀ u ∈ ball (0 : ℂ) 1, ∀ s ∈ ball (0 : ℂ) 1,
      HasSum (fun t => aeval u (f t) * s ^ t) (F u s)

/-- `h` belongs to `H²` of the bidisk: it is the sum of a power series
`∑ c_{m n} u^m s^n` with square-summable coefficients. -/
def IsHardy2 (h : ℂ → ℂ → ℂ) : Prop :=
  ∃ c : ℕ × ℕ → ℂ, Summable (fun p => ‖c p‖ ^ 2) ∧
    ∀ u ∈ ball (0 : ℂ) 1, ∀ s ∈ ball (0 : ℂ) 1,
      HasSum (fun p : ℕ × ℕ => c p * u ^ p.1 * s ^ p.2) (h u s)

/-- The statement of claim L4404. -/
def statement : Prop :=
  (∀ (f : ℕ → ℤ[X]) (h g : ℕ → UnitAddCircle → ℂ),
      (∀ t, Measurable (h t)) → (∀ t, Measurable (g t)) →
      (∑' t, ∫⁻ x, (‖h t x‖ₑ ^ 2 + ‖g t x‖ₑ ^ 2)) ≠ ⊤ →
      (∀ t, ∀ᵐ x : UnitAddCircle,
        g t x = ∑ j ∈ Finset.range (t + 1), h j x * aeval (pt x) (f (t - j))) →
      (∀ᵐ x : UnitAddCircle, h 0 x ≠ 0) →
      ∫⁻ x, ENNReal.ofReal (-Real.log ‖h 0 x‖) ≠ ⊤ →
      InQuotientField f) ∧
  (∀ (f : ℕ → ℤ[X]) (F h : ℂ → ℂ → ℂ),
      IsSeriesSum f F →
      (∃ u ∈ ball (0 : ℂ) 1, ∃ s ∈ ball (0 : ℂ) 1, h u s ≠ 0) →
      IsHardy2 h → IsHardy2 (fun u s => h u s * F u s) →
      InQuotientField f)

end Collatz.L4404
