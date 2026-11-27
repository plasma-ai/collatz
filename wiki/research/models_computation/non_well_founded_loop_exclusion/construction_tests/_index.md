---
name: research/models_computation/non_well_founded_loop_exclusion/construction_tests
desc: "Exact finite scopes, rational witnesses and unresolved cases for cone and integer-prefix interpretation repairs."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T14:15:31Z
---

# research/models_computation/non_well_founded_loop_exclusion/construction_tests

[[research/models_computation/non_well_founded_loop_exclusion/_index|..]]

[[research/models_computation/non_well_founded_loop_exclusion/construction_tests/evidence/_index|evidence/]]: Exact finite-system replays, rational infeasibility certificates, models and native shrinking-margin controls.

***

These are finite first tests of the
[[research/models_computation/non_well_founded_loop_exclusion/cone_interpretations|cone interpretation]]
and [[research/models_computation/non_well_founded_loop_exclusion/typed_prefix_heights|typed integer-prefix height]].
The exact inputs, polynomial inequalities, available models and named
infeasible cores are retained under evidence/assets. Every expression
in a constraint list denotes a nonnegative polynomial. The separate
leading-degree test additionally requires a coefficient with absolute
value at least one. A SAT leading algebra need not satisfy the omitted
leading-unit boundaries.

The evidence entry point checks the resolved coefficient cases, reconstructs
the variable-affine linear failures, checks three rational Farkas witnesses,
and replays the four native loops with formal costs at actual integer
prefixes. It reports the unresolved cases without treating them as passed
infeasibility claims. Its solver replays concern the recorded systems;
they are not an independent derivation of every ansatz-to-system reduction.
All findings retain author standing. No proof of L5383--L5386 uses them
as a premise.

The additional filter_controls, control_soundness and row_offsets inputs
retain literal traces and the exact offset calibration. The entry point
regenerates the native formal-height loops. It does not replay the older
finite row sweep or the separate closed/open scalar feasibility table;
their retained outcomes are not a fresh verification record. The universal
offset argument and the all-depth row counterexample are written in the
[[research/models_computation/non_well_founded_loop_exclusion/finite_word_rows|finite-word row page]].

## Scopes

