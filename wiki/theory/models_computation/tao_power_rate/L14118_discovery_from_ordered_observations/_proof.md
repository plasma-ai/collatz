---
name: theory/models_computation/tao_power_rate/L14118_discovery_from_ordered_observations/_proof
desc: |
  Reverse the walk at a cut to bound the missed visits.
  Exchange two parents with identical records to force errors.
tags: []
sources: []
created: 2026-12-19T13:20:27Z
updated: 2026-12-19T13:20:27Z
---

# theory/models_computation/tao_power_rate/L14118_discovery_from_ordered_observations/_proof

[[theory/models_computation/tao_power_rate/L14118_discovery_from_ordered_observations/_index|..]]

***

## 1. Reading the walk with six symbols

Use the walk of
[[theory/models_computation/tao_power_rate/L14115_discovery_in_two_blocks_and_polynomial_peaks/_index|L14115]]
on $[1,2J]$. Each retained arrow $y\to Ty$ contributes
undirected conductance $1/(8y)$, counting parallel arrows
separately. Thus the kernel $K$ is reversible for
$\pi_y=1/(Hy)$, $H=H_{2J}$, and each retained forward
arrow has probability $1/8$ from its tail. All unused
probability gives a hold. Call $[J,2J)$ high and put
$$
 N=\log_2 J,\qquad r=\lfloor N\rfloor+2,\qquad
 k=\lceil8000\ln N\rceil .
$$
We take $J$ sufficiently large throughout.

At a site $x$ inspect successive square records of depths
$\ell=2,\ldots,k$. The record lists the unordered rooted
trees of inverse paths through depth $\ell$ at $T^i x$,
$0\le i\le\ell$, without labels or identifications.
These are for the full arithmetic map, even outside the
box. By
[[theory/models_computation/tao_power_rate/L14116_threshold_for_unlabeled_inverse_records/_proof|L14116, proof §5]]
the shapes determine all feasible inverse words through
the same depth. In particular for $y=T^i x$, $i<\ell$,
we can test
$$
          3^a\mid 2y+1,\qquad 3^a\mid 4Ty+1
                   \quad(1\le a<\ell)
$$
by $EO^a$ at $y$ and $OEO^{a-1}$ at $Ty$ in inverse
order of travel, with $E$ doubling and $O$ the odd
predecessor. Since $4Ty+1=3^{y\bmod 2}(2y+1)$, at
the first failure of the left test the right test gives
the bit $b_i=y\bmod 2$. Leave it unread if there is no
such failure.

On the residues $0,1,2,3,4$ modulo five use the maps
with value lists
$$
       f_0=(3,0,1,2,3),\qquad f_1=(4,4,0,1,2).
$$
When all $\ell$ bits have been read and
$f_{b_0}\circ\cdots\circ f_{b_{\ell-1}}$ is constant,
emit its value $c(x)$ and stop. Otherwise try the next
depth, emitting the sixth symbol, an erasure, on failure
at the cap. A constant product stays constant on right
extension. An occurrence of $010011$ anywhere suffices
for constancy. Applying its maps from right to left
sends the full set successively to
$$
 \{0,1,2,4\},\ \{0,2,4\},\ \{1,3\},\
 \{0,2\},\ \{0,4\},\ \{3\}.
$$

If both ends of an arrow have colors, extend the two
products to a common forward endpoint. Then
$c(y)=f_{y\bmod 2}(c(Ty))$. At each argument $v$ the
two outputs are $v-1,v-2$ in some order. Hence successive
color differences $1,2$ identify a forward move,
$-1,-2$ a reverse move and zero a hold. The ordered
colors of a forward move also give its departure bit.
The endpoints of parallel opposite arrows cannot both
have colors.

From each colored position in the block start at level
zero, adding $1,-1,0$ respectively until the next erasure
or block end. If level $r$ is reached, read the departure
bits at the first upcrossings from $j$ to $j+1$ for
$0\le j<r$. For starting site $x$ these departures are
from $T^j x$. Indeed, until that upcrossing all levels
$n$ are at most $j$, and $T^{j-n}y$ at the current
site $y$ stays equal to $T^j x$ across each intervening
step. This includes excursions below zero.

