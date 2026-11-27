---
name: theory/g1_tower/L3479_paid_common_factor_quotients
desc: Exact quotient lattices admit a linear number of common roots with a uniform quadratic precision surplus; the evaluated bank error remains uncertified.
tags: []
sources: []
id: L3479
statement: |
  Use the binary source h_k and the fully paid contact lattice of L3474,
  with m=4n, a(k)=18k^2+k+3D_k, b(k)=29 binom(k,2)+32k+2D_(k+1)+2,
  c(j)=36[mj+floor((j-1)^2/4)-j(j+1)/2]+19j+21floor(j/2),
  E=414n^2-10n+3D_(3n). Let L_s be the Q-coefficient lattice obtained
  by dividing all original integral pairs having common factor (1-X)^s
  by that factor. For 0<=s<=floor(n/2), it consists exactly of
  Q_s with degree <=2n-s, coefficients divisible by
  2^c(j+s)3^b(m-1-j), and contacts (Q_s H)_k=0 for m-s<=k<5n.
  Its rank is n+1-2s. Both Q_s and P_s=(Q_s H)_(<m-s) are divisible
  by C_s=2^c(s)3^[b(2n+s-1)-b(2n-1)]. Their quotients have integral
  coefficients and dyadic error divisible by
  2^[E+a(3n+s)-a(3n)-c(s)]. Uniformly over all infinite binary tapes,
  for all sufficiently large n and s=floor(n/5), there is a nonzero
  such quotient pair with full coefficient one-norm S satisfying
  log2 S <= E+a(3n+s)-a(3n)-c(s)-10n^2.
  Removing any remaining common factors at X=1 gives an integral
  pair with nonzero Q(1) and a certified precision-minus-log-norm
  of at least 9n^2, for all sufficiently large n.
  Divisibility allows a zero error: no nonzero dyadic bank error,
  irrationality, or arbitrary-H1 supplier is asserted.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L3473, L3474]
created: 2026-10-28T06:21:23Z
updated: 2026-10-28T11:02:41Z
---

# theory/g1_tower/L3479_paid_common_factor_quotients

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3479_paid_common_factor_quotients/_coarea_capture|_coarea_capture]]: Cofinal projected volume bounds give affordable first rows, while transport cancellation and exact bank gcds leave escape from a fixed integer bank open.

[[theory/g1_tower/L3479_paid_common_factor_quotients/_finite_classes|_finite_classes]]: An exact evaluation-congruence obstruction and a paid factor repair distinguish short-class access from homogeneous volume estimates.

[[theory/g1_tower/L3479_paid_common_factor_quotients/_prefix_saturation|_prefix_saturation]]: Whole-prefix integrality gives an exact all-tape three-saturation index, primitive prefix coordinates and a unit evaluation class, with its cofinal price open.

[[theory/g1_tower/L3479_paid_common_factor_quotients/_projected_lifts|_projected_lifts]]: Exact projected metrics, integral-fiber obstructions and a selected-multiple lemma separate class prices from volume estimates.

[[theory/g1_tower/L3479_paid_common_factor_quotients/_projective_escape|_projective_escape]]: Independent integral-image precision and full bank content reduce the binary integer-bank contradiction to a projected unit-class bound; exact finite witnesses pay every clearing.

[[theory/g1_tower/L3479_paid_common_factor_quotients/_proof|_proof]]: Integral quotient weights, image indices and a coarea recurrence prove a uniform quadratic surplus after imposing and removing a linear number of exact roots.

[[theory/g1_tower/L3479_paid_common_factor_quotients/_supported_lifts|_supported_lifts]]: Quotient supported kernels have certified nonzero errors but fail finite paid-price tests; two independent evaluated lifts repair the tested instances.

[[theory/g1_tower/L3479_paid_common_factor_quotients/evidence/_index|evidence/]]: Self-contained exact source reconstruction, saturated lattice transforms, quotient and coarea checks, and dual certificates for the finite class obstruction.

***

**Standing.** Author-recorded, tier 0. The
[[theory/g1_tower/L3479_paid_common_factor_quotients/_proof|written argument]]
proves the all-order statement. The
[[theory/g1_tower/L3479_paid_common_factor_quotients/evidence/_index|executable evidence]]
checks exact quotient, content, coarea and finite class certificates. Neither
is independent verification.

**Dependency roles.**
[[theory/g1_tower/L3473_binary_burst_nonvanishing_coset/_index|L3473]] supplies
the complete binary source, its two valuations and fixed bank.
[[theory/g1_tower/L3474_binary_paid_volume/_index|L3474]] supplies the
fully paid original lattice and uniform initial covolume bound.

**Consequence and limitation.** Exact common roots can be imposed and removed
without exhausting the quadratic precision surplus. A nonzero evaluated
pair may still lie on the rational bank line. A real separation estimate
or another certificate of nonzero error remains necessary.
The [[theory/g1_tower/L3479_paid_common_factor_quotients/_finite_classes|finite class obstruction]]
shows that imposing one homogeneous evaluation congruence does not itself
provide a short nonzero evaluated class; factor removal repairs those same
instances. These finite facts do not decide the cofinal class price.

The [[theory/g1_tower/L3479_paid_common_factor_quotients/_supported_lifts|supported-kernel certificate and two-direction repair]]
prove nonzero errors for supported lines, exhibit their finite paid-price
failures, and construct two independent evaluated lifts in the full
quotient lattice at order ten. Exact minima outside a specified evaluated
line are finite results; a uniform lift bound remains open.

The author-recorded supplements distinguish that integral lift problem
from a larger family of primitive bank certificates. The
[[theory/g1_tower/L3479_paid_common_factor_quotients/_projected_lifts|projected metric and selected-multiple argument]]
retain exact integral-fiber obstructions and a conditional repair. The
[[theory/g1_tower/L3479_paid_common_factor_quotients/_prefix_saturation|whole-prefix saturation argument]]
proves its all-tape three-primary index and a nonempty unit constant
class. The
[[theory/g1_tower/L3479_paid_common_factor_quotients/_projective_escape|projective escape argument]]
uses independently warranted image precision and full bank content to
pay every rational-lift denominator, including a return to the original
termwise lattice. These supplements are author derivations, not
independent verification or a cofinal escape theorem.

The [[theory/g1_tower/L3479_paid_common_factor_quotients/_coarea_capture|coarea and bank-capture supplement]]
proves an affordable first projected row at a suitable quotient level for
every sufficiently large even order, uniformly in the binary tape. An
assumed fixed integer bank captures that row. Exact transport cancels raw
checkpoint growth, and the bank error gcd restates the existing source
congruence. The selected escaping class remains unpriced cofinally.

**How to verify.** Run
`uv run --no-sync python wiki/theory/g1_tower/L3479_paid_common_factor_quotients/evidence/main.py`.

## Roadmap

The next sufficient input is a cofinal bound on the exact projected
minimum among whole-prefix image vectors whose constant coordinate is a
unit modulo three. Such a vector excludes every integer bank, and the
full-content transfer pays its coefficient lift. The stronger problem of
small integral pairs remains open. A bound on a product of successive
minima does not supply either class price. The
[[research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/paid_class_geometry|paid-class research argument]]
keeps this price problem separate from selection for arbitrary actual H1.
