/-
Collatz/G0Cycles/L894_LengthTwistedRenewalContraction/Statement.lean -- the
statement of claim L894 (length-twisted renewal contraction).

Wiki claim: wiki/theory/g0_cycles/L894_length_twisted_renewal_contraction.
Statement field: Let D>=5 be an integer coprime to 6 and let 4/7<=p<=2/3.
On complex functions on Z/DZ use the counting L2 norm and define
Bf(x)=f(2^(-1)x), Cf(x)=f(3x+1), where inverses are modulo D.
For every complex z with |z|=1 set
P_p(z)=p z C B (I-(1-p)z B)^(-1).
Let H0 be the subspace of functions whose sum is zero, and let
L=ceil(log_2 D). Then H0 is invariant under P_p(z) and
||P_p(z)^2|H0||_(2->2)^2 <= 1-1/(512 L^2), uniformly in z.
If D>=6^4 and T=floor((log_6 D)/2), then also
||P_p(1)^2|H0||_(2->2)^2 >= 1-2500/T^2.
The latter bound is allowed to be vacuous when its right side is
negative. In particular no fixed constant below one bounds these
two-step squared norms for all such D, even at fixed p in the range.

Rendering notes:

* Complex functions on `Z/DZ` with the counting `L2` norm are
  `EuclideanSpace ℂ (ZMod D)` (`Fn D`). The inverse modulo `D` of 2 is
  `(2 : ZMod D)⁻¹`.
* `(I - (1-p) z B)^(-1)` is `Ring.inverse` in the ring of linear
  endomorphisms of `Fn D`; it is a genuine inverse here, the
  endomorphism being a unit.
* The operator norm of `A` restricted to the set `S` (`normOn`) is the
  supremum of `‖A f‖` over `f ∈ S` with `‖f‖ ≤ 1`.
* The closing sentence ("in particular ...") is the last conjunct of
  `statement`: for every `p` in the range and every `c < 1` some
  admissible `E` (`5 ≤ E`, coprime to 6) has the squared two-step norm
  of `P_p(1)` on `H0` above `c`.
-/
import Mathlib

namespace Collatz.L894

/-- Complex functions on `Z/DZ` with the counting `L2` norm. -/
abbrev Fn (D : ℕ) [NeZero D] := EuclideanSpace ℂ (ZMod D)

/-- `B f (x) = f (2⁻¹ x)`. -/
noncomputable def B (D : ℕ) [NeZero D] : Fn D →ₗ[ℂ] Fn D where
  toFun f := WithLp.toLp 2 (fun x => f ((2 : ZMod D)⁻¹ * x))
  map_add' f g := by ext x; simp
  map_smul' c f := by ext x; simp

/-- `C f (x) = f (3 x + 1)`. -/
noncomputable def C (D : ℕ) [NeZero D] : Fn D →ₗ[ℂ] Fn D where
  toFun f := WithLp.toLp 2 (fun x => f (3 * x + 1))
  map_add' f g := by ext x; simp
  map_smul' c f := by ext x; simp

/-- `P_p(z) = p z C B (I - (1-p) z B)^(-1)`. -/
noncomputable def P (D : ℕ) [NeZero D] (p : ℝ) (z : ℂ) : Fn D →ₗ[ℂ] Fn D :=
  ((p : ℂ) * z) • (C D * B D * Ring.inverse (1 - (((1 - p : ℝ) : ℂ) * z) • B D))

/-- The functions whose sum is zero. -/
def H0 (D : ℕ) [NeZero D] : Set (Fn D) := {f | ∑ x, f x = 0}

/-- The `L2 → L2` operator norm of `A` restricted to `S`. -/
noncomputable def normOn {D : ℕ} [NeZero D] (S : Set (Fn D)) (A : Fn D →ₗ[ℂ] Fn D) : ℝ :=
  sSup ((fun f => ‖A f‖) '' {f | f ∈ S ∧ ‖f‖ ≤ 1})

/-- The full claim: invariance of `H0` and the uniform two-step upper
bound, the lower bound at `z = 1`, and the unboundedness of the
squared two-step norms below one. -/
def statement : Prop :=
  ∀ (D : ℕ) [NeZero D], 5 ≤ D → Nat.Coprime D 6 → ∀ p : ℝ, 4 / 7 ≤ p → p ≤ 2 / 3 →
    (∀ z : ℂ, ‖z‖ = 1 →
      (∀ f ∈ H0 D, P D p z f ∈ H0 D) ∧
      normOn (H0 D) (P D p z * P D p z) ^ 2 ≤ 1 - 1 / (512 * (⌈Real.logb 2 D⌉₊ : ℝ) ^ 2)) ∧
    (6 ^ 4 ≤ D →
      1 - 2500 / (⌊Real.logb 6 D / 2⌋₊ : ℝ) ^ 2 ≤ normOn (H0 D) (P D p 1 * P D p 1) ^ 2) ∧
    (∀ c : ℝ, c < 1 → ∃ (E : ℕ) (_ : NeZero E), 5 ≤ E ∧ Nat.Coprime E 6 ∧
      c < normOn (H0 E) (P E p 1 * P E p 1) ^ 2)

end Collatz.L894
