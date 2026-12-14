---
name: theory/models_computation/tao_power_rate/L13867_dyadic_jumps_of_the_offset_density/_proof
desc: |
  Iterate the binary density equation to the exact
  dyadic denominator. Only arguments equal to zero
  contribute. The parity word at a negative rational
  then determines the positive integer from which
  to read the last returns.
tags: []
sources: []
created: 2026-12-14T12:48:44Z
updated: 2026-12-14T12:48:44Z
---

# theory/models_computation/tao_power_rate/L13867_dyadic_jumps_of_the_offset_density/_proof

[[theory/models_computation/tao_power_rate/L13867_dyadic_jumps_of_the_offset_density/_index|..]]

***

Use the notation of the statement. By
[[theory/models_computation/tao_power_rate/L13786_real_offset_density/_proof|L13786, §§4–5]],
$0<f(v)\ll(1+v)^{-2}$ on $v>0$, and pointwise
$$
 f=Lf,\qquad LB(v)=\tfrac13\sum_{a\ge1} B((2^a v-1)/3)
$$
with zero extension to the nonpositive line.

## 1. The contribution from zero

At every nonzero rational with odd denominator,
$f$ is continuous. Indeed start with a continuous
probability density of bounded variation supported
on $[1,2]$. Its iterates under $L$ have finite
upper support bounds, so each sum defining the
next iterate is locally finite at every positive
point. At a positive rational $v$ of odd denominator
each argument $(2^a v-1)/3$ is again of odd
denominator and cannot be zero. Continuity there
follows by induction and uniform convergence to $f$
from L13786. Negative arguments give zero locally.

Subtract the series for $f(2v)$ from that for $f(v)$.
This gives the binary equation
$$
             f(v)=f(2v)+\tfrac13 f((2v-1)/3).                \tag{6}
$$
Thus $f(v)=f(2v)$ for $0<v\le1/2$. The bounds on
$f$ give $0<C<\infty$, and for $0<r\le1/2$,
$$
                 \int_r^{2r} f(t)\frac{dt}{t}=C\ln 2.
$$
Indeed double the interval until its left endpoint
lies in $(1/4,1/2]$, preserving the integral at
each step. Double the part below $1/2$ once more
to complete $[1/2,1]$. Hence for each $a>0$ the
average of $f(at)-f(0)$ on $[\epsilon,2\epsilon]$
with respect to $dt/(t\ln 2)$ equals $C$ as soon
as $a\epsilon\le1/2$. This gives $J_x(z)$ at
integral $z$, including $J_x(-x)=1$ and $J_x(0)=0$.

## 2. From the binary equation to the digits

For concatenation in forward order we have
$$
       P(uv)=3^{k(v)}P(u)+2^{|u|}P(v).                       \tag{7}
$$
Iterate (6) for $d$ steps. Taking the last bit of
the forward word first gives
$$
 f(v)=\sum_{|w|=d}3^{-k(w)}
              f\left(\frac{2^d v-P(w)}{3^{k(w)}}\right).
$$
Indeed the two choices in (6) invert the affine
steps $y\mapsto(3^e y+e)/2$ for $e=0,1$, whose
forward composition is $(3^{k(w)}y+P(w))/2^d$.

At $v=x+A/2^d$ each argument has odd denominator.
For a nonzero argument continuity makes its
contribution to the jump zero. At a zero argument
the displacement is $2^d t/3^{k(w)}$, giving the
normalized contribution $3^{-k(w)}$ by Section 1.
This proves (2). At every fixed $z$ the quadratic
bound dominates $f(x+z+t)$ by $O_z(x^{-2})$ for
$x\in\mathcal O$ and $0\le t\le1$. Hence one may
sum both the averages and their limits over $x$,
proving (1).

Fix $d$ and $k$. The residue $P(w)\bmod 2^d$
determines $w$. If $k=0$ all bits are zero.
Otherwise the parity of $P(w)$ gives the first
bit $e$. Subtract $e3^{k-1}$, halve, and repeat
with count $k-e$ and one fewer bit, by (7).
In (2) this residue is $A\bmod 2^d$ and then $x$
is determined as well. Since $A$ is odd, the first
bit is one. Only counts $1,\ldots,d$ contribute,
each at most once even after summing over $x$.
There is no carry between ternary digits.

## 3. A word with an odd endpoint

Suppose $y$ has odd denominator and
$$
              3^{k(w)}y+P(w)=2^d m,\qquad
                     |w|=d,\quad m\in\mathcal O.              \tag{8}