The first $r$ bits give $x$ modulo $2^r$ by parity
lifting. The two lifts at step $i$ differ by $2^i$
and their images after $i$ steps differ by $3^q$ for
their common odd count $q$, so the next bit separates
them. Since $2J<2^r\le4J$, this determines $x$ in the
box. Collect the distinct high sites so obtained. Every
reported site was visited.

To bound inspection depth, use a whole octave
$[2^h,2^{h+1})$. For $2\le\ell\le\min(k,h/3)$ the
fraction still without a color after depth $\ell$ is
$$
       \ll (2/3)^\ell+(63/64)^{\lfloor\ell/6\rfloor}.
$$
Indeed for $i<\ell$ first sample uniformly modulo
$2^i3^{\ell-1}$. Given the first $i$ bits with $q$
ones, $T^i x$ is affine with slope $3^q/2^i$ and the
input trits are uniform. Thus $3^{\ell-1}\mid 2T^i x+1$
has conditional probability at most $3^{q+1-\ell}$.
Averaging gives $2^i3^{1-\ell}$. The modulus fits in
the octave, so passing to the octave costs at most a
factor two. Sum over $i<\ell$. The other term follows
by testing disjoint groups of six fair bits for $010011$.

Summing this tail through $\lfloor h/3\rfloor$ or the
cap, then charging at most $k$ more on failure, gives
octave mean $O(1+ke^{-ch})$ for some absolute $c>0$,
including small $h$ by enlarging the constant. Weight
by $1/x\le2^{-h}$ and include the last partial octave
in its whole octave. The stationary mean inspection
depth is $O((N+1+k)/H)=O(1)$.

## 2. Counting missed high sites

Take $m\ge1$ stationary positions and put $Y=m/H$.
For the estimate alone cut the block at every erasure
and at every position with site $y$ satisfying
$$
 y<J^{.6}\quad\text{or}\quad T^L y>2^{-.1L}y,
                       \qquad L=\lfloor .06N\rfloor .
$$
Discard cut positions and decode separately on each
remaining run. This can only decrease the recovered set.

The expected number of cuts at $y\ge J^{.6}$ is
$O(YN^{-15})$. Indeed each relevant octave admits the
depth estimate at $k$, giving erasure fraction
$O(N^{-16})$ since $8000\ln(64/63)/6>16$. Write
$$
 T^j y=3^{q_j}2^{-j}y+U_j,\qquad
 U_0=0,\qquad U_{j+1}=(3^{b_j}U_j+b_j)/2,
$$
where $q_j$ counts the ones among the first $j$ bits
of $y$. Then $0\le U_L\le(3/2)^L-1=o(J^{.6}2^{-.1L})$.
Failure of contraction requires $q_L>.55L$ since
$.55\log_2 3<.9$. This costs an exponentially small
fraction in $N$ by parity lifting and the binomial tail.
Sum the harmonic weights over $O(N)$ octaves and
multiply by $Y$.

Call high $x$ regular if at all $0\le j\le r$,
$$
                 T^j x>J^{.71},\qquad U_j(x)\le N^8.
$$
Through $N/4$ the height follows by halving. Later
$q_j\ge .46j$ suffices since $.46\log_2 3>.71$ and
$r\le N+2$. The exceptional fair words have exponentially
small probability. Also $\mathbb E\sqrt{U_j}=O(1)$ on
fair bits by subadditivity and the mean multiplier
$(1+\sqrt3)/(2\sqrt2)<1$ for the square root. The
probability of exceeding $N^8$ at a specified date is
$O(N^{-4})$. Lifting through $r$ costs at most a factor
four on the high interval. Summing over dates gives
$O(YN^{-3})$ expected visits to irregular high sites.

For fixed $w$ in the box at most $O(N^9J/w)$ regular
high $x$ have $T^j x=w$ for some $0\le j\le r$.
Indeed $w>J^{.71}$ is necessary. At fixed $j$,
$$
         \frac{2^j(w-N^8)}{2J}\le 3^{q_j}
                              \le\frac{2^jw}{J}.
