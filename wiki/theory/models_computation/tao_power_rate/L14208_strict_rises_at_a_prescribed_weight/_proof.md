---
name: theory/models_computation/tao_power_rate/L14208_strict_rises_at_a_prescribed_weight/_proof
desc: |
  Compare optimal splits at two dates, then use valuations
  at two and three to limit nearly equal increments. Bound
  overlaps of the first passages and cover even departures
  in shortcut time. Compare two weights at a common gap.
tags: []
sources: []
created: 2026-12-22T23:10:34Z
updated: 2026-12-22T23:11:57Z
---

# theory/models_computation/tao_power_rate/L14208_strict_rises_at_a_prescribed_weight/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L14208_strict_rises_at_a_prescribed_weight/_index|L14208]]. A date counts odd returns
on both sides of the mark together. Only the interruption
argument changes to shortcut time. Unless stated otherwise,
assume escape and fix $v,t$. Implied constants may depend on
them. All comparisons allow arbitrary maximizing pairs.

## 1. Prices and endpoints

By [[theory/models_computation/tao_power_rate/L13828_adjacent_inverse_maxima/_proof|L13828, Finite comparisons]],
the maximizing unit source $u_a$ for $P_a$ exists and is
unique. Each unit above one has a unit parent with gap at most
four. The convention there excluding the source one has no
effect since $S1=1$ and $v>1$. Write $H_a$ for the total of
the gaps from $u_a$ to $v$, and $G_b$ for their total from
$v$ to $z_b$. Multiplication along the two paths gives
$$
 \exp P_a=\frac{2^{H_a}v}{3^a u_a},\qquad
 \exp Q_b=\frac{2^{G_b}z_b}{3^b v}.                              \tag{4}
$$
Both lists increase strictly by extension, so $\lambda_n>0$.
These facts hold also for marks entering cycles.

On escape every path considered is simple, since a repetition
would put the mark in a cyclic component. The uniform bound
on the log correction along paths of distinct sites in
[[theory/models_computation/tao_power_rate/L13828_adjacent_inverse_maxima/_proof|L13828, Two labels for each source]]
bounds both lists. Hence $\sum_{n\ge1}\lambda_n<\infty$.
Taking both lengths large shows $F_n\to P_\infty+tQ_\infty$.
Neither list attains its limit, so both lengths of every
winning split tend to infinity.

Put $X(p)=1/(3(\exp p-1))$, the inverse of $d$. For a winner
$(a,b)$ at a late date $n$,
$$
 \begin{aligned}
 (3X(\lambda_{n+1})+1)/16&\le u_a\le X(\lambda_n),\\
 X(\lambda_{n+1}/t)&\le z_b\le(3X(\lambda_n/t)+1)/2.
 \end{aligned}                                                   \tag{5}
$$
Deleting the first incoming or last forward departure gives
$\lambda_n\le d(u_a)$ and $\lambda_n\le t d(z_{b-1})$.
Prepending a unit parent $y\le(16u_a-1)/3$ gives
$\lambda_{n+1}\ge d(y)$, and forward extension gives
$\lambda_{n+1}\ge t d(z_b)$. These prove (5).
Since $z_b\le2z_{b-1}$ gives $d(z_b)\ge d(z_{b-1})/2$,
each downward log change
$f_n=\ln^+(\lambda_n/\lambda_{n+1})$ is bounded, including
the finitely many early exceptions. Write
$$
                         L_i=\sum_{j<i} f_j
$$
with sums starting at one. The growth cap
$z_{b+1}+1\le(3/2)(z_b+1)$ holds with equality at gap one.

At dates tending to infinity with $e_n=o(1)$, both $u_a$
and $z_b$ are comparable to $1/\lambda_n$. Also $g(z_{b-1})=1$
eventually. Indeed $z_{b-1}\le X(\lambda_n/t)$, whereas
$z_b\ge(1-o(1))X(\lambda_n/t)$. A gap of at least two is
impossible. These conclusions apply in particular when prices
do not rise at the selected dates.

## 2. Exchanging the two lengths

Suppose a coordinate decreases by $k>0$ between winners at
$n<m$. Exchange that coordinate. The mixed splits have lengths
$n-k,m+k$, and their scores sum to $F_n+F_m$. Thus
$$
             \sum_{r=0}^{k-1}\lambda_{n-r}
             \le\sum_{r=0}^{k-1}\lambda_{m+1+r}.                \tag{6}
