---
name: theory/models_computation/tao_power_rate/L14399_shorter_depths_at_odd_peaks/_proof
desc: |
  Compare a challenger at first cycle entry with consecutive
  pairs on the cycle. For the shorter depth bound distinct
  departures by their odd return images and use blocks of
  306 cycle sites.
tags: []
sources: []
created: 2026-12-23T02:48:04Z
updated: 2026-12-23T02:48:04Z
---

# theory/models_computation/tao_power_rate/L14399_shorter_depths_at_odd_peaks/_proof

***

Use the notation of [[theory/models_computation/tao_power_rate/L14399_shorter_depths_at_odd_peaks/_index|L14399]].
We use L13876 for the winners and their permanence, L14150
for the time of a record and L13889 for the first cycle bound.
Only the last two sections assume $F_{71}$. Write
$$
 H_j(v)=\sum_{i=0}^{j-1}g(S^i v),\qquad
 S^j v=\frac{3^j v}{2^{H_j(v)}}P_j(v),\qquad
 A_j(v)=\ln P_j(v).
$$
The product identity follows by multiplying the odd steps.
For each odd departure $v$ we have
$$
 \frac1{3v+1}\le \ln\left(1+\frac1{3v}\right)\le \frac1{3v}.  \tag{2}
$$

## Reaching one and escaping

For each positive odd terminal prime to three and each depth,
[[theory/models_computation/tao_power_rate/L13876_uniform_odd_meetings/_index|L13876]] gives a unique winner.
If $S^r q=1$ for a tested $q$, then $r>0$ and $W_n(q)>1$.
At depth $n+r$ the constant path at one beats this winner.
All its factors are $4/3$, whereas the winner has smaller
first factor and none larger.

Conversely, take a positive start missing one and halve down to
an odd site $z$. On this orbit a rise has gap one and a fall has
gap at least two. The only odd fixed point is one since
$Sx=x$ implies $x\mid3x+1$. A peak $q$ entered by a
rise and followed by a fall satisfies $2q\equiv1\pmod3$ and
$3q+1\equiv0\pmod4$, hence $q\equiv5\pmod{12}$.

If the orbit never repeats, it has arbitrarily late strict
records. Continue each record to the end of its rising run.
This takes finite time since $Sx+1=3(x+1)/2$ on a rise,
removing one factor of two from $x+1$. At the resulting record
peak $q=S^j z$ there are $j+1$ distinct odd sites through $q$,
all at most $q$. Thus $2j+1\le q$. In fact $j=o(q)$ by the
explicit bound $10q^{1-\eta}$ for some absolute $\eta>0$ in
[[theory/g2_divergence/L14150_occupation_of_distinct_orbit_segments/_index|L14150]], applied to the full shortcut segment
through $q$. That segment has distinct states since any repeat
would make the orbit periodic from then on.

By uniform permanence in L13876, for all sufficiently late $j$
the winner into $S^j z$ at **every** depth $n\ge j$ stays
optimal at every later depth. Both prescribed ranges satisfy
$n\ge j$ at all sufficiently late record peaks.

## Comparing the paths up to first cycle entry

If the orbit repeats, take the largest odd site $q$ of its cycle.
This is again a peak. Fix $n$ and let $c$ be the site on the cycle
with $S^n c=q$. Suppose $y$ beats $W_n(q)$ at some depth $d>n$
as in (1) of the statement. It beats $c$ there too, since
$P_n(c)\le P_n(W_n(q))$ and both paths continue from $q$.

Let $e$ be the first depth at which $S^e y=S^e c$. If $e\le n$,
then $S^n y=q$ and cancellation after $n$ contradicts optimality
at $q$. Thus $e>n$, and cancellation after $e$ gives
$$
                            A_e(y)>A_e(c).                     \tag{3}
$$
The map $S$ permutes the cycle. Any earlier entry by $y$ would
force equality already at depth $e-1$. Thus $y$ enters the cycle
for the first time at $e$, and its preceding $e$ odd departures
are distinct, all greater than one. No distinctness is required
of the $e$ departures from $c$.

For $n\ge q$, the [[theory/g0_cycles/L13889_distinct_odd_product/_index|product bound in L13889]]
gives $A_e(y)<\ln(29/20)$, excluding the terminal. For each
consecutive pair $u,v=Su$ on the cycle the two log terms sum to
at least
$$
                         \frac1{3q+1}+\frac4{9q+7}.
