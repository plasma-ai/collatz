---
name: research/models_computation/weak_proper_interpretations/failed_formats
desc: "Exact format obstructions and their repair boundaries within the weak proper interpretation sketch."
tags: []
sources: []
created: 2026-10-26T19:20:00Z
updated: 2026-10-27T03:07:43Z
---

# research/models_computation/weak_proper_interpretations/failed_formats

***

The construction gap is one finite value satisfying canonical weakness
and uniform properness; full mixed-word weakness is a stronger option. These obstructions decide particular
repairs at that link; none proves an unbounded Collatz orbit.

| Proposed repair | Exact result | What remains outside it |
|---|---|---|
| Increase mixed-word subsequence degree | [[theory/models_computation/weak_proper_interpretations/L5309_all_degree_subsequence_collapse/_index|Every finite degree is constant]] | General matrix products |
| Use a count-only value | [[theory/models_computation/weak_proper_interpretations/L5310_order_independent_properness_obstruction/_index|No order-independent weak proper value]] | Order-sensitive products |
| Order the whole state monotonically | [[theory/models_computation/weak_proper_interpretations/L5311_full_state_order_obstruction/_index|A constant tt f^k pump]] | Terminal projections with hidden coordinates |
| Two specified nonnegative polynomial lifts | [[theory/models_computation/weak_proper_interpretations/L5312_polynomial_projection_obstruction/_index|The 9-to-17 comparison forces a constant odd readout]] | Other even maps, signed domains, other readouts |
| Arithmetic value plus a simple correction | [[theory/models_computation/weak_proper_interpretations/L5313_affine_value_correction_obstruction/_index|Finite subsequences and one positive character fail]] | Coupled or multiple correction blocks |
| Uniform multiplicative distortion | [[theory/models_computation/weak_proper_interpretations/L5314_character_comparability_obstruction/_index|Mixed-word comparability forces boundedness]] | Unbounded product condition numbers |
| Same-form strict extension growth | [[theory/models_computation/weak_proper_interpretations/L5322_strict_extension_obstruction/_index|The actual 27-to-445 path contradicts it]] | Properness in a different block form |
| Trace-zero odd matrix | [[theory/models_computation/weak_proper_interpretations/L5320_scalar_square_odd_matrix_obstruction/_index|The actual 41-to-167 path contradicts it]] | General odd matrices |
| Change only the readout on the rational pair | [[theory/models_computation/weak_proper_interpretations/L5317_proper_rational_norm_counterexample/_index|ST fails at prefix 2]] | New matrix pairs |
| Change only the readout on the weighted encoder | [[theory/models_computation/weak_proper_interpretations/L5319_weighted_encoder_obstruction/_index|An all-ones tail limit fails]] | New matrix pairs |
| Increase reduced binary subsequence degree through five | [[theory/models_computation/weak_proper_interpretations/L5324_reduced_subsequence_degree_five_obstruction/_index|Exact necessary-sign duals exclude it]] | All-degree reduced exclusion remains open |
| Fixed bit windows and finitely many parity runs | [[theory/models_computation/weak_proper_interpretations/L5323_finite_observation_obstruction/_index|Replacement chains contradict properness]] | Exact all-bit functions and weighted states |
| Quasipolynomial of the represented integer | [[theory/models_computation/weak_proper_interpretations/L5333_quasipolynomial_value_obstruction/_index|One residue-class odd comparison fails]] | General binary regular series |
| Change H on either specified four-dimensional pair | [[theory/models_computation/weak_proper_interpretations/L5325_frozen_quadratic_readout_obstruction/_index|Finite exact positive-metric separation]] | Change the matrices or the readout class |
| Nonnegative carry criterion in one or two states | [[theory/models_computation/weak_proper_interpretations/L5331_two_state_carry_obstruction/_index|All boundary cases are excluded]] | Signed or tropical readouts outside that criterion |
| Irreducible carry tuple with a positive invertible core | [[theory/models_computation/weak_proper_interpretations/L5330_positive_core_carry_obstruction/_index|Finite-phase profile obstruction]] | Other readout and growth hypotheses; L5335 covers these tuples |
| Force every singular exact tuple into a common core | [[theory/models_computation/weak_proper_interpretations/L5332_no_core_carry_counterexample/_index|Positive tensor counterexample with disjoint images]] | Control a family of moving images |
| All nonnegative carry row-growth tuples | [[theory/models_computation/weak_proper_interpretations/L5335_positive_terminal_spectral_obstruction/_index|Reachable radius at most two]] | Critical-rate polynomial properness or terminal zeros |
| Real max-plus values with arbitrary support | [[theory/models_computation/weak_proper_interpretations/L5336_real_max_plus_obstruction/_index|Zero paths and integral return words exclude all dimensions]] | Mixed min/max dynamics or non-tropical readouts |
| Positive-definite quadratic full-algebra or complex two-state values | [[theory/models_computation/weak_proper_interpretations/L5337_signed_quadratic_algebra_obstruction/_index|Weakness forces bounded values]] | Reducible algebras, semidefinite forms, general signed linear series |
| Complete rational min-plus | [[theory/models_computation/weak_proper_interpretations/L5338_complete_rational_min_plus_obstruction/_index|Exact finite deterministic reduction]] | Nondiscrete and sparse cases are also excluded by L5342 |
| Compact algebraic normalized control is finite | [[theory/models_computation/weak_proper_interpretations/L5339_algebraic_min_plus_infinite_control/_index|Clipped irrational counterexample]] | An invariant description of the actual infinite control |
| Finite min/max lattice of bounded-defect scalar values | [[theory/models_computation/weak_proper_interpretations/L5341_finite_lattice_bid_obstruction/_index|Bounded-word lemma and integral rate contradiction]] | Infinite families or unbounded defect |
| Arbitrary-support real min-plus | [[theory/models_computation/weak_proper_interpretations/L5342_sparse_real_min_plus_obstruction/_index|Matched terminal configurations and expanding finite segments]] | Genuinely mixed dynamics, other readouts |
| Uniform defect implies positive infimum rate for an infinite family | [[theory/models_computation/weak_proper_interpretations/L5343_infinite_family_rate_boundary/_index|j+L/j has proper infimum and zero infimum slope]] | Weak infinite-family exclusion remains open |
| Cheapest accessible component controls every inverse source | [[theory/models_computation/weak_proper_interpretations/L5344_sparse_component_transport_boundary/_index|First-bit and terminal selectors fail this inference]] | Actual endpoint matching, supplied in L5342 |
| Charge the current trailing run, or preserve it through zeros | [[theory/models_computation/weak_proper_interpretations/L5345_tail_and_clock_obstructions/_index|Infinite actual failure families]] | Coupled counters with a proved invariant |
| Hide odd growth beneath a finite plateau | [[theory/models_computation/weak_proper_interpretations/L5345_tail_and_clock_obstructions/_index|An exact odd failure at each plateau height]] | Zero-run credit with an uncapped consuming one-map |

