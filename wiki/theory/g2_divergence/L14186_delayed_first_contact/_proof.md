---
name: theory/g2_divergence/L14186_delayed_first_contact/_proof
desc: |
  Insert zeros to count short arrivals. Match high digits
  across a change of bias to force a drop after the chosen
  endpoint. Pass to least ancestors over all visiting times
  while retaining both clock bounds.
tags: []
sources: []
created: 2026-12-22T21:33:38Z
updated: 2026-12-22T21:33:38Z
---

***

For [[theory/g2_divergence/L14186_delayed_first_contact/_index|L14186]]
use the notation of the statement. We take the upper bound for
absence of descent from
[[theory/models_computation/tao_power_rate/L14143_stopping_exponent_through_the_extended_deadline/_index|L14143]]
and the indicated lemmas of *Stopping times and continuation rates*
in `paper/parts/p03_long_parity_words/stopping_times_rates.tex`.
In particular we assume the finite-place rational Subspace Theorem
at $\infty,2,3$ used there for separation. Write $\log=\log_2$,
$\theta=\log 3$, $p=1/\theta$ and $I=1-H_2(p)$.

Let $J_i(x)$ count odd departures among $x,\ldots,T^{i-1}x$.
A word of $N$ departure bits specifies one residue modulo $2^N$.
Indeed, adding $2^j$ preserves the first $j$ bits and adds the odd
number $3^{J_j}$ to the state at $j$, separating the next two lifts.
A first descent at time $i$ is already a contact, taking the smaller
visitor at time zero. Hence the upper bound in (1) follows from
L14143 at $\lfloor a\log X\rfloor$.

We first reduce the lower bounds to two estimates on words. We then
prove both estimates, keeping the internal string of prescribed zeros
in the upper estimate and a final section of fair bits in the lower one.

## An arrival with fewer odd departures

Put $G_i(x)=3^{J_i(x)}2^{-i}$ and
$$
 F_i(x)=T^ix/G_i(x)
       =x\prod_{\substack{j<i\\T^jx\ \mathrm{odd}}}
                       \left(1+\frac1{3T^jx}\right).
$$
Consider $2^m\le x<2^{m+1}$, $m<n\le2m$, and an initial string of
$q$ ones, where $q$ and $m-q$ are both of order $m$. Require
$$
 \theta J_i(x)-i=(\theta-1)q+o(m)
                  \qquad(q\le i\le n) .                         \tag{3}
$$
The error is uniform over the dates and selected starts. Thus
$T^ix>x$ for $1\le i\le n$. Write $Y=T^n x$.

Given any visit to $Y$ from below $x$, start the visitor again at
its last $w<x$ before arrival. Denote its remaining duration by $t$.
Its next value is at least $x$, so $w$ is odd and $w\ge(2x-1)/3$.
Neither the shortcut duration nor the number of odd departures
increases in this restart. We will discard $x$ if any such visit
passes at least one of the tests
$$
 t\le n-\theta q-1,\qquad J_t(w)\le J_n(x)-q .                  \tag{4}
$$
Either inequality gives $t=O(m)$. For the second, use $Y>w$ and
$Y/w\le2^{2J_t(w)-t}$. At every prefix of each path the product
above then gives $F_i(x)=x+O(m)$ or $F_i(w)=w+O(m)$, respectively.

Set $d=n-t$, $b=J_n(x)-J_t(w)$. Equality at $Y$ gives
$$
 \lambda=3^b2^{-d}=F_t(w)/F_n(x)
       \in[1/2,1+O(m2^{-m})].
$$
Thus $d\le\theta b+1$, and either test in (4) implies $b\ge q$.
Let $i$ be the first date with $J_i(x)=b$. Then $i\ge q$.
Since $G_i(x)=2^\Delta\lambda$ for $\Delta=d-i$ and $\log\lambda=O(1)$,
(3) gives
$$
 \Delta=(\theta-1)q+o(m)>0,\qquad
 P=T^ix-2^\Delta w=2^\Delta(\lambda F_i(x)-w)=O(m2^\Delta).
$$
Indeed $\lambda F_i(x)-w=\lambda(F_i(x)-F_n(x))+F_t(w)-w$,
and both differences are $O(m)$.

Translate the input to
$$
 x'=x-2^i3^{-b}P\pmod{2^n}.
$$
This preserves the first $i$ departures. At date $i$ the new state
is congruent to $T^ix-P=2^\Delta w$ modulo $2^{n-i}$. Its remaining
bits are $\Delta$ zeros followed by the $t$ bits of $w$. The full
word still has $J_n(x)$ ones. For example $T^{17}(511)=692=T(461)$
gives $(b,i,\Delta,P)=(10,11,5,10)$ and $x'=12799\bmod 2^{17}$
with word $11111111101\,00000\,1$. This illustrates only the
insertion identity.

