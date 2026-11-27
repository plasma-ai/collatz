---
name: theory/g0_cycles/unit_support/L7890_positive_mixed_pell_balance/_proof
desc: |
  Chebyshev growth excludes sign changes in an all-odd first-layer dependence; proportional junctions remain the exact exception.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/unit_support/L7890_positive_mixed_pell_balance/_proof

***

## Literal data

Use the hypotheses and notation of the statement. L7888 gives that all relevant
primes are at least 5, every source state is nonsquare, every $u_i,v_i>1$
retains a source prime and loses a source prime, and every $j_i\ge5$ is odd
and prime to 3. At a junction write $n=uW^2=vZ^2$, $j=j_i$, $J=j_{i-1}$,
$N=\operatorname{val}(n)$, $U=\operatorname{val}(u)$ and
$V=\operatorname{val}(v)$. On retained primes, and only there,

\[
 U_p=N_p-2v_p(j),\qquad V_p=N_p-2v_p(J).
\]

For $h\ge0$ define $U_{-1}(X)=0$, $U_0(X)=1$ and
$U_{h+1}(X)=2XU_h(X)-U_{h-1}(X)$. For odd $j=2h+1$ set
$W_j=U_h+U_{h-1}$ and $V_j=U_h-U_{h-1}$. Then

