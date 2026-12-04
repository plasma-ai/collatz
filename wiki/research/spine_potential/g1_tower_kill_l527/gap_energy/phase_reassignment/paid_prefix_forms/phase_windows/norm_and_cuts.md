---
name: research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/phase_windows/norm_and_cuts
desc: Full original-source normalization, the paid mixed-phase replay, and the unchanged reset obligation.
tags: []
sources: []
created: 2026-10-28T18:35:00Z
updated: 2026-10-28T18:35:00Z
---

# research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/phase_windows/norm_and_cuts

***

## Complete positive source and its norm

Write the complete anchor rows as

    q^(D_i)u_i+A_i=2^(k_i)u_(i+1),
    D_i=d_i+o_i,  k_i=G_i+d_(i+1),  q=3,  A_i>0 odd.
    P_n=sum_(i<n)D_i,  K_n=sum_(i<n)k_i,
    T_i=2^(K_i)q^(P_n-P_(i+1))A_i,
    q^(P_n)u_0+sum_(i<n)T_i=2^(K_n)u_n.

These are complete exit-to-exit clocks even though the source is the anchor
bank u_0. An exit-bank identity has different source and endpoint multiplier
factors. Let g_n be the full gcd of all n+2 original coordinates, including
the negative endpoint. It is odd. Let out remove all factors 2 and q, and
Phi=log2 H-sum log2 out on the primitive relation. Positivity makes the
endpoint the largest absolute coordinate. Direct normalization gives

    Phi_n=K_n-log2 out(u_0)-sum_i log2 out(A_i)
           +log2(q)[v_q(u_n)-v_q(g_n)]
           +(n+1)log2 out(g_n).

Since g_n divides u_n, the last two terms are nonnegative. On an actual H1
tail, the held geometry gives 3d_(i+1)>2G_i and
lambda_i=k_i-log2 A_i>delta k_i, delta=1-3log2(3)/5. Hence

    Phi_n>=sum_i lambda_i-log2 u_0>delta K_n-log2 u_0.

The difference from summed luck is not merely a source constant:

    Phi_n-sum_i lambda_i+log2 u_0
      =log2(q)[v_q(u_0)+sum_i v_q(A_i)+v_q(u_n)-v_q(g_n)]
        +(n+1)log2 out(g_n).

For the shortcut source 21819, the complete anchor rows are

    9*5455+1=8*6137,
    9*6137+63=2048*27,
    3^4*5455+9+8*63=2^14*27.

Their full gcd is 9 and the omitted norm ratio is exactly
2^Phi*5455*1*63/2^14=27. The same rows give
out(9+8*63)=19<8*out(63)=56. Stripping multiplier powers and then grouping
therefore does not preserve the proposed outside-factor lower bound.

## Fully paid mixed-phase operation

For a primitive grouped arc x+t=z, choose h different from 0,x,z and put
a=x-h, b=z-h. Use all three triples

    (x,-h,-a),  (a,t,-b),  (h,b,-z).

Their full gcds g_1,g_2,g_3 are pairwise coprime. With

    h=g_1 g_3 r,  a=g_1 g_2 s,  b=g_2 g_3 v,
    G=out(g_1 g_2 g_3),  V=out(r s v),

[[theory/g1_tower/L3871_paid_two_bank_circuit/_index|L3871]] gives the exact
norm ratio

    product Norm(primitive vertices)/Norm(primitive arc)
       =product H_vertices/(H_arc G V^2).

For the original consumer, D is Phi of the complete ungrouped original
relation minus the sum of all three vertex Phi values. It is not the
difference from the grouped arc and not the difference from one selected
vertex. Set S to the sum of all primitive vertex log heights.

The retained positive stair has h=16, fourteen rows, K=287 and P=266.
Choosing h_split=out(x)*2^84*3^(v_3(x)-53) makes one primitive vertex

    (3^53,-2^84,2^84-3^53).

That vertex has Phi approximately 8.905077 and log height 84.003013. Its
isolated epsilon=1/64 price looks favorable. Paying the connector and the
other two vertices reverses the comparison:

