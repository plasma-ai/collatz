---
name: theory/g2_divergence/L14021_first_crossing_curve/_proof
desc: |
  Resolve single changes by their denominators. For the full
  curve, keep the correction on each strict arrival.
tags: []
sources: []
created: 2026-12-16T18:17:26Z
updated: 2026-12-16T18:17:26Z
---

# theory/g2_divergence/L14021_first_crossing_curve/_proof

[[theory/g2_divergence/L14021_first_crossing_curve/_index|..]]

***

## 1. The single-date test

Use the definitions in the [[theory/g2_divergence/L14021_first_crossing_curve/_index|statement]].
For consecutive grid points $t,t+d$, the signed contribution
of $y$ to $B_n(t)-B_n(t+d)$, before weighting, is
$$
       [D_n(y)\in[t,t+d)]-[D_{n+1}(y)\in[t,t+d)].
$$
Thus a halving contributes zero, including when the common
endpoint lies exactly at $t$.

### Large starts in one cell

For $j=n,n+1$, a change requires $D_j(y)\in[t,t+d)$.
On $2^k\le y<2^{k+1}$ with $k\le n$, group by $(a,v)=(J_k(y),T^k y)$.
Then
$$
              D_j(y)=y\,\frac{3^a D_{j-k}(v)}{2^k v}.
$$
The coefficient, if the cell is hit, exceeds $2^{-b-k-1}$.
Thus at most three integers per group fit. There are at most $k+1$
possible counts per endpoint. Also $T^i y\ge2^{k-i}$ through $k$,
so $v\le2\exp(1/3)3^a$ by the product bound
$\sum_{i<k}1/(3T^i y)\le1/3$. The first $k$ parities occur once
each on the full octave, by lifting the start by $2^i$ to change
the next parity after $i$ steps. Therefore
$$
 \sum_{2^k\le y<2^{k+1}}\sqrt{T^k y}\ll(1+\sqrt3)^k.
$$
Having $R$ distinct positive endpoints costs at least
$\sum_{l=1}^R\sqrt l\ge(2/3)R^{3/2}$ in this sum.
With $r=(1+\sqrt3)^{2/3}/2<1$, the sum of absolute changes
from $y\ge 2^K$ in any one cell is consequently
$$
                       O((K+1)r^K).
$$

### Resolving the sign

Take $K=b$. Among odd inputs less than $2^K$, two endpoints
$D_i(u),D_j(v)$ in the same cell, $i,j\in\{n,n+1\}$, must coincide
for all sufficiently large $n$. Otherwise order them by
$a=J_i(u)\le J_j(v)$. Clearing denominators gives distance at least
$$
 \frac{3^a}{2^{n+1}T^i u\,T^j v}
  =\frac{2^{i-n-1}D_i(u)}{u T^j v}
  \ge\frac{2^{-b-1}}{2^{2K}(3/2)^{n+1}} > d .
$$
Here $T^j v+1\le(3/2)^j(v+1)$ and $2^{1/3}(3/2)<2$.
A nonempty interval has upper endpoint of valuation $-n$ at two
because $y,T^n y$ are odd. Its lower endpoint has valuation at most
$-n-1$. Consequently the two types cannot occur in the same cell
at these small starts. At a cell containing an upper endpoint its
whole weight counts as a drop, even if the endpoint is the left
grid point. Contributions from larger starts are exponentially
small by the large-start estimate.

### The separating speed

A fixed start reaching one has $D_n\ll_y (3/4)^{n/2}=o(2^{-b})$
from the ordinary lap. Given convergence, discard $y\ge 2^{K_0}$
by the large-start estimate at any fixed $K_0$. Let $n$ tend
to infinity on the remaining finite list, then increase $K_0$.
This proves $Q_n\to0$.

Conversely every odd departure of a miss is at least three.
Thus $(9/10)^n\le D_n(x)\le D_1(x)<1$ for $n\ge1$ and odd $x$
missing one. Since $(9/10)^6>1/2$, its upper endpoint at each
late odd departure lies in a full cell. The separation argument
gives the asserted exponential error because $x<2^K$ eventually. Finally
$1\le T^N x\le x(10/3)^{J_N(x)}/2^N$. This proves the mean
bound by counting the odd departures.

