---
name: theory/models_computation/tao_power_rate/L13904_matching_two_intervals/_proof
desc: |
  Compare the two joint laws after initial words differing
  by two steps. Under convergence a lap removes the shift.
  On any component missing one, a character of the accumulated
  correction obstructs the list matching. A gap in the set
  of corrections obstructs the test with separate times.
tags: []
sources: []
created: 2026-12-15T23:18:46Z
updated: 2026-12-15T23:18:46Z
---

# theory/models_computation/tao_power_rate/L13904_matching_two_intervals/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L13904_matching_two_intervals/_index|the statement]].
We first compare two intervals without assuming convergence.
Convergence lets us match the times as well. For the two
converses we use the exact logarithmic correction to the
growth along a path. On a component missing one its values
have compact closure of length zero, even after reduction
modulo the contribution of a lap in the cyclic case.

## 1. Comparison with two extra steps

For a real interval $I=(A,B]$ with $0\le A<B$ and
$D=B-A$ large, let $M_n(I)$ be the law of $Z_n(x)$
for $x$ uniform on the integers of $I$. Write $S$ for
the shift increasing the count by one, keeping the site
if there is one. For probabilities on a countable set
write $d(P,Q)=\tfrac12\|P-Q\|_1$ for total variation
distance, where the norm sums absolute masses. This
distance equals the sum of the positive excesses,
hence the supremum of the absolute difference over
events. Applying the same random rule to each law
cannot increase it, by the triangle inequality.

Uniformly in the location of $I$ and integers $n\ge2\log D$,
$$
          d\big(M_{n+2}((4/3)I),S M_n(I)\big)
                     =O(1/\log D).                             \tag{2}
