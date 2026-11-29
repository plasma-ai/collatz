/-
Collatz/SpinePotential/L11962_FourierAbsoluteNormObstructions/Statement.lean
-- the statement of claim L11962 (Fourier absolute-norm obstructions).

Wiki claim: wiki/theory/spine_potential/L11962_fourier_absolute_norm_obstructions.
Statement field: Fix q>0, z=3^q, a=(1+z)/2, p=z/(1+z), and
f_n(x)=z^o_n(x)/a^n on Z/(2^n), with mean one. Let
phi_n(k)=2^(-n)sum_x f_n(x)exp(-2 pi i kx/2^n).
Then phi_n(k)=(1-p)phi_(n-1)(k)+p exp(2 pi i k3^(-1)/2^n)
phi_(n-1)(k3^(-1)), with inverses and frequencies at the indicated moduli.
For every fixed block length b, the supremum over n and primitive k
of this b-step operator's infinity norm is one; no uniform contraction
factor below one acts on arbitrary incoming coefficient vectors.
For any fixed finite positive probability h with an atom of mass w,
write H_n(k)=sum_x h(x)exp(2 pi i kx/2^n). Then
sum_k |phi_n(k)H_n(k)| >= w(2z/(1+z))^n.
Multiplication by kappa^n=(a/2^q)^n makes this lower bound
w(3/2)^(qn), which diverges. These norm statements do not refute FF.

Rendering notes:

* `q` is a real number with `0 < q`; `z`, `a`, `p` are written out
  (`3 ^ q`, `(1 + 3 ^ q) / 2`, `pWt q = 3 ^ q / (1 + 3 ^ q)`), the
  powers `3 ^ q`, `2 ^ q` and `(3/2) ^ (q n)` being real powers.
* `o_n(x)` is `oddCount n x`: the number of odd entries among
  `x, T x, ..., T^(n-1) x` for the shortcut map `stepT`
  (`T x = x / 2` for even `x`, `(3 x + 1) / 2` for odd `x`, on ℤ; on
  naturals this is `collatzT`, and `oddCount n x = oddSteps x n`). It
  depends only on `x` mod `2^n`, so `kernelF q n` is a function on
  `Z/(2^n)`, written as a 2^n-periodic function on ℤ. "With mean one"
  is the conjunct `∑ x < 2^n, f_n(x) = 2^n`.
* Frequencies `k` are integers (`phi q n` is `2^n`-periodic in `k`), the
  sum defining `phi q n k` runs over the representatives `0 ≤ x < 2^n`,
  and `exp(2 pi i t)` is `eFun t`.
* The recurrence is stated for `n ≥ 1`, every integer `k`, every inverse
  `c` of 3 modulo `2^n` (used in the phase) and every inverse `d` of 3
  modulo `2^(n-1)` (used as the frequency of `phi_(n-1)`); the claim
  quantifies over all such inverses.
* The "b-step operator" is `blockOp q b n`, the composition of `b`
  one-step operators `stepOp q m` (levels `n, n-1, ..., n-b+1`), with
  the inverse of 3 modulo `2^m` taken as `inv3 m`. It maps a
  `2^(n-b)`-periodic incoming vector (a vector on `Z/(2^(n-b))`) to the
  coefficients at level `n`; `blockOp q b n (phi q (n-b)) = phi q n` is
  stated. Its infinity norm at the row of frequency `k` is `rowNorm`, the
  supremum of `|(blockOp ψ)(k)|` over incoming vectors of sup norm at
  most one; "primitive k" is `IsCoprime k (2^n)`. The block length `b` is
  a positive integer, and the supremum over `n ≥ b` and primitive `k` being one is
  `IsLUB _ 1`. "No uniform contraction factor below one" is the
  negation of the existence of `lam < 1` with
  `|(blockOp ψ)(k)| ≤ lam * M` for all primitive `k`, all `n ≥ b` and
  all incoming `ψ` bounded by `M`.
