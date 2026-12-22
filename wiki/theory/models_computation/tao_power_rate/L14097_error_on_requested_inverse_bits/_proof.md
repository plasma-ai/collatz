---
name: theory/models_computation/tao_power_rate/L14097_error_on_requested_inverse_bits/_proof
desc: |
  Reverse two affine trajectories at a random date.
  The first merger charges distinct requests separately.
  An entropy bound gives the other direction.
tags: []
sources: []
created: 2026-12-18T04:21:45Z
updated: 2026-12-18T04:21:45Z
---

# theory/models_computation/tao_power_rate/L14097_error_on_requested_inverse_bits/_proof

[[theory/models_computation/tao_power_rate/L14097_error_on_requested_inverse_bits/_index|..]]

***

All logarithms are binary. Write $P$ for the fair law and
$H=\lfloor U/2\rfloor$. Put
$$
 w_j=3^{k_j}2^{-j},\qquad Y_j=\sum_{i=1}^j b_iw_i/3,\qquad
 \alpha=(1+\sqrt3)/(2\sqrt2)<1 .
$$
The limits exist almost surely by the law of large numbers.
The tail pair after $j$ bits has the original law, independently
of the word. With that pair denoted by $(R,Z)$,
$$
              (Y,V)=(Y_j,Y_j)+w_j(R,Z).
$$
The positions of the ones have independent gaps of mass
$2^{-g}$ for $g\ge1$. Thus L13786 supplies a bounded density
for $Y$ bounded below on $[1,2]$. Also
$\mathbb E\sqrt Y\le\sum_{j\ge1}\alpha^j/\sqrt3$.

## 1. Two ingredients

**Ternary domination.** The law of $V$ dominates an absolute
positive multiple of Haar probability restricted to ternary units.
To see this, at any positive integer unit $z$ use the strict
rows of
[[theory/models_computation/tao_power_rate/L14031_the_critical_logarithmic_gauge/_proof|L14031, section 1]].
Sum $K_z(t,k)$ in duration $t$ at fixed count $k\ge1$.
The signed convolution there gives
$$
 \sum_t K_z(t,k)=2\sum_{a\ge0}\sum_{i=0}^{\min(a,k)}E_{z,i}(a)
                     =2\kappa_z+O((1+k)^{-8}).
$$
Indeed each free binomial column sums to two by its generating
function, the row norms are summable and omitted counts require
$a>k$. We have $\kappa_z\asymp1$ uniformly. Each strict word
has $Y_t\equiv z\bmod3^k$ and contributes at most $Cw_t$ by
the strict product bound there. The sum of $w_t$ over all
words of count $k$ with this congruence is exactly
$2\cdot3^k P(V\equiv z\bmod3^k)$. Stop at the $k$th one,
after which the remaining terms vanish modulo $3^k$.
Optional trailing zeros give the factor two. This proves
the lower bound on all sufficiently deep unit balls, hence
on Borel sets.

**Affine mergers.** Use the fair estimates in
[[theory/models_computation/tao_power_rate/L13804_simultaneous_first_visits/_proof|L13804, (4)]].
For integers $d\ge0,B$ start at $X$ and $3^d X+B$, using
fair low bits of $X$ and large positive lifts. Each record
of forward parities is separately fair. The two tracks at
time $i$ have expressions
$$
             3^j 2^{-i} X+a
$$
with $j$ the initial exponent plus the odd count. Merger
means equality of both coefficients. It persists. The signed
exponent gap has mean-zero increments of size at most one
since each next parity is fair given the exposed digits.
The expected sum of square roots of absolute offsets at
time $s$ is $O(1+\alpha^s\sqrt{|B|})$. Applying (4) for
another $l$ bits therefore gives
$$
 \Pr(\text{no merger by }s+l)
 \ll (1+d+\sqrt s+\alpha^s\sqrt{|B|})/\sqrt l.                  \tag{2}
