---
name: research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/projected_outer
title: Projecting the time outer factor
desc: An explicit Hardy trial retains the fixed source, isolates its normalization and projection error, and permits a fixed spatial anchor; complete basins pass while projector-only observability fails.
tags: []
sources: []
created: 2026-10-26T20:26:18Z
updated: 2026-10-26T20:26:18Z
---

# Projecting the time outer factor

This is a construction for the
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/_index|fixed-source
Hardy sketch]]. Its identities and complete-basin controls are proved
at author standing. Its two uniform estimates for a general actual
H2 source remain open. No weaker-keystone classification is claimed.

All circle measures below are normalized. Fix one positive shortcut
orbit x_t=T^t(n), and put F_N=sum_(t<N)s^t u^(x_t). Every prefix
uses this same ordinary integer n. For a fixed spatial boundary value
u define the time outer factor

$$
b_N(s,u)=\exp\left[-\frac12\int_{\mathbb T_z}
  \frac{z+s}{z-s}\log(1+|F_N(z,u)|^2)\,dz\right].
\tag{1}
$$

Its boundary modulus is (1+|F_N|^2)^(-1/2). In particular b_N and
b_N F_N have norm at most one in H^2(D_s;L^2(T_u)). This does
not assert analyticity in u. If P_+ selects nonnegative spatial
frequencies and P_-=I-P_+, set

$$
\begin{split}
h_N&=P_+b_N,\quad g_N=P_+(b_NF_N),\\
C_N&=g_N-h_NF_N=P_+[(P_-b_N)F_N],\\
c_N&=h_N(0,0)=\int_{\mathbb T_u}e^{-m_N(u)/2}\,du>0,\\
m_N(u)&=\int_{\mathbb T_s}\log(1+|F_N|^2)\,ds.
\end{split}
\tag{2}
$$

The projections commute with time coefficients. Thus h_N,g_N,C_N
belong to bidisk H^2, and ||h_N||,||g_N||<=1. Multiplication by
the fixed finite polynomial F_N is bounded on that space. The
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/interpolation|full
quadratic minimum]] therefore satisfies

$$
E_N\leq\frac{1+(1+\|C_N\|_2)^2}{c_N^2}.
\tag{3}
$$

Indeed h_N/c_N is an admissible analytic trial with numerator
(g_N-C_N)/c_N. Polynomial approximations preserve its constant
coefficient and converge in both norms, so the infimum over
polynomials gives the same upper bound.

The exact missing inputs, on a common cofinal sequence of shallow
pd cuts for the original source, are

$$
\inf_N c_N>0,\qquad \sup_N\|C_N\|_2<\infty.
\tag{4}
$$

Together these imply boundedness by
[[theory/g2_divergence/L4405_orbit_hardy_interpolation_criterion/_index|L4405]].
A bound on M_N=integral m_N implies the first inequality by Jensen.
The converse inference from an average of exp(-m_N/2) to a bound
on the average of m_N is invalid in general. The second inequality
is a separate obligation.

## The source and terminal terms are explicit

Extend L=L_(a,c) to all integer Laurent monomials by the same
shortcut rule, with a>=3 odd and c in {-1,1}. Negative exponents
remain negative, and nonnegative exponents remain nonnegative.
Each output exponent has at most two preimages. Consequently
||L||<=sqrt(2) on spatial L2 and [L,P_+]=0.

On spatial polynomials define

$$
B_N f=P_+[(P_-b_N)f].
$$

No bounded extension of B_N to every Hardy input is asserted.
For the finite polynomials below its products are legitimate.
The fixed-source identity gives exactly

$$
(1-sL)C_N=B_Nu^n-s^N B_Nu^{x_N}-s[L,B_N]F_N.
\tag{5}
$$

Both displayed endpoint terms have Hardy norm at most one: P_-
and P_+ are contractions and multiplication by a spatial boundary
monomial is an isometry. This pays the two endpoints of this trial.
It does not bound the commutator or the boundary inverse of 1-sL.

Write P_-b_N=sum_(k>=1)beta_k(s)u^(-k). With S* the spatial
backward shift, B_N=sum_(k>=1)beta_k(S*)^k on polynomials. For
f=f_e(u^2)+u f_o(u^2) and r=(a+c)/2, direct monomial calculation
gives

$$
\begin{split}
LB_Nf={}&\sum_{j\geq1}\beta_{2j}
 \left[(S^*)^j f_e(u)+u^r((S^*)^j f_o)(u^a)\right]\\
 &+\sum_{j\geq0}\beta_{2j+1}
 \left[u^r((S^*)^{j+1}f_e)(u^a)+(S^*)^j f_o(u)\right],\\
