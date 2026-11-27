/-
Collatz/ModelsComputation/L10430_QuadraticBlockTransport/Statement.lean --
the statement of claim L10430 (quadratic block transport).

Wiki claim: wiki/theory/models_computation/pair_trace/L10430_quadratic_block_transport.
Statement field: Use L10429. The state of m in M_n is z_n(m)=(x_n(m),3^{o_n(m)+1}),
and its phase r/q is t_n(m). Regard mu_n as the measure
sum_{m in M_n}mu_n(m)delta_{z_n(m)} on states, whose phase image is
L10429's mu_n, and for a signed measure nu on states let F_nu(t) be
the nu-mass of the states whose phase lies in (0,t]. Let
Ev(r,q)=((r+q*(r mod 2))/2,q) and Od(r,q)=((3r+1+3q*(1-(r mod 2)))/2,3q)
act on measures by pushforward, and let J=(Ev+Od)/2,
J_p=(Ev+c*Od)/(1+c), c=3^{1/4}, eta_n=(J_p^2-J^2)mu_n,
H_n=F_{J^2 mu_n}, V_n=F_eta_n and
Gamma_n=kappa^{2n+4} integral_0^1 (2H_n V_n+V_n^2)dt/t^3.
Then E_{n+2}<=kappa^4 E_n+Gamma_n+(15/2)kappa^{2n+4}.
If D_old is the depth-(n+2) pair sum of precisely the original M_n,
with its actual later weights and centers, then
0<=D_{n+2}-D_old<=(16/9)kappa^{2n+4}.
Consequently either D_old<=D_n+e_n, or
Gamma_n<=[1-kappa^4+a/(n+1)]E_n+e_n with 0<=a<4/9,
implies L529 when sum_n (e_n)_+ is finite. Neither premise is asserted.

Rendering notes:

* Everything of L10429 is imported as vocabulary: `M n`, `muWt`,
  `muMeasure`, `tn`, `kappa`, `E`, `D`, `wt`, together with the orbit
  data of L10427 (`orbit`, `oddCount`, `theta`). Each part below is
  asserted for every `n : ℕ`.
* A state is a pair `(r, q) : ℕ × ℕ`; `stateOf n m` is
  `z_n(m) = (x_n(m), 3^(o_n(m)+1))` and `phase` is `r / q` as a real.
  `muState n` is the finite sum of Dirac masses on states with
  weights `ENNReal.ofReal (muWt n m)`. "Whose phase image is L10429's
  mu_n" is asserted: the Mathlib pushforward of `muState n` by `phase`
  equals `muMeasure n`.
* `Ev`, `Od` are the stated maps with natural-number arithmetic (the
  divisions by 2 are exact on the states met, where `q` is a power of
  3); `1 - (r mod 2)` is a truncated natural subtraction of a value at
  most 1. They act on measures by `Measure.map` (every map on
  `ℕ × ℕ` is measurable). `J` and `Jp` are the stated combinations,
  `Jp` with weights `1/(1+c)` and `c/(1+c)` and `c = 3^{1/4}` (`cc`);
  `J^2`, `J_p^2` are the compositions `J ∘ J`, `Jp ∘ Jp`.
* A signed measure on states is not built: `J_p^2 mu_n` and `J^2 mu_n`
  are finite positive measures, `F_nu` of a positive measure is
  `stateCdf nu t = nu {z | phase z ∈ (0,t]}` (real part), `H n` is
  `F_{J^2 mu_n}`, and `V n = F_{eta_n}` is the difference of the two
  masses, which is `F` of the signed measure `(J_p^2 - J^2) mu_n`.
  `Gamma n` is the interval integral over `[0,1]` as in L10429.
* `D_old` is `Dold n`: the double sum of
  `w_{n+2}(m) w_{n+2}(l) / max(theta_{n+2}(m), theta_{n+2}(l))^2` over
  `m, l ∈ M n ⊆ M (n+2)`, that is the pair sum of `D (n+2)` restricted
  to the original sources.
