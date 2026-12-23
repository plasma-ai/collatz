---
name: theory/models_computation/tao_power_rate/L14496_word_numerator_multiplicities/_proof
desc: |
  Recover a block from its weight and the outside bits.
  When the end blocks overlap, combine a first moment at one
  end with a weighted cube root moment at the other.
tags: []
sources:
  - "J. C. Lagarias, The set of rational cycles for the 3x+1 problem, Acta Arith. 56 (1990), Section 4.1, especially (4.2a) and (4.2b)."
created: 2026-12-23T07:17:25Z
updated: 2026-12-23T07:17:25Z
---

# theory/models_computation/tao_power_rate/L14496_word_numerator_multiplicities/_proof

[[theory/models_computation/tao_power_rate/L14496_word_numerator_multiplicities/_index|..]]

Use the notation of the [claim](_index.md). All logarithms
are binary except $\ln$. Fix one residue modulo $M$.
For every real threshold $1\le T\le M$ write $L=\log_2 T$,
$x=L/n$. We will count the words in this residue by
$4n^4\,2^{nV}$ for each of the following choices of $V$.
$$
 \begin{array}{ll}
 V=\max(1-x,U_1(x),U_2(x),0) & \text{for all }x,\\
 V=1-x & \text{for }x\le e.
 \end{array} \tag{1}
$$
Taking $T=M$ in the first bound and $T=\min(M,2^{en})$
in the second gives the minimum in the claim.
There is no monotonicity assumption on $F$ in the modulus.

## 1. Reconstruction and two counting estimates

Write $|w|$ for length and $k(w)$ for weight, with
$N(\varnothing)=0$. Directly from the sum,
$$
 N(uv)=3^{k(v)}N(u)+2^{|u|}N(v).
$$
In particular the numerator of a subword is at most that
of the whole word. For fixed length $m$ and weight $k$,
moving a one to the right past a zero increases its term
and leaves the others unchanged. The two extreme orders give
$$
 3^k-2^k\le N(w)\le 2^{m-k}(3^k-2^k)<3^m.
$$
Appending or prepending one bit gives numerator at most
$3N(w)+2^m$. For a prepended one use $3^k\le N(w)+2^m$.

The length, weight and numerator determine $w$. Its first bit
is $N(w)\bmod 2$, and the concatenation identity gives the
weight and numerator of the remaining word. In a fixed residue
of $N(uwv)$, knowing $u,v,|w|,k(w)$ therefore determines $w$
if $N(w)<T$. Indeed the coefficient $2^{|u|}3^{k(v)}$ of
$N(w)$ is a unit modulo $M$ and $0\le N(w)<T\le M$.
This already gives $F\le n+1$ if $M\ge 3^n$.

The first estimate sums numerators at length $m\ge1$.
Fixing the summand at position $i$ gives $2^i$ possible
prefixes and a sum $(1+3)^{m-1-i}$ over suffixes. Hence
$$
 \sum_{|w|=m}N(w)=m4^{m-1},\qquad
 \sum_{|w|=m}(N(w)+2^m)=(1+m/4)4^m. \tag{2}
$$

For the second estimate set
$$
 A=-\log_2(1-p),\qquad \lambda=-\log_2 p,\qquad B=A-\lambda.
$$
The function $H(t)-\theta t$ decreases strictly from a
positive to a negative value on $[1/2,1]$. We have
$3/5<p<1/\theta$. The lower bound follows from
$(9/5)^3(2/5)^2<1$, and the upper from $H(1/\theta)<1$.
Consequently
$$
 A=(\theta+B)p,\quad B>0,\quad A>1,\quad
 \lambda<3/4,\quad \theta A>2\lambda.
$$
Here $(5/3)^4<8$ and $3/2<\theta<2$.
For any real $r$, every word of length $b$ and weight
$h\ge r$ has probability $2^{-Ab+Bh}\ge 2^{-Ab+Br}$
under independent bits of mean $p$. Thus
$$
 \#\{w:|w|=b,\ k(w)\ge r\}\le 2^{Ab-Br}. \tag{3}
$$

## 2. Short end blocks

