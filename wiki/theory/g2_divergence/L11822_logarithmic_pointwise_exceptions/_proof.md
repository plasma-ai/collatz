---
name: theory/g2_divergence/L11822_logarithmic_pointwise_exceptions/_proof
title: "Exceptional bounded-offset returns and eventual identities \u2014 proof"
desc: "Ordinary correction estimates give quantitative bounds; the existing L6000 finite-prefix reciprocal bound forces eventual affine identities without bounded hit gaps."
tags: []
sources: []
created: "2026-10-29T17:08:00Z"
updated: 2026-10-29T18:41:09Z
---

# Exceptional bounded-offset returns and eventual identities — proof

***

Use $F_w(z)=(3^{A_w}z+C_w)/2^L$ for a word of length $L$.
For hits at clocks $a<b$, put $L=b-a$, $x_a-2y_a=c$ and
$x_b-2y_b=c'$. Their two literal words $u,v$ satisfy exactly
$$
(3^{A_v}-3^{A_u})x_a-3^{A_v}c+2C_v-C_u+2^L c'=0. \tag{1}
$$
If the odd counts agree, the coefficient of $x_a$ vanishes and (1)
is the affine identity $F_v\circ h_c=h_{c'}\circ F_u$.
Otherwise it fixes one exceptional source value. This dichotomy
does not require a bound on $L$.

For positive actual segments define
$$
S_x=\sum_{a\le i<b,\ x_i\ \mathrm{odd}}
       \log\left(1+\frac1{3x_i}\right),\qquad
S_y=\sum_{a\le i<b,\ y_i\ \mathrm{odd}}
       \log\left(1+\frac1{3y_i}\right).
$$
Multiplication of the literal step ratios gives
$$
(A_v-A_u)\log3
=\log\frac{1-c'/x_b}{1-c/x_a}-(S_y-S_x). \tag{2}
$$
If all segment values, endpoints included, are at least $H>R$,
the absolute endpoint logarithm is at most
$\log((H+R)/(H-R))$. An exceptional interval with $H>2R$ therefore
requires
$$
|S_y-S_x|\ge\epsilon
:=\log3-\log\frac{H+R}{H-R}>0. \tag{3}
$$
Without distinctness one already has
$|A_v-A_u|\log3\le\log((H+R)/(H-R))+L\log(1+1/(3H))$.

We now use ordinary arithmetic and divergence. Every orbit value after
the first odd step is a unit modulo three: an odd step gives $2$
modulo three, and division by two preserves being a unit. Each orbit
also has no repeated value, since repetition gives a periodic tail.
Order a segment's $A$ odd values as $z_0<\cdots<z_{A-1}$.
They occupy the two unit classes modulo six. The least possible
successive gaps alternate between two and four, giving
$z_j\ge H+3j-1$. With $g=H-1>0$, positivity of corrections and a
decreasing-sum integral bound give
$$
S\le\sum_{j=0}^{A-1}\frac1{3(g+3j)}
 \le\frac1{3g}+\frac19\log\left(1+\frac{3A}{g}\right). \tag{4}
$$
For $A=0$ this is immediate. For $A>0$, isolate the first term,
integrate from zero to $A-1$, and weaken $A-1$ to $A$.

Since $\max(S_x,S_y)\ge|S_y-S_x|\ge\epsilon$ and both odd counts
are at most $L$, (4) proves
$$L\ge\frac g3\left(\exp(9\epsilon-3/g)-1\right). \tag{5}$$
If $H\to\infty$ and $R/H\to0$, the right side is
$(6560+2/3-o(1))H$. For $H>\max(4,2R)$, the inequality
$e^{-3/g}\ge1-3/g$ supplies the exact rational weakening
$$
L\ge\frac{(H-4)3^9((H-R)/(H+R))^9-(H-1)}3. \tag{6}
$$
Taking integer ceilings in (6) for $(H,R)=(10,1),(100,1),(1000,1)$
gives respectively $6465,526064,6417850$.

For the global bound, take the $a_0,H_0$ in the statement. The counted
consecutive-hit intervals have disjoint half-open interiors, and each
costs at least $\epsilon_0$ in the sum of the two nonnegative
corrections by (3). Apply (4) to each entire orbit segment of length
$T$, with at most $T$ odd states in each, to obtain
$$
J(T)\epsilon_0\le\frac2{3g_0}
                  +\frac29\log(1+3T/g_0). \tag{7}
$$
In particular, if infinitely many exceptions occur and $T_j$ is the
completion clock of the $j$th counted one relative to $a_0$, then
$$
T_j\ge\frac{g_0}3
       \left(\exp((9\epsilon_0/2)j-3/g_0)-1\right). \tag{8}
$$
The $O(\log T)$ estimate alone permits infinitely many sparse exceptions
and places no bound on the intervening identity lengths.

## Eventual identities from the finite-prefix reciprocal bound

[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 supplies the uniform finite-prefix reciprocal bound]]:
for every nonrepeating finite positive ordinary orbit segment whose
values are at least $M\ge1$,
$$
\sum_i\frac1{x_i}\le K M^{-1/40},\qquad
K=\frac8{1-2^{-1/40}}. \tag{9}
$$
Every divergent ordinary orbit is nonrepeating. Apply (9) to increasing
finite prefixes of a tail and take the monotone limit. Its reciprocal
sum is finite. Hence both nonnegative cumulative correction series
$S_x(0,t)$ and $S_y(0,t)$ converge, since
$\log(1+1/(3z))\le1/(3z)$ for $z>0$.

Let $O_x(t),O_y(t)$ count odd steps before $t$, and put
$D_j=O_y(t_j)-O_x(t_j)$. Multiplying the literal step ratios from
the same two originals $n,m$ gives exactly
$$
D_j\log3+S_y(0,t_j)-S_x(0,t_j)
=\log\frac n{2m}+\log(1-c_j/x_{t_j}). \tag{10}
$$
The last term tends to zero because the offsets are bounded and the
source diverges. Both correction series converge, so the integer
sequence $D_j$ converges and is eventually constant. Consecutive late
hit intervals therefore have equal odd counts; (1) makes each of them
an affine identity. Only finitely many exceptional intervals occur,
without a bound on either the hit gaps or their word lengths.

Quantitatively, an exceptional nonrepeating segment with all values
at least $M>R$ would require
$$
\log3\le\log\frac{M+R}{M-R}+\frac K{3M^{1/40}}. \tag{11}
$$
Indeed (9) bounds each correction by the second term, and the absolute
difference of two nonnegative quantities is at most their maximum.
The right side tends to zero for fixed $R$. Thus an eventual height
threshold excludes exceptions independently of segment length.
The weaker assumption $M>2R$ alone is not asserted to suffice.

This is a composition with the existing author-recorded L6000, not a
new reciprocal theorem or an independent verification of that premise.
The ordinary one-path hypothesis in (9) cannot be replaced by distinct
arbitrary integers, formal tapes, or a changing family of finite
realizers. Eventual identities do not acquire any paid output, imply
equal parity words, bound complete output depth, or supply H2 coverage.

## Finite witnesses and native controls

The actual pair $(n,m)=(7,3)$ has words `111010` and `110001` over
six clocks, endpoints $10,2$, and offsets $1,6$. Their odd counts
are four and three. This positive literal example shows why pointwise
edges cannot all be treated as identities; both orbits converge, so it
does not contradict the conditional bounds for divergent orbits.

For native controls the same product identity uses
$\log(1+b/(qx_i))$ and $\log q$. The signed-three cycles from $5,17$
over 33 clocks have odd-count difference $-1$, endpoint ratio one
and correction ratio three. The positive-five cycles from $1,13$
over 35 clocks have difference $+1$, endpoint ratio one and correction
ratio $1/5$. They repeat values, so distinctness packing is unavailable.
Signed corrections are negative; the positive-five unit restriction
is modulo five. No native cycle satisfies the positive-three divergent
packing hypotheses. No full-output-envelope or H2 acquisition follows.
