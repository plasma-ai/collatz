---
name: theory/models_computation/tao_power_rate/L13834_tail_of_the_greatest_offset/_proof
desc: |
  Stop forward slopes to get a lower bound.
  Control intersections by fixing the shorter
  word. The integrable excess of squares on
  inverse branches gives the signed error in
  a renewal equation.
tags: []
sources: []
created: 2026-12-13T11:37:00Z
updated: 2026-12-13T11:37:00Z
---

# theory/models_computation/tao_power_rate/L13834_tail_of_the_greatest_offset/_proof

[[theory/models_computation/tao_power_rate/L13834_tail_of_the_greatest_offset/_index|..]]

***

## The branch measures

For a forward word $w=(g_1,\ldots,g_n)$ of positive
gaps put $h_i=\sum_{l\le i}g_l$, $h_0=0$, $H=h_n$ and
$$
 P_w=\sum_{i=1}^n 3^{n-i}2^{h_{i-1}},\quad
 V_w=P_w/3^n,\quad L_w=3^n2^{-H}.
$$
It sends $x$ to $L_w(x+V_w)$. On the ternary integers
the image $D_w$ of the units has mass $2\cdot3^{-n-1}$
and lies in the class $2^{-H}P_w\bmod3^n$. Scaling
by $L_w$ multiplies Haar measure by $3^{-n}$.
All intermediate images are units. Thus
$M_n=\sup_{|w|=n}{\bf1}_{D_w} L_w V_w$.

Write $I_g u=(2^g u-1)/3$ and $L_g=3\cdot2^{-g}$.
We use this inverse both on the real line and on the
ternary field. The last gap rule in
[[theory/models_computation/tao_power_rate/L13833_rates_of_ternary_residuals/_proof|L13833 (6)]]
is
$$
       M_{n+1}(z)=\sup_{g:z\in D_g}
                     (2^{-g}+L_g M_n(I_g z)).                 \tag{3}
$$
The same holds for $M$ by taking suprema.
Use the independent gap law $Q$ with
$$
 Q(g)=L_g^2/3=3\cdot4^{-g},\qquad Q(w)=3^{-n}L_w^2 .
$$
Under this law the mean gap is $4/3$ and the mean
log slope is $\mu>0$.

## An upper bound by stopping real inversions

For $s>45$ the function $G(s)=(s+3)^{-2}$ satisfies
$$
 s^2\sum_{g\ge1}G(I_g s)/3
 \le 1-\frac{48}{7s}+\frac{192}{5s^2}
 \le 1-\frac6s\le s^2G(s).                                    \tag{4}
$$
For the first inequality use
$(1+x)^{-2}\le1-2x+3x^2$ at $x=8\cdot2^{-g}/s$
and sum the geometric series with weights $Q(g)$.

Start at $Y>B\ge45$. Invert from the last gap inwards
and stop at the first real state $u\le B$. It satisfies
$B/2\le u\le B$. Summing over all words $w$ stopped
this way gives
$$
             \sum_w3^{-|w|}G(u)\le G(Y).                      \tag{5}
$$
Iterate (4) through a finite depth, drop surviving
terms and take the limit. Every word with offset
above $Y$ inverts $Y$ to a negative value and passes
this stop. A stopped suffix of length $n$ confines
its admitted terminal to one class modulo $3^n$.
Taking $B=45$ in (5) gives
$$
                        m\{M>Y\}\ll Y^{-2}.                   \tag{6}
$$

## A lower bound by stopping forward slopes

For $Y>1$ sample forward gaps under $Q$ and take
the first length $n$ with $L_w\ge4Y$. This occurs
almost surely by positive log drift. At the stop
$$
             4Y\le L_w<6Y,\qquad L_w V_w>Y,                  \tag{7}
$$
since each slope is at most $3/2$ and $V_w\ge1/3$.
In particular at any fixed length the duration $H$
of a stopped word is unique.

For one absolute $A$ retain the stopped words with
$$
    h_d\le 3d/2+A,\qquad V_{w_{>d}}\le A2^{d/16}
                    \quad(0\le d<n),                         \tag{8}
$$
where $w_{>d}$ drops the first $d$ gaps. They carry
at least half the probability for sufficiently large
$A$, uniformly in $Y$. Indeed the first bound holds
simultaneously for all $d$ with probability tending
to one by the strong law. For the second, extend
the sum defining each suffix $V$ to the infinite
forward path. Its square root has uniformly bounded
expectation by subadditivity and a geometric sum of
ratio
$$
        \mathbb E_Q(2^g/3)^{1/2}
             =\sqrt3/(2^{3/2}-1)<1.
$$
Sum the resulting bounds $O(A^{-1/2}2^{-d/32})$.
Both tests were made on the infinite path, avoiding
conditioning on the stop.

Let $Z$ count retained words admitted at the sampled
terminal. From $m(D_w)=2Q(w)/(3L_w^2)$ it follows
that $\int Z\,dm\asymp Y^{-2}$. We show
$\int Z^2\,dm\ll\int Z\,dm$.