The trivial bound $2^n$ suffices for $n\le3$ or $T<4n$,
since $V\ge0$ and $V\ge1-x$ in (1). Otherwise take
$$
 m=\min(n,\lfloor\log_2(T/n)\rfloor)\ge1.
$$
First count words with some block of length $m$ and
numerator below $T$. If $m<n$, fixing its position, weight
and outside bits gives at most
$$
 (n-m+1)(m+1)2^{n-m}\le n^2 2^{n-m}<2n^3\,2^{n-L}
$$
words. If $m=n$, use $n+1\le2n^3\,2^{nV}$.

In all remaining words every length $m$ block has numerator
at least $T$. When $m<n$ there is an index $l<m$ with
$$
 w_l=1,\qquad 2^l3^{\sum_{i>l}w_i}>2^n. \tag{4}
$$
To see this, maximize the displayed summand over the ones,
including a dummy value $2^n$ at position $n$. For a candidate
at $j\ge m$, let $W$ be the preceding $m$ bits. The ratio
of their total contribution to the candidate is
$$
 2^{-m}N(W)
 \begin{cases}
 3 & j<n,\\
 1 & j=n.
 \end{cases}
$$
Indeed, when $j<n$ the one at $j$ supplies an extra factor
of three. As $T2^{-m}\ge n>m$, some preceding summand is
larger. Thus a maximizer lies before $m$ and has value
strictly above $2^n$.

Take the longest prefix and the longest suffix with numerator
below $T$. Both have positive length less than $m$, by the
subword bound. For either length $u$, we have
$2^u\le T/(2n)\le T/4$. Extending by one bit reaches at
least $T$, so both numerators are at least $T/4$.

If the two blocks are disjoint, fix their ordered lengths
and write $u\le v$ for the shorter and longer length,
breaking ties by position. By (2) the shorter block has at
most $u4^u/T$ choices. Give the middle bits and the longer
block's weight, then recover that block. The count is at most
$$
 (v+1)u\,2^{u-v}2^{n-L}\le n^2\,2^{n-L}
$$
per length pair. There are at most $n^2/2$ pairs.

## 3. Overlapping blocks

Write the word as $P X Q$, where the two chosen blocks
are $P X$ and $X Q$. Fix their three positive lengths
$a=|P|,d=|X|,b=|Q|$, so $a+d+b=n$. Knowing either
outside word $P$ or $Q$ leaves at most $n$ choices, by
reconstructing the opposite block after giving its weight.

For any nonempty subset of these words, let $C$ denote its
cardinality and put $E=\log_2(C/(2n^2))$. We record two
bounds common to all subsets.
$$
 E\le a,\qquad E\le 2a+\theta d-L. \tag{5}
$$
The first counts all $P$. For the second use
$$
 T/4\le N(PX)\le3^d(N(P)+2^a).
$$
By (2) and reconstruction, $C\le n(a+4)4^a3^d/T$,
with $n(a+4)\le 2n^2$.

Since $N(XQ)=3^{k(Q)}N(X)+2^d N(Q)\ge T/4$,
split into two sets, allowing overlap. In the first set
$3^{k(Q)}N(X)\ge T/8$. Then $k(Q)>(L-3)/\theta-d$.
Counting $Q$ by (3) gives
$$
 E\le A(n-a)-\lambda d-(B/\theta)L. \tag{6}
$$
Indeed the omitted factor $n2^{3B/\theta}$ is at most
$2n^2$ since $B<\theta$ by $p<1/\theta<2/3$ and $n\ge4$.
In the second set $2^d N(Q)\ge T/8$. Now (2) and
reconstruction give $C\le2nb\,2^{2b+d-L}$, hence
$$
 E\le 2n-2a-d-L. \tag{7}
$$

## 4. The bound for all moduli

In the first set add (6) to the two inequalities of (5)
weighted respectively by $A-2\lambda/\theta$ and
$\lambda/\theta$. Both lengths cancel, leaving
$$
 (1+A-\lambda/\theta)E\le A(n-L/\theta).
$$
As $A=(\theta+B)p$ we have
$A/(1+A-\lambda/\theta)=\kappa$. This gives $E\le nU_2(x)$.

