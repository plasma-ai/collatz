---
name: research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/phase_windows/evaluated_transport/integer_source/growing_phase
desc: Growing-bank native chains and the full cofactor and gcd price left by positive carry grouping.
tags: []
sources: []
created: 2026-10-28T23:00:53Z
updated: 2026-10-28T23:00:53Z
---

# research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/phase_windows/evaluated_transport/integer_source/growing_phase

***

The complete-row notation is fixed in the [whole sketch](sketch.md).
The following native family and full primitive grouping test the strongest
direct continuation of the [occupation estimate](occupation.md). The
growing-phase H1 supplier remains open. All calculations are author-recorded;
finite integer realizers are kept separate from an infinite real source.

## Geometry and occupation still allow a costly growing-bank grammar

Consider the nonlinear nonrepetition grammar from the
[real-source and repetition analysis](source_drift.md):

```text
d_i=16+i+floor(sqrt(i)),    g_i=1,
D_i=d_i, k_i=d_(i+1)+1, A_i=1.                            (P10)
```

The depths increase by one or two, the anchor scores strictly decrease,
`Q_i=3d_(i+1)-2 -> infinity`, and no two native rows coincide. Write the
same original-source real recurrence with u_0=1. Each a_i is greater
than 2. Direct sums give

```text
K_N=N^2/2+O(N^(3/2)),
Gamma_N=(alpha-1)N^2/2+O(N^(3/2)),
S_(i+1)-S_i=2^(-k_i-Gamma_(i+1))
             <2^(-17-2i),
S_N -> a finite positive real limit.                      (P11)
```

Therefore this real sequence obeys the occupation phase/additive
condition. Its summed local bank charge, however, satisfies

```text
sum_(i<N)log2 u_i=(alpha-1)N^3/6+O(N^(5/2)),
(sum log2 u_i)/K_N ~ (alpha-1)N/3 -> infinity.              (P12)
```

The source is real at this point; intermediate banks need not be
integers. For every finite N there is also an ordinary positive integer
prefix realizer with `u_0<2^(K_N+1)`, and its banks are at least the
u_0=1 banks. Thus the same finite grammar prevents a uniform estimate
of the summed local bank logs by `O(K_N+d_0+log u_0)` from these finite
clearance inequalities and the occupation bound alone. These integer
prefixes have the required finite decreasing-score geometry; no assertion
that their anchors remain globally pd after the prefix is made.

For fixed m, a late m-row window has clock O(mi), while its starting
bank log is of order i^2. Overcoming that term requires a window count
growing with i, returning exactly to the unpriced fixed-term constant.
The occupation argument does not provide that constant. Exact prefix
tests through 256 rows confirm the identities and forward realizations;
the asymptotic statements above follow from the written sums. The
displayed `sum log bank/K` grows from 2.890 at N=16 to 50.356 at N=256.
Those are diagnostics, not evidence of an integer H1 orbit.

## Trying a fully paid whole-prefix grouping: exact price, no upper supplier

One natural repair is to group the entire positive carry while using
the occupation bound to control its normalized real source. This operation was derived
and tested in the **same** primitive norm on both sides. Write

```text
x_0=3^P_N u_0,
x_(i+1)=3^(P_N-P_(i+1))2^K_i A_i,
x_end=-2^K_N u_N,
g_o=gcd of all these original coordinates,
g_b=gcd(x_0,C_N,x_end),
Phi=log2(max absolute primitive coordinate)
      -sum log2(out(primitive coordinate)).
```

All original positive terms and the endpoint are present, so the
maximum before primitive division is the endpoint magnitude. Exact
subtraction gives the original-minus-grouped price

```text
D_group = log2 out(C_N)-sum_i log2 out(A_i)
          +(N+1)log2 out(g_o)-2log2 out(g_b)
          +alpha(v_3(g_b)-v_3(g_o)),
S_group = log2(2^K_N u_N/g_b),
Phi_original = D_group+Phi_group.                          (P13)
```

The group is the complete triple `(x_0,C_N,x_end)`. If a fixed-triple
inequality supplies `Phi_group<=epsilon S_group+C_epsilon`, the actual
consumer is

```text
Phi_original<=D_group+epsilon S_group+C_epsilon.           (P14)
```

This retains the original source, endpoint, all outside factors and both
primitive gcd refunds. It is a test of one paid grouping, not a claim
that grouping exhausts the L3871/L3877 signed circuits.

