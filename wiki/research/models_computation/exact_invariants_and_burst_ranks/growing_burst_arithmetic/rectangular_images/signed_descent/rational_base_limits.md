---
name: research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/rational_base_limits
title: "Rational-base shadows and their arithmetic limits"
desc: "The exact nearest-integer dictionary, a failed solenoid dimension count, and the fully cleared repetition price."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T02:57:58Z
---

# Rational-base shadows and their arithmetic limits

***

This is author mathematics for the bounded paired calibration of
[the signed descent](calibration.md). It does not exclude that class and
supplies no reduction of arbitrary divergent Collatz conductors into it.
Formal words and actual power shadows must be distinguished throughout.

## Exact ordinary-source dictionary

Set P=243,Q=128,R=P-Q=115,rho=P/Q,lambda=Q/P. An infinite native positive
path in the integer chart obeys

    Q y_(j+1)=P y_j+R epsilon_j,
    epsilon_j in {0,1}, y_j=-epsilon_j mod Q,
    y_0>0, y_0=106 mod115.

The original is x_0=(36y_0-251)/115; the chart retains both complete
conductors in each pair. Growth is y_(j+1)>=rho y_j, with equality for
zero carry. A periodic word of length ell has the two-adic anchor

    -R sum_(i<ell) epsilon_i P^(ell-1-i) Q^i/(P^ell-Q^ell),

which lies in [-1,0] as a rational real number. An eventually periodic
native positive path would have this nonpositive anchor at its periodic
tail. Thus both symbols recur on an infinite positive path. Consequently

    C=y_0+(R/P)sum_(k>=0)epsilon_k lambda^k

lies strictly between y_0 and y_0+1. With eta=C/Q and
M_j=(y_j+epsilon_j)/Q, direct substitution gives nearest-integer errors

    r_j=eta rho^j-M_j,
    P r_j=u_(j+1)-epsilon_j,
    u_(j+1)=(1-lambda)sum_(k>=0)epsilon_(j+1+k)lambda^k.

They satisfy 0<|r_j|<1/P and epsilon_j=[r_j<0]. Conversely any eta>0
with nonzero nearest-integer errors in this interval gives the integer

    d_j=P M_j-Q M_(j+1)=Q r_(j+1)-P r_j.

The four sign cases (++),(+-),(-+),(--) force respectively 0,-1,1,0.
Therefore d_j=epsilon_j-epsilon_(j+1) and y_j=Q M_j-epsilon_j obeys
the displayed recurrence. These y_j are ordinary integers and eventually
positive since y_j rho^(-j) tends to Q eta. The specified coset must still
be imposed; the converse across all cosets is not the restricted target.

The corresponding two-adic set is

    E={-(R/P)sum_(k>=0)epsilon_k lambda^k : epsilon_k in {0,1}}.

The calibration gap is exclusion of positive ordinary integers congruent
to 106 modulo 115 from E. First differing digits at position h give
valuation exactly 7h: the leading difference is odd, and the tail after
factoring lambda^h is divisible by 2^7. Thus E has strong separation and
Hausdorff dimension 1/7 in the usual two-adic metric. Thinness alone
excludes no particular ordinary integer.

For every formal binary word with both symbols recurring, the u formula
defines errors in the arc and satisfies the difference recurrence. It
does not construct integers M_j for a single eta. The alternating word
01 has formal errors 1/371,-1/371 and anchor -128/371. It is not a
positive integer source. Formal positive entropy therefore says nothing
by itself about existence or entropy of actual confined power shadows.

## Elementary radius and two-sided constraints

If |r_j|<theta/P with theta<=P/(P+Q), then |d_j|<1, hence d_j=0.
Coprimality implies Q^j divides M_0 for every j, so M_0=0 and eta=0,
a contradiction. The threshold is 243/371. Every nonzero integer
polynomial (Qz-P)h has l1 norm at least P+Q: its lowest and highest
nonzero coefficients have magnitudes at least P and Q at distinct places.

On formal words whose constant runs have length at most G, the extremal
weighted tail is (1^G0) repeated and gives

    theta_G=(1-lambda^G)/(1-lambda^(G+1)).

A run restriction concerns formal words; it does not establish that any
corresponding actual power shadow exists, or a ceiling for all methods.

