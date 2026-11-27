---
name: research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/graph_projection
title: A corrected graph multiplier with a positive fixed origin
desc: Orthogonal graph projection pays the full complementary error; a spatial outer phase isolates logarithmic mass and a positive prediction defect as the remaining source-dependent losses.
tags: []
sources: []
created: 2026-10-26T22:20:00Z
updated: 2026-10-26T23:49:45Z
---

# A corrected graph multiplier with a positive fixed origin

The target is the fixed-source estimate in the
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/_index|Hardy
multiplier sketch]]. The construction here allows infinitely many
time coefficients. All results used below are author-recorded;
the uniform estimate and L528 remain open.

## The same-source argument

For one positive shortcut orbit x_t=T^t(n), retain
F_N=sum_(t<N)s^t u^(x_t), its original and terminal monomials,
and every full shallow-pd projector on each exact tail. Put

$$
w_N=1+|F_N|^2,\quad m_N(u)=\int_{\mathbb T_s}\log w_N,
\quad W_N=e^{m_N/2},\quad M_N=\int m_N,
\quad A_N=I+M_{F_N}^*M_{F_N}.
$$

Let b_N be the normalized time outer with |b_N|^2=1/w_N,
and f_N the spatial outer with |f_N|^2=W_N^(-2) and
f_N(0)=exp(-M_N/2).

1. [[theory/g2_divergence/L4408_phase_corrected_graph_projection/_index|L4408
   constructs h_N=exp(M_N/2)A_N^(-1)1 and g_N=F_Nh_N]] with
   total energy at most one and positive origin
   h_N(0,0)=exp(M_N/2)/E_N, where
   E_N=inf_(h(0,0)=1)(||h||^2+||F_Nh||^2).
2. **[GAP]** Bound E_N along cofinal shallow cuts, with a
   constant depending only on this original n and its H2 cap V.
   Equivalently keep this constructed origin bounded below.
3. Weak compactness and finite coefficient convolution give
   nonzero h,g with g=hF for the same n. The
   [[theory/g2_divergence/L4404_integer_hardy_quotient_rationality/_index|integer-polynomial
   two-Hardy consumer]] then makes F rational in time.
4. [[theory/g2_divergence/L4405_orbit_hardy_interpolation_criterion/_index|Fixed-lag
   separation for actual shortcut exponents]] contradicts
   divergence. Conversely every fixed periodic basin satisfies
   the bound by L4408. The open estimate is therefore equivalent
   to L528 on the actual H2 class, not a weaker keystone.

The tool acting on this equivalent estimate is an explicit
infinite-time graph projection and a positive Schur form.
The equivalence is not an exclusion of possible analytic proofs.
The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/logarithmic_supply|mass-only
consumer]] also suffices: a bounded subsequence of M_N gives
boundedness without estimating the projection fraction or Schur
cost. Eliminating that construction cost is not a strict logical
weakening on actual orbits, since boundedness supplies both bounds.
The source equation for the new pair is still exactly

$$
(1-sL)g_N=h_Nu^n-s^Nh_Nu^{x_N}-s[L,M_{h_N}]F_N.
\tag{1}
$$

Every terminal coefficient is included. Finite histories of five
satisfy their corresponding identities and establish no infinite
divergence. Signed positive cycles satisfy the periodic control.

## Complementary energy and the two losses

Without a spatial phase, projecting (u^Jb_N,u^Jb_NF_N) gives

$$
h_{N,J}=A_N^{-1}P_{u,+}(u^JW_N),\qquad
\|h_{N,J}\|^2+\|F_Nh_{N,J}\|^2\leq1.
\tag{2}
$$

Writing h^0=P_+(u^Jb_N), g^0=P_+(u^Jb_NF_N) and
C=g^0-F_Nh^0, the correction is exactly
h_(N,J)=h^0+A_N^(-1)M_(F_N)^*C. Thus its full energy is paid
even if the raw complementary error is large. A specified old
coefficient can nevertheless cancel. The spatial phase f_NW_N
in L4408 makes the adjoint source exp(M_N/2) times the origin,
eliminating that cancellation ambiguity.