In the second set give the two inequalities of (5) weights
$2\theta-2$ and $1$, and (7) weight $\theta$. We obtain
$$
 (3\theta-1)E\le2\theta n-(\theta+1)L,
$$
so $E\le nU_1(x)$. This proves the required estimates for
the two sets under the first choice of $V$ in (1).

## 5. The bound through $x=e$

Here $m<n$. Section 6 verifies $U_2(e)<1-e$. Since $U_2$
has slope greater than $-1$, the first set already satisfies
$E\le n-L$.

In the second set choose the first maximizer in (4).
We split according to whether it lies in $PX$ or $Q$.

### Maximum in $PX$

Write $h=k(Q)$. Now
$$
 2^n<3^hN(PX)\le3^{h+d}(N(P)+2^a).
$$
For any real $r$, those words with $h\le r$ have at most
$n(1+a/4)2^{2a+\theta d+\theta r-n}$ choices by (2)
and reconstruction.

For $h>r$ we use both the weight of $Q$ and its large
numerator. The constants $t,q$ in the claim satisfy
$1+3^t q=2^t(1+q)=2^{\rho+t}$. Taking the $t$-power
of each summand separately gives an upper bound by
subadditivity. At position $i$ the required one contributes
a factor $q$, the $i$ earlier bits give $(1+q)^i$, and
the later bits give $(1+3^t q)^{b-1-i}$. Thus
$$
 \begin{aligned}
 \sum_{|Q|=b}q^{k(Q)}N(Q)^t
 &\le q\sum_{i=0}^{b-1}(2^t(1+q))^i(1+3^t q)^{b-1-i}\\
 &=bq\,2^{(\rho+t)(b-1)}.
 \end{aligned} \tag{8}
$$
In the second set $N(Q)\ge2^{L-d-3}$. Since $1<q<3/2$
by Section 6, each $Q$ with $h>r$ here contributes at least
$2^{\tau r+t(L-d-3)}$ to (8). Allowing at most $n$ completions
per $Q$ gives a count at most
$$
 nb\,\frac{2^{2t}q}{1+q}\,
 2^{(\rho+t)(n-a)-\rho d-\tau r-tL}.
$$
The fraction is below one since $2^{2/3}<5/3$ and $q<3/2$.

Choose $r$ so that
$$
 2a+\theta d+\theta r-n=(\rho+t)(n-a)-\rho d-\tau r-tL.
$$
Both prefactors are at most $n^2$. Thus $E$ for the whole
subset is at most this common exponent, even if $r$ lies
outside $[0,b]$. Multiplying the left expression by $\tau$
and the right by $\theta$ and adding gives
$$
 \begin{aligned}
 (\tau+\theta)E
 &\le (\theta(\rho+t)-\tau)n+(2\tau-\theta(\rho+t))a\\
 &\qquad -\theta(\rho-\tau)d-\theta t L.
 \end{aligned} \tag{9}
$$

Put $\gamma=\theta(\rho+t)/2$. Add to (9) the second
inequality of (5) with weight $u$ and (7) with weight $v$,
where
$$
 v=\frac{\theta(\rho-\gamma)}{\theta-1},\qquad
 u=v+\gamma-\tau.
$$
Both are positive since $\rho>\gamma>\tau$ by Section 6.
The identities $u-v=\gamma-\tau$ and
$\theta u-v=\theta(\rho-\tau)$ cancel $a$ and $d$.
For $D=\theta+\tau+u+v$ this yields
$$
 \begin{aligned}
 D(E-(n-L))
 &\le (2\gamma-\tau+2v-D)n+(\theta+\tau-\theta t)L\\
 &=(\theta+\tau-\theta t)(L-en)\le0.
 \end{aligned}
$$

### Maximum in $Q$

Let $c=1-H(1/\theta)$. At index $l$ in (4), the
$n-1-l$ later bits have weight greater than $(n-l)/\theta$.
Applying (3) with mean $1/\theta$ instead of $p$ bounds
their count by $2^{(1-c)(n-1-l)}$.
Allow the $l-a-d$ earlier bits of $Q$ freely. There are
at most $n$ choices of $l$ and at most $n$ completions
from $Q$. Since $l<m\le L$, we have
$$
 l-a-d+(1-c)(n-1-l)=b-1-c(n-1-l)\le b-c(n-L).