$$
Then $w$ is the true parity word from $y$.
For $d\ge1$, reduction modulo two forces the
first bit to be the parity of $y$. If $w=ev$,
(7) makes the left side
$3^{k(v)}(3^e y+e)+2P(v)$. Divide by two to get
(8) for $Ty$ and $v$ with one fewer step.
Induction proves the assertion and $T^d y=m$.

If $w$ starts with one, each one and the zeros
following it up to the next one or the end
constitute one complete odd return. For the last
block this uses the oddness of $m$. No state can
be zero since $T0=0$. Conversely any sequence of
complete odd returns ending at $m$ gives (8)
by the forward composition.

Apply this to (3) with $y=-N/3^\ell$ and $m=x$.
The word starts with one, so it ends at the exact
completion of return $\ell$. This proves uniqueness
of the word, duration and endpoint. Conversely a
present label gives (3) by (8). The denominator
after $i\le\ell$ completed returns divides
$3^{\ell-i}$. Indeed for a current state $a/3^j$
with $j\ge1$ and $a$ odd, the next return, if
defined, takes the odd part of $a+3^{j-1}$ over
$3^{j-1}$. This works also when $3\mid a$.
For all sufficiently large $\ell$ the initial
state lies in $(-1/3,0)$, so its first return is
positive. All subsequent returns stay positive,
and the endpoint at count $\ell$ is an integer.
Thus all such labels are present.

## 4. Removing and appending the ordinary returns

Take a word in (2) at $x=m$ and $A=3^qN$.
With $k=k(w)$ it satisfies (8) from
$$
                         y=-N3^{q-k}.
$$
If $k\le q$ this is a negative integer. The
shortcut preserves negative integers, contrary to
$m>0$. Hence $k=q+\ell$ for some $\ell\ge1$.
The word starts with one and ends at an odd
state, so it consists of $q+\ell$ complete returns.

Cut it as $uv$ after $\ell$ returns. Starting at
$-N/3^\ell$, the state there is an odd integer by
the denominator calculation. It must be positive
since nonpositive integers stay nonpositive.
Call it $x$ and put $b=|u|$, $h=|v|$. Thus
$$
 S^qx=m,\quad G_q(x)=h,\quad P(v)=2^h m-3^q x .
$$
Substitute in $3^qP(u)+2^bP(v)=2^{b+h}m+3^qN$
to obtain (3). In particular the cut recovers
$x=x_\ell$, $b=b_\ell$ with $b+h=d$.

Conversely append the $q$ ordinary returns from
$x_\ell$ to the word in (3). With $h=G_q(x_\ell)$
and $m=S^q x_\ell$, equation (7) gives
$$
 \begin{aligned}
 P(uv)&=3^q(2^{b_\ell}x_\ell+N)
             +2^{b_\ell}(2^h m-3^q x_\ell)\\
      &=2^{b_\ell+h}m+3^qN .
 \end{aligned}
$$
The two operations are inverse, also for the
empty suffix when $q=0$. The weight $3^{-q-\ell}$
becomes $3^{-\ell}$ after multiplication by $3^q$.
This gives the first sum in (4). For fixed $x$
the possible prefixes have length $d-G_q(x)>0$.
Their weights sum to the corresponding $J_x$ by
(2), giving the second sum.

## 5. Comparing the sums

Each label contributes at just one duration and
one endpoint for each $q$. Summing (4) gives (5)
by nonnegativity. The label $\ell=1$ is absent
since $T(-N/3)=(1-N)/2$ is a nonpositive integer.
Thus $V(N)\le\sum_{\ell\ge2}3^{-\ell}=1/6$.
Section 3 gives positivity and shows that all
$\ell\ge2$ occur when $N=1$, attaining this bound.
Since $S1=1$, the indicators $[S^q x_\ell=1]$
increase to the indicator of ever reaching one,
including at time zero. Monotone convergence
proves the formula for $W(N)$.

Finally, for any $x\in\mathcal O$ take $b\ge1$
with $(3/2)^b>x+1$. Then $N=3^b-2^b(x+1)$ is
positive and odd. The word of $b$ ones has
$P=3^b-2^b=2^b x+N$, as required in (3).
Its digit at position $q+b$ follows from (4).
If $x$ misses one, this single label gives
$V(N)-W(N)\ge3^{-b}$. If every odd start reaches
one, every label contributes to $W(N)$. Every
positive even start reaches its odd part by
halving, which proves the equivalence.
