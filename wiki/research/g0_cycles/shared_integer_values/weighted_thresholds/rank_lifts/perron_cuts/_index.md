---
name: research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/perron_cuts
desc: Perron carry budgets telescope in rank-gap radix coordinates; exact unit-source witnesses refute two mixed-prime sign suppliers, leaving the coupled terminal-zero exclusion open.
tags: []
sources: []
created: 2026-10-27T19:20:00Z
updated: 2026-10-27T19:33:17Z
---

# research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/perron_cuts

[[research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/_index|..]]

[[research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/perron_cuts/evidence/_index|evidence/]]: Reconstruct rank-gap refinements on twenty sources, certify both mixed-cut sign failures exactly and check the terminal binary/ternary rectangles on eight integer controls.

***

The target is exclusion of every nontrivial positive ordinary Collatz
cycle. The
[[research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/_index|minimal shared-rank construction]]
supplies exact changing lifts but leaves zero absorption open. A Perron
weight gives a concrete cut budget. Its linear charge is an identity;
mixed-prime curvature and squared threshold actions have both signs
even on literal positive unit sources whose relevant floors all pass.
These failures concern the specified suppliers, not all nonlinear cuts.

All proofs and finite checks here are author-recorded. No whole-target
exclusion, independent tier or weaker-keystone ruling is asserted.

## Exact Perron budget and its lost information

For one actual connected source write

    (A_m v)_i=2^e_i*v_(i+1)-m*v_i,  A_m*y=c*1,
    E=sum e_i, K=number of rows, r=2^(E/K),
    S_i=sum_(j<i)e_j, w_i=2^S_i/r^i,
    Phi(v)=sum_i w_i*v_i, W=Phi(1).

The equality w_i*2^e_i=r*w_(i+1), including closure, proves

    Phi(A_m v)=(r-m)*Phi(v),
    Phi(y)=c*W/(r-m).

For the actual lift h_M and row residual k=(A_m*h_M-c*1)/M,

    Delta_M=Phi(y-h_M)=-M*Phi(k)/(r-m),
    Delta_(pM)=Delta_M-M*Phi(t),  h_(pM)=h_M+M*t.

Monotonicity is along divisibility refinements. On the all-floor
survival domain y-h_M is coordinatewise nonnegative; there Delta_M=0
is equivalent to absorption. For positive c one has r>m and
Phi(k)<=0 on that domain. For positive sources with negative forcing r<m,
the sign of Phi(k) is reversed.

The converse from a nonnegative scalar deficit to all rank floors is
false. For the unit word(1,1,3), atM4,

    y=(19,31,49)/5, h=(3,7,9), y-h=(4,-4,4)/5.

The first gap12/5 is below its required floor4, but with r=32^(1/3),

    Delta_M=4*((r-1)^2+3)/(5*r^2)>0.

The initial rank inequality c/(r-m)>=3+2*sum_j j*w_sigma(j)/W
is necessary for a nontrivial ordinary source. It is not a strict
contradiction on all rational unit sources: word(1,1,1,1,4), with
y=(211,323,491,743,1121)/13, passes every initial rank floor.

[[theory/g0_cycles/L2905_ordinary_edge_projection_obstruction/_index|L2905]]
obstructs one specified family of pointwise feature potentials. It does
not apply merely because Phi is linear: these weights depend on the
whole word and phase. Likewise
[[theory/g0_cycles/L2182_finite_window_monotonicity/_index|L2182]]
assumes a finite-window additive potential monotone on every sufficiently
large odd input, not a source-conditioned rank functional.

## Rank-gap digits and the exact cost of absorption

Let sigma be the actual increasing order, use odd lower bound L, and put

    h0_sigma(j)=L+2j,
    a_0=(y_sigma(0)-L)/2,
    a_j=(y_sigma(j)-y_sigma(j-1))/2-1, j>0,
    (Pv)_sigma(j)=sum_(s<=j)v_s.

[[theory/g0_cycles/L2601_rank_gap_radix_terminal/_index|L2601 proves]]
the exact representation, for admissible M=2d,

    h_(2d)=h0+2P*rho_d(a),
    b=(a-rho_d(a))/d,
    t=P*rho_p(b) for refinement by p in {2,3}.

Here rho denotes the least nonnegative integer representative of a
rational residue. All floors pass exactly when a-rho_d(a)>=0
coordinatewise. The incoming and outgoing row calculations select the
same threshold digits; changing the prime order supplies no independent
second collection of carries.

With gamma_j=sum_(s>=j)w_sigma(s)>0,

    Delta_(2d)=2*sum_j gamma_j*(a_j-rho_d(a_j)),
    sum_path M*Phi(t)=Delta_start-Delta_end.

At integer absorption the total charge equals the entire initial
deficit. The two paths from M to6M both charge Phi(h_(6M)-h_M).
Adding both charges counts that increase twice. A lower bound exceeding
this budget would require an additional theorem about permitted
row-coupled rank digits; the identities do not supply it.

Under clearing y -> qy at unchanged L and word, the threshold data change by

    a_0 -> q*a_0+(q-1)*L/2,
    a_j -> q*a_j+(q-1), j>0.

Thus the floor-dependent deficit is not simply scale covariant. The
offset-five17-cycle absorbs, while its unit normalization fails a floor.
That integrality distinction does not establish the unknown ordinary
unit exclusion.

## Two failed mixed-prime signs

