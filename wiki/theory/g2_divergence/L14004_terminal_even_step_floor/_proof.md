---
name: theory/g2_divergence/L14004_terminal_even_step_floor/_proof
desc: |
  A quadratic polynomial gives rational agreement at many
  scales. Two orders of approximation then count even
  steps in disjoint earlier intervals.
tags: []
sources: []
created: 2026-12-16T15:05:13Z
updated: 2026-12-16T15:05:13Z
---

# theory/g2_divergence/L14004_terminal_even_step_floor/_proof

[[theory/g2_divergence/L14004_terminal_even_step_floor/_index|..]]

***

Use $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers. Write $s_i$
for the odd departures before time $i$ starting from $v$.
All unmarked logs are binary. Congruences between rationals with
odd denominator are in $\mathbb Z_{(2)}$. Put $q=2/3$ and
$\alpha=\log 3$. The bounds $1.584<\alpha<1.586$ follow by
comparing $3^{500}$ with $2^{792}$ and $2^{793}$.

Suppose $a\ge2^{10000}$, $L$ is an odd integer and
$$
                |3^{s_a} L-2^aT^a v|\le2^a.                        \tag{1}
$$
Put $A=\log a$, $E=\lceil A^2/100000\rceil$,
$B=\lceil a^{0.39}\rceil$ and $e=a-s_a$. We may assume
$e\le a^{1/4}$, since otherwise $e\ge E$ already.
We prove that at least $E$ maximal runs of even departures
meet $[B,a)$. Suppose fewer do.

The proof uses two sets of intervals on the same path. The
constraint at the end gives a real approximation on one late
interval. At each of many scales, a quadratic polynomial converts
this to agreement with a small rational at two. Each scale then
requires many even runs in its own earlier interval.

## 1. A short list of runs gives many scales

Write $R_i=3^{s_i}L-2^i(T^iv+1)$. Odd departures triple $R_i$.
Even departures subtract $2^i$. For $i\ge1$ the residual is odd.
For $i\le k\le a$ the recurrence gives
$$
 \frac{R_i}{3^{s_i}}=\frac{R_k}{3^{s_k}}+
       \sum_{\substack{i\le u<k\\ T^u v\ {\rm even}}}2^u3^{-s_u}.     \tag{5}
$$
With $k=a$ the terminal term costs at most $2^{s_i+e+1}$
after multiplying by $3^{s_i}$, by (1). Each summand then
costs at most $2^{s_i+u-s_u}$. The exponents $u-s_u$ at the
even dates are distinct below $e$. Thus $|R_i|\le3\cdot2^{s_i+e}$.

Take $N=2^n$ with $n=\lfloor A\rfloor-8j\ge A/2$, $j\ge0$ integral.
The intervals $[i,N)$, $i=\lfloor N/200\rfloor$, lie in $[B,a)$.
The gap from $N/256$ to $i$ exceeds $N/1000>e$, so a run meets
at most one interval. There are at least $A/17$ intervals.
Fix one meeting at most $17A/100000\le0.00034 n$ runs.
Clip these runs to $[i,N)$ and write them as $[u,u+g_u)$.

Place the integers $z$ from zero to $\lfloor N^{0.19}\rfloor$ in boxes
according to the fractions $\{zu/N\}$ at these starts $u$, using
$2^{34}$ bins per coordinate. One box contains at least $2^{0.178n}$
integers. Record its diameter $m$, then keep the more populated half
of its range and repeat while the diameter is at least 1000.
Each retained set has at least half the cardinality, and each new
diameter is at most half the old one. The final set has at most 1000
integers. There are at least $0.17n$ recorded diameters. Take every
sixth, starting with the first. We have at least $0.028n$ choices of
$m$, falling by factors of at least 64.

For each of these differences set $d=\lfloor N/m\rfloor$.
In particular $d\ge N^{0.81}/2$ and $i>d$. There are integers
$0\le l_u\le m$ such that
$$
       u=d l_u+r_u,\quad |r_u|\le (d+1)2^{-34}+m\le2^{-33}d.
$$
Indeed $mu/N$ is within $2^{-34}$ of $l_u$ by subtraction.
Since $u\ge i$, every $l_u$ is positive. The successive $d$ increase by factors of at
least 64.

## 2. Quadratic interpolation at the real place

Fix such a scale. Put $R=\max |r_u|$ (zero for an empty list),
$x=q^d$, $Y=6^R R_i/3^{s_i}$ and
$$
       S(X)=\sum_u 6^R(2^{g_u}-1)3^{u-s_u} q^{r_u} X^{l_u}.