$$
Thus
$$
 E\le b-c(n-L).
$$
Double this bound and add the second inequality of (5).
Dropping $(\theta-2)d\le0$ gives
$$
 3E\le2n-L-2c(n-L).
$$
The tangent to $H$ at $p$ has slope $-B$. Concavity implies
$$
 c\ge(1+B/\theta)(1-\theta p)
    =\frac{A}{\theta p}(1-\theta p)
    >\frac{19}{400}.
$$
Section 6 checks the last inequality. Since
$e<0.522449<219/419$, we have $2(1+c)(n-L)\ge n$,
which gives $E\le n-L$ as required.

### Summing the cases

Under either choice of $V$ each length triple gives at most
three sets of size at most $2n^2\,2^{nV}$. There are
$\binom{n-1}{2}<n^2/2$ triples. Including both counts in
Section 2, the total is at most
$$
 (2n^3+n^4/2+3n^4)2^{nV}\le4n^4\,2^{nV}
$$
for $n\ge4$. This proves (1).

## 6. Constant checks and shape

All endpoints below are rational. Cubing the bounds in
the first two lines and substituting in $q$ gives
$$
 \begin{aligned}
 1.2599210498&<2^{1/3}<1.2599210499,\\
 1.4422495703&<3^{1/3}<1.4422495704,\\
 1.42556440&<q<1.42556442.
 \end{aligned}
$$
To check each logarithm of $y>0$ below use $u=(y-1)/(y+1)$
and
$$
 R(y)=2\sum_{i=0}^{13}\frac{u^{2i+1}}{2i+1},\qquad
 |\ln y-R(y)|\le \frac{2|u|^{29}}{29(1-u^2)}.
$$
This follows by integrating the geometric series.
For the arguments below $|u|\le 1/2$, so the error is
less than $2\cdot10^{-10}$. Evaluate $\log_2 y$ as
$\ln y/\ln 2$, using the lower and upper bounds on $q$
for $\rho$ and $\tau$. Put $f(y)=y\ln(3y)+(1-y)\ln(1-y)$.
Substitution gives
$$
 \begin{aligned}
 1.58496249&<\theta<1.58496251,\\
 1.27832047&<\rho<1.27832051,\\
 0.51153320&<\tau<0.51153325,\\
 -1.2&<10^6 f(0.609089)<-1.1,\\
 0.3&<10^6 f(0.609090)<0.4.
 \end{aligned}
$$
In particular $1.27720541<\gamma<1.27720547$,
so $\rho>\gamma>\tau$. To bound $e$ use
$(\tau+\theta-\gamma)/(\tau+2\theta/3)$, taking lower
endpoints in the numerator and upper in the denominator
for the lower bound and reversing for the upper bound.
This gives $0.522448<e<0.522449$.

The signs of $f$ give $0.609089<p<0.609090$.
Substitution at both upper endpoints gives
$\kappa<0.711781$ since $\kappa$ increases in both variables.
Hence
$$
 U_2(e)<0.711781(1-0.522448/1.58496251)<0.4772<1-e.
$$
Also $A>4/3$ since $(1-p)^3<0.391^3<1/16$, so
$$
 \frac{A(1-\theta p)}{\theta p}>
 \frac43\left(\frac1{1.585\cdot0.6091}-1\right)>\frac{19}{400}.
$$
This completes the checks for Section 5.

Finally
$$
 U_1(x)-(1-x)=\frac{\theta-1}{3\theta-1}(2x-1).
$$
At $e>1/2$, $U_1(e)>1-e>U_2(e)$, and at $\theta$,
$U_1(\theta)<0=U_2(\theta)$. Both lines are decreasing,
with absolute slopes below one. Thus $U_1$ first crosses
$1-e$ at $s$ and then $U_2$ at $z$. This gives the table,
continuity and the Lipschitz bound in the claim.
