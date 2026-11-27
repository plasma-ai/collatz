---
name: theory/models_computation/pair_trace/L1401_discounted_potential_obstruction/return_witnesses
desc: "Discounted valuation limits, an expanding adjacent return, a finite all-discount sign certificate, and delayed poles at positive integer starts."
tags: []
sources: []
created: 2026-10-24T14:56:03Z
updated: 2026-10-24T14:56:20Z
---

# theory/models_computation/pair_trace/L1401_discounted_potential_obstruction/return_witnesses

Use the conventions of [[theory/models_computation/pair_trace/L1401_discounted_potential_obstruction/_index|L1401,
whose potential exclusions these witnesses support]]. Every limiting
inequality is tested at explicit positive integer starts.

## Finiteness and resolvents

For x>0, T(x)+1<=(3/2)(x+1). Consequently

~~~text
0<=a(T^j x)<=log_2(x+1)+j log_2(3/2).
~~~

This bounds F_theta and W_theta by convergent discounted polynomial series,
without assuming that x ever reaches 1. Index shifting gives

~~~text
F_theta(Tx)=(F_theta(x)-a(x))/theta,
W_theta(Tx)=(W_theta(x)-a(x)^2)/theta.
~~~

For theta=1/2 and integer L_0=(x+1).bit_length(), the tails after M terms
are at most

~~~text
F tail <= 2^(-M)[2(L_0+M)+2],
W tail <= 2^(-M)[2(L_0+M)^2+4(L_0+M)+6].          (T)
~~~

These bounds use the weaker a(T^j x)<=L_0+j, so their evaluation is exact
rational arithmetic.

## Anchor limits

First K parities agree for integers congruent modulo 2^K, and induction gives

~~~text
T^j(m+v*2^K)=T^j(m)+v*3^(A_j(m))*2^(K-j),  j<=K. (P)
~~~

For fixed positive integers u,v,

~~~text
F_theta(u+v*2^K)->F_theta(u),
W_theta(u+v*2^K)->W_theta(u).                     (PA)
~~~

Indeed a(T^j u)<K-j for j<=K/2-O_u(1), by the height bound and
log_2(3/2)<1. Formula (P) fixes these initial valuations. The omitted
tails are bounded by theta^(K/2-O(1)) times a polynomial in K, and tend
to zero. The error is exponentially small times a polynomial; in particular
K times that error also tends to zero.

For a fixed negative integer m, let tau be its first time to -1, if any.
For any fixed positive integer v, as K tends to infinity through positive
starts v*2^K+m,

~~~text
F_theta(v*2^K+m)/K -> alpha(m),
W_theta(v*2^K+m)/K^2 -> alpha(m),
alpha(m)=theta^tau/(1-theta) if tau is finite, and 0 otherwise. (NA)
~~~

For each fixed j, (P) shows that the normalized valuation tends to 1 if
T^j(m)=-1 and to 0 otherwise. The height bound supplies a summable
majorant proportional to theta^j(1+j)^2 for both limits. Dominated
convergence proves (NA). A fixed finite set of possible positive v has
the same limit. No classification of arbitrary negative trajectories is
needed: all anchors used below have the explicitly displayed paths.

## Expanding adjacent return

Put h=22, u=1817598, u'=2072698. Direct iteration gives parity words

~~~text
u:   0111111111001101101000,
u+1: 1111111111011000000011.
~~~

Each word has 14 odd entries. For every n congruent to u modulo 2^22,
the parity identity proves

~~~text
T^22(n)=(4782969*n+10623730)/4194304,
T^22(n+1)=T^22(n)+1,
mu=4782969/4194304=3^14/2^22>1.                 (ER)
~~~

Both endpoints of this return have primitive state s_0. For
n=2^K+u, K sufficiently large, Q initially equals 200 and finally
equals 8. F and W at both ends have bounded positive-anchor limits,
while

~~~text
L_final-L_initial -> 2 log(mu),
L_initial/K -> ell=2 log 2.
~~~

The affine fixed point is the negative rational -2124746/117733. This is
a finite expanding cylinder, not a positive cycle or an assertion that a
positive integer can follow the word forever.

## A finite certificate for every discount

For either u=1817598 or u=1817599 put

~~~text
c_t=a(T^(t+22)u)-a(T^t u),
C_j=sum_(t=0)^j c_t,
D_j=sum_(r=0)^j C_r.
~~~

Exact iteration yields the following certificate. Here tau is the first
entry time into {1,2}.

| u | T^22(u) | tau | T^tau(u) | max D_j, 0<=j<tau | C_(tau-1) | D_(tau-1) |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1817598 | 2072698 | 104 | 2 | 0 | -41 | -3019 |
| 1817599 | 2072699 | 150 | 2 | -8 | -54 | -6317 |

Since 22 is even and the final cycle is 2,1, c_t=0 for t>=tau.
Thus C_j stays negative and D_j continues decreasing. Two sums give