The source occupation theorem estimates
`log2(1+C_N/(3^P_N u_0))`, not `log2 out(C_N)`. Even at a record bank,
`log2 C_N=alpha P_N+log2 S_N`; the factor `3^P_N` is still present in
the numerator. It cannot be divided out of a sum without the actual
valuation in (P13). Nor does the occupation bound control g_b. This is
the exact missing implication in this continuation.

The seed-21819 test gives `g_o=9`, `g_b=27`, and
`2^D_group=57/7`, with primitive grouped height `2^14`. At epsilon=1/64
the paid price is approximately 3.244285 bits. This retains the valuation refund that
an outside-only computation would lose, alongside the earlier `19<56`
grouping control. On exact finite integer realizations of (P10), the
N=2,4,8 grouped prices `D_group+S_group/64` are approximately
22.997,93.446,246.373 at clocks 39,83,185. These bounded tests do not
produce a cofinal upper estimate. Small real correction and favorable
phase alone do not pay this operation.

The full mixed-phase construction still has the original-column
connector, both residual outside factors and its primitive height sum.
Neither the occupation bound nor grouping removes them. Its missing supplier remains

```text
D+epsilon S_height+m C(3,epsilon)
  <= (delta-c)K_N+o(K_N),                                  (P15)
```

or a different proved, nonvanishing original-source gain on an H1
restricted class. Sparse m makes the constant term harmless; the dense
case must pay it. No upper bound of either required kind was obtained.

## Complete epoch partitioning: a first test with the block count retained

A possible successor to whole-prefix grouping selects complete native
epochs, using occupation and actual phase records to seek an amortized
cofactor price. Its finite operation can already be tested without
inventing a new source. For an interval of rows [a,b), compose

```text
3^(P_b-P_a) u_a + A_[a,b) = 2^(K_b-K_a) u_b.
```

Lift this triple by `3^(P_N-P_b)2^K_a`. Its carry becomes precisely
the sum of the original carry columns with indices a,...,b-1. Its two
boundary terms are the original lifted bank coordinates at a and b.
Consequently adjoining intervals cancel their shared boundary terms;
the original source and final endpoint remain. Primitive division of
each triple changes neither its Phi nor the requirement to charge the
original-minus-selected difference.

For a partition into m intervals let H_j be each primitive height,
nu_j=2^Phi_j, and nu_o=2^Phi_original. Define

```text
D=Phi_original-sum_j Phi_j,
S_height=sum_j log2 H_j,
2^(64(D+S_height/64))=nu_o^64 product_j (H_j/nu_j^64).       (P16)
```

Thus at epsilon=1/64 the exact comparison reduces to positive rational
products. Dynamic programming minimizes these products at each fixed
m; exhaustive enumeration checks that optimum through eight rows.
Keeping m fixed avoids pretending that its unestimated constant is
free. All original outside factors and primitive gcd refunds enter
nu_o and nu_j before this subtraction. This operation assigns no
disjoint source intervals or capacity ranks.

The finite results below display `D+S_height/64` in bits. The evidence
retains the optimum at every m, with exact arithmetic in all choices.

| Complete prefix | K | m=1 | m=2 | m=N |
| --- | --- | --- | --- | --- |
| Seed 21819, N=2 | 14 | 3.244285 | 13.023447 | 13.023447 |
| Nonlinear grammar, N=4 | 83 | 93.445916 | 147.197374 | 301.243670 |
| Nonlinear grammar, N=8 | 185 | 246.372746 | 413.171650 | 1576.553832 |
| Nonlinear grammar, N=12 | 307 | 430.152622 | 719.194654 | 4086.727649 |

On these positive fixtures the one-block price is least even before
adding m C(3,epsilon). This is a failure of the tested unrestricted
partitioning to improve the price, not a theorem about all H1 partitions.
For comparison, splitting can improve the diagnostic on the legitimate
negative-toll cycle through 17 and on the five-map fixture from 7.
Their x-1 and 3x+1 charts, respectively, and the latter's mod-3 source
condition remain intact. Those improvements supply no positive-three
conclusion.

The remaining proposed step is an actual-H1 epoch-selection theorem
that controls (P16) together with m C(3,epsilon), using more than the
finite clearance geometry shared by the nonlinear fixtures. Occupation
could inform which phase excursions to group, but no implication from
its logarithmic estimate to such a gcd/cofactor bound is established.
That is the precise new input this repair would need. A longer partition
census alone would not provide it.
