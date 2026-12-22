---
name: theory/g2_divergence/L14058_sharp_scores_before_descent/_proof
desc: |
  Force an early deviation by comparing repeated parity blocks.
  Count blocks with few deviations to obtain a linear saving.
tags: []
sources: []
created: 2026-12-17T14:15:11Z
updated: 2026-12-17T14:15:11Z
---

# theory/g2_divergence/L14058_sharp_scores_before_descent/_proof

[[theory/g2_divergence/L14058_sharp_scores_before_descent/_index|..]]

***

## Dips and repetitions

Assume $x_i\ge n>1$ through $K$. Write
$$
 D_i=\prod_{\substack{0\le s<i\\x_s\ {\rm odd}}}
           \left(1+\frac1{3x_s}\right).
$$
Multiplication and addition of the one-step corrections give
$$
 a_ix_i=nD_i=n+\frac12\sum_{\substack{0\le s<i\\x_s\ {\rm odd}}}
                         a_{s+1}.                            \tag{4}
$$
In particular $a_i\le D_i\le e^{i/(3n)}$. A dip means $J_i<c_i$,
equivalently $a_i>1$.

Take a prefix ending at a dip or a segment between two equal
states. Write $\ell$ for its positive length and $r$ for its odd
count. The segment ends at or above its initial state, so $r\ge1$.
Its multiplier $3^r/2^\ell$ is below one. For a dip this follows
by definition. For a return the product of corrections is strictly
above one and cancels the multiplier. Apply
[[theory/g1_tower/L328_rhin87_effective_measure/_index|the uniform irrationality measure of L328]]
to $\ell/r$. The product formula on the segment gives
$$
 \frac{\ln 2}{360r^{13.3}}
 <\ell\ln2-r\ln3
 \le\sum_{\text{odd departures on the segment}}
            \ln(1+1/(3x_s))\le\frac{\ell}{3n}.
$$
Thus every dip date and every repetition distance satisfy
$$
 n<\frac{120}{\ln2}\ell^{14.3},\qquad \ell\gg n^{1/14.3}.     \tag{5}
$$

Also $\ell>5754$. By
[[theory/models_computation/pair_trace/L6003_first_dip_agreement_5754/_index|L6003]],
if the first dip occurs by 5754 then the start descends at that
dip. This excludes any prefix ending at a dip by that date.
For a return rotate the lap to start at its minimum, which is
above one. Its multiplier is unchanged. A lap of length at most
5754 would therefore descend below its minimum.

## Parity words

A length-$d$ parity word specifies exactly one class modulo $2^d$.
Indeed on a class fixing $s$ bits an increment of $2^s$ in the
start changes the date-$s$ endpoint by $3^{J_s}$. The two lifts
give opposite next bits, proving the assertion by induction.

There are at most $d+1$ length-$d$ blocks of ceiling increments.
Starting at $s$, their prefix sums are
$$
 c_{s+j}-c_s=\lceil j\alpha-u\rceil,\qquad
 u=c_s-s\alpha\in[0,1),\qquad 1\le j\le d .
$$
Each coordinate drops once as $u$ increases, taking its lower value
at the cut $\{j\alpha\}$. This also covers $s=0$.

## A fixed discount

Take $z=7/8$. Let $k$ be the first positive date through $K$ with
a dip or a repeated state, and put $k=\infty$ if absent. At every
earlier date $a_i\le b_i$. For finite $k$ we have $k>5754$ and
$n<k^{15}$ by (5) with $\ell\le k$, since $k^{.7}>120/\ln2$.
The starts $2,\dots,6$
descend at their first dip without repetition at dates $1,4,1,2,1$
respectively. Thus finite $k$ requires $n\ge7$.

Put $d=\lceil\log_2 n\rceil+2$ and $t=2d+1$. For finite $k$,
$$
 t\le30\log_2 k+7<k/2
$$
by comparison at $4096$ and monotonicity of the difference.
If $K<t$, the comparison is termwise and
$C-C_K(z)\ge z^tb_t>z^t/3$ since $1/3<b_i\le1$.

Suppose $K\ge t$, so $n\ge7$. If $J_i=c_i$ through $t$, (4) gives
$$
 n\le x_s<3(n+s/2)\le3(n+(n+2)/2)<5n\qquad(0\le s\le d+1).
