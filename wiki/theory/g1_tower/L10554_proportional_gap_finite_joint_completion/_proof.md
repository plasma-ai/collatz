---
name: theory/g1_tower/L10554_proportional_gap_finite_joint_completion/_proof
desc: "Degree five retains the full actual source at one order with a paid uniform lift."
tags: []
sources: []
created: 2026-10-28T22:35:00Z
updated: 2026-10-28T22:35:00Z
---

# theory/g1_tower/L10554_proportional_gap_finite_joint_completion/_proof

***

The source coordinates are(A,B0,B1), not just their rational projections.
Let F=Q(t), t^20=2, O=Z[t], q=t^26/a, beta=a/2 and r=h-floor(h/6).
The grid is x_k=q^-k, 1-r<=k<=r. Retain the compressed correction U'_k
and multiplier c'_k of L10549, including the A term:

    M_D={f in O[X]^3:deg f<=D,
         f2(x_k)-c'_k f1(x_k)-U'_k f0(x_k)=0 for all k}.

The exact F[X] basis has independent leading rows. Thus the rows X^j E_i,
0<=j<=D-deg E_i, span the whole degree-D field module. Normalize their
coefficient rows by field row reduction so pivot coefficient columns are
an identity. Expanding all twenty field multiples gives a rational matrix C
with identity pivot columns. The entire integral parameter lattice is

    Gamma={z in Z^n:zC has integer coefficients}.

The algorithm intersects one rational coefficient congruence at a time.
After clearing denominator d, the new condition is sum v_i z_i=0 mod d.
A transformed HNF of the column(d,v_1,...,v_n) supplies its complete
kernel; dropping the first coordinate gives exactly the preimage lattice
of index d/gcd(d,v_1,...,v_n). Each transformation and index is checked.
Thus Gamma C is ALL of M_D, not the O[X]-span of a chosen field basis.

Evaluate its rows to obtain the complete J_D, retaining a unimodular
transformation and polynomial witnesses. In the common physical coordinates
compute(N_h intersect J_D)^*=N_h^*+J_D^*. Exact membership in both
lattices is checked, and each integral polynomial witness is evaluated
independently to recover the same source triple. With D5 the five descent
equations, the exact sequence gives

    [Y_h:Y_D]=[N_h:N_D]/[D5(N_h):D5(N_D)].

At h6 there are ten nodes. The degree profiles give two field parameters
at D3, five at D4 and eight at D5. D3 cannot span three source coordinates.
The retained reconstruction gives:

| a,D | [N_h:N_D] | [Y_h:Y_D] | least two-order of A image |
| --- | --- | --- | ---: |
| 3,4 | 2^75 3^40 | 2^56 3^40 | 3 |
| 3,5 | 1 | 1 | 0 |
| 5,4 | 2^75 5^40*49 | 2^56 5^40*49 | 3 |

These integer equalities are acceptance conditions in the evidence. In
particular the second row retains the complete original source at every
prime. Its displayed polynomial witnesses have coefficient bit length3934;
this is an upper cost for those witnesses, not an optimality statement.

For a uniform finite lift, let H be the integral coefficient basis matrix
of M5 and E its physical evaluation matrix. Exact rational arithmetic gives

    T=(E^T(HH^T)^(-1)E)^(-1),  trace(T)<2^24.

The right inverse(HH^T)^(-1)E T satisfies both the evaluation identity and
the normal equations, checked exactly. Hence the minimum real coefficient
preimage of v has squared norm at most2^24||v||^2. The full primitive
kernel is(2X-3)M4 by L10555. A unimodular reduction of its integral
coefficient basis, checked exactly, gives kappa^2<2^210. Thus every
v in N_h has an integral degree-five preimage of norm at most
sqrt(2^24||v||^2+2^210).

Finally let L be the original physical source basis, R its saturated
rank55 descent basis and S=R L. The EXACT original quotient Gram G_Q gives

    trace(G_Q^(-1)S S^T)<=2^1554.

The largest positive operator eigenvalue is at most its trace. Consequently
||v||<=2^777||u||_Q, and the claimed bound follows by the triangle
inequality. The evidence checks the rational power inequalities before
printing logarithms; no floating cancellation decides them.

For any intersection sublattice with coordinate map U into the original
rank55 basis, its Gram is U G_Q U^T. In particular index one gives the same
lattice Q in different coordinates. The coefficient norm above is explicitly
compared with that original norm and is never substituted for it.
No asymptotic conclusion follows from this single-order uniform bound.