For a distinct segment of odd departures above one, order
them increasingly. The $j$th is at least $2j+1$, so
$-\ln D_n\le\sum_{j=1}^n1/(3(2j+1))\le\ln(2n+1)/6$.
On escape this puts every late upper endpoint above
$(2n+1)^{-1/5}$, with more than one cell to spare. Also
$J_n(x)\ge n\log_3 2-O_x(1+\ln n)$ by the product formula.
On every periodic basin the product decays exponentially
from some date on. A cycle outside $\{1,2\}$ has more
than half its sites odd by the growth bound over a lap.
For every $n$ some odd site on that cycle is still odd at
date $n$, by intersecting the two sets of positions.
The lower estimate holds eventually for that whole finite
list of starts. This proves the separate tests in the statement,
using the same large-start bound in each direction.

### Rates

Suppose every path hits one by $C x^a$ steps, $a>0$.
For large $n$, starts through $(n/(16C))^{1/a}$ reach
the ordinary cycle by date $n/16$. Their products
are $O((3/4)^{7n/16})=o(2^{-b})$. Applying the large-start
estimate to the remaining octaves gives a power saving in $n$.

Conversely suppose the mean through $N$ is $O(N^{-\eta})$
for some $\eta>0$. For a positive odd $x\le2^{N/1000}$
missing one through $N$, at least
$p(N-\log_2 x)-N/2-O(1)\gg N$ dates in the second half
have odd departures. For these $n$, $x<2^b$ and
$1-D_n(x)\ge1/(3x+1)>2d$ for all large $N$.
The lower threshold and separation proof apply uniformly,
giving a mean at least $c_0/x-O(2^{-\epsilon N/2})$
with $c_0>0$ absolute. Thus $x\gg N^\eta$, also true
when $x>2^{N/1000}$. This gives a polynomial hitting time
bound on odd starts. The initial halvings cost at most
$\log_2 x$ on an arbitrary start.

## 2. The marked arrival law

Put $\sigma=1/128$. A strict arrival to $z$ at $k$ means
$T^k x=z$ and $T^i x>2^{\sigma(k-i)}z$ for every $0\le i<k$.
Let $\mu_{z,k}$ place mass $1/x$ at $D_k(x)$ for each such $x$,
including the empty path for $k=0$. Use zero measures for $k<0$.
Write $P(x)$ for the first site minimizing $2^{\sigma i}T^i x$
over $i\ge0$, $h(x)$ for its date and $D=\{z:P(z)=z\}$.
Use the limiting head law $\pi$ of
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]].
The mass of $\mu_{z,k}$ is $G_z(k)/z\ll1/z$ and tends to
$\kappa_z/z$, equal to $c\pi(z)$ on $D$, by
[[theory/g2_divergence/L14006_first_entry_clocks/_proof|L14006, (4) and (6)]].

There is an atomless limit $\mu_z$ with, for all $k\ge0$,
$$
 \sup_{0\le v\le1}
 |(\mu_{z,k}-\mu_z)([0,v])|\ll z^{-1}(1+k)^{-8}.                \tag{1}
$$
Adapt
[[theory/g2_divergence/L14003_odd_and_shortcut_counts/_proof|L14003, Section 1]]
with the extension in L14006 Section 1 to periodic and even
targets. Use the symbols of that comparison locally, so $B_i$
in the next two paragraphs denotes the inverse product.
Restrict the strict odd row $K_i(h)$ to
$D_h(x)\le v$, so in its notation $D_h(x)=1/B_i=w_i x/z$.
For the empty word the mark is the indicator of $1\le v$.
In the comparison of $K_{j+1}$ with $K_j*P$ freeze this mark
as well as $B$ at $p=j-q$ with $q=\lfloor\sigma j/1000\rfloor$.
The mark can change only when
$$
                   |w_p x_p/z-v|\le C2^{-\sigma p}/z .