* The atomic law `h` is a finitely supported nonnegative function on ℤ
  of total mass one; the atom is `h x0 = w` with `0 < w`.
  `H_n(k)` is `Hfun h n k`; `sum_k` runs over `0 ≤ k < 2^n`. The lower
  bound is stated for every `n`. `kappa^n * sum_k |phi_n(k) H_n(k)|` is
  bounded below by `w * (3/2)^(q*n)`, and that lower bound tends to
  infinity.
* The closing sentence "These norm statements do not refute FF" is a
  comment on the research program (FF is not defined in the claim) and
  has no mathematical content to render.
-/
import Mathlib

namespace Collatz.L11962

/-- The shortcut map on ℤ: `x / 2` for even `x`, `(3 x + 1) / 2` for
odd `x`. -/
def stepT (x : ℤ) : ℤ :=
  if x % 2 = 0 then x / 2 else (3 * x + 1) / 2

/-- `o_n(x)`: the number of odd entries among the first `n` entries
`x, T x, ..., T^(n-1) x` of the shortcut orbit. -/
def oddCount : ℕ → ℤ → ℕ
  | 0, _ => 0
  | n + 1, x => (if x % 2 = 0 then 0 else 1) + oddCount n (stepT x)

/-- `f_n(x) = z^(o_n(x)) / a^n` with `z = 3^q`, `a = (1 + z) / 2`. -/
noncomputable def kernelF (q : ℝ) (n : ℕ) (x : ℤ) : ℝ :=
  ((3 : ℝ) ^ q) ^ oddCount n x / ((1 + (3 : ℝ) ^ q) / 2) ^ n

/-- `p = z / (1 + z)`. -/
noncomputable def pWt (q : ℝ) : ℝ :=
  (3 : ℝ) ^ q / (1 + (3 : ℝ) ^ q)

/-- `exp(2 pi i t)`. -/
noncomputable def eFun (t : ℝ) : ℂ :=
  Complex.exp (2 * Real.pi * Complex.I * t)

/-- `phi_n(k) = 2^(-n) sum_x f_n(x) exp(-2 pi i k x / 2^n)`. -/
noncomputable def phi (q : ℝ) (n : ℕ) (k : ℤ) : ℂ :=
  (1 / 2 ^ n) * ∑ x ∈ Finset.range (2 ^ n),
    (kernelF q n x : ℂ) * eFun (-((k : ℝ) * (x : ℝ) / 2 ^ n))

/-- The inverse of 3 modulo `2^n`, as an integer representative. -/
noncomputable def inv3 (n : ℕ) : ℤ :=
  (((3 : ZMod (2 ^ n))⁻¹).val : ℤ)

/-- One step of the recurrence, as an operator on coefficient vectors:
`(1 - p) ψ(k) + p exp(2 pi i k 3^(-1) / 2^n) ψ(k 3^(-1))`. -/
noncomputable def stepOp (q : ℝ) (n : ℕ) (ψ : ℤ → ℂ) (k : ℤ) : ℂ :=
  (1 - (pWt q : ℂ)) * ψ k
    + (pWt q : ℂ) * eFun ((k : ℝ) * (inv3 n : ℝ) / 2 ^ n) * ψ (k * inv3 n)

/-- The `b`-step operator from level `n - b` to level `n`: `b` one-step
operators at levels `n - b + 1, ..., n`. -/
noncomputable def blockOp (q : ℝ) : ℕ → ℕ → (ℤ → ℂ) → ℤ → ℂ
  | 0, _, ψ => ψ
  | b + 1, n, ψ => stepOp q n (blockOp q b (n - 1) ψ)

/-- The infinity norm of the row of frequency `k` of the `b`-step
operator ending at level `n`: the supremum of `|(blockOp ψ)(k)|` over
`2^(n-b)`-periodic incoming vectors `ψ` of sup norm at most one. -/
noncomputable def rowNorm (q : ℝ) (b n : ℕ) (k : ℤ) : ℝ :=
  sSup {r : ℝ | ∃ ψ : ℤ → ℂ, Function.Periodic ψ ((2 : ℤ) ^ (n - b)) ∧
    (∀ x, ‖ψ x‖ ≤ 1) ∧ r = ‖blockOp q b n ψ k‖}