$$
Here the expected absolute gap at $s$ is at most $d+\sqrt s$
by the second moment. These bounds use only the fair part
of the argument.

## 2. Lower bound by the first disagreement

Take $d=\lceil A\sqrt U\rceil$ with $A$ a large absolute
constant. Couple two tails $(R,Z),(R',Z')$ and an integer
$B$ with $|B|\le 2\cdot3^d$ as follows.

* If $N=U$, take $Z$ Haar uniform on units and $B$ independently
  uniform on the unit residues in $[0,3^d)$. Put
  $Z'=3^d Z+B$. This is Haar probability conditioned on nonzero
  digits in positions $0,d$ counted from zero. Given these
  addresses sample the respective tails by the fair conditional
  laws of the bits.
* If $Q=U$, one may instead take $R$ uniform on $[1,2)$,
  $B=1-\lfloor3^d R\rfloor$ and $R'=3^d R+B$. Then $R'$ is
  uniform on $[1,2)$. Sample the tails by the fair conditional
  laws at these real values.

In either case each tail law is bounded by $CP$ by section 1
and disintegration. Indeed the mixing measure has bounded
density against the corresponding marginal. No conditional
law at a specified null point is needed.

Independently of the tails and $B$, use fresh digits of $X$
in the two tracks. Let $\tau$ be their first merger date.
For large enough $A$ and then a large absolute integer $K$,
$$
                        \Pr(40U<\tau\le KU)\ge1/2.
$$
The early probability is at most $40U/d^2$ by the martingale
maximal inequality. Use (2) with $s=U,\ l=(K-1)U$ for the late
probability. The bits entering the first merger must differ,
since any common branch would be injective on affine expressions.

Independently choose an integer $t$ uniformly from
$[40U,(K+1)U]$. Reverse each length $t$ record of parities
and append the associated tail. Each resulting infinite law
is bounded by $CP$, since at each fixed $t$ each reversed
word is uniform given the tails and $B$. The forward
expressions at $t$ are $w_t X+Y_t$ and
$w'_t(3^d X+B)+Y'_t$ in terms of those reversed words.
On merger,
$$
                  w_t=3^d w'_t,\qquad Y_t=Y'_t+w'_t B.          \tag{3}
$$

On $40U<\tau\le KU$ each $1\le i\le H$ corresponds to one
possible choice $t=\tau+i-1$. Then the first disagreement
of the two reversed words is at $i$. The common preceding
$i-1$ bits are fair conditional on the stopped data and both
tails, since they reverse the next $i-1$ steps after merger.
This follows by splitting according to the stopped low digits.
Thus the probability that the first disagreement occurs at
a request, with $\tau$ in this range, is at least
$$
                      \frac{\mathbb E D}{2((K-39)U+1)} .         \tag{4}
$$
Only the true common earlier bits enter the request decision.

### Agreement of the observations

For fixed $t,i$, condition on any specified first $i-1$
reversed bits on the first track. This fixes the last $i-1$
forward bits there. The condition leaves both tails, $B$
and the first $t-i+1$ low digits of $X$ with their original
joint law. Indeed its conditional probability given them is
$2^{-(i-1)}$. Under this conditioning the probability of merger
by $t$ **and** different observations is $O(2^{-cU})$.

In the second coupling the real values coincide on merger
by (3). Except with exponentially small probability the first
track has at least $U+d$ ones in its first $t-i+1$ forward
steps by the binomial bound. Both weights in (3) then vanish
modulo $3^U$ and the first $U$ trits agree.

