/-
Collatz/ModelsComputation/L7778_RealizerHarmonicTransport/Statement.lean -- the
statement of claim L7778 (realizer harmonic transport).

Wiki claim: wiki/theory/models_computation/pair_trace/L7778_realizer_harmonic_transport.
Statement field: For integers n>=0 and positive shortcut Collatz sources set
 x_n=T^n(m), lambda_n=3^{o_n}/2^n,
 theta_n=x_n/lambda_n, h_n=lambda_n^{1/4}/theta_n and
 B_n=sum_{1<=m<2^n}h_n(m). Put a=(3/2)^{1/4}, b=2^{-1/4},
 kappa=(a+b)/2, beta=b/2 and gamma=3a/2. For q=3^j, j>=1,
 and 0<=r<q, the naturally ordered series
 D_n(r,q)=sum_{m>=1}(1_{m=r mod q}-1/q)h_n(m) converges.
 On these states define E(r,q)=(2^{-1}r mod q,q),
 O(r,q)=(2^{-1}(3r+1) mod 3q,3q), and KF=beta F(E)+gamma F(O).
 Let d_n=D_n(2,3), P_0=0 and P_{n+1}=kappa P_n+d_n.
 Then D_{n+1}(r,q)=KD_n(r,q)-(gamma/q)d_n and
 P_{n+1}=beta P_n+(K^nD_0)(2,3).
 With U(u)=sum_{k>=1}u/[k(k+u)], L(u)=1/u-U(u), and r*=r for
 r>0, r*=q for r=0, D_0(r,q)=[L(r*/q)-log q]/q.
 For V_n=2^{-n}sum_{1<=m<2^n}lambda_n(m)^{1/4}L(theta_n(m)/2^n),
 0<=B_n-V_n<=kappa^n and
 V_n=gamma P_n+(a log 3/2)n kappa^{n-1}, with the last term zero at n=0.
 On nonzero states put J(r,q)=1/r and R(r,q)=[log q+U(r/q)]/q.
 Then 0<=K^nR(r,q)<=[(log q+1)kappa^n+
 n(gamma/3)kappa^{n-1}log 3]/q, and
 (K^nJ)(2,3)=sum_{1<=m<3*2^n, m=2 mod 3}h_n(m).
 Also W(r,q)=r^{-5/4}+7q^{-5/4} satisfies KW<=W.
 Conditional on L6000, sup_n(K^nD_0)(2,3)<infinity implies L529.
 Neither this root bound nor a bound for K^nJ is asserted.

Rendering notes:

* `T` is the corpus shortcut map `collatzT`; sources are `m : ℕ` (positive
  where used). `o_n(m)` is `oddCount n m`, the number of odd points among
  `T^t(m)`, `t < n`; `x_n`, `λ_n`, `θ_n` and `h_n` are `collatzT^[n] m`,
  `lam`, `theta`, `hh`, with real powers `λ^(1/4)`. At the source `m = 0`
  the real division by zero makes `hh n 0 = 0`; no sum below includes
  `m = 0`, since every sum runs over `m ≥ 1`. `B_n` is `BB n`.
* The constants are `a`, `b`, `kappa`, `beta`, `gamma` as real powers
  (`b = 2^(-1/4)`).
* A state is a pair `(r, q) : ℕ × ℕ` with `q = 3^j`, `j ≥ 1`, and
  `r < q`. The mask `1_{m ≡ r (q)}` is `m % q = r` (for `r < q`).
  The series `D_n(r, q)` in its natural order is the limit of the partial
  sums `partD n r q M` (`m ∈ [1, M]`) as `M → ∞`: the first conjunct
  states that the limit exists, and `DD n r q` is that limit
  (`limUnder`).
* `2^{-1} mod q` is `(q + 1) / 2`, the inverse of `2` modulo the odd `q`
  (and `(3q + 1) / 2` modulo `3q`). `E` and `O` are `stE` and `stO`,
  `K` is `Kop` on functions `ℕ × ℕ → ℝ`; `K^n` is `Kop^[n]`, and `D_0`
  is the function `(r, q) ↦ DD 0 r q`. `P` is `PP`, `d_n = DD n 2 3`.
  The recursion `D_{n+1} = K D_n - (γ/q) d_n` is stated at every state and
  every `n ≥ 0`.
* `U` is the real series `∑' k, u / ((k + 1) * ((k + 1) + u))` (the index
  `k ≥ 1` shifted), `L u = 1/u - U u`; `r*` is `rstar`; `V_n` is `VV n`.
  The term `n κ^{n-1}` is `n * kappa^(n - 1)`, zero at `n = 0`.
