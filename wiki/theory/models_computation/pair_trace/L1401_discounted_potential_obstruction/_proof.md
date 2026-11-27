---
name: theory/models_computation/pair_trace/L1401_discounted_potential_obstruction/_proof
desc: "Expanding returns, delayed poles and common odd segments impose incompatible coefficients on the three stated potential families."
tags: []
sources: []
created: 2026-10-24T14:56:03Z
updated: 2026-10-24T14:56:20Z
---

# theory/models_computation/pair_trace/L1401_discounted_potential_obstruction/_proof

Use the definitions in [[theory/models_computation/pair_trace/L1401_discounted_potential_obstruction/_index|the
statement of L1401]]. The exact witnesses and their limiting reductions are
proved in [return_witnesses.md](return_witnesses.md). In every part suppose
that constants c>0 and finite C_0,C_1 give

~~~text
V_t>=c*d_t^2-C_0,     V_(t+1)-V_t<=C_1            (B)
~~~

for all positive adjacent starts and all times. Summing the second
inequality bounds the change over any h-step block by h*C_1.
Only coefficients at s_0=(0,-1) are needed in parts (i) and (ii).

## (i) Quadratic first moments and nonnegative second moments

At s_0 write M=(m_ab), with indices 0,X,Y for L,F_X,F_Y, and write
rho_X,rho_Y for the nonnegative W coefficients. M is an arbitrary finite
real symmetric matrix; positive semidefiniteness is not assumed.

At the initial pair (2^K,2^K+1), Q=2 and F,W are bounded. For the first
endpoint the series are theta^K/(1-theta^2); for the second use the
positive-anchor limit at 1. Since L/K tends to ell=2 log 2, coercivity at
d=0 forces m_00>=0.

Apply the two-step drift bound to the one-pole families (IR), first z=-5
and then z=-8. With j fixed let K tend to infinity. If alpha is the
nonzero normalized first-moment limit and alpha'=theta^(-2)*alpha, the
change divided by K^2 yields

