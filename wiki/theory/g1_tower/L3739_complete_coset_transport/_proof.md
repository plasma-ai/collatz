---
name: theory/g1_tower/L3739_complete_coset_transport/_proof
desc: Analytic products over spatial roots retain normalization and the complete return weight; exact rational moments certify the source-three comparison.
tags: []
sources: []
created: 2026-10-28T05:41:08Z
updated: 2026-10-28T05:41:08Z
---

# theory/g1_tower/L3739_complete_coset_transport/_proof

Use normalized Haar measure and the conventions of the claim. The
canonical time factor of a strictly positive finite weight W is obtained
by exponentiating half the constant time Fourier coefficient of log W
and its positive time Fourier part. Its value at time zero is positive,
and integral log A(0,u)=(integral log W)/2. Thus a normalized parameter
correction obeys E_N(h)>=exp(M_N), by time Jensen followed by Jensen
for the full integral. The normalized inverse exp(M_N/2)/A_N attains
that bound in this parameter class. This recalls the exact interface
supplied by the dependency, without a bidisk analyticity assertion.


Let P_q f(s,u)=(1/q)sum_(zeta^q=1) f(s,zeta u), with q a positive integer.
Suppose h is a normalized time outer correction at cut N with bounded
boundary modulus and inverse. At a complete later cut M set

    Z(s,u)=|h(s,u)|^2 W_M(s,u),
    C_zeta(s,u)=h(s,zeta u) A_M(s,zeta u),
    g_q=(product_(zeta^q=1) C_zeta)^(1/q)/A_M(s,u).

Choose analytic logarithms and the root positive at time zero. The factors
are zero-free in time; their strict boundary bounds justify the operations.
Rotation invariance gives exactly

    integral log g_q(0,u)=0,
    |g_q|^2 W_M=exp(P_q log Z),
    E_M(g_q)=integral exp(P_q log Z)<=integral Z.

Every factor uses the same original prefix, merely evaluated at another
spatial phase. All return and terminal coefficients are included in W_M.
This is not a coset deletion or a change to a different source.

Starting with the exact parameter optimizer h=exp(M_N/2)/A_N, write
R=W_M/W_N. The complete energy becomes

    exp(M_N) integral (product_(zeta^q=1) R(s,zeta u))^(1/q).       (1)

For q=2 this equals the old forced cost minus exp(M_N) times

    S_root=(1/2)integral(sqrt(R(u))-sqrt(R(-u)))^2.                 (2)

For q|r the r-root energy is no greater than the q-root energy: use
P_r P_q=P_r and Jensen on each finite group fibre. Thus this construction
can increase its dyadic resolution without losing the already certified
fixed-return bound. This is a finite-cut statement, not a uniform estimate.

A needed time correction is explicit. If
w_q(s)=integral_u exp(P_q log Z), factor w_q=|B_q|^2 and multiply
g_q by B_q(0)/B_q(s). The additional factor has time-zero value one,
and the resulting full energy is exp(integral_s log w_q). The time-only
restart from the canonical time-factor construction is also available,
so the signed fixed point and all other periodic controls
retain their complete bounds. Pure spatial symmetrization alone would do
nothing at the signed fixed point; no periodic repair is omitted.

## Complete return and surviving source information

Take the literal source n=3 and cuts 2 to 5:

    3,5 | 8,4,2.

Put beta=(3-sqrt(5))/2, lambda=3-beta=1/beta. Then

    W_2=3+s u^2+(s u^2)^(-1),
    h_old=1/(1+beta s u^2), exp(M_2)=lambda.

The entire old correction at cut five costs

    lambda integral R=(36-14beta)/5>6.

Since W_2(s,-u)=W_2(s,u), the normalized new root-pair correction is

    h_root=h_old (A_5(s,-u)/A_5(s,u))^(1/2).

It has the energy in (1). The full product W_5(u)W_5(-u) is retained:
if W_5=C+D with its even and odd spatial frequencies respectively, that
product is C^2-D^2. The evidence checks this polynomial identity exactly,
and also forms the four-root product by multiplying it with its quarter
turn. All surviving frequencies of the latter are multiples of four.

For any real trigonometric polynomial psi, the elementary weighted-square
inequality applied to (2) gives the bound below. Indeed,
(sqrt(A)-sqrt(B))^2>=(A-B)^2/(2(A+B)), and
(A-B)^2/(A+B)>=2psi(A-B)-psi^2(A+B). Therefore

    S_root >= (1/4)[2 integral psi(R(u)-R(-u))
                         -integral psi^2(R(u)+R(-u))].           (3)

Use the following three actual return modes:

    psi=(Re(s u^3)+Re(s^2 u^(-1))+Re(s^3 u^(-3)))/4.

The exact moments are

    integral psi(R(u)-R(-u)) = (3+3beta)/10,
    integral psi^2(R(u)+R(-u)) = (69-51beta)/80.

Consequently

    S_root >= (-21+99beta)/320,
    E_5(h_root) <= (2268-917beta)/320 < 5.993 < 6.                (4)

For the strict comparison with six it already suffices that beta>19/50,
which follows directly by evaluating beta^2-3beta+1 at 19/50 on (0,1).
The tighter displayed rational comparison is checked using an exact
isolating interval for beta. The full four-root correction, appropriate
to the initial depth D=2, has energy at most (4).

For reproducibility, all required Fourier coefficients are obtained from

    1/W_2=(1/sqrt(5))sum_(j in Z)(-beta)^|j| s^j u^(2j)

and the full finite W_5. Each requested coefficient therefore is a finite
sum in Q(beta); neither a finite root grid nor a sampled logarithm is used.
The negative spatial frequencies in psi are test functions on the boundary,
not an illicit claim of bidisk analyticity for the constructed correction.

The isolated filtered laws also fail to erase the original source's higher
relations. Sources 7 and 39 have the same four-step word 1110 and initial
depth three. Their complete five-row graphs are

    (7,11,17,26,13), (39,59,89,134,67).

Each selected initial run reduces to the same lacunary marginal law by an
integer covering. But the balanced time relation with coefficient vector
(5,-6,-2,2,1) has spatial discrepancy (7-n)/16 on this parity cylinder.
It vanishes at source 7 and equals -2 at source 39. The exact colored
moment difference between the actual old-plus-return graph and the same
graph with an independent phase on the return is zero through order seven
for both. At order eight it is 9408 at source 7 and zero at source 39.

This verifies survival of joint source information, not a sign at physical
coupling. The negative complete-coupling example of L3732 is context only; a favorable first relation cannot be used to replace the full
signed return. The new root-product estimate is a physical-coupling norm
bound for its specified source-3 return, and not an H1-specific sign law.