At modulus M=2d put n_j=rho_6(b_j). The mixed curvature is

    C_M=Phi(h_(6M)-h_(2M)-h_(3M)+h_M)
       =M*sum_j gamma_j*f(n_j),
    f(n)=n-(n mod2)-(n mod3).

For a nonlinear repair square each actual threshold jump before summing.
The two path actions are

    Q_23=M^2*sum_j gamma_j*((n_j mod2)^2+4*floor(n_j/2)^2),
    Q_32=M^2*sum_j gamma_j*((n_j mod3)^2+9*floor(n_j/3)^2).

Their difference is M^2*sum_j gamma_j*g(n_j). The full tables are

| n | 0 | 1 | 2 | 3 | 4 | 5 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| f(n) | 0 | -1 | 0 | 2 | 3 | 2 |
| g(n) | 0 | 0 | 0 | -4 | 6 | 4 |

The following are actual closed rational sources for m3,c1, with
distinct values above three. All four listed-modulus floor systems pass.
Nevertheless both signs occur for each functional.

| Unit source | M | q | C_M | (Q_23-Q_32)/M^2 |
| --- | ---: | ---: | --- | --- |
| Offset-five17-cycle normalized by five | 2 | 5 | (67,68) | (41,42) |
| Closed29-row word from ordinary903 | 12 | 1738366812781 | (-598,-597) | (-24,-23) |

The first row passes the floors at2,4,6,12; the second at12,24,36,72.
The words, in the phases used by Phi, are respectively

    (1,1,1,1,1,2,1,1,2,1,2,3,2,1,1,1,5),
    (1,1,2,5,1,1,1,4,1,2,1,1,2,1,1,1,2,3,1,1,2,1,2,1,1,1,1,1,3).

The
[[research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/perron_cuts/evidence/_index|exact evidence]]
reconstructs the cyclic source and every lift, and certifies these
strict enclosures by rational interval arithmetic. The root brackets
for r, divided by4294967296, are respectively
(12914164821,12914164822) and (12896020547,12896020548).
Integer powers certify the brackets; each signed term2^S_i*r^(-i)*v_i
is then bounded outward. No floating tolerance decides a sign.

These examples refute either uniform sign on the stated rational-unit
survival domain. They are not ordinary integer countercycles. A stronger
ordinary-only hypothesis remains outside the refutation.

## Terminal geometry and the remaining coupled link

For nonzero nonnegative integral a choose dyadic d with
d<=max a<2d. AtM2d, L2601 gives

    h_M!=y, h_(2M)=h_(3M)=h_(6M)=y,
    floor(a_j/d) in {0,1},
    C_M=-Delta_M<0, Q_23-Q_32=0.

The first step of either path uses the same zero/one threshold vector;
the second step is zero. An all-zero initial a is already absorbed.
This terminal rectangle exists for every integer profile satisfying
the rank bounds, independently of its row dynamics.

The useful remaining incidence, with L3, is

    B*a=u, B=A_3*P, u=(1-A_3*h0)/2.

P is unimodular up to rank permutation, so abs(det B)=abs(2^E-3^K).
If row i joins source rank s to target rank t, its expression is

    (B*a)_i=2^e_i*sum_(j<=t)a_j-3*sum_(j<=s)a_j.

Nonnegative integer solutions are exactly the ordinary nontrivial
sources in that word/rank cell: the positive gaps impose the order,
and odd values make the row exponents exact valuations. The refinement
identity preserves

    B*rho_d(a)+d*B*b=u.

**[GAP 1]** Use these signed prefix incidences and the positive literal
unit to exclude every terminal zero/one profile on the actual ranks.
This is equivalent to the original target. No invariant or inequality
with that scope is proved. The scalar budget and two tested sign rules
do not supply it, and neither finite quotient membership nor separate
threshold radix digits restore the missing coupling.

## Literal controls and scope

The exact checks include both incidences on the eight integer controls.
Their last dyadic terminal rectangles start at the following M values.

| Source | m | c | M |
| --- | ---: | ---: | ---: |
| Trivial through1 | 3 | 1 | already zero at2 |
| Through5 for3x-1 | 3 | -1 | 2 |
| Through17 for3x-1 | 3 | -1 | 16 |
| Through13 for5x+1 | 5 | 1 | 32 |
| Through17 for5x+1 | 5 | 1 | 8 |
| Offset-five through19 | 3 | 5 | 16 |
| Offset-five through187 | 3 | 5 | 256 |
| Offset59 through217 | 3 | 59 | 128 |

For3x-1 the forcing and r-3 are negative. For5x+1 the Perron
factor is r-5; its native row-selected smooth refinement is2/5.
The actual binary/ternary profiles are also checked, but these two
multiplier-five row matrices have determinant3 and are singular
modulo3. The m3 incoming-digit formula cannot be transferred to them.
Their actual source still selects compatible ternary classes.

At offsets5 and59, ternary row selection remains unique but c differs.
These integer sources absorb, and normalizing c to one changes the
lattice by the displayed affine transformation of a. The trivial source
uses L=1 and has a=0. No control is excluded. Ordinary integrality must
hold for the same actual values in both incident equations, not merely
for independent edges or compatible residues.

The completed implication is: a nontrivial ordinary cycle gives a
nonnegative integer solution of the coupled incidence; that solution
has the terminal shape above. The missing prohibition remains open.