$$
Indeed the tail of the sum of reciprocals over further strict
inverse departures is bounded by the geometric tail on the right.
For fixed duration $h=H_p\le10p$, the distinct integral starts
in this window number at most $1+2C2^{-\sigma p}/w_p$.
The combined weight is $O(2^{-\sigma p})$ because
$w_p<2^{-\sigma p}$ and the $B$ factors are bounded. Larger
durations cost $O(6^p(3/4)^{10p})$ by the gap moment bound.
Extending by up to $q+1$ inverse gaps costs at most a constant
times $3^{q+1}$ on these bounds by dropping integrality for the
weights and using the product bound on strict words. This still
leaves exponentially small error. The independent gap costs one.

The discarded prefixes of L14003 have the same positive majorant.
The common frozen mark is bounded by one before applying the extra
digit estimate on retained prefixes
as in [[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_proof|L13814, proof (6)]]. Thus the marked difference row
has duration norm $O((1+j)^{-9})$ uniformly in $v,z$. The geometric
duration tail is unchanged. Initial halvings preserve the product.
Summing the convolution as in L14003 gives a common limiting distribution
function with the error in (1) upon dividing by $z$. At fixed $k$ an
atom has weight at most $(k+1)2^{-k/128}/z$ since prescribing the
odd count and product fixes the start. Hence the limiting distribution
function is continuous and is the distribution function of an
atomless measure $\mu_z$ on $[0,1]$, extending the finite
distribution functions to the real line by constancy off
the interval. This proves (1).

## 3. First crossings with no cap on the source

For $0<t<1$ first allow all positive starts in $W_n$, calling
the sum $\widetilde W_n$. It is finite by the affine formula
in Section 4. Let $l_z$ be the last date before the first failure
of $2^{i/128}T^i z\ge z$, or infinity on $D$. Put
$D_\infty(z)=H(z)=\lim_jD_j(z)$.

On the full sum at date $n$, take the first tilted minimum through
$n$, say at date $n-j$ with value $z$. For $0\le j\le l_z$
put $I_j(z,u)=(uD_{j+1}(z),uD_j(z)]$. The exact unrestricted sum is
$$
 \sum_{z\ge1}\sum_{j=0}^{l_z}\int {\bf1}_{I_j(z,u)}(t)
                                    \,d\mu_{z,n-j}(u).            \tag{2}
$$
Indeed a strict prefix followed by $j$ admissible steps has this
first tilted minimum, and the multiplier corrections multiply.

Replacing the measures in (2) by $\mu_z$ and including all
$j\le l_z$ gives, by disjointness of successive intervals,
$$
 U(t)=\sum_z\int{\bf1}_{uD_{l_z+1}(z)<t\le u}\,d\mu_z(u).       \tag{3}
$$

For both (2) and (3) the contribution per $z$ is $O(1/z)$,
uniformly in $t$. Indeed for fixed $t$ the mark intervals
$[t/D_j(z),t/D_{j+1}(z))$ are disjoint. For (2) apply (1)
using left limits on the intervals, summing over distinct
incoming lengths $n-j\ge0$.

