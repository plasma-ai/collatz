---
name: theory/models_computation/tao_power_rate/L15081_one_missing_parity_and_two_limits/_proof
desc: |
  Pair two inverse prefixes at shift minus one eighth.
  Prepending zero controls the remaining overlap.
  Four trits bound the overlap at shift one quarter.
tags: []
sources: []
created: 2026-12-25T02:26:41Z
updated: 2026-12-25T02:26:41Z
---

# theory/models_computation/tao_power_rate/L15081_one_missing_parity_and_two_limits/_proof

***

For [[theory/models_computation/tao_power_rate/L15081_one_missing_parity_and_two_limits/_index|L15081]]
## Overlap

With L15080's $g_v$ put $t=2^v\in[1,2)$, $w(t)=1/t-1/2$ and
$$
 I_t(u)=\int\min\{g_v(z),g_v(z+u)\}\,d\lambda(z),\qquad
 D(u)=\int_1^2 w(t)I_t(u)\,dt.
$$
Each overlap is even in $u$. The rows with two sites
have relative length $2/t-1$. Formula (1) of L15080
therefore gives $1-R_{1,1}(u)=D(u)/(\gamma\ln2)$.

For $1\le t<4/3$ the inverse prefixes $010,001$ both
survive through time three, and subsequent tests are
identical. Their offsets are $1/4$ and $1/8$ with common
tail factor $3/8$. They match at shift $-1/8$ and each
has surviving mass at least $(1-3t/8)/8$ by the maximal
inequality for the fresh tail martingale in L15080.

Write $A=I_1(1/4)$ and $B=I_{4/3}(1/4)$. Below the cut
$4/3$ also prepend one zero to words surviving at $4/3$.
They already begin with $00$, since at the second bit
$01$ fails by equality. After prepending, the weight
and the offset halve. The resulting contribution from
$000$ is disjoint in word space from both matched
prefixes. At or above the cut and below 2 prepend zero
to every word surviving at 1. Thus by superadditivity
of the minimum
$$
 I_t(-1/8)\ge
 \begin{cases}
 (1-3t/8)/8+B/2 & t<4/3,\\
 A/2&4/3\le t<2.
 \end{cases}
$$
By nesting $I_t(1/4)$ is at most $A,B$ in those two
intervals respectively. Write $W_-=\ln(4/3)-1/6$ and
$W_+=\ln(3/2)-1/3$ for the integrals of $w$ there.
Since $W_+\ge W_-/2$ by midpoint and trapezoid bounds
on the logarithms, and $B\le A$, subtraction gives
$$
 D(-1/8)-D(1/4)
    \ge \tfrac18\ln(4/3)-7/256-\tfrac A2(\ln2-1/2).
$$

## Four trits

At threshold $v=0$ keep just the first twenty tests.
Start at $(a,y)=(1,0)$, and for the bit $e$ at each
position $j=1,\ldots,20$ keep $(3^ea,2y+ea)$ if
$3^ea<2^j$. Thus $a$ is three to the number of ones
and $2^{-j}y$ the partial offset. For each survivor with
$a\ge81$ increment $C_z$ at $z=2^{-20}y\bmod81$.
The tail cannot change these four trits.

Taking the minimum after grouping gives an upper bound.
Since $4^{-1}=61\bmod81$ only starting classes
$z\equiv1\bmod3$ can pair two units. Each unit class
occurs in exactly one pair, so exceptions with fewer
than four ones cost at most their total probability.
The loop gives
$$
 2^{20}A\le\sum_{z=1,4,\ldots,79}\min(C_z,C_{z+61})
           +\sum_{j=0}^3\binom{20}j=75733+1351 .
$$
Thus $A<37/500$. The bounds $\ln(4/3)>0.2876$ and
$\ln2<0.6932$ follow by expanding
$\ln((1+x)/(1-x))$ through degree five with a geometric
tail at $x=1/7,1/3$. The difference of the overlaps
therefore exceeds $\ln(4/3)/200=\gamma\ln2/100$.

Finally $v_3(4^{3^j}-1)=j+1$ by successive cubing.
So the powers $2^{r-1}$ visit each unit class at each
ternary depth infinitely often. Apply the continuity
and approximation of L15080 to obtain both limits.
