/-
Collatz/G0Cycles/L1053_CoprimeCycleNormInterface/Proof.lean -- proof of claim
L1053.

Wiki claim: wiki/theory/g0_cycles/L1053_coprime_cycle_norm_interface (see
Statement.lean for the statement transcription; the card's _proof.md page
carries the prose proof this module renders).

Proof route (the helper modules of this folder, in import order):

* `FieldBasics`, `Expansion`: `X^K - 2` is Eisenstein at 2, hence the
  minimal polynomial of `alpha`; the expansions `sum c_j alpha^j` are
  unique (the field basis).
* `Embeddings`, `NormFormula`, `NormValues`: the field norm of
  `Q(alpha)` is the product over the `K` embeddings `alpha ↦ alpha zeta^l`,
  so `|N(alpha)| = 2` and `|N(beta)| = |Delta|` when `gcd(A, K) = 1`.
* `Parseval`, `MeanInequality`, `NormBounds`: Fourier orthogonality and the
  arithmetic-geometric mean bound give `|N(f)| <= (sum f_j^2 alpha^(2j))^(K/2)`.
* `OddDeterminant`, `NormOdd`: the norm of an element with integer
  coefficients and odd constant coefficient is odd (companion matrix mod 2
  is unipotent).
* `RingMembership`, `RingExpansion`, `RingNorms`: `R = Z[1/2][alpha]` is
  `{p(alpha) / 2^s}`, its elements have dyadic expansions, and their norms
  have a power of 2 as denominator.
* `Evaluation`, `RootUnits`, `RingUnits`, `RingIso`, `BetaIdeal`,
  `DeltaFacts`, `RingPart`: evaluation at the unit `G = 2^u 3^v` of
  `Z/Delta` (with `uK + vA = 1`) is a ring homomorphism `R → Z/Delta`
  with kernel `(beta)`, and induces `R/(beta) ≅ Z/Delta`; `3^(K-1) F`
  evaluates to `rho`, whence `Delta ∣ rho ↔ F ∈ beta R`.
* `Dyadic`, `Normalize`, `NormalizeF`: the normalization `f* = alpha^(-v) f`
  has integer coefficients with odd constant (distinct residues of
  `K v_2(f_j) + j` modulo `K`).
* `OddPart`, `Energy`, `NormInterface`: `|N(f*)| = oddpart |N(f)|`,
  `Delta ∣ N(f*)` (as `f* = beta h*` with `h* ∈ R`), `|Delta| <= |N(f*)|`
  and `|N(f*)| <= E(f)^(K/2)`.
* `OrbitOdd`, `OrbitExists`, `OrbitQuotient`, `Residues`, `NormShiftF`,
  `OrbitIff`: the rational periodic orbit exists and has odd values (a
  2-adic maximum-principle argument), `(alpha^A - 3) sum x_i alpha^(c_i) = F`
  by telescoping, and the normalized quotient has integer coefficients iff
  every `x_i` is an integer (the exponents `c_i` have distinct residues
  modulo `K` since `gcd(A, K) = 1`).
-/
import Collatz.G0Cycles.L1053_CoprimeCycleNormInterface.OrbitIff

open Polynomial

namespace Collatz.L1053

theorem claim : statement := by
  intro K e α he hα0 hαK hcop hΔ
  have hK : 0 < K := by
    rcases Nat.eq_zero_or_pos K with h | h
    · subst h
      simp [prefixSum] at hcop
    · exact h
  obtain ⟨E, G, -, -, -, -, hiso⟩ := ring_part_data e hK he hα0 hαK hcop
  refine ⟨⟨fun y hy => ?_, fun c c' h j hj => expansion_unique hK hαK h j hj⟩,
    hiso, divisibility_part e hK he hα0 hαK hcop,
    norm_interface_part e hK he hα0 hαK hcop,
    exists_orbit e hΔ he, fun x hx => ⟨orbit_odd hK e he hx, quotient_sum e hα0 hαK hΔ hx,
      fun c hc => orbit_iff e hK he hα0 hαK hcop hΔ hx hc⟩⟩
  obtain ⟨s, n, hn⟩ := ringR_expansion hK hαK hy
  refine ⟨fun j => (n j : ℚ) / 2 ^ s, ?_⟩
  rw [hn]
  unfold expansion expansionInt
  rw [Finset.sum_div]
  refine Finset.sum_congr rfl fun j _ => ?_
  push_cast; ring

end Collatz.L1053
