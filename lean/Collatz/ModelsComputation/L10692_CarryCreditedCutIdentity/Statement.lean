/-
Collatz/ModelsComputation/L10692_CarryCreditedCutIdentity/Statement.lean --
the statement of claim L10692 (carry-credited cut identity).

Wiki claim: wiki/theory/models_computation/pair_trace/L10692_carry_credited_cut_identity.
Statement field: Use the actual positive shortcut source laws, energies and rows of L10432.
For each fixed integer M>=2, let V_n be the cross energy after the ideal
fair split B^2, with phases (t+j)/4 and weights 1/4, and let A_n^fair
be the actual fair packet cross energy. Both carry the factor kappa^(2n+4).
Set C_n=V_n-A_n^fair, I_n=V_n-kappa^4 E_n^[M],
and Rhat_n^[M]=R_n^[M]-C_n. Then C_n>=0, 0<=I_n<=u_n,
u_n=(15/2)kappa^(2n+4), g_n=I_n-C_n, and
E_(n+2)^[M]-E_n^[M]=Rhat_n^[M]+I_n-L_n^[M].
The corrected parity sums Bhat_(r,K)=sum_(j<K)Rhat_(r+2j)^[M]
are bounded above for r=0,1 if and only if E_n^[M] is bounded.
For What_K=sum_(r=0)^1 sum_(j<K)(K-j)Rhat_(r+2j)^[M],
liminf (What_K)_+/K^(11/9)=0 is equivalent to zero lower limit of
sum_(r=0)^1 sum_(j=1)^K E_(r+2j)^[M]/K^(11/9).
If this condition holds for every M, no positive integer orbit diverges,
and every original finite source interval has finite coefficient stopping.
If all canonical sources m<=M reach 1, sum_n(R_n^[M])_+ is finite;
in particular sum_n(Rhat_n^[47])_+<4730649.

Rendering notes:

* Everything of L10432 is imported as vocabulary (`muCut`, `ECut`, `LCut`,
  `gCut`, `RCut`, the states, `J`, `stateCdf`, `kappa`, `muMeasure`, `cdf`,
  `orbit`, ...); the cut parameter is called `B` (the prose's `M`, which
  clashes with the set `M n`). Parts about one cut are asserted for every
  `B` with `2 ≤ B`; the parts about all `n` for every `n : ℕ`.
* "The ideal fair split B^2" is `idealSplit`, the measure on the phase line
  `(1/4) sum_{j<4} nu(( . + j)/4)` (the pushforward of `nu` under
  `t ↦ (t + j)/4` for `j = 0, 1, 2, 3`, each with weight `1/4`), applied to the
  phase images `Measure.map phase (muCut n B)` of the cut and `muMeasure n`
  of the full law (the second copy is complete). `V_n` is `Vid n B`,
  `kappa^(2n+4) integral_0^1 F_{B^2 mu_n^[M]} F_{B^2 mu_n} dt/t^3` with
  `F = cdf`; the integral is an interval integral `∫ t in 0..1`.
* "The actual fair packet cross energy" is `Afair n B`,
  `kappa^(2n+4) integral_0^1 F_{J^2 mu_n^[M]} F_{J^2 mu_n} dt/t^3`, the first
  term of L10432's `gCut` (the actual fair packet is `J^2`, with `J = (Ev+Od)/2`).
* `C_n` is `Ccred n B = Vid n B - Afair n B`; `I_n` is
  `Icred n B = Vid n B - kappa^4 ECut n B`; `u_n` is `uBound n`; `Rhat_n^[M]`
  is `Rhat n B = RCut n B - Ccred n B`. `g_n = I_n - C_n` is asserted for
  L10432's `gCut n B`, and the recurrence for `ECut`, `LCut`.
* `Bhat_{r,K}` is `Bhat B r K`, `What_K` is `What B K` (with `(K - j)` the
  real difference of naturals `j < K`), and `sum_{r=0}^1 sum_{j=1}^K
  E_{r+2j}^[M]` is `Ssum B K` (`j` over `Finset.Icc 1 K`).
