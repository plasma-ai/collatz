---
name: theory/models_computation/relational_induction/L13818_sharp_descent_from_the_odd_count/_proof
desc: |
  A product on odd departures bounds the gain
  on a simple path. Removing a lap cannot lower the
  bound. A short list of possible endpoints gives
  the sharp ratio.
tags: []
sources: []
created: 2026-12-13T02:22:03Z
updated: 2026-12-13T02:22:03Z
---

# theory/models_computation/relational_induction/L13818_sharp_descent_from_the_odd_count/_proof

[[theory/models_computation/relational_induction/L13818_sharp_descent_from_the_odd_count/_index|..]]

***

We use the shortcut rule of the statement. Write $z_i=T^i x$,
$y=z_n$, $j=J_n(x)$ and $D=5n-8j$. Multiplying the ratios
of successive values to the fifth power gives
$$
             2^D(y/x)^5=\prod_{\substack{i<n\\z_i\ {\rm odd}}}
             F(z_i),\qquad F(v)=\frac{(3+1/v)^5}{256}.         \tag{3}
$$
The function $F$ decreases and $F(33)<1$. A multiple of
three among the odd departures can occur only at the start
for odd $x$. Indeed the odd branch gives a unit modulo three
and halving preserves units.

## Strict descent

Suppose $x>1$ is odd and $D\ge1$. First take $x\ge7$ and
a path with no departures from one or five. On distinct
sites the product in (3) is less than $11/6$, since
$$
 \prod_{v\in\{7,9,11,13,17,19,23,25,29,31\}} F(v)<11/6 .
$$
Here nine supplies an upper bound for the single possible
multiple of three. The finite product comparisons in this
proof follow by multiplying the integers $(3v+1)^5$ in the
numerators and $256v^5$ in the denominators.

The same bound holds with repetitions. On a simple lap
the product is an integral power of two by (3), and it is
less than two by the distinct-site bound. It is therefore
at most one. Removing such laps successively can only
increase the product. This proves $y<x$.

After a departure from one the endpoint is at most two.
After a departure from five it is at most eight. This
suffices for $x\ge9$. For the smaller starts use
$$
 \begin{aligned}
 7&\to11\to17\to26\to13\to20\to10\to5\to8\to4\to2\to1,\\
 3&\to5\to8\to4\to2\to1 .
 \end{aligned}
$$
Starting at seven, the eight after five has $D=0$.
Starting at five, the eight has $D=-3$. Starting at
three, the first three dates have $D=-3,-6,-1$.
This proves strict descent in all cases.

## The ratio

If no odd departure is below 15, the distinct-site bound
improves to
$$
            \prod_{v\in\{15,17,19,23,25,29,31\}} F(v)
                    <6/5<2(10/11)^5 .
$$
The same lap removal proves (1) in this case.

Otherwise use the two paths displayed above,
$9\to14\to7$ and $1\to2\to1$. Every possible endpoint
after the first odd departure below 15 lies in
$$
                 \{1,2,4,5,7,8,10,11,13,14,17,20,26\}.
$$
Under $y<x$ with $x$ odd, the only pairs $(x,y)$ in
this list with $y/x>10/11$ are
$(15,14),(21,20),(27,26)$. The first is impossible
since 14 occurs here only after nine, which would
have to be the start. The second is impossible since
$T(21)=32$ and all later sites are powers of two.

For the last pair, no departure from $1,3,5,13$ can
precede 26, and nine is excluded by the starting value.
Thus the distinct-site product is bounded by
$$
       \prod_{v\in\{7,11,15,17,19,23,25,29,31\}}F(v)
                     <8/5<2(26/27)^5 .
$$
Again use lap removal and (3) to get a contradiction.
The displayed path from seven contains both sharpness
examples, with three odd departures from 11 to 10
and five from seven to eight.

## Positive lifts

For any positive integers $x,n,k$ put $Y=x+2^n k$.
The first $n$ parities are the same at $x$ and $Y$,
since agreement modulo $2^r$ gives agreement modulo
$2^{r-1}$ after one step. At positions
$0\le i_1<\cdots<i_j<n$ the departures are odd. Iteration
gives
$$
 \frac{2^nT^nY}{3^jY}=1+\frac1Y\sum_{a=1}^j\frac{2^{i_a}}{3^a}.
$$
The added term is nonnegative and at most
$2^{-j}(1-(2/3)^j)$ by $i_a\le n-j+a-1$ and $Y>2^n$.
The desired inequality is that the natural logarithm of
the ratio be below $D\ln(3)/8$. It fails for $D\le0$.

For $D\ge1$ and $j\ge3$ the logarithm is at most
$1/8<\ln(3)/8$. For $j=2$ one has $D\ge4$ and
the logarithm is at most $1/4$. For $j=1$ one has
$D\ge2$ and the logarithm is at most $1/6$.
At $j=0$ it is zero. This proves (2).

Finally a visitor to one has $J_n(x)=n/2+O_x(1)$,
so all sufficiently large dates work. Conversely a
single successful date for each odd $x>1$ gives
convergence by (1) and strong induction, halving
even inputs.