* "Consequently either ... or ..., implies L529": for every real
  sequence `e` whose positive part `max (e n) 0` is summable and every
  real `a` with `0 ≤ a < 4/9`, if for every `n` at least one of the two
  premises holds at `n`, then `Collatz.L529.statement` holds. This is
  the pointwise-alternative reading; it contains both the reading
  "premise 1 for every `n`" and "premise 2 for every `n`" as special
  cases, so it is at least as strong as either. "Neither premise is
  asserted" is respected: they are antecedents. `(1 - kappa^4 +
  a/(n+1))` is the literal bracket.
-/
import Mathlib
import Collatz.Core
import Collatz.ModelsComputation.L10429_OrderedPairEnergy.Statement
import Collatz.SpinePotential.L529_NoDivergentOrbit.Statement

namespace Collatz.L10430

open Filter Topology MeasureTheory Collatz.L10427 Collatz.L10429

/-- `z_n(m) = (x_n(m), 3^{o_n(m)+1})`. -/
def stateOf (n m : ℕ) : ℕ × ℕ :=
  (orbit m n, 3 ^ (oddCount m n + 1))

/-- The phase `r / q` of a state `(r, q)`. -/
noncomputable def phase (z : ℕ × ℕ) : ℝ :=
  (z.1 : ℝ) / z.2

/-- `mu_n` as a measure on states, `sum_{m in M_n} mu_n(m) delta_{z_n(m)}`. -/
noncomputable def muState (n : ℕ) : Measure (ℕ × ℕ) :=
  ∑ m ∈ M n, ENNReal.ofReal (muWt n m) • Measure.dirac (stateOf n m)

/-- `Ev(r,q) = ((r + q (r mod 2)) / 2, q)`. -/
def Ev (z : ℕ × ℕ) : ℕ × ℕ :=
  ((z.1 + z.2 * (z.1 % 2)) / 2, z.2)

/-- `Od(r,q) = ((3r + 1 + 3q (1 - (r mod 2))) / 2, 3q)`. -/
def Od (z : ℕ × ℕ) : ℕ × ℕ :=
  ((3 * z.1 + 1 + 3 * z.2 * (1 - z.1 % 2)) / 2, 3 * z.2)

/-- `c = 3^{1/4}`. -/
noncomputable def cc : ℝ :=
  (3 : ℝ) ^ ((1 : ℝ) / 4)

/-- `J = (Ev + Od) / 2` on measures by pushforward. -/
noncomputable def J (ν : Measure (ℕ × ℕ)) : Measure (ℕ × ℕ) :=
  (2 : ENNReal)⁻¹ • (ν.map Ev + ν.map Od)

/-- `J_p = (Ev + c Od) / (1 + c)` on measures by pushforward. -/
noncomputable def Jp (ν : Measure (ℕ × ℕ)) : Measure (ℕ × ℕ) :=
  ENNReal.ofReal (1 / (1 + cc)) • (ν.map Ev + ENNReal.ofReal cc • ν.map Od)

/-- `F_nu(t)` for a measure `nu` on states: the mass of the states whose
phase lies in `(0, t]`. -/
noncomputable def stateCdf (ν : Measure (ℕ × ℕ)) (t : ℝ) : ℝ :=
  (ν (phase ⁻¹' Set.Ioc 0 t)).toReal

/-- `H_n = F_{J^2 mu_n}`. -/
noncomputable def Hn (n : ℕ) (t : ℝ) : ℝ :=
  stateCdf (J (J (muState n))) t

/-- `V_n = F_{eta_n}` with `eta_n = (J_p^2 - J^2) mu_n`. -/
noncomputable def Vn (n : ℕ) (t : ℝ) : ℝ :=
  stateCdf (Jp (Jp (muState n))) t - stateCdf (J (J (muState n))) t

/-- `Gamma_n = kappa^{2n+4} integral_0^1 (2 H_n V_n + V_n^2) dt / t^3`. -/
noncomputable def Gam (n : ℕ) : ℝ :=
  kappa ^ (2 * n + 4) * ∫ t in (0 : ℝ)..1, (2 * Hn n t * Vn n t + Vn n t ^ 2) / t ^ 3

/-- `D_old`: the depth-`(n+2)` pair sum over exactly the original `M_n`. -/
noncomputable def Dold (n : ℕ) : ℝ :=
  ∑ m ∈ M n, ∑ l ∈ M n,
    wt m (n + 2) * wt l (n + 2) / (max (theta m (n + 2)) (theta l (n + 2))) ^ 2

/-- The full claim: for every `n` the phase image of the state measure,
the quadratic recurrence and the old-pair bounds, and the conditional
consequence for L529. -/
def statement : Prop :=
  (∀ n : ℕ,
    Measure.map phase (muState n) = muMeasure n ∧
    E (n + 2) ≤ kappa ^ 4 * E n + Gam n + 15 / 2 * kappa ^ (2 * n + 4) ∧
    0 ≤ D (n + 2) - Dold n ∧ D (n + 2) - Dold n ≤ 16 / 9 * kappa ^ (2 * n + 4)) ∧
  ∀ (e : ℕ → ℝ) (a : ℝ), Summable (fun n => max (e n) 0) → 0 ≤ a → a < 4 / 9 →
    (∀ n : ℕ, Dold n ≤ D n + e n ∨
      Gam n ≤ (1 - kappa ^ 4 + a / (n + 1)) * E n + e n) →
    Collatz.L529.statement

end Collatz.L10430