* "Bounded above for r = 0, 1 if and only if E_n^[M] is bounded" is the
  equivalence of "for `r = 0` and `r = 1` there is a real `C` bounding
  `Bhat B r K` for every `K`" with "there is a real `C` with
  `ECut n B ≤ C` for every `n`" (each `E_n^[M]` is nonnegative, so this is
  boundedness).
* "liminf (What_K)_+ / K^(11/9) = 0" and "zero lower limit" are stated as: for
  every `ε > 0` the quantity is `< ε` for infinitely many `K` (frequently in
  `atTop`); for a nonnegative sequence this is exactly a zero lower limit
  (Mathlib's `Filter.liminf` on ℝ is not used, since it also returns 0 for a
  sequence tending to infinity), as in L10427. `(What_K)_+` is
  `max (What B K) 0`. The equivalence is asserted for every `B ≥ 2`.
* "If this condition holds for every M": the hypothesis is the zero lower
  limit of `Ssum B K / K^(11/9)` for every `B ≥ 2`. "No positive integer
  orbit diverges" is `¬ Collatz.L6001.Diverges m` for every positive `m`
  (the orbit of `m` under `collatzT` tends to infinity). "Every original
  finite source interval has finite coefficient stopping" is read as: for
  every `N` and every `m` with `N < m ≤ 2N` (the original source interval
  of the proof), the coefficient stopping time `Collatz.L6001.chi m` of L6001
  is finite, `chi m < ⊤`.
* "All canonical sources m <= M reach 1": the canonical sources are the
  integers `m ≡ 2 mod 3` (`M n = {3k+2 : k < 2^n}` over all `n`); "reach 1" is
  `∃ k, orbit m k = 1`. The conclusion is `Summable` of the positive parts
  `max (RCut n B) 0`.
* The last part, "in particular sum_n (Rhat_n^[47])_+ < 4730649", is stated
  unconditionally for the cut `47`, as L10435's bound: the series of positive
  parts `max (Rhat n 47) 0` is `Summable` and its `tsum` is below `4730649`.
-/
import Mathlib
import Collatz.Core
import Collatz.ModelsComputation.L10432_SourceCutEnergyIdentity.Statement
import Collatz.ModelsComputation.L10435_FixedCutCompleteCompanionBound.Statement
import Collatz.ModelsComputation.L6001_CoefficientStoppingDivergenceBridge.Statement

namespace Collatz.L10692

open Filter Topology MeasureTheory Collatz.L10427 Collatz.L10429 Collatz.L10430 Collatz.L10432

/-- The ideal fair split `B^2` of a measure on the phase line: the average of
its images under `t ↦ (t + j)/4`, `j = 0, 1, 2, 3`. -/
noncomputable def idealSplit (ν : Measure ℝ) : Measure ℝ :=
  (4 : ENNReal)⁻¹ • ∑ j ∈ Finset.range 4, ν.map (fun t : ℝ => (t + (j : ℝ)) / 4)

/-- `V_n`: the cross energy after the ideal fair split `B^2`,
`kappa^{2n+4} integral F_{B^2 mu_n^[M]} F_{B^2 mu_n} dt / t^3`. -/
noncomputable def Vid (n B : ℕ) : ℝ :=
  kappa ^ (2 * n + 4) *
    ∫ t in (0 : ℝ)..1,
      cdf (idealSplit (Measure.map phase (muCut n B))) t *
        cdf (idealSplit (muMeasure n)) t / t ^ 3

/-- `A_n^fair`: the actual fair packet cross energy
`kappa^{2n+4} integral F_{J^2 mu_n^[M]} F_{J^2 mu_n} dt / t^3`. -/
noncomputable def Afair (n B : ℕ) : ℝ :=
  kappa ^ (2 * n + 4) *
    ∫ t in (0 : ℝ)..1,
      stateCdf (J (J (muCut n B))) t * stateCdf (J (J (muState n))) t / t ^ 3

