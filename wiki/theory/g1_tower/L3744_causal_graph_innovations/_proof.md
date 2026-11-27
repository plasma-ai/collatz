---
name: theory/g1_tower/L3744_causal_graph_innovations/_proof
desc: Constrained inverse covariances give exact growing block corrections, a normalized weak limit and a separate complete terminal correction.
tags: []
sources: []
created: 2026-10-28T10:39:13Z
updated: 2026-10-28T10:39:13Z
---

# theory/g1_tower/L3744_causal_graph_innovations/_proof

***

All circle measures are normalized Haar measure. A star denotes conjugate
transpose. Fix the entire integer sequence x_t and put c_t(u)=u^x_t.
The finite graph is F_N(s,u)=sum_(t<N)c_t(u)s^t. Every formula below uses
this one sequence. Initially u is fixed on the circle.

## The causal minimum and its covariance

Let L_K have entry c_(i-j) when i>=j and zero otherwise. Its output
is precisely the first K coefficients of F_K h for a length-K vector h.
Set A=I+L_K*L_K and B=A^(-1). Since A>=I, minimizing h*Ah subject
to e*h=1, e=e_0, gives

    tau=1/(e*Be),       g=tau Be,       V=B-gg*/tau.

In particular Ag=tau e, g_0=1 and g*Ag=tau. If U embeds C^(K-1)
as the vectors whose first coordinate vanishes, then

    V=U(U*AU)^(-1)U*.

To verify this, note that Ve=0 and V A U=U; these determine the inverse
quadratic form on that subspace. Thus V>=0 and, for w_0=0,

    (g+w)*A(g+w)=tau+w*Aw.

The first multiplier and product coefficients already cost two, so
2<=tau_K<=K+1; the upper bound uses h=1.

## Exact block innovation

At cut K+r, partition the causal convolution matrix as

    L_(K+r) = [ L_K  0 ; C  D ],
    C_(i,j)=c_(K+i-j),  0<=i<r, 0<=j<K,
    D=L_r(c_0,...,c_(r-1)).

The lower right block starts at the original c_0, since it multiplies
new multiplier coordinates against the original graph. Write an
admissible new vector as (g+w,z), w_0=0, and put Y=Cg. Its energy is

    tau+w*Aw+||z||^2+||Y+Cw+Dz||^2.

Let Gamma=I+DD*+CVC* and beta=Gamma^(-1)Y. The choices

    w=-VC*beta,       z=-D*beta

have residual Y+Cw+Dz=beta. They satisfy both constrained normal
equations. Strict positivity gives the unique minimum. Substitution
shows that its additional cost is beta*Gamma beta=Y*Gamma^(-1)Y.
Consequently

    g_(K+r)=(g-VC*Gamma^(-1)Y, -D*Gamma^(-1)Y),
    tau_(K+r)=tau_K+Y*Gamma^(-1)Y.                 (1)

This charges every row up to the new cut, with the old inverse
covariance and all mixed products retained. It is a causal identity;
the finite product's later rows are addressed below.

For r=1 set v=(c_K,...,c_1), eta_K=v g_K and ell_K=v V_K v*.
Since |c_0|=1, (1) becomes

    tau_(K+1)=tau_K+|eta_K|^2/(2+ell_K).          (2)

The two pays both the new multiplier coefficient and its product
coefficient. In particular tau_K is pointwise nondecreasing. Writing
T_K=integral_u log tau_K and

    I_K=integral_u log(1+|eta_K|^2/(tau_K(2+ell_K))),

gives I_K>=0 and T_K=log 2+sum_(j=1)^(K-1) I_j.

## Comparison with the original graph mass

For fixed u put W_N(s)=1+|F_N(s,u)|^2 and
m_N(u)=integral_s log W_N. Among time-Hardy functions h with h(0)=1,
the infimum of integral_s W_N|h|^2 is exp(m_N).
The lower bound follows from Jensen's inequality and
integral log|h|>=log|h(0)|=0. For attainment take the outer function

    b(s)=exp[-(1/2) integral_theta
                 (exp(i theta)+s)/(exp(i theta)-s) log W_N(exp(i theta))],
    h(s)=exp(m_N/2)b(s).

Here W_N is bounded above and below by positive constants, so this
is a bounded analytic function, h(0)=1, and its boundary energy equals
exp(m_N). For N>=K, its first K coordinates have causal cost at least
tau_K and at most its complete energy. Hence tau_K<=exp(m_N), and

    T_K<=M_N:=integral_(s,u) log(1+|F_N(s,u)|^2),  N>=K.    (3)

This uses attainment of the complete pointwise infimum. Merely having
two lower bounds for arbitrary multipliers would not imply (3).

## A normalized infinite limit

Suppose sup_K T_K<=C. Extend the finite vectors

    h^(K)=g_K/sqrt(tau_K),
    q^(K)=L_K g_K/sqrt(tau_K)