\[
 W=W_j(6u+1),\qquad Z=V_J(2^{a'+1}v-1),
\]

where $a'=a_{i-1}$. These are the literal odd-index factors of L7888.

For $X\ge2$ and $h\ge1$, the recurrence gives positive increasing $U_h$ and

\[
 W_j(X)>(2X-1)^h,\quad
 W_j(X)\le (2X+1)(2X)^{h-1},\quad
 (2X-1)^h\le V_j(X)<(2X)^h.
\]

For the last inequalities use $v_0=1,v_1=2X-1$ and
$v_{h+1}=2Xv_h-v_{h-1}$: $v_h>v_{h-1}>0$ supplies both induction steps.
In particular $V_j(X)\ge(2X-2)^h$.

## No opposite-sign junction

Disjoint state supports reduce any nonzero relation to

\[
 \lambda_{i-1}V_{i-1}-\lambda_i U_i=\kappa_iN_i,\qquad
 \sum_i\kappa_i=0.
\]

Each $U_i,V_{i-1}$ has a zero coordinate and a positive coordinate, so its
class modulo $\mathbb QN_i$ is nonzero. A zero $\lambda$ therefore propagates
around the cycle, contradicting nonzero dependence. All $\lambda_i\ne0$.

Suppose one junction changes sign. Scale it to $LV+BU=\kappa N$ with
$L,B,\kappa>0$, and put $x=\kappa/L$, $y=\kappa/B$. The lost-prime sets
$A_0=\{p:U_p=0\}$ and $B_0=\{p:V_p=0\}$ are disjoint. For the parts
of an integer supported on these sets, put
$P=\log u_{B_0}$ and $Q=\log v_{A_0}$. At these coordinates the relation
gives $\log n_{A_0}=Q/x$ and $\log n_{B_0}=P/y$. The retained-prime law gives

\[
 W^2=n_{A_0}\prod_{p\mid u}p^{2v_p(j)}\le n_{A_0}j^2,
 \qquad Z^2\le n_{B_0}J^2.
\]

Growth of the literal factors, using $2(6u+1)-1>12u$ and
$2(2^{a'+1}v-1)-2\ge7v$ for $a'\ge1,v\ge5$, yields

\[
 \frac Qx\ge(j-1)P+(j-1)\log12-2\log j,
 \qquad
 \frac Py\ge(J-1)Q+(J-1)\log7-2\log J.
\]

Both constant terms are positive for $j,J\ge5$. Hence $P,Q>0$, and
substitution forces $xy<1/((j-1)(J-1))$.

For $p\in A_0$, $V_p=xN_p$ is a positive integer and
$N_p(1-x)=2v_p(J)$. Thus $0<x\le1$ and

\[
 x\ge\frac1{1+2v_p(J)}\ge\frac1{1+2\log_5J}.
\]

This is also true when $x=1$. Similarly $y\ge1/(1+2\log_5j)$.
For real $m\ge5$, $1+2\log_5m\le m-1$: the gap is positive at 5
and its derivative is $1-2/(m\log5)>0$. This contradicts the strict upper
bound for $xy$. Positive integral valuations, the unit offset and the
multiplier 3 enter explicitly; this is not a formal real-vector argument.

## Positive balance and proportional endpoints

All coefficients have one sign. Make them positive. A zero coordinate of
$U$ gives $\kappa\ge0$ and a zero coordinate of $V$ gives $\kappa\le0$.
Thus $\kappa=0$ everywhere and $\lambda_{i-1}V=\lambda_iU$.
The converse follows by summing the deflated columns. Clearing denominators
gives an ordinary nonnegative integer occupation, not endpoint matching.

Write $\lambda_i/\lambda_{i-1}=r/s$ reduced. Then $U=sG,V=rG$ for an
integer vector $G$, so $u=g^s,v=g^r$. A source prime of odd valuation is
retained in both endpoints; therefore $r,s$ are odd. Subtracting their
retained-prime identities gives

\[
 (r-s)v_p(g)=2(v_p(j)-v_p(J)).
\]

The asserted index divisibilities follow. Since $n=uW^2=vZ^2$, a literal
unequal junction must satisfy

\[
 \begin{aligned}
 r>s:&\quad W_j(6g^s+1)=g^{(r-s)/2}V_J(2^{a'+1}g^r-1),\\
 s>r:&\quad g^{(s-r)/2}W_j(6g^s+1)=V_J(2^{a'+1}g^r-1).
 \end{aligned}
\]

In particular $g\le\max(j,J)$. These equalities are constraints, not solved
equations. If every coefficient ratio were 1, $u_i=v_{i-1}$ at every
junction and the deflated rows would form a cycle with the original exponent
word. Its affine period map has a unique rational fixed point, forcing
$u_i=n_i$, contrary to proper deflation. The ratios multiply to 1, so there
are at least two unequal ones in opposite directions.

## Matched junctions and full scalar characters

The polynomial endpoint evaluations give
$W_j(X)\equiv j\pmod{X-1}$ and
$V_J(X)\equiv(-1)^{(J-1)/2}J\pmod{X+1}$. If $u=v$ then $W=Z$, so
$2u\mid j-(-1)^{(J-1)/2}J$.

The equality $j=J$ is impossible. For $a'=1$, its incoming argument
$4u-1$ is smaller than $6u+1$, and $V_j$ is strictly increasing for
$X\ge1$ while $V_j<W_j$. One can check monotonicity from
$V_j(\cosh t)=\cosh(jt/2)/\cosh(t/2)$ by differentiation.
For $a'\ge2$, the incoming $V_j$ is at least $(16u-3)^h$, whereas
the outgoing $W_j$ is at most $(12u+3)(12u+2)^{h-1}$; the former is
strictly larger for $u\ge5$. Thus the nonzero divisible difference has
absolute value at most $j+J$, proving the bound on $u$.

Finally, a zero-away-prime combination of the original ratio columns has
constant coefficients, since their disjoint-state incidence kernel is
$\mathbb Q\mathbf1$. Its dyadic/3 coordinates therefore have slope
$A/k$. The positive deflated balance has coordinates
$(\sum\lambda_i a_i,-\sum\lambda_i)$, so belongs to the old full
rational span exactly when its mean is $A/k$. Away-prime dependence alone
does not remove this second character.

## Scope and exact tests

The exact inverse used in the finite search is justified by
$(2X-1)^H\le V_{2H+1}(X)<(2X)^H$: the integer $H$th root recovers
$2X-1$. Every surviving candidate is checked in the full polynomial equality.
The declared bounds and the primitive-prime overlap control are retained in
[[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/mixed_pell_balance|the junction analysis]].
Negative unit-3 cycles through 5 and 17 and positive unit-5 cycles through
13 and 17 have fundamental rows; the positive unit-3 fixed row has index 2.
They are outside the all-odd nonfundamental hypotheses. The rational unit
word and its ordinary offset-47 clearing fail respectively integrality and
unit offset. No cycle is excluded by this proposition.
