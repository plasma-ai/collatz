---
name: theory/models_computation/tao_power_rate/L14048_geometric_gaps_by_entropy/_proof
desc: |
  Bound entropy loss through all the trits needed to read
  the numerator. Average a product inequality over splits
  with shifted harmonic weights. The cost of each change
  is bounded by an integral independent of its location.
tags: []
sources: []
created: 2026-12-17T10:54:00Z
updated: 2026-12-17T10:54:00Z
---

# theory/models_computation/tao_power_rate/L14048_geometric_gaps_by_entropy/_proof

[[theory/models_computation/tao_power_rate/L14048_geometric_gaps_by_entropy/_index|..]]

***

Use the [[theory/models_computation/tao_power_rate/L14048_geometric_gaps_by_entropy/_index|notation of the statement]].
All entropies are in bits.

## 1. A trit

For every probability vector $p$ on three points,
$$
       d(Y(p))\le\theta-H(p)\le(2/\ln2)Y(p).                 \tag{4}
$$
Indeed $2Y(p)=3\sum_a p_a^2-1$, giving the upper bound
by $\ln x\le x-1$. To obtain the lower bound first
minimize $\theta-H(p)-4Y(p)/3$. Moving some mass to
a zero coordinate decreases this expression, so at a
minimum $\ln p_a-4p_a\ln2$ is constant over the three
coordinates. There are at most two distinct values.
Up to permutation write $p=(1+2v,1-v,1-v)/3$ with
$-1/2<v<1$. Now $Y(p)=v^2$ and the derivative of the
expression multiplied by $\ln2$ is
$$
       \frac23\left(\ln\frac{1+2v}{1-v}-4v\ln2\right).
$$
Its zeros are $0,1/4,1/2$. Its own derivative has at
most two zeros, so these three are simple. The sign
starts negative. Both minima have value zero.

For fixed $1/4<Y(p)<1$, a maximum of $H(p)$ has
positive coordinates. Indeed a vector with a zero has
two unequal positive entries. Give the zero mass
$\epsilon$ and adjust the others by $O(\epsilon)$ to
keep both the sum and sum of squares, gaining entropy.
At an interior maximum the three logarithms are affine
in their respective probabilities by Lagrange multipliers.
Again there are at most two distinct values, and now only
$v=\sqrt{Y(p)}$ is possible. The endpoint $Y(p)=1$ is
immediate. This proves (4).

The function $d$ is convex and increasing. Its derivative
for $y=v^2>1/4$ is
$$
              \frac1{3v}\log\frac{1+2v}{1-v}.
$$
It starts at $4/3$ and increases. Indeed the natural
logarithm in this quotient is convex for $v\ge1/2$
and its derivative times $v$ exceeds its value at $1/2$.

## 2. Information from a split

Write $I(m,j)$ for the mean of $Y$ for trit $j$ of $B_m$
conditional on $h_m$ and the preceding trits. Then
$$
       f_{j+1}\le f_j,\qquad
       f_{m+k}\le I(m,m+k) f_k \quad (k,m\ge1).               \tag{5}
$$
For the first assertion also reveal the first gap. The
remaining sum contributes a translated unit multiple
of a fresh copy of $B_j$ shifted one place. The lower
digits of that copy can be recovered, and at the current
place the trit undergoes a permutation. Forgetting
information can only decrease the mean of $Y$ by convexity.

For the second assertion write
$B_{m+k}=B_m+3^m2^{-h_m}B'_k$ with independent pieces.
Give the two totals and the lower trits in the two
pieces, through positions $m+k-1$ and $k-1$ respectively.
They determine the original data and the carry at
position $m+k$. The two next trits are conditionally
independent. Addition multiplies Fourier coefficients,
and a unit multiplier leaves their squared moduli
unchanged on three points. Average and forget the
additional information to get (5).

The gaps have entropy $g$ each. Set $J=\lfloor(1+C)m\rfloor$.
Then
$$
         H(B_m\bmod3^J\mid h_m)\ge mg-o(m).                  \tag{6}
$$
To see this, $N_m=2^{h_m}B_m$ is an odd positive integer.
The pair $(N_m,h_m)$ determines the gaps. For $m>1$
one has $N_m-3^{m-1}=2^{a_m}N_{m-1}$, so recover
the final gap by taking the binary valuation, then
iterate and use the total. The total costs $O(\log m)$
bits by comparison with a geometric variable of the same
mean. In the real numbers $B_m$ converges almost surely
since $h_i/i\to s>\theta$. Therefore
$\Pr(\log N_m>(s+\epsilon)m)=o(1)$ for fixed $\epsilon>0$.
On the complementary event the given residue and total
leave at most $2^{\epsilon m+O(1)}$ possible numerators.
On the exceptional event the conditional entropy costs
at most $h_m$ bits given the total, by unary coding.
Its contribution is $o(m)$ by the bounded second moment
of $h_m/m$. The event costs at most one bit. Letting
$\epsilon$ decrease to zero gives (6).

Use the chain rule, drop the nonnegative costs through
trit $m$, and apply (4), Jensen and (5). When $f_N>0$
and $J\le N$ this gives
$$
 \frac1m\sum_{k=1}^{\lfloor Cm\rfloor}
         d(f_{m+k}/f_k)\le s-g+o(1).                          \tag{7}