Sites maintaining the tilt for at least
$\lfloor(\log_2 z)/2\rfloor$ steps have summable reciprocals.
In $[2^l,2^{l+1})$ use $k=\lfloor l/2\rfloor$. The first $k$
parities are fair on the full octave. The step product estimate
from Section 1 and tilt survival give
$J_k\ge127k/(128\log_2 3)-O(1)$, so the surviving proportion
decays exponentially by the binomial tail.
For sites failing earlier, all strict prefix products are at
least $\exp(-C/z)$ by the geometric lower bound on the sites
along a strict word. This also holds on the limiting support.
All departures through $l_z$ from $z$ are at least $\sqrt z$.
The total product is therefore at least
$\exp(-C'(1+\log z)/\sqrt z)$. Thus on compact interior
intervals only finitely many such sites contribute.

### Cancellation of all finite tilt records

The contribution of $z\notin D$ in (3) equals
$$
              \sum_{v\in D}\int{\bf1}_{u<t\le1}\,d\mu_v(u).
                                                                  \tag{4}
$$
To see this first use $\mu_{v,k}$ on the right and
$\mu_{z,k-h(z)}$ on the left. Count the paths whose **global**
first tilted minimum is at $k$. The right side charges every
threshold crossed strictly before that site. Until that date
the earlier strict tilted records divide the path into consecutive
pieces. A record at $z$ lasts $l_z+1$ departures, ending at the
first strictly lower tilted value, with the last piece ending
at $k$. Equality at later dates creates no new record.
The threshold intervals of these pieces partition $(D_k(x),1]$.

Conversely a strict prefix of duration $k-h(z)$ to $z\notin D$
makes $z$ such a record on a path whose global first tilted minimum
is at date $k$. Its interval is exactly the interval charged on
the left. This proves the finite identity. For fixed $t$, the same summable majorant as
for (3) and the summability of $1/v$ on $D$ allow passage to the
limit by (1). This proves (4).

Join the intervals in (4) to the infinite-head terms of (3).
The result is
$$
                 \sum_{z\in D}\int{\bf1}_{uH(z)<t\le1}\,d\mu_z(u).
                                                                  \tag{5}
$$
Since the masses sum to $c$, this gives $U=W$ with $\eta$ the image
of the escaping part under $(z,u)\mapsto uH(z)$. Indeed on periodic
basins the product tends to zero, while on escape all departures
are distinct and above one. The finite products before the head
times $H(z)$ on every escaping path are at least $20/29$ by
[[theory/g0_cycles/L13889_distinct_odd_product/_index|L13889]].
Their closure is null by
[[theory/models_computation/tao_power_rate/L13826_null_inverse_sections/_index|L13826]]. Both support conclusions pass
to the limit. Invariance transfers component densities to $\pi$.
The escape part has no atoms by (1) and
$H(z)>0$ for escaping $z$. Thus $W$ is continuous on $(0,1)$
and $W(1-)=c$.

### The contributions of fixed starts

Fix any $0<a<1$. Given $\epsilon>0$ there is a fixed finite
set $F$ of escaping starts such that, for all sufficiently
large $n$, uniformly for $a\le t<1$ and $s=t/(1-t)\le2^{9n/10}$,
$$
 \left|\widetilde W_n(t)-W(t)-R_n^F(t)\right|\le\epsilon.        \tag{6}
$$
Here $R_n^F$ keeps just the terms of $F$ in the crossing sum.

Keep the sites $z$ surviving the tilt through
$\lfloor(\log_2 z)/2\rfloor$ in (2) separate. Their reciprocal
mass is summable. Both the unrestricted finite rows and the limiting
rows are bounded individually by $C/z$, uniformly at all interior
thresholds, by (1) and disjointness of the limiting mark intervals.
For any fixed finite list of these sites the following argument
works up to one. For each retained site the sum of errors from
$k=n-j\ge K$ can be made arbitrarily small uniformly by taking
$K$ large. The omitted limiting-row terms $j>n-K$ have vanishing
mass uniformly on the stated range. On a periodic basin
$D_j(z)\to0$. On escape, membership requires $u$ in an interval
with ends bounded by $t/D_{n-K}(z)$ and $t/H(z)$. Its length tends
uniformly to zero and the limiting measure is nonatomic.

The remaining finite rows have $k<K$. For large $n$ they consist
of a fixed finite list of strict prefixes into the retained $z$
with $l_z=\infty$. Any finite $l_z$ is eventually exceeded.
A periodic continuation contributes nothing for large $n$.
The others are escaping starts, counted once by their first global
tilted cut. To include a prescribed finite list simply retain their
global heads and take $K$ above their cut dates. This handles the retained sites.

For sites failing the tilt earlier, $l_z<\lfloor(\log_2 z)/2\rfloor$. The strict
prefix product and the forward product through $l_z+1$ together
are at least $\exp(-C(1+\log z)/\sqrt z)$, including on the support
of the limiting row. For $z>2^{19n/10}$ this exceeds $t$ for all
large $n$, so both crossing rows vanish. For the remaining sites
$j\le l_z<19n/20$. All incoming lengths $k=n-j$ exceed $n/20$.
Consequently (1), summed over these $j,z$, costs
$O(n^{-7}\sum_{z\le2^{19n/10}}1/z)=O(n^{-6})$.
Together the limiting rows give $W(t)$ at every interior $t$.


## 4. Restoring the input cap

We show for every fixed $a>0$ that on $a\le t<1$ the
finite sum satisfies the approximation
$$
 W_n(t)=W(t)-cP_n(s)+R_n^F(t)+O(\epsilon),
 \qquad P_n(s)=\Pr(3^{Z_n}<s),                              \tag{7}
$$
where $Z_n$ is binomial with parameters $n,1/2$. We take $a<1$.
The finite list can include any prescribed escaping starts.
Writing $e_i$ for the parity at $i$, the affine recurrence gives
$$
 D_j(x)=\frac{x}{x+C_j},\qquad
 C_j=\sum_{i<j} e_i 2^i/3^{J_i+1}.
$$
A crossing requires $s C_n\le x<s C_{n+1}$.
Since $C_{n+1}\le\sum_{i=0}^n2^i/3<2^n$,
the tail $x>2^n$ is empty when $s<1$.

### Subtracting the upper tail of the inputs

We prove that the sum over $x>2^n$ is $cP_n(s)+o(1)$ uniformly
for $1\le s\le2^{9n/10}$. This calculation uses only parity coding.

Write $T^n x=3^{J_n}x/2^n+U_n$ on each length $n$ word, with
$U_0=0$. Only words with the next bit odd contribute. Each of
the $2^n$ words with this additional bit specifies one class modulo
$2^{n+1}$. Set $S=s/3^{J_n}$. In the coordinate $u=x/2^n$ the
crossing and tail conditions are exactly
$$
        u>1,\qquad S U_n\le u<S(U_n+1/3).                     \tag{8}
$$
Indeed $D_n=x/(x+2^n U_n/3^{J_n})$, and the odd step adds
$2^n/3^{J_n+1}$ to the correction in that denominator.
The tail is the expectation over fair independent first $n$ bits of
$\sum 1/u$ in (8) on the prescribed lattice of spacing two.

For $U_n>0$ put $g(U_n)=\tfrac12\ln(1+1/(3U_n))$.
The lattice sum differs from the integral with density $1/2$
on the same interval by $O(1/\max(1,S U_n))$ by monotonicity,
including all endpoint conventions. In particular it is bounded
by $C+g(U_n)$, and equals $g(U_n)+O(1/(S U_n))$ when $S U_n>1$.
The all-even word costs $O(2^{-n}(1+\ln s))$ in expectation.

Under reversal of the bits, keeping their sum $J_n$, the law of
$U_n$ is that of
$$
     V_n=\sum_{l=1}^n \frac{e_l3^{e_1+\cdots+e_{l-1}}}{2^l}
$$
for independent fair $e_l$. These partial sums increase almost
surely to $0<V<\infty$ by negative mean log multiplier.
On nonzero sums the first one at index $L$ gives $V_n\ge 2^{-L}$.
Thus $g(V_n)$, defined as zero at zero here, tends in mean to
$g(V)$ by domination by $C(1+L)$.

These facts allow $V_n$ to be restricted to $[a,A]$ at arbitrarily
small expected cost, for suitable $0<a<A<\infty$ and large $n$.
On this set (8) is empty for sufficiently small $S$ and has
arbitrarily small integral error for sufficiently large $S$.
Every fixed intervening range of $\log S$ has probability
$O_{a,A,\epsilon}(1/\sqrt n)$ uniformly in $s$, by the maximum
binomial atom. The tail therefore equals
$$
       \mathbb E[g(V)\,{\bf1}_{3^{J_n}<s}]+o(1)
              =\mathbb E[g(V)]P_n(s)+o(1).
$$
For the second step first approximate $g(V)$ in mean by
$g(V_l)$ for a fixed $l$. Conditioning on the first $l$ bits
changes the binomial distribution function by $O_l(1/\sqrt n)$
uniformly, by the same atom bound. Send $l$ to infinity.

Finally $\ln V$ is integrable. The negative part is controlled by
$L$ and the positive part by a small positive moment since
$\mathbb E[(3^{e_1}/2)^p]<1$ for small $p>0$, using subadditivity
on the series. In distribution $V=(3^e V'+e)/2$ with $e$ fair
independent of a copy $V'$. Taking logarithms and expectations gives
$\mathbb E g(V)=\ln 2-(\ln3)/2=c$. This proves the tail formula.

### Very high thresholds

For $s>2^{9n/10}$ it suffices to show $W_n(t)=o(1)$ uniformly,
since $P_n(s)\to1$, $W(t)\to c$ and the finite peaks disappear.
For a start in the octave $2^k\le x<2^{k+1}$ with $k<n$,
at least one of the first $n$ inputs is odd since $x<2^n$.
Thus $C_n\ge1/3$, so a crossing requires $x\ge s/3$.
Thus $k\ge9n/10-O(1)$. On each such full octave the first $k$ bits
are fair. Outside an exponentially small fraction $J_k\le0.52k$
and an odd departure occurs in the last $0.02k$ steps, allowing
rounding by one. The correction accumulated through $k$ is then
at least $2^{0.98k-O(1)}3^{-0.52k}$. Multiplication by $s$ gives
more than $2^{k+1}$ since $0.9+0.98-0.52\log_2 3>1$.
This contradicts $D_n\ge t$. The exceptional reciprocal mass is
exponentially small after summing all the octaves. The remaining
start $2^n$ costs at most $2^{-n}$. This proves (7).

At each fixed threshold each start crosses at most once.
Thus (7) gives pointwise convergence to $W$ and uniform
convergence on compact interior intervals if there is no
escape. If $x$ escapes, $0<H(x)<1$. Choose a compact
interval with $H(x)$ in its interior and include $x$ in $F$.
At every sufficiently late odd departure the nonempty
interval $(D_{n+1}(x),D_n(x)]$ lies in that compact interval.
The uniform discrepancy there has upper limit at least $1/x$
by positivity and (7). At the upper boundary in the statement,
$W(t)\to c$ and the finite list contributes nothing eventually.
The binomial central limit theorem now gives the stated profile.

For $0<t<20/29$ a crossing with $T^n x>2$ requires a repeated
odd departure by L13889 since the path has avoided one.
The current site must then lie on a cycle outside $\{1,2\}$.
Conversely every crossing in a basin of such a cycle has
$T^n x>2$. Restrict the row argument through (6) to this
invariant set. The cap costs at most the unrestricted upper
tail already estimated, and there are no escaping starts.
This gives the stated extra-cycle limit locally uniformly.
Only $T^n x=1$ can account for the remainder since a halving
gives no crossing.

## 5. Comparing consecutive dates on the upper half

Set
$$
 M_n=\max_{i=2^{n-1},\ldots,2^n-1}
       \big(B_n(i/2^n)-B_{n+1}(i/2^n)\big)_+ .
$$
There is no weight in the threshold and no boundary subtraction
in this statistic.

If there is no escape, $M_n\to0$. If a positive odd $x$ escapes,
write $\delta_e$ for escape density. For an absolute $C>0$ put
$q=\lceil Cx\delta_e\rceil$. Then
$$
 \liminf_{N\to\infty}\frac1N
   \#\{1\le n\le N:M_n\ge1/(2xq)\}\ \ge\ \frac{\log_3 2}{q},
 \qquad
 \liminf_{N\to\infty}\frac1N\sum_{n=1}^N M_n
       \ \gg\ \frac{1}{x^2\delta_e}.                           \tag{9}
$$
An even escape is covered by its odd part. In particular a zero
lower limit of the mean suffices to exclude every escape.

### Removing the deterministic profile

Put $L_n(t)=(W(t)-cP_n(t/(1-t)))/2$. The identity
$B_n(t)=W_n(t)-W_{n-1}(t)/2$ from writing an even start as $2y$
and (7) give
$$
 B_n(t)=L_n(t)+R_n^F(t)+O(\epsilon)
 \quad (1/2\le t<1)
$$
for a fixed finite list of odd escaping starts, including any
prescribed odd escaping start. Indeed the finite list in (7) may
be enlarged by any fixed finite set of escaping starts with the
same eventual tolerance. Subtraction of additional terms only
improves the upper error. For the lower error apply (7) to a
further list containing the enlargement and use positivity.
Take all escaping starts through $2X$ and $X$ at dates $n$ and
$n-1$ respectively for a sufficiently large fixed $X$. The even
terms cancel. The error from replacing $P_{n-1}$ by $P_n$ is
$O(1/\sqrt n)$ in the uniform norm by adding one independent bit.
Thus $\|L_{n+j}-L_n\|_\infty=o(1)$ for every fixed $j$, and the
no-escape assertion follows.

### Total reciprocal weight at a single limit

For any $h>0$ the odd escaping starts with $H(y)=h$ satisfy
$$
 \sum_y 1/y\ll\delta_e.                                       \tag{10}
$$
Indeed group them by intersection of their paths. Within one
component a meeting gives
$y3^{J_i(y)}2^{-i}=y'3^{J_j(y')}2^{-j}$ by cancellation of the
positive product on the common tail. Oddness forces $i=j$.
The ratio is therefore a power of three. Their total weight is
at most $3/(2u)$ for the smallest such start $u$ in the component.
The minimum $v$ of the path starting at $Tu$ is odd, prime to
three and at most $2u$. It is its own tilted head. By L13778
$\pi(v)\gg1/u$. Distinct components give distinct heads and the
total escape mass of $\pi$ is $\delta_e$. This proves (10).
The same argument gives $x\delta_e\gg1$.