* `J`, `R`, `W` are the functions `Jfun`, `Rfun`, `Wfun` on `ℕ × ℕ`; the
  bounds on `K^n R` and the inequality `K W ≤ W` are asserted at the
  nonzero states `1 ≤ r < q = 3^j`, `j ≥ 1`, the states on which the
  statement defines `J` and `R` (and where `r^{-5/4}` is defined). The
  identity for `(K^n J)(2, 3)` sums over `1 ≤ m < 3 * 2^n` with
  `m % 3 = 2`.
* "Conditional on L6000, `sup_n (K^n D_0)(2,3) < ∞` implies L529": the
  hypothesis `L6000.statement` is the L6000 statement, the supremum bound
  is `BddAbove` of the sequence `n ↦ (K^n D_0)(2,3)`, and the conclusion
  is `L529.statement`. The closing sentence, that no root bound or bound
  for `K^n J` is asserted, adds no assertion.
-/
import Mathlib
import Collatz.Core
import Collatz.ModelsComputation.L6000_FinitePrefixReciprocalBound.Statement
import Collatz.SpinePotential.L529_NoDivergentOrbit.Statement

namespace Collatz.L7778

open Finset Filter Topology

/-- `o_n(m)`: the number of odd points among `T^t(m)`, `t < n`. -/
def oddCount (n m : ℕ) : ℕ :=
  ((range n).filter (fun t => collatzT^[t] m % 2 = 1)).card

/-- `λ_n(m) = 3^{o_n(m)} / 2^n`. -/
noncomputable def lam (n m : ℕ) : ℝ := (3 : ℝ) ^ oddCount n m / 2 ^ n

/-- `θ_n(m) = x_n(m) / λ_n(m)`. -/
noncomputable def theta (n m : ℕ) : ℝ := (collatzT^[n] m : ℝ) / lam n m

/-- `h_n(m) = λ_n(m)^{1/4} / θ_n(m)`. -/
noncomputable def hh (n m : ℕ) : ℝ := lam n m ^ ((1 : ℝ) / 4) / theta n m

/-- `B_n = ∑_{1 ≤ m < 2^n} h_n(m)`. -/
noncomputable def BB (n : ℕ) : ℝ := ∑ m ∈ Ico 1 (2 ^ n), hh n m

/-- `a = (3/2)^{1/4}`. -/
noncomputable def a : ℝ := (3 / 2 : ℝ) ^ ((1 : ℝ) / 4)

/-- `b = 2^{-1/4}`. -/
noncomputable def b : ℝ := (2 : ℝ) ^ (-(1 : ℝ) / 4)

/-- `κ = (a + b) / 2`. -/
noncomputable def kappa : ℝ := (a + b) / 2

/-- `β = b / 2`. -/
noncomputable def beta : ℝ := b / 2

/-- `γ = 3a / 2`. -/
noncomputable def gamma : ℝ := 3 * a / 2

/-- The partial sum `∑_{1 ≤ m ≤ M} (1_{m ≡ r (q)} - 1/q) h_n(m)`. -/
noncomputable def partD (n r q M : ℕ) : ℝ :=
  ∑ m ∈ Icc 1 M, ((if m % q = r then (1 : ℝ) else 0) - 1 / (q : ℝ)) * hh n m

/-- `D_n(r, q)`: the limit of the naturally ordered partial sums. -/
noncomputable def DD (n r q : ℕ) : ℝ := limUnder atTop (partD n r q)

/-- `E(r, q) = (2^{-1} r mod q, q)`, with `2^{-1} = (q + 1) / 2` mod odd `q`. -/
def stE (s : ℕ × ℕ) : ℕ × ℕ := ((s.1 * ((s.2 + 1) / 2)) % s.2, s.2)

/-- `O(r, q) = (2^{-1} (3 r + 1) mod 3q, 3q)`, with
`2^{-1} = (3q + 1) / 2` mod `3q`. -/
def stO (s : ℕ × ℕ) : ℕ × ℕ :=
  (((3 * s.1 + 1) * ((3 * s.2 + 1) / 2)) % (3 * s.2), 3 * s.2)

/-- `K F = β F ∘ E + γ F ∘ O`. -/
noncomputable def Kop (F : ℕ × ℕ → ℝ) : ℕ × ℕ → ℝ :=
  fun s => beta * F (stE s) + gamma * F (stO s)

/-- `P_0 = 0`, `P_{n+1} = κ P_n + d_n` with `d_n = D_n(2, 3)`. -/
noncomputable def PP : ℕ → ℝ
  | 0 => 0
  | n + 1 => kappa * PP n + DD n 2 3

