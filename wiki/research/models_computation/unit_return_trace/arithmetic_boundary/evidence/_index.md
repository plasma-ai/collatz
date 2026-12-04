---
name: research/models_computation/unit_return_trace/arithmetic_boundary/evidence
title: "Arithmetic boundary evidence"
desc: "Exact finite constructions, rational dependencies, density enclosures and integer witnesses."
created: "2026-10-27T21:42:00Z"
updated: 2026-10-27T21:59:39Z
---

# Arithmetic boundary evidence

[[research/models_computation/unit_return_trace/arithmetic_boundary/_index|..]]

[[research/models_computation/unit_return_trace/arithmetic_boundary/evidence/main.py|main.py]]: ...

***

This evidence checks the finite clauses of L8127-L8136 and the arithmetic boundary research. It does not establish the open exponential moment or prove cycle exclusion. The analytic proofs remain prose arguments at author standing.

From the repository root, run:

```sh
uv run --no-sync python wiki/research/models_computation/unit_return_trace/arithmetic_boundary/evidence/main.py
```

The default runs all ten stages. `--only` followed by stage names explicitly narrows coverage. Python integer and Fraction arithmetic carries all exact obligations; NumPy int64 carries the bounded fixed-point arrays, with overflow guards; SymPy checks two exact ranks. These are repository dependencies. The default depth-15 density stage has 3^15 entries and is the largest stage; allow several minutes on a shared host. No LP solver, compiler, external data or network access is required.

## Checked scope

| Stage | Recomputed obligation |
| --- | --- |
| arithmetic_quotient | Literal carriers, chain quotient and cycle lifting for the four maps at H=19,31,255,1023,4095,16383. |
| height_birth | First-return paths at each odd maximum through 16383, all five nonterminal controls, and exact reciprocal self-residue witnesses. |
| midpoint | The full grid 1<=r<=7, 1<=a_i<=7, sum a_i<=13, positive determinant, up to cyclic rotation; independent lattice-fiber counts, midpoint and moment checks on its 992 profiles, plus six firing fixtures. |
| twists | Ten literal twisted-trace fixtures reconstructed directly from native stabilization, without a recurrent-orbit search. |
| certificates | Complete rational Farkas inputs, exact positive controls, weak-monotonicity ranks, all 6560 specified CRT edges, and complete binary/additive feature dependencies. |
| density_controls | Direct geometric-sum and projectivity checks through precision 3 for both signs at production three and precision 2 at production five; exact analytic constants; eight small cycle profiles; the 306-phase rational control; all exception trajectories; two full integer pole counterexamples. |
| density_boundary | Exact precision K=4 boundary law at H=255,1023,4095,16383 for plus three, minus three and plus five; pair 25,19 and threshold-ten defect. |
| density_bounds | Rigorous enclosures through precision 15, comparison of every residue with exact rational values through precision 7, and the exact truncated-Green reversal 167->251. Floating drift tables are separately diagnostic. |
| critical_green | Finite first-visit lower sums at source cuts 255,1023,4095,16383; exact lower bound refuting the sign at target 3077; exact control slopes. Floating cycle fields are diagnostic. |
| witnesses | Reconstruction of all retained exception edges, full integer pole paths and critical word counts from their integer inputs. |

`util/density.py` also supports the longer exact-rational density exploration through depths 10,9,6 for plus three, minus three, plus five. Its standalone output is diagnostic; those tables are not needed for any retained exact certificate. The general recurrence and convergence statements rest on their displayed proofs.

## Exact assets and provenance

`assets/rational_certificates.json` retains complete supports found by finite linear programming and then reconstructed over the rationals: 19,56,32 rows; two strictly positive weak dependencies and the exact positive H=255 controls. The checker builds the mathematical rows anew and verifies every coefficient identity and sign. Saved solver statuses are not used as evidence.

`assets/feature_certificates.json` retains four complete window-feature dependencies and four complete additive dependencies. Their integer weights are checked against fresh valuation and binary-feature computations. Incomplete larger additive supports and a missing width-ten witness are outside the proved finite scope. No logarithmic feature is certified.

`assets/integer_witnesses.json` holds the actual finite exception graph, the complete five- and 306-step integer inverse paths, and the exponent/count pairs of the critical lower bound. The checker reconstructs rather than trusts them. Rational cycle denominators and ordinary integer labels remain distinct.

Every failed obligation exits nonzero, including with Python optimization enabled. All generated products go to ignored `output/`. No cached PASS report or floating-point inequality is a mathematical premise. Exact numerical inequalities involving log_2(3) are reduced to integer powers; the fixed-point density errors include the geometric convolution tail.

`assets/twist_counts.json` retains the ten finite twisted-map counts. The checker constructs every map from native stabilization and recomputes the counts; no desired count defines the map. These data support the finite observations in the research account. A separate exact Q=(8) calculation refutes global class preservation by the extended native successor.

## Limits

The source-height cut 255 in the critical counterexample does not mean its paths remain below 255: the largest visited odd value is 4373, and target 3077 lies above the source cut. The unit-domain drift fails for the infinite convergent sum, hence for some sufficiently large finite target-graph height; the least such height is not supplied.

These checks do not turn the open subcritical moment into a finite computation. Controls with positive integral cycles are retained, and rational cycles are not substituted for an integer unit return.