### Counting the losses

Fix $h=H(x)$. Choose $C$ so that the right hand bound in (10)
is at most $q/(8x)$. For every sufficiently large $n$ with
$T^n x$ odd choose $t_n$ on the grid in the crossing interval
of $x$, possible by the width
$D_n(x)/(3T^n x+1)\gg_x(2/3)^n$.
Then $t_n\to h$. Apply the odd approximation with absolute error
at most $1/(8x)$ and include $x$.

For all large such $n$ only the members of $F$ with limiting
product $h$ can contribute at $t_n$ on any of the dates
$n,\ldots,n+q$. Each crosses at most once at that threshold.
Thus the list contributes at least $1/x$ at $n$ and at most
$1/(8x)$ on some date $n+i$, $1\le i\le q$. The change in $L$
is at most $1/(8x)$ for large $n$. The grid is nested, hence
$$
                 \sum_{j=0}^{q-1} M_{n+j}\ge 1/(2x).
$$
In each such block a term is at least $1/(2xq)$. The set of
admissible $n$ has lower density at least $\log_3 2$ because
$D_n(x)\ge20/29$ and $T^n x\ge1$ force
$3^{J_n(x)}\ge 2^n(20/29)/x$. Sum the block inequalities
through $N-q$ and use overlap at most $q$ for the mean.
Counting the qualifying blocks with the same overlap bound
gives the frequency. Finally $q\ll x\delta_e$, proving (9).

