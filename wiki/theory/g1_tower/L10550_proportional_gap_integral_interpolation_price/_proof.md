---
name: theory/g1_tower/L10550_proportional_gap_integral_interpolation_price/_proof
desc: "Exact source/image indices and the rank15 A image impose a necessary dyadic price."
tags: []
sources: []
created: 2026-10-28T20:00:00Z
updated: 2026-10-28T20:00:00Z
---

# theory/g1_tower/L10550_proportional_gap_integral_interpolation_price/_proof

***

Throughout, a is 3 or 5, F=Q(t), t^20=2, O=Z[t], alpha=log2(a),
q=t^26/a, z0=t^295/a^11, z1=t^275/a^10=beta z0, beta=a/2.
Take an integer h>=6 and set m=floor(18h/5), D=floor(h/6),
delta=-D,...,D+1.
The actual safe sources (A_delta,B0_delta,B1_delta), their weights
W_delta=2^(X_delta-Xmin) repeated twenty times, and their full integral
image N are those of L3693/L3695. In particular Xmin=(187/25)alpha h^2+O(h).
The five fixed rational descent equations on A define K5 of dimension15.
Identify Q with {source in N: A in K5}, always with the least weighted
Euclidean norm over its real input lifts. Its A-null lattice Q0 is identified
with T={(b0,b1):(0,b0,b1) in N}; P=Q/Q0 has its induced quotient metric.
O_dual denotes the trace dual of O, whereas Q_dual uses this Euclidean metric.
Theta(z)=sum_(j>=0)q^binom(j,2) z^j.

The source construction and all finite tests retain both multipliers.
Changing eta reverses the final affine C, without changing these source
lattices. These auxiliary conclusions do not exclude the bounded-depth
control cycles or prove a fixed-tape exclusion. Only the conditional integer
consumer uses the same original positive integer bank at every prefix.

For a source row w and an integral basis L of N, form W whose twenty
rows are t^j w in coefficient coordinates and M=W L^-1. The coefficient
lattice {gamma: gamma M is integral} is the dual of the lattice generated
by the columns of M. An exact denominator clearing followed by HNF and
inverse transpose therefore computes N intersect Fw, including every prime.
If gamma_i are its coefficient lattices for three F-independent w_i, then
[N:direct_sum_i(N intersect Fw_i)] equals
|Norm det(w_i)| product_i covol(gamma_i)/covol(N).
These are coordinate covolumes; no change of the original quotient metric
is made when the descended sublattice is subsequently measured.

Use the complete grid K={1-r,...,r}, r=h-D, x_k=q^-k and the
compressed c_prime,k and U_prime,k of L10549. The full-source attempt
uses a rank3 polynomial module, retaining U_k:

    M_K={ (A(X),B0(X),B1(X)) in F[X]^3:
             B1(x_k)-c'_k B0(x_k)-U'_k A(x_k)=0 for k in K }.

There is an exact degree-aware basis construction. Start with the three
coordinate rows. At a new node x, evaluate the three row residuals
delta_i. Choose a nonzero pivot of least row degree, replace each
other row E_i by E_i-(delta_i/delta_p)E_p, and replace E_p by
(X-x)E_p. At every stage these rows are a basis of the exact module
for the nodes already processed, and their determinant is the product
of X-x over those nodes. Proof: the previous determinant is nonzero
at the new, distinct node, so at least one residual is nonzero.
The residual condition on a polynomial combination is exactly the
divisibility of its pivot coefficient by X-x after the other rows
are eliminated. This proves both generation directions, as well as
the determinant identity. It does NOT prove integrality of the pivot
divisions or a useful coefficient-height estimate.

The retained three-source interpolation evidence evaluates this basis at beta. If its three
field rows are w_i, it takes the COMPLETE source lines

    N_i=N cap Fw_i, N'=N_1 direct-sum N_2 direct-sum N_3,
    Y'=N' cap {A in K5}.

The evaluated determinant is nonzero: equality beta=q^-k would
contradict the independent 2 and a valuations. Thus the sum is direct. Each
line is saturated separately in N; the sum need not be saturated.
That distinction is measured exactly, including every prime. The
source-line coefficient ideals are computed by the exact dual-HNF
intersection construction. The exact source index is the product
of their covolumes times |Norm det(w_i)|, divided by covol(N).
For the five-equation image D, the exact-sequence formula

    [Y:Y']=[N:N']/[D(N):D(N')]

computes the descended index using only a five-dimensional image.
This avoids an enormous determinant of a transformed rank55 kernel.
No rounded determinant or estimated HNF index is used.

At a3,h6 the degree profile is(4,3,3). Increasing and center-out node
orders give the same complete index: log2[N:N']=47351.610 and
log2[Y:Y']=43093.610. The true Q mean log is52.321, whereas Y' has
mean835.841. At a5,h6 the corresponding descended mean is1105.330
against the actual mean76.704. These are finite failures of the
proposed cheap-basis certificate, not cofinal refutations of all
matrix interpolation.

The missing arithmetic is visible already in the A coordinate. The
three a3,h6 lines have scalar two-orders851,852,852 in their A
images, while the actual first-source ideal has order0. There is a
cofinal necessary condition for any proposed family with such a loss.
If an actual full source sublattice N'_h has, for an integer ell_h>=0,

    pr_A(N'_h) subset 2^(ell_h) O,

then L10542's bounded two-primary part of n_A, the rank15 A image
and the exact covolume in L10546 give

    [Y:Y'] >=2^[15ell_h-O(1)],
    log2 lambda55(Q'_h)
       >=(53/165)alpha h^2+(3/11)ell_h-o(h^2).        (D2)

Here Q' has the SAME original quotient norm as Q, restricted to Y'.
Indeed the A image of Y contains n_A(O cap K5), whereas that of Y'
lies in 2^ell_h(O cap K5). The index of these fixed rank15 lattices
at2 proves the first inequality. The covolume of Q' is that of Q
times [Y:Y']; the volume bound for its last minimum proves the second.
Consequently a Q55 certificate of this kind must have

    limsup ell_h/h^2 <=(88-53log2(3))/45,

about0.088822. This is a proved NECESSARY condition; no finite table
is used to assert a cofinal lower bound on ell_h for the tested rows.
It identifies how little loss of the original A image is affordable.

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/integral_interpolation|The interpolation research page retains the tested repairs and their remaining coefficient gap]].
