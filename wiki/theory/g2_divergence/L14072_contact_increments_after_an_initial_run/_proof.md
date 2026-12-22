---
name: theory/g2_divergence/L14072_contact_increments_after_an_initial_run/_proof
desc: |
  Count signed offsets and inverse words, then group the offsets by their size.
tags: []
sources: []
created: 2026-12-17T18:35:48Z
updated: 2026-12-17T18:35:48Z
---

# theory/g2_divergence/L14072_contact_increments_after_an_initial_run/_proof

***

We prove the [[theory/g2_divergence/L14072_contact_increments_after_an_initial_run/_index|contact increment bounds]].

## First contacts on one progression

Use $T(2v)=v$, $T(2v+1)=3v+2$ and let $J_i$ count odd
departures before date $i$. Fix positive integers $a,d,n,A$ with
$A\ge4$ and first $A+1+n$ parities of $a$ equal to $1^A01^n$.
Put
$$
 \Delta=e_{A+1+n,d}(a)-e_{A+2,d}(a),\qquad
 \xi=\log_2(3/2),\qquad \rho=(2/3)^A.
$$
Here $e_{i,d}(a)$ is the natural density in $N\ge1$ for which
some positive start smaller than $a+2^i3^dN$ visits
$T^i(a+2^i3^dN)$ at any nonnegative date. We prove
$$
           0\le\Delta\le\min\{1,\tfrac34(9/4)^{d-A}\}.       \tag{1}
$$

Set $m=A+1+n$ and sample $x=a+2^m3^dN$. The first $m$
parities agree with those of $a$ since each step removes one
factor two from the difference while the parities agree.
For each $i\le m$ the density of contact at $T^i x$ on this
progression is still $e_{i,d}(a)$. Indeed [[theory/models_computation/tao_power_rate/L14035_meetings_at_positive_odd_count_differences/_proof|the proof of L14035]] gives the
density by truncating visitor durations, with the upper density
of lost contacts tending to zero. At a fixed cutoff the tests
are eventually finite unions of ternary classes of the old
parameter. Replacing that parameter by $2^{m-i}N$ preserves
their densities and multiplies the upper density of the lost
set by at most $2^{m-i}$. This index is fixed before the
cutoff tends to infinity.

Contact persists by continuing both paths. Thus $\Delta$ is
the density of first contacts at dates $A+1+r$, $2\le r\le n$.
This gives zero for $n=1$. At each candidate date require a
witness of duration at most $L$ but exclude all earlier contacts,
regardless of duration. The union differs from the desired event
by a set of upper density tending to zero as $L\to\infty$, by
the preceding truncation at finitely many dates. We bound these
genuine first contacts uniformly in $L$.

## The signed cut

For a word $v$ with $j$ ones and $f$ zeros use its indicated
affine branches in order. If $e_i$ counts the ones before zero
number $i$, then
$$
 T_v(y)+1=(3/2)^j2^{-f}(y+1+D_v),\qquad
 D_v=\sum_{i=1}^f 2^{i-1}(2/3)^{e_i}\le 2^f-1 .
$$
Indeed on the state plus one an odd step multiplies by $3/2$
and an even step adds one before halving.

Suppose the first contact is at $Z=T^{A+1+r}x$, and put
$K=A+r$. Then
$$
             Z+1=(3/2)^K(x+1+\rho)/2 .
$$
In particular $Z>x$. A visitor from $y<x$ has positive duration
and must end in an even step. An odd last step would have the
same odd parent as the reference path, giving earlier contact.
If the visitor used $j\le K$ odd and $f\ge1$ even steps, then
$$
 Z+1\le(3/2)^j(1+2^{-f}(x-1))\le(3/2)^K(x+1)/2 ,
$$
a contradiction.

Retain the path from the first of its last $K$ odd departures.
Write $u$ for this odd site and $H+1$ for the number of retained
even steps. Thus $H\ge0$. Put
$$
             P=A+H,\qquad c=u-2^H(x+1).
$$
The retained length is $P+1+r$. The initial $A$ ones give
$T^A x+1=3^A(x+1)/2^A$, so $2^A\mid x+1$. Thus $2^P\mid u-c$
and $u$ and the odd signed integer $c$ have the same first $P$
parities under the same shortcut rule on signed integers.
Denote this word by $z$ and the last $1+r$ retained
bits by $v$. Put $q=r-|v|_1$. The word $v$ ends in zero, so
$0\le q\le r$ and $v$ has $q+1$ zeros. Also $J_P(c)=A+q$.
Substitute
$$
 T^P u=T^P c+3^{A+q}2^{-P}2^H(x+1)