$$
The endpoint ratio is less than three, so there is at
most one power. It confines $x$ to an interval of length
at most $2^jN^8/3^{q_j}\ll N^8J/w$. Sum over $j$.

Consider a regular high occurrence $x$ in a remaining
run whose suffix to the end of that run fails to reach
level $r$. Write $j<r$ for the maximum level and
$w=T^j x$. The invariant of §1 gives $T^{j-n}y=w$
at every site $y$ of level $n$ in the suffix. Moreover
the entire forward path from $y$ to $w$ occurs there.
Read towards a position at level $j$, reversing the
walk if needed, and use the first upcrossings. Thus
$w$ cannot occur below level $j$. Otherwise the suffix
contains a whole cycle whose sites all pass contraction,
impossible on multiplying the inequalities around the
cycle since $T^L$ permutes its sites.

Let $z$ be the last site of the suffix, at level $n$,
and write $j-n=qL+b$ with $0\le b<L$. Applying the
contraction test along that forward path gives
$$
              J^{.71}<w\le 2^b2^{-.1qL}z.
$$
Hence $j-n=O(N)$ and $z\ge J^{.65}$. Every possible
next site is at least $z/2$ for large $J$, so a cut
following this suffix must have site at least $J^{.6}$.

If $Tw>2J$, there is only one possible such $w$ in
the entire block. Following a retained arrow preserves
the first exiting arrow whenever one exists, and the
walk stays in one connected piece. Here $w>J$, so
the count above costs $O(N^9)$ distinct high sites
for the block, regardless of repeated visits.

For the remaining cases fix a position $h$ and condition
only on the sites at $h,h+1$ being $z$ and a cut site
of size at least $J^{.6}$. At the terminal boundary
$h=m-1$ condition only on $z$. By stationarity and
reversibility the preceding walk read backwards from
$z$ has kernel $K$. List the $O(N)$ candidates $w=T^i z$
with $0\le i\le C N$ for a sufficiently large absolute
$C$, retaining those with $w,Tw$ in the box.

For each prescribed candidate stop at the first reversed
visit to $w$. Every suffix charged to this candidate
contains that visit. From it until reaching the charged
occurrence $x$ the reversed walk cannot take $w\to Tw$.
Every visit to $w$ in the suffix is at maximum level
and that step would increase the level. Drop all other
restrictions and allow the reversed walk to continue
indefinitely after the stop.

Starting at $w$, expected visits to $x$ before taking
that arrow are at most $8w/x$. Indeed a full excursion
from $w$ up to but excluding its next return has mean
occupation at most $w/x$ at $x$. For $x\ne w$ reverse
each path from $w$ to $x$ avoiding intermediate $w$
and sum over lengths. This gives $\pi_x/\pi_w$ times
the probability from $x$ of ever hitting $w$. For
$x=w$ count just the initial visit. Include even the
whole last excursion. At each return the probability
of needing another excursion after this one is at most
$7/8$ since the first step can take the forbidden arrow.
The Markov property and a geometric sum give the bound.

For each candidate the count of possible $x$ times
$8w/J$ is $O(N^9)$. Thus each boundary costs $O(N^{10})$
in conditional expectation. Summing at fixed positions
charges the expected number of cuts above the cutoff
plus one terminal boundary. Including visits at cuts,
irregular visits and the single possible exit, the
expected number of distinct high sites missed is
$$
 \ll YN^{-3}+N^9+(1+YN^{-15})N^{10}
 \ll (m/H)N^{-3}+N^{10}.
$$

A point missed in the intersection must be missed in
at least one block. Adding the two bounds and dividing
by $Ju^2$ gives $o(1)$ for every fixed $a>0$ when
$m=\lfloor JH/a\rfloor$.

## 3. Many sites with a short route to one

Fix $A>0$ and take $6\le m\le AJH$, $u=m/(JH)$ and
$k=o(N)$, where $N=\log_2 J$ and $H=H_{2J}$. We first
find $\gg J3^{-k}$ odd sites $z$ with
$$
          J/2<z<3J/4,\qquad 3^{k+1}\mid 4z+1