Fixing $i,b,t,P$ gives an injection from the starting interval into
a translated interval of $2^m$ residues modulo $2^n$. Prescribe the
first $q$ ones and the $\Delta$ inserted zeros. The two free intervals
have lengths $i-q$ and $t$. Their combined length $M$, number of
ones $k$ and score $Z$ satisfy
$$
 M=n-q-\Delta,\qquad k=J_n(x)-q,\qquad
 Z=\theta k-M=\Delta+o(m).                                      \tag{5}
$$
For each choice of indices there are $O(m2^\Delta)$ possible integer
shifts $P$. The indices and total counts have only polynomially many
choices. Thus it suffices to add $\Delta+o(m)$ to the largest binary
log count for a translated interval.

## Two estimates used below

Put
$$
 h=\frac{28}{87},\quad \chi=\log_3\frac p{1-p},\quad
 \mathcal A(v)=\frac1{2\cosh(v\ln3)},\quad
 A=\mathcal A(\chi)=\frac{p(1-p)}{p^2+(1-p)^2}.
$$

**Upper estimate.** In a word of length $m<n\le2m$, prescribe all
bits outside at most two free intervals of total length $M\asymp m$.
Prescribe the total $k$ of ones in the free intervals. Let $C$ count
words whose starting residue lies in any given interval of $2^m$
consecutive residues modulo $2^n$. Put $Z=\theta k-M$ and $L=n-m$.
For sufficiently small fixed $\rho>0$ we use
$$
\begin{aligned}
 \log C&\le M-L-.0491M-.28Z+o(m)
       &&(L\le.384M,\ Z\ge0),\\
 \log C&\le(1-I)M-L-\chi Z+O(\rho^2m)+o_\rho(m)
       &&(L\le hM+O(\rho m),\ |Z|=O(\rho m)).
\end{aligned}                                                     \tag{6}
$$
The bounds are uniform for fixed comparison constants in the
hypotheses. In the second line the constant for $O(\rho^2m)$
is independent of sufficiently small $\rho$ once these comparison
constants are fixed. Use $\log 0=-\infty$ for an empty count.

**Lower estimate.** With $q,n$ as in (3), take $n-m$ and $r$ of
order $m$ and $n+r\le2m$. Suppose both inequalities
$$
 A(n-q)>n-m,\qquad A(n-q)+r/2>n+r-m                             \tag{7}
$$
hold with a fixed positive multiple of $m$ to spare. In
$[2^m,2^{m+1})$ there are at least $2^{E-o(m)}$ starts having the
initial $q$ ones, (3), and $J_{n+j}-J_n=j/2+o(m)$ uniformly on
$0\le j\le r$, where
$$
 E=m-q-I(n-q).                                                  \tag{8}
$$

## Passing to least ancestors

In both applications there is a cutoff $H<2^m$ with $T^rY<H$.
Remove all starts with a visitor passing either test (4).
For a remaining endpoint $Y$, **every** path from below $x$ to $Y$
has duration greater than $n-\theta q-1$ and odd count greater than
$J_n(x)-q$. Indeed both inequalities hold after the restart. The
original $n$-step path from $x$ also exceeds those thresholds.