$$
in the formula for $T_v(T^P u)+1=Z+1$. Cancelling the terms
in $x+1$ gives
$$
                    T^P c+1=3^q-D_v .
$$
For $q\ge2$ we have $D_v\le2^{q+1}-1<3^q$. For $q=0,1$
the last zero has at least one preceding one since $r\ge2$.
Thus $D_v<2^{q+1}-1=3^q$ in these cases too. It follows that
$T^P c\ge0$. No nonzero integer maps to zero and negative
integers remain negative. Hence $c>0$.

Applying the formula for $z$ and using $D_v>0$ gives
$$
 c+1\le c+1+D_z=2^H\rho(1-D_v/3^q)<2^H\rho .               \tag{2}
$$
In particular $H>1+\xi A$. Since $c+1$ is positive and even,
at most $2^{H-1}\rho$ offsets $c$ occur for a given $H$ across
all dates. Write $F_i(c)=2^i T^i c/3^{J_i(c)}$ and
$F(c)=\lim_i F_i(c)$, allowing infinity. This limit exists
since each step leaves the normalized value unchanged or adds
a positive term. We also have
$$
          F_P(c)=2^H\rho\left(1-\frac{D_v+1}{3^q}\right).    \tag{3}
$$

## Counting the inverse words

At fixed $L$ and sufficiently large $x$, the omitted path
from $y<x$ to $u=2^H(x+1)+c$ has multiplier greater than
$2^H$. Indeed there are finitely many affine maps and values
of $H$ at this cutoff. A smaller slope fails for large $x$
and equality is impossible since the omitted path has an odd
departure. Reverse from $u$ until the first length $b$ at which
the number $\ell$ of odd inversions satisfies
$$
                         3^\ell>2^{b+H}.
$$
This stop exists by the multiplier comparison. Since $b\ge\ell$
it requires $\xi\ell>H$. We first charge only $H>\xi d$ so that
$\ell>d$.

Fix $H,c$ and put $u_0=2^H(a+1)+c$. Reverse letters are
$w\mapsto2w$ and $w\mapsto(2w-1)/3$. A word with $j$ odd
inversions is legal on one class of targets modulo $3^j$.
Indeed each odd inversion specifies one more trit since the
numerator coefficient of the initial target is a power of two.
Legal inversions of positive integers stay positive.

Cut each stopped word just after its $d$th odd inversion.
This prefix is legal at $u_0$ since $u-u_0=2^{m+H}3^dN$.
For prefix length $d+f$ its source $p$ at $u_0$ is odd, and
the corresponding forward word $w$ satisfies
$$
 p+1+D_w=2^{d+f}3^{-d}(u_0+1),\qquad 0\le D_w\le2^f-1 .
$$
The interval for $p$ contains at most one integer for $f=0$
and at most $2^{f-1}$ odd integers for $f\ge1$. Each $p$
determines the word at this length by forward iteration.

For this prefix the inverse site at $u$ is
$p+2^{m+H+d+f}N$. Each further suffix of length $l$ with
$j$ odd inversions therefore costs $3^{-j}$ in density.
At the stop $3^{d+j}>2^{d+f+l+H}$, so
$$
            3^{-j}<4^{-H}(9/4)^d4^{-f}\frac{3^j}{4^l}.
$$
The last factor is the word probability for independent reverse
letters with odd probability $3/4$. The suffixes after a fixed
prefix are prefix free by the first crossing rule, so their
probabilities sum to at most one. Summing over prefixes uses
$$
                   1+\sum_{f\ge1}2^{f-1}4^{-f}=3/2 .
$$
Thus each pair $H,c$ costs at most $\tfrac32\,4^{-H}(9/4)^d$.
The crossing test uses the same $u$ at every candidate date
on the common progression. Take the union of its stopped words
once for each pair, without multiplying by the number of dates.

For any integer $h>\xi d$ the total cost from $H\ge h$ is at most
$$
 \frac32(9/4)^d\rho\sum_{H\ge h}2^{-H-1}
                =\frac32(9/4)^d\rho\,2^{-h}.                \tag{4}
$$
This estimate bounds finite lists uniformly. In particular if
all first contacts require $H\ge h$, letting $L\to\infty$
bounds $\Delta$ by (4). If $\Delta$ exceeds (4), some first
contact must give a cut with $H<h$.