| Input family | Exact scope and outcome |
| --- | --- |
| phase_completion | Residue phases modulo 3 or 9, observed by s_j=1+1_(3 divides j). Modulo 3 uses unit, residue-5 and natural-size clocks; modulo 9 uses the unit clock. Both signs are tested. Eight depth-at-most-three row-only systems have exact models, and all eight full carry/boundary systems are infeasible. |
| boundary_phase | Residue phase modulo 3 or 9 with leading phase column e1. Scalar binary rates q in {1/4,1/2,3/4,1,3/2}, ternary rates max(q,q^2) or twice that, and both signs. Strictness is required on the positive scalar clock. All forty full systems are infeasible. |
| reducible_phase | Residue-3 phase plus a unit phase, observed by (2,1,1,1); positive and boundary-supported leading states; unit, residue-5, size, and the two recorded half-rate clocks; both signs. All twenty full systems are infeasible. |
| cone_completion | Face-preserving PSD maps with leading I, unrestricted ternary coefficients, binary lower rate c^2 for c in {1/2,1,2}, even noise 1/4, and the recorded odd Kraus parameters alpha in {1/2,1,2}, translation +/-1 and noise 0 or 1/2. All thirty-six systems are infeasible. |
| coherent_cone | Thirty-two critical fixed-binary systems with nonzero even correlation and the recorded middle/correlation parameters, both signs. All are infeasible. Their exact matrices and reduced inequalities are retained; this finite result does not classify other rates. |
| singular_cone | Twenty-four zero-even-defect systems with strict odd functional and leading states (0,0,1) or (1,1,1). The fixed even middle coefficients are -1,1/2,1 and the odd congruence has middle and translation +/-1. All are infeasible. The replay retains the strict odd trace condition in addition to the nonnegative polynomials. |
| cone_clock | The fixed sign-sensitive cone algebra coupled to one scalar clock with arbitrary PSD-valued noise columns and nonnegative clock output. Binary q in {1/2,1,3/2}, ternary h=max(q,q^2) or twice that, leading I or E22, plus the recorded native-minus control: thirteen infeasible systems. |
| vector_size | Fixed critical PSD phase, arbitrary PSD-valued clock-to-phase columns, nonnegative clock output, full boundaries and actual edges 3->5->8->4->2. The clock encodes n and its powers through degree three; five specified initial-state cases are infeasible. Three are resolved by the retained rational Farkas sums, each equal to -1. |
| vector_residue | Same phase with affine digit actions modulo 3, 5 or 7, and the recorded e1 or e1+1 initial clock vectors: nine infeasible cases. One modulo-3 baseline already fails its fixed lower-clock boundary. |
| affine_phase | Fixed PSD phase with signed affine translations on z>=0 and leading state zero. Both strict-parity queries are infeasible with all boundaries; both boundary-free queries have retained rational models. L5385 supplies the separate algebraic obstruction for the full fixed phase. |
| affine_q1_2, affine_q2 | Variable face-preserving ternary maps; binary q in {1/2,2}, shear beta in {-1/2,1/2}, even noise in {0,1/4}, either strict parity. All sixteen tests already have inconsistent linear carry/odd equations on the full half-space. |
| typed_small, typed_large | Signed additive finite-residue heights for moduli 1,2,3,4,5,6,7,8,9,12,16,18,24,27,32,48,64,81. Both strict parities are infeasible. The extra boundary-free modulo-3 calibration is feasible. The recorded slope-logarithm calculation is not replayed or used as a proof. |
| rational_simple, rational_wide | Fourteen sampled systems for reciprocal functions with recorded shifts, powers and margins. Six are infeasible and eight unresolved. Some sample prefixes are nonintegers, so those systems concern a stronger real-prefix test; their infeasibility alone does not exclude an integer-only candidate. L5384 is a separate universal proof. |
| residue_rational | Moduli 2,3, reciprocal degree 1 or 2, either strict parity: eight sampled systems are infeasible. |
| affine_residue_cost | Costs u_(U,r)*n+v_(U,r), on every positive integer in its residue class, for moduli 1,2,3,4,5,6,7,8,9,12,16. Each affine defect is tested by its slope and its value at the least positive representative. Both strict-parity queries are infeasible; the all-weak modulo-3 calibration is feasible. |
| residue_leading | Leading degree 1,2,3 at moduli 2,3,4,5,6,7,8,9,12,16, without the leading-unit boundaries. Fifteen systems are infeasible, ten have rational models, and five remain unresolved. The modulo-3 models are explained by the transient polynomial height V_D in the typed-prefix page. |
| growth_funding | The modulo-3 transient height, degree 1 or 2, any nonnegative scale, reciprocal correction of degree one and either strict parity: four sampled systems are infeasible. L5386 supplies a broader, separate author proof for proper rational corrections modulo three. |
| typed_controls | The positive 3x-1 cycles through 5 and 17 and 5x+1 cycles through 13 and 17. Each closed formal height sum is zero, while either strict parity with margin 1/n^2 has a positive rational sum. The signed-height calibration for R->1R accepts numerical divergence. |

For the variable-affine scopes, the face map is
M(a,b,c,d,e,g)(x,y,z)=(a*x+2*b*y+c*z,d*y+e*z,g*z).
The binary maps are F=M(1,0,noise,q,0,q^2) and
T=M(1,beta,beta^2,q,beta*q,q^2). All eighteen ternary coefficients
are free. Since x,y range over all reals, a PSD carry defect on z>=0
must have zero x and y coefficient columns; the weak odd output must
have zero x and y coefficients too. These necessary linear equations
are already inconsistent in the recorded scopes, regardless of translations.

For the cone clock tests, the fixed phase and all fixed clock matrices
and leading vectors are included in each input. The inequalities include
the PSD-column constraints, carry and leading differences, dynamic dual
forms and the stated actual canonical edges. The three Farkas witnesses
combine only necessary linear inequalities with nonnegative rational
weights, giving the exact identity -1. They need no floating solver.

## Reproduction and limits

From the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/non_well_founded_loop_exclusion/construction_tests/evidence/main.py
```

The check uses SymPy and Z3 from the repository environment, exact rational
arithmetic, and a thirty-second per-system solver ceiling. A timeout on a
case claimed infeasible fails the replay rather than certifying it. Expected
runtime is a few minutes. The thirteen unresolved rational and leading-degree
cases are not solved by this entry point. The three originally unresolved
size-clock systems are instead checked through their exact dual certificates.
No finite scope here proves infeasibility of the unrestricted interpretation
problem or refutes the positive-cycle target.