| Exact finite path | K | P | Original Phi | Isolated selected price | Full D | Full S | D+S/64 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Positive stair, fourteen rows | 287 | 266 | 2.906897 | -4.685633 | 1359.319032 | 1402.484191 | 1381.232847 |
| Negative toll, eight rows | 152 | 140 | 0.797321 | -6.795209 | 695.712597 | 740.462719 | 707.282327 |
| Multiplier five, eight rows | 152 | 140 | 0.076069 | -2.568029 | 902.350236 | 952.541866 | 917.233703 |

The exact regenerated output is authoritative for rounded displays; the
multiplier-five selected vertex uses 5^53 and 2^123. The circuit checker keeps
every original toll's index, sign, binary clock, phase, source and endpoint;
all three gcd refunds; all residual outside factors; an integer Bezout lift
back to the original columns; and its absolute coefficient mass. It verifies
the exact price identity. Each retained example satisfies D>K/20 by an exact
integer comparison, so these examples do not supply the needed positive-toll
margin. They are finite failures of this chosen split, not a universal barrier.

## Signed cuts and the unchanged reset obligation

[[theory/g1_tower/L3874_signed_cut_capacity/_index|L3874]] keeps the full
cut price and proves finiteness when rewarded pieces have length at least
two. Its threshold-zero harmonic counterexample is an exact boundary failure.
Its disjoint two-view example shows why summing signed corrections before
charging their individual supports is invalid. Finiteness by itself gives
no useful rate for a moving bank.

For positive toll, 3^P M+C=2^K u with C>0 gives 3^P M<2^K u.
A retained interval ending at K in L3874 must have phase
a>=(K-1-log2 M)/log2(3), so

    P-a < (log2 u+1)/log2(3).

Thus the possible phase saving is bounded by the endpoint size, not by the
fixed source alone. The sign is essential.

The original resource and clocks in
[[research/spine_potential/g1_tower_kill_l527/gap_energy/completion_and_depth|completion and depth]]
are retained. At exit bank B_i put X_i=P(B_i), v_i=bit_length(A_i),
rho_i=(k_i-v_i-s)_+, g_i=rho_i-p o_i, and J_i the exact common-cut high profile.
Keep both residual quantities:

    sigma_i=X_i-g_i-J_i>=0,
    R_i=X_(i+1)-p d_(i+1)-J_i.

For p=1/100, delta'=1-3log2(3)/5-p and N=K_j, the held implication is

    0<=X_j<=X_0-delta' N+(s+1)j+sum_(i<j)R_i.

The exact unshifted identity is

    sum R_i=X_j-X_0+delta' N+Xi+sum(sigma_i+zeta_i)
            -s j-sum theta_i,
    theta_i=v_i-log2 A_i,  zeta_i=(v_i+s-k_i)_+,
    Xi=alpha(F-2N/5)+(alpha-1+p)E+sum TD_i,
    F=sum d_(i+1),  E=sum(G_i-o_i),
    TD_i=G_i+(alpha-1)o_i-log2 A_i,  alpha=log2(3).

An independent liminf sum R_i/N<delta' would contradict H1 because j=o(N).
The necessary lower identity does not prove such an arithmetic upper argument
impossible. No such upper estimate is supplied here.

The [[research/spine_potential/g1_tower_kill_l527/complete_row_spatial_moments/_index|complete-row spatial-moment diagnostic]]
retains its ordered source terms and both cut fluxes. Its summable low-strip
cost on an irregular formal H1 profile refutes an infinite-expenditure step
in that scalar budget, not every arithmetic restriction on the high tail.
Likewise [[theory/g1_tower/L3613_late_phase_inventory/_index|L3613]] excludes
literal high-phase terminal inventory; it does not exclude fully corrected
mixed-phase operations.

## Verification scope

The exact evidence reconstructs the deep nineteen-row and CRT two-row paths
from their retained constructors, checks every prefix, and repeats the
operation in both control charts. The respective complete (K,P) pairs are
(9771,9749) and (417,160). Their sources are 10289 and 856 bits. They are not
stair realizers. The full norm formula above is proved by normalization and
checked on all positive prefixes in the retained paths. No estimate on one
infinite H1 source is inferred from the finite sample.
