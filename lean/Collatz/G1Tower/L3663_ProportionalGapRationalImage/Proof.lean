/-
Collatz/G1Tower/L3663_ProportionalGapRationalImage/Proof.lean -- proof of
claim L3663.

Wiki claim: wiki/theory/g1_tower/L3663_proportional_gap_rational_image (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route:

* `Basic`: `ℚ(t)` as a field (Eisenstein), coordinates, monomials, the 2-adic
  filtration `Wsub` (valuation `ord t = 1`, `ord 2 = 20`) and the `a`-adic
  filtration `InA`/`LeadA` over `ℤ[1/2][t, t⁻¹]`.
* `Roots`: the roots of `H`, the coefficient bounds of `H`, its constant
  coefficient and the cheapest root (the three top coefficients).
* `Rows`: `A_j` and `C_j` for the inputs `v^j`, their dyadic lower bounds (2)
  and the leading terms (4) `a^(alpha_j) t^(-26 alpha_j)` and
  `a^(beta_j) eta t^(gamma_j) (1 - t^(-6))`, from the exponent identity
  `E(i, m-i) = L(m+11) - m(m+21)/2` along the antidiagonal.
* `Matrix`: every matrix entry is integral after clearing `D = 2^d a^b0`, and
  no smaller denominator works (the leading dyadic coordinate of `A_ell`, the
  unit `a`-adic coordinate of `t^e C_0` with `pi(1 - t^(-6)) = 1`).
* `Tail`, `Clock`, `Series`, `TailSeries`: identity (3), the clock identity
  for the projected Theta coefficients, identity (1) by telescoping L3650's
  bank, and the tail identity `q rho - pi(C_U) = eta a^(-10) sum pi(c_k)`.
* `Forms`: integrality of the forms of arbitrary inputs, and the dyadic lower
  value via the vanishing of `c_k` for `m < k <= m+h` and the bound for
  `k >= m+h+1`.
* `Rank`: `A_0 != 0` and `W = A_1 C_0 - A_0 C_1 != 0` from the leading terms,
  the two independent integer forms `A = 0` and `A != 0`, so rank two.
-/
import Collatz.G1Tower.L3663_ProportionalGapRationalImage.Rank

namespace Collatz.L3663

theorem claim : statement := by
  intro a ha3 ha η hη h ℓ m hh hm
  exact ⟨fun D' _ => part1 ha hη hh ℓ m hm D',
    fun U hU q hq => part2 ha hη hh ℓ m hm U hU q hq,
    fun hℓ => rank_two ha ha3 hη hh ℓ m hm hℓ⟩

end Collatz.L3663
