---
name: theory/g1_tower/L3745_source_lag_transport/_proof
desc: Exact lag selectors, defect rank and the complete new constrained metric preserve the literal source and both determinant normalizations.
tags: []
sources: []
created: 2026-10-28T10:39:13Z
updated: 2026-10-28T10:39:13Z
---

# theory/g1_tower/L3745_source_lag_transport/_proof

***

Fix one positive integer n, odd a>=3 and c in {1,-1}. For its shortcut
orbit x_t put p_t=x_t mod 2 and f_t(u)=u^x_t. Retain a,c until the
specialized examples. The source identity is

    f_(t+1)(u^2)=(1-p_t)f_t(u)+u^c p_t f_t(u^a).       (1)

This is an identity at the same u, not between independent phases.
For a length-K list v let L(v) be its lower triangular Toeplitz matrix,
J the lower shift, P=diag(p_t), and d_t=f_t(u)-u^c f_t(u^a). Then (1)
gives

    L(f(u^2))=f_0(u^2)I+J[L((1-p)f(u))+u^c L(p f(u^a))].

Set

    R=f_0(u^2)I+J[(I-P)L(f(u))+u^c P L(f(u^a))],
    Q=J[P L(d)-L(p d)].

Subtracting the two displayed expressions proves L(f(u^2))=R+Q.
The entries of Q are

    Q_(t+1,j)=(p_t-p_(t-j))d_(t-j),  0<=j<=t<K-1.     (2)

Right multiplication by P selects the input-column index j. The
operator L(p d) selects the lag t-j. Thus J[P,L(d)] is generally a
different matrix. The [evidence](evidence/_index.md) retains a direct
mixed-prefix counterexample to that replacement.

## The block entering the causal innovation

Use the K-to-K+r block notation of
[[theory/g1_tower/L3744_causal_graph_innovations/_proof|L3744's exact update]].
Define C^-_(i,j)(v)=f_(K+i-j-1)(v), and let P_R have diagonal
p_(K+i-1), for 0<=i<r and 0<=j<K. Equation (1), entry by entry, gives

    C(u^2)=(I-P_R)C^-(u)+u^c P_R C^-(u^a)+Q_C,
    (Q_C)_(i,j)=(p_(K+i-1)-p_(K+i-j-1))d_(K+i-j-1).  (3)

The lower right block is D(u^2)=L_r(f(u^2)), starting at f_0, not f_K.
Therefore the actual innovation covariance remains

    Gamma=I+D(u^2)D(u^2)*+C(u^2)V_K(u^2)C(u^2)*.

Neither separate branch minimization nor a fresh-source covariance
is substituted for this coupled expression.

## Size and rank of the literal defect

For a positive state, (a-1)x_t+c is nonzero. The two monomials in d_t
are distinct, so integral_u |d_t|^2=2. Summing (2) over all entries
counts each unlike-parity pair among times 0,...,K-2 exactly once.
If E and O are their parity counts, this proves

    integral_u ||Q||_F^2=2EO.                         (4)

For h=1-s, the j=0 contribution in (2) vanishes and only j=1 remains.
Consequently integral ||Qh||^2 equals twice the number of parity
switches on these times. This short-filter identity says nothing
about the weighted defect Qg_K with a growing, u-dependent g_K.

Suppose K=2D+2 and the sole even time among 0,...,K-2 is D. Then

    Q=d_D J^(D+1)-e_(D+1)e_D* L(d).                  (5)

Rows D+2,...,2D+1 have independent pivots d_D in columns 1,...,D.
Row D+1 is supported in those same columns, and all earlier rows
vanish. Thus rank Q=D wherever d_D is nonzero, hence almost
everywhere. Two parity switches do not bound this rank.

The actual sources from
[[theory/g1_tower/L3743_pd_return_local_cost/_index|L3743]] give:

| n | D | K | integral squared Frobenius norm | rank almost everywhere |
| --- | --- | --- | --- | --- |
| 9785245695 | 16 | 34 | 64 | 16 |
| 28421783759099645432693444557934690303 | 64 | 130 | 256 | 64 |

Their first two deep run starts are globally present-dominated, but
both sources converge. The table refutes only the low-rank substitute.
It gives no lower bound on the full optimizer's weighted defect and
no counterexample to an all-level H1 estimate.

## The new complete causal metric

Put A_R=I+R*R, B_R=A_R^(-1),
tau_R=1/(e*B_R e), g_R=tau_R B_R e and
V_R=B_R-g_R g_R*/tau_R. These are the reference constrained quantities
of L3744. The actual matrix is

    A=I+(R+Q)*(R+Q)=A_R+Delta,
    Delta=R*Q+Q*R+Q*Q.

Let U embed the zero-first-coordinate subspace. For h=g_R+Uz the
complete causal energy is

    g_R*A g_R+2 Re(z*b)+z*(U*A U)z,
    b=U*A g_R=U*Delta g_R.

The equality for b follows from A_R g_R=tau_R e. Minimizing gives

    h=g_R-U(U*A U)^(-1)b,
    tau=g_R*A g_R-b*(U*A U)^(-1)b,                    (6)
    g_R*A g_R=tau_R+2 Re <Rg_R,Qg_R>+||Qg_R||^2.

The correction uses the new metric and the entire new gradient. No
rank restriction or favorable sign has been assumed.

The cofactor formula gives tau=det A/det(U*A U) and its counterpart
for tau_R. Since V_R=U(U*A_R U)^(-1)U*, the determinant identity
det(I+XY)=det(I+YX) yields

    tau/tau_R=det(I+B_R Delta)/det(I+V_R Delta).       (7)

Both determinants are positive ratios of determinants of positive
matrices. The denominator retains the normalization constraint; it
cannot be dropped. Their logarithms need not have the same sign.
For the actual source n=3, K=5 and u=-1, the target phase is u^2=1.
Exact rational matrices give

    tau_R=25/6,    tau=89/34,    tau/tau_R=267/425<1.

The complete finite minimum, after also charging the terminal rows
as in L3744, is 704/217. These are fixed-character values, not
estimates for a Haar average or a deepening infinite source.

The [delayed correction](delayed_correction.md) gives another exact
trial, its explicit norm failure and a paid scalar repair. None of
(3), (6) or (7) supplies a summable bound on the innovations under H1.