For $d\le A$ take $h=\lfloor1+\xi A\rfloor+1$. By (2) this
covers all cuts and $2^{-h}<\rho/2$, proving (1).
For $d>A$ we have $d-A\ge1$ and the upper bound in (1) is one.

## The boundary range

Fix $C\ge0$ and $\eta>0$. Suppose $d\le A+C$ and
$\Delta\ge\eta$. Choose a fixed real $R>1+\xi C$ with
$\tfrac32(9/4)^C2^{-R}<\eta$. For
$h=\lceil\xi A+R\rceil$ we have $h>\xi d$ and (4) is less
than $\eta$. Hence (2) and (3) give a cut with
$$
 1+\xi A<H<\xi A+R,\qquad 1\le c<2^R,\qquad F_{A+H}(c)<2^R .
$$

Along any sequence of such examples with $A\to\infty$, pass
to a subsequence with $c$ fixed. Since $A+H\to\infty$,
we get $F(c)\le2^R$. A positive periodic lap has
an odd departure and a strictly positive affine correction,
so its multiplier is below one. An eventually periodic orbit
would therefore have $F_i(c)\to\infty$. Thus $c$ escapes.
Its distinct positive sites tend to infinity. Since
$T^{A+H}c+1\le3^q$ and $q\le r\le n$, we have $q\to\infty$
on this subsequence. Starting with any bounded-$n$ subsequence
would give a contradiction. This proves $n\to\infty$ along
the original sequence and uniform decay of $\Delta$ for bounded
$n$ in the indicated range of $d$.

Since $(D_v+1)/3^q\le2(2/3)^q$, equation (3) gives
$$
                  H-\xi A\longrightarrow\log_2 F(c)
$$
on the fixed-$c$ subsequence. Call $A$ exceptional if some
allowed $a,n,d$ give $d\le A+C$ and $\Delta\ge\eta$. For
large exceptional $A$ the phase $-\xi A\bmod1$ must approach
the finite set of $\log_2 F(c)\bmod1$ for escaping odd
$c<2^R$ with $F(c)\le2^R$. Otherwise a sequence staying a
fixed distance away would admit the same subsequence argument.
If the set is empty there are only finitely many exceptions.

For any integer $s\ge2$, the first $s$ rotation phases are
distinct by irrationality of $\xi$. Around each of the finitely
many limiting phases take an arc shorter than the minimum
circular spacing of those $s$ points. Beyond a finite initial
exception, each block of $s$ consecutive integers contains at
most one exceptional visit per arc. Partitioning arbitrary long
intervals into such blocks gives upper Banach density at most
the number of arcs divided by $s$. Let $s$ tend to infinity.

## Bound in terms of the least corrected size

Let $F_*$ be the infimum of $F(c)$ over escaping positive odd
$c$, with empty infimum $\infty$. Then
$$
 \limsup_{A\to\infty}
 \sup_{\substack{a,n,d\ \text{as above}\\d\le A+C}}\Delta
       \le\min\{1,\tfrac32(9/4)^C/F_*\}.                    \tag{5}
$$
Indeed fix $2^{\xi C}<Y<F_*$. No cuts with $2^H\rho<Y$ are
possible for all sufficiently large $A$. Otherwise (2) gives
$c<Y$ and (3) gives $F_{A+H}(c)<Y$ along a sequence. Fixing
$c$ on a subsequence as above gives an escape with $F(c)\le Y$.
All remaining cuts have $H\ge h=\lceil\xi A+\log_2 Y\rceil$,
where $h>\xi d$. Equation (4) now bounds $\Delta$ by
$\tfrac32(9/4)^C/Y$. Increase $Y$ to $F_*$, using arbitrarily
large fixed $Y$ if $F_*=\infty$. If $F_*\le2^{\xi C}$ the
right side of (5) is already one.

## A power bound for the mean

Use $D_A(C)$ from the statement, and write $\nu=4.117$,
$\tau=1/(1+\nu)$. We show for every fixed $p>1/2$ that
$$
 \frac1M\sum_{A\in I}D_A(C)^p\ll_p(3/2)^C M^{-\tau}           \tag{6}
$$
for any interval $I$ of $M\ge2$ consecutive integers $A\ge4$
and every real $C\ge0$. The case $p=1$ gives the stated mean.
It suffices to consider $1/2<p\le1$ since $D_A(C)\le1$.