~~~text
F_theta(T^22 u)-F_theta(u)
 = sum_(t>=0) c_t theta^t
 = (1-theta)^2 sum_(j>=0) D_j theta^j < 0.        (FD)
~~~

All D_j are nonpositive and some are negative. The last series converges
absolutely because D_j is eventually linear. This proves separately
Delta_X(theta)<0 and Delta_Y(theta)<0 for every 0<theta<1. The
[evidence entry point](evidence/main.py) reconstructs all entries from the
two indicated integers, including every D_j; it does not assume general
positive convergence.

For theta=1/2, a shorter quantitative certificate is useful. The first
twelve valuations at the final endpoints are

~~~text
2072698: 0,1,0,0,3,2,1,0,0,0,0,1,
2072699: 2,1,0,2,1,0,1,0,0,2,1,0.
~~~

Their discounted partial sums are 1569/2048 and 2901/1024. The F tail
in (T), with L_0=21 and M=12, is at most 17/1024 each. Comparing with
the first twelve terms at the initial endpoints gives

~~~text
Delta_X(1/2)+Delta_Y(1/2)<=-45819/2048<-22,
1<mu<7/6.                                      (FD-half)
~~~

## Delayed poles at positive integer starts

For n=1 modulo 4 there is a two-step adjacent return with equal odd counts:

~~~text
(n,n+1) -> ... -> (B(n),B(n)+1), B(n)=(3n+1)/4.  (CR)
~~~

Fix z in {-5,-8,-3} and j>=2, and put c=1-z. For each sufficiently
large K, choose the unique b in {1,...,3^j} satisfying 2^K*b=c modulo
3^j. The integer

~~~text
n_(K,j,z)=1+4^j*(2^K*b-c)/3^j                    (IR)
~~~

is positive and equals 1 modulo 4^j. Its pair executes j returns (CR),
with parity words (10)^j and (01)^j, and

~~~text
T^(2j)(n)=2^K*b+z,
T^(2j)(n+1)=2^K*b+z+1.
~~~

Every even return has state s_0. Initial Q equals 2. The final anchors have
the following first hitting times of -1:

| z | first endpoint | second endpoint |
| ---: | :--- | :--- |
| -5 | never: cycle -5,-7,-10 | 2 |
| -8 | 3 | never: cycle -7,-10,-5 |
| -3 | 3 | 1 |

For fixed j, all valuations in the first 2j steps are bounded independently
of K. At an even prefix the fixed rational part is
1-(4/3)^r*c for some r>=1; it and the other endpoint never equal -1.
At an odd prefix the two fixed parts are (3q+1)/2 and (q+1)/2,
where q=1-(4/3)^r*c; neither equals -1 for c in {6,9,4} and r>=1.
Their denominators are odd, so adding the high power of two stabilizes
each valuation. This justifies using (NA) after the bounded prefix.

Take K to infinity with j fixed. At the initial pair,

~~~text
L/K -> ell=2 log 2,
F_i/K -> alpha_i,
W_i/K^2 -> alpha_i.
~~~

For z=-5 only alpha_Y=theta^(2j+2)/(1-theta) is nonzero. For z=-8
only alpha_X=theta^(2j+3)/(1-theta) is nonzero. For z=-3 the two
values are theta^(2j+3)/(1-theta) and theta^(2j+1)/(1-theta).
After the first two-step return each alpha is multiplied by theta^(-2).
Then j may tend to infinity, making the one-pole alpha arbitrarily small.
This order of limits is used in the proof; the changing family is not
treated as one infinite orbit.

## Positive shadows and common odd segments

For K>=4, the positive pair (2^K-5,2^K-4) shadows the negative paths
-5,-7,-10 and -4,-2,-1 for K steps. Formula (P) gives

~~~text
Q_0=8,
d_t=2-floor(t/3), 2<=t<=K.                       (SH)
~~~

The pair (2^K-1,3*2^K-1), with d=-1, occurs after one step from the
positive adjacent start 2^(K+1)-2. Its primitive state is (-1,-2),
which stays constant for the next common odd step. Here Q=1,
L=2K log 2+log 3, and each endpoint has initial valuation sequence
K,K-1,...,1,0. The discounted tails are exponentially small times a
polynomial in K. It follows that

~~~text
F_theta(X)=F_theta(Y)+o(1)
 = K/(1-theta)-theta/(1-theta)^2+o(1),
W_theta(X)=W_theta(Y)+o(1)
 = K^2/(1-theta)-2K theta/(1-theta)^2
   +theta(1+theta)/(1-theta)^3+o(1).             (CO)
~~~

Thus, with S=F_X+F_Y, J=W_X+W_Y and u=2 log(3/2),

~~~text
L/K -> ell, S/K -> s=2/(1-theta),
Delta L=u, Delta S -> -s, Delta J/K -> -2s,
Delta Q=0.                                     (COD)
~~~

All witness reductions are author-recorded. The finite arithmetic has a
re-runnable check; no independent examination of the limiting proofs is
claimed.
