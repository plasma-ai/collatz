---
name: theory/models_computation/tao_power_rate/L13906_remaining_times_at_a_first_meeting/_proof
desc: |
  Compare the differences between successive equal dates.
  Group whole runs at two and use the corrections after a long run at three.
tags: []
sources: []
created: 2026-12-16T06:37:51Z
updated: 2026-12-16T06:37:51Z
---

# theory/models_computation/tao_power_rate/L13906_remaining_times_at_a_first_meeting/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L13906_remaining_times_at_a_first_meeting/_index|the statement]].
Put $B=3/2$ and $d_i=v_i-w_i$. A path that repeats by date $n$
enters $y$ along a cycle edge. Two such paths would have the same
predecessor of $y$ on that cycle, contradicting $d_{n-1}\ne0$.
Choose $v$ simple through $n$. The last departure is unequal
since a given gap into $y$ specifies the parent uniquely. Thus
$1\le R\le M$.

## Successive equal dates

Between equal dates $i<j\le n$ put $m=j-i$ and let $F_t,G_t$
be the elapsed shortcut times from $i$ through $t$ odd returns
on the two paths. Their common total is $V=F_m=G_m$. Iterating
the two affine formulas gives
$$
 2^V d_j=3^m d_i+\sum_{t=0}^{m-1}
                    3^{m-1-t}(2^{F_t}-2^{G_t}).                 \tag{5}
$$
The term at zero vanishes. At each later offset the two elapsed
times are at most $V-(m-t)$ since every gap is positive. Hence
$$
           |d_i|3^m 2^{-V}\le |d_j|+B^{m-1}-1,                 \tag{6}
$$
using $\sum_{h=1}^{m-1}3^{h-1}2^{-h}=B^{m-1}-1$.

Now take successive equal dates, including the terminal date
$n$. Put $s=m-1$, the number of intervening unequal dates.
For $j<n$ the right side of (6) is at most $B^s|d_j|$, and for
$j=n$ it is at most $B^s$. Multiply from an equal $i<n$ to $n$.
All internal differences cancel. With $V_i$ the remaining duration,
$$
       |d_i|3^{n-i}2^{-V_i}\le B^{M_i},\qquad
       3^{n-i}2^{-V_i}
        =\frac{y}{v_i}\prod_{t=i}^{n-1}(1+1/(3v_t))^{-1}.
$$
The odd departures are distinct and greater than one, since a
departure at one would repeat. By
[[theory/g0_cycles/L13889_distinct_odd_product/_index|L13889, product estimate]]
the product before inversion is below $29/20$. This proves (1)
and gives
$$
             \log|d_i|\le D+bM+1,\qquad V_i\le\theta n+D+1.     \tag{7}
$$

## Counting long runs

On a run of $l$ consecutive equal dates in $[0,n)$ beginning at
$a$ and ending at $i$, the internal gaps agree. If their sum is
$U$, then $2^U d_i=3^{l-1}d_a$. Both differences are nonzero
even integers, so
$$
                |d_a|\ge2^l,\qquad |d_i|\ge2\cdot3^{l-1}.
$$
Call the run long if $l\ge L$. In the multiplication from its
last date $i$, a step of (6) to the beginning $j$ of a later
long run costs at most
$$
          \log(1+(B^s-1)/|d_j|)\le b(s-1)+2^{-L}
$$
in the logarithm, in place of $bs$. Indeed $s\ge1$. For $s=1$
use $\ln(1+x)\le x$ and $2\ln2>1$. For $s\ge2$ use
$(B^s-1)/(B^{s-1}-1)\le5/2\le2^L$.

Each earlier long run has already used at least one following
unequal date before $i$. Each later long run gives the saving
just proved on the transition to its beginning. These charges
are disjoint. Since $29/20<2$, the argument of (1) gives
$$
              \theta(l-1)\le D+b(M-q+1)+q\,2^{-L}.
$$
Every equal run has a following unequal run. Sum the bound on
the $q$ long runs and allow at most $(L-1)R$ dates in short
ones. This gives (2). For $D=0$ take
$L=\max(2,\lceil\log M\rceil)$ and use $q\le R\le M$,
$q2^{-L}\le1$ and $q(M-q+1)\le(M+1)^2/4$.

## Fixed groups of runs

For a nonzero integer $z$ put $P(z)=|z||z|_2|z|_3$ with
$|p|_p=p^{-1}$. At either $p=2$ or $p=3$ use
[[../library/evertse_1984_sums_of_s_units/theorem_2|Evertse (1984), Theorem 2 (14)]]
over the rationals with places $\infty,2,3$ and test set $\{p\}$.
For a bounded number of nonzero integers $z_r$ with no nonempty
vanishing subsum, $H=\max_r|z_r|$ and any $\delta>0$,
$$
        \left|\sum_r z_r\right|_p \prod_r P(z_r)
             \gg H^{-\delta}\max_r |z_r|_p.                   \tag{8}
$$
Use the positive constant reading, with the constant depending
on $\delta$ and the bound on the number of terms.

Consider (5) with $j<n$ and at most $K$ runs of unequal dates
between $i$ and $j$. Group the corrections by whole runs, obtaining
integers $Z_I$. A date at offset $t$ is unequal exactly when
$F_t\ne G_t$. The corresponding term has binary valuation
$\min(F_t,G_t)$. These valuations strictly increase and are all
below $V$. Thus every nonempty selection of groups sums to an
integer of valuation below $V$. A zero subsum involving $3^m d_i$
would leave a complement summing to $2^Vd_j$, impossible also
for the empty complement since $d_j\ne0$.

