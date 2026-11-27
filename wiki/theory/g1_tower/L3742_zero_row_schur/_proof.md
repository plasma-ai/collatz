---
name: theory/g1_tower/L3742_zero_row_schur/_proof
desc: Full-cone Jensen, an exact spatial row elimination and finite residual enclosures retain every return and terminal coefficient while isolating the open cumulative inverse estimate.
tags: []
sources: []
created: 2026-10-28T07:45:00Z
updated: 2026-10-28T07:45:00Z
---

# theory/g1_tower/L3742_zero_row_schur/_proof

This is an author-recorded proof of the [claim](_index.md). The variables
s,u lie on the unit circles with normalized Haar measures. The positive
cone consists of (t,d) with t>0 and d any integer, or t=0 and d>0.
All complete energies include both the multiplier and every product row.

## Normalization and its distinct classes

A polynomial h supported on this cone and the constant, with constant
one, has an analytic spatial zero row h_0(u) with h_0(0)=1. Spatial
and then time Jensen give integral log|h|>=0. Hence

    log E_N(h)>=2 integral log|h|+M_N>=M_N.

This does not identify the class with bidisk polynomials. At source 4,
N=2, W=3+s u^(-2)+s^(-1)u^2. The bidisk origin is isolated in
its coefficient Gram, so its minimum is 3. In the time-Hardy parameter
class, lambda=(3-sqrt(5))/2 and the time factor is
lambda^(-1/2)(1+lambda s u^(-2)); the minimum is lambda^(-1)<3.
The finite trials sum_(j=0)^J(-3/8)^j s^j u^(-2j) converge toward a
smaller complete energy and are not bidisk polynomials.

There is a separate restriction in a positive-time correction of the
conditional reference of L3740. Put V=P_q W, L=integral log V,
l(u)=integral_s log V, and m(u)=integral_s log W. Its fixed zero
row is exp((L-l(u))/2). If that row is preserved, the exact infimum is

    E_fixed=exp(L) integral_u exp(m(u)-l(u)).

For each u, multiply by the time outer factor G of W. Its constant
coefficient is fixed, giving this lower bound; division by G attains
it. W is smooth and bounded below by one, so the factor and reciprocal
have bounded, continuous parameter dependence. Finite time and spatial
Laurent approximations preserve the row and converge in complete norm.
The excess over exp(M_N) is generally strict by Jensen. At source 3,
N=3,q=8, V=4, and a time shear gives F=1+s+u s^2. The squared
outer constant is 2+sqrt(3)>3 at u=-1 and
(1+sqrt(5)+sqrt(2+2sqrt(5)))/2<3 at u=1. For the latter, write
G=A+B s+C s^2 with AC=1, B(A+C)=2 and A^2+B^2+C^2=4;
A^2 is the displayed value and the roots have modulus A>1.
Thus m-l is not constant. This identifies the scope of the fixed-row
class; it does not contradict any finite statement of L3740.

## Complete zero-row elimination

Since each time occurs once in F_N, integral_s W_N=N+1=lambda_N
pointwise in u. Therefore <z,A_N z>=lambda_N||z||^2 for a
polynomial z in any one fixed time row. Set Z=P_0(A_N h). Then
<Z,A_N h>=||Z||^2, and quadratic expansion gives

    E_N(h-Z/lambda_N)=E_N(h)-||Z||^2/lambda_N,
    P_0 A_N(h-Z/lambda_N)=0.

The origin coefficient remains one, and the zero row remains analytic.
Jensen supplies the nonnegative logarithmic normalization even when the
zero row has zeros in the disk. A coefficient l1 bound below one is a
sufficient additional check for logarithmic mean exactly zero.

Writing h=1+v+z with v in H_+ and z in the positive spatial zero row,
the constant has no forcing in that row, since P_0 W_N=0. Minimizing
there gives z=-R_N v/lambda_N and

    min_z E_N(1+v+z)
      =lambda_N+2 Re<b_N,v>+<v,S_N v>.

For the quadratic part, A_N>=I and the time supports of v,z are
orthogonal, so S_N>=I. Also S_N is bounded. Its inverse exists, and
the Hilbert-space minimum is lambda_N-<b_N,S_N^(-1)b_N>. Finite
polynomials are dense in each row space, and W_N is bounded; thus
their infimum is the same. It is at least one by the multiplier norm.
R_N annihilates rows t>=N because W_N has minimum time frequency
-(N-1). Its spatial rank need not be finite.

To identify the infimum with exp(M_N), approximate log W_N uniformly
by real Laurent polynomials L=L_0+L_++conjugate(L_+), where L_+
uses the positive cone. The exponential exp(-L_+) has constant one,
and its uniform Taylor approximants do too: no nonempty sum of cone
frequencies is zero. Their complete energy tends to integral W_N
exp(-L_+-conjugate(L_+)), which approaches exp(M_N) as L
approaches log W_N. Jensen gives the reverse inequality. This is a
finite-cut approximation with no uniform-in-N conclusion.

