---
name: theory/g0_cycles/L11674_balanced_twisted_family_exclusion/_proof
desc: "A balanced Euclidean numerator conditionally excludes every coprime two-type Christoffel antiperiod source."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L11674_balanced_twisted_family_exclusion/_proof

***

Standing: author-derived, not independently reviewed. The algebraic
construction, nonvanishing and height estimate below are unconditional in
their stated domain. The ordinary-source exclusion in Section 7 is
conditional on the explicit logarithmic estimate and retained source
floors identified below. No assertion of unrestricted source coverage,
new integer target, primitive-rank descent, or a solution of L526 follows.

## 1. The exact source being eliminated

Let s,p be positive coprime integers, n=s+p, and order s copies of loop
type (0,0,4) and p copies of type (0,0,8) by the Christoffel rotation
v_j=j*p mod n. The [[research/g0_cycles/nonaffine_words/rotation_eliminants/twisted_source|weighted source construction]]
gives the literal two-half construction. Its half counts and conductor are

    t=6+12s+16p, R=11+21s+25p, H=2^R-3^t>0.

The complete E=2^R+3^t cancellation is already an identity. Ordinary
admission requires the other complete cancellation H|C(U)+C(V), not
merely cancellation of the radical of H. After the retained weighted
reanchoring this is equivalent to vanishing modulo H of

    F = j + d1 F_n(n,ell;Theta,z) + (d0-d1) F_s(n,ell;Theta,z). (P1)

where

    F_L(n,e;X,Y) = sum_{v=0}^{L-1} X^v Y^floor(ev/n),
    z=2^11/3^6, mu0=2^21/3^12, mu1=2^25/3^16,
    ell*p == 1 (mod n), 1<=ell<n,
    b=(1+s*ell)/n, c=b-ell, Theta=mu0^b mu1^(-c),
    c0=90135659, c1=6960201179,
    d0=c0/3^12, d1=c1/3^16, j=14867/2^11.

All divisions in these definitions are by units modulo H. In particular
there is no assumed modular nth root. The full source relation is
mu0^s mu1^p=z^(-1) modulo H. The weight 4 in the paired carries from
which c0,c1,j arise is essential; deleting it changes admission.

The following convenient numerical identities will be used as rational
identities, not as identities in two independent formal variables:

    d2=d0-d1=325*2^20/3^16,
    d=d2*mu1^(-1)=325/32,
    A=d1*(mu0/mu1)+d2*mu1^(-1)
      =325/32+c1/(16*3^12).                              (P2)

## 2. Prefix reciprocity and its first failed bound

For gcd(n,e)=1, 1<e<n, n=q*e+r, and 1<=L<=n, put
h=floor(e(L-1)/n). Summing the jumps of floor(ev/n) gives

    (X-1)F_L(n,e;X,Y)
      = X^L Y^h-1
        +(1-Y)X/Y * (F_{h+1}(e,r;X^qY,X)-1).             (P3)

Indeed a jump to height a occurs at ceil(na/e)=qa+floor(ra/e)+1,
for 1<=a<=h; r*a is not divisible by e in that range. Substitution
of these jump positions in (X-1)F_L proves (P3). The e=1 base is
(X-1)F_L=X^L-1. The empty prefix has value zero.

Keep a common product Q of all the factors X_i-1 and construct the
numerators by multiplication. Never cancel any X_i-1 modulo H.
At the period-7156 source Q has a common factor 7 with H.

The unbalanced recursion does not always give a numerator smaller than H.
The exact replay of the unbalanced construction gives (s,p)=(3,5), with
215 numerator bits versus 199 H bits and floor(|N|/H)=43059, and
(8,13), with 514 versus 504 bits and quotient floor 843. Thus that
uniform-size claim is false, not merely unproved.

Use the exact orientation reversal, for L>=1,

    F_L(n,e;X,Y)
      =1+Y^(-1)*(F_L(n,n-e;XY,Y^(-1))-1).                (P4)

For v>0, floor(ev/n)=v-1-floor((n-e)v/n); v=0 supplies the separate
constant. Apply (P4) whenever 2e>n, at every level, before (P3).
This is the balanced recursion used below. It repairs both counterexamples.