~~~text
(alpha'-alpha)
 [2 ell m_0i + m_ii(alpha'+alpha) + rho_i] <= 0,
                                                  i=X,Y.
~~~

Both block endpoints are s_0, Q stays bounded, L/K has the same limit,
and the terms h.Z and G disappear at this scale. Letting j grow after
the K limit makes alpha,alpha' tend to zero. Therefore

~~~text
2 ell m_0i+rho_i<=0, hence m_0i<=0.              (1)
~~~

Next apply the 22-step expanding return (ER) to n=2^K+1817598.
The Q and W endpoint differences remain bounded. The F differences
tend separately to Delta_X(theta)<0 and Delta_Y(theta)<0 by (FD).
The V difference divided by K tends to

~~~text
2 ell [2 m_00 log(mu)+m_0X Delta_X+m_0Y Delta_Y]. (2)
~~~

The terms quadratic only in F, and all linear terms, have bounded
endpoint differences and disappear in this limit. Each summand in
brackets is nonnegative, by m_00>=0, (1), log(mu)>0 and Delta_i<0.
The bounded drift makes their sum nonpositive. Strictness of these
signs forces

~~~text
m_00=m_0X=m_0Y=0.
~~~

Equation (1) and rho_i>=0 now force rho_X=rho_Y=0. The one-pole drift
inequality then forces m_ii<=0. Coercivity at each initial one-pole
family, divided by K^2, forces m_ii*alpha^2>=0. Thus both diagonal
entries m_XX,m_YY vanish.

Only m_XY can remain. For the z=-3 family, both alpha_X,alpha_Y are
positive. Initial coercivity gives m_XY>=0. The two-step return
multiplies their product by theta^(-4)>1, so bounded drift gives
m_XY<=0. Hence the entire matrix M(s_0) and both rho_i(s_0) vanish.

At the initial pairs (2^K-5,2^K-4), V_0 is now Q_0=8 plus linear
terms in L,F_X,F_Y and the fixed G(s_0). It is O(K). But (SH) gives
d_K=2-floor(K/3). Summing (B) to H=K and then using coercivity would
give c[2-floor(K/3)]^2<=O(K), a contradiction. This proves (i).

## (ii) State-dependent scalar second moments of either sign

Write beta_0,lambda_0,G_0 for the values at s_0. The powers-of-two
initial pairs used above force beta_0>=0 by coercivity. The expanding
return has bounded W and Q differences, while

~~~text
L_final^2-L_initial^2 ~ 8K log(2) log(mu)>0.
~~~

Bounded drift therefore forces beta_0<=0, hence beta_0=0.

For (2^K-5,2^K-4), Q_0=8 and (NA) gives

~~~text
(W_X+W_Y)/K^2 -> theta^2/(1-theta)>0.
~~~

Coercivity at d=0 now forces lambda_0>=0. To get the opposite
inequality, use the two-step return from n=2^K-7, whose final pair is
(3*2^(K-2)-5,3*2^(K-2)-4). Both ends have state s_0 and bounded Q.
The left negative anchors -7 and -5 never reach -1; the initial right
anchor -6 reaches -1 at time 4 and the final right anchor -4 at time 2.
Thus

~~~text
(W_sum_final-W_sum_initial)/K^2
 -> (theta^2-theta^4)/(1-theta)>0.
~~~

Bounded drift forces lambda_0<=0, hence lambda_0=0. The initial V
on (2^K-5,2^K-4) is exactly 8+G_0. Formula (SH) and (B) again give a
quadratic lower bound with a linear upper bound. This proves (ii).

## (iii) Constant coefficients with signed second moments and cross terms

Put S=F_X+F_Y and J=W_X+W_Y. In this part

~~~text
V=Q+beta L^2+2gLS+lambda J
~~~

has constant real coefficients. Initial powers-of-two pairs force
beta>=0. The expanding return yields

~~~text
2 beta log(mu)+g(Delta_X+Delta_Y)<=0.
~~~

Since Delta_X+Delta_Y<0 and beta>=0, this requires g>=0.
The one-pole two-step returns, after division by K^2, require

~~~text
lambda<=-2 ell g,     ell=2 log 2.              (3)
~~~

At the actual common-odd states in (CO), use (COD). With
u=2 log(3/2)>0 and s=2/(1-theta)>0,

~~~text
Delta V/K -> 2 beta ell u+2g s(u-ell)-2s lambda.
~~~

By (3) this is at least 2 beta ell u+2g s(u+ell). Bounded drift
forces beta=g=0. Then (3) gives lambda<=0 and the common-odd drift
gives lambda>=0. All three coefficients vanish. The remaining V=Q
fails (B): for n=2^K-5 one has Q_0=8 and
Q_2=(K-4)^2+(K-2)^2, contradicting the two-step upper bound. This
proves (iii).

## Why a signed repair was a real additional test

For theta=1/2 the explicit potential

~~~text
V=Q+L^2+(1/25)L(F_X+F_Y)-(1/10)(W_X+W_Y)        (4)
~~~

is uniformly coercive, even though its second-moment coefficient is
negative. The series height bound gives
J<=A L^2+B L+C with A=2/(log 2)^2<8 and finite constants B,C.
The cross term is nonnegative, so (4) is at least
Q+(1-A/10)L^2-(B/10)L-C/10, and hence at least d^2/2-C' for a
finite constant C'.

This repair passes the leading delayed-pole constraint:
2 ell/50-1/10<0. It also passes the expanding-return constraint,
since (FD-half) gives
2 log(mu)+(Delta_X+Delta_Y)/50<1/3-22/50<0.
Nevertheless its common-odd drift coefficient is strictly positive by
the calculation in part (iii). The failed ingredient is the drift,
not the lower bound. State-dependent signed cross terms are outside
part (iii), because its common-odd state differs from s_0.

## Scope and verification

These arguments use real positive integer families to test bounds uniform
in the initial pair. They neither assume fresh random high bits at late
times nor construct a divergent positive integer. They establish no bound
on the signed covariance of a fixed finite set of starts.

The coefficient arguments and limiting reductions are author-recorded.
The only extended finite arithmetic is the return and sign certificate,
recomputed by [the evidence program](evidence/main.py). Its successful
execution does not certify the whole proof or raise the claim above tier 0.