Fix a retained word $w'$ of length $l$ and duration
$H'$. For any retained $w$ of length $l+d$, $d\ge0$,
whose set meets $D_{w'}$, the suffix $s=w_{>d}$
must satisfy
$$
             P_s\equiv 2^{H-h_d-H'} P_{w'}\pmod {3^l}.
$$
This follows by reducing the two affine offsets
modulo $3^l$. There are $O_A(2^{3d/2})$ possible
prefixes by (8), since a composition of a positive
integer $h$ has at most $2^{h-1}$ choices. Include
the empty prefix at $d=0$. Each prefix fixes the
right side as $H$ is fixed by length. Since
$0\le P_s/3^l\le A2^{d/16}$, there are
$O_A(2^{d/16})$ choices of $P_s$. The numerator
recovers the positions of the odd steps successively
by binary valuation. Each term has an odd coefficient
and the exponents strictly increase. The fixed suffix
duration then gives the last gap.

Each intersection costs at most $3^{-l-d}$, and
$2^{3/2+1/16}<3$. Summing over $d$ costs $O(3^{-l})$
for the fixed shorter word. Sum over shorter words
and allow both orders. This proves the second moment
bound. Cauchy–Schwarz and (7) give
$$
               m\{M>Y\}\ge m\{Z>0\}\gg Y^{-2}.                \tag{9}
$$

## Integrable excess of squares

Use $J_{w,n}$ for $J_w$ with $M_n$ in place of $M$.
At fixed word length $j\ge1$ put
$$
 B_{j,n}=\sup_{|w|=j}J_{w,n},\qquad
 D_{j,n}=\sum_{|w|=j}J_{w,n}^2-B_{j,n}^2.
$$
The sum has integral $U_n$, by change of variables
and $\sum_{|w|=j}Q(w)=1$. Each $M_n$ is bounded
since each new gap has slope at most $3/2$ and
additive term at most $1/2$. By (3),
$$
  0\le M_{n+j}-B_{j,n}\le b_j,\qquad
  b_j=(3/2)^j-1 .
$$
Use monotonicity in depth and the first moment of
[[theory/models_computation/tao_power_rate/L13832_odd_threshold_crossings/_index|L13832]]
to obtain
$$
 0\le\int D_{j,n}\,dm
 \le\int (M_{n+j}^2-B_{j,n}^2)\,dm\le 2b_j\int M\,dm.
$$
The excess increases when any summand increases.
Indeed it is the integral over $u>0$ of the number
of squares above $u$ less one, truncated below at
zero. Monotone convergence gives (2).

For $j=1$ put $B=\sup_g J_g$ and let $D$ be the
excess in (2). Dominated convergence on the squared
difference and monotone convergence on the excess
give
$$
 U_{n+1}-U_n=\int(M_{n+1}^2-B_{1,n}^2-D_{1,n})\,dm
     \longrightarrow \lambda=\int(M^2-B^2-D)\,dm.             \tag{10}
$$
Here $M^2-B^2$ is taken as a pointwise difference
where $M$ is finite. There is no subtraction of two
infinite integrals.

## The signed renewal equation

Let $W=\ln L_g$ with probabilities $Q(g)$ and write
$$
 \begin{split}
 \psi(t)&=e^{2t}m\{M>e^t\},\\
 r(t)&=e^{2t}\left(m\{M>e^t\}
                   -\sum_g m\{J_g>e^t\}\right).
 \end{split}
$$
The branch measures give
$\psi(t)=\mathbb E\psi(t-W)+r(t)$.
Split $r$ at the tail of $B$. The positive difference
between the tails of $M$ and $B$, with the weight
$e^{2t}$, integrates to $\int(M^2-B^2)\,dm/2$.
The excess of the sum over the tail of $B$ with
the same weight integrates to $\int D\,dm/2$.
These follow by integrating nonnegative differences
at each terminal, then using Tonelli. Consequently
$r\in L^1(\mathbb R)$ and $\int r=\lambda/2$.

We give the renewal argument of
[[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_proof|L13779 (9)]]
for this error. Convolve both sides with a continuous
nonnegative kernel of integral one supported on
$[-\epsilon,\epsilon]$. Write $\Psi,r_0$ for the
smoothed functions. By (6), $\psi$ is bounded,
and $\psi(t)\le e^{2t}$. Thus $\Psi$ is bounded,
uniformly continuous and integrable on left half lines.
Also $r_0(t)\to0$ as $t\to+\infty$.

Along a subsequence of any $t_i\to+\infty$ the
translates $\Psi(t_i+\cdot)$ converge locally
uniformly to a bounded continuous function $f$.
Bounded convergence gives $f(s)=\mathbb E f(s-W)$.
Iteration shows that $f$ has period $\ln2$.
Indeed the sum of $n$ steps is $n\ln3-H\ln2$, and
the total gap $H$ has masses
$\binom{h-1}{n-1}3^n4^{-h}$ at $h\ge n$.
Their consecutive ratios $h/(4(h-n+1))$ give
unimodality, with a maximum $O(n^{-1/2})$ by
Stirling's formula at $h=4n/3+O(1)$. The distance
in total variation to the unit translate therefore
tends to zero. The equation for $f$ now gives the
period $\ln3$ as well. The ratio of the periods is
irrational, so $f$ is constant.

Integrating the smoothed equation gives
$$
        \int_{-\infty}^{t_i}r_0(s)\,ds
               =\mathbb E\int_{t_i-W}^{t_i}\Psi(s)\,ds
               \longrightarrow \mu f(0).
$$
The integral on the right is oriented. Boundedness
and $\mathbb E|W|<\infty$ justify the exchange and
limit. The left side tends to $\lambda/2$.
Every subsequential limit therefore has value
$C=\lambda/(2\mu)$. Monotonicity of the tail yields
$$
 e^{-4\epsilon}\Psi(t+\epsilon)
       \le\psi(t)\le e^{4\epsilon}\Psi(t-\epsilon).
$$
First send $t$ to infinity and then $\epsilon$ to
zero. This proves (1), including strict positivity
by (9).