## 6. The cumulative correction to the middle minimum

Here use the notation $A_N,L_N,a_N,\nu,\gamma,f,g$ of
[[theory/g2_divergence/L14020_middle_minimum/_proof|L14020, Sections 1, 6 and 7]].
Thus $L_N$ now counts minima of the multiplier
$\lambda_j(x)=3^{J_j(x)}/2^j$, and $f$ is the all-time ordinary
minimum. On escape let $j(z)$ be the date minimizing the
multiplier from $z$, with $g(z)=T^{j(z)}z$. Put
$$
 h_z=z\int u\,d\mu_z(u),\qquad
 \omega=\sum_{\substack{z\in D\\ z\ {\rm escapes}}}
       \frac{h_z D_{j(z)}(z)}{z}\,\delta_{g(z)} .
$$
Here $\delta_y$ is a point mass. We have $0\le\omega\le c\gamma$.
In fact $\omega\gg c\gamma$ as measures, by the lower product
bound of L13889 on every escaping path through the head.

For each fixed $y$ the coefficient $a_N(y)/y$ sums
$D_N(x)/x$ on exactly the paths counted by $L_N(y)$,
by L14020 Section 7. In its Section 6 decomposition at the
first tilted head $z$ at date $N-j$, simply replace
$G_z(N-j)/z$ by
$$
                 D_j(z)\int u\,d\mu_{z,N-j}(u).