$$
Here $d+1\le n+2$. The $d+2$ starts have diameter below $4n\le2^d$.
Their length-$d$ words fit since $t=2d+1$.
Two of them have equal length-$d$ words, hence agree modulo $2^d$.
This forces equal states before $k$, a contradiction.
Some $j\le t$ therefore has $J_j>c_j$, giving
$$
 z^j(b_j-a_j)\ge \tfrac23 z^jb_j>\tfrac29 z^t.
$$
For finite $k$, (4) gives $a_i\le(22/21)^i$. Even discarding
the entire ceiling sum from $k$ onward, the loss there is at most
$$
 \sum_{i=k}^K z^ia_i\le12(11/12)^k<z^{k/2}/9<z^t/9 .
$$
Indeed $(11/12)^2/z=121/126$ and
$(126/121)^{2877}\ge1+2877(5/121)>108$.
With $k=\infty$ there is no such loss. This proves (1) and
strictness unless the entire word is the ceiling word.

## The mean reciprocal height

Set $A=2/(3\ln3)$ and $u_i=n/x_i$. We prove uniformly for
$K\ge n^{.068}$, allowing repetitions, that
$$
 \sum_{i=0}^K u_i\le(A-.00512)(K+1) .                         \tag{6}
$$
Here and below $n$ is sufficiently large. Put
$\log_3(x_i/n)=h_i+r_i$ with $h_i\ge0$ integral and $0\le r_i<1$.
Write $p_i$ for the departure bit, $\beta=1-\alpha$ and
$e_i=p_i\log_3(1+1/(3x_i))\in[0,1/(3n\ln3)]$. Then
$$
 w_i=\lfloor r_i+\beta+e_i\rfloor,\qquad
 r_{i+1}=r_i+\beta+e_i-w_i,\qquad
 h_{i+1}=h_i+w_i+p_i-1 .
$$

Take $d=\lceil\log_2(3n)\rceil$. On any block of $d$ steps from
$s$ the cumulative sums of $w$ are the floors of
$r_s+j\beta+\sum_{s\le i<s+j}e_i$ for $1\le j\le d$. The
unperturbed vector takes at most $d+1$ values. The cut points
have circular separation $\gg d^{-13.3}$ by L328, applied to
$k/m$ where $m$ is a nearest integer to $k\alpha$, $1\le k\le d$.
Since $d/n=o(d^{-13.3})$, the perturbed cuts stay in their original
order, away from 0 and 1, even though their positions depend
on the block. Thus there are still at most $d+1$ records of $w$.

Uniformly in $s$, the phases $r_{s+1},\dots,r_{s+d}$ are
equidistributed up to $o(1)$ interval discrepancy. Indeed the
unperturbed irrational rotation has this property uniformly
in its initial phase by translation of intervals, and the
circular errors are $O(d/n)$. Thus $3^{-r_i}$ averages
$A+o(1)$ over every block. The same holds over all dates through
$K$ since $d=o(K)$. The ceiling quantities $b_i$ have the same
average by the unperturbed rotation.

## The cost of a positive run

At date $i$ put $D'_i=3^{-r_i}-u_i=(1-3^{-h_i})3^{-r_i}$.
Every positive height costs at least $2/9$. Consider a full
window $(s,s+d]$ with $h_s=0$. Each consecutive run of $l$
positive heights, including a run cut off at the right endpoint,
starts at a date $i$ with $w_{i-1}=p_{i-1}=1$, $h_i=1$ and
$r_i\le\beta+O(1/n)$. Its first cost is $(2/3)3^{-r_i}$.
Given $w$, its starting slot and its length, the run requires
at most $l-1$ further bits. Each step landing at height zero
has its bit determined by $w$ and the previous height.

For each record of $w$ choose one realizing block as a phase
representative if any exist. Any two realizing phases at the
start differ by $o(1)$ in ordinary distance. Indeed the largest
gap between the unperturbed cuts, including 0 and 1, is $o(1)$
by irrational rotation. If a cut lies strictly between the
two starts and more than $O(d/n)$ from the smaller one, the
corresponding floors differ. With the same cumulative floors,
all corresponding phases then differ by $o(1)$ uniformly.