$$
having a route to one in the box of resistance $O(J)$.
We use the conductances of
[[theory/models_computation/tao_power_rate/L14115_discovery_in_two_blocks_and_polynomial_peaks/_index|L14115]],
so a retained arrow from $v$ has resistance $8v$.

Write $\tau(v)$ for the first minimizer of
$2^{j/128}T^j v$ over $j\ge0$. For odd $v$, strict
arrival at one means $T^{\tau(v)}v=1$. Indeed the
tilted values before this arrival must be strictly
larger and those after it are larger by positivity.

Choose $0<\delta<\min(1/10,\eta/2)$ for the exponent
$\eta$ in
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (1)]]
and put $\ell=\lfloor\delta N\rfloor$. Each parity word
of length $\ell$ starting odd specifies one odd residue
modulo $2^\ell$. Combine it with the displayed ternary
condition. Applying the strict arrival count at both
ends of the interval gives
$$
                (b_1+o(1))\frac{J/4}{2^{\ell-1}3^{k+1}}
$$
strict arrivals at one per word, uniformly, with $b_1>0$.
The two digit parameters are $\ell-1$ and $k+1$, both
permitted even at $J/2$. The main term tends to infinity,
so rounding costs a negligible fraction.

Let $B_j$ be the product through $j$ letters, starting
at $B_0=1$, with factors $1/2,3/2$ for even, odd. A
fixed positive fraction of these words satisfy
$$
            \max_{j\le\ell}B_j<2,\qquad
            \sum_{j=0}^{\ell} B_j\le C
$$
for a large absolute $C$. Indeed after the first factor
$3/2$ the fair product is a nonnegative martingale, so
the chance of reaching two is at most $3/4$. The
infinite sum is finite almost surely by the negative
mean log factor.

Through $\ell$ steps the difference $T^j z-zB_j$ is
between zero and $(3/2)^\ell=o(J/N)$. Thus the path
stays in the box and costs $O(J)$ in resistance.
By [[theory/models_computation/tao_power_rate/L14115_discovery_in_two_blocks_and_polynomial_peaks/_proof|L14115, proof (2)]]
with $X=J$, outside $O(Je^{-c\ell})=o(J3^{-k})$
exceptions we have
$$
              T^j z\le J2^{-j/8}\quad(\ell\le j\le\tau(z)).
$$
This keeps the remaining route inside at cost $O(J)$,
proving the count.

We next show that from one the walk avoids each such
$z$ through time $m$ with probability $\gg_A1$. Let
$U$ consist of odd strict arrivals at one through
$J^{1/1000}$. By L13814 (2) and $\pi_v=1/(Hv)$,
$$
         p=\pi(U)=\frac{b_1\ln J/1000+O(1)}H\ge p_0>0
$$
for large $J$. Each $v\in U$ reaches one in at most
$128\log_2 v$ arrows with peak at most $v^{129}$, by
comparison at time zero and $Tw\le2w$. Let $g(v)$ be
the probability from $v$ of avoiding $z$ at dates
$0,\ldots,m$. Apply
[[theory/models_computation/tao_power_rate/L14115_discovery_in_two_blocks_and_polynomial_peaks/_proof|L14115, proof (7)]]
to $1-g$ with $m+1$ positions. This estimate needs no
peak hypothesis. For $h=1-g$, $(I-K)h(v)/v$ is nonpositive
off $z$ and at most $1/z$ there. Summing over a superlevel
set separating the ends of a retained edge bounds the
absolute current through it by $1/z$. Summing the edge bounds
$8w/z$ on these routes gives, uniformly in $m,z$,
$$
             \sup_{v\in U}|g(v)-g(1)|
                    \ll N J^{129/1000}/z=o(1).
$$

