---
name: theory/models_computation/tao_power_rate/L14551_sampling_strict_inverse_sections/_proof
desc: |
  Separate the complete cuts of an integer history, sum
  over ordered log positions and charge each short cluster
  by its entrance congruence. Approximate the density on
  the shrinking sections by continuous functions.
tags: []
sources: []
created: 2026-12-24T06:21:03Z
updated: 2026-12-24T06:21:03Z
---

# theory/models_computation/tao_power_rate/L14551_sampling_strict_inverse_sections/_proof

***

Use the notation of
[[theory/models_computation/tao_power_rate/L14551_sampling_strict_inverse_sections/_index|L14551]].
A unit here is a positive integer prime to three. Write
$J_t(x)$ for the number of odd departures through the first
$t$ steps, excluding the terminal site. The gauge satisfies
$h(cr)/h(r)\to c$ as $r\downarrow0$ for each fixed $c>0$.
Comparison of covers in both directions gives $H(cE)=cH(E)$.

## 1. The geometric partition

A strict path from $x$ to $u$ is a first visit. It cannot have
reached the least odd cycle site earlier, since that site would
be on the same cycle as $u$ and at most $u$. The minimum of
a cycle is odd because halving decreases even sites. Consequently
$$
 q(x)=q(u)\frac{x3^{J_t(x)}}{2^t u},\qquad D_u=q(u)K_u^* ,
$$
where $K_u^*$ is the strict mark closure in
[[theory/models_computation/tao_power_rate/L14313_hausdorff_measure_of_first_visits/_proof|L14313, proof §2]].
The sum of the reciprocal departure sites on this prefix is
at most $u^{-1}\sum_{i\ge1}2^{-i/128}$. Hence
$\operatorname{diam}D_u\ll1/u$.

For a unit $u$ let $\kappa_u$ be the limiting sum of $u/x$
over strict arrivals at a fixed duration as that duration
tends to infinity, from L14031 proof §1.
The mass of strict arrivals to $u$, with weights $1/(x\ln X)$
for $x\le X$, tends by L14313 proof (5) to
$$
 A_u=\kappa_u/(u\gamma\ln2),\qquad
 \gamma=1-\tfrac12\log_2 3,\qquad A_u\asymp1/u.
$$
For odd $u$ this equals $2b_u/u$ with $b_u$ from L13814 (1).
Indeed the strict arrivals are all successive doubles of the odd
strict arrivals, since the target is odd. Apply L13814 (2) with cutoff
$X/2^i$ for each $i$ with $2^i u\le X$. Divide by $u\ln X$
and sum with weights $2^{-i}$. Dominated convergence gives
the factor two. Use the value $A_u=0$ for multiples of three.

Two properties are needed.

1. The $K_C$ of distinct components have null intersection
   even after arbitrary fixed relative dilation. Within a component
   $H(K_C\cap r K_C)=0$ for every fixed $r>0,\ r\ne1$.
2. For distinct units $u,v$ the sets $D_u,D_v$ are disjoint
   modulo $H$ unless one site is a strict arrival to the other.
   In that case the corresponding sets are nested and
   $\mu(D_u)=A_u$ for every unit $u$.

For the first assertion use the exhaustion in L14316 proof §§2 and 3 by
scaled first-visit closures at a common target advancing on an escape
ray, or one fixed cycle minimum. Across components each piece lies
in a scaled all-visit closure, so L14313 (2) excludes positive
intersection. On one ray take the later of two targets to include
both pieces, using their nesting. At one target distinct dilates
of the first-visit closure have null intersection by L14174 (1)
and L14313 (1). The countable closure remainders are harmless.
Consequently
$$
 \mu|K_A=\mu_A,\qquad H|K\asymp\mu                             \tag{6}
$$
with absolute constants. Indeed L14316 compares the measures
on each component with the same bounds and adds the limiting
laws over components. Pairwise null intersection now permits
adding the restricted Hausdorff measures as well.
For any prescribed countable subgroup
of positive scales, delete the null intersections to leave a
full-measure subset of $K$ meeting each dilation orbit at most
once. This does not give one exceptional set for all real dilations.