There are only $O(m^2)$ original $x$ for each $Y$. At fixed $Y,J_n$,
the value $F_n(x)$ is fixed and differs from $x$ by $O(m)$.
Next remove every $Y$ reached from below $H$, at any time. On such
a path take its last $w'<H$ before reaching $Y$. All intermediate
sites are at least $H$, and the duration from $w'$ exceeds
$n-\theta q-1$ since $w'<x$. Consequently L14143 bounds the number
of possible $w'$ by
$$
 H^{1-a'I+o(1)}
 \quad\text{if}\quad
 1\le a'\le87/59,\qquad a'\log H\le n-\theta q-1.                \tag{9}
$$
Use the no-descent estimate at $\lfloor a'\log H\rfloor$.
Each $w'$ accounts for at most $r+1$ endpoints. All occur before its
first positive-time return below $H$, and the first one encountered
forces such a return within $r$ more steps.

For each surviving $Y$ choose the least positive integer $y$ with
$T^s y=Y$ for some $s\ge0$. Then $H\le y\le x<Y$ and $y$ is odd,
since an even $y$ has the smaller ancestor $y/2$ of $Y$. Use the
original visit if $y=x$, and otherwise any visit from $y$. Both
clock bounds hold. No smaller source can visit any site of this path
through date $s$ since it could continue to $Y$. In particular the
$J_s(y)$ odd departures protect $S^j y$ for $0\le j<J_s(y)$ even
when $Y$ is even. Every such $y$ drops below $H$ within $r$ steps
of its visit. No drop below $H$ can precede any surviving endpoint
on its orbit, since the site of the drop would itself be a smaller
ancestor below $H$. Thus all these endpoints occur between the first
one and the ensuing drop, giving at most $r+1$ per $y$.

## The count in (1)

Let $m=\lfloor\log X\rfloor-1$, $t_0=\lfloor a\log X\rfloor$.
For small fixed $\rho>0$ take
$$
 q=\lfloor\rho m\rfloor,\qquad n=t_0+2q,\qquad r=16q,\qquad H=2^{m-2q}.
$$
The original interval lies below $X$. Since $1-1/a\le h<A$, both
margins in (7) are linear for small enough $\rho$, including at
$a=87/59$. During the last $r$ steps the states are at least
$2^{m-r}$, so the added logarithmic correction is $o(1)$.
With (3) at $n$ and the final odd count from (8),
$$
 \log T^rY\le m+(\theta-1)q-(1-\theta/2)r+o_\rho(m).
$$
This gives the required drop since $16(1-\theta/2)>1+\theta$.

Here $n=am+O(\rho m)$ and $M=n-O(\rho m)$ by (5), so
$L\le hM+O(\rho m)$ and $Z=\Delta+o_\rho(m)$. By the second
line of (6), including translations, the log count removed
by (4) is at most
$$
 \Delta+(1-I)M-L-\chi Z+O(\rho^2m)+o_\rho(m)
 =E-(\chi-I)\Delta+O(\rho^2m)+o_\rho(m).
$$
This is below $E$ by a positive multiple of $m$ since $\chi-I>.43$
and $\Delta=(\theta-1)q+o_\rho(m)$. Choose $\rho$ sufficiently
small before sending $m$ to infinity. Also $n-\theta q-1\ge t_0$
eventually, so (9) applies with $a'=a$. Its log bound
$(1-aI)(m-2q)+o_\rho(m)$ is strictly below
$E=m-It_0-(1+I)q$ by a linear margin since $2(1-aI)>1+I$.

The polynomial multiplicities therefore leave at least
$2^{E-o_\rho(m)}$ least ancestors with $B(y)>t_0$. Since $B(y)$
is integral or infinite this is the desired strict deadline.
Divide the log count by $\log X$, take the lower limit, then let
$\rho\downarrow0$. This proves (1).

## The longer delay in (2)

Take $q=\lfloor.013m\rfloor$, $n=\lfloor1.607m\rfloor$,
$r=\lfloor.16m\rfloor$ and $H=2^{.977m}$. The smaller margin in (7)
exceeds $.007m$ eventually. The same estimate for $\log T^rY$
gives an upper bound of $.974402m+o(m)$, below $\log H$.

Write $\delta=.013(\theta-1)$ and $f=1.607-.013\theta$.
Then $M/m=f+o(1)$, $\Delta/m=\delta+o(1)$ and $L/M<.383$
eventually. The three limiting coefficients to compare are
$$
\begin{aligned}
 E/m&=1-.013-1.594I+o(1),&
 1-.013-1.594I&>.90722911,\\
 (\Delta+M-L-.0491M-.28Z)/m
     &=1-.013-.0491f-.28\delta+o(1),&
 1-.013-.0491f-.28\delta&<.90697872,\\
 (\log H)(1-87I/59)/m&=.977(1-87I/59),&
 .977(1-87I/59)&<.90490288 .
\end{aligned}
$$
The middle line uses the first estimate in (6) with the shifts
included. The last uses (9) with $a'=87/59$, permissible since
$.977\cdot87/59<1.586$. The clock thresholds divided by $m$ tend
to $f>1.58639548$ and $1.594/\theta>1.00570202$. Thus both
subtractions leave at least $2^{.907m}$ distinct least ancestors
for large $m$, with the two strict clock margins needed in (2).

## Inputs for the two word estimates

Here and below all norms of masses use counting measure. We give
the forms of the chapter's lemmas used to prove (6) and (8).

For a block $[s,s+d)$ with $j$ ones at local positions
$i_1<\cdots<i_j$ numbered from zero, put
$$
 P_w=\sum_{a=1}^j2^{i_a}3^{j-a},\qquad c_w=-2^s3^{-J_{s+d}} .
$$
The block contributes $c_wP_w$ to the starting residue modulo $2^N$
for a word of length $N$. Indeed, iteration gives the sum of
$-2^i3^{-J_{i+1}}$ over one positions in the full word. Fixing all
block counts fixes all coefficients. The maximum deviation $D_w$
of the local prefix counts from their chord of slope $j/d$ gives
$$
 P_w<(d+1)2^{\theta D_w}\max(2^d,3^j),\qquad P_w<3^d .
$$
The first bound follows from $a\ge i_a j/d-D_w$, as in
`lem_rate_blocks`. Moving the ones as far right as possible gives
the second since $2^{d-j}(3^j-2^j)<3^d$.

Take the product weights of independent bits of bias $\alpha$ on
one block. Restrict to the fixed count and any local conditions,
without normalizing. For its resulting numerator measure $\mu$,
`lem_rate_block_laws` and `lem_hypercontractive_digits` give
$$
 \|g*(\mu\bmod D)\|_2\ll D^{-a_0}\|g\|_\nu,\qquad
 a_0=1/\nu-1/2,                                                   \tag{10}
$$
on $\mathbb Z/D\mathbb Z$ for nonnegative $g$. For $D=2^d$ and
$3/8\le\alpha\le p$, use $\nu=1+(2\alpha-1)^2$. For $D=3^j$
and $\alpha=p$, use $\nu=174/143$ so $a_0=h$. In fact modulo $2^d$
the numerator is $-3^j$ times the initial residue of the block.
After dropping restrictions with this multiplier fixed, each bit
conditional on the lower bits has probabilities $\alpha,1-\alpha$
in either order. Modulo $3^j$, reading the word backwards gives
$P_w=2^d\sum_{a=1}^j3^{a-1}2^{-s_a}$ where $s_a$ counts letters
through the $a$th one from the right. Independent geometric gaps
of masses $p(1-p)^{g-1}$ dominate these weights because the last
zeros in the reversed word need no charge. The chapter bounds
convolution by the dominating laws in uniform probability norms.
Passing to counting norms gives the power of $D$ in (10).

For a bounded number of coefficients $\pm2^{s_i}3^{-b_i}$,
take $0\le s_1\le\cdots\le s_{l+1}=N=O(m)$ and
$0=b_0\le b_1\le\cdots\le b_l=O(m)$. The chapter's
`lem_rate_separation` gives circular distance greater than $2^m$
modulo $2^N$ for sums at distinct tuples of arguments in translated
integer intervals of lengths $H_i\ge2$ if, for fixed $\tau>0$,
$$
 \log H_i\le\min(s_{i+1}-s_i,\theta(b_i-b_{i-1}))-\tau m,\qquad
 \sum_i\log H_i\le N-m-\tau m .                                \tag{11}
$$
This holds for all sufficiently large $m$. The number of blocks is
fixed before this limit. We use the distance to the next selected
start, which can be larger than the length of the current block.

## Replacing a numerator by a longer uniform interval

Let $U_F$ be uniform on $[0,F)\cap\mathbb Z$, with $F$ a power of
two covering the support of $\mu$. Suppose the additive order of
$c_w$ modulo $2^N$ is at least $F$. Denote pushforward under
multiplication by $c_w$ by $c_w\mu$. For any nonnegative mass $g$
on the ambient group, (10) implies
$$
 \|g*(c_w\mu)\|_2\ll
 (F/D)^{a_0}\|g\|_2^{1-2a_0}
           \|g*(c_wU_F)\|_2^{2a_0}.                            \tag{12}
$$
In particular the uniform term has length $F$ even for $F>D$.

On each coset of the subgroup generated by $c_w$ split $g$ into
pieces $g_j$ of length $F$ in coefficient order. The order is a
power of two, hence divisible by $F$. Unwrap a piece to the integers.
Reduce its argument modulo $D$, taking the two-norm on each fiber
to form a function $G_j$ on $\mathbb Z/D\mathbb Z$. For every integer
shift, translation acts isometrically between the corresponding
fibers. The triangle inequality in each output fiber therefore bounds
the two-norm of the unwrapped convolution by
$\|G_j*(\mu\bmod D)\|_2$. In detail, for output residue $v$ the
fiber norm is at most $\sum_a\mu(a)G_j(v-a)$, and the squares of
the fiber norms sum to the full squared norm. The argument works
even if $D$ does not divide the ambient order. Since
$\|G_j\|_2=\|g_j\|_2$ and
$\|G_j\|_1\le\|g_j\|_1$, interpolation in (10) gives the upper bound
$$
 O\left(D^{-a_0}\|g_j\|_2^{1-2a_0}\|g_j\|_1^{2a_0}\right).
$$
Each output occupies at most $2F$ consecutive positions starting
at its piece boundary. Thus there are at most two representatives
per position when wrapping a piece and at most two overlapping
pieces there. Squaring and summing costs only an absolute factor.
Positivity and the support bound give
$$
 \sum_j\|g_j\|_1^2\le2F\sum_j\|g_j*(c_wU_F)\|_2^2
       \le2F\|g*(c_wU_F)\|_2^2 .
$$
Hölder on the sum of squares proves (12), with the zero exponent
omitted when $2a_0=1$.

## From blocks to a count in a translated interval

Use `lem_rate_partition` on each of the two free intervals.
For fixed small $\epsilon>0$, it gives a bounded number of pieces
of lengths at most $\epsilon m$ with total chord deviation at most
$O(\epsilon m)$. Indeed the lemma permits an arbitrarily large
fixed lower bound on the number of nearly equal pieces. An interval
below its fixed length threshold can be left out of all estimates
at bounded cost. Divide each piece into $2l$ nearly equal blocks,
where $l$ is a large fixed integer. Freeze the partitions, counts
and ceilings of deviations. The number of lists is polynomial in
$m$ for fixed parameters. Enlarge to separate within-block bounds
at the fixed counts. For piece slope $t$ in ones per letter, the
sum over blocks of $|j-td|+D_w$ is $O(l\epsilon m)+O_{\epsilon,l}(1)$
across the word. Each subinterval count differs from its parent
chord increment by at most twice the parent deviation, and comparing
the two chords gives the same order for the local deviation.

Alternate the blocks of each piece between two groups. Omit the first
two and last two blocks of each piece from the estimates. Their bits
may be fixed and averaged back at their original weights. Their
total length costs $O(m/l)+O_{\epsilon,l}(1)$ in the log estimates.
Blocks of bounded length can be omitted at bounded extra cost.
For a piece put $u=\theta t-1$. For each estimated block take $F$
by rounding the smaller of the two numerator bounds up to a power
of two, using the fixed deviation ceiling throughout the block law.
Then
$$
 \log F=d\max(1,1+u)+O\bigl(|j-td|+D_w+\log(d+1)\bigr).
$$
The order $2^{N-s}$ suffices since $F\le2^{\lceil\theta d\rceil}$
and the last two omitted blocks give $N-s\ge3d-2$.

Consider any sublist of one group. For a selected block $i$ of
length $d$, let $d_-,d_+$ be the lengths immediately before and
after it in its piece. Write $j_-$ for the count in the former.
Use $s_i$ for its start and $b_i=J_{s_i+d}$ in (11).
Alternation and the omissions give
$$
 s_{i+1}-s_i\ge d+d_+,\qquad b_i-b_{i-1}\ge j+j_- .
$$
Both neighboring lengths are at least $d-1$. These inequalities
hold at the first and last selected blocks and across a restart
of alternation. In particular they use no ones from a prescribed
string between pieces. Thus the two allowances are at least $2d$
and $2(1+u)d$ up to rounding and count errors, each charged at
most twice in the group. Up to these errors, the log width we
can retain before subtracting margins is at least
$$
 W=d\min\bigl(\max(1,1+u),2,2(1+u)\bigr).                        \tag{13}
$$
The actual allowances can be larger. Cap the width at the minimum
of $W$, $\log F$ and the two actual allowances in the full group.
Deleting blocks only increases the allowances.

To see the resulting norm estimate, set $L=N-m$ and divide the
group sums modulo $2^N$ into consecutive cells of width $2^m$.
For a group measure $\nu_g$ write $V_g$ for its cell mass vector.
Convolving the part in one cell with $U_{2^m}$ leaves it supported
on at most $2^{m+1}$ points. By positivity,
$$
 \|V_g\|_2\le2^{(m+1)/2}\|\nu_g*U_{2^m}\|_2 .
$$
Iterate (12) in the logarithm on this smoothed norm. Besides the
sum of the costs $a_0\log(F/D)+O(1)$, the result is the expected
log norm with each block independently replaced by $c_wU_F$ with
probability $2a_0$, otherwise deleted. Indeed the two logarithms on
the right of (12) have weights $2a_0$ and $1-2a_0$.

For retained blocks reduce the available log widths by $\tau m$,
round down to nonnegative integers and split each uniform into a
mixture on translates of intervals of these dyadic lengths. Ignore
singletons. Stop before the total first exceeds $L-\tau m$, taking
none if the threshold is negative. At any fixed translates, (11)
separates the selected tuples. If the total retained log width is
$s'$, the translates of $[0,2^m)$ are disjoint and the squared norm
after smoothing is $2^{-m-s'}$ before averaging or adding remaining
independent terms. These operations can only decrease the norm.

Write $a_i,W_i$ for the exponent $a_0$ and width $W$ of block $i$.
The expected retained width for group $g$ is at least
$\min(L,\sum_{i\in g}2a_i W_i)$ up to the errors above, the margins,
and $O(\sqrt\epsilon m)$.
Indeed before the total cap the standard deviation is
$O((\sum d^2)^{1/2})=O(\sqrt\epsilon m)$ by independence. Capping
is 1-Lipschitz and the last block costs at most the same order.
The estimate follows also for $L<\tau m$ by paying the margin.
Consequently, up to those errors and a bounded cost per block,
$$
 \log\|V_g\|_2\le \sum_{i\in g}a_i\log(F_i/D_i)
                  -\tfrac12\min\left(L,\sum_{i\in g}2a_iW_i\right).
$$
Here $F_i,D_i$ denote the cover length and digit modulus in (12).

For each piece use one of the following comparisons, or a convex
mixture implemented by rounding numbers of consecutive block pairs,
one block in each group. Write
$\sigma$ for the saving per free letter relative to fair mass after
the costs, and $\omega$ for expected width in **each** group per
free letter before the cap.
$$
\begin{array}{c|c|c|c}
 u&\text{law and bias}&\sigma&\omega\\ \hline
 u<-.5 & 2,\ 3/8 &
  \log(5/4)+t\log(3/5)&(15/17)(1+u)\\
 -.5\le u\le0 & 2,\ 3^v/(1+3^v) &
  1-\log(1+3^v)+v(1+u)& \mathcal A(v)\\
 u>0 & 2,\ p & I+(\chi-A)u&A(1+u)\\
 u>0 & 3,\ p & I+\chi u&h(1+u)
\end{array}                                                       \tag{14}
$$
Here $0\le v\le\chi$ and the first number in the law column denotes
the base. For a block of $j$ ones, the ratio of its mass at bias
$\alpha$ to its fair mass is $2^d\alpha^j(1-\alpha)^{d-j}$.
Thus the bound on fair mass saves
$1+t\log\alpha+(1-t)\log(1-\alpha)$ per letter up to the count
errors. At bias $p$ this is $I+\chi u$, and the binary $a_0$
in (10) at bias $3^v/(1+3^v)$ is $\mathcal A(v)$.
For the third row the extra $\log(F/D)$ is $ud$ up to the same
errors and costs $Au$ per letter across both groups. In the other
rows $\log(F/D)$ is absorbed in the errors. Formula (13), the
retention probability $2a_0$ and the equal split give the widths.

Translate the target to cell zero by shifting one group, including
all fixed contributions in that shift. The low digits give at most
two possible carries. For either carry each cell label has only
one partner. Cauchy-Schwarz therefore bounds the mass by twice
the product of the cell norms. Write bars for piece-length averages.
The change of weights and both replacement costs together give
$-M\bar\sigma$ in the log mass. The two norm gains together give
$-\min(L,M\bar\omega)$, up to the stated errors.
Multiplying fair mass by $2^M$ gives for each list, now with $N=n$,
$$
 \log C_{\rm list}\le
 M-L-M\min\{\bar\sigma,\bar\sigma+\bar\omega-L/M\}+o(m).           \tag{15}
$$
Each planar mixture of $(\sigma,\omega)$ needs at most three
choices. For four or more, vary their weights along an affine
dependence until one vanishes. Thus rounding the proportions of
block pairs costs $O(m/l)$ in total, even for the continuous bias
choices.
The combined losses besides the margins are
$O((1/l+l\epsilon+\sqrt\epsilon)m)+o_{\epsilon,l}(m)$.
Take $l$ large, then $\epsilon$ small, then $\tau$ small against
the now bounded number of blocks, all before taking $m$ large.
The polynomial cost of the lists is negligible. These choices
give arbitrarily small normalized error.

## Choosing the mixtures

For the first bound in (6) let $b_*=.384$ and $c_*=.0491$.
For $0\le z\le1$ choose $v=v(z)$ by linear interpolation through
$$
\begin{array}{c|rrrrrrrrr}
 z&0&.01&.02&.025&.03&.04&.06&.1&1\\
 v&.45&.414&.3864&.3753&.3655&.3487&.322&.28&.28
\end{array}
$$
For each piece some applicable row satisfies
$$
 \sigma+z(\omega-b_*)\ge c_*+vu.                               \tag{16}
$$
For the first row it suffices to take $v=.28$ and check the two
endpoints of $-1\le u\le-.5$ at $z=0,1$. In the second row the
residual is
$$
 U(z)=1-\log(1+3^v)+v+z(\mathcal A(v)-b_*)-c_* .
$$
On a grid interval $[x,y]$ put $s=-v'\ge0$. Then
$U''\le-.40s^2+1.207s v(x)$. In fact on $[.28,.45]$ one has
$\theta(\ln3)3^v/(1+3^v)^2>.40$, $\mathcal A''(v)\le0$ since
$2\tanh^2(v\ln3)<1$, and $-2\mathcal A'(v)\le v(\ln3)^2<1.207v$.
Subtract the positive part of this upper bound for $U''$ times
$(y-x)^2/8$ from the smaller endpoint value to bound $U$ from below.

For $u>0$ the binary residual is positive at zero and the ternary
one is increasing. The binary line dominates up to the crossing
$u=(A-h)z/(A-(A-h)z)$, followed by the ternary line.
At the crossing the residual times the positive denominator is
$$
 Q(z)=(I-c_*+(h-b_*)z)(A-(A-h)z)
                  +(\chi+hz-v)(A-h)z.
$$
The leading coefficient on $[x,y]$ is $(A-h)(b_*+s)>0$.
Check the vertex clipped to this interval. The following lower
bounds in millionths suffice in the displayed interval order.
$$
\begin{array}{c|rrrrrrrr}
 U&500&300&240&200&200&200&430&1300\\
 Q&220&110&75&50&25&20&70&490
\end{array}
$$
For the finite replay, put $R=p/(1-p)$, so
$I=1+\chi-\log(1+R)$ and $A=R/(1+R^2)$. At fixed $z$ the
quadratic test is increasing in $I,\chi$ and affine in $A$.
Use lower bounds for the first two and both endpoints for $A$.
For $1\le x\le3$ truncate $\ln x=2\sum_{j\ge0}t^{2j+1}/(2j+1)$
at 30 terms with $t=(x-1)/(x+1)$ and tail at most
$2t^{61}/(61(1-t^2))$. For $0\le v\ln3\le1/2$ use 20 terms of
the exponential with tail at most twice the first omitted term.

The attainable pairs $(\bar\sigma,\bar\sigma+\bar\omega-b_*)$
under piecewise mixtures form a compact convex set. If it misses
the closed quadrant with both coordinates at least
$c_*+.28Z/M$, strict separation gives nonnegative weights, which
normalize to $1-z,z$. But averaging (16) with this $z$ gives
at least $c_*+vZ/M\ge c_*+.28Z/M$, a contradiction.
Equation (15) proves the first bound in (6).

For the second put $D_+=(L/M-h)_+=O(\rho)$ and
$\sigma_0=I+\chi u$. For $u\le0$ take $v=\chi$ where relevant.
Then $\sigma-\sigma_0\ge0$ and
$\sigma-\sigma_0+\omega\ge h+.10$ by the first row's endpoint
tests and $A>h+.10$. For $u>0$ take the ternary row, giving
$\sigma=\sigma_0$ and $\omega\ge h$. If nonpositive pieces have
length share at least $10D_+$, these inequalities suffice in (15).
Otherwise $\overline{u_+}=O(\rho)$ since $\bar u=Z/M=O(\rho)$ and
$u\ge-1$. Change a fraction $20D_+$ of each positive piece to the
binary row. For small $\rho$ the positive share exceeds $1/2$,
so this adds at least $D_+$ to the mean width while the mean saving
decreases by $20D_+ A\overline{u_+}=O(\rho^2)$. This proves (6)
also when the ratio $L/M$ is slightly above $h$.

## Lower count by successive digit matches

Give the initial $q$ ones mass one. Use independent bits of bias $p$
on $[q,n)$ and fair bits on $[n,n+r)$. For the starting residue
modulo $2^{n+r}$ to be in $[2^m,2^{m+1})$ its cell label of width
$2^m$ must be one. Write $L_*=n+r-m$. We show that this match
together with the required prefix estimates has mass at least
$2^{-L_*-o(m)}$.

Choose a fixed number of stages $0=h_0<\cdots<h_f=L_*$ with a
boundary at $n-m$. Use integer lengths proportional to $m$ by
subdividing both parts nearly equally into sufficiently many stages.
We may arrange for some fixed $\eta>0$ that
$$
 A(\min(m+h_i,n)-q)+(m+h_i-n)_+/2
                       \ge h_{i+1}+\eta m\qquad (i<f).           \tag{17}
$$
Indeed the left side minus $h_i$ decreases piecewise linearly, and
(7) gives linear slack at both right endpoints. Use a base section
$[q,m)$ and one further section $[m+h_i,m+h_{i+1})$ at a time.
Each new contribution is a multiple of $2^{m+h_i}$ and so preserves
the earlier match.

Divide each section into many fixed nearly equal blocks. Allocate
them alternately to two groups, beginning anew in each section.
For the base require deviations of prefix counts from their means
within $m^{2/3}$ per block and take a single list of block counts
of mass at least $2^{-o(m)}$. Such a list exists since there are
polynomially many lists and the initial restriction loses $o(1)$
mass. In each added section call it good if all prefix counts
differ from their means by at most $\delta_i m$, with $\delta_i>0$
a small fixed tolerance. The exceptional probability is at most
$2^{-\gamma_i m}$ for some $\gamma_i>0$. Indeed for a centered bit
$V$ the second derivative of $\ln\mathbb E e^{sV}$ is at most
$1/4$ at every real $s$. Thus $\ln\mathbb E e^{sV}\le s^2/8$.
The two tails beyond $b$ for a sum of $d$ such independent bits
cost at most $2\exp(-2b^2/d)$ by taking $s=\pm4b/d$. Summing over
prefixes gives both deviation estimates.

For each list of counts attained by a good word, enlarge the good
words with those counts to the product of within-block tests
requiring prefix errors of at most $2\delta_i m$ in each block.
The good words satisfy these tests by subtraction. Since the counts
at block endpoints came from a good word, the enlarged section
still has prefix errors at most $3\delta_i m$. All weights
remain the original product weights. The coefficients depend only
on the earlier and current counts. The two groups therefore have
independent contributions under these restrictions. We measure
the mass of a match under this product, without conditioning it
on that event.

At the start of stage $i$ let $H_0=h_i$, $H_1=h_{i+1}$. The raw
cell masses of each old group at precision $H_1$, that is, in cells
of width $2^m$ modulo $2^{m+H_1}$, have squared counting norm at most
$$
                       2^{-H_1+e_i m}.                           \tag{18}
$$
Here $e_i>0$ can be made arbitrarily small for fixed stages. Use
the group argument (10) to (13) with binary comparison at the
actual bias. The numerator covers now have log length $d$ up to
the local count and deviation errors since $\theta p=1$ and
$\theta/2<1$. Two adjacent blocks give at least $d$ bits of ternary
allowance up to these errors, even at the fair bias since $\theta>1$.
Thus the uncapped mean width per group is the left side of (17)
up to the end blocks, rounding and deviations. Take sufficiently
many fixed blocks to reduce end and fluctuation losses, then
sufficiently small tolerances for the costs and widths. Use small
separation margins as in (11). This gives (18) by (17). Additional
restrictions on an individual group can be dropped for this upper
bound by positivity.

Include the fixed prefix contribution in the first group. Fix the
carry from the low $m$ digits once in the base. Take a median of
these digits as an integer in each group, normalizing only to choose
the median. If their sum is below $2^m$, keep values at or below
the respective medians. Otherwise keep values at or above them.
Each group retains at least half its mass. The low carry is now
fixed and all further sections leave it unchanged.

We give the induction because fixing a new count list before
matching the new digits would change the distribution of the noise.
Use a positive error $e\ge e_i$ at stage $i$. Suppose the product
mass matching the first $H_0$ digits of the cell label is at least
$2^{-H_0-em}$ and each individual mass at precision $H_0$ is at
most $2^{-H_0+em}$. These hold initially at $H_0=0$ for any fixed
initial error.

First discard in each group any atom at precision $H_1$ above
$2^{-H_1+5em}$. Its group's total discarded mass is at most
$2^{-4em}$ by (18). Each label at precision $H_0$ has one possible
partner. Thus the loss from matches is at most $2\cdot2^{-H_0-3em}$.
Discard also remaining fibers over labels of precision $H_0$ of
mass below $2^{-H_0-3em}$. This loses at most the same amount since
the partner masses sum to at most one. All these cuts are separate
restrictions on the groups.

Let $c$ be the fixed carry into the cell label. Compatibility
of two labels $l_1,l_2$ at precision $H_0$ means
$l_1+l_2+c\equiv1\pmod{2^{H_0}}$. Using the least nonnegative labels,
the target for the next digits is
$(1-c-l_1-l_2)/2^{H_0}$ modulo $2^{H_1-H_0}$, also at $H_0=0$.
On the two surviving fibers of any compatible pair, the normalized
laws of the next digits are independent, each with density
relative to uniform at most
$$
 2^{H_1-H_0}\frac{2^{-H_1+5em}}{2^{-H_0-3em}}=2^{8em}.
$$
Draw the new section independently **before** imposing any counts
on it. Its contribution divided by $2^{m+H_0}$ modulo
$2^{H_1-H_0}$ equals the section's starting parity residue times
$3^{-J_{m+H_0}}$, an odd unit fixed by the old counts. By the
lifting rule, the next bit given the lower bits has both probabilities
at least $1/4$ at either bias, since $1/2<p<2/3$.

The chapter's `lem_rate_reverse` gives probability at least
$\Omega^{-1}(B_1B_2)^{-C_*}$ for any specified sum of two independent
residues of densities at most $B_1,B_2$ and independent noise with
this conditional digit floor, for any power of two $\Omega$ and an
absolute $C_*>0$. At $\Omega=2^{H_1-H_0}$ the next match thus has
conditional probability at least $\Omega^{-1}2^{-16C_*em}$. Bad
sections cost at most $\Omega^{-1}2^{(8e-\gamma_i)m}$ because,
given the section and either old residue, the other residue is
prescribed. Require $(8+16C_*)e<\gamma_i$.

Sum over compatible pairs, then keep **one common list** of new
block counts at polynomial cost. Enlarge the new words at that
list as above. The longer match implies the shorter one, so no
joint restriction on the two groups need be retained. The product
mass matching to $H_1$ is at least
$2^{-H_1-(1+16C_*)em-o(m)}$. Each individual atom at $H_1$ still
has mass at most $2^{-H_1+5em}$, since adding the new terms in each
group convolves its old cut measure with a measure of mass at most
one. Hence an error greater than $(6+16C_*)e$ suffices at the next
stage provided it also covers the next norm loss.

For clarity, prescribe an arbitrarily small final error. Choose
the tolerances backwards. Having fixed the allowed later errors,
make the new section's contribution to all later norm losses small
enough by its number of blocks and tolerance. Its exceptional rate
is now fixed. Choose the preceding error small enough for this rate
and the induction factor, and continue back to the base. There are
only finitely many stages, so each section can be charged less than
its share of every later loss. Choose a common separation margin
last, after the total number of blocks is fixed and before $m$
increases. The base has initial mass
$2^{-o(m)}$. The final prefix errors can simultaneously be made
arbitrarily small as fractions of $m$. Letting these fixed losses
tend to zero by a diagonal choice gives the asserted match mass
and the uniform prefix errors $o(m)$.

Each retained word has weight $2^{-(1-I)(n-q)-r+o(m)}$.
Divide the mass by this weight bound and use one start per residue
in the prescribed interval. This gives the lower estimate (8),
completing the proof.