$$
The case $n-k=0$ is allowed. Suppose the prices are
nonincreasing throughout $[n-k+1,m+k]$, including both
displaced ends. Then they all equal some $p$, and both
mixed splits win. In order of increasing coordinate write
$u,u'$ for the two sources and $z,z'$ for the two forward
sites. The positive displacements $c,l$ in the incoming
and forward coordinates are $k,k+m-n$ in some order.
Comparing splits that differ in just one coordinate gives
$$
 R=\exp(cp)=2^h3^{-c}u/u',\qquad
 S_*=\exp(lp/t)=2^j3^{-l}z'/z .                                 \tag{7}
$$
Here $h$ is the difference of incoming durations, possibly
negative, and $j$ is the forward duration. All four sites
are comparable to $1/p$ by (5) at $n,m$. Their being units
gives $\nu_3(R)=-c$, $\nu_3(S_*)=-l$.

We show such a decrease is impossible at sufficiently late
dates when $m-n\le8$. We also exclude it as $Y,n\to\infty$
under the simultaneous restrictions
$$
                 m-n\le(\ln Y)/1000,\qquad p\le Y^{-1/16}.       \tag{8}
$$

**Rational weight.** If $t=r/q$ for positive integers $r,q$,
then $R^{ql}=S_*^{rc}$. At three this forces $q=r$. At $t=1$,
each $\exp F_i$ is rational by (4), so $D=3\exp p$ is
rational. Its reduced denominator is at least $1/(D-3)\gg1/p$.
Yet the denominators of $D^c,D^l$ are both $O(1/p)$ by (7).
Indeed $2^h=D^c u'/u\gg3^c$ bounds any negative $h$ from
below. At least one exponent is at least two, a contradiction
as $p\to0$.

**Irrational weight.** We include the rank argument. The group
$\mathcal G=\{r\in\mathbb Q_{>0}\mid r^t\in\mathbb Q\}$ has
multiplicative rank at most two. Otherwise choose three
multiplicatively independent members $r_1,r_2,r_3$. For a
large integer $s$ form the matrix with entries $\exp(xy)$
using integer indices in the following ranges,
$$
 x=i+tj,\quad 0\le i,j<s^3,\qquad
 y=\sum_{\nu=1}^3 k_\nu\ln r_\nu,\quad 0\le k_\nu<s^2.
$$
Both lists have $s^6$ distinct values.
The determinant is nonzero. A nonzero combination of $d$ real
exponentials with distinct exponents has at most $d-1$ zeros,
by dividing by one exponential and applying Rolle's theorem
inductively.

The entries use the six rationals $r_\nu,r_\nu^t$ to integer
powers $O(s^5)$ and share a denominator of log size $O(s^5)$.
Thus the determinant has magnitude at least $\exp(-O(s^{11}))$.
Truncating the exponential series to $\lfloor s^6/2\rfloor$
terms gives rank at most $s^6/2$. Since $|xy|=O(s^5)$, the
factorial bound gives entrywise error $\exp(-\Omega(s^6\ln s))$.
Every nonzero term in the expansion by columns uses at least
half its columns from the error. The other entries cost
$\exp(O(s^5))$ each. Even allowing $2^{s^6}$ choices and
$(s^6)!$ permutations, the bound is
$\exp(-\Omega(s^{12}\ln s))$, a contradiction.

Write $\nu$ for the vector of prime valuations. On the
rational span of $\nu(\mathcal G)$ the map
$\nu(r)\mapsto\nu(r^t)$ is rational linear and injective,
by clearing integer relations. Both spaces have finite
prime support. Since $(S_*^c)^t=R^l$, the map sends
$\nu(S_*)/l$ to $\nu(R)/c$, even if $S_*$ itself is outside
$\mathcal G$. Fixing both coordinates at three to $-1$
restricts the graph to a rational affine line or point.

Suppose (7) occurs along a sequence of late dates. If $c$
or $l$ stays bounded on a subsequence, fix that displacement.
The corresponding unnormalized valuation vectors lie on a
fixed rational affine line or point. Their logarithms form
a discrete set, since differences of integral vectors on
a rational line are integer multiples of one primitive
vector with nonzero logarithm by unique factorization.
This contradicts convergence to zero through positive logs.

Thus $c,l\to\infty$. The two coordinates at two, $j/l,h/c$,
both approach $\theta=\log_2 3$ by (7) and site comparability.
The first varies, and the second is a rational affine function
of the first. It fixes the irrational $\theta$, so is the
identity. The common reduced denominator $d_0$ divides
$\gcd(c,l)$ and hence $m-n$, ruling out bounded separations.
Also $\ln(S_*)/l=p/t$ is affine in $j/l$ on that line,
so equals $C_0(j/l-\theta)$ for a fixed nonzero real $C_0$
by positivity and the limit. For a reduced fraction $a/d_0$,
$$
                   |a/d_0-\theta|\gg 3^{-d_0}/d_0