$$
The cut, the selected index $j$ and the tests on its future
are unchanged. Indeed $D_N(x)=D_{N-j}(x)D_j(z)$ there.
For each fixed head on escape the date stabilizes at $j(z)$,
and for periodic basins the head eventually fails the test.
The limit follows by (1) and domination by $C/z$ on $D$.
This argument also applies in sum of absolute differences
through $y\le\lfloor2^{N/128}\rfloor$, extending by zero
outside. For $\lfloor2^{N/128}\rfloor<y<2^{6N}$ the positive
terms are dominated by $L_N(y)$, of total mass tending to zero
there by L14020 (11). Above this range L14020 (9) applies.
Hence, using L14020 (1) for $A_N$,
$$
 \sum_{y\ge1}| A_N(y)-a_N(y)/y-(c\nu(y)-\omega(y))|\to0.
                                                               \tag{11}
$$
Also $\sum_{y=1}^{6^N}a_N(y)/y\to\|\omega\|_1$.

### A loss at every fertile head

Call $z\in D$ fertile if $3\nmid z$. By L13778 these and
only these heads have positive $\pi$ mass. For such a
head take the two choices $3\le b\le8$ with
$2^b z$ congruent to four or seven modulo nine. Both exist
since two has order six there. Each gives $w=(2^b z-1)/3$
odd, prime to three, and comparable to $z$. Its next $b$
steps reach $z$, with intermediate sites $2^{b-i}z$ at positive
dates $i<b$. At most one choice can be on a cycle, since a
cyclic $z$ has a unique preceding odd site on its cycle.
Use a nonperiodic choice. The segment is strict, including at $w$ since
$w/z\ge7/3>2^{b/128}$. Any strict arrival to $w$ therefore gives
a strict arrival to $z$. It pays at least $1/(3w+1)$ in product
loss at the departure from $w$. Writing
$H_z(k)=z\int u\,d\mu_{z,k}(u)$, this gives, for $k\ge b$,
$$
 \frac{G_z(k)-H_z(k)}z\ \ge\
 \frac{G_w(k-b)}{w(3w+1)}.
