---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/paid_selection/source_price_transport/primitive_tail_body/cell_transport
title: Exact quality cells and the conditional two-direction consumer
desc: |
  Complete local membership, primitive E/C transport, a three-specific finite pd horizon and the fully stated source-dependent consumer interface.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Exact quality cells and the conditional two-direction consumer

All algebra below has author-derivation standing. It supplies no cofinal
acquisition estimate. The analytic consumer remains conditional on the
explicit valuation estimate stated below; finite evidence does not verify
that estimate or its published source proof.

## The fixed ordinary source

Write z=x+1>=2 and Y_t=x_t+1 for a positive ordinary shortcut orbit.
Its branches are E:Y->3Y/2 on even Y and C:Y->(Y+1)/2 on odd Y.
Write a_t=3^k_t and a_t z+E_t=2^t Y_t, with a_0=1 and E_0=0.
Set C_t=E_t/a_t and rho_t=2^t/a_t. Native five uses z=3x+1
and the same formulas with 3 replaced by 5.

Fix an early positive-depth anchor and its precision floor M0. The body
of [[theory/g2_divergence/L10272_complete_primitive_price_body/_index|L10272's complete original optimizer]]
contains primitive pairs (A,B) with odd A>0, V=Az+B>0,
nu=v2(V)>=M0, and Q=2^nu/(A+|B|)>=1/q, where q>=2 is fixed.
At a cut t, let B_q(t) be the least maximum local coefficient norm of
two distinct such rays. Distinct primitive rays are independent. A=0
and zero evaluation cannot provide either required direction.

Ordinary integrality gives Q<=z: 2^nu<=V<=z(A+|B|). A hypothetical
DIV+H2 supplier of Q>z is intended to contradict this inequality;
the inequality does not refute the conditional supplier itself.

## Exact local membership

Put Y=Y_t, a=p^k, C=E_t/a and rho=2^t/a, with p=3 or 5.
For a primitive local pair (alpha,beta), alpha>0 and
S=alpha Y+beta>0, its raw original is

```text
(a alpha, E_t alpha+2^t beta).
G = gcd(a alpha, E_t alpha+2^t beta)
  = 2^min(v2(alpha),t) p^min(vp(S),k).
```

Indeed a prime outside {2,p} dividing both coordinates would divide
alpha and beta. At 2 the leading coordinate and beta determine the
minimum order. At p, use the evaluation and gcd(alpha,S)=1.
This is the complete content, as in
[[theory/g2_divergence/L10270_complete_local_signed_price/_index|L10270's bidirectional content calculation]].

The primitive original has odd leading coefficient exactly when
v2(alpha)<=t. In that case put

```text
nu = t+v2(S)-v2(alpha),
d = S/[2^v2(S) p^min(vp(S),k)].
```

This d is the original odd core V/2^nu. It must not be replaced by
the completely p-stripped core of S. Since gcd(alpha,S)=1, at most
one of v2(alpha),v2(S) is positive. If v2(alpha)>t, the displayed
candidate nu is negative, so the condition nu>=M0 already excludes
that case. Direct cancellation of G gives

```text
Q = rho S/{d[alpha+|alpha C+rho beta|]}.                 (S)
```

Substitute alpha C+rho beta=rho S-alpha z. The inequality Q>=1/q
is exactly

```text
rho S(d-q)/(d(z-1)) <= alpha <= rho S(d+q)/(d(z+1)).    (I)
```

Together with nu>=M0 this is the complete local criterion, including
even alpha and all eligible old anchors. Only when the signed beta
term is negligible does it approximate a simple bound on d using
W_t=(z+C_t)/(1+C_t).

The state (z,q,M0,t,Y_t,k_t) includes density information. Describing
membership by this state does not rule out a useful dynamical potential.
It also does not identify intrinsic local price with paid row price.
If v2(S)=j>0, the next j parity letters agree with those of the
2-adic rational -beta/alpha. That rational itinerary need not be a
cycle; no boundedness theorem for its cleared-denominator map is used.

## Primitive transport and its limit

For a fixed original V=2^nu d and r=min(k_t,vp(A)), h=A/p^r,
the local pair is

```text
(2^max(t-nu,0)h,
 2^max(nu-t,0)p^(k_t-r)d-2^max(t-nu,0)hY_t).
```

The original, nu, d and Q stay fixed. Exact one-step maps are

```text
E: (alpha,beta) -> (2alpha,p beta)/g,
   g=2^[beta even] p^[p divides alpha];
C: (alpha,beta) -> (2alpha,beta-alpha)/g,
   g=2 if alpha and beta are odd, and g=1 otherwise.
```

Here brackets denote indicators. Local evaluation becomes pS/g on E
and S/g on C. These maps bijectively transport the whole fixed-original
body. For p=3 the inverse maps are the primitive forms of
(3alpha,2beta) and (alpha,2beta+alpha), respectively. Both forward
and inverse maximum norms increase by at most a factor three. Thus

```text
B_q(t)/3 <= B_q(t+1) <= 3B_q(t).                      (T)
```

This yields no favorable drift. A fixed original eventually exhausts
both its binary precision and native leading content; its local leading
coefficient then doubles at every step. Renewal selects a second order
statistic over transported fixed originals, not new originals born at a cut.

## A specifically-three finite full-pd certificate

Full pd at a state Y means 3v2(Y_h)<=3v2(Y)+2h for every h>=0.
Positivity gives Y_h<=Y(3/2)^h and integrality gives v2(Y_h)<=log2(Y_h).
Consequently

```text
3v2(Y_h)-2h <= 3log2(Y)-h log2(32/27).
```

All inequalities beyond H are automatic if
(32/27)^H >= (Y/2^v2(Y))^3. Taking H=13*bit_length(Y) suffices,
since 32^13>8*27^13. Full pd is therefore exactly its finite check
through that H together with this automatic tail.

The comparison uses 27<32. Native five instead has 125>32, so this
argument fails there. It does not prove H2, bound the depths of cofinal
cuts, or give a useful acquisition rate. Merely knowing a lookahead of
order log Y does not meet the optional consumer scale below.

## Complete cost and coordinate translation

For an odd-leading primitive original let
h=2^min(t,nu)3^min(k_t,v3(A)). Its local pair is
(2^t A,a_t B-AE_t)/h. If an actual coefficient row outputs
sigma(A,B), define, using its actual last active column U,

```text
K_i = a_(i+1)+E_(i+1),
J_col = sum_i K_i |c_i|/sigma,
J_end = K_U sum_i |c_i|/sigma.
```

Triangle inequalities and monotonicity of K_i give the exact chain

```text
P <= max(2^t,a_t+E_t)(A+|B|)/h
  <= max(2^t,a_t+E_t)J_col/h
  <= max(2^t,a_t+E_t)J_end/h.                        (C)
```

These are different norms. The [fixed-bank argument](fixed_bank.md)
proves the converse comparison of paid quality with original quality
up to a single source-dependent constant. That implication does not
need real-tail convergence.

In unshifted coordinates n=z-1 and X=Y-1, the original and local
coordinate changes are (A,B)->(A,A+B) and
(alpha,beta)->(alpha,alpha+beta). They preserve evaluation, gcd and
independence; they distort either maximum norm by at most two and
original Q by at most two. Thus a shifted supplier with Q>=1/q
and local price B supplies unshifted quality >=1/(2q) and price <=2B.
Its source/core term is retained; no change of the original is involved.

## Conditional two-direction consumer

The analytic input used here is the following qualified estimate, including
its multiplicative-dependence exceptions: after common powers are removed
from a crossed equation U2^j-V3^i=D0!=0, with the unit coefficients and
|D0| bounded by R, a two-logarithm specialization gives

```text
j <= C0(1+log R)(1+log(i+2))^2.                      (A)
```

This is the stated consumer input, not an additional theorem proved by
the present finite tests. Its source is the specialization of
[[../library/bugeaud_laurent_1996_padic_distance_powers/theorem_3|published Bugeaud-Laurent Theorem 3, whose independence and height hypotheses must be retained]].
The source extraction is claims-checked; its proof is not verified here.
Dependent unit ratios require their separate elementary treatment.

For two good local rows of price B<=Y, write
S_i=alpha_i Y+beta_i=2^j_i 3^i_i d_i. The residual cores obey
1<=d_i<=qz. Independence gives

```text
alpha_1 S_2-alpha_2 S_1
  = alpha_1 beta_2-alpha_2 beta_1 = D !=0,
|D| <= 2B^2.
```

The common powers of 2 and 3 divide D, so they are bounded by 2B^2.
For aligned exponents the residual difference is bounded elementarily;
for crossed exponents the remaining equation has coefficients bounded by
Bqz and right side bounded by 2B^2. Apply (A) with
R=max(2,Bqz,2B^2). Real size gives i=O(j+1+log R).
Inverting j=O((1+log R)(1+log(j+2+log R))^2) and reinserting
the common factors yields the conditional conclusion

```text
log(Y+1) <= C H(1+log H)^2, H=1+log max(2,Bqz,2B^2). (CON)
```

For one fixed z and q, this excludes a cofinal pair along Y->infinity
with log(B+1)=o(log(Y+1)/(1+log log(Y+e))^2). It is not a
source-uniform assertion about finite large states. For example,
z=2^N-4, N>=3, M0=2 has B_q(0)=4 for every q>=2 while Y=z
is arbitrarily large; log(qz) is then of order log Y. Below price 4
only (1,0) has the required precision, while (1,4) supplies the second
ray at price 4.

No Dubickas theorem or strict-limsup margin is a premise. The remaining
supplier, precisely stated on the [owning page](_index.md), is unknown.

## Exact finite evidence and controls

The [evidence entry](evidence/_index.md) compares (I) with direct original
pullbacks on 28,072 primitive pairs and checks 2,346 eligible transports.
It reconstructs twenty selected full-cost rows, including native-five
prices B_2(40)=2260 and B_2(81)=33544 at z=22, and replays the exact
5/3 fixed-dual violation at z=61356. The native-three small renewals
include x=27, cuts 23 to 26, with B_2 increasing from 2 to 3 but
B_8 remaining 2; x=31 has B_2 increasing from 1 to 2.

Signed sources z=-4,-16 retain 67 nonzero-row transport checks on their
periods 3 and 11. Positive-height inequalities are not applied to them.
The EEC direction (1,4) vanishes at z=-4 and cannot be a consumer
witness. Native-five arithmetic satisfies the same content identities;
no infinite five-map tail or divergent ordinary orbit is asserted.