/-- `H_n(k) = sum_x h(x) exp(2 pi i k x / 2^n)`. -/
noncomputable def Hfun (h : ℤ →₀ ℝ) (n : ℕ) (k : ℤ) : ℂ :=
  ∑ x ∈ h.support, (h x : ℂ) * eFun ((k : ℝ) * (x : ℝ) / 2 ^ n)

/-- The one-step recurrence for `phi_n`, at every inverse of 3 at the
indicated moduli. -/
def recurrence (q : ℝ) : Prop :=
  ∀ n : ℕ, 1 ≤ n → ∀ k c d : ℤ, 3 * c ≡ 1 [ZMOD 2 ^ n] →
    3 * d ≡ 1 [ZMOD 2 ^ (n - 1)] →
      phi q n k = (1 - (pWt q : ℂ)) * phi q (n - 1) k
        + (pWt q : ℂ) * eFun ((k : ℝ) * (c : ℝ) / 2 ^ n) * phi q (n - 1) (k * d)

/-- `f_n` has mean one on `Z/(2^n)`. -/
def meanOne (q : ℝ) : Prop :=
  ∀ n : ℕ, ∑ x ∈ Finset.range (2 ^ n), kernelF q n x = 2 ^ n

/-- The `b`-step operator composes the recurrence, has primitive-row
supremum norm one, and admits no uniform contraction factor below one. -/
def blockNorm (q : ℝ) : Prop :=
  ∀ b : ℕ, 1 ≤ b →
    (∀ n : ℕ, b ≤ n → ∀ k : ℤ, blockOp q b n (phi q (n - b)) k = phi q n k) ∧
    IsLUB {r : ℝ | ∃ n : ℕ, b ≤ n ∧ ∃ k : ℤ, IsCoprime k ((2 : ℤ) ^ n) ∧
      r = rowNorm q b n k} 1 ∧
    ¬ ∃ lam : ℝ, lam < 1 ∧ ∀ n : ℕ, b ≤ n → ∀ ψ : ℤ → ℂ,
      Function.Periodic ψ ((2 : ℤ) ^ (n - b)) → ∀ M : ℝ, (∀ x, ‖ψ x‖ ≤ M) →
        ∀ k : ℤ, IsCoprime k ((2 : ℤ) ^ n) → ‖blockOp q b n ψ k‖ ≤ lam * M

/-- The absolute Fourier sum against an atomic law is at least
`w (2z/(1+z))^n`; after multiplying by `kappa^n = (a/2^q)^n` it is at
least `w (3/2)^(q n)`, which diverges. -/
def atomicBound (q : ℝ) : Prop :=
  ∀ h : ℤ →₀ ℝ, (∀ x, 0 ≤ h x) → ∑ x ∈ h.support, h x = 1 →
    ∀ (x0 : ℤ) (w : ℝ), h x0 = w → 0 < w →
      (∀ n : ℕ,
        w * (2 * (3 : ℝ) ^ q / (1 + (3 : ℝ) ^ q)) ^ n ≤
            ∑ k ∈ Finset.range (2 ^ n), ‖phi q n k * Hfun h n k‖ ∧
        w * (3 / 2 : ℝ) ^ (q * n) ≤
          (((1 + (3 : ℝ) ^ q) / 2) / 2 ^ q) ^ n *
            ∑ k ∈ Finset.range (2 ^ n), ‖phi q n k * Hfun h n k‖) ∧
      Filter.Tendsto (fun n : ℕ => w * (3 / 2 : ℝ) ^ (q * n)) Filter.atTop Filter.atTop

/-- The full claim. -/
def statement : Prop :=
  ∀ q : ℝ, 0 < q → recurrence q ∧ meanOne q ∧ blockNorm q ∧ atomicBound q

end Collatz.L11962
