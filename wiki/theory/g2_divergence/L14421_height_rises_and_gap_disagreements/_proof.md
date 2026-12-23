---
name: theory/g2_divergence/L14421_height_rises_and_gap_disagreements/_proof
desc: |
  Compare cumulative gaps at a short shift. Combine all
  errors crossing a run boundary before counting the scales
  of nonzero partial sums. On a rational lap choose an
  agreeing cut where the difference is small in absolute value.
tags: []
sources: []
created: 2026-12-23T03:04:50Z
updated: 2026-12-23T03:06:23Z
---

***

For [[theory/g2_divergence/L14421_height_rises_and_gap_disagreements/_index|the height and gap bounds]]
use $\log=\log_2$ and $\theta=\log 3$. We take the two
estimates from L14203 on its quantitative Subspace Theorem
input. For laps we also use L328.

## A window with few changes

It suffices to prove (1) for integers $K\ge1$ by rounding up.
Discard lengths $p<2^{C_0K}$ at a cost of $O(K)$ indices,
where the absolute constant $C_0$ may be chosen sufficiently
large throughout. Suppose $U_p\le A=\sqrt{Kp}$.

On a lap we can start at its minimum $m$ because we count
the closing change. Write $H$ for the total gap. By
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's two-sided estimate]]
and the product of the return equations,
$$
 \frac{1}{360p^{133/10}}<H-p\theta
   =\sum_{i<p}\log\left(1+\frac{1}{3y_i}\right)
   \le\frac{p}{3m\ln 2}.
$$
Thus $m\ll p^{143/10}$ and $a_0\le A$ also in this case.

Each rise has size one because
$3y_{i+1}+1\le(3/2)(3y_i+1)+1<2(3y_i+1)$.
Hence $\max a_i\le2A$ and
$\sum_{i<p}|a_{i+1}-a_i|=2U_p+a_0-a_p\le3A$.
Take
$$
                         n=\lceil100 A\rceil.
$$
Partition the $p$ departing sites into consecutive windows of
$2n$ sites, dropping the remainder. There are $\gg p/n$ full
windows. One has internal variation $O(An/p)=O(K)$. Restart
the indices there, using only $y_0,\ldots,y_{2n-1}$ in the new
notation. For $B=\log y_0$ we have
$$
               B\le n/40,\qquad \log y_i=B+O(K).
$$

There are $O(K)$ maximal runs of constant $a_i$. Each lies
in $[L,2L)$ for its least site $L$. Indeed, at level $a$,
$3y_i<2^a$ and $3L\ge2^{a-1}$ by integrality.
Put $t=\lceil\log_3 L\rceil$. We show that there are at most
$t+1$ possible odd starts whose first $t+1$ sites stay in
this interval.

On real $x\in[L,2L)$ divide $3x+1$ by the unique power of two
placing it in the same interval. The exponent changes at most
once since $(6L+1)/(3L+1)<2$. The map is injective since
distinct values before division cannot differ by a factor that
is a power of two. It is increasing on each of its pieces.
Each iterate therefore adds at most one preimage of the cut
to the partition into gap lists, with half-open pieces also
at a cut. This gives at most $t+1$ lists of length $t$.
All actual odd returns staying inside follow that map.

For a list of total gap $G$, subtracting the affine formulas
for two starts gives
$3^t(y-y')=2^G(S^t y-S^t y')$. The endpoints are odd, so
the starts agree modulo $2^{G+1}$. Also
$2^G S^t y\ge3^t y$ gives $2^{G+1}>3^t\ge L$.
There is room for only one start per list. Distinctness leaves
at most $t$ additional sites at the end of the run, giving
length at most $2t+1$.

Summing run lengths gives $2n\ll K(B+K+1)$, hence
$B\gg n/K$ since $n$ dominates $K^2$. In particular, for the
cumulative gaps $G_i=\sum_{j<i}g(y_j)$,
$$
 G_i=i\theta+B-\log y_i+
     \sum_{j<i}\log\left(1+\frac{1}{3y_j}\right)
     =i\theta+O(K)\qquad(0\le i<2n).                            \tag{4}