B_NLf={}&\sum_{k\geq1}\beta_k(S^*)^k
       [f_e(u)+u^r f_o(u^a)].
\end{split}
\tag{6}
$$

Every sum acting on f is finite. Odd backward shifts switch the
branches; their contribution has no automatic sign or small factor.
For the full projector Pi_q onto exponents -1 modulo 2^q,

$$
[\Pi_q,B_N]u^m=\sum_{k=1}^{m}\beta_k u^{m-k}
 \left(\mathbf1_{m-k\equiv-1\ (2^q)}
             -\mathbf1_{m\equiv-1\ (2^q)}\right).
\tag{7}
$$

These are formulas for the complete operators, including the
backward-shift truncation at zero, rather than scalar depth selectors.

## The exact failure of projector-only observability

[[theory/g2_divergence/L4407_projected_outer_observability/_index|L4407
refutes a bound of the full projection error by its shallow-pd
projector defects alone]], even for this particular outer factor on
one complete source. For n=4,N=2, put lambda=(3-sqrt(5))/2. Then

$$
F_2=u^4+su^2,\quad
b_2=\frac{\sqrt\lambda}{1+\lambda s u^{-2}},\quad
h_2=\sqrt\lambda,\quad
C_2=-\sqrt\lambda\,[\lambda s u^2+
                         \lambda(1-\lambda)s^2].
\tag{8}
$$

The source is pd of depth zero and its complete orbit has H2(1).
Both nonzero spatial exponents of C_2 are even. Every Pi_q with
q>=1 therefore annihilates them, yet
||C_2||^2=lambda^3(1+lambda)>0. Source and terminal are exactly
u^4-s^2u. Thus a positive additive source cost is not contradicted
by this example, but pure zero-defect observability is false.

There is a structural reason to expect missing complementary
information. For a pd source of depth d, put q_j=d+floor(2j/3)+1.
The actual ternary height estimate yields, for t<=j,

$$
\frac{x_t+1}{2^{q_j-1}}
 \leq 2^{1-d}(n+1)(27/32)^{j/3}.
\tag{9}
$$

Once the right side is below one, every spatial exponent in
[s^j]C_N is smaller than 2^(q_j)-1: its exponents are obtained by
shifting some x_t, t<=j, downwards. Thus this selected projector
eventually vanishes regardless of the negative Fourier coefficients
beta_k. Applied at a later cut, the onset in (9) depends on x_k;
cofinally many cuts do not make it uniform in the original source.
The ternary factor 27/32 is absent in the corresponding base-five
height calculation, where it becomes 125/32. The complementary
energy in (8) is still not controlled by that margin.

## A complete-basin control and a failed universal estimate

[[theory/g2_divergence/L4406_projected_outer_basin_bounds/_index|L4406
proves both inequalities in (4)]] for every fixed source whose
complete 3x+1 orbit reaches 1,2, and for every positive 3x-1 source
whose tail is the cycle 5,7,10. The constants may depend on the
fixed preperiod and maximum height. The proof uses the decomposition
into a fixed preperiod plus Q(s,u)D_M(s^p). Simple spatial zeros of
the cycle polynomial give

$$
\int_{\mathbb T_u}|b_N(s,u)|\,du
 \leq C\frac{\log(2+|D_M(s^p)|)}{1+|D_M(s^p)|}.
$$

This cancels the size of the periodic sum before spatial projection.
The remaining logarithmic time majorant is square integrable. It
allows every complete source (4^j-1)/3 separately, not a constant
uniform in j. Neither finite spatial support nor this cycle
decomposition is established for a source of unknown boundedness.

The two inequalities ||b_N||,||b_NF_N||<=1 alone do not bound C_N.
For the non-orbit family

$$
F_N=u^N D_N(s/u),\qquad D_N(z)=\sum_{t=0}^{N-1}z^t,
\tag{10}
$$

all exponents are positive integers. The outer factor is B_N(s/u),
so P_+b_N=B_N(0) is constant. Its normalized trial is h=1, of
total energy N+1. On the other hand M_N<=log 6: bound
|D_N(z)|<=2/|1-z|, use integral log|1-z|=0, and apply Jensen
to log(|1-z|^2+4). Consequently c_N>=1/sqrt(6) and
||C_N||>=sqrt(N/6)-1. This varies the source and has no claimed
shortcut transfer identity. It rejects only the source-free estimate.

## A fixed spatial anchor is sufficient

Origin normalization is convenient, but the rationality consumer
only needs a nonzero limiting denominator. Fix a nonnegative integer
J, independent of the cut, and define