Weight a word by $\exp(-7.5\sum_{i=s+1}^{s+d} D'_i)$, choosing
one realizing window per word. For each record of $w$ bound
the total weight by allowing an independent run choice at
every eligible slot, dropping disjointness and length limits.
A slot with representative phase $r$ can start a run only
if $r\le\beta+o(1)$. For a run of length at least two, the
phase after the next step is at most $2\beta+O(1/n)<1$ without
wrapping. Hence $w_i=0$ and $p_i=1$ to keep positive height.
This second date costs at least $(2/3)3^{-2\beta}-o(1)=8/27-o(1)$.
Each later date has two possible bits and costs at least $2/9$.
Thus the total weight of nonempty choices at the slot is at most
$$
 \exp(-5\cdot3^{-r}+o(1)) B,\qquad
 B=1+\frac{e^{-20/9}}{1-2e^{-5/3}} .
$$
Adjoining the empty choice and using $\ln(1+v)\le v$, the
logarithm of the total weight per step is bounded above by
$$
 B\int_0^\beta\exp(-5\cdot3^{-r})\,dr+o(1)
 \le B\frac{e^{-10/3}(1-e^{-k\beta})}{k}+o(1),
 \qquad k=(10/3)\ln3.
$$
Here $3^{-r}=(2/3)3^{\beta-r}\ge(2/3)(1+(\beta-r)\ln3)$.
The constant is below $.00855$ using $\beta<.37$,
$3.66<k<3.663$, $e^{-10/3}<.03568$, $e^{-3.663\cdot.37}>.257$,
$e^{-20/9}<.109$ and $1-2e^{-5/3}>.622$. These bounds follow
by summing twenty terms for each series. For $\ln2,\ln3$
use $2\operatorname{atanh} t$ at $t=1/3,1/2$ respectively,
with remainder at most $2t^{41}/(41(1-t^2))$.
For $e^x$ at the positive arguments used here the remainder
is at most $x^{20}/(20!(1-x/21))$.

Consequently the number of words with total cost at most
$.00513d$ is at most
$$
 (d+1)\exp((.038475+.00855+o(1))d)=o(n^{.068}/d)
$$
since $.047025<.068\ln2$. Each fixes $x_s$ as $x_s<3n\le2^d$.
By (5) each such value occurs $O(1+K n^{-1/14.3})$ times.
Thus even the union of all these windows covers $o(K)$ dates.

Partition the dates greedily. At the first unused date $s$ take
the singleton if $h_s>0$, paying at least $2/9$. Otherwise take
all $d+1$ dates $[s,s+d]$ and continue at $s+d+1$, discarding
a final incomplete block. Except on $o(K)$ dates the cost per
date in these blocks averages at least $.00513d/(d+1)$.
This gives mean cost at least $.00513-o(1)$. Subtracting from
the phase average proves (6).

## Distinct inputs or a short interval

For $K<n^{.068}$, (5) excludes dips since $.068<1/14.3$.
Thus (2) holds termwise, with equality only for the ceiling word.
For larger $K$ in (2) we first show $\ln D_K\le1/1500$.
This follows at once for $K\le n/500$. Suppose instead that the
$K$ inputs are distinct. In $[2^m,2^{m+1})$ count inputs $x_s$
with $s+m<K$, leaving at most $m$ other positions in this octave.
The number with at least $.6m$ odd departures in the next $m$
steps is at most $2^{mH_2(.6)}$ by parity lifting and the binomial
tail bound, where $H_2$ denotes binary entropy. Each other input
has
$$
 x_{s+m}\le 2\cdot3^{.6m}+(3/2)^m .
$$
Indeed the additive terms are bounded by
$\tfrac12\sum_{j<m}(3/2)^j$. These images are distinct since
$s+m<K$. As $H_2(.6)<.972$ and $.6\log_2 3<.972$, the octave
contains $O(2^{.972m})$ inputs. Summing their reciprocal costs
over $m\ge\lfloor\log_2 n\rfloor$ gives $\ln D_K=O(n^{-.028})$.

Now $a_i=u_iD_i$. Write $c=A-.00512$. By (6) the average
of $a_i$ is at most $ce^{1/1500}<A-.004$. The ceiling average
is $A+o(1)$, proving (2).

## A discount tending to one

The exact step gives
$$
 u_{i+1}-u_i\le u_i-\tfrac43 p_i u_i,\qquad
 \ln D_i\le\frac1{3n}\sum_{j<i}p_j u_j
 \le\frac{1+\sum_{j<i}u_j}{4n}.
$$
By (6) and the trivial early bounds, every prefix of $i$ terms
has sum at most $ci+O(n^{.068})$. Hence
$D_i\le(1+o(1))\exp(ci/(4n))$ uniformly in $i$.

Set $z_*=1-18/n$ and $v=z_*e^{c/(4n)}<1$. For $K>n/500$,
summation by parts gives
$$
 Z_K(z_*)\le(1+o(1))\left(c\sum_{i=0}^K v^i+O(n^{.068})\right),
 \qquad C_K(z_*)=(A+o(1))\sum_{i=0}^K z_*^i.
$$
For the second comparison use the uniform ceiling average
on prefixes longer than $n^{.068}$ and bound the shorter
prefix errors by $O(n^{.068})$. Both geometric sums are
comparable to $n$. Their ratio is bounded above by
$(1-z_*)/(1-v)$ since $v\ge z_*$. Thus the coefficient for
the first sum relative to $\sum z_*^i$ is at most
$18c/(18-c/4)+o(1)<A$ eventually, since $Ac<72\cdot.00512$
by $A<.607$ and $c<.602$. The comparison at $z_*$ is strict.

Through $n/500$ all undiscounted prefix comparisons hold, so
summation by parts gives the comparison at $z_*$ as well,
strict if the word differs. A second summation by parts with
weights $(z/z_*)^i$ proves (3) with the same equality condition.

## A longer time scale

Set $c_*=A-.0185$. For distinct inputs the multiplicity bound
in the run count is one. Otherwise every return between inputs
lies on a cycle of minimum at least $n$. The number of odd
elements on it is $\gg n^{6/31}$ by
[[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505(b)]].
Thus each value occurs $O(1+K n^{-6/31})$ times.

Repeat the count with $11/2$ in place of $7.5$. Each run entry
contributes the weight $\exp(-(11/3)3^{-r}+o(1))$. The forced
second landing contributes at most $e^{-44/27}+o(1)$. The cost
exponent per step is now at most the following constant up to
$o(1)$, where $k=(22/9)\ln3$.
$$
 \left(1+\frac{e^{-44/27}}{1-2e^{-11/9}}\right)
 \frac{e^{-22/9}(1-e^{-k\beta})}{k}
 <(1+.197/.41)\frac{.087\cdot.631}{2.68}<.0304.
$$
Here $2.68<k<2.69$ and $\beta<.37$. The same series estimates
as above give the displayed inequalities. Since
$5.5\cdot.0186+.0304=.1327<.192\ln2$, the words of loss at most
$.0186d$ number $o(n^{.192}/d)$. For $K\ge n^{.192}$ these
windows cover $o(K)$ dates since $.192<6/31$. The disjoint
partition then gives mean $u_i$ at most $c_*$.

Keep (2) for $K\le n/500$. For longer paths the argument for (3)
uses $c_*$, prefix error $O(n^{.192})$ and discount $1-5/n$.
It applies since $Ac_*<20\cdot.0185$, so $5c_* /(5-c_* /4)<A$.
Summation by parts again covers the smaller discounts.

On a cycle starting at its minimum, use $K=tP-1$ for a large
integer $t$ to obtain the same mean bound for one lap. Summing
the reciprocal step inequality around it gives
$\sum_{i<P}p_i u_i\le(3/4)\sum_{i<P}u_i$. Since $x_P=n$ and
there is at least one odd departure,
$$
 n\big(\ln2-(J/P)\ln3\big)
 =\frac nP\ln D_P
 <\frac1{3P}\sum_{i<P}p_i u_i\le c_*/4.
$$

## Attainment and crossing

At every finite horizon parity lifting gives arbitrarily large
starts with the ceiling word. For each $i>0$ through that horizon
$3^{c_i}>2^i$, so these starts stay strictly above their initial
value at positive dates. They attain $C_K(z)$, proving sharpness
and the supremum claim.

Here is an integer check of the value at $z=7/8$. Take $c_i$ to be
the least $j$ with $3^j\ge2^i$. Then $c_{419}=265$. Put
$$
 M=\sum_{i=0}^{419}7^i4^{419-i}3^{265-c_i},\qquad D=4^{419}3^{265}.
$$
The sum through 419 is $M/D$ and the tail is at most $8(7/8)^{420}$.
Integer division gives
$$
 \left\lfloor\frac{10^{18}M}{D}\right\rfloor
 =\left\lfloor\frac{10^{18}(8^{420}M+8\cdot7^{420}D)}{8^{420}D}\right\rfloor
 =5280185747725301688.
$$
In particular $C<5.281$.

By (1) each of the three crossings forces a smaller positive
value by the crossing date. If every start above one crosses,
strong induction gives convergence. Conversely, after entry to
the ordinary cycle each summand two dates later is $49/48$ times
the earlier summand. Hence all three crossings occur.