$$
The whole correction sum is $O(n2^{-B+O(K)})$.

## Compare at a single shift

Fix an absolute $\eta>0$ sufficiently small and take
$Q=\lfloor\eta n/K\rfloor\le B/10$. By Dirichlet approximation
choose coprime integers $q,b$ with $1\le q\le Q$ and
$|\sigma|\le1/Q$ for $\sigma=q\theta-b$. Write
$d_i=G_{i+q}-G_i$ for $0\le i<2n-q$. This includes $i=n$.

For $0\le i<n$ we cover the dates with $d_i\ne b$ by
$O_\eta(K)$ disjoint intervals of integers of total length
at most $n/20$. First take all dates where $i$ and $i+q$
belong to different runs. Each run boundary contributes at
most $q$ consecutive dates, for a total of $O(K)q\le n/40$
by the choice of $\eta$.

Within a run of length $l>q$ set $f_i=\log(y_i/L)\in[0,1)$.
For each comparison staying in this run,
$$
 f_{i+q}-f_i=\sigma-(d_i-b)+\epsilon_i,\qquad
 0<\epsilon_i\ll n2^{-B+O(K)} .
$$
The distinct integers $3^q,2^b$ have ratio between $1/2$
and $2$, so $|\sigma|\gg3^{-q}$. As $q\le B/10$ and
$B\gg n/K$, the correction is $o(3^{-q})$ and $o(1/Q)$.
Thus $\sigma+\epsilon_i$ has fixed sign and magnitude
less than one. Since $|f_{i+q}-f_i|<1$, every nonzero
$d_i-b$ has that same sign and absolute value one.

Every block of $q$ consecutive phases in the run has sum
$q/2+O(1)$. From the first phase the successive positions
follow increments $\theta$ modulo one up to the accumulated
correction. Replacing $\theta$ by $b/q$ moves each position
on the circle by at most $1/Q+o(1/Q)$. The translated grid
has spacing $1/q$ by coprimality. Its sum in $[0,1)$ is
$q/2+O(1)$, only $O(1)$ points can wrap, and the remaining
errors sum to $O(q/Q)$.

Summing $f_{i+q}-f_i$ over the whole run leaves the last
$q$ phases minus the first $q$, even if those blocks overlap.
The sum is $O(1)$. The common sign now bounds the number of
failures by $O(1+l/Q)$. Summing over whole runs before
restricting to $0\le i<n$ gives $O(K+n/Q)=O_\eta(K)$
singletons. For $C_0$ large their total length is at most
$n/40$. This proves the cover, joining any overlaps.

## Count scales after grouping

Put
$$
 r=\max_{0\le i\le n}|d_i-b|,\qquad
 Y_i=2^{d_i-b}y_{i+q}-y_i.
$$
By (4), $r=O(K)$. Each $2^rY_i$ is a nonzero integer.
Unequal powers of two multiplying odd sites have different
binary orders, and equal powers leave two distinct sites.
The odd return equations give
$$
 2^{G_{i+1}-G_i}Y_{i+1}=3Y_i+2^{d_i-b}-1.
$$
Consequently
$$
 2^{G_n+r}Y_n
   =3^n2^rY_0+
     \sum_{i<n}2^{G_i}3^{n-i-1}2^r(2^{d_i-b}-1).                 \tag{5}
$$
Through dates $i<t$ the right side, including its leading
term, equals $3^{n-t}2^{G_t+r}Y_t\ne0$.

Keep the leading term alone and combine each interval $[l,h)$
in the cover into a single term. Omit zero sums. From a
surviving interval remove the factors $2^{G_l}3^{n-h}$.
Its remaining integer coefficient has log absolute value
at most $\theta(h-l)+O(K+\log n)$. Indeed each summand
after removal has log absolute value, when nonzero, at most
$$
 G_i-G_l+\theta(h-i-1)+O(K)\le\theta(h-l)+O(K)