At each $A$ take all integer pairs $(j,c)$ that occur at a
signed cut in the proof for any of the allowed $a,n,d$, where
$$
 j=H-\lfloor\xi A\rfloor,\qquad P=A+\lfloor\xi A\rfloor+j .
$$
Write $\mathcal I_{j,c}$ for the set of $A$ permitting the pair.
By (2) and (3) we have $j\ge2$, $1\le c<2^j$ and
$$
          \log c\le f_P=\log F_P(c)<j .
$$
Each pair costs at most
$$
          w_j=\min\{1,6(9/4)^C4^{-j}\}.
$$
Indeed for $H>\xi d$ use the bound
$\tfrac32\,4^{-H}(9/4)^d$ before summing in (4).
For $H\le\xi d$ we have $j<1+\xi C$ and $w_j=1$.
This gives a common numerical majorant for every finite duration
cutoff at every fixed $a,n,d$. Remove the cutoff, take the supremum,
then use subadditivity to obtain
$$
 D_A(C)^p\le\sum_{j\ge2}\sum_{1\le c<2^j}
       \mathbf 1_{\mathcal I_{j,c}}(A)w_j^p.                \tag{7}
$$
No joint distribution of the progressions is needed.

Fix $j,c$. Choose one cut per $A\in I\cap\mathcal I_{j,c}$.
The dates $P$ increase strictly with $A$ and $f_P$ increases
weakly with total range at most $V=j-\log c$. We claim
$$
           |I\cap\mathcal I_{j,c}|\ll(1+V)M^{1-\tau}.        \tag{8}
$$
Put $Y=M^{3/4}$. If $3^q\le Y$ then $T^P c\le Y$.
Charge $P$ to the next odd departure at or after $P$, with
state $y$. At most $1+\log(Y/y)$ selected dates charge this
same departure, since the possible states are $2^a y\le Y$.
This count is $O(Y/y)$. The log increment of $F$ there is
$\log(1+1/(3y))\gg1/y$. The charged departures preceding the
last selected date have increments summing to at most $V$.
At most one charged departure lies at or beyond that date.
Thus these choices cost $O((1+V)Y)$.

If $3^q>Y$, equation (3) and $D_v+1\le2^{q+1}$ give
$$
 \|-\xi A-f_P\|\ll(2/3)^q\ll M^{-\gamma},
 \qquad \gamma=\tfrac34\log_3(3/2)>\tau ,
$$
where the norm is distance to the nearest integer. Here we
may take $M$ large enough that $2(2/3)^q\le1/2$. For the
inequality on $\gamma$, use $(3/2)^3>3$ and $\tau<1/4$.

By [[../library/wu_wang_2014_irrationality_measure_log3/_index|Wu and Wang (2014), Theorem 1, page 266]],
$\|b\xi\|\gg b^{-\nu}$ for integers $b\ge1$. Indeed apply
the theorem with constant coefficient zero to
$b\ln3-(b+a)\ln2$ for $a$ nearest to $b\xi$. The height
is $O(b)$ and $4.1163051<\nu$. The finitely many small cases
are nonzero by unique factorization. Dirichlet approximation
with denominator limit $\lfloor M^{1-\tau}\rfloor$ gives a
reduced $a/b$ with
$$
  M^\tau\ll b\le M^{1-\tau},\qquad
                |b\xi-a|\le 2M^{-(1-\tau)} .
$$
Here the lower bound uses $(1-\tau)/\nu=\tau$.

Split $I$ into blocks of $b$ consecutive integers, allowing a
shorter last block. In each, the points $-\xi A$ modulo one
lie within $2/b$ of distinct points of a translated grid of
mesh $1/b$, using the first point as origin. If the range of
$f_P$ for the selected large-$q$ dates in one block is $V'$,
there are $O(1+bV'+bM^{-\gamma})$ such dates. This follows by
thickening the projection of the range onto the circle, also
when it wraps. The ranges sum to at most $V$ by monotonicity.
The total is $O(1+M/b+bV+M^{1-\gamma})$, proving (8) together
with the small-$q$ count.

Finally $\sum_{1\le c<2^j}(1+j-\log c)=O(2^j)$ by grouping
$c$ between successive powers of two. Use (7) and (8) and split
at $\lfloor\xi C\rfloor$. The sum $\sum_{j\ge2}2^j w_j^p$
is $O_p(2^{\xi C})$ by geometric summation since $2p>1$.
This proves (6).