## 3. Exact clocks and prefix endpoints of the balanced recursion

A count pair (k,a) denotes the rational unit 2^a/3^k. Write

    T=(t,R), Z=(6,11), V0=(12,21), V1=(16,25), rho=V0-V1=(-4,-4).

Pairs may be changed by an integer multiple of T when choosing a unit
modulo H. Choose each X_i with -t/2<=k_i<t/2. After this choice, do
not reduce products of these units by T: the resulting numerator is an
unfolded Laurent polynomial with fixed integer coefficients.

At a balanced state (n_i,e_i), let sigma_i be the sign of the centered
X_i clock. There are integers u_i,v_i with

    0<u_i<n, |v_i|<u_i,
    n=u_i*n_i+v_i*e_i,
    X_i = sigma_i*(e_i/n)*(T-Z)+(u_i/n)*rho.              (P5)

Here and below the equality for X_i is an equality of count pairs. The
corresponding pair for Y_i is
-sigma_i*(n_i/n)*(T-Z)+(v_i/n)*rho modulo T. Initially (u,v)=(1,0).
Before an orientation reversal, Euclid changes these parameters by

    (sigma,u,v) -> (-sigma,q*u+v,u).

An orientation reversal changes them by
(sigma,u,v)->(-sigma,u+v,-v). These formulas prove (P5), its integrality,
and n=u*n_i+v*e_i by induction. Since q>=2 at a balanced nonterminal
state, 0<u and |v|<u persist; then n>u*(n_i-e_i)>=u.

The formula really gives the centered representative. For sigma=+1,
0<k_i<(t-6)e_i/n<=t/2-3. For sigma=-1 and e_i<n_i/2, the integer
gap from one half and t/n>12 put |k_i|<t/2; the only equal-half
case is the terminal (n_i,e_i)=(2,1), dealt with below. The same
conclusion holds there. Consequently all nonterminal clocks have
|k_i|>=20 and have sign sigma_i. No X_i is the rational number 1.

Let L_i be the prefix length descending from the original s. The stronger
endpoint invariants are

    e_i*L_i == -sigma_i (mod n_i),
    h_i=(e_i*L_i+sigma_i)/n_i,
    s=u_i*L_i+v_i*h_i.                                  (P6)

They hold initially because ell*s==-1 modulo n. Under Euclid,
L_{i+1}=h_i and h_{i+1}=L_i-q*h_i before reversal; under reversal,
h becomes L-h. These transformations preserve (P6).

At a nonterminal state, 2<=L_i<n_i and
floor(e_i(L_i-1)/n_i)=h_i-1. Using
T-Z=n*V0-p*rho, (P5) and (P6) gives

    n_i X_i+(e_i-1)Y_i == rho-Y_i,
    L_i X_i+floor(e_i(L_i-1)/n_i)Y_i == -V1-Y_i           (P7)

modulo T. At the terminal e_i=1 there are exactly two cases:

* sigma=+1: L_i=n_i-1, u_i=p, X_i=V0; the second endpoint
  remains -V1-Y_i.
* sigma=-1: L_i=1, u_i=s, X_i=-V1; the second endpoint is -V1.

This terminal exception must be retained. It is responsible for one of
the two possible small 3-adic endpoint contributions below.

Write D for the number of balanced states. Then 2^D<=n. The balanced
remainders obey

    sum_i e_i <= 3n/4.                                  (P8)

For completeness, let S(n,e) be that sum. Geometric decrease gives
S(n,e)<=2e. Inductively the remaining sum after e is at most
min(3e/4,2r), where r is the least positive remainder. If n=q*e+r,
q>=2, use 2r when 5r<=2e and 3e/4 otherwise, giving S<=3n/4.
If n=q*e-r, q>=3, r<=e/2, then S<=7e/4<3n/4. The e=1
base is immediate. This proves (P8).

It follows from (P5) that

    sum_i |k_i| <= 3t/4+4D.                              (P9)

Put alpha=R/t. For this family alpha<7/4 since R-7t/4=1/2-3p<0;
H>0 gives alpha>log_2(3). Formula (P5) also gives

    |a_i-alpha*k_i| < 4.                               (P10)

