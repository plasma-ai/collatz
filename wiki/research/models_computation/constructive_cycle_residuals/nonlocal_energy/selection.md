---
name: research/models_computation/constructive_cycle_residuals/nonlocal_energy/selection
desc: "Explicit odd-weight tests, a full-list mass-two obstruction, universal contraction costs, and native zero controls."
tags: []
sources: []
created: 2026-10-28T04:05:31Z
updated: 2026-10-28T04:05:31Z
---

# research/models_computation/constructive_cycle_residuals/nonlocal_energy/selection

***

The energy inequalities must produce a literal nonzero residual on the one
complete source. [[theory/models_computation/L9634_odd_weight_energy_saturation/_index|Unrestricted weight saturation]] says why mere
existence after a nonintegrality test is insufficient. The tests here expose
the remaining selection costs and zero fibres.

## Thin source with no mass-two strict residual

Let \(K=41\), \(A=65\),
\(S_j=\lfloor j\log_2 3\rfloor\) for \(0\le j<K\),
\(S_K=A\), and \(e_j=S_{j+1}-S_j\). Exact powers compute these floors
without numerical logarithms. The word is primitive and has

\[
D=420491770248316829.
\]

Across its complete rotation and maximal-block quotient list the minimum
numerator is \(91261381710885966691>D\), and the smallest positive
difference of distinct numerators is \(1558201490605080576>2D\).
Every even-sum vector of mass at most two gives zero, a signed difference,
twice a coordinate, or a signed same-sign sum. These two bounds therefore
exclude every nonzero strict residual of that mass, even with nonlocal support.
The exact word and full-list reconstruction are retained in the evidence.

Growing coefficients repair this restriction on the same source:

\[
867x_1-1301x_0=-29335134002429596/D.
\]

This has mass 2168 and height 1301. It also gives a two-block energy
certificate. This particular choice is source-value rounding: 867 is the
nearest integer congruent to 3 modulo 4 to \(x_0\), and
\(1301=(3\cdot867+1)/2\). It vanishes when that source coordinate is
the matching ordinary integer. It is a cost calibration, not a universal
ordinary-source noncollision theorem.

## Making every scaled block contract is always possible

For any cyclic parsing with \(m\) blocks, total \(P=3^K\),
\(Q=2^A\), \(D=Q-P>0\), define

\[
H_s=Q\sum_{j=0}^{m-1}\prod_{t=0}^{j-1}\lambda_{s+t}.
\]

Each partial denominator divides \(Q\), so \(H_s\) is integral.
Telescoping gives \(H_s-\lambda_sH_{s+1}=D\). The positive odd weights
\(h_s=2PH_s+1\) obey

\[
h_s-\lambda_sh_{s+1}=2PD+1-\lambda_s>0,
\]

because \(D\ge1\) and \(\lambda_s\le P\). Also
\(H_s\le mQP\), so \(h_s\le2mQP^2+1\). The associated
two-coordinate costs are at most \(4mQP^2+2\) in mass and
\(2mQP^2+1\) in height. These bounds do not prove interval overlap.
For \(EC=(1,2)|(2)\), the rule gives \((3673,3025)\), with differences
\(\pm3246/5\), and the intervals are disjoint.

There are also exact zero weights inside the strict contraction cone for
every rational source. If \(b_s\) are its original odd boundary numerators,
put \(B=\prod_s b_s\), \(h_s=B/b_s\). Then every scaled boundary
value and fixed point is \(B/D\), and positivity of the affine constants
makes every scaled map contract. Thus zero collisions must be removed
explicitly; contraction itself cannot remove them.

## Calibrations and sharp interval selection

For \((1,2)|(2)\), weights \((9,7)\) give fixed points \((35,63)\),
energy coefficients \((15,55)\), common interval \((20,50)\), and
\(7x_2-9x_0=-4/5\). For \((1,1)|(3)\), weights \((13,5)\)
give common interval \((228/7,422/7)\) and
\(5x_2-13x_0=-2/5\). These repair the raw proper-contraction barrier
on the two small calibrations.

[[theory/models_computation/L9637_geometric_weight_selection_failure/_index|The EEC theorem]] gives a precise all-scale failure of common-ratio
rounding and a successful direct selection. Its weights \((413,359,313)\)
are found after 2654 triples by enumerating the strict odd cone

\[
9h_1<8h_0,\qquad 9h_2<8h_1,\qquad 3h_0<4h_2.
\]

Only the block maps and their sharp intervals decide this test. As a universal
algorithm, however, unbounded cone enumeration is still the semidecision
procedure characterized by L9634. [[theory/models_computation/L9635_finite_energy_graph_policy/_index|A fixed weight graph]] is a more
constrained policy with a uniform language theorem and an explicit thin-word
coverage limit. A source-dependent growth rule overcoming that limit is not
constructed here.

## Complete native controls

The complete \(3x-1\) cycles through 5 and 17 have exponent words
\((1,2)\) and \((1,1,1,2,1,1,4)\). Their total coefficient
multiplier exceeds one, precluding an all-contracting diagonal scaling.
The complete \(5x+1\) cycles through 13 and 17 have words
\((1,1,5)\) and \((1,3,3)\). Whole-cycle blocks have a common fixed
point, so every boundary difference is zero. Terminal \(3x+1\)
repetitions behave the same way. All native rotations and quotients are
retained; their even-image gap is two.

Unequal joined states also test the strict interval condition. Repeat each
\(5x+1\) word 100 times and cut after 121 odd steps. Both arcs contract,
but the boundary differences are \(\pm20\) and \(\pm26\), so the
interval condition fails. Short expanding native blocks can be weighted to
contract without removing zero:

\[
(1,1)|(5),\quad h=(83,13),\quad p=(1079,1079);
\]
\[
(1)|(3,3),\quad h=(43,17),\quad p=(731,731).
\]

The generic energy identity is compatible with all these controls. Specific
\(3x+1\) arithmetic enters the successful interval inequalities, and a
universal proof still needs a corresponding noncollision argument.