The kernel $K$ is self-adjoint with spectrum in $[0,1]$
by L14115, proof §3. The same holds for its compression
$Q$ off $z$ in the original weights. Take
$l=\lfloor p_0^2 JH/8\rfloor$. Projecting onto constants
and subtracting the stationary probability of a visit
to $z$ through $l$ gives
$$
 \langle 1_U,Q^l1_U\rangle_\pi
 \ge \langle 1_U,K^l1_U\rangle_\pi-\frac{l+1}{Hz}
 \ge p^2-\frac{l+1}{Hz}\ge p^2/2
$$
for large $J$. Fix an integer $q\ge1$ with $ql\ge AJH$
eventually. By convexity of the $q$th power on $[0,1]$
in the spectral probability measure of $Q^l$ at
$1_U/\sqrt p$,
$$
 \sum_{v\in U}\pi_v g(v)
 \ge\langle 1_U,Q^{ql}1_U\rangle_\pi
 \ge p(p/2)^q .
$$
The first inequality requires avoidance through the
longer horizon and a return to $U$ at its end. Thus
$g(1)\ge(p_0/2)^q-o(1)$, as required.

## 4. Replacing a common high site

For each retained $z$ put $x=2z$ and $y=(2z-1)/3$.
Then $x$ is high, $y<J$, $Tx=Ty=z$ and
$$
                  x-y=(4z+1)/3\equiv0\bmod 3^k .
$$
The depth-$k$ inverse trees at $x,y$ agree. Indeed
doubling preserves agreement modulo $3^k$, and the
odd inverse is available at residue two modulo three
and loses just one trit. Induction gives the same
tree shape using the full positive map. All subsequent
roots coincide, so the entire records agree. In the
box, $x$ is a leaf apart from holds, since
$x\equiv1\bmod3$ and $2x>2J$.

By the voltage estimate of L14115, proof §3, from $z$
the chance of reaching one before the first positive
return to $z$ is at least $z/R$, where $R=O(J)$ is the
route resistance from Section 3. This leg cannot visit
the leaf $x$. Follow it by avoidance of $z$ from one
for $m$ more steps. By the Markov property at the hit
of one, with probability $\gg_A1$ the next $m$ positions
after $z$ avoid both $z$ and $x$. This also covers a
first leg longer than $m$.

Number positions in each block from zero. Let $E_z$
require exactly two visits to $z$ bracketing the sole
visit to $x$ in a triple $z,x,z$ with center in
$[2,m-3]$. For a fixed center the triple has probability
$$
             \pi_z K(z,x)K(x,z)=\pi_z/128.
$$
Conditional on it the two outside segments run
independently from $z$, the earlier one read backwards
by reversibility. Each avoids $z,x$ with probability
$\gg_A1$. The $m-4\ge m/3$ possible centers give
disjoint events, so $\Pr(E_z)\gg_A u$.

Put $f(v)=\Pr_v(E_z)$. The event is invariant under
reversal of the block. Conditioning on the two states
across the block boundary therefore gives
$$
 \Pr(E_z\text{ in both blocks})
       =\langle f,Kf\rangle_\pi\ge(\pi f)^2\gg_A u^2 ,
$$
again by projection onto constants.

On this event replace the central $x$ by $y$ in the
first block only. The two occurrences of $z$ still
locate the center, so for fixed $z$ this map is
injective. The path probability is multiplied by
$$
             \frac{K(z,y)K(y,z)}{K(z,x)K(x,z)}
                       =\frac{x}{y}>1 .
$$
The images lack $x$ in the first block and hence are
disjoint from the original event. Both ordered records
are unchanged. With the same random seed on the two
paths, any estimate of the common high set errs on
membership of $x$ on at least one path. Weighting each
pair by the smaller probability gives expected error
$\gg_A u^2$ for that label. Summing over the distinct
$x$ gives expected symmetric difference at least
$c_A Ju^2 3^{-k}$.

For a scalar estimate required never to overestimate,
make all applicable replacements together in the first
block. The centers are distinct high sites and their
neighbors are low, so each replacement retains both
neighbors and all transitions remain possible. No new
high site is added. The common count falls by one per
replacement with the same observations. Thus the
shortfall on the original path is at least the number
of replacements. This holds also almost surely for a
randomized rule, since there are only finitely many
positive probability paths. Taking expectations gives
the same lower bound.
