---
name: theory/models_computation/pair_trace/L9193_prefix_recharge_boundary/_proof
desc: "Complete argument and scope for L9193."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/models_computation/pair_trace/L9193_prefix_recharge_boundary/_proof

***

For the positive odd map S(x)=(3x+1)/2^a, a=v_2(3x+1), write
x_i=S^i(y), A_i=sum_(j<i)a_j, c_i=3^i/2^A_i, L_i=x_i/c_i,
w_i=L_i^(-2), and tau for the first hit of 1. The inverse operator is
(P_a f)(x)=(3/2^a)^2 f((2^a x-1)/3) when its predecessor is a
positive odd integer, and zero otherwise; P=sum_(a>=1)P_a.
All sums over sources or endpoints below are over positive odd integers.
Every inverse term retains its whole affine carry and terminal oddness.
The identity L_(i+1)=L_i(1+1/(3x_i)) gives L_i>=y and the limit
L(y)=lim_i L_i(y) in [y,infinity].

For N<tau put

    O_N=sum_(i<N)w_(i+1)a_i,
    F_i=v2((3-2^a_i)x_i+1),
    R_i=F_(i+1)-F_i+a_i,
    B_N=sum_(i<N)w_(i+1)R_i.

L9189's Abel identity is exact:

    B_N=O_N+w_N F_N-w_0 F_0
        +sum_(i<N)(w_i-w_(i+1))F_i.                 (A1)

The lower inequality is:

    B_N >= w_N(A_N+F_N)-w_0 F_0.                  (A2)

The proposed truncated upper inequality B_N<=(9/2)O_N is **false**. At y=3,N=1,

    x=(3,5,1), a=(1,4), F=(2,6), w_1=9/100,
    R_0=5, B_1=9/20, O_1=9/100,
    (9/2)O_1=81/200 < 90/200=B_1.

L9189's upper comparison concerns the **whole** occupation O_y, allowing
the run entered at a recharge to burn its fuel later; it does not assert
the truncated version.

This is not repairable by increasing a universal prefix constant. For
h=8m+3 and y=(2^(h+2)-5)/3 the actual first valuations are 2,1, with
x_1=2^h-1, F_0=3, F_1=h. Consequently

    B_1/O_1=(h-1)/2 -> infinity.                  (A3)

The following finite-prefix repair is **proved**:

    B_N <= (9/2)O_N+(9/4)w_N F_N.                (A4)

Proof: completed constant-a runs have L9189's whole-run payment. Let j<=N
start the current run, so a_j=...=a_N=a. Its entry recharge is at most
w_j F_j, and exact fuel transport gives

    F_j=(N-j)a+F_N.

Every weight through this run is at least (4/9)w_j, as in L9189.
Therefore its already consumed fuel costs at most (9/4) times the
occupation of that part of the run; its unused part costs at most
(9/4)w_N F_N. If j=N, the consumed part is empty and the same bound
holds. There is no entry charge for j=0. Summing gives (A4).

The terminal term cannot be erased: (A3) is an actual family detecting
exactly that omission. These repairs preserve the same source, clock,
cofactor, and complete valuation history.

## Sustained creation and payment equivalence

Put rho_a=1/(2^a-3), E_i=log2|x_i-rho_(a_i)|-F_i, and write

    G_N=log2(3)sum_(i<N)w_(i+1)-w_N E_N.

L9192 gives B_N=G_N+D_N and |D_N|<=C(y) on nonrepeating ordinary
segments. Combining with (A2) proves

    G_N >= w_N(A_N+F_N)-w_0 F_0-C(y).             (A5)

There is also the exact size bound:

    E_N <= N log2(3)-(A_N+F_N)+log2 L_N
           +log2(1+1/x_N).                       (A6)

It uses |x_N-rho_(a_N)|<=x_N+1 and the exact affine identity for x_N.
No asymptotic or probabilistic input is hidden here.

For a divergent source, w_N>=L(y)^(-2)>0 and A_N>=N. Hence G_N is
unbounded above by (A5). A proposed payment

    G_N <= Phi_0-Phi_N+K,    inf_N Phi_N > -infinity

would exclude divergence of that source. Conversely, a source reaching 1
has only finitely many nonabsorbed terms. For a source entering any other
positive cycle, E_N is eventually periodic and w_N decays geometrically,
so G_N is bounded. Choosing Phi_N=-G_N, with an appropriate constant and
stopping convention at tau, gives an existence certificate.

**Standing: proved characterization, not an impossibility theorem.**
For a fixed source, existence of such a bounded payment is equivalent to
that source not diverging, at the retained L6000 scope. The converse
Phi=-G has not supplied an explicit lower bound independently of that
conclusion. Target equivalence cannot invalidate an attempted constructive
proof of the target. This equivalence leaves constructive nonlinear payments available.

**[GAP COFACTOR]: open.** The missing input is a proved lower bound for
an explicitly constructed history account paying G_N, or an equivalent
same-source bound on B_N. It is not known false. Specific nonlinear accounts must be tested on their own inequalities.
