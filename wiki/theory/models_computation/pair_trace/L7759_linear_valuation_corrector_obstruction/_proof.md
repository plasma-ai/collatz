---
name: theory/models_computation/pair_trace/L7759_linear_valuation_corrector_obstruction/_proof
desc: "Integer burst families force transport inequalities for coefficient tails; all-odd tests then contradict sublinear accumulated drift."
tags: []
sources: []
created: 2026-10-27T11:25:00Z
updated: 2026-10-27T11:25:00Z
---

# theory/models_computation/pair_trace/L7759_linear_valuation_corrector_obstruction/_proof

***

Put $a=\log(3/2)>0$, $b=\log2$, and $k(x)=v_2(x+1)$.
Assume the family in the [statement](_index.md) exists. Extend all
$w_{u,j}$ by zero outside their finite windows and set

$$
S_{u,j}=\sum_{i\ge j}w_{u,i},\qquad
\delta_u=\alpha_u-\alpha_{u+1}.
$$

## Integer test families

For any integer $t\ge1$, $3^t$ divides $2^{2\cdot3^{t-1}}-1$.
This follows by induction from $2^2=1+3$ and cubing a number congruent
to one modulo $3^t$. For fixed $u\ge2,j\ge0$, choose arbitrarily large
$L$ with $L+1$ a multiple of $2\cdot3^{u+j-1}$. Then

$$
m=\frac{2^{u+j}(2^{L+1}-1)}{3^{u+j}}-1 \tag{1}
$$

is an ordinary positive integer. Its first $u+j$ inputs are odd; their
successor is $2^{L+1}-2$, which is even, followed by $L$ odd inputs.
The coefficient after the even step is $(3/2)^{u+j}/2\ge9/8$.
All transitions used below are therefore inside the original live prefix.
At time $u$, the future valuations before this even step stay bounded as
$L$ grows, while those after it equal $L$ minus their distance from it.
Also $\log(x_u+1)=Lb+O(1)$.

## Restrictions imposed by boundedness and drift

First $\alpha_u\ge0$: at positive integers divisible by $2^{h_u+1}$,
all valuations in $F_u$ vanish, and these integers are unbounded.
To compare $\alpha_u$ and $\alpha_{u+1}$, take a current state $x$ divisible
by enough powers of two that both future windows vanish, and require
$3^u\mid x+1$. The two congruences are compatible. The positive source
$2^u(x+1)/3^u-1$ has $u$ initial odd inputs, reaches $x$, and its next
even transition survives because $u\ge2$. Let $x$ grow along the
progression in the claimed drift inequality. Its logarithmic coefficient
is $\alpha_{u+1}-\alpha_u$, so $\delta_u\ge0$. Hence
$\alpha_u\downarrow\alpha_\infty\ge0$.

Boundedness below of $F_u$ also implies

$$
S_{u,j}\ge-b\alpha_u\quad(j\ge0). \tag{2}
$$

For $j=0$ take $x=2^L-1$. For $j\ge1$, prescribe $j-1$ odd inputs,
one even input and then $L$ odd inputs, using the same construction as
(1), with $j-1$ in place of $u+j$; for $j=1$ simply use
$x=2^{L+1}-2$. The coefficient of $L$ in $F_u(x)$ is
$b\alpha_u+S_{u,j}$, proving (2).

Apply the drift inequality at time $u$ to (1) and compare its coefficients
of $L$. The future long-run terms start at $j+1$ in $F_u$ and at $j$ in
$F_{u+1}$. The claimed right side is independent of $L$, so

$$
S_{u+1,j}\le S_{u,j+1}+b\delta_u. \tag{3}
$$

Iteration of (3) gives, for $2\le v<u$,

$$
S_{u,j}\le S_{v,j+u-v}+b(\alpha_v-\alpha_u). \tag{4}
$$

Fixing $v=2$ shows all tails are uniformly bounded above: the first term
is eventually zero, and there are only finitely many earlier tails.
Equation (2) bounds them below uniformly as well. For any fixed $v$, the
first term in (4) vanishes once $u-v>h_v$. Let $u\to\infty$, then
$v\to\infty$, to get $\limsup_u S_{u,0}\le0$. In particular

$$
\sum_{u=2}^U S_{u,0}\le o(U). \tag{5}
$$

Only this upper bound is asserted; the sum need not converge absolutely.

## The retained time boundaries yield a contradiction

For a finite $U$, set $K=1+\max_{2\le u\le U+1}h_u$. The hypothesis
$h_u=o(u)$ gives $K=o(U)$. At each $u=2,\ldots,U$, test the inequality
on the genuine source $m=2^{u+K}-1$. At that time,

$$
\log(x_u+1)=u\log3+Kb,\qquad
k(T^i(x_u))=K-i
$$

through every required window, and the current transition is odd and live.
Write

$$
T_u(K)=KS_{u,0}-\sum_{j\ge1}S_{u,j}.
$$

The uniform tail bounds and $h_u<K$ give $T_u(K)=O(K)$ uniformly in
these times. Direct substitution gives the tested drift exactly as

$$
a+a\alpha_{u+1}-(u\log3+Kb)\delta_u
+T_{u+1}(K)-T_u(K)-S_{u+1,0}. \tag{6}
$$

Since $\sum\delta_u<\infty$, splitting this sum at any fixed index
shows $\sum_{u=2}^Uu\delta_u=o(U)$. Also
$K\sum\delta_u=o(U)$. The $T$ terms in (6) telescope to two
$O(K)=o(U)$ boundary terms, while (5) bounds the last sum below by
$-o(U)$. Summing (6) therefore gives at least $aU-o(U)$. The asserted
upper bound sums to $\log((U+2)/3)=o(U)$, a contradiction.

The same proof excludes any finite right-side sequence whose cumulative
sum is $o(U)$. Different ordinary sources are used to test a universal
certificate. Their inequalities can be summed because the coefficients
$\alpha_u,w_{u,j}$ are source independent; no infinite orbit is inferred
from changing realizers.

## Fixed coefficients as a simpler subcase

If $F$ is time independent with a fixed window, (1) at $u=2$ has valuation
increments $L$ at any chosen position $j$ and $-1$ at every other
position. The log-height increment stays bounded. Thus the drift
inequality forces each $w_j\le0$. Boundedness below already gives
$\alpha\ge0$. At $u=2$ on $m=2^{h+4}-1$, all required inputs are odd,
so the drift is $(1+\alpha)a-\sum_jw_j\ge a>\log(4/3)$.
This supplies a direct contradiction without the time-dependent argument.

The theorem addresses this exact potential architecture. Aggregate signed
prefix bounds and coefficients depending on the original source are outside
its quantifiers.