$$
Indeed, on a fall $v\le(3q+1)/4$. On a rise $u\le(2q-1)/3$,
so its term is at least $1/(2q)>4/(9q+7)$. In either case use
(2) and the bound $q$ for the other site. Since $q$ is odd and
$e\ge q+1$, disjoint pairs give
$$
 A_e(c)\ge\frac{q+1}{2}\left(\frac1{3q+1}+\frac4{9q+7}\right)
 >\frac7{18}>\ln(29/20).
$$
The last comparison follows from $1+7/18+(7/18)^2/2>29/20$.
This contradicts (3) and proves the first threshold.

## Occupation before entry under the coverage hypothesis

Assume $F_{71}$ and put $B=2^{71}$. All sites on both paths
miss one, hence exceed $B$ since $B$ itself halves to one.
We bound $A_e(y)$ by counting its distinct odd departures.
Discard the first departure if divisible by three, at cost at
most $1/(3B)$. The remaining list consists of consecutive odd
sites prime to three. Let $W(x)$ count those at most $x$.

For integer $x\ge B$ a first bound is
$$
              W(x)\le\lfloor(x+2)/3\rfloor-\lfloor(B+2)/3\rfloor.
$$
The count of positive odd integers prime to three through $x$ is
$\lfloor(x+5)/6\rfloor+\lfloor(x+1)/6\rfloor$, at most the
first floor above, with equality at $B\equiv2\pmod6$.

For integers $t\ge1$ and $0\le j\le t$ let $R(t,j)$ count
length-$t$ binary words starting with one and containing more
than $j$ ones. The first row is $(1,0)$. Each subsequent row
has endpoints $2^{t-1},0$ and interior entries
$R(t-1,j-1)+R(t-1,j)$ by the last bit. Two starts with the
same $t$ shortcut parities agree modulo $2^t$, since a common
step divides their difference by two up to an odd factor.
In an interval of $D$ consecutive integers a fixed word thus
has at most
$$
                M(D,t)=\left\lceil\frac23
                         \left\lceil D/2^t\right\rceil\right\rceil
$$
starts prime to three. The progression of step $2^t$ visits
all three residues modulo three in every three terms.

Choose $1\le j\le513$ with $j\le t-6$. Omit the last $j$ sites
of the list, or all if shorter. For the remaining $v\le x$
the images $S^j v$ lie on the list and are distinct.
Since $(1+1/(3B))^{513}\le1+1024/B$, each with $H_j(v)\ge t$
has image at most
$$
                    L=\left\lfloor\frac{3^j x(B+1024)}
                                                {2^t B}\right\rfloor .
$$
The time $H_j(v)$ is the zero-based position of the $(j+1)$st
one in the parity word. Thus $H_j(v)<t$ costs at most
$U=R(t,j)M(x-B,t)$ starts.

A second bound uses the same image cutoff. For $k=1,\ldots,6$
put $h=t-k$. When $H_j(v)=h$ and $v\le x/2^k$, the image
still lies below or at $L$. The remaining inputs in that case
have $v>\max(B,\lfloor x/2^k\rfloor)$. Their first $h$ bits
contain exactly $j$ ones, and bit $h$ is one. This gives
$R(h,j-1)-R(h,j)$ possible words of length $h+1$.
Including the case $H_j(v)<t-6$ gives the alternative cost
$$
 \begin{aligned}
 V={}&R(t-6,j)M(x-B,t-6)\\
 &+\sum_{k=1}^6
  \big(R(t-k,j-1)-R(t-k,j)\big)
  M\big(x-\max(B,\lfloor x/2^k\rfloor),t-k+1\big).
 \end{aligned}
$$
All the small images for this second bound use the same odd
depth, so their **combined** count is at most $W(L)$. Hence
$$
                         W(x)\le j+W(L)+\min(U,V).              \tag{4}
$$