If an integer coefficient row c annihilates digit shifts 0,...,ell+m-1,
put X=sum c_i y_i, Y=sum c_i y_(i+ell), Z=sum c_i y_(i+ell+m). Recurrence
and coprimality give a single integer s with

    X=Q^(ell+m)s, Y=P^ell Q^m s, Z=P^(ell+m)s.

The extra ell powers of P in Y are accompanied by the original shift
price rho^ell. Their net logarithmic contribution is ell log2 Q, already
present in X. These two windows do not supply an independent extra rate.
The evidence tests 120 rows on twenty native finite words, keeping zero
outputs as zero rather than nonvanishing certificates.

## The solenoid dimension count does not separate the source

Consider (R x Q_2 x Q_3)/Z[1/6] under multiplication by P/Q, in the
box [-1/P,1/P] x Z_2 x Z_3 with its ordinary product metric. The box
injects into this quotient: a diagonal rational difference integral at
both 2 and 3 is an integer, and its real size here is less than one.

The real digit IFS has images [0,lambda] and [1-lambda,1], whose union
is [0,1] since lambda>1/2. For any formal error word set

    a_j=-(1/P)sum_(k>=0)d_(j+k)lambda^k in Z_2,
    b_(j+1)=(P b_j+d_j)/Q, with arbitrary b_0 in Z_3.

All three coordinates satisfy Q w_(j+1)=P w_j+d_j. Their classes follow
the solenoid map and stay in the box. The closed trapped set therefore
projects onto [-1/P,1/P] x Z_3. This Lipschitz projection proves its
Hausdorff dimension is at least 2, contradicting the proposed count
1+1/7. A graph over the adic digit set need not preserve dimension:
the digit-to-real map has different cylinder contraction rates.

The desired point is on the specified leaf represented by (eta,0,0).
Representatives in the box have their two adic coordinates equal to the
same negative ordinary integer. The exact dictionary already makes the
possible eta set countable. Neither countability nor a generic slicing
bound proves that this particular leaf has no point. Fixed-leaf arithmetic
separation remains unproved; there is no general barrier to real or adelic
methods in this dimension calculation.

## A fully paid periodic-completion product

The [[../library/adamczewski_bugeaud_2007_digit_complexity/_index|Adamczewski–Bugeaud integer-base result]]
concerns actual Hensel digits, not the digits of sum epsilon_k(128/243)^k.
Its irrationality and digit hypotheses are not discarded here. No theorem
from that source is used as a premise of the following elementary calculation.

A nonzero periodic completion with prefix length u and period length v
has

    X=P^(u+v), Y=P^u Q^v, D=X-Y,
    f_per=sum_(i<u)epsilon_i lambda^i
          +lambda^u sum_(i<v)epsilon_(u+i)lambda^i/(1-lambda^v),
    N=D f_per/P in Z,    periodic source=-R N/D in [-1,0].

If the word of one fixed integer y agrees for L digits, Q^L divides
yD+RN. At the first differing digit its 2-adic valuation is exactly 7L.
At infinity and 3 use coordinate forms on (X,Y,N); at 2 use X,Y and
y(X-Y)+RN. These are independent rational forms for a fixed y. Their
complete product is

    (N/3^v3(N))*|yD+RN|_2.

For fixed initial nonzero digits, N has real order P^(u+v), rather than
Q^(u+v). The six native finite tests have primitive vector (X,Y,N) and
N a three-unit. Thus this construction's small-product exponent still
requires a positive margin in

    L log Q > (u+v)log P.

For L=u+w v it is w>log(P)/log(Q)+(log(P)/log(Q)-1)u/v. The same
threshold follows directly from positivity and divisibility. Invoking a
fixed-dimensional theorem does not remove this rational-denominator cost.
Additional 3-content fails on the displayed tests; a real small-value
form with coefficient lim N/X would need an algebraicity premise not
established for the native real limit. No exclusion for every w>1 follows.

The periodic-anchor check covers all 1,022 binary words of lengths 1
through 9; the completion-product check uses six fully realized finite
words, and 1,500 formal tail intervals check the error formula. These
finite algebra checks neither identify a shared infinite source nor
supply the recurrence/occurrence theorem needed by the full target.