/-- `C_n = V_n - A_n^fair`. -/
noncomputable def Ccred (n B : ℕ) : ℝ :=
  Vid n B - Afair n B

/-- `I_n = V_n - kappa^4 E_n^[M]`. -/
noncomputable def Icred (n B : ℕ) : ℝ :=
  Vid n B - kappa ^ 4 * ECut n B

/-- `u_n = (15/2) kappa^{2n+4}`. -/
noncomputable def uBound (n : ℕ) : ℝ :=
  15 / 2 * kappa ^ (2 * n + 4)

/-- `Rhat_n^[M] = R_n^[M] - C_n`. -/
noncomputable def Rhat (n B : ℕ) : ℝ :=
  RCut n B - Ccred n B

/-- `Bhat_{r,K} = sum_{j<K} Rhat_{r+2j}^[M]`. -/
noncomputable def Bhat (B r K : ℕ) : ℝ :=
  ∑ j ∈ Finset.range K, Rhat (r + 2 * j) B

/-- `What_K = sum_{r=0}^1 sum_{j<K} (K - j) Rhat_{r+2j}^[M]`. -/
noncomputable def What (B K : ℕ) : ℝ :=
  ∑ r ∈ Finset.range 2, ∑ j ∈ Finset.range K, ((K : ℝ) - j) * Rhat (r + 2 * j) B

/-- `sum_{r=0}^1 sum_{j=1}^K E_{r+2j}^[M]`. -/
noncomputable def Ssum (B K : ℕ) : ℝ :=
  ∑ r ∈ Finset.range 2, ∑ j ∈ Finset.Icc 1 K, ECut (r + 2 * j) B

/-- The full claim: the carry-credited identity and bounds for every cut
`B ≥ 2` with the two equivalences and the conditional summability, the
conditional consequences for divergence and coefficient stopping, and the
unconditional bound for the cut `47`. -/
def statement : Prop :=
  (∀ B : ℕ, 2 ≤ B →
    (∀ n : ℕ, 0 ≤ Ccred n B ∧ 0 ≤ Icred n B ∧ Icred n B ≤ uBound n ∧
      gCut n B = Icred n B - Ccred n B ∧
      ECut (n + 2) B - ECut n B = Rhat n B + Icred n B - LCut n B) ∧
    ((∀ r : ℕ, r ≤ 1 → ∃ C : ℝ, ∀ K : ℕ, Bhat B r K ≤ C) ↔
      ∃ C : ℝ, ∀ n : ℕ, ECut n B ≤ C) ∧
    ((∀ ε : ℝ, 0 < ε → ∃ᶠ K : ℕ in atTop,
        max (What B K) 0 / (K : ℝ) ^ ((11 : ℝ) / 9) < ε) ↔
      (∀ ε : ℝ, 0 < ε → ∃ᶠ K : ℕ in atTop,
        Ssum B K / (K : ℝ) ^ ((11 : ℝ) / 9) < ε)) ∧
    ((∀ m : ℕ, m % 3 = 2 → m ≤ B → ∃ k : ℕ, orbit m k = 1) →
      Summable (fun n : ℕ => max (RCut n B) 0))) ∧
  ((∀ B : ℕ, 2 ≤ B → ∀ ε : ℝ, 0 < ε → ∃ᶠ K : ℕ in atTop,
      Ssum B K / (K : ℝ) ^ ((11 : ℝ) / 9) < ε) →
    (∀ m : ℕ, 0 < m → ¬ Collatz.L6001.Diverges m) ∧
    (∀ N m : ℕ, N < m → m ≤ 2 * N → Collatz.L6001.chi m < ⊤)) ∧
  (Summable (fun n : ℕ => max (Rhat n 47) 0) ∧
    ∑' n : ℕ, max (Rhat n 47) 0 < 4730649)

end Collatz.L10692
