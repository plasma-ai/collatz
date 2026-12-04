---
name: research/models_computation/constructive_cycle_residuals/nonlocal_energy/closure_arithmetic/native_flows
desc: "Product and moment balances, the four-boundary obstruction and exact completion leave the ordinary zero fibre open."
tags: []
sources: []
created: 2026-10-28T10:43:46Z
updated: 2026-10-28T10:43:46Z
---

# research/models_computation/constructive_cycle_residuals/nonlocal_energy/closure_arithmetic/native_flows

***

Let T be the accelerated odd 3x+1 map. A Boolean native flow is a
finite set of distinct odd integer inputs n>=5, with distinct outputs
T(n)>3. Its boundary is A=inputs minus outputs and B=outputs minus
inputs. These disjoint sets have equal cardinality r. Closed components
contribute no boundary. Consider the two possible contradiction inputs:

- Q2: no nonempty such flow balances products, sums and sums of squares.
- Q01: no nonempty such flow balances products at shifts 0 and 1 and sums.

Either assertion, if true, would exclude a nonterminal ordinary 3x+1
cycle. These are stronger statements in scope, not certified weaker
keystones. Q2 is false by
[[theory/models_computation/L9649_distinct_native_moment_flow/_index|the 46-edge native witness]].
Q01 is open here, including its r=0 case.

## Boundary polynomial reduction

Write P_A(X)=prod_(a in A)(X-a). Product and first-moment balance
fix the constant and next-to-leading coefficients of P_A-P_B. For Q2
the second moment also fixes the second elementary symmetric sum.
For Q01 the shifted product also gives P_A(-1)=P_B(-1).
For 1<=r<=3 either set of conditions forces P_A=P_B, impossible for
nonempty disjoint A,B. Thus a nonclosed balanced flow requires r>=4.
For r=4 the exact forms are

    Q2:  P_A-P_B=tX,
    Q01: P_A-P_B=tX(X+1),    t!=0.

Neither conclusion excludes r=0, which is exactly the complete-cycle
case. Positivity and oddness do not exclude the four-boundary equations:

    Q2:  A=(17,55,5,91), B=(11,85,7,65),
    Q01: A=(37,55,5,371), B=(11,185,7,265).

These two examples concern endpoint algebra only. Factor-pair rectangles
produce them: use features (ab,a+b) for Q2 or (ab,(a+1)(b+1)) for
Q01. A rectangle exchanges the second feature between two product
levels. In the second case a+b=(a+1)(b+1)-ab-1 also fixes the sum.
Actual native joining must be checked separately.

## Why the simpler relaxations failed

Product balance alone permits both signs of total height change. The five
distinct edges from inputs 7,163,217,227,605 have total change -232;
the five inputs 25,19,29,55,83 give +56. Product balance with a first
moment also does not force closure: the 15 inputs

    7,11,13,17,31,41,47,155,169,227,233,355,605,635,953

have distinct native outputs, equal products and sums, and second-moment
change 13824. These witnesses consist of ordinary finite paths, not a
complete ordinary source.

Allowing positive multiplicities is still weaker. A retained 20-edge
support has total multiplicity 210365483 and exponent weight 339747152,
balances products and the first two moments, but has third-moment change
228318373448204256. Another 88-edge support balances products at shifts
0 and 1 and the first moment, with multiplicity 16295225058. These
weighted examples include outputs 1 and do not meet Q01's Boolean and
output-height hypotheses. The [[research/models_computation/constructive_cycle_residuals/nonlocal_energy/closure_arithmetic/evidence/_index|retained exact weights]]
are replayed by prime valuations and integer moments, without constructing
enormous repeated products or relying on floating-point solver output.

## Complete five-input product test

Product balance implies

    product_i (3+1/n_i)=2^A.

No input is divisible by three, since no native output is. Input 5 has
output 1 and is excluded, so all inputs are at least 7. For K=5,
3^5<2^A<=(22/7)^5<2^9; the only possible exponent weight is A=8.
Sort the distinct inputs. If P/Q is the remaining product and r inputs
remain, the next n obeys the exact necessary bounds

    P n^r < Q(3n+1)^r,
    n > Q 3^(r-1)/(P-Q3^r).

The first is strict because later inputs are larger; it gives a finite
upper bound since P/Q>3^r. The second ensures the remaining r-1
factors still have product greater than 3^(r-1). At r=2, put H=P-9Q.
The last two inputs obey the equivalent equation

    (Hx-3Q)(Hy-3Q)=PQ.

Enumerate its positive factor pairs, enforce the integer and native-edge
conditions, and reject repeated outputs. This proves the finite reduction
with no input-height cutoff. The exact program regenerates 5601
configurations; 771 have four open boundary paths. Their largest input
is 3367070022745. None satisfies Q2 or Q01. This establishes only the
K=5 classification, and supplies no bound on K.

## Surviving two-path test and its zero fibre

[[theory/models_computation/L9650_two_path_boundary_completion/_index|The two-path completion theorem]]
enumerates all four-boundary algebraic endpoints compatible with two
fixed paths. It recovers the Q2 witness and the positive odd endpoint
calibrations above. The Q01 example

    (29,23,1007,1241), (17,53,551,1679)

passes the algebra and retains 29->11->17 and 23->35->53, but both
new starts first hit the already used boundary value 17. Algebraic
completion therefore does not force native joining.

The next proof input would have to use complete source recurrence and
positive integer height to separate the exact cyclic zero solution.
Counting nontrivial divisor completions or imposing finite endpoint boxes
does not do this. A cutoff in a trajectory test is unresolved, not an
exclusion. All four native control cycles and terminal repetitions retain
zero boundary and all selected balances. The Q01 question remains with
this exact missing input; no universal inequality or forced-factor rule
has been established.

Every complete rational source also has identical input and output
multisets, so these balance identities alone contain no integrality
obstruction. Integer endpoints enter the divisor enumeration and the
literal native joining checks; proving that their cyclic zero solution
cannot occur is the missing source-specific input.