For a run of $h_I$ unequal dates let $U$ be the common duration
between the two bounding equal dates. Write $L'=h_I+1$ for
the number of gaps between them. Strip the initial common power
of two, the final common power of three and one further factor
of two. These do not affect $P$. At local offset $t=1,\ldots,h_I$
the remaining powers of two have exponents at most $U-L'+t-1$.
Hence
$$
 P(Z_I)\le 2^{U-L'}\sum_{t=1}^{h_I}3^{h_I-t}2^{t-1}
        =2^{U-L'}(3^{h_I}-2^{h_I}).
$$
The runs use disjoint gaps. If $h=\sum_I h_I$, then
$\sum_I\log P(Z_I)\le V-m+\theta h$ since every unused gap
costs at least one.

Apply (8) at two to the groups and $3^m d_i$.
The maximum binary absolute value is at least $|d_i|_2$, which
cancels the same factor in $P(3^m d_i)$. Using (5) gives
$$
 \begin{aligned}
 V&\le\log |d_i|+\sum_I\log P(Z_I)+\delta\log H+O_{\delta,K}(1),\\
 m&\le\log |d_i|+\theta h+\delta\log H+O_{\delta,K}(1),\\
 \log H&\le\theta m+V+\log |d_i|+O(1).
 \end{aligned}                                                   \tag{9}
$$
The height bound follows by summing the geometric coefficients
in (5). With no corrections use $2^V\mid d_i$ directly.

Take the segment from the first to the last equal date strictly
before $n$. Fewer than two such dates give $n\le M+1$ directly.
Cut at an equal date between successive batches of $K$ whole
unequal runs in this segment. Use one block if there are none.
This gives $J\le1+R/K$ blocks with disjoint gaps. Their spans
sum to at least $n-M-1$. Summing over these blocks gives
$$
 \sum h\le M,\quad \sum V\le \theta n+D+1,\quad
 \sum\log |d_i|\le J(D+bM+1),
$$
by (7) starting at the first equal date. Sum (9) before estimating
the contributions of large drops. Taking $\delta=1/(4\theta)$
leaves at least $n/2$ on the left after absorbing
$\delta(2\theta n)$. Since $R\le M$, this proves (3) with an
absolute coefficient on $(M+D)R/K$.

## Boundedly many unequal dates

Suppose $M\le K$ for a fixed $K$ while $D=O(n)$ and $n\to\infty$.
One run of equal dates has length $h\ge(n-K)/K$. Start (5)
at its first date $i$ and end at $j=n$. Put $m=n-i$. Then
$$
   Z=\sum_{\substack{h\le t<m\\F_t\ne G_t}}
            3^{m-1-t}(2^{F_t}-2^{G_t})=-3^m d_i\ne0.
$$
Split the differences into at most $2K$ signed terms. Repeatedly
delete any nonempty vanishing subsum. The remaining list sums
to $Z$ and each term still has ternary valuation at most
$m-1-h$. Each has $P$ equal to one. Now (8) at three gives
$$
       3^{-m}\ge |Z|_3\gg_{\delta,K} 3^{-(m-1-h)}H^{-\delta},
       \qquad \log H\le\theta m+V_i=O(n).
$$
Taking $\delta$ sufficiently small contradicts the lower bound on
$h$. Thus $M\to\infty$ whenever $D=O(n)$.

If $M(M+D)/n$ were bounded on a subsequence, then $M\ge1$
would give $D=O(n)$. Hence $M\to\infty$ and $M+D=o(n)$ there.
Dividing (3) by $n$ gives
$\liminf (M+D)R/n\ge K/A$ for every fixed $K$. Thus
$(M+D)R/n\to\infty$, contradicting $R\le M$ and proving (4).

## First contact with a fixed escaping path

For completeness the sum of reciprocals of odd departures above
$X$ on a simple segment tends to zero uniformly as $X\to\infty$.
Indeed in $[2^a,2^{a+1})$ the first $a$ shortcut parities run
through all binary words once. Inputs agreeing modulo $2^j$ but
not $2^{j+1}$ have the same first $j$ parities and opposite next
ones by the affine formula. Thus only $O(2^{(1-c)a})$ inputs
have more than $3a/5$ odd steps in that window of time, for
some $c>0$ by the binomial tail. All other images after $a$
steps are at most $2\cdot3^{3a/5}+(3/2)^a$ by the same formula.
They are distinct along the segment after discarding its last
$a$ shortcut sites. A repeated even site before the last odd
site would repeat the next odd site. Since $3^{3/5}<2$,
division by $2^a$ and summation prove the assertion.

For the aligned paths in the example in the statement, every
incoming site before contact avoids any fixed finite set for
all sufficiently late first contacts. Indeed each member of
that set has at most one first contact index on the fixed path.
The fixed path itself eventually avoids the set. The two products
of $1+1/(3x)$ over remaining odd departures thus lie in $[1,Q]$
for any fixed $Q>1$ after omitting boundedly many initial aligned
dates and taking the contact index large enough. The paths are
simple since they have a common escaping tail. With equal numbers
of odd returns left, their ratio is a power of two times the
quotient of these products. At unequal dates that power differs
from one. The larger divided by the smaller is then at least
$2/Q$. Take $Q<2/(2-\epsilon)$ and apply (4) at $D=0$.