by zero to infinite sequences. Their combined squared norm in
ell^2(L^2(T_u)) is exactly one. Also
h^(K)_0=tau_K^(-1/2) decreases pointwise to h_0. Dominated convergence
gives strong L^2 convergence of this coordinate; monotone convergence
gives integral -log h_0<=C/2. Thus h_0>0 almost everywhere and its
logarithmic integral is finite.

Take a weakly convergent subsequence of the pairs (h^(K),q^(K)) in
the direct sum of those Hilbert spaces. Its limit (h,q) has combined
norm at most one and the stated first coordinate. For each fixed t
and all K>t,

    q^(K)_t=sum_(j=0)^t h^(K)_j c_(t-j).

Multiplication by each fixed c_(t-j) is a bounded L^2 operator.
Passing to the weak limit gives q=hF coefficientwise. Every fixed
output row is eventually included. No bound on any finite vector's
omitted terminal energy was assumed or inferred.

## The positive integer shortcut specialization

Keep odd a>=3 and c in {1,-1}, with
T(x)=x/2 for even x and T(x)=(ax+c)/2 for odd x. Its positive
integer orbit remains positive. Apply the general Integer-Hardy
quotient lemma in
[[theory/g1_tower/L3710_depth_multiplier_criterion/_proof|L3710's proof]]
to f_t(u)=u^x_t and the pair just constructed. Its coefficients are
integer Laurent polynomials, h and hF have square-summable L^2 norms,
and integral log|h_0| is finite. That lemma gives rationality of F(s,u)
over the fraction field of the integer Laurent polynomials in u.

An unbounded orbit of a deterministic map on positive integers cannot
repeat a state, and hence x_t tends to infinity. At each fixed lag j>=1
there are finitely many parity words, each giving

    x_(t+j)=(a^o/2^j)x_t+b_w.

Its slope differs from one: the odd integer a^o cannot equal 2^j.
The finite collection therefore implies
|x_(t+j)-x_t| tends to infinity. A rational F yields an eventual
recurrence sum_(j=0)^r Q_j(u)u^x_(t-j)=0 with fixed Laurent
polynomials Q_j, not all zero. Their finitely supported monomials
become pairwise disjoint for sufficiently large t by that fixed-lag
separation, so this recurrence is impossible. The orbit is bounded.

Conversely a bounded orbit has a preperiod k and period p. The
polynomial h=1-s^p, with h_0=1 and ||h||^2=2, cancels the middle
coefficients of every F_N. For N>=k+p, at most k+p initial coefficients
and p terminal coefficients remain, each of modulus at most two in
the initial region and one in the terminal region. A sharper direct
bound is obtained by viewing (1-s^p)F_N as the difference of its
first k terms and their shift, together with the period's initial
and terminal blocks: its squared L^2_(s,u) norm is at most 2k+2p.
Indeed each overlapping pair of initial monomials has squared spatial
norm zero or two; singleton coefficients have norm one. Thus the
complete energy is at most 2+2k+2p. The finitely many earlier cuts
are also bounded. Pointwise the same finite support and coefficient
bound gives a constant depending only on k,p, so T_K is bounded.
This includes the periodic positive 3x-1 and 5x+1 controls.

Conversely, if normalized complete corrections on cofinal cuts have
integrated energy bounded by C, their first K rows cost at least
tau_K pointwise whenever N>=K. Jensen in u gives T_K<=log C.
The same conclusion holds for the broader normalization
integral log|h_N(0,u)|>=0, by dividing pointwise by that first
coefficient before applying the causal lower bound.

Together with (3), these implications give equivalent boundedness
criteria on these actual integer orbits. They supply no H1-dependent
upper bound on the I_K and no obstruction against proving one.

## Complete finite terminal correction

For the graph F_K and a length-K multiplier, let B_tail contain all
convolution rows K,...,2K-2. Put Y_tail=B_tail g_K and
Gamma_tail=I+B_tail V_K B_tail*. A constrained variation w has
complete energy

    tau_K+w*A_K w+||Y_tail+B_tail w||^2.

The same constrained square calculation gives the exact minimizer
and full minimum in this finite class:

    h_full=g_K-V_K B_tail* Gamma_tail^(-1)Y_tail,
    e_full=tau_K+Y_tail*Gamma_tail^(-1)Y_tail.       (4)

The first coefficient remains one and every product row is charged.
All these quantities are measurable in u. If C_K=integral_u log e_full,
then multiplying h_full by exp(C_K/2)/sqrt(e_full(u)) yields a
finite-time parameter-Hardy correction with integrated complete
energy exp(C_K) and integral_u log h_0=0. It need not have analytic
spatial coefficients. No uniform bound on C_K is proved.

The [terminal counterexample](terminal_scope.md) shows why (4) cannot
be omitted when the finite causal minimizer itself is used as a
complete correction.