Indeed the transverse values of T-Z and rho are -11+6alpha and
-4+4alpha; their absolute contributions are less than 3/4 and 3.

## 4. The unfolded numerator

At each state let G=d1 F_{n_i}+d2 F_{L_i}-d0. Reversal (P4) acts
on G by multiplication by Y^(-1). At every nonterminal state, (P3)
and (P7) therefore give

    (X_i-1)G_i = M_i+B_i G_{i+1},
    M_i=A/Y_i-d0 X_i,
    B_i=(1-Y_i)/Y_i * X_i^delta_i,                       (P11)

where delta_i=1 if the next state is not reversed, and delta_i=0
if it is reversed. At the terminal, omit the B term. Use the same
M if its sign is positive; for a negative terminal add

    d*(1-Y_i^(-1))                                     (P12)

to M_i, exactly as required by the exceptional endpoint in (P7).

Let eta=1 if ell<=n/2 and eta=z^(-1) otherwise. Start from the base
and clear each X_i-1 by multiplication, setting

    Q=product_i (X_i-1),   N=Q*(j+d0+eta*G_0).           (P13)

Equation (P13) denotes the expanded Laurent polynomial obtained by the
recursion, not division by Q in the residue ring. It satisfies

    N == Q*F (mod H).                                  (P14)

Thus ordinary admission implies H divides any integer obtained from N
by clearing its powers of 2 and 3. The converse is not asserted. Q may
share a factor with H, and no prime power of H has been discarded.

When computing an explicit polynomial, combine the numerical constants
as in (P2) before estimating support: d=325/32 and
A=325/32+c1/(16*3^12). Treating 2 and 3 as independent formal variables
would not justify those combinations. All support estimates below refer
to this explicit rationally equal representation.

## 5. Uniform nonvanishing of N

This proof concerns the rational value of the unfolded expression, whose
modular transfer is (P14). It does not identify that rational value with
the positive source carry before period reduction.

Since every X_i has nonzero clock, Q is nonzero as a rational number.
For i>=1, Y_i=X_{i-1}^epsilon with epsilon=+1 or -1, and
delta_{i-1}=(1+epsilon)/2. The clocks of X_i and Y_i have opposite
signs. Telescoping the B factors in (P11) gives

    G_0=M_0/(X_0-1)
       +c * sum_{i=1}^{D-1} sign_i *
          X_{i-1}^delta_{i-1} M_i/
          ((X_{i-1}-1)(X_i-1)),                        (P15)

where c=(1-Y_0)/Y_0 and each sign_i is +1 or -1. The signs need
not be determined for nonvanishing. To verify the telescoping, use

    (1-Y_i)/Y_i
      =(-1)^delta_{i-1} (X_{i-1}-1)X_{i-1}^(-delta_{i-1}).

Use the 3-adic valuation v_3. We have v_3(A)=v_3(d0)=-12 and
v_3(d)=v_3(j)=0. For the ordinary M_i part of an interior term
in (P15), its valuation is at least

    min(|k_{i-1}|,|k_i|)-12.                            (P16)

This follows by expanding its two summands: the A summand contains
X_{i-1}^{1-delta}, while the d0 summand contains
X_{i-1}^delta X_i. In each of the four possible clock-sign cases,
their valuations after the denominators are |k_i|-12 and
|k_{i-1}|-12 in some order. All nonterminal contributions have
valuation at least 8.

The terminal contribution modulo 3^4 is particularly small:

* If X_i=mu0, the ordinary M part is, up to sign,
  b=c1/2^25 modulo 3^4. Its other summand has valuation at least 8.
* If X_i=mu1^(-1), that ordinary part has valuation at least 4.
  The correction (P12), after cancellation of X_{i-1}-1, is
  up to sign d/(X_i-1), hence up to sign d modulo 3^4.

First suppose ell<=n/2. Then Y_0=z, eta=1, and
c=z^(-1)-1==-1 modulo 3^6. If D>1, the initial term combined with
d0 is

    d0+M_0/(X_0-1)=(A/z-d0)/(X_0-1),