For the second assertion write $B_u$ for L14313's all-visit
closure, in the coordinate $x3^j/2^t$. Since
$D_u\subset(q(u)/u)B_u$, a positive intersection gives, after
interchanging names if necessary, a path $T^t v=u$ with
$$
       q(v)/v=(q(u)/u)\,3^{J_t(v)}2^{-t}.
$$
Now split the strict paths at $u$ by their first $t$ inverse
steps. Infinite strict paths give the entire closure by padding
with doublings and compactness. Each prefix ending at $w$ with
count $j$ gives a set inside $(q(u)/u)3^j2^{-t}B_w$.
Nonunit endpoints permit only doublings and give singletons.
For positive intersection with $D_v$, L14313 (2) now needs a path
with multiplier an integral power of three. Its duration is zero
by unique factorization, so $w=v$. Hence the path to $u$ is
strict. Conversely concatenating strict paths preserves strictness
and gives $D_v\subset D_u$. Every nontrivial strict arrival
starts at a larger site.

Write $P(u)$ for the site $T^i u$ at the first global minimum
of $2^{i/128}T^i u$. It is odd since an even site would lower
the tilted value at the next step. It is a unit for unit $u$
because $T$ preserves this property.
Each unit $u$ is a strict arrival to its head $P(u)$. Strict
arrivals to $u$ have that same head. Thus the heads have disjoint
images modulo $H$, and each head image carries its weighted
strict walk of mass $A_{P(u)}$. To see exhaustion, the log-weighted
law of $q$ is $\mu$ by partial summation. L13778 gives tightness
at the heads also under those weights, and L14313 proof §2 identifies
the law on each head by the strict walk multiplied in coordinate by
the head product. At a fixed number of complete blocks from a head
$v$, every endpoint $u$ determines its list by forward iteration.
Its probability is $A_u/A_v$ by L14313 proof (4), and the projected
continuations lie in $D_u$. Distinct lists at this depth have
null overlap by the second assertion's nesting test, since a strict
extension adds at least one block. Every unit occurs at its own
finite block depth. This proves the mass assertion and identifies
the conditional law on each $D_u$ with the remaining strict walk.
In particular the indicators defining $N$ read off the odd
complete cuts of one history. All these statements are simultaneous
outside one null set by countability.

In particular $H(D_u)$ is positive and finite by (6).
The section probabilities use genuine cuts. In inverse order
from $v$ with successive sites $v_i$, these are precisely the
dates whose heights $\log_2(v_i/v)-i/128$ are strictly below
every later height. On a finite list the last date is a cut.
The complete blocks are the intervals between successive cuts.
A strict extension at a join puts all later heights above that
join. Thus it preserves both the cuts and the noncuts before it,
even when some heights agree.

## 2. Counting cuts

For $Q$ of law $\mu$ use $N=N(Q)$ as in the statement.
The reciprocal mass of $U$ is $L/(3M)+O(e^{-W})$ by summing
in one class of spacing $2\cdot3^\ell=3M$. Indeed the count in
each interval differs from its length divided by the spacing
by at most one, so partial summation gives this error. Thus
$\mathcal G$ has mass $1+o(1)$ uniformly.

For each fixed duration $t$, the strict row
$\sum_x u/x$ ending at $u$ tends, as $u\to\infty$ in the
ordinary sense and $u\to a$ ternarily, to a locally constant
function of $a$. Indeed at fixed depth the tests of integrality
use only $t$ trits, the height comparisons stabilize by irrationality
of $\log_2 3$, and $u/x\to3^j2^{-t}$ for each word.
The row differs from $\kappa_u$ by $O((1+t)^{-8})$ uniformly
by L14031 proof §1. Thus these locally constant limits converge
uniformly. Define $\beta(a)$ as their limit divided by
$2\gamma\ln2$. It is continuous and bounded above and below by
positive constants. Uniformly for the sites in $U$,
$$
                  A_u=(2\beta(a)+o(1))/u.                    \tag{7}