$$
by $|2^a-3^{d_0}|\ge1$ and the mean value theorem when
$|a-d_0\theta|<1$, with the other case immediate. Thus
$d_0\le(\ln Y)/1000$ forces $p\gg Y^{-(\ln 3)/1000}/\ln Y$,
contradicting (8). This proof uses a fixed weight and only the
two stated separation ranges.

## 3. Nearly equal prices

We give the local test used in both counts. Consider a group
of late winning pairs at distinct dates. Each coordinate has
diameter at most $w$, a positive integer. Suppose the selected
prices equal $p(1+O(\epsilon))$ with $p,\epsilon\to0$. At
each selected date assume the $w$ prices ending there are at
least $p(1-O(\epsilon))$ and the next $w$ prices at most
$p(1+O(\epsilon))$. We use this test with bounded $w$, or
with
$$
 w=\lfloor(\ln Y)/10000\rfloor,\qquad
 \epsilon=Y^{-1/20},\qquad p\le Y^{-1/16}.
$$
In either case $(\epsilon+wp)w^2 3^{2w}=o(1)$. We claim
there can be at most four dates.

Write $X=X(p)$. By (5),
$$
 \frac{u_a}{X}\in[3/16-o(1),1+o(1)],\qquad
 \frac{z_b}{tX}\in[1-o(1),3/2+o(1)] .                            \tag{9}
$$
Order the selected values of each coordinate separately.
For $a$ at date $n$ and $a+c$ at date $m$, $c>0$, mixing gives
$$
 F_m-F_{m-c}\le P_{a+c}-P_a\le F_{n+c}-F_n .
$$
The dates may be in either order. Thus the gain is
$cp(1+O(\epsilon))$, and the same comparison for positive
forward displacement $l$ gives weighted gain
$lp(1+O(\epsilon))$.

For the incoming displacement write $u,u'$ for the sources,
$h$ for the difference in durations. By (4),
$$
 I=2^h u-3^c u'
   =c3^{c-1}(u'/X)(1+O(\epsilon+wp)).
$$
Also $2^h\asymp3^c$ with $2^h\ge(3/16-o(1))3^c>1/2$.
If $h=0$ then $c=1$ and the positive even integer $I$
is at most $1+o(1)$, impossible. Thus $h\ge1$ and $I$ is
coprime to six. With three distinct values of the coordinate,
denote data for the next displacement by primes. The two
integers
$$
                    c3^c I',\qquad 2^{h'}c'I