Use the increasing grid $k2^m$ for $66\le m\le506$ and
$32\le k\le63$, followed by $2^{512}$. Start with $W(B)=0$.
At each later $x$ initialize the bound by the unit count.
For $t$ from $\lfloor\log_2 x\rfloor-7$ through
$\lfloor\log_2 x\rfloor+1$ try decreasing $j\ge1$ from the
largest with $3^j<2^t$. Here $64\le t\le513$ and
$j<2t/3\le t-6$. Round $L$ up to the first grid point at
least $L$ and use (4) only if this point precedes $x$. Stop
the search for this $t$ if $U$ reaches four times the current
bound. Skipping any choices merely forgoes possible improvements.

Write $w_i$ for the resulting bounds at grid points $x_i$.
Integrating $W(v)/(3v^2)$ over $[B,\infty)$ counts $1/(3u)$
for each retained departure $u$. Up to $2^{512}$ the
[[theory/models_computation/tao_power_rate/L14399_shorter_depths_at_odd_peaks/evidence/_index|integer calculation]] gives the upper sum
$$
 \frac1{10^{10}}\sum_{i=1}^{14112}
 \left\lceil\frac{10^{10}w_i(x_i-x_{i-1})}{3x_ix_{i-1}}\right\rceil
 =\frac{622296008}{10^{10}}.                                  \tag{5}
$$

For $m\ge513$ take $x=2^m$, $t=m$, $j=\lfloor39m/64\rfloor$
and omit the last $j$ sites as before. There is at most one
start per word. Put $\rho=42/43$. Weighting each length-$m$
word by $(3/2)$ to the power of its number of ones shows that
the fraction with more than $j$ ones among all words is at most
$(5/4)^m/(3/2)^{39m/64}\le\rho^m$. All other images satisfy
$S^j v\le(3+1/B)^j\le 2^m\rho^m$. These comparisons use
$(5/4)^{64}<\rho^{64}(3/2)^{39}$ and
$(3+1/B)^{39}<(2\rho)^{64}$.
Counting distinct images gives
$W(2^m)/2^m\le m2^{-m}+2\rho^m$.
Integrate over each dyadic interval using its full upper
endpoint count, including all sites below the interval.
The remaining integral is at most
$$
 \frac13\sum_{m\ge513}\left(m2^{-m}+2\rho^m\right)
 =\frac{514\cdot2^{-512}+84\rho^{512}}3<29\rho^{512}.
$$
Combining (2), (5), the tail and the possible discarded site,
$$
 A_e(y)\le \frac{622296008}{10^{10}}+29\rho^{512}+\frac1{3B}
           <\frac{624}{10000}.                                \tag{6}
$$

## Cycle blocks under the coverage hypothesis

Take any $b=306$ consecutive departures $u_i=S^i u_0$ of the
cycle, starting at index zero within the block. Put
$z_i=(q/u_i)P_i(u_0)$ and choose a minimum at $k$. We have
$z_k\ge1$ and
$$
 \frac{z_i}{z_k}=3^{k-i}2^{H_i(u_0)-H_k(u_0)}\ge1 .
$$
For each integer $r$ let $a_r$ be the unique value in $[1,2)$
of the form $3^r2^\ell$ with $\ell\in\mathbb Z$.
Then $z_i\ge z_i/z_k\ge a_{k-i}$.
The [[theory/models_computation/tao_power_rate/L14399_shorter_depths_at_odd_peaks/evidence/_index|block calculation]]
checks each possible minimum position and gives
$$
 \min_{0\le k<b}\sum_{i=0}^{b-1}\lfloor10^6 a_{k-i}\rfloor
 =440739522.
$$
Consequently the mean of $q/u_i$ in the block is at least
$$
 D=\frac{440739522}{10^6 b}\left(1+\frac1{3B}\right)^{-b}.
$$
This uses only the bound on $P_i(u_0)$ inside the block, so
repeated sites cause no difficulty.

For $e>n\ge\lceil13q/100\rceil$ keep the complete blocks,
losing fewer than $b$ departures. Each term contributes at least
$1/((3+1/B)u_i)$ by (2) since $u_i>B$. Thus $q>B$ gives
$$
 A_e(c)\ge\frac{(e-b)D}{q(3+1/B)}
 >\left(\frac{13}{100}-\frac bB\right)\frac{D}{3+1/B}
 >\frac{62414}{10^6}.
$$
This exceeds (6), contradicting (3). Thus each kind of orbit
missing one supplies a tested peak with no later loss, also at
the shorter prescribed depth.