of valuation at least 8. Hence N/Q modulo 81 is one of
j+b, j-b, j+d, j-d. Their residues are 59 or 54, both nonzero.
If D=1, X_0=mu0 and N/Q==j-c0/2^21==54 modulo 81.
Thus in this orientation 0<=v_3(N/Q)<=3.

Now suppose ell>n/2. Then Y_0=z^(-1), eta=z^(-1), and
eta*c=1-z^(-1) is a 3-adic unit. The initial part is

    j+d0+eta*M_0/(X_0-1)
      = j+d0-A + (A-z^(-1)d0)X_0/(X_0-1).              (P17)

The last term has valuation at least 8 for D>1 and at least 4
for D=1. But

    j+d0-A = j-d+(16c0-c1)/(16*3^12),
    v_3(16c0-c1)=9.

This has valuation -3. All other terms in (P15), including the
terminal correction, are 3-adically integral after multiplication by
eta*c. If D=1, (P12) contributes d*(z^(-1)-1), also integral.
Therefore v_3(N/Q)=-3 in this orientation. In both orientations N!=0.

The small modular constants used here are
j=16, b=43, d=38, c0/2^21=43 modulo 81. No probabilistic or
generic noncancellation assertion enters the proof.

## 6. Uniform height after clearing only units

The support of Q is the subset-sum box of the count pairs X_i. Expand
(P15) after multiplication by Q. For i>=1, its ordinary M terms use
the remaining Q factors and, respectively,

    X_{i-1}^{1-delta},  X_{i-1}^delta X_i.

These both fit inside the same subset-sum box. The terminal correction
cancels X_{i-1}-1 and also fits that box. The fixed coefficient units
are supported in the following finite set of count pairs:

    B={(0,-11),(12,0),(-6,-16),(6,-15),
       (0,-5),(12,-4),(6,-11)}.                         (P18)

For example eta*c is always plus or minus (z^(-1)-1), and A has
pairs (0,-5),(12,-4), so (P18) includes all interior terms. The
initial terms and the possible one-state correction are included too.

The k-width of B is 18. Its transverse width a-alpha*k is less
than 21 for log_2(3)<alpha<7/4. Thus (P9)-(P10) give

    k_max-k_min <= 3t/4+4D+18,
    transverse width < 4D+21.                           (P19)

The coefficient l1 norm of this expansion is less than

    (D+1)*2^(D+33).                                    (P20)

For a direct accounting, the (j+d0)Q term contributes at most
(14867+c0)2^D. Each of the D ordinary boundary terms contributes
at most (c1+325+c0)2^(D-1), and the terminal correction contributes
at most 650*2^(D-1). Their sum is strictly below (P20).

Let a_min be the smallest 2-exponent among the expanded monomials and
k_max the largest 3-denominator exponent. Form the nonzero integer

    Nhat=2^(-a_min) 3^k_max N.

For any monomial, its size after this clearing is at most
2^(alpha*(k_max-k_min)+transverse_width). This follows from
alpha>log_2(3); replacing the remaining 3 powers by the corresponding
alpha slope can only enlarge it. Equations (P19)-(P20) imply

    log_2 |Nhat| < 3R/4 +12D+86+log_2(D+1),
    |Nhat| < 2^(3R/4+86) n^13.                         (P21)

The latter uses 2^D<=n and D+1<=n. The constant 86 is explicit:
the preceding bound is 3R/4+(4alpha+5)D+18alpha+54+log_2(D+1),
and alpha<7/4 makes the D coefficient less than 12 and the constant
less than 86. Clearing denominators uses only powers of 2 and 3,
both coprime to H. Thus ordinary admission still implies H|Nhat.

## 7. Conditional exclusion of every source in this family

Assume this word is the parity exponent word of a nontrivial positive
ordinary periodic orbit. Retain the source floors from the existing
finite replay: its minimum is at least 330750 and its original primitive
odd period is at least 1636. Also assume the explicit logarithmic input

    Lambda=R log 2-t log 3 >= R^(-13.3).                 (P22)

