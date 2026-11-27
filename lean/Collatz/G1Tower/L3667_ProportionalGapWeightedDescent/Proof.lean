/-
Collatz/G1Tower/L3667_ProportionalGapWeightedDescent/Proof.lean -- proof of claim L3667.

Wiki claim: wiki/theory/g1_tower/L3667_proportional_gap_weighted_descent (see Statement.lean
for the statement transcription; the card's _proof.md page carries the prose proof this module
renders).

Proof route:

* Descent.lean, the five equations: the exponent residues of the source terms lie in
  `E = {0, 3, 8, 11, 15, 16}` (`res_mem`), so the equations give `π(A M_k) = π(A) π(M_k)`
  term by term (`proj_mul_Mk`). The five defects form a `ℚ`-linear map onto `ℚ^5`
  (`Phi_surj`, by nondegeneracy of `(A, z) ↦ π(A z)` and the nonvanishing of `A_1(1)`
  from L3663), so its integer kernel `S_h` is saturated of rank `55` (`lattice_part`).
  L3663's common denominator at `ℓ = 2`, `m = 4h + 4` is `D` (`DD_eq`), giving the
  integer forms (`form_exists`), and L3663's dyadic tail identity with the term-by-term
  equations gives the value bound `K` (`KK_eq`, `value_bound`).
* Norm.lean, the weighted norm `‖x‖_t = ∑ |x_i| 2^(i/20)`: subadditive and
  submultiplicative, multiplicative on monomials, with `|π(x)| ≤ 2 ‖x‖_t`; the sizes
  `r ≤ 5/(2a)`, `z_s ≤ 2^14/a^10`; each root of `H` is at most `2^(3/10) ≤ 5/4` times an
  omitted source point (`root_ratio`), so `‖H(v)‖_t ≤ (9/4 ‖v‖_t)^(2h)` and
  `‖U(v)‖_t ≤ 120 B ‖v‖_t^2`.
* RealTail.lean, the real-tail majorant (1): the tail coefficients `c_k`, `k ≥ 5h + 5`, are
  bounded by `(1 + b) 120 B (9/4)^(2h) r_+^(5h(h+1)/2) z_+^(k-L)` (`tnorm_ck_le`); the real
  series converges with `|ρ_ℝ| < 1` (`abs_rhoR_lt`); the real tail identity
  `π(A) ρ_ℝ - π(C) = η a^(-10) ∑_(k > m) π(c_k)` (`tail_real`) and the vanishing of
  `c_k` for `m < k ≤ m + h` give `|Q_U(ρ_ℝ)| ≤ R_h(B)` and the coefficient-norm bound
  (`real_part`).
* Height.lean: the coefficients of `H` by elementary symmetric functions in the inverse
  roots (`tnorm_coeff_prod_le`), the bound `‖A_j‖_t ≤ (m+1) |H_0| 2^(2h) a^3`
  (`tnorm_Aj_le`), the product formula `|H_0| 2^(Wsum/20) = a^(2hm + h^2 + 22h)`
  (`P0_eq`), `2^d ≤ 32 · 2^(Wsum/20)`, and the integrality of the constraint rows scaled by
  `2^d / a^(h(2h+1))` from L3663's multiplier divisibility (`projA_int_div`).
* Siegel.lean, Budget.lean, Weighted.lean, the weighted construction at `a = 3`: the five
  scaled rows and the raw output `c_1` are integer forms on `Z^60` with coefficients at most
  `N = 3^(7h^2) 2^(79h)` and `N_c = 3^(9h^2) 2^(255h)` (`rows_le`, `out_le`). In place of
  Minkowski's theorem on `E_h(S_h)` the box principle (`box_principle`) compares the
  `(X+1)^60` inputs with coordinates in `[0, X]`, `X = ⌈2^θ⌉`,
  `θ = ((44 log_2 3 - 13) h^2 + 613 h)/55`, against the five row values and `c_1` in buckets
  of width `Y = 2^(p_h) X` (`card_ok`); the difference of two colliding inputs is a nonzero
  `U ∈ S_h` with `2^(p_h) ‖U‖_∞ ≤ Y` and `|c_1(U)| < Y`, the same weighted vector bound
  `2^((702 + 44α)/55 h^2 + O(h))` that Minkowski gives. With `α < 8/5` and the majorant (1)
  this is at most `2^((3862/275)h^2 + 220h)`, and `K ≥ (299/20)h^2` leaves the surplus
  (`weighted_part`).
-/
import Collatz.G1Tower.L3667_ProportionalGapWeightedDescent.Weighted

namespace Collatz.L3667

open Polynomial Collatz.L3663 Collatz.L3650

theorem claim : statement := by
  refine ⟨fun a ha3 ha η hη h hh => ?_, weighted_part⟩
  refine ⟨lattice_part ha ha3 hh, fun x _ => form_exists ha hη hh x,
    fun x hx c hc => value_bound ha hη hh hx hc, ⟨?_, abs_rhoR_lt ha3 hη⟩,
    fun x hx c hc => real_part ha ha3 hη hx hc⟩
  have := summable_projMk ha3 (a := a)
  refine this.congr fun k => ?_
  rw [proj_Mk_eq]

end Collatz.L3667