$$

Suppose an odd cut is at $u$. A subsequent odd cut $v>u$
is possible exactly for a strict arrival $v\to u$. Its conditional
mass is $A_v/A_u$. The same rule gives all joint masses by
nesting. Put $R=\ln(v/u)$ and $B=C\ell$ with a sufficiently
large fixed $C$. For a full unit-length interval of $R$
starting beyond $B$, the total conditional mass of such $v$
in the specified residue class is
$$
                  (2\beta(a)+o(1))/(3M).                     \tag{8}
$$
Indeed L13814 (1) at $d=0,e=\ell$ gives the count through
$X$ as $(b_u+o(1))X/(3^\ell u)$ uniformly at both ends
and throughout. Partial summation, (7), and $A_u=2b_u/u$
give (8). Choose $C>\ln(2)/\eta$ for the constant $\eta$
in L13814 (1), leaving room for every fixed number of extra
trits as $\ell$ grows. Partial intervals cost $O(1/M)$. Imposing $d'$
further fixed trits in the same class multiplies the leading
term by $3^{-d'}$. The formula holds as well for the first
selected cut in a tuple conditional on any fixed odd unit when its
log distance exceeds $B$. Without conditioning, use (7)
and the spacing $3M$ directly, with no strict arrival test.

For shorter log gaps the following uniform bound avoids a factor
of $\ell$. In $n\le R<n+1$, integer $n\ge0$, the duration
is $O(n+1)$ by strictness. At fixed duration $t$ and count
$j$, $v=(u-Y)2^t/3^j$ with $0\le Y\le C_0$ and
$(u-Y)/u\gg1$ by L14313 proof (3) and strictness. Indeed if $k_i$ counts
odd inverse steps through date $i$, the offset $Y$ sums
$3^{k_i}2^{-i}/3$ at those steps. Strictness gives
$3^{k_i}2^{-i}<2^{-i/128}$, so the sum is bounded. Hence all candidate
integers for this pair lie in an interval of length $O(\exp n)$.
Each costs $O(\exp(-n))$ conditionally. Summing over pairs gives
$$
      O\big((1+n)^2(M^{-1}+\exp(-n))\big).                    \tag{9}
$$
Summed through $B$ this is bounded. If one retains only durations
above $D$, the sum is $O(\ell^3/M)+O(\exp(-cD))$
for an absolute $c>0$, since $R>t\ln2/128$.

Set $\tau_\ell=2\beta(a)L/(3M)$. By (7) the first moment is
$(1+o(1))\tau_\ell$. For $L/M\to\infty$, the pairs listed in increasing order
with gap at most $B$ contribute $O(\tau_\ell)$ by (9).
For larger gaps (8) integrated over the two ordered log positions
gives $(1+o(1))\tau_\ell^2/2$ for the expected number of
unordered pairs. In detail, subdivide into unit intervals and
sum the number of later full intervals after deleting $O(B+1)$
positions per first interval. The end intervals contribute
$O((L+1)/M^2)$ to the long pair count. Thus
$$
           N/\tau_\ell\longrightarrow1\quad\text{in }L^2(\mu)
                \quad(L/M\to\infty).                          \tag{10}
$$
All these bounds allow moving addresses.

## 3. Clusters at the boundary

Now fix $a$ and $L/M\to\lambda\in(0,\infty)$. For any fixed
order $k$, expand $\mathbb E\binom Nk$ in increasing $u$.
All choices have bounded total mass for fixed $k$, by (8) and (9)
applied successively. Indeed the total conditional mass of
outgoing choices is $O(1+\ell^3/M+(L+1)/M)$. A tuple of
increasing sites has zero mass unless all successive pairs
are nested, in which case its mass is the initial mass times
the successive ratios. In gaps $R\le B$ discard durations above
$D$, at total cost $O_k(\ell^3/M+\exp(-cD))$ with constants
also allowed to depend on $\lambda$. For fixed $D$ group the
remaining tuples into clusters separated by log gaps $>B$.

For a short gap of fixed duration $t\le D$, write
$2^t u=3^j v+b$ for the forward word. Since $u,v\equiv a$
modulo $3^\ell$, a word persisting for arbitrarily large $\ell$
requires $(2^t-3^j)a=b$ in $\mathbb Z_3$. The rational
fixed point has odd denominator and its parity itinerary is this
word. Indeed the affine fixed point equation gives the required
first parity modulo two, and cyclically shifting it gives the
next parity at every step. The endpoints are odd, so the word
starts with an odd departure. All suffix tests stabilize to (3)
at the large integers here. Thus only multiples $t=mp$ of
the indicated primitive period occur. Conversely (3) on the
primitive lap implies it on every suffix of every repeated lap.
The full slope is below one, so $b>0$ gives $a>0$.

Let $j_p$ be the lap count. Given the first integer $u$ of
a cluster and prescribed successive multiples $m_i$, put
$m_*=\sum m_i$. The exact additional restriction is
$$
                  u\equiv a\bmod 3^{\ell+j_p m_*}.            \tag{11}
$$
Indeed the successive inverse values after $m$ cumulative laps
are $a+2^{mp}(u-a)/3^{j_p m}$. The inverse words give positive
integers with the required parities for all large $u$ under
(11). This follows also by reversing the last step successively,
since the numerator congruence forces each odd inverse to be
integral and even inverses are doublings. Each intermediate lap
then remains in the class. The conditional mass from first to
last cut of the cluster is asymptotic to
$(3^{j_p}/2^p)^{m_*}$ by (7). Among entrances to this cluster
(11) costs $3^{-j_p m_*}$ by (8), or by direct spacing for the
first entrance. Hence each internal gap contributes $2^{-pm_i}$,
including the cost of the extra trits.

For $c$ clusters the ordered log positions of their entrances
contribute $\tau^c/c!$ in the limit. To justify the count, keep
$k,D$ fixed. The log span of a cluster is $O_{k,D}(1)$.
Partition the window into unit intervals. For distinct ordered
entrance intervals separated by more than $B+O_{k,D}(1)$
and clear of the right boundary, (8) with the fixed extra trits
applies uniformly, successively from the last entrance back to
the first. For the permitted tuples in the boundary strips or
within $B+O_{k,D}(1)$ of another entrance the long gap bound
per interval is still $O(1/M)$, and there are
$O_{k,D}((B+1)(1+L)^{c-1})$ such choices. Their contribution
tends to zero. Let $D$ increase after $\ell$. The sum per
internal gap tends to $\sum_{m\ge1}2^{-pm}=\theta$, or zero
in the absence of a qualifying lap. We obtain
$$
 \lim\mathbb E\binom Nk
    =\sum_{c=1}^k\binom{k-1}{c-1}\frac{\tau^c}{c!}\theta^{k-c}
                       \quad(k\ge1).                          \tag{12}
$$
The binomial factor counts the compositions of $k$ into $c$
positive cluster sizes. These are the coefficients of (4) at
$z=1$. Indeed a positive geometric variable of mean $1+\theta$
has generating function $z/(1-\theta(z-1))$. A Poisson number
of these with mean $\tau/(1+\theta)$ gives (4). Its exponential
moment near zero determines the law. The binomial moments give
all ordinary moments, proving convergence in distribution.

For example, the lap at $a=1$ fails strictness at the small
integer 1 itself. But for large $u\equiv1\bmod 3^{\ell+1}$
the inverse site $(4u-1)/3$ gives a strict extension in the
class. Its mass ratio tends to $3/4$, and the extra trit costs
$1/3$. The gap therefore contributes $1/4$, giving $\theta=1/3$
after summing multiples. By (12) the variance is
$\tau(1+2\theta)$.

The same calculation works conditionally on each fixed $D_z$
for odd unit $z$, using (8) for the first entrance. Almost
every history has arbitrarily late odd cuts. Apply (10) along
a sequence of windows with $W\to\infty$ and $L/M\to\infty$
and take a subsequence with summable probabilities of an empty
window. The odd cylinders therefore generate the Borel sets modulo
$\mu$, since the nested cylinders shrink to the coordinate.
More explicitly every open set is, up to a null set, the union
of those odd cylinders it contains. Finite unions reduce to
disjoint ones modulo null sets. Approximation now gives the
conditional conclusion for every fixed Borel event, and by
simple function approximation for every fixed law absolutely
continuous with respect to $\mu$, including (6)'s Hausdorff laws.

## 4. Recovering the density

First replace $H_u$ in $\mathcal G$ by
$\mu_u^*=\mu|D_u/A_u$. The resulting measure has density
$$
 F_\ell(q)=\frac{3M}L\sum_{u\in U}\frac{1_{D_u}(q)}{uA_u}
             =(1+o(1))\,N(q)/\tau_\ell                        \tag{13}
$$
relative to $\mu$, with uniform multiplicative error. For
$L/M$ bounded below this is bounded in $L^2(\mu)$ by (8),(9).
Equation (10) gives sufficiency in (1) for the replacement.
Equation (12) and uniform integrability give (5) for it.

Write $f=d\mu/d(H|K)$, bounded above and away from zero by (6).
For any continuous $g$ on $K$,
$$
 \|H_u-\mu_u^*\|_{\rm TV}
 \ll \int |f-g|\,d\mu_u^*+\operatorname{osc}_{D_u}g .
$$
Indeed $d\mu_u^*/dH_u=f/\int f\,dH_u$. The denominator is
bounded above and below by positive constants. To estimate the
mean absolute deviation, replace $f$ by $g$ in both terms,
then use $H_u\ll\mu_u^*$. Sum with the weights in $\mathcal G$.
The oscillations vanish uniformly as $W\to\infty$, and the integral term is
bounded by $O(\|f-g\|_{L^2(\mu)}\|F_\ell\|_{L^2(\mu)})$.
Continuous approximation gives an $o(1)$ total variation cost.
For a weight $w$ as in (1), replace $H$ by $wH$ and $f$
by $f/w$ throughout this comparison.
When $L/M\to0$, the union of the $D_u$ has $\mu$-mass at
most $\mathbb E N=o(1)$, which gives distance tending to 2.
Restriction using (6) proves the simultaneous conclusion in (1).
For (2) average (1) over the $M$ unit classes with
$W=\ell^2,\ L=\ln X-W$, choosing $\ell\to\infty$ so slowly
that $M=o(\ln X)$. The omitted initial harmonic mass after
normalization is $O((1+W)/\ln X)$.

## 5. Moving classes

If $L/M$ does not tend to infinity, take a subsequence on
which it tends to a finite $\lambda\ge0$. The case $\lambda=0$
was settled by the support bound. Otherwise pass to a further
subsequence along which the addresses $a_\ell$ tend ternarily
to $a$, by compactness. By continuity $\tau_\ell\to
2\beta(a)\lambda/3=\tau$.

Pass again so that $a_\ell\equiv a\bmod 3^\ell$ either holds
throughout or fails throughout. In the former case the sections
are exactly those for the fixed address $a$. In the latter case
no bounded positive duration survives. Indeed if a fixed word
of length $t$ recurs infinitely often, its affine equation gives
$(2^t-3^j)a_\ell\equiv b\bmod 3^\ell$ at each occurrence.
The first departure is odd, so $j\ge1$ and the coefficient is
a ternary unit. Taking the limit gives $(2^t-3^j)a=b$, forcing
the excluded congruence. There are only finitely many words
at each bounded duration.

Thus in the latter case Section 3 gives (12) with $\theta=0$,
since all fixed short gaps are absent and the tail estimate
is uniform. In either case Section 4 gives the positive limit
in (5) along this subsequence. Positivity follows already from
$\Pr(Z=0)=\exp(-\tau/(1+\theta))>0$. This proves necessity
in (1), also for the fixed reweightings.
