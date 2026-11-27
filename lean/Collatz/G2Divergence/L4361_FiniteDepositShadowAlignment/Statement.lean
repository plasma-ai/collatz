/-
Collatz/G2Divergence/L4361_FiniteDepositShadowAlignment/Statement.lean -- the
statement of claim L4361 (finite-deposit shadow and uniform late alignment).

Wiki claim: wiki/theory/g2_divergence/L4361_finite_deposit_shadow_alignment.
Statement field: Use the positive shortcut Collatz normalization of L4358: z_t=x_t+1,
2^t z_t=3^O(t) z_0+E_t, c_t=E_t/3^O(t), Q_t=log_3(1+c_t),
a_t=floor(log_3((3^O(t)+E_t)/2^t)), and O'_t=O(t)-a_t.
Assume c_t increases to a finite c_infinity. Set rho=log_3 2,
xi=z_0+c_infinity, beta=log_3(1+c_infinity),
R=xi/(1+c_infinity)>1, Obar_t=ceil(t rho-beta),
ybar_t=xi*3^Obar_t/2^t and ubar_t=floor(ybar_t).
Then R<=ybar_t<3R. With f_t=3^O(t)2^(-t)(c_infinity-c_t),
z_t/3^a_t=xi*3^O'_t/2^t-f_t/3^a_t and f_t/3^a_t -> 0.
The set where (O'_t,u_t)!=(Obar_t,ubar_t) has natural density zero.
For every K with delta=beta-Q_K<1, every t>=K and s>0 obey
s rho-delta-1 < O'_(t+s)-O'_t < s rho+1.
Consequently every finite bank of starts at least K has count spread
at most two for every shift length, alignment factors in {1,3,9},
and aligned defect entries of absolute value at most 27.
Neither eventual equality with the shadow nor a selected-height bound
is asserted.

Rendering notes:

* The orbit is the shortcut map `collatzT` iterated from a positive
  integer `x0 ≥ 1` ("positive shortcut Collatz"); `x_t = orbit x0 t`,
  `z_t = z x0 t`, `epsilon_t = x_t mod 2 = eps x0 t`, and
  `O(t) = sum_(j<t) epsilon_j = oddCount x0 t`, as in L4358.
* `E_t` is `deposit x0 t`, defined in ℤ by the displayed identity
  `E_t = 2^t z_t - 3^O(t) z_0`; `c_t`, `Q_t`, `w_t = (3^O(t)+E_t)/2^t`
  and `a_t` are the real/integer quantities of the statement (`logb 3`
  is `log_3`, `⌊·⌋` and `⌈·⌉` are `Int.floor` and `Int.ceil`).
* `u_t` is L4358's quotient `u_t = (z_t - r_t)/M_t` with `M_t = 3^a_t`
  and `r_t = E_t 2^(-t) mod M_t in [0, M_t)`: `M_t` is the natural
  number `3 ^ (a_t).toNat` (L4358 shows `a_t ≥ 0`, which the proof
  re-proves, so `toNat` loses nothing), `r_t` is the value in
  `[0, M_t)` of `E_t * (2^t)⁻¹` in `ZMod M_t`, and `u_t` is the real
  quotient `(z_t - r_t)/M_t` (no rounding is built in).
* L4358's transport `2u_(t+1) = 3^e_t u_t + d_t` with
  `e_t = epsilon_t + a_t - a_(t+1)` defines `e x0 t : ℤ` and
  `d x0 t = 2 u_(t+1) - 3^e_t u_t` (real, `3^e_t` an integer power).
* "Assume c_t increases to a finite c_infinity" is the hypothesis
  `Tendsto c atTop (𝓝 cInf)`; that `c_t` is nondecreasing is proved,
  not assumed. `3^Obar_t`, `3^O'_t` and `3^a_t` are integer powers of
  the real 3, `2^(-t)` is division by `2^t`.
* "R = xi/(1+c_infinity) > 1" is asserted as the first conjunct.
* "Natural density zero" is: the proportion of `t < N` in the set
  tends to 0 as `N → ∞`. The pair inequality is
  `O'_t ≠ Obar_t ∨ u_t ≠ ubar_t`.
* "For every K with delta < 1, every t ≥ K and s > 0" quantifies over
  natural `K, t, s` with `delta = beta - Q_K`.
* The bank clause: a bank is a nonempty `Finset ℕ` of starts `≥ K`
  (an empty bank has no counts); the count of a start `t` at shift
  length `s` is `count x0 t s = sum_(j<s) e_(t+j)` (the normalized
  count of L4358). "Count spread at most two" is that any two counts
  of the bank at the same `s` differ by at most 2; the alignment
  factor of `t` is `3^(Omega_s - count_t)` with `Omega_s` the
  maximum count of the bank at `s` (maximum-clock alignment, as in
  the proof); "aligned defect entries" are an alignment factor times
  a transport digit `d_j`, bounded by 27 for every factor of the bank
  and every index `j`, which covers every cut of every shift.
* "Neither eventual equality with the shadow nor a selected-height
  bound is asserted" adds nothing to `statement`.
-/
import Mathlib
import Collatz.Core

namespace Collatz.L4361

open Filter Topology

/-- The shortcut orbit `x_t = T^t(x_0)`. -/
def orbit (x0 t : ℕ) : ℕ := collatzT^[t] x0

/-- `z_t = x_t + 1`. -/
def z (x0 t : ℕ) : ℕ := orbit x0 t + 1

/-- The parity bit `epsilon_t = x_t mod 2`. -/
def eps (x0 t : ℕ) : ℕ := orbit x0 t % 2

/-- `O(t) = sum_(j<t) epsilon_j`. -/
def oddCount (x0 t : ℕ) : ℕ := ∑ j ∈ Finset.range t, eps x0 j

/-- The affine deposit `E_t`, from `2^t z_t = 3^O(t) z_0 + E_t`. -/
def deposit (x0 t : ℕ) : ℤ := 2 ^ t * (z x0 t : ℤ) - 3 ^ oddCount x0 t * (z x0 0 : ℤ)

/-- `c_t = E_t / 3^O(t)`. -/
noncomputable def c (x0 t : ℕ) : ℝ := (deposit x0 t : ℝ) / 3 ^ oddCount x0 t

/-- `Q_t = log_3 (1 + c_t)`. -/
noncomputable def Q (x0 t : ℕ) : ℝ := Real.logb 3 (1 + c x0 t)

/-- The weight `w_t = (3^O(t) + E_t) / 2^t`. -/
noncomputable def w (x0 t : ℕ) : ℝ := ((3 : ℝ) ^ oddCount x0 t + deposit x0 t) / 2 ^ t

/-- `a_t = floor(log_3 w_t)`. -/
noncomputable def a (x0 t : ℕ) : ℤ := ⌊Real.logb 3 (w x0 t)⌋

/-- `O'_t = O(t) - a_t`. -/
noncomputable def O' (x0 t : ℕ) : ℤ := oddCount x0 t - a x0 t

/-- L4358's modulus `M_t = 3^a_t`. -/
noncomputable def M (x0 t : ℕ) : ℕ := 3 ^ (a x0 t).toNat

/-- L4358's residue `r_t = E_t 2^(-t) mod M_t` in `[0, M_t)`. -/
noncomputable def r (x0 t : ℕ) : ℕ :=
  (((deposit x0 t : ℤ) : ZMod (M x0 t)) * ((2 : ZMod (M x0 t)) ^ t)⁻¹).val

/-- L4358's quotient `u_t = (z_t - r_t) / M_t`. -/
noncomputable def u (x0 t : ℕ) : ℝ := ((z x0 t : ℝ) - r x0 t) / M x0 t

/-- L4358's exponent `e_t = epsilon_t + a_t - a_(t+1)`. -/
noncomputable def e (x0 t : ℕ) : ℤ := eps x0 t + a x0 t - a x0 (t + 1)

/-- L4358's digit `d_t`, from `2 u_(t+1) = 3^e_t u_t + d_t`. -/
noncomputable def d (x0 t : ℕ) : ℝ := 2 * u x0 (t + 1) - (3 : ℝ) ^ e x0 t * u x0 t

/-- The normalized count of start `t` at shift length `s`:
`sum_(j<s) e_(t+j)`. -/
noncomputable def count (x0 t s : ℕ) : ℤ := ∑ j ∈ Finset.range s, e x0 (t + j)

/-- `rho = log_3 2`. -/
noncomputable def rho : ℝ := Real.logb 3 2

/-- `xi = z_0 + c_infinity`. -/
noncomputable def xi (x0 : ℕ) (cInf : ℝ) : ℝ := (z x0 0 : ℝ) + cInf

/-- `beta = log_3 (1 + c_infinity)`. -/
noncomputable def beta (cInf : ℝ) : ℝ := Real.logb 3 (1 + cInf)

/-- `R = xi / (1 + c_infinity)`. -/
noncomputable def R (x0 : ℕ) (cInf : ℝ) : ℝ := xi x0 cInf / (1 + cInf)

/-- `Obar_t = ceil(t rho - beta)`. -/
noncomputable def Obar (cInf : ℝ) (t : ℕ) : ℤ := ⌈(t : ℝ) * rho - beta cInf⌉

/-- `ybar_t = xi 3^Obar_t / 2^t`. -/
noncomputable def ybar (x0 : ℕ) (cInf : ℝ) (t : ℕ) : ℝ :=
  xi x0 cInf * (3 : ℝ) ^ Obar cInf t / 2 ^ t

/-- `ubar_t = floor(ybar_t)`. -/
noncomputable def ubar (x0 : ℕ) (cInf : ℝ) (t : ℕ) : ℤ := ⌊ybar x0 cInf t⌋

/-- `f_t = 3^O(t) 2^(-t) (c_infinity - c_t)`. -/
noncomputable def f (x0 : ℕ) (cInf : ℝ) (t : ℕ) : ℝ :=
  (3 : ℝ) ^ oddCount x0 t / 2 ^ t * (cInf - c x0 t)

/-- The full claim: for every positive start whose deposits `c_t`
converge to a finite `c_infinity`, the shadow bracket, the shadow
identity with vanishing error, the density-zero event set, the late
increment window, and the bank alignment consequences. -/
def statement : Prop :=
  ∀ x0 : ℕ, 1 ≤ x0 → ∀ cInf : ℝ, Tendsto (c x0) atTop (𝓝 cInf) →
    1 < R x0 cInf ∧
    (∀ t : ℕ, R x0 cInf ≤ ybar x0 cInf t ∧ ybar x0 cInf t < 3 * R x0 cInf) ∧
    (∀ t : ℕ, (z x0 t : ℝ) / (3 : ℝ) ^ a x0 t =
      xi x0 cInf * (3 : ℝ) ^ O' x0 t / 2 ^ t - f x0 cInf t / (3 : ℝ) ^ a x0 t) ∧
    Tendsto (fun t => f x0 cInf t / (3 : ℝ) ^ a x0 t) atTop (𝓝 0) ∧
    Tendsto (fun N : ℕ =>
      (((Finset.range N).filter (fun t =>
        O' x0 t ≠ Obar cInf t ∨ u x0 t ≠ (ubar x0 cInf t : ℝ))).card : ℝ) / N)
      atTop (𝓝 0) ∧
    (∀ K : ℕ, beta cInf - Q x0 K < 1 → ∀ t : ℕ, K ≤ t → ∀ s : ℕ, 0 < s →
      (s : ℝ) * rho - (beta cInf - Q x0 K) - 1 < ((O' x0 (t + s) - O' x0 t : ℤ) : ℝ) ∧
      ((O' x0 (t + s) - O' x0 t : ℤ) : ℝ) < (s : ℝ) * rho + 1) ∧
    (∀ K : ℕ, beta cInf - Q x0 K < 1 → ∀ B : Finset ℕ, ∀ hB : B.Nonempty,
      (∀ t ∈ B, K ≤ t) → ∀ s : ℕ,
      (∀ t ∈ B, ∀ t' ∈ B, count x0 t s - count x0 t' s ≤ 2) ∧
      (∀ t ∈ B, (3 : ℝ) ^ (B.sup' hB (fun t' => count x0 t' s) - count x0 t s) ∈
        ({1, 3, 9} : Set ℝ)) ∧
      (∀ t ∈ B, ∀ j : ℕ,
        |(3 : ℝ) ^ (B.sup' hB (fun t' => count x0 t' s) - count x0 t s) * d x0 j| ≤ 27))

end Collatz.L4361