$$
The odd count stays fixed within a run, giving the geometric
factor $2^{g_u}-1$ in (5). Thus
$$
          Y-S(x)=6^R R_N/3^{s_N}.
$$
We have $S(0)=0$. Since $6^R q^{r_u}=2^{R+r_u}3^{R-r_u}$ and
$u-s_u+g_u\le e$, the coefficients are nonnegative integers
of size at most $2^\beta$, where
$\beta=4R+2e+\log(e+1)\le10^{-9}d$.
Here $n\ge5000$, $m\le 2^{0.19n}$ and $d\ge 2^{0.81n-1}$.
In particular $d\ge2^{0.405A-1}$, so $e/d\le2^{1-0.155A}$.

It follows that $|Y-S(x)|\le 2^{10^{-8}d}x^m$ since
$6^R |R_N|3^{-s_N}\le 6^R 3^{e+1}q^N$ and $N\ge md$.
Also $|Y|,|S(x)|<1$ by the bound on $R_i$ and $i\ge4d$.

There is a nonzero polynomial
$P(X,Z)=P_0(X)+P_1(X)Z+P_2(X)Z^2$ with integral coefficients,
$X$ degree at most $D=\lfloor0.35m\rfloor$, coefficient sizes at
most $2^H$, $H=\lfloor10^{-7}d\rfloor$, and
$$
                     P(X,S(X))\equiv0\bmod X^m .
$$
In fact choose the $3(D+1)$ coefficients from $0$ through $2^H$.
Each of the first $m$ coefficients after substitution has at most
$1+3(D+1)(m+1)^2 2^{H+2\beta}$ values since $S$ is nonnegative.
Its log is at most $H+3\cdot10^{-9}d$. The log of the input count
exceeds $1.05m H$. Subtract two inputs with equal initial coefficients.

The sum of the absolute coefficients after substitution is bounded
by $3(D+1)(m+1)^2 2^{H+2\beta}$. Factoring out $x^m$ at the real
place and adding the substitution error, at most
$3(D+1)2^H|Y-S(x)|$, gives
$$
                     |P(x,Y)|\le2^{10^{-6}d}x^m .
$$
Its denominator divides $3^{dD+2s_i}$. Since
$dD+2s_i\le0.35md+N/100\le0.361md$ and
$0.361\alpha<\alpha-1-0.01$, we have $P(x,Y)=0$ exactly.
A linear interpolant of degree about $m/2$ would miss this inequality.

## 3. Read the same equality at two

Divide all $P_k$ by the largest common power $X^b$ and retain the
notation. The equality at $(x,Y)$ persists. Since $b\le D<m$, the
formal order remains positive and $P_0(0)=0$. At least one of
$P_1(0),P_2(0)$ is nonzero. Since $\nu_2(x)=d$ and $\nu_2(Y)=R$,
$$
                  P_1(0)+P_2(0)Y\equiv0\bmod 2^{d-R}.
$$
A single nonzero term has valuation at most $H+R<d-R$.
Thus both constants are nonzero. By definition
$Y\equiv6^RL\bmod 2^{i+R}$. Thus the rational
$$
                 U=-P_1(0)/(6^R P_2(0))\equiv L\bmod 2^{\lfloor0.99d\rfloor}
$$
has odd reduced denominator $V>0$ and nonzero numerator. Indeed
division loses at most $H+R$ further bits. Both $V$ and $|VU|$ are
at most $2^{10^{-6}d}$.

## 4. An earlier window costs at least a logarithm

Take $j=\lfloor d/32\rfloor$, $h=\lfloor d/3\rfloor$ and put
$$
          W=(3^{s_j}U-R_j)/2^j .
$$
Since $W-(T^jv+1)=3^{s_j}(U-L)/2^j$ and
$\lfloor0.99d\rfloor-j\ge h$, the product $VW$ is integral
and $W\equiv T^jv+1\bmod 2^h$. Even if $U<0$,
the bound on $R_j$ and $s_j\ge j-e$ give
$$
              2^{0.016d}\le |W|\le2^{0.019d}.
$$
Indeed the main term has log between
$(\alpha-1)j-\alpha e-10^{-6}d$ and $(\alpha-1)j+10^{-6}d$,
while $|2^{-j}R_j|\le3\cdot2^e$.