The published statement of that input was checked in the earlier work;
its proof has not been reconstructed here. This remains a conditional
theorem, not a new independently established logarithmic bound.

Multiplying the ordinary equations over the full 2t phases gives
R/t<=log_2(3+1/330750)<8/5. The last strict inequality is certified
by (3*330750+1)^5<2^8*330750^5. Since n<t/12, (P21) becomes

    0<|Nhat| < 2^(6t/5+86) (t/12)^13.                  (P23)

On the other hand (P22) implies

    H=3^t(exp(Lambda)-1) >= 3^t R^(-13.3)
      >3^t/(2t)^14.                                  (P24)

For every integer t>=818 the upper bound in (P23) is below (P24).
Raising the required inequality to the fifth power reduces it to

    3^(5t) 12^65 > 2^(6t+500) t^135.                   (P25)

The base t=818 is true by exact integer arithmetic. The ratio of
left to right increases for t>=818 because
3^5*818^135>2^6*819^135 and (t+1)/t decreases. Hence (P25) holds
throughout that range. Thus 0<|Nhat|<H contradicts H|Nhat.

Finally the full displayed period is 2t, so the original primitive
period is at most 2t; the retained floor 1636 forces t>=818. This
does not count a repeated presentation as a smaller primitive source.
It merely uses the elementary upper bound on its primitive period.
The contradiction excludes all coprime positive multiplicities in the
stated two-type Christoffel construction under the retained inputs.

## 8. Evidence, controls and scope

The [[research/g0_cycles/nonaffine_words/rotation_eliminants/evidence/_index|portable exact replay]]
checks the clock and prefix invariants, numerical constants, complete
source transfer, 3-adic nonvanishing, support, coefficient norm, and
the exact base and induction inequalities. It covers all 1695 coprime
s,p>0 with s+p<=80 and H>0, plus (35,197),(55,89),(89,144).
Those tests check the construction; the written argument above supplies
the universal quantifier. Powers of 2 and 3 removed from the raw
numerator may differ between rationally equal polynomial representations.

The argument uses positive unit forcing twice: the exact ordinary
admission H|C(U)+C(V), and the source floors and slope bound. A changed
forcing f only gives H|f(C(U)+C(V)); the nonunit factor f cannot be
discarded. In particular the rational controls are not excluded by
this unit-forcing contradiction. Positive 3x-1 and negative unit cycles
have the opposite conductor sign, so (P24) is unavailable. The 5x+1
controls require its own multiplier, carries, conductor and logarithmic
slope; the constants (P2), the valuation -12, and the source floors do
not transfer. The replay retains the literal native controls with their exact forcing.

The estimate applies to the precise family stated here. It does not encode arbitrary ordered antiperiod lists,
the four-type period-31202 hard instance, or a general ordinary source
by this balanced two-unit polynomial. The existing three-multiplier
failure is still a failure of the one-coordinate model. Nor does this
produce an actual equal half when none exists. GAP8 outside the declared
family and the independent GAP5 remain open, as does the unrestricted
least-source supplier, which retains its L526-equivalent classification.


## Explicit inputs and verification

Every logarithmic exclusion on this page is conditional on
Lambda=R log 2-t log 3>=R^(-13.3) when Lambda>0, R>=t>=2.
This is the specialization (u_0,u_1,u_2)=(0,R,-t) of
[[../library/rhin_1987_pade_effective_measures/proposition|Rhin's published Proposition, display (7) on p. 160]].
Its statement was checked against the print; its proof is not reproduced
or independently verified here. The separate estimate with exponent
7.616 and an unspecified threshold is not used.

The [[research/g0_cycles/nonaffine_words/residue_lag_transport/supplier_limits|retained finite source floor]]
supplies minimum at least 330750 and original primitive odd period
K>=1636 for a nontrivial positive ordinary cycle. These are named
inputs, not consequences of a word census.

Ordinary admission uses the whole D|C. Changed forcing d supplies only
D|dC. Positive 3x-1 and negative unit cycles have the opposite conductor
sign; 5x+1 changes the multiplier, carries and logarithmic slope. None
of the exclusions transfers unchanged to those controls. This page
records an author argument, not an independent verification.