$$
agree to relative $O(\epsilon+wp)$, by the formula for $I$
and $u''/u'=2^{h'}3^{-c'}(1+O(wp))$. Each is $O(w^2 3^{2w})$,
so they are equal. Valuations at three and two force
$c'\ge3^c$ and $c\ge2^{h'}\ge(3/16-o(1))3^{c'}$, impossible.

For a forward displacement $l$ with duration $j\ge l$,
$$
 J=2^j z'-3^l z
   =l3^{l-1}(z/(tX))(1+O(\epsilon+wp)).
$$
Here $J$ is coprime to six, $2^j\asymp3^l$ and
$z'/z=3^l2^{-j}(1+O(wp))$. The same integer comparison
gives $2^j lJ'=l'3^{l'}J$, forcing $l\ge3^{l'}$ and
$l'\ge2^j\ge2^l$. This too is impossible. There are at
most two values of each coordinate, proving the claim
since distinct dates have different coordinate sums.

## 4. A rise on every sufficiently late multiplicative interval

If prices do not increase on $[j/3,2j]$ for large $j$, then
$\lambda_{j+8}\le\rho\lambda_j$ for a fixed $\rho<1$.
Indeed partition the dates $j,\ldots,j+8$ by whether
$b_n\le j/2$. Within each group a decrease of either
coordinate has size at most $j/2+16$, so its displaced
comparison fits inside $[j/3,2j]$. Section 2 forbids it.
Both coordinate diameters are now at most eight within
each group. If the ratio of the last price to the first
could tend to one, nonincrease gives all the one-sided
bounds of Section 3 with $w=8$. Two groups of at most four
dates cannot cover nine.

If the asserted rise intervals did not exist, there would
be arbitrarily late intervals without rises whose endpoint
ratios tend to infinity. Take $M$ the rounded geometric mean
of their endpoints. On every fixed $[aM,bM]$, $0<a<b$,
the preceding drop can be iterated for all sufficiently
large examples. Thus
$$
                  \lambda_{n+h}\ll e^{-c_0 h}\lambda_n\qquad(h\ge0)
$$
for dates in that range with constants independent of $a,b$.
An adjacent decrease of unbounded size $k\le n$ contradicts
(6). Its left term at $r=\lfloor k/2\rfloor$ eventually
exceeds $k\lambda_n$ by iteration on $[n/2,n]$, whereas
the right sum is at most $k\lambda_n$. Bounded decreases
are excluded by Section 2 since both displaced ends stay
in the interval without rises.

Thus on $[M,AM]$ for any large fixed integer $A$, the forward
index moves by zero or one, and each advance traverses a gap
one by (5). The endpoints there satisfy
$z_{b_{AM}}/z_{b_M}\gg\exp(c_0(A-1)M)$ by price decay and (5).
The growth cap forces at least $c_1(A-1)M-O(1)$ advances,
with $c_1>0$ independent of $A$. Yet a run of $l$ gaps one
from $z$ needs $2^l\mid z+1$. Here
$$
 \log_2(z_{b_M}+1)\le\log_2(v+1)+M\log_2(3/2).
$$
Taking $A$ large gives a contradiction. Counting disjoint
multiplicative intervals gives $K_N\gg\ln N$.

## 5. Forward reach and intervals at several scales

Use the notation of (1), with $M=\lfloor N/4\rfloor$ and
$B=B_N$. Between $A+1$ and $M$ there is an interval of
nonincreasing prices of length $R\ge(M-A)/(1+k)$. All the
log prices through $M$ have range $O(1+B)$ by summability,
$\lambda_n\ge t d(z_{b_{n-1}})$ and the growth cap.
If $1+B=o(N/(1+k))$ along a sequence, the middle third
of the interval contains five successive prices agreeing
to relative $o(1)$, by averaging the log drop over disjoint
fives. Any adjacent decrease of either coordinate has size
at most $B$, so both displaced ends fit inside the monotone
interval. Section 2 rules out these decreases, and Section 3
with $w=4$ rules out the five dates. This proves the first
part of (1).

For the second bound we first prove
$$
  1+k\gg\left(\ln^+\frac{N}{1+A+Z}\right)^2
               \qquad (Z=D_N\ \text{or}\ Z=V_N-V_A).           \tag{10}
$$
Suppose one of the two bounds fails. Along a sequence set
$$
 H=C(1+A+Z+\ln N),\qquad Y=N/H,\qquad W_0=\lceil HY^{1/4}\rceil .
$$
Take $C\ge100$ fixed and large enough in the second case
that $H\ge100V_N$. This is possible because $V_A=O(1+A)$
by bounded prices and bounded downward log changes. We may
assume $Y\to\infty$ and $1+k=o(\ln^2 Y)$. Indeed if
$1+A+Z\ge\ln N$ the change in the diverging logarithm is
bounded, and otherwise both logarithms are asymptotic to
$\ln N$.

We need a common observation about overlapping intervals.
For every power of four $L$ in
$$
                         HY^{1/8}\le L\le HY^{1/4},              \tag{11}
$$
suppose there is an interval $I_L$ of $L/2$ consecutive
dates in $(A,M]$ with log price range $O(H)$ and forward
index diameter $O(L)$, uniformly. We show this is impossible.

Mark every $p$th rise in $(A,N]$ in increasing order,
$p=\lceil\sqrt{1+k}\rceil$. There are $o(\ln Y)$ marks.
If the first and last quarters of $I_L$ each contain at
least $p$ internal rises, there are two marks separated by
between $L/4$ and $L/2$. Thus the consecutive gaps $\delta$
in the ordered list of all marks with $\delta\le L/2$
sum to at least $L/4$. The number of such scales is bounded by
$$
         \sum_\delta\ \sum_{\substack{L\ge2\delta\\
                                  L\ \mathrm{a\ power\ of\ four}}}
                    4\delta/L \ll \#\{\mathrm{marks}\}
                           =o(\ln Y).
$$
Since (11) has $\gg\ln Y$ scales, some quarter has fewer
than $p$ internal rises. Splitting there gives nonincreasing
prices over $R$ successive dates with $L/R=O(p)=o(\ln Y)$.

In the middle third these prices are $O(1/R)$ by summability
and monotonicity, hence at most $Y^{-1/16}$ for large $Y$.
Split the third into disjoint blocks of $\lceil10\ln Y\rceil$
dates, ignoring a remainder. Some block has log drop
$O(H\ln Y/R)=o(Y^{-1/16})$ by (11). Take its central
$w=\lfloor(\ln Y)/10000\rfloor$ dates. Group them by forward
index in intervals of width $R/10$. There are
$O(1+L/R)=o(\ln Y)$ groups. Within one group a decrease
of either coordinate is at most $R/10+w$. Hence the mixed
comparison in (6) lies in the monotone interval, and (8)
forbids a decrease. Both diameters in that group are now
at most $w$. The block supplies all price bounds of Section 3
with $\epsilon=Y^{-1/20}$, giving at most four dates per group.
This cannot cover $w$ dates.

## 6. Two partitions and a bound on total advance

For each proposed failure of (10) we obtain a forward
index $B_*$ attained by date $M$, with
$$
 B_*\gg H Y^{3/4},\qquad
 b_m-b_n\le m-n+2W_0\qquad(0\le n<m\le M).                     \tag{12}
$$
The second inequality concerns net advance even across
intermediate decreases.

**Forward log loss.** For $Z=D_N$ take $B_*=B$. The lower
bound in (12) follows from Section 5 and $1+k=o(\ln^2Y)$.
Put $r_i=\max_{0\le j\le i}\ln z_j$. We have
$r_i-D_N\le\ln z_i\le r_i$ through $B$. Partition the
forward indices $0,\ldots,B-1$ by $\lfloor r_i/H\rfloor$.
These bins are consecutive and none is skipped since
$z_{i+1}\le2z_i$.

If a bin has at least $W_0$ indices, take for each (11)
the first bin of length at least $L$. Let $p$ be its first
index, $h$ its lower record height (a multiple of $H$),
and $j$ the first date with $b_j\ge p+L$. Then
$p+L\le B$ and $p+L\le j\le M$. For $j-L+1\le i\le j$,
extension at $i-1$ and deletion at $j$ give
$$
 \begin{aligned}
  \lambda_i&\ge t d(z_{b_{i-1}})\gg e^{-h-H},\\
  \sum_{i=j-L+1}^j\lambda_i
       &\le t(Q_{b_j}-Q_{b_j-L})\ll L e^{-h+D_N}.
 \end{aligned}                                                   \tag{13}
$$
Indeed $b_{i-1}<p+L$, and every deleted index is at least
$b_j-L\ge p$ even if the landing skips the bin.
Here $d(x)\asymp1/x$ for $x\ge1$. Positivity in (13) gives
$\ln z_{b_{i-1}}\ge h-D_N-\ln L-O_t(1)>h-H$.
Hence all these indices lie in the selected bin or its
shorter predecessor, and are in $[p-L,p+L)$. In particular
$I_L=[j-L/2,j-1]$ has forward diameter at most $2L$
and log price range at most $2H$. It excludes the landing
winner and lies after $A$ because $j\ge L$ and $L/2>A$.
Section 5 gives a contradiction. All bins have length
less than $W_0$.

For $0\le n<m\le M$ put $l=m-n$. If $i=b_m-l>b_n$,
extension at $n$ and deletion at $m$ show
$$
 e^{-r_{b_n}}\ll t d(z_{b_n})\le F_m-F_n
        \le t(Q_{b_m}-Q_i)\ll l e^{-r_i+D_N}.
$$
Thus $r_i-r_{b_n}<H$. The indices $b_n,i$ lie in the same
or adjacent bins, so $i-b_n\le2W_0$. This proves (12),
the case $i\le b_n$ being immediate.

**Upward log variation.** For $Z=V_N-V_A$ partition dates
$1,\ldots,M$ by $\lfloor L_n/H\rfloor$, using the cumulative
downward change from Section 1. No bin is skipped since
$f_j=O(1)$. If $i<n\le M$ and $L_n-L_i\ge H/2$, neither
coordinate can decrease. Indeed
$\ln(\lambda_i/\lambda_n)\ge H/2-V_N$. In (6) each left
price is at least $e^{-V_N}\lambda_i$ and each right price
at most $e^{V_N}\lambda_n$, since the displaced dates lie
through $2M$. This is impossible.

In any bin both coordinates dominate those at the first
date of the preceding bin, because the cumulative drop
has grown by at least $H-O(1)$. This comparison holds at every
later date through $M$. For the initial bin use $(0,0)$
at date zero. If any bin has at least $W_0$ dates, take
for each (11) the first bin reaching $L$ and the last
$L/2$ of its first $L$ dates. These lie after $A$, have log
price range at most $H+V_N$, and have forward diameter at
most $2L$ by comparison to the start of the preceding bin
of length less than $L$. Section 5 again gives a contradiction.
With all bin lengths less than $W_0$, compare dates $n,m$
to the same preceding date $i$ for $n$. Then
$b_m-b_n\le m-a_i-b_i=m-i\le m-n+2W_0$, including $n=0$
by the trivial bound.

Take $B_*=b_M$. Counting bins gives
$L_M\ge H(M/W_0-1)$. Hence
$$
          -\ln\lambda_{M+1}\ge L_M-V_N-O(1)\gg H Y^{3/4}.
$$
Extension at $M$ and the growth cap give the lower bound
in (12).

## 7. First crossings in shortcut time

For both cases of (10), cover the first $6W_0$ forward
gaps by one interruption. This is before $B_*$ by (12).
Its shortcut duration is $O_v(W_0)$ by (4), bounded $Q$
and $z_{6W_0}\ge1$.

For each $6W_0\le b<B_*$ with $g(z_b)\ge2$, take the first
crossing $b_n\le b<b_{n+1}$. Then $b\le n<M$ because
$b_{n+1}\le n+1$. An advance of one gives
$$
 \lambda_{n+1}\le t d(z_b)<t d(z_{b+1})\le\lambda_{n+2}
$$
since $z_b>1$. A larger advance entails an incoming decrease
of size at most $2W_0$ by (12). Section 2 forces a rise
within $2W_0+2$ dates of $n$. All these rises are in
$(A,N]$ since $n\ge6W_0$, $A\le H/100$, and $W_0=o(N)$.

Thus $O(1+k)$ intervals of $O(W_0)$ dates cover these first
crossings. Assign each crossing to one interval. In each
nonempty interval let $i,j-1$ be the first and last assigned
crossing dates. First crossings occur in order of their targets,
with ties allowed, even if the chosen indices later retreat.
The span $[b_i,b_j)$ therefore contains all assigned gaps.
Its length is $O(W_0)$ by (12). Charge its duration just once,
$$
 G_{b_j}-G_{b_i}=(b_j-b_i)\log_2 3+
       \log_2(z_{b_i}/z_{b_j})+(Q_{b_j}-Q_{b_i})/\ln2 .
$$
In the forward case the log ratio costs at most $D_N/\ln2$,
since all indices are through $B$. In the price case (5)
gives $z_{b_i}/z_{b_j}\ll\lambda_{j+1}/\lambda_i\le e^{V_N}$.
Both durations are $O(W_0)$.

Since $G_{B_*}\ge B_*$, cut the interruptions to the first
$B_*$ **shortcut** departures. Order by left endpoint and
keep only the newly covered suffix of each. They still cover
every even departure. Apply
[[theory/g2_divergence/L13809_interruptions_of_periodic_parity/_index|L13809 (1)]]
with start $v$ and the all-ones word of period one on each
remaining stretch. Take interruption cap $\lceil C_1 W_0\rceil$
for a sufficiently large constant. Empty stretches are allowed.
The log parameter is
$$
 \log_2\frac{B_*}{2+\log_2(1+v)+\lceil C_1 W_0\rceil}
                  \ge\tfrac12\log_2 Y-O(1).
$$
The growth parameter $\log_2 3-1$ is fixed and positive,
so the required number of interruptions is $\gg\ln^2Y$.
This contradicts $1+k=o(\ln^2Y)$ and proves (10).

Since $V_N-V_A\le k E_{A,N}$, replacing this variation by
$E_{A,N}$ increases the positive log in (10) by at most
$\ln(1+k)\ll\sqrt{1+k}$. Taking the larger of the two
logarithms proves (1).

For (2) put $X=2^j$, $h=\lfloor\log_2^+(X/(1+U_X))\rfloor$,
where $\log_2^+$ denotes the positive part. For large $h$
use (1) with $N=X$ and $A=2^{j-h}$. We have $A\ge1+U_X$
and $\min(D_X,E_{A,X})\le U_X$, so the interval
$(2^{j-h},2^j]$ contains $\gg h^2$ rises. On the exponent
axis choose disjoint intervals $(j-h,j]$ greedily, longest
first. For a selected interval of length $h$, any intersecting
interval of length at most $h$ has one of at most $2h+1$
integer right endpoints. Thus the terms assigned to the
selected interval cost $O(h^2)$. The selected rise counts
sum to at most $K_N$ for the original horizon. The bounded
terms cost $O(\ln N)$, covered by Section 4.

## 8. Rise sizes at two weights

For (3) on escape fix $t=2$, $s=5/2$. Use unsubscripted
prices, splits, $e_n,f_n,L_i$ for $t$, and write
$W=V_N(t)+V_N(s)$. We bound the accumulated downward change
at $t$ in terms of $W$. We do not assume small individual
rises on the whole interval.

**Partition into runs.** Divide changes $1,\ldots,4\lfloor N/12\rfloor$
into consecutive blocks of four. Discard a fixed initial
segment and every block within 100 dates of an upward log
change larger than $\epsilon$ at either weight. This costs
$O_\epsilon(1+W)$ blocks. Among the remaining blocks call
one strong if its sum of $f_n$ is at least $\delta$, weak
otherwise.

There are fixed $\delta,\epsilon_0>0$ such that for
$\epsilon\le\epsilon_0$ each weak block has two dates
$n<m$ among its five price dates with a coordinate decrease
$k\ge80$ at $t$, after discarding enough initial blocks.
Otherwise take arbitrarily late counterexamples with
$\delta,\epsilon_0\to0$. Both diameters are at most 83,
since a decrease of at most 79 allows an increase of at
most $79+4$ in the other coordinate.
The five prices agree to relative $o(1)$, and the enlarged
neighborhood gives the one-sided bounds in Section 3 by
summing the small rises over bounded distances. This is
impossible.

Write $f(I),e(I)$ for the sums over a change interval $I$.
For some $16\le h<k$ the interval $I_h=[n-h,m+h]$ satisfies
$f(I_h)\le2e(I_h)$. Otherwise put $u=e(I_{16})$ and subtract
the right side of (6) from the left. Each of the first
16 differences is at least
$-e^{100\epsilon}\lambda_n(1-e^{-u})$ because the rises
between its two prices total at most $u$. For $16\le r<k$
the log of the left price divided by the right price is
$f(I_r)-e(I_r)>e(I_r)\ge u$. In particular the next 32
differences are at least
$e^{-100\epsilon}\lambda_n(1-e^{-u})$ each by the nearby
rise bound going backwards. The rest are positive.
For small $\epsilon$ this contradicts (6), also if $u=0$.

Each such interval covers its weak block and the adjacent
blocks and stays inside $[1,N]$ since $k\le n$ and the
observed dates are at most $N/3+1$. Keep a minimal cover
of the union by these intervals. Its multiplicity is at
most two, since among three sharing a point the two reaching
farthest left and right cover the third. The drop on the
union is at most $4W$. Thus at most $4W/\delta$ strong
blocks neighbor weak ones. Counting discarded blocks and
using $f_n=O(1)$ shows there are $O_\epsilon(1+W)$ maximal
runs of consecutive strong blocks and the total drop outside
them in the partition is $O_\epsilon(1+W)$.

**Length of a strong run.** For some sufficiently small
fixed $\epsilon>0$ and all such runs beginning at $i$ with
$l$ changes we claim
$$
                         l\ll 1+L_i+W.                           \tag{14}
$$
Otherwise take $\epsilon\to0$ and runs with
$1+L_i+W=o(l)$. Each full block loses at least $\delta/2$
in log price at $t$, so throughout the run
$$
             \lambda_{n+h}\ll e^{-c h}\lambda_n\quad(h\ge0)    \tag{15}
$$
with fixed $c>0$. Work in any interior range at a fixed
positive fraction of $l$ from both ends. All arguments on
bounded neighborhoods fit by enlarging that range slightly.

At the same date $n$ let the winners at $t,s$ be
$(a,b),(a-k,b+k)$. Optimality at both weights and strict
increase of $Q$ give $k\ge0$. Mixing at $t$ yields
$$
 F_n-F_{n-k}\le P_a-P_{a-k}\le s(Q_{b+k}-Q_b)
                         \le(s/t)(F_{n+k}-F_n).                 \tag{16}
$$
This $k$ and the size of any adjacent decrease at $t$ are
bounded in the interior. Indeed use (16) or (6) at adjacent
dates. If $k\to\infty$ with $k=o(l)$, the left sum contains
a term exponentially large relative to $\lambda_n$ by (15),
while the right sum is $O(\lambda_n)$. If $k\gg l$ on a
subsequence, go back $\lfloor c'l\rfloor$ dates inside the
run for small fixed $c'>0$ with $c'l\le k/3$. At least half
the left terms are $\gg\lambda_n\exp(c\lfloor c'l\rfloor-W)$
by (15) and the total rise bound going farther back. All
right terms are at most $\lambda_n e^W$, even beyond the run,
since the mixed dates are through $N$. This again contradicts
the comparison.

Consequently adjacent movements are bounded at both weights.
At either weight an adjacent decrease by $k\ge2$ now forces
at least five consecutive prices to agree to relative $o(1)$.
In (6) with $m=n+1$, each left price is at least
$(1-o(1))\lambda_{n+1}$ and each right price at most
$(1+o(1))\lambda_{n+1}$ at that weight. Bounded $k$ forces
equality to first order term by term. The bounded movements
and small local rises allow Section 3, a contradiction.
Thus every decrease is at most one and each advance at most
two at either weight.

**A common skipped index.** In the interior, for $n<n'$
we have
$$
  e^{c(n'-n)}\ll \frac{z_{b_{n'}}+1}{z_{b_n}+1}
                   \le(3/2)^{b_{n'}-b_n}.
$$
The lower bound uses (5) and (15). For a net advance use
the growth cap. For a net retreat each intervening index
was crossed downwards by a unit step from a selected site.
Its last forward gap is one by Section 1, giving equality
in the cap across the entire net retreat. Thus
$b_{n'}-b_n\ge c_1(n'-n)-O(1)$ for fixed $c_1>0$.

Take $n_1=i+\lfloor\eta l\rfloor$, $n_2=i+\lfloor l/2\rfloor$
for small fixed $0<\eta<1/8$. The forward index gain at $t$
is at least $c_2 l$ with $c_2>0$ independent of $\eta$,
whereas
$$
                  \log_2(z_{b_{n_1}}+1)\ll 1+L_i+\eta l
$$
by (5) and bounded $f_n$, also with constant independent
of $\eta$. By (16) the two weights stay a bounded number
of indices apart. Trim that many indices plus two from each
end of the forward range from $b_{n_1}$ to $b_{n_2}$. For
small enough $\eta$ the common range still contains a gap
$g(z_b)\ge2$, since trimming increases the initial log size
by at most a constant and a run of ones requires divisibility
as in Section 4.

Both weights must cross this $b$. Neither can select $b+1$
by Section 1. Hence each first crossing in the range is
$(a,b)\to(a-1,b+2)$. Their dates differ by $O(1)$ by the
lower bound on net advance at $t$ and the bounded same-date
separation. For either weight $w$ write $n$ for its date
before crossing and $a_w=a$. The two mixed splits give
$$
         \lambda_n(w)\le P_a-P_{a-1}\le\lambda_{n+2}(w).
$$
All three prices are asymptotic to $p=\lambda_n(w)$ by
the small local rises. Apply the incoming numerator calculation
of Section 3 with displacement one, from $a-1$ to $a$.
The positive integer $2^{H_a-H_{a-1}}u_{a-1}-3u_a$ is at
most $1+o(1)$ by (9), hence one. Thus
$P_a-P_{a-1}=d(u_a)$ and $u_a\sim X(p)$.

The second forward gap is one. A first gap at least three
would give $z_{b+2}\le(9z_b+11)/16$, contradicting (9)
at both dates. The gaps are therefore two and one. Since
$8z_{b+2}=9z_b+7$, we obtain
$$
 w\ln(1+7/(9z_b))=\lambda_{n+1}(w)+d(u_a),\qquad
                        z_b/u_a\to7w/6.
$$
It follows that $u_{a_t}/u_{a_s}\to5/4$. Their index
difference is bounded since the crossings start at the same
$b$. By (4) and convergence of $P_a$ the duration difference
is bounded too. Fixing both differences on a subsequence
puts the limit in $2^{\mathbb Z}3^{\mathbb Z}$, impossible.
This proves (14).

Across a strong run, $1+L_i+W$ grows by at most a constant
factor by (14) and bounded $f_n$. All other blocks together
add $O(1+W)$ now that $\epsilon$ is fixed. Thus at
$m=1+4\lfloor N/12\rfloor$ we have $L_m\le\exp(O(1+W))$.
But every price through $m$ is at least $\lambda_1 e^{-L_m}$,
so summability gives $L_m\ge\ln N-O(1)$. This proves (3)
on escape.

## 9. Cycles at weight two

Now suppose $v$ enters an odd cycle of least period $p$,
total duration $G$ and mean score $\mu=(G/p)\ln2-\ln3>0$.
Then $Q_b-\mu b$ is eventually periodic and
$P_a\le\mu a+O(1)$. Indeed the incoming transient contributes
a uniformly bounded score by the distinct path bound in
Section 1, and any cyclic portion uses the same cycle.
For $t>1$ comparison with the all-forward split bounds $a_n$
uniformly, so $F_{n+p}=F_n+tp\mu$ eventually. Hence the
prices are eventually periodic. At the ordinary cycle $p=1$,
giving finitely many rises at both weights.

On an additional cycle every departure exceeds one, so
$0<\mu<\ln(4/3)$ and $3<2G/p<4$. At $t=2$ constant prices
on the periodic tail would give $\exp(2\mu)$ rational, as
$\exp F_n$ is rational by (4). But $9\exp(2\mu)=2^{2G/p}$
is irrational by unique factorization. Thus a strict rise
recurs every period, giving linear growth of both the count
and the sum of upward log changes at two. This completes (3)
and the cycle assertion. Every positive integer reaches a
unit by taking its odd part and then one odd return, giving
the criterion in the roadmap.