Its squared graph norm and its origin are

$$
\rho_N=\frac{e^{M_N}}{E_N}\leq1,\qquad
h_N(0,0)=\rho_N e^{-M_N/2}.
\tag{3}
$$

There are two distinct possible losses: M_N may grow, or rho_N
may decrease. Mere unit energy gives no lower bound for either.
Every fixed complete basin has E_N<=2+(2K+2p)^2 and hence
both rho_N and h_N(0,0) uniformly positive, without a bound
uniform over changing original sources.

## The positive form still requiring the forcing

On the time-zero spatial Hardy space let S_N be the Schur
complement of A_N. L4408 gives

$$
S_N=T_N+\Delta_N,\qquad T_N=T_{W_N^2},\qquad
\langle v,\Delta_Nv\rangle
=\inf_{q(0,u)=v(u)}\int w_N|q-vR_N|^2,
\quad R_N=b_N/b_N(0,u).
\tag{4}
$$

The relaxed time optimum has energy integral |v|^2 W_N^2.
The nonnegative defect is the additional spatial-analyticity
cost. For the orbit polynomial the time-zero diagonal block
of A_N is exactly (N+1)I.

Set B_N=T_N^(-1/2)Delta_N T_N^(-1/2) and
v_N=T_N^(-1/2)1. Spatial factorization gives
T_N^(-1)1=f_N(0)f_N and ||v_N||^2=exp(-M_N). Consequently

$$
\rho_N=e^{M_N}\langle v_N,(1+B_N)^{-1}v_N\rangle.
\tag{5}
$$

This is an exact positive inverse-operator form. Define the
specific compatibility cost d_N=<f_N,Delta_N f_N>.
Cauchy-Schwarz for 1+B_N gives

$$
\rho_N\geq\frac1{1+d_N},\qquad
E_N\leq e^{M_N}(1+d_N).
\tag{6}
$$

Indeed exp(M_N)<v_N,B_Nv_N>=d_N. A bound for some unspecified
Schur direction would not prove (6) in this normalized direction.

There is an explicit negative-frequency trial. For spatial v put
H_(R_N)v=P_(u,-)(vR_N). Every q with q(0,u)=v differs from
vR_N by a function whose negative spatial part is -H_(R_N)v.
Conversely P_(u,+)(vR_N) is admissible: its time-zero value is v.
Thus

$$
\|H_{R_N}v\|^2\leq\langle v,\Delta_Nv\rangle
 \leq\int w_N|H_{R_N}v|^2
 \leq(1+N^2)\|H_{R_N}v\|^2.
\tag{7}
$$

The middle expression retains the entire product
F_N H_(R_N)v. Omitting that product loses the complementary
energy again. The final N-dependent factor is insufficient.

A concrete sufficient estimate is e^(M_N)(1+d_N)<=C(n,V)
at actual shallow cuts. It is unproved. On every fixed periodic
basin it holds: M_N is bounded, and the trial q=(1-s^p)f_N
in (4) gives 1+d_N<=2+(2K+2p)^2 since |f_N|<=1. A bound on
d_N alone would leave M_N unpaid.

## Exact controls and their consequences

[[theory/g2_divergence/L4409_spatial_width_prediction_bound/_index|L4409
proves E<=binomial(2d,d) exp(M) at spatial span d]]. The marked
L4901/L4902 tapes have span one, so their rho_N lies in [1/2,1].
If their M_N had a bounded subsequence, this bound and weak
compactness would give a nonzero two-Hardy quotient. L4404 would
make the marked F rational; specializing its identity with the
parity series away from u=0,1 would make that finite-alphabet
series rational and hence eventually periodic. The half-step
right limit forbids this. Therefore M_N tends to infinity on
these formal controls. Their fixed coefficients vanish even
though their graph projection retains at least half the energy.
They lack the actual forcing identity.