$$
by (4). There are at most $n$ summands. The leading term
has coefficient $2^rY_0$ after removing $3^n$, of log
absolute value at most $B+O(K)$. The sum of the coefficient
costs is therefore at most
$$
 B+\theta n/20+O_\eta\big(K(K+\log n)\big)<G_n/2.                \tag{6}
$$
Here $B\le n/40$, $G_n=\theta n+O(K)$, and increasing
$C_0$ makes the error arbitrarily small relative to $n$.

Use [[theory/g2_divergence/L14203_disagreements_from_a_reduced_difference/_proof|the scale count (7) in the proof of L14203]].
Fix an integer $s\ge1$. Consider sums of one to $s$ terms
$2^{u_j}3^{v_j}c_j$ with integer exponents and nonzero integer
coefficients. That estimate allows $2^{O(s)}$ dyadic ranges
of positive integers $N$ under the following sufficient conditions.

- The binary exponents start at zero and increase weakly
  up to at most $N$. The ternary exponents decrease weakly
  within $[0,2N]$.
- All nonempty partial sums are nonzero and the total is
  divisible by $2^N$.
- The sum of $\log|c_j|$ is at most $N/2$.

Take $N=G_n$. The binary exponents in (5) after grouping
are zero and the successive $G_l$. The ternary exponents
are $n$ and the successive $n-h$, with $n\le G_n$.
The partial sums survive by (5) at each interval end,
and $2^rY_n$ is integral. Estimate (6) gives the last
condition with $s=O_\eta(K)$ terms. Hence the possible
$G_n$ occupy $2^{O(K)}$ ranges in total. Since
$G_n\asymp\sqrt{Kp}$ with absolute constants, at fixed
$K$ each range meets only a bounded number of dyadic
ranges of $p$. Adding the discarded small ranges proves (1).

For (2) use $K_j=\max(1,\lfloor c\log(j+2)\rfloor)$ with
$c>0$ small in terms of $\delta$. Take all indices admitting
a witness in (1) for their own budget $K_j$. Through $j<J$
they are included among those for $K_J$ by monotonicity of
both thresholds. Thus (1) bounds their number by
$2^{O(K_J)}=O_\delta(J^\delta)$. Outside them
$U_p>\sqrt{K_jp}$ and $K_j\gg_\delta\log\log p$ for
$p\in I_j$, $p\ge4$. This gives (2).

## The difference of two rational sites

For (3) put $H=P_p=Q_p$ and $\rho=3^p/2^H$. The positive
additive term in a lap gives $\rho<1$. Each site has
denominator dividing $2^H-3^p$, hence prime to six. Each
is also a unit at three, since its predecessor is integral
at three. Let $\mu$ count the differing proper sums.
It is positive since the same gap list would give the same
fixed point of the affine lap.

Extend the two lists by $P_{i+p}=P_i+H$ and
$Q_{i+p}=Q_i+H$ for all integers $i$. Among mismatches in
$0\le i<p$ choose $j$ maximizing
$\max(P_i,Q_i)-i\theta$. Let $b>j$ be the first agreeing
index after $j$. Then $b\le p$ and $b-j\le\mu$.
Set $u'=S^b u$, $v'=S^b v$. Subtract the two affine lap
identities ending at this cut to obtain
$$
 (1-\rho)(u'-v')
   =\frac13\sum_{i=b-p}^{b-1}
        3^{b-i}\big(2^{P_i-P_b}-2^{Q_i-P_b}\big).               \tag{7}