Suppose at most $(\log h)/100$ even runs meet $[j,j+h)$.
Clip them to this interval. Write $u$ for a start relative to $j$,
$g_u$ for the clipped length and $b_u$ for the number of even
departures in $[j,j+u)$. We use the grid of
[[theory/g2_divergence/L13534_squared_log_even_step_floor/_proof|L13534 section 3]]
on these starts. For $k$ starts place the multiples from 0 through
$2^{20k}$ of the vector $(100u/h)_u$ modulo one into boxes of
side $2^{-20}$. Multiply the positive difference of two indices
in the same box by 100 to obtain $m'$. With $d'=\lfloor h/m'\rfloor$,
$$
 100\le m'\le100h^{1/5},\qquad d'\ge h^{4/5}/200,\qquad
 u=d'l'_u+r'_u,\qquad 0\le l'_u\le m'.
$$
As before, $R'=\max |r'_u|\le(d'+1)2^{-20}+m'\le2d'/2^{20}$.
Use $R'=0$ for no runs. Define
$$
 \begin{aligned}
   S'(X)&=\sum_u 6^{R'}(2^{g_u}-1)3^{b_u}q^{r'_u}X^{l'_u},\\
   x'&=q^{d'},\qquad Z=V6^{R'} W.
 \end{aligned}
$$
Again $S'$ has integer coefficients, now bounded by $2^{\beta'}$
with $\beta'=\lceil4R'+2e+\log(e+1)\rceil$. In fact
$h\ge2^{0.405A-3}$, $e/d'\le2^{11-0.074A}$ and
$\beta'/d'\le8/2^{20}+2^{-40}$. Thus for
$K'=\lceil m'(\beta'+\log(2m'+2))+1\rceil$,
$$
       K'+\beta'+\log(4(m'+1))+2\le10^{-4}m'd'.
$$
Here $\log(4(m'+1))/d'\le 2^{-40}$ by the bounds on $m',d'$.

The shifted values $T^u v+1$ multiply by $3/2$ at an odd step and
are halved with $1/2$ added at an even step. Unfolding from $j$,
with $t'=s_{j+h}-s_j$, gives
$$
 T^jv+1+\sum_u(2^{g_u}-1)3^{b_u}q^u
                  = 2^h 3^{-t'}(T^{j+h}v+1).
$$
Consequently $Z+V S'(x')\in 2^{m'd'}\mathbb Z_{(2)}$.
Since $h-m'<m'd'\le h$, the size bounds for $W,V$ give
$$
 H'=\log|Z|/d'\le0.061m',\qquad \log V\le 4\cdot10^{-6}m'd',
 \qquad |Z+VS'(x')|\ge |Z|/2 .
$$
For the last bound use $|S'(x')|\le2^{\beta'+1}$ and
$|W|\ge2^{0.016d}$. This also gives the sign of $Z+VS'(x')$.

## 5. The two orders

These inequalities contradict the first alternative of
[[theory/g2_divergence/L13555_squared_log_floor_two_sided_walks_and_rationals/_index|L13555(a), the signed rational estimate]],
using $|Z|/V$, $s=V$, $\operatorname{sgn}(Z)S'$ and $\kappa=1$.
Here is the argument to display the cost of the denominator.

At $M=0.99m'$ and $m'$ take the two pairs $(P,A),(P',A')$
from L13534 Lemmas 2.2 and 2.3 with $S'$. Let $k\le M/2$ be the
least degree, $u$ the common power of $X$ removed from the first
pair and $D_0=k-u$. Each pair $(F,G)$ has integral coefficients
bounded by $2^{K'}$ with $F-S'G$ divisible by $X^M$. The second
has degree at most $M-k$, and the determinant is a nonzero
constant times $X^M$. Set $w=0.0002$, $p=1-1/\alpha$.
For either pair $(F,G)$ of degree at most $D_*$ a nonzero value
$(VF+ZG)(x')$ gives
$$
                     M\le\alpha D_*+H'+wm'.
$$
Indeed $VF+ZG=V(F-S'G)+(Z+VS')G$. Multiplying the value by
$3^{d'D_*}$ gives an integer divisible by $2^{d'M}$. Its absolute
value before multiplication is at most $2^{K'+2}|Z|$. For the
first pair, $(1-\alpha/2)M>0.2m'$ forces the value to vanish.
The second is nonzero by the determinant, so
$k\le p M+(H'+wm')/\alpha$.

Write $(P_0,A_0)$ for the reduced first pair. Coprimality gives
$A_0(x')\ne0$. Compare
$$
    (Z+VS'(x'))A_0(x')=V(S'A_0-P_0)(x').
$$
The left has absolute value at least $|Z|3^{-d'(k-u)}/2$.
The right is at most $V\,4(m'+1)2^{K'+\beta'} (x')^{M-u}$.
This gives $k\ge pM+(1-p)u+(H'-wm')/\alpha$.
Consequently $u\le2wm'$ and
$$
           pM+H'/\alpha-2wm'\le D_0\le pM+H'/\alpha+wm'.
$$
The determinant of the two reduced first pairs at the two orders
has degree less than $0.82m'$ and order at least $(0.99-2w)m'$.
It vanishes identically. The coprime pairs have the same degree,
contradicting $0.01p>3w$.

This proves that more than $(\log h)/100>0.008n$ even runs meet
each such interval. All these intervals lie in $[B,a)$ since
$d\ge 2^{0.405A-1}$ and $j+h<d$. The next interval starts at
least at $2d-1$, so the gaps exceed $e$. No run counts twice.
Thus more than $0.028n\cdot0.008n\ge0.000056(\log a)^2$ distinct
runs meet $[B,a)$, contrary to the assumption in section 1.
This proves the run bound and hence (1).

## 6. The crossing at offset zero

Write $b=3/2$ and $D=b^a/y$. Fix a positive integer $y$ and
nonnegative integer $a$ with $0<3^K-2^a y\le2^a/3$ for some
integer $K$. For each $v$ with $T^a v=y$ put $t=s_a$,
$e=a-t$. Since $3^t v\le2^a y<3^K$, we have $K>t$.
Thus $L=3^{K-t}$ is an odd integer satisfying the terminal
condition. Also $L\ge3^e/D$. We have $R_a<0$, so (5) at $i=0$
gives the integer deficit
$$
 1\le L-v=1+R_a/3^t+
         \sum_{u<a,\ T^u v\ {\rm even}}2^{u-s_u}q^{s_u}<2^e .
$$

At fixed $e$, the value of $L$ is common to all the starts.
If $L-v\le 2^r$ for a nonnegative integer $r$, the reciprocal
sum in this group is at most $2(1+r)2^r/L$.
Indeed for $L\ge2^{r+1}$ use $v\ge L/2$ and at most $2^r$
choices. Otherwise use the harmonic sum through $2^r$ and
$2^{r+1}/L>1$. In particular $r=e$ gives the bound
$2(1+e)D b^{-e}$ at every duration. This sums to $18D$.

Now suppose $a\ge2^{10000}$ and $e\le4A^2\le a^{1/4}$.
The run bound puts at least $E$ even departures at $u\ge B$.
Their terms in the deficit sum to at most
$2^e q^{B-e}<1$. The earlier terms and the initial one sum to
at most $2^{e-E}$. By integrality $L-v\le2^{e-E}$. Taking
$r=e-E$ and summing over these groups costs at most
$$
           2D\,3^{-E}\sum_{r\ge0}(1+r)b^{-r}=18D\,3^{-E}.
$$
For $e>4A^2$ use $r=e$ and sum from $m=\lceil4A^2\rceil$.
This costs at most $6(m+3)D b^{-m}\le D\,3^{-E}$.
Indeed $\log(6(m+3))\le m/4$, $\log b>1/2$ and
$E\log 3\le m/4$. Adding proves (3) including periodic targets.

For (4), each visitor $v$ at duration $a$ has parents $2v$
and, only for $v\equiv2\bmod3$, $(2v-1)/3$. Even in the
two-parent case the absolute change from $1/v$ to their
reciprocal sum is at most $3/(2v)$ since then $v\ge2$.
There is at most one $K$ at a given $a$. For $a<\ell/2$ sum
$18D$ geometrically for a bound $O(\sqrt{\log y}/y)$.
For the remaining durations, as $y$ tends to infinity we
have $a\ge2^{10000}$ and $E\ge10^{-5}(\log\ell-1)^2$.
Summing (3) geometrically in $b^a$ therefore costs at most
a constant times
$$
        \frac{\log y}{y}
            b^{c(\log\ell)^2}3^{-10^{-5}(\log\ell-1)^2}.
$$
The factor after $(\log y)/y$ is $O_{c,P}(\ell^{-P})$ for
every $P>0$ since $c<10^{-5}\log_b3$. This proves (4).