In the first coupling the ternary addresses coincide on merger.
Except with exponentially small probability the first
$t-i+1$ forward bits on the first track have multiplier at
most $2^{-5U}$ by the binomial bound, since
$(40-1/2)(1-(\log 3)/2)>5$. The remaining bits multiply
this by at most $(3/2)^H$. Both tails have real values at
most $2^U$ with the same exception by the half moment.
Thus the real difference on merger satisfies
$$
        |w_t(R-3^{-d}R'+3^{-d}B)|\le 2^{-3U}
$$
for large $U$ outside that exception. Under the given prefix
the first completed real value has density at most $C2^H$.
Indeed the suffix law is bounded by $CP$ and the prefix
multiplier is at least $2^{-H}$. Its chance of exceeding
$2^U$ is exponentially small since every prefix of length at
most $H$ sends $y\ge0$ to at most $(3/2)^H(1+y)$. On $[0,2^U]$
there are $O(2^{2U})$ rounding boundaries. Their $2^{-3U}$
neighborhoods cost $O(2^{-U/2})$. This proves the assertion.

For each $i,t$ sum the last error bound over the requested
prefixes with weights $2^{-(i-1)}$. We have dropped the
requirement $\tau=t-i+1$ in this bound, without conditioning
on that event. Summing over $i$ and averaging over $t$ costs
$O(2^{-cU}\mathbb E D)$, negligible relative to (4) even for
arbitrarily rare requests.

On the remaining event both answers must be the same, using
common independent random coins if desired. At least one
history therefore has some wrong answer. Each marginal is
bounded by $CP$ before restricting to this event. This gives
the lower bound of (1).

## 3. Entropy of the first bit

Write $C_l$ for the pair of the real cell of mesh $6^{-l}$
and the first $l$ trits, and put
$$
 h_l=\mathrm H(b_1\mid C_l),\qquad
 \Delta_l=l\log 18-\mathrm H(C_l).
$$
All entropies are finite by the real half moment. We prove
$h_l\ll 1/l$.

First,
$$
                   \Delta_l\le\tfrac12\log l+O(1).              \tag{5}
$$
Reveal the independent tail after $j=\lfloor l\log18\rfloor$
bits and the count on the prefix. Together with $C_l$ this
determines the integer $2^jY_j$ modulo $3^l$ and in a half-open
interval of length at most $3^l$. It determines the word.
Recover the last one from the binary valuation, subtract
its term and repeat, including the case of no ones.
Thus $j\le\mathrm H(C_l)+\mathrm H(k_j)$, and the binomial
entropy is at most $(\log j)/2+O(1)$ by adding independent
uniform noise on a unit interval and comparing to a Gaussian
of the same variance.

### Packing a set where prepends can be undone

For two points $u,v$ of $\mathbb R\times\mathbb Z_3$ with
real parts in $[0,t)$ and $v=3^d u+B$ for diagonal integral
$B$ and $0\le d\le\eta\sqrt t$, one can couple successive
fair prepends to make them equal within $3t$ steps with
probability at least $1/2$. Here $t$ is a sufficiently large
integer and $\eta>0$ is a small absolute constant. Use the
two tracks of section 1. Apply their bits in order to the
points by $y\mapsto(3^b y+b)/2$ in both coordinates. This
evaluates the affine expressions at $u$. Since
$|B|\le2t3^d$, (2) with $s=\lceil t^{3/4}\rceil$ and
$l$ there equal to $3t-s$ gives the claim.

For large $t\le l/3$ keep points of real part in $[0,t)$ where
a best $C_l$ first-bit rule makes any error in $3t$ fresh
prepends with probability at most $1/6$. Extend the rule
to all cells, including cells of zero mass. At each step
it reads the new cell and guesses the just-prepended bit.
This set is a union of $C_{2l}$ cells. Indeed pulling the
real boundaries back through $i$ prepends gives denominators
dividing $6^l3^i$, and the required trit depth cannot increase.
The complement costs $O(th_l+t^{-1/2})$ by stationarity,
the union bound, Markov's inequality and the half moment.
Here the optimal first-bit error is at most $h_l$.

No two distinct retained points can have the preceding
relation. Otherwise there is positive probability of merger
with every guess correct on both tracks. The last bits must
then agree, and their common map is injective. Undoing the
prepends proves equality of the starting points.

Project onto $(\mathbb R\times\mathbb Z_3)/\mathbb Z$ modulo
diagonal integers. A real unit strip is a fundamental domain
of volume one for Lebesgue measure times ternary Haar
probability. Projection preserves volume on the retained set
by injectivity, using the case $d=0$. Multiplication by
three is an automorphism on the quotient and preserves Haar
probability. Indeed the trit fixes the correcting integer
modulo three when dividing, giving a unique inverse modulo
diagonal integers. The first $1+\lfloor\eta\sqrt t\rfloor$
powers give disjoint images of the projection up to null
sets. Any overlap gives the preceding relation after
cancelling common powers, and equal points with $d>0$
satisfy $(3^d-1)u=-B$, a countable exception.
Thus the retained volume is $O(t^{-1/2})$.

### Closing the entropy estimate

Put $T=\lfloor\min(l/3,1/h_l)\rfloor$, allowing $1/0=\infty$.
Take $t=\lfloor T2^{-i}\rfloor$ for $i=0,1,\ldots$ down to
the fixed large threshold for the merger. Classify by the
first retained set containing the point or by a final
remainder. The probability of missing through index $i$
is $O(2^{-i}+2^{i/2}/\sqrt T)$. Summing shows the index
has bounded mean, hence bounded entropy.

The class at index $i$ occupies at most
$O(18^{2l}\sqrt{2^i/T})$ cells of $C_{2l}$ by the volume
bound. The remainder has index $\log T+O(1)$ and uses at
most $18^{2l}$ cells per real unit strip. Its weighted
conditional entropy of the integer part is at most the
unconditional entropy of that part. Hence
$$
 \Delta_{2l}\ge\tfrac12\log\big(l/(1+lh_l)\big)-O(1),            \tag{6}
$$
including bounded $T$ by the unit strip bound alone.

For even $m$ and $n=m/2$, after $i\le n$ known bits with
count $a$, the pullback of $C_m$ has real denominator
$2^{m-i}3^{m+a}$ and ternary modulus $3^{m-a}$. The grids
align since $2^iY_i$ is integral. This partition of the
independent tail is coarser than $C_{2m}$ and finer than
$C_{m/2}$. At $i=n$ its log inverse cell volume equals
$m\log 18-n$. The deficit relative to log inverse volume
increases under equal-cell refinement since entropy increases
by at most the log number of subcells. Thus
$$
 n h_{2m}\le\mathrm H(b_1,\ldots,b_n\mid C_m)
                      \le\Delta_m-\Delta_{m/2}.
$$
The first inequality uses the chain rule term by term.
For the second, write the middle entropy as
$n+\mathrm H(C_m\mid b_1,\ldots,b_n)-\mathrm H(C_m)$
and use the deficit of the pulled back partition at $n$.
By (5) and (6), for dyadic $m\ge4$ and $l=m/4$,
$$
                   2m h_{2m}\le C+C\log(1+lh_l).
$$
Induction bounds the dyadic sequence, since the right side
grows sublinearly in $lh_l$. Monotonicity gives $h_l\ll1/l$
at every precision.

## 4. Answering the requests

At a request undo the known prefix of length $i-1$.
This leaves at least $U/2$ trits and real error at most
$2^{-U/2}$ on the independent tail, since the multiplier
is at least $2^{-H}$. Take $l=\lfloor U/10\rfloor$. Up to
$2^{U/10}$ the $O(2^{U/10}6^l)$ real mesh boundaries have
$2^{-U/2}$ neighborhoods of exponentially small total mass
by L13786. Beyond that range use the half moment. Off these
exceptions every permitted reading identifies $C_l$.
The best first-bit rule there has error at most $h_l\ll1/U$
given the prefix. Multiply the combined bound by the
probability of each requested prefix and sum to prove (1).

For whole-word recovery when $m\le H$ request each of the
first $m$ bits. Use earlier guesses in place of true earlier
bits up to the first error. Conversely any whole-word decoder
is allowed in the request problem by ignoring the earlier
bits. At $m>H$ retain the first $H$ bits for the lower
bound and use the trivial upper bound.