$$
h_{N,J}=P_+(u^Jb_N),\quad g_{N,J}=P_+(u^Jb_NF_N),\quad
C_{N,J}=g_{N,J}-h_{N,J}F_N.
\tag{11}
$$

The first two norms are at most one and [s^0u^J]h_(N,J)=c_N.
If c_N has a positive lower bound and C_(N,J) has bounded norm
along a common subsequence, divide by c_N and take weak H2 limits.
The retained coefficient is one, so h is nonzero. Each product
coefficient has a finite convolution and stabilizes to that of hF,
giving g=hF. L4404 and L4405 imply boundedness. A fixed finite
set of permitted J works by subsequence selection. J tending to
infinity may lose every coefficient and is not allowed in this argument.

More generally the coefficient-normalized quadratic minimum is

$$
E_N^{(J)}=
 \inf_{[s^0u^J]h=1}(\|h\|^2+\|hF_N\|^2)
 =\frac1{\langle A_N^{-1}e_{0,J},e_{0,J}\rangle},
\quad A_N=I+M_{F_N}^*M_{F_N}.
\tag{12}
$$

The infimum over analytic functions equals that over polynomials
for each N. A bounded subsequence of (12), for fixed J, is equivalent
to boundedness of the actual orbit: the forward implication is the
preceding compactness argument; the converse uses u^J(1-s^p).
A positive lower bound on the sum of these inverse diagonal entries
over a fixed finite anchor set is also sufficient. These remain
whole-target criteria on H2, not certified weaker keystones.

For (10) the origin component is isolated and E_N^(0)=N+1. The
component anchored at u consists of u and s, with Gram matrix

$$
\begin{pmatrix}N+1&N-1\\N-1&N+1\end{pmatrix}.
$$

Its minimizer h=u-(N-1)s/(N+1) has energy 4N/(N+1)<4.
The simpler h=u-s has product u^(N+1)-s^N u and energy four.
Thus a fixed shifted anchor repairs this particular projection loss.
For the actual source 4,N=2, h=u^2-s/3 has energy 8/3, below
the origin value three. These are reoptimized coefficients; merely
shifting the unmodified outer factor is not claimed to attain them.

## What a finite repair cannot accomplish

The normalization of the pure outer trial cannot be bypassed by a
fixed shift. For |s|<=r<1, the Poisson kernel is at least
alpha_r=(1-r)/(1+r). Since log(1+|F_N|^2)>=0,

$$
|b_N(s,u)|\leq b_N(0,u)^{\alpha_r},\qquad
\int|b_N(s,u)|\,du\leq c_N^{\alpha_r}.
\tag{13}
$$

If c_N tends to zero, Cauchy's coefficient estimate makes every
fixed time and spatial coefficient of b_N tend to zero. Every
fixed-shift projection in (11) then has weak limit zero. This
argument concerns the pure outer trial, not all corrected multipliers.
Jensen in time gives only m_N(u)<=log(N+1) and
c_N>=(N+1)^(-1/2). The favorable value u=1 is a single point;
no uniform positive-measure neighborhood follows from it.

There is also an exact obstruction to restricting all corrections
to one fixed finite coordinate set on a hypothetical divergent
actual orbit. For fixed nonzero (k,d), the overlap counts

$$
R_N(k,d)=\#\{(i,j):j-i=k,\ x_j-x_i=d,\ i,j<N\}
$$

are bounded uniformly in N. For k>0 each of the at most 2^k
branch words gives x_(i+k)=a^o x_i/2^k+b with slope different
from one. A prescribed difference d fixes at most one x_i for
that word, and a divergent orbit has distinct states. Negative k
follows by reversal; k=0,d!=0 is impossible. The diagonal
exception is R_N(0,0)=N. Hence for any fixed finite coordinate
set D,

$$
(A_N)_D=(N+1)I+O_D(1).
\tag{14}
$$

Every coefficient-normalized minimum in that fixed set is N+O_D(1).
This is a conditional calculation, not the construction of a
divergent integer orbit. It leaves open infinite-time multipliers
and growing finite exhaustions with bounded norms.

## Remaining construction

The next construction is a corrected backward-shift series in (6),
possibly using a fixed finite spatial anchor set, with the full
original-source identity (5) and every shallow-cut projector relation
retained. Its exact obligations are nonvanishing normalization and
a bound for the complementary projection error, or directly a positive
inverse-entry bound in (12). The complete-basin proof and the shifted
anchor test validate specific parts of that construction. They do not
provide either missing bound on a general H2 source. Signed cycles
are allowed; no finite base-five experiment proves divergence.

The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/evidence/_index|evidence]]
checks (5)-(8) exactly in its declared finite domains and retains the
shifted-anchor witnesses, including every terminal coefficient.