$$
Moving an index back by one lap decreases the maximized
quantity by $H-p\theta>0$. Thus the chosen maximum bounds
every mismatch appearing in (7). Since both lists increase
by at least one per return,
$P_b=Q_b\ge\max(P_j,Q_j)+b-j$. Hence each mismatch has
$(b-i)\theta+\max(P_i,Q_i)-P_b\le(\theta-1)(b-j)$.
There are $\mu$ such terms and $b-j\le\mu$, giving
$$
 0<|u'-v'|\le
       \frac{\mu\,2^{(\theta-1)\mu}}{3(1-\rho)} .
$$
By L328, $H-p\theta>1/(360p^{133/10})$, so
$(1-\rho)^{-1}\ll p^{133/10}$. For $\mu\le A\log p$
this makes $|u'-v'|$ at most polynomial in $p$.

The equation $2^{P_b}(u'-v')=3^b(u-v)+I$ with integral
$I$ preserves the reduced denominator $q$. Indeed $3$
is invertible modulo $q$ and the new denominator is odd.
Write $u'-v'=d/q$. Thus
$$
               h=\log(q+|d|)=\log q+O_A(\log p).
$$
The new gap lists are obtained by subtracting the same
$P_b$ from $P_{i+b},Q_{i+b}$. The mismatch count is still
$\mu$ by periodicity of their difference.

Apply [[theory/g2_divergence/L14203_disagreements_from_a_reduced_difference/_index|L14203(1) for reduced differences]]
to $H$ shortcuts from $u',v'$, with zero initial lead.
A shortcut halves an even site and sends an odd site $x$
to $(3x+1)/2$. Both paths return to their distinct starts,
so they never agree at a common shortcut date. If their
prior odd counts differ, multiplying the site with the
smaller count by three to the power of the imbalance
cannot give the other site, since every shortcut site is
a unit at three. All $H$ cuts are therefore nonzero in
that estimate. A mark is a date with unequal bits or two
odd bits having different prior counts. Each such date
uses an odd departure whose counterpart with the same
ordinal number occurs on a different date. Each of the
$\mu$ mismatches supplies at most two dates. Thus there
are at most $2\mu$ marks.

For $H/h$ sufficiently large the estimate gives
$$
          \log(H/h)\log\log(H/h)\ll_A\log p.
$$
If $\log(H/h)>\sqrt{\log p}$, the second factor is at
least $(\log\log p)/2$. Otherwise
$\log(H/h)\ll\log p/\log\log p$ already. This also covers
bounded $H/h$. Since $H\ge p$ we get
$h\ge p\,2^{-O_A(\log p/\log\log p)}$. This dominates
the additive $O_A(\log p)$ in $h$, proving (3).

## Cancellation can be exponential

Take $\ell\ge2$. The first half of a gap list consists
of $\ell$ twos. The second consists of $1,3$ followed by
$\ell-2$ twos. Comparing the rotations starting at the two
halves gives just one mismatched cut. Both half maps have
multiplier $3^\ell/4^\ell$. With denominator $4^\ell$,
the additive numerator of a half with cumulative gaps $R_i$
is $\sum_{i<\ell}3^{\ell-1-i}2^{R_i}$. For the first half
it is $4^\ell-3^\ell$. Only $R_1$ changes in the second
half, reducing the sum by $2\cdot3^{\ell-2}$. Solving for
the starting site $u$ and the opposite site $v$ gives
$$
 u=1-\frac{2\cdot3^{\ell-2}4^\ell}{16^\ell-9^\ell},
 \qquad |u-v|=\frac{2\cdot3^{\ell-2}}{4^\ell+3^\ell}.
$$
The half maps have positive offsets and their composite
contracts, so the fixed point and all sites are positive.
Every rotated lap formula has odd numerator over the odd
lap denominator, since only its first additive term is
odd. Thus the prescribed gaps are exact. The single gap
one forces least period $2\ell$. The displayed fractions
for $1-u$ and $|u-v|$ are reduced because their denominators
are prime to six. Thus the denominator of the difference
loses the factor $4^\ell-3^\ell$.