[[theory/g2_divergence/L4410_three_row_positive_schur_defect/_index|L4410
shows the actual ascending prefix 3,5,8 has strictly positive
defect on every nonzero spatial input]]. The precise obstructing
term is an interior square-root branch in the time-one coefficient
of R_N. A finite bound must pay it; a shift cannot remove it exactly.

[[theory/g2_divergence/L4411_shallow_support_prediction_countermodel/_index|L4411
constructs one distinct, positive, shallow integer tape with
rho_N tending to zero]]. It retains a fixed starting exponent,
all literal pd restrictions, and the 27/32 height margin, but
fails the source equation at its first step. Hence those support
facts alone do not control (5). This is not an actual-orbit
counterexample. The source equation remains essential.

For two rows F_2=u^x+su^y and lambda=(3-sqrt(5))/2,
b_2=sqrt(lambda)/(1+lambda s u^(y-x)) and W_2=1/sqrt(lambda).
If y>x, the unphased factor is already jointly analytic and
Delta_2=0. If x-y=d>0, the component anchored at u^j is a finite
chain of length L+1, L=floor(j/d), with diagonal 3 and adjacent
entries 1. Its Schur value and defect are

$$
S_{2,j}=\lambda^{-1}\frac{1-\lambda^{2L+4}}{1-\lambda^{2L+2}},
\qquad
\Delta_{2,j}=\lambda^{-1}\lambda^{2L+2}
                    \frac{1-\lambda^2}{1-\lambda^{2L+2}}.
\tag{8}
$$

The determinant recurrence D_l=3D_(l-1)-D_(l-2) proves these
identities. At j=0 the value is 3; for actual source 4 and j=2
it is 8/3. Infinite time coefficients are useful on the ascending
example, where the exact origin minimum is 1/lambda rather than
the first-correction value 8/3.

For the varying descending non-orbit family u^N D_N(s/u),
the unphased J=0 origin is W/(N+1), while at J=1 the multiplier
is W[(N+1)u-(N-1)s]/(4N). A fixed shift rescues that particular
control. It supplies no fixed-source infinite estimate.

## Unphased complete-basin control

The unphased construction (2) also has a surviving finite set of
time-zero spatial coefficients on every fixed periodic basin.
Here is a direct proof. Put D=2K+2p, B=4+D^2 and let X bound
the finite exponent set. For q=1-s^p, |q|^2w_N<=B gives
1<=W_N<=sqrt(B) and A_N^(-1)>=B^(-1)M_qM_q^*. With
k_N=P_+W_N, the unphased energy is at least ||k_N||^2/B>=1/B.
For each fixed s, the derivative of |F_N(s,e^(i theta))|^2
has at most 2X zeros unless it vanishes identically. The
integrable majorant log B-2log|q(s)| therefore yields
Var(m_N)<=2X log B and Var(W_N)<=X sqrt(B) log B=:V.
Hence the positive Fourier tail of k_N after index L has
norm at most V/sqrt(L). Choose fixed L with this at most
1/(2B). Splitting the pairing <h_(N,0),k_N>>=1/B between
this tail and its complement gives
||P_[0,L]h_(N,0)(0,u)||>=1/(2B^(3/2)).
This uses a fixed basin's finite height; H2 has supplied no
replacement. The phase construction needs only the single
origin and avoids this spatial compactness argument.

## Remaining estimate and scope

A proof through this construction requires an estimate for (5)-(7) using (1), the
same source at every cut, and all shifted depth projectors.
The ternary support factor is 27/32, while the analogous
quinary factor is 125/32. L4411 proves that retaining the
former without the forcing is insufficient. No favorable
commutator sign, scalar drift necessity, or classification of
all analytic methods is asserted. The
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/analytic_scope_tests|drift,
path, and companion tests]] record other precise failures;
they do not close this source-dependent construction.
