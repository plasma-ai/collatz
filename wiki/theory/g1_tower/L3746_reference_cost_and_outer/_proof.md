---
name: theory/g1_tower/L3746_reference_cost_and_outer/_proof
desc: The literal source references are nested triangular sections, whose positive innovations and signed original-graph comparisons obey a precise across-cut identity.
tags: []
sources: []
created: 2026-10-28T13:08:06Z
updated: 2026-10-28T13:08:06Z
---

# theory/g1_tower/L3746_reference_cost_and_outer/_proof

***

This is an author-recorded proof. All integrals use normalized Haar measure.
Fix the original source, let f_t(u)=u^x_t and p_t=x_t mod 2, and keep odd
a>=3 and toll c=+-1. Write L_K(f) for lower triangular convolution and J for
the lower shift. The literal reference is

    R_K=f_0(u^2)I+J[(I-P)L_K(f(u))+u^c P L_K(f(u^a))].                 (1)

The source identity of L3745 is L_K(f(u^2))=R_K+Q_K, where
Q_K=J[P L_K(d)-L_K(pd)] and d_t=f_t(u)-u^c f_t(u^a). The second selector
acts on lags, not input columns.

## Nested reference minimization

The matrices (1) are leading sections of one lower triangular matrix. For
A_K=I+R_K*R_K define

    B_K=A_K^(-1), tau_K=1/(e_0*B_K e_0),
    g_K=tau_K B_K e_0, V_K=B_K-g_K g_K*/tau_K.                       (2)

These symbols refer to the reference within this section. The vector g_K
uniquely minimizes h*A_K h subject to h_0=1. On the subspace h_0=0, V_K
is the constrained inverse; V_K e_0=0 and 0<=V_K<=I.

Write R_(K+r)=[R_K,0;C,D]. Every admissible extended vector has old part
g_K+z with z_0=0 and new part w. Its energy is

    tau_K+z*A_K z+||w||^2+||Cg_K+Cz+Dw||^2.                         (3)

The linear term in the old energy vanishes by the constrained normal equations.
Eliminating z and w in (3), or substituting their normal equations, gives

    Gamma=I+DD*+CV_K C*, Y=Cg_K,
    z=-V_K C*Gamma^(-1)Y, w=-D*Gamma^(-1)Y,
    tau_(K+r)=tau_K+Y*Gamma^(-1)Y.                                 (4)

Gamma is positive definite. Thus the reference costs and their logarithms are
nondecreasing. This derivation uses triangularity; Toeplitz structure is not
needed.

For zero-based new-row indices i,j the entries are

    C_ij=(1-p_(K+i-1)) f_(K+i-j-1)(u)
            +u^c p_(K+i-1) f_(K+i-j-1)(u^a),
    D_ii=f_0(u^2),
    D_ij=(1-p_(K+i-1)) f_(i-j-1)(u)
            +u^c p_(K+i-1) f_(i-j-1)(u^a),  i>j.                  (5)

The new block keeps the original graph origin and shifts the row selector.
Replacing it by R_r with its selector reset changes the problem.

## Same-cut comparisons and actual innovations

Restore subscripts R for the reference quantities. Put
A=I+L_K(f(u^2))*L_K(f(u^2)), Delta=A-A_R, and tau=1/(e_0*A^(-1)e_0).
The normalized determinant identity of L3745 gives

    tau/tau_R=det(I+B_R Delta)/det(I+V_R Delta).

The resolvent identity also gives

    q=g_R*(I+Delta B_R)^(-1)Delta g_R/tau_R=1-tau_R/tau,
    tau/tau_R=1/(1-q).                                            (6)

To verify the first equality, write
A^(-1)=B_R-B_R(I+Delta B_R)^(-1)Delta B_R and apply e_0 on both sides.
No sign is prescribed for q or for log(tau/tau_R).

Let T_K and T_R,K be the integrated logarithms of the actual and reference
costs, delta_K=T_K-T_R,K, I_K=T_(K+1)-T_K and
I_R,K=T_R,K+1-T_R,K. Haar invariance identifies the actual integral at u^2
with that at u. Then (4) and subtraction give

    I_R,K>=0,
    I_K=I_R,K+delta_(K+1)-delta_K,
    T_N=log 2+sum_(K=1)^(N-1) I_R,K+delta_N.                       (7)

In particular, a small signed comparison at one cut does not pay the growing
reference term.

At source 3, K=5 and u=-1, exact normal equations give

    tau_R,5=25/6, tau_5=89/34, tau_4=34/13,
    tau_5/tau_R,5=267/425<1,
    tau_5/tau_4=1157/1156>1, q=-158/267.                            (8)

The two logarithms in (8) therefore cannot be identified. The failure persists
after Haar integration: at source 3 and K=3 both relevant parities are odd,
so Q_3=0 at every u. The signed comparison is identically zero, whereas

    tau_2=5/2, tau_3(u^2)=3-(2/5)cos(2 theta),
    integral log(tau_3/tau_2)=log((15+sqrt(221))/25)>0.               (9)

The three-row formula follows by removing the common phase and time shear,
then solving the normal equations for coefficients 1,1,u^kappa with
kappa=x_2-2x_1+x_0. Equation (9) uses kappa=1 before the u^2 pullback.

## The weighted spectral comparison

If A_R=C C* is a Cholesky factorization, put
H=C^(-1)A C^(-*) and v=sqrt(tau_R) C^(-1)e_0. Then ||v||=1. For eigenvalues
theta_j>0 and weights w_j=|<v,e_j>|^2,

    tau/tau_R=[sum_j w_j/theta_j]^(-1).                            (10)

Indeed e_0*A^(-1)e_0=v*H^(-1)v/tau_R. If
G=sum_(theta_j<1) w_j(1/theta_j-1) and
L=sum_(theta_j>1) w_j(1-1/theta_j), then

    log(tau/tau_R)=-log(1+G-L).

Thus an unweighted eigenvalue count cannot replace the constrained comparison.
Along A(r)=A_R+r Delta, its constrained minimizer satisfies

    g'_r=-V_r Delta g_r,
    (log tau_r)'=g_r*Delta g_r/tau_r,
    (log tau_r)''=-2g_r*Delta V_r Delta g_r/tau_r
                    -(g_r*Delta g_r/tau_r)^2<=0.                  (11)

Differentiate A(r)g_r=tau_r e_0 and g_(r,0)=1 to obtain these identities.
They bound the signed comparison by its endpoint tangents, without supplying
the missing same-source upper estimate.

The [feedback construction](feedback_scope.md) proves the pointwise limitation
on the reference. The [common outer construction](common_outer.md) proves the
complete energy identity and its exact three-term limitation.