$$

## 3. A sum with harmonic weights

Assume (1) and $f_N>0$. For $0<u\le C$ set
$$
 \ell=\ln((1+u)/u),\quad t=e^{-r\ell},\quad
 w=t d'(t),\quad
 D=\int_0^C d(t)\,du,\qquad A=\int_0^C w\ell\,du .
$$
Both $d(t)$ and $w\ell$ are bounded and $A>0$. By
convexity the tangent inequality is
$$
          d(e^{-x})\ge d(t)+rw\ell-wx\qquad(x\ge0).          \tag{8}
$$
Put $b=1+C$ and $F_i=-\ln f_i$ for $i\le N$.
For each $L\le m\le\lfloor N/b\rfloor$ integrate (8)
on the cells $k=\lceil um\rceil$ with
$L\le k\le\lfloor Cm\rfloor$, using $x=F_{m+k}-F_k$.
By (7) the left integral is at most $s-g+o(1)$.
The positive terms on the right integrate to at least
$D+rA-O(L/m)$ since the omitted length is at most $L/m$.

Sum with weights $1/(m+b)$. At a fixed $u$ the change
$F_{i+1}-F_i$ can occur only when
$$
        a=i/(1+u)<m\le i/u=h,\qquad L\le i<N.
$$
The weight on this range is at most
$$
      \ln\frac{h+b}{a-1+b}\le \ln(h/a)=\ell .
$$
The first inequality follows by integration from one
below each integer and the second uses $b\ge1+u$.
Hence the subtracted terms cost at most $A(F_N-F_L)$
in the whole sum. The omitted lengths cost $O(1)$.
Since $D>s-g$, take the error in (7) smaller than this
margin for all sufficiently large $m$. The other $m$
cost a bounded amount independent of $L,N$. It follows
that
$$
          A(F_N-F_L)\ge rA\ln(N/L)-O_{s,r}(1),
$$
using $\sum_{m=L}^{\lfloor N/b\rfloor}(m+b)^{-1}
=\ln(N/L)+O_s(1)$ even for an empty range. This gives
(2). When $f_N=0$ the conclusion holds directly.

## 4. Equivalence

If $r>1$ then $\sum_j f_j<\infty$. The first $j$ trits
of $B_\infty$ agree with those of $B_j$. Forgetting
$h_j$ decreases the expected squared Fourier modulus.
By (4) the entropy loss through any depth relative to
Haar measure on $\mathbb Z_3$ is therefore at most
$(2/\ln 2)\sum_j f_j$. The densities on cylinders form
a nonnegative martingale with bounded integrals of
$p\ln p$. They are uniformly integrable, giving a Haar
density of finite relative entropy by convergence and
Fatou's lemma. Restricting Haar to units and normalizing
preserves finiteness since the law is supported there.

Its positivity set $E$ satisfies, up to null sets,
$$
             E=\bigcup_{k\ge1}2^{-k}(1+3E).
$$
Indeed each first gap has positive probability and the
affine maps take Haar measure to normalized Haar measure
on their respective images of the full ring. Thus
$E/2\subset E$ and equality holds modulo null sets by
measure preservation. Two generates the units at every
depth since $v_3(4^{3^i}-1)=i+1$ by successive cubing.
So $E$ has the same relative measure in every unit
cylinder at each depth. Martingale convergence gives
full measure among the units.

## 5. An explicit interval

It suffices by continuity to check (1) at $r=1$.
Bound $d(y)$ below by $ay+b$ with $y=u/(1+u)$.
Through $s=4$ take $(a,b)=(4/3,0)$ throughout.
From $4$ to $19/4$ take this line up to $u=1/2$,
then the following lines in order, changing at
$u=1$ and $u=3/2$. Here $C>3/2$ for $s\ge4$.
$$
\begin{array}{c|rr}
 v & 10^5 a & 10^5 b\\ \hline
 13/20 &139292&-2066\\
 3/4   &147641&-6221\\
 4/5   &154184&-10167
\end{array}
$$
Both coefficients are rounded down from the tangent
at $y=v^2$. Indeed the slope is the derivative in
Section 1 and the intercept is
$\tfrac13\log((1+2v)(1-v)^2)+\tfrac v3\log((1+2v)/(1-v))$.

For each of the two ranges the resulting lower bound
minus $s-g$ is concave. Its second derivative is
$a/s^2-1/((\ln2)s(s-1))<0$ with the last slope used
in that range. The primitive on each piece is
$(a+b)u-a\ln(1+u)$. At the two pairs of endpoints
$20/11,4$ and $4,19/4$ the respective differences
exceed
$$
             0.000020,\qquad 0.04242,\qquad
             0.05381,\qquad 0.00204 .
$$
For explicit rational bounds in both calculations,
write each log argument as $2^h x$, $1\le x\le2$,
and use $h\ln2+\ln x$. For $z=(x-1)/(x+1)$ use
$$
     0\le\ln x-2\sum_{j=0}^9\frac{z^{2j+1}}{2j+1}
            \le \frac{2z^{21}}{21(1-z^2)}< 2\cdot10^{-11}.
$$
Use this also for $\ln2$, with $\ln(1+C)=\ln s-\ln\theta$
and $1.5849625007<\theta<1.5849625008$.
This proves (3).