$$
The last paragraph of L14003 Section 1 gives $\kappa_w\gg1$
using L13814. For an escaping head, $j$ its multiplier minimum
date, $g=T^jz$ and $f$ its ordinary minimum,
$$
 \frac{\kappa_z}z-\frac{h_z\lambda_j(z)}g
 \ \ge\ \frac{\kappa_z-h_z}z\ \gg\ \frac1{z^2}.                 \tag{12}
$$
This uses $z\lambda_j(z)/g\le1$. For $f\le V<g$ only the
positive term has been counted and the same lower bound holds.
As $f$ is the ordinary minimum, $f\le g$.
Thus every escaping head contributes a nonnegative cumulative
difference at every $V$, and pays (12) once $f\le V$. An extra
cycle basin contributes its positive ordinary term alone. The
ordinary basin contributes only at one.

Consequently, for $V\ge1$,
$$
 \sum_{1<y\le V}(c\nu(y)-\omega(y)) \ \gg\
 \sum_{\substack{z\ {\rm fertile,\ escaping}\\f(z)\le V}}z^{-2}
 +\sum_{\substack{z\ {\rm fertile,\ extra\ cycle\ basin}\\f(z)\le V}}z^{-1}.
$$
There is no assertion of a pointwise sign for $c\nu-\omega$.

In particular, the limiting partial sum for fixed $V$ is positive
exactly when a positive integer prime to three through $V$ misses
one. Its tail minimum gives a fertile head within the cutoff.
Conversely every contributing $f(z)$ is itself such an integer.

For an arbitrary positive start $m$ missing one, remove all initial
halvings to reach its odd part $u$. Use $u$ if prime to three,
otherwise take $Tu=(3u+1)/2\le2m$. All subsequent sites are prime
to three. The least site on this tail is odd, since even sites
halve, and gives a fertile head $z\le2m$ with $f(z)=z>1$. Hence for
every cutoff sequence $V_N\ge2m$ eventually, including infinity,
$$
 \liminf_N\sum_{1<y\le V_N}(A_N(y)-a_N(y)/y)\gg m^{-2}.
$$
For a miss entering a cycle the lower bound is $\gg m^{-1}$.
Uniformity over the cutoffs follows from (11), with no claimed
rate in $N$. Along any $V_N\to\infty$ vanishing of this sum is
equivalent to full convergence. With no miss, (11) gives zero
in the limit above one for every cutoff sequence. No upper
estimate excluding a fixed miss has been proved.