## The triangular inference that fails

For ordinary scalar matrix series, summing all six carry differences gives

    sum_A (M_l-M_r)=[S_b,S_q],
    S_b=M_f+M_t,  S_q=M_0+M_1+M_2.

The carry table is a bijection between the six binary/ternary pairs and
the six ternary/binary pairs, proving the identity. It does not make the
commutator negligible. [[theory/models_computation/weak_proper_interpretations/L5321_triangular_dominance_counterexample/_index|The explicit upper-triangular example]]
is carry-weak in every context but has a commutator at the full exponential
order. It fails boundary rules, so it does not settle general triangular
weak properness either way.

For fixed positive diagonal characters chi,psi, a two-dimensional upper
triangular scalar value has the form

    a chi(w)+b psi(w)
      +sum_i chi(w_<i) m_(w_i) psi(w_>i).

Its finite contextual inequalities are linear in the seven coefficients
a,b,m_f,m_t,m_0,m_1,m_2. On a pure-letter pump with distinct diagonal
weights x,y, the exponential coefficients are a+m/(x-y), b-m/(x-y);
when x=y=r, the value is (a+b)r^k+m k r^(k-1). These formulas supply
necessary pump filters, not uniform properness. Fixed-character tests
cannot settle arbitrary real characters or higher dimensions. The exact
general gap is off-diagonal dominance with signed cancellation; a dominant
character cannot simply be identified with the whole value.

## Controls and post-mortem

Each failure forces a different condition, not a blanket prohibition on
finite interpretations. In particular a second Gram form repairs the
unjustified strict-growth requirement, while the spectral filter attacks
the longer literal tails that defeat finite metric fitting. The complete nonnegative row-growth exclusion is in the
[[research/models_computation/weak_proper_interpretations/carry_construction|carry construction note]]. The signed
construction and its missing cone certificate are in the
[[research/models_computation/weak_proper_interpretations/matrix_construction|matrix construction note]].

The bounded cycles 5,7,10,5 for 3x-1 and
13,33,83,208,104,52,26,13 for 5x+1 are compatible with the weak consumer.
The exact checker includes them. Neither a growing finite path nor a
sequence of growing starting integers is a proof of divergence. The
specific paths in these obstructions use actual finite positive numerals
and their leading digit, not a two-adic state or a density statement.