$$
We use (1) of
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897]]
with exponent two, time constant one, step one and
intercept zero. Thus for $D'$ consecutive positive
integers, at any time at least $\log D'$, conditioning
on any one residue modulo any positive odd
$m\le(D')^\delta$ changes the joint law of site and
count by $O((\log D')^{-2})$ in $\ell^1$ norm. Here
$\delta>0$ is fixed and the estimate is uniform.

Take $t=\lfloor\epsilon\log D\rfloor$, where
$0<\epsilon<1$ satisfies
$\theta\epsilon<\delta(1-\epsilon)$ and
$\theta\epsilon<1$. Use $r=t$ steps on $U=I$ and
$r=t+2$ on $U=(4/3)I$. A word of $r$ departure parities
with $k$ odd letters selects one residue modulo $2^r$.
On that residue the endpoint is
$$
                 T^r x=3^k2^{-r}x+C,\qquad
                 0\le C\le(3/2)^r-1 .
$$
Both assertions start with the empty word. Increasing
$x$ by $2^r$ increases this endpoint by the odd integer
$3^k$, so the next bit separates the two lifts of the
residue. The next offset is $C/2$ or $(3C+1)/2$, proving
the assertions by induction.

Each word has $2^{-r}|U|+O(1)$ representatives, where
$|U|$ is real length. Replacing the word probabilities
by $2^{-r}$ therefore costs $O(2^r/D)$ in $\ell^1$ norm.
Given the word, the endpoint is uniform on one residue
modulo $3^k$ in $3^k2^{-r}U+C$. This describes the
entire progression in that interval by the exact step
$3^k$. Drop $C$ from the interval while keeping the
residue. Only $O(1+C/3^k)$ points change at the two
ends. Both populations are comparable to $2^{-r}D$.
Since $2^r(1+C/3^k)\le2^r+3^r$, the distance is
$O(3^r/D)$ uniformly per conditional law, including
at $A=0$.

The interval $3^k2^{-r}U$ now contains $D'$ consecutive
positive integers with
$$
 \begin{aligned}
 (1-\epsilon)\log D-O(1)&\le\log D',\\
                  \log D'&\le(1+(\theta-1)\epsilon)\log D+O(1).
 \end{aligned}
$$
Thus $3^k\le3^{t+2}\le(D')^\delta$ and the remaining
time $n-t$ on both sides is at least $\log D'$ for
large $D$. Apply the stated estimate to forget the
residue at cost $O((\log D)^{-2})$. These errors are
averaged over words. The two earlier costs decay as
powers of $D$.

Only the two count laws remain to compare. At counts
$k$ on the smaller interval and $k+1$ on the larger,
the remaining intervals agree since
$$
             3^{k+1}2^{-t-2}(4/3)=3^k2^{-t}.
$$
After $S$ on the smaller side the initial counts also
agree. Thus both laws result from the same random rule
applied to $S b_t$ and $b_{t+2}$, where $b_r$ is the
fair binomial law on $r$ trials. At the two extreme
counts use the rule from the larger interval alone.

Write $*$ for convolution on the integers. For
$h=\lfloor t/2\rfloor$,
$$
 b_{t+2}-S b_t=\tfrac14(1-S)^2 b_t
      =\tfrac14\big((1-S)b_h\big)*\big((1-S)b_{t-h}\big).
$$
The $\ell^1$ norm of each first difference is twice the
maximum mass by unimodality. At $2l$ trials this mass
is $\prod_{a=1}^l(1-1/(2a))\le(l+1)^{-1/2}$ by
$\sum_{a=1}^l 1/a\ge\ln(l+1)$, and an extra trial
cannot increase the maximum. The convolution norm
is at most the product of the two norms by summing
absolute values. This gives $O(1/t)$ and proves (2).

## 2. A common time under convergence

Assume convergence. For any finite list at any time $n$
after all its starts have reached one, two more steps
preserve the site and add one to the odd count. This
removes the shift in (2), since a common shift preserves
distance. More generally
$$
 d\big(M_n(I),M_n((4/3)I)\big)
       \le O(1/\log D)+\Pr_{(4/3)I}(\text{no visit to one by }n)
                                                                  \tag{3}
$$
for $n\ge2\log D$. Indeed the two observations
$Z_{n+2}(y)$ and $S Z_n(y)$ on the same larger input
agree on every visit by $n$.

For the prescribed times put $n_U=\lceil5\log(4U)\rceil$.
Among all positive integers through $4U$, only $o(U)$
have yet to reach one by $n_U$. We give the deduction
from (3) in Section 2 of the
[[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_proof|proof of L13790]].
Set $b=\lceil\log(4U)\rceil$, $\gamma=1-\theta/2$.
For independent fair signs with sum $B_j$ in the first
$j$ trials, put
$$
 V_j=b-\gamma j+(\theta/2)B_j,\qquad
 \tau=\min\{j\ge0:V_j\le R\},
$$
with $R$ large and fixed, $b>R$. That estimate couples
a uniform input $W$ through $2^b$ to the walk and an
integer $1\le Y\le2^R$ such that except with probability
$O(1/R)$, uniformly in $b$,
$$
           T^n W=T^{n-\tau}Y\qquad(n\ge\tau+C R^{1/8})
$$
for an absolute constant $C$.

Since $3^5<2^8$, we have $\gamma>1/5$. Fix
$1/\gamma<\lambda<5$ and take $j=\lfloor\lambda b\rfloor$.
Then $\Pr(\tau>j)\le\Pr(V_j>R)=O(1/b)$, since
$\mathbb E B_j^2=j$ and $R-b+\gamma j$ grows at least
linearly in $b$. By convergence the finitely many
starts through $2^R$ reach one by some time $m_R$.
For large $b$ we have
$n_U-1-j\ge\max(m_R,C R^{1/8})$. On success with
$\tau\le j$ the site of $W$ at $n_U-1$ is therefore
one or two, giving a visit to one by $n_U$. Restricting
from $2^b$ to $4U$ costs a bounded factor in proportion.
First send $U$ to infinity, then $R$ to infinity.
This proves the asserted $o(U)$ without requiring any
growth estimate for $m_R$.

## 3. Making integer pairs

For (A) let $\nu_m=M_n((0,m])$ at a common time $n$,
and let $\nu'_N=M_n((3N,4N])$. If the populations
with a given label $Z_n$ are $a,b$ on the left and
the tripled right, exactly $\min(a,b)$ can be paired
at this label. Since the total populations are both
$3N$, the least unmatched fraction at this time is
$$
 d(\nu_{3N},\nu'_N)=4d(\nu_{3N},\nu_{4N}),\qquad
                   \nu_{4N}=(3\nu_{3N}+\nu'_N)/4 .             \tag{4}
$$
Use (3) with $I=(0,3N]$. Choose $n$ sufficiently late
for the whole finite list through $4N$, or take $n_N$
and use the late count from Section 2. This proves
the two bounds for (A). For fixed $N$ all pairs in
these lists that ever synchronize do so by a finite
common time, by persistence and finiteness of the lists.
Then (4) also gives the unrestricted optimum.

For (B) let $b=\log X$. Partition from $X/b$ upward
using successive endpoints in ratio $1+1/b$, stopping
at the first endpoint at least $X$. Use intervals
open on the left and closed on the right. For the
range $X<x\le2X$ start at $X$ and stop at the first
endpoint at least $2X$. In each case the dilated
intervals are disjoint and lie below $4X$ for large
$X$. Each original interval $I$ has length at least
$X/b^2$, so the first error in (3) is $O(1/b)$
uniformly. At either the prescribed time $n_X$ or a
common sufficiently late time the hypothesis on $n$
holds for every interval.

Let $a$ be the number of inputs in $I$, $a'$ that
in $(4/3)I$, and $P,Q$ their laws of $Z_n$. Here
$a'\ge a$ for large $X$ since the excess in lengths
is $|I|/3$. The number of unmatched inputs in $I$
when pairing within labels is at most
$$
 \sum_z\big(aP(z)-a'Q(z)\big)_+\le a\,d(P,Q),
                  \qquad r_+=\max(r,0).
$$
By (3) the contribution of late visits to this bound
is at most the number of late inputs in the dilated
interval. Summed over the intervals this is zero at a
sufficiently late time and $o(X)$ at $n_X$. The other
errors sum to $O(X/b)$, including discarding inputs
through $X/b$ in the first range. Discard any pairs
with first input past the desired upper endpoint.
For every remaining pair,
$$
       \frac{4/3}{1+1/b}\le\frac yx\le\tfrac43(1+1/b).
$$
This proves (B) with the claimed errors.

Condition (B) implies (C) with $p=q$ the common time
and $H=1$, by continuity of the logarithm at $4/3$.
Also if $x$ visits one at $p$, take $y=x$, $q=p+2$.
The difference $J_p(y)-J_q(x)$ is $-1$, giving (1)
exactly with $j=1$.

## 4. The logarithmic correction

Now remove the convergence assumption. Two positive
integers are in the same *component* if their paths
meet, allowing separate times. This is an equivalence
relation because two paths that meet have the same
tail from the meeting. A component either feeds one
cycle or has no repeated sites along any forward
path. In the latter case each path eventually leaves
every bounded set.

At an odd departure $u$ the actual growth ratio is
$(3/2)(1+1/(3u))$. Write
$$
 e_n(x)=\sum_{\substack{0\le i<n\\T^i x\ {\rm odd}}}
                \log\left(1+\frac1{3T^i x}\right).
$$
Then
$$
         \log(T^n x)=\log x-n+\theta J_n(x)+e_n(x).             \tag{5}
$$

We need a uniform tail estimate. For some $\beta>0$
and every finite or infinite forward segment of
distinct sites,
$$
                  \sum_{u>R}\frac1u=O(R^{-\beta}),              \tag{6}
$$
where the sum is over its sites above $R$. In
$[2^m,2^{m+1})$ the parities of $m$ steps give
each word once by Section 1. With $a=11/20$, the
fraction having more than $am$ odd steps is at most
$$
         \left(2^{-a s}(1+2^s)/2\right)^m
$$
for any $s>0$, by averaging $2^{s(J_m-am)}$. For
small fixed $s>0$ the base is strictly below one,
since its derivative at zero is $(1/2-a)\ln2<0$.
Except for at most the last $m$ sites of the segment,
the other sites in this shell have distinct images
$m$ steps later, all at most $2\cdot3^{am}+(3/2)^m$
by the affine formula. Since $a\theta<1$, the count
in each shell is $O(2^{(1-\beta)m})$ for some
$\beta>0$. Multiplying by $2^{-m}$ and summing proves
(6), including a partial first shell.

In a component $C$ with a cycle, let $v_C$ be its
least odd cycle site. Put $e(x)=e_{\tau(x)}(x)$
where $\tau(x)$ is the first time at $v_C$, possibly
zero. In a component without a cycle use the infinite
sum $e(x)$, convergent by (6). By (2) of
[[theory/models_computation/tao_power_rate/L13826_null_inverse_sections/_index|L13826]]
the closure of the values $2^{-e(x)}$ on odd starts
has length zero and is bounded away from zero.
Indeed these are the reciprocal products up to the
specified odd site or forever. Halving an even input
does not change $e$, so the same holds on all starts.
Taking the negative binary logarithm, Lipschitz on
that compact positive range, gives compact null
closure for $e$.

In a cyclic component use the length $\ell_C$ and odd
count $k_C$ of one lap and put
$$
          a_C=\ell_C-\theta k_C,\qquad
          G_C=\mathbb R/a_C\mathbb Z .
$$
A lap has an odd departure since halving always
decreases an even input. By (5) the correction for
a lap is $a_C>0$. A cycle missing one has
$$
         2^{\ell_C}=\prod_{u\ {\rm odd\ on\ the\ cycle}}
                             (3+1/u)<4^{k_C}.
$$
Hence $L/a_C$ is irrational on such a cycle.
Indeed $\theta$ is irrational by unique factorization,
and $2-\theta=r(\ell_C-\theta k_C)$ for rational $r$
would force $\ell_C=2k_C$.

For an acyclic component take $G_C=\mathbb R$.
Use the usual distance on the line and the shortest
distance modulo $a_C$ on a circle. Denote the image
of $e(x)$ in $G_C$ by $\bar e(x)$ and interpret real
summands there by projection. The closed set
$$
                   K'=\overline{\{\bar e(x):x\in C\}}
$$
is compact and null, since projection of a bounded
null set to the circle preserves nullity and the
real closure is compact.

In $G_C$ one has $e_n(x)=\bar e(x)-\bar e(T^n x)$.
This follows by splitting the sum, with each complete
lap contributing zero in the group if the path passes
the chosen site. Subtract (5) at a meeting $T^p y=T^q x$
to obtain
$$
 \log(y/x)+q-p+\theta(J_p(y)-J_q(x))
                     =\bar e(x)-\bar e(y)\quad\text{in }G_C.    \tag{7}
$$
In particular $\log x+\bar e(x)$ is constant on
each synchronization class.

## 5. Averages on a component

Fix any component $C$. Let $P(x)$ be the site at the
first minimum of $2^{h/128}T^h x$ over $h\ge0$. This
minimum exists since the expression tends to infinity.
For $x$ uniform through $X$, the law of $P(x)$ converges
in total variation to a probability $\pi_*$ by
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]].
The site $P(x)$ belongs to $C$ exactly when $x$ does,
so $C$ has natural density $d_C=\pi_*(C)$. Missing
$[1,R]$ implies $P(x)>R$, so the upper density of
such inputs is at most $\pi_*((R,\infty))$.

Every component contains an odd $w$ prime to three.
Remove any factors of two and take one odd return,
the odd part of $3u+1$ from the resulting odd $u$.
For every fixed odd $w$ prime to three,
[[theory/models_computation/tao_power_rate/L13782_first_visits_in_ternary_classes/_index|L13782]]
at precision zero gives at least $X/(D_0w)$ odd
starts in $(X/4,X)$ visiting $w$ once $X\ge D_0w$,
with $D_0=2^{2^{256}}$. These odd returns occur
on the shortcut path. Taking $w\in C$ gives $d_C>0$.

For any continuous complex function $g$ on $K'$ the
limit
$$
      \Lambda(g)=\lim_{X\to\infty}\frac1X
                   \sum_{\substack{x\le X\\x\in C}}g(\bar e(x))
                                                                  \tag{8}
$$
exists. To see this, fix a large integer $R$ including
all cycle sites of $C$ when present. On a first visit
to $[1,R]$ at $z$, replace $\bar e(x)$ by $\bar e(z)$.
Use the term $g(\bar e(z))$ if $z\in C$, and zero
otherwise or if there is no visit. The resulting mean
has a limit by the first-target law under (1) of
[[theory/models_computation/tao_power_rate/L13807_sharp_joint_first_arrivals/_index|L13807]].
Indeed a finite target set has only finitely many
occupied dyadic shells, so the required sum
$\sum_{m\ge0}\sqrt{(1+m)n_m/2^m}$ for its shell
populations $n_m$ is finite. The law includes a
separate label for nonentry.

The path before first entry is distinct and above
$R$, so the replacement moves the correction by at
most $O(R^{-\beta})$ by (6) and
$\log(1+1/(3u))\le1/(3u\ln2)$. Uniform continuity
makes this error in $g$ tend to zero. The omitted
terms cost in upper limit at most
$\|g\|_\infty\pi_*((R,\infty))$. Taking $X\to\infty$
first at each fixed $R$ and then $R\to\infty$ proves
(8) by the Cauchy criterion. In particular $\Lambda$
is positive, linear and $\Lambda(1)=d_C$. The mean
in (8) over $X<x\le2X$, still divided by $X$, has
the same limit by subtraction.

## 6. An obstruction to matching the lists

Suppose $C$ misses one. We can choose a real frequency
$\xi$ such that the function
$\chi(t)=\exp(2\pi i\xi t)$ is well defined on $G_C$
and
$$
                  \Lambda(\chi)\ne0,\qquad \chi(L)\ne1 .        \tag{9}
$$
On the line take $\xi\ne0$ sufficiently small. The
characters tend uniformly to one on $K'$ and $L>0$.
On the circle use $\xi=k/a_C$ with $k$ a nonzero
integer. Then $\chi(L)\ne1$ by irrationality.
If all such characters had zero mean, take a point
$t_0$ outside $K'$ and consider
$$
       F_m(t)=\frac1m
           \left|\sum_{r=0}^{m-1}
             \exp(2\pi i r(t-t_0)/a_C)\right|^2 .
$$
Expanding the square gives constant term one and
only the indicated nonzero frequencies otherwise.
Thus $\Lambda(F_m)=d_C$. But the geometric sum
is bounded uniformly on $K'$ by separation from
$t_0$, so $F_m=O(1/m)$ there, a contradiction.

Set $f(x)=\chi(\log x+\bar e(x))$ on $C$ and zero
outside it. By (7) and membership in the same component
at a meeting, $f$ is constant on each synchronization
class. Its modulus is at most one. Put $s=2\pi i\xi/\ln2$,
so $\chi(\log x)=x^s$ with the real natural logarithm
in this power. Then
$$
       A_X=\frac1X\sum_{x\le X}f(x)
                = X^s\frac{\Lambda(\chi)}{1+s}+o(1).           \tag{10}
$$
Indeed, after dividing by $X^s$, the extra factor in
(8) is $(x/X)^s$. Subtract the limits on two initial
intervals to treat any fixed subinterval of $(0,1]$
for $x/X$. Step functions then give the integral of
$u^s$ on $[\alpha,1]$ for $0<\alpha<1$, multiplied
by $\Lambda(\chi)$. The omitted contribution is at
most $\alpha$. Let $\alpha$ decrease to zero and use
$\int_0^1u^s\,du=1/(1+s)$.

By (9) and (10),
$$
        |A_{4N}-A_{3N}|
           \ \longrightarrow\
        \frac{|\Lambda(\chi)|}{|1+s|}\,|\chi(L)-1|>0.
$$
If a fraction $u$ is unmatched on each list in (A),
the two list means differ by at most $2u$ since
every matched pair cancels. The mean on the right
is $4A_{4N}-3A_{3N}$, so $4|A_{4N}-A_{3N}|\le2u$.
This proves the positive lower limit for the minimum
unmatched fraction, even with separate synchronization
times for different pairs.

## 7. Partners with separate meeting times

Continue with a fixed component $C$ missing one. Inside
$K'$ take the compact null subset
$$
              K=\overline{\{\bar e(w):w\in C,\ 3\nmid w\}} .
$$
It is nonempty by Section 5. We prove two properties.
It has no isolated points, and every open set meeting
$K$ contains $\bar e(x)$ for a positive lower density
of inputs $x\in C$.

It suffices first to work near $\bar e(w)$ for a fixed
odd $w\in C$ prime to three. Initial halvings preserve
the correction. There are arbitrarily large integers
$g$ with $2^g w\equiv4\pmod9$ since the powers of two
run through $1,2,4,8,7,5$ modulo nine. Then
$$
                   v=(2^g w-1)/3
$$
is odd, positive and prime to three. Its next odd site
is $w$. Hence $v\in C$ and
$$
          \bar e(v)-\bar e(w)=\log(1+1/(3v))\quad\text{in }G_C.
$$
These increments tend to zero and are nonzero even
modulo $a_C$ for all large $v$ in the cyclic case.
Every neighborhood of each such $\bar e(w)$ thus
contains another point of $K$. These values are dense
in $K$, excluding any isolated point.

For a large integer $R$ choose such a $v$ that no
forward path from $[1,R]$ visits. Indeed, on each of
these finitely many paths only finitely many distinct
odd sites can have next odd site $w$. There is at
most one before the first occurrence of $w$, and
a repeated occurrence of $w$ makes the subsequent
path periodic. Thus only finitely many choices are
excluded. All inputs visiting $v$ now have distinct
sites above $R$ before their first visit to $v$.
By (6) and the single odd departure from $v$ to $w$,
their corrections lie within $O(R^{-\beta}+1/v)$
of $\bar e(w)$ in $G_C$. Choose $R$ and then $v$ to
fit any prescribed neighborhood. For this fixed $v$
the visit bound of Section 5 supplies a positive lower
density of such inputs. This proves the second property
for every open set meeting $K$.

The difference $K'\setminus K$ is countable. For any
input divisible by three remove initial halvings to
get an odd multiple $u$ of three. Its next odd site
is prime to three and the extra correction is
$\log(1+1/(3u))$. Thus as $u\to\infty$ the distance
to $K$ tends to zero. Any limit outside $K$ comes
from bounded $u$ along a subsequence, hence is one of
the countably many values already attained.

Fix $H\ge1$. Some $t\in K$ must satisfy
$$
                      t-jL\notin K\quad(1\le j\le H).          \tag{11}
$$
Otherwise, starting from any $t_0\in K$ we could choose
integers $0=n_0<n_1<\cdots$ with gaps at most $H$ and
$t_0-n_i L\in K$ for every $i$. On the line this violates
boundedness. On the circle the full sequence
$t_0-nL$, $n\ge0$, would lie in the closed null set
$$
                        \bigcup_{j=0}^{H-1}(K-jL),
$$
by using the last $n_i\le n$. Yet this sequence is
dense. For every $m\ge2$, two of the first $m+1$
terms lie in the same one of $m$ equal arcs. Their
index difference gives a positive number of steps
whose displacement is nonzero by irrationality and
has length at most $a_C/m$. Repeating this displacement
in its own direction comes within $a_C/m$ of every
point before completing a turn. This proves density
and hence (11).

The points satisfying (11) form a nonempty relatively
open subset of $K$. We may avoid all points there
with $t-jL\in K'\setminus K$ for any allowed $j$.
Indeed this excludes only countably many points.
To avoid a countable list, start inside the open
subset and choose successively nonempty relatively
open sets in $K$ with closures inside the preceding
set, each closure avoiding the next listed point.
This is possible since no point is isolated.
Compactness gives a point in all the closures.

For the resulting $t$, all $t-jL$ have positive
distance from $K'$. By finiteness of the choices,
some neighborhood $U$ of $t$ and $\eta>0$ satisfy
$$
        \operatorname{dist}(z-jL,K')\ge\eta
                 \qquad (z\in U,\ 1\le j\le H).
$$
There is positive lower density of inputs $x\in C$
with $\bar e(x)\in U$. This conclusion holds on
$X<x\le2X$ as well. Take a continuous function on
$K'$ between zero and one supported in $U$ and equal
to one on a smaller neighborhood of $t$, for example
a piecewise linear cutoff in the distance to $t$.
Its limit (8) is positive by the lower density on the
smaller neighborhood. The same limit holds on the
second range by Section 5.

For every such $x$ any meeting partner $y$ belongs
to $C$, so $\bar e(y)\in K'$. By (7) the absolute
real error in (1) is at least the distance in $G_C$
between $\bar e(x)-jL$ and $\bar e(y)$, hence at
least $\eta$. This works simultaneously for all
partners, times and allowed $j$. Thus (C) is
impossible on any sequence if convergence fails.
Together with Sections 3 and 6 this proves all
three equivalences.