/-- `U(u) = ∑_{k ≥ 1} u / [k (k + u)]`, with `k` shifted to `k + 1`. -/
noncomputable def UU (u : ℝ) : ℝ :=
  ∑' k : ℕ, u / (((k : ℝ) + 1) * (((k : ℝ) + 1) + u))

/-- `L(u) = 1/u - U(u)`. -/
noncomputable def LL (u : ℝ) : ℝ := 1 / u - UU u

/-- `r* = r` for `r > 0`, `r* = q` for `r = 0`. -/
def rstar (r q : ℕ) : ℕ := if r = 0 then q else r

/-- `V_n = 2^{-n} ∑_{1 ≤ m < 2^n} λ_n(m)^{1/4} L(θ_n(m) / 2^n)`. -/
noncomputable def VV (n : ℕ) : ℝ :=
  (1 / (2 : ℝ) ^ n) * ∑ m ∈ Ico 1 (2 ^ n), lam n m ^ ((1 : ℝ) / 4) * LL (theta n m / 2 ^ n)

/-- `J(r, q) = 1/r`. -/
noncomputable def Jfun (s : ℕ × ℕ) : ℝ := 1 / (s.1 : ℝ)

/-- `R(r, q) = [log q + U(r/q)] / q`. -/
noncomputable def Rfun (s : ℕ × ℕ) : ℝ :=
  (Real.log s.2 + UU ((s.1 : ℝ) / s.2)) / s.2

/-- `W(r, q) = r^{-5/4} + 7 q^{-5/4}`. -/
noncomputable def Wfun (s : ℕ × ℕ) : ℝ :=
  (s.1 : ℝ) ^ (-(5 : ℝ) / 4) + 7 * (s.2 : ℝ) ^ (-(5 : ℝ) / 4)

/-- The full claim: convergence of `D_n`, the exact hierarchy and its
feedback recursion, the harmonic finite part of `D_0`, the bounds and
formula for `V_n`, the regular part and the original-integer pole, the
higher-pole supersolution, and the conditional implication to L529. -/
def statement : Prop :=
  (∀ n j r : ℕ, 1 ≤ j → r < 3 ^ j → ∃ l : ℝ, Tendsto (partD n r (3 ^ j)) atTop (𝓝 l)) ∧
  (∀ n j r : ℕ, 1 ≤ j → r < 3 ^ j →
    DD (n + 1) r (3 ^ j) =
      Kop (fun s => DD n s.1 s.2) (r, 3 ^ j) - gamma / (3 : ℝ) ^ j * DD n 2 3) ∧
  (∀ n : ℕ, PP (n + 1) = beta * PP n + Kop^[n] (fun s => DD 0 s.1 s.2) (2, 3)) ∧
  (∀ j r : ℕ, 1 ≤ j → r < 3 ^ j →
    DD 0 r (3 ^ j) =
      (LL ((rstar r (3 ^ j) : ℝ) / (3 : ℝ) ^ j) - Real.log ((3 : ℝ) ^ j)) / (3 : ℝ) ^ j) ∧
  (∀ n : ℕ, 0 ≤ BB n - VV n ∧ BB n - VV n ≤ kappa ^ n) ∧
  (∀ n : ℕ, VV n = gamma * PP n + (a * Real.log 3 / 2) * ((n : ℝ) * kappa ^ (n - 1))) ∧
  (∀ n j r : ℕ, 1 ≤ j → 1 ≤ r → r < 3 ^ j →
    0 ≤ Kop^[n] Rfun (r, 3 ^ j) ∧
    Kop^[n] Rfun (r, 3 ^ j) ≤
      ((Real.log ((3 : ℝ) ^ j) + 1) * kappa ^ n +
        n * (gamma / 3) * kappa ^ (n - 1) * Real.log 3) / (3 : ℝ) ^ j) ∧
  (∀ n : ℕ, Kop^[n] Jfun (2, 3) =
    ∑ m ∈ (Ico 1 (3 * 2 ^ n)).filter (fun m => m % 3 = 2), hh n m) ∧
  (∀ j r : ℕ, 1 ≤ j → 1 ≤ r → r < 3 ^ j → Kop Wfun (r, 3 ^ j) ≤ Wfun (r, 3 ^ j)) ∧
  (Collatz.L6000.statement →
    BddAbove (Set.range fun n => Kop^[n] (fun s => DD 0 s.1 s.2) (2, 3)) →
    Collatz.L529.statement)

end Collatz.L7778