## Small exact correction and multiplicative updates

For source 3 at N=3, the directions s u^2,s u^3,s^2 u^5 have Gram
T=[4 0 1;0 4 1;1 1 4] and forcing (1,1,1). The fixed-row minimum
is 24/7. The only forced positive zero-row direction is u, coupled
to s u^3 with coefficient one. Its elimination replaces the middle
diagonal by 15/4. Solving gives

    h=1+(12/209)u-(45/209)s u^2
        -(48/209)s u^3-(29/209)s^2 u^5,
    E_3(h)=714/209<24/7.

The complete product reaches time four, and the zero-row l1 norm is
12/209<1. The certificate is an actual normalized bidisk polynomial.

A useful multiplicative alternative starts with the entire spatial
profile A(u)=integral_s |h|^2 W_N, a_k=integral A u^(-k).
For k>0, r=a_k/a_0 and q=1-r u^k satisfy |r|<1 and

    E_N(qh)=a_0-|a_k|^2/a_0.

Strictness follows because A>0 almost everywhere and u^k is not
constant. Both products, including terminal rows, enter a_k. This
preserves logarithmic normalization. In a joint finite time/spatial
fit with Gram [T K;K* Z] and forcing (b_T,b_Z), the full saving is

    b_T*T^(-1)b_T
      +(b_Z-K*T^(-1)b_T)*
          (Z-K*T^(-1)K)^(-1)(b_Z-K*T^(-1)b_T).

The two independent block savings cannot simply be added.

## A complete return and a finite support enclosure

Fix source 65535. The retained L3740 polynomial h_old at cut 23 has
energy 23796585862173137/1250000000000000. Keep that same source
through cut 26: the next odd step, both following even steps and the
next odd state are all present. Its forced complete energy is
223403295819894373/10^16.

Let P_C select the entire positive cone and form g=P_C(W_26 h_old).
Let S be the union of its nonzero coefficient support and the
nonconstant old support. This precisely defines the finite class
1+span{ s^t u^d : (t,d) in S }; it has 48,120 tangent monomials,
including 1,308 at time zero. Its product reaches time 72.

The asset stores rational coefficients for a trial in this space.
For its convolution matrix B the complete Gram is G=I+B*B. If f
is its forcing and r=Gc+f, then

    E_trial-E_min=r*G^(-1)r<=||r||^2.

Exact integer convolution and this residual identity enclose the minimum:

    19669813082909600471/10^18 <= E_min
        <=19669813082912837633/10^18.

Both endpoints exceed the inherited energy by more than 0.6325. The
trial's zero-row l1 norm is 818588467/10^9<1, so it has zero
logarithmic normalization. The finite-space limitation is real, not a
failure to optimize its coefficients. It does not include all larger
coupled supports or the unrestricted zero-row Schur family.

The evidence also retains the source-3 comparison from cuts two to five,
source-27 cuts two to four, full-gradient line searches, small coupled
Grams and whole-zero-row elimination. All are literal same-source
transports with complete norms at the stated cuts. The source-3 cut five
ends at state 2, the last even state before 1; including that next odd
state would require cut six. The source-65535 cut 26 and source-27 cut
four include the next odd state. Their finite gains do not pay a
cumulative H1 bound. Source 27's initial run is not pd, since its
discounted depth rises from 6 to 9 at time three.

## Signed source transport and the remaining input

For two cuts N<M of one source, write V=F_M-F_N and use multiplication
operators on the ambient torus. Stars denote adjoints and products
denote composition. Then

    Delta A=M_(F_N)*M_V+M_V*M_(F_N)+M_V*M_V,
    b_M-b_N=P_+ Delta A 1,
    R_M-R_N=P_0 Delta A|H_+,
    S_M-S_N=P_+ Delta A|H_+
                  -R_M*R_M/(M+1)+R_N*R_N/(N+1).

Writing J_N=<b_N,S_N^(-1)b_N> gives the complete balance

    exp(M_M)-exp(M_N)=(M-N)-(J_M-J_N).

Every shallow row, cross term and changed denominator remains. The
missing cofinal input is J_(N_i)>=N_i+1-C(n) on complete selected
returns of one original H1 source. This is equivalent to the full
mass supplier, not a weaker independently assessed keystone.

All algebra retains arbitrary literal integer states and applies to
odd multipliers a>=3 and both toll signs. The periodic corrections
1-s^p for the ordinary period two, signed fixed and period three, and
quinary period seven retain complete energy bounds 6,4,8,16. None of
these analytic identities provides the missing ternary-only gain.
