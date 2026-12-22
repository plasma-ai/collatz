---
name: theory/models_computation/tao_power_rate/L14113_changes_in_prescribed_binary_classes/_proof
desc: |
  Count possible endpoints by exposing their next bits.
  Estimate intersections of successful tests by comparing
  the time left for a rise with the number of unexposed bits.
tags: []
sources: []
created: 2026-12-19T07:12:01Z
updated: 2026-12-19T07:12:01Z
---

# theory/models_computation/tao_power_rate/L14113_changes_in_prescribed_binary_classes/_proof

***

Use the [[theory/models_computation/tao_power_rate/L14113_changes_in_prescribed_binary_classes/_index|statement and notation]]
above. All logarithms below are binary.

## 1. Convergence

In the [[theory/models_computation/tao_power_rate/L13806_sharp_threshold_for_defects/_proof|occupation proof of L13806]],
replace $\sqrt{\delta_a}$ in (2) by $p_a+2^{-a/3}$.
Indeed $q\le(2a)^{1/4}$ there. For $d_a>a/2$ use
$R_q\le3^q$ on at most $1+2^{a/2}$ sites. Otherwise
the binary progression of length $2^a t_a$ runs through
complete periods modulo $3^q$ and at most one extra part.
By [[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_index|L13779]] (a),
the number of selected sites with $R_q>H$, divided by
$2^a$, is
$$
              O(\min\{\delta_a,t_a\min(1,H^{-2})\}).
$$
Integration gives $O(p_a)$. This proves the replacement.
Equations (1) and (5) there now accumulate a summable
error. Fixed times cost $o(1)$ since actual fractions are
at most $p_a+2^{-a}$. The same proof gives convergence in
total variation.

Label each start by the first visited member of the
allowed set, with a separate symbol for a miss. Changes
lie in the set. A visit before entry requires a first
label larger than $Y$, excluding the miss symbol. Tightness
proves the visit bound.

## 2. Eligible endpoints

Assume divergence. Use the
[[theory/models_computation/tao_power_rate/L13806_sharp_threshold_for_defects/oscillation|oscillation proof of L13806]],
retaining only large $a$ with $p_a\ge a^{-2}$. A zero
quota contributes zero. A real allowance can first be
rounded down, since this changes $p_a$ by at most $2^{-a/2}$.
An empty prescribed class at large $a$ requires
$2^{d_a}3^e>2^a$, using $e=0$ without trits. Its contribution
is summable. In the retained range $2^a\delta_a\ge 2^a p_a^2$
tends to infinity.

For each prescribed trit class choose a fixed parity word
with that output class and log slope of absolute value
below $.01$. Work back from an odd representative through
$e$ odd returns. At each step choose $1\le g\le4$ making
$(2^g y-1)/3$ integral and prime to three. The two integral
choices have powers differing by a factor four, so at most
one fails. Reading forward gives $e$ ones with the required
output trits since the slope numerator contains $3^e$.
Prepend bits for total length $n$ and count $J$ with
$|J\log 3-n|<.01$, possible by irrationality with $J,n-J$
arbitrarily large. Write $L$ for the maximum word length,
using the empty word without trits.

For a sufficiently large fixed $K>L+12$ take
$$
 k_a=K+\lceil\log(t_a/p_a)\rceil,\quad
 u_a=a-k_a,\quad H_a=\lceil100\log a\rceil .
$$
Thus $w_a=2^{-k_a-d_a}\asymp_K p_a$ and
$k_a+d_a\le K+1+2\log a$. As in §2 there, take all
eligible sites in $I_a$ reached within $H_a$ steps from
some positive start through $2^{a-k_a+1}$. For time $i$
relax the interval test to the necessary multiplier bound
$3^{J_i}/2^i\ge2^{k_a-2}$ and ignore trits. For each
preceding word exactly one next word of length $d_a$
specifies the binary class. This costs exactly $t_a$ in
counting starts since $i+d_a\le a-k_a+1$. Thus (2) there
bounds the endpoint count by
$$
 C2^{a-2k_a}t_a\le C2^{a-2K}p_a^2/t_a\le m_a .
$$
A bound below one here means that no site is selected.

## 3. Overlapping tests

Use the band (3) of §3 there, at height $b$.
Keep a residue class of $u_a$ modulo ten of greatest
$p_a$ sum, **including all ties at each level**. On the
same fair stream use the walk $V$ there, with upward
step $\beta=\log(3/2)$ and downward step $-1$.
For index $i$ start at the first downcrossing $s_i$ of
$u_i$. Require a rise to $i+.1$ before falling below
$u_i-5$, within $H_i-L$ steps. At that first upcrossing
require the chosen trit word, ending at time $b_i$, then
the binary word through time $D_i=b_i+d_i$. Times count
bits already read. Call the success $E_i$. Use the decision
time on failure when stopping the exposure.

By the tilted estimate of §3, $\Pr(E_i)\asymp w_i$.
Indeed shortening the deadline by $L$ preserves the drift
margin, the trit word costs a fixed factor and the last
bits cost $t_i$. At $b_i$ the walk lies in $[i+.09,i+.70]$.
The error between the walk and an actual log height on
the top slice is in $[-.05,o(1)]$. The visit at $b_i$
therefore counts in §2 above. The last bits verify the
class after the visit.

Here are the pair bounds. All constants may depend on $K,L$.
Write $Z$ for the number of successes.

**Different levels.** Order by $u_i>u_j$. On $E_i$ the
lower barrier and $K>L+12$ give $s_j>b_i$. The part with
$s_j\ge D_i$ costs $O(w_i w_j)$ by fresh bits. Otherwise
expose through $D_i$ on $E_i$. By the maximum fall speed,
$$
           0<D_i-s_j\le r=d_i-(i-u_j).
$$
If $r<k_j$ the required rise for $j$ is still ahead.
Stopping the martingale $2^V$ bounds its conditional
probability by $2^{r-k_j}$, followed by fresh binary bits.
If $r\ge k_j$, at most $r-k_j$ of those bits could already
be exposed since $b_j\ge s_j+k_j$ on success. Expose through
$\max(D_i,b_j)$ if needed. In either case this part costs
$$
         O(w_i2^{r-k_j}t_j)=O(w_j2^{-k_i-(i-u_j)}).
$$
For fixed $j$ the sum is $O(w_j)$ since $i>u_j$ are distinct.

**Same level.** Let $u_i=u_j$, $h=i-j=k_i-k_j>0$.
Bounded $h\le L+4$ costs $O_L(w_j)$ in total for each $j$.
Otherwise the higher crossing cannot precede $b_j$, even
during the appended word. From $b_j$ it requires at least
$(h-.60)/.59>5h/4$ steps. Now expose through $D_j$ on
$E_j$. If $d_j\ge5h/4$, condition further at $b_i$ if
needed. At most $d_j-5h/4$ bits of the higher binary
test could be exposed at $D_j$. The joint cost is
$$
             O(w_j2^{d_j-5h/4}t_i)=O(w_i2^{-h/4}).
$$
If $d_j<5h/4$, the height through $D_j$ after $b_j$
is at most $j+.70+.59(5h/4)$. The martingale gives a
joint bound $O(w_j2^{-.26h})$. Both sums are geometric.

Thus $\mathbb E Z^2\ll\mathbb E Z+(\mathbb E Z)^2$.
Cauchy-Schwarz gives (4) there with band mass $\sum p_a$.
For the finite prefix of length $s=\lfloor\eta b\rfloor$
require the walk below all restart levels at
$s-\max_a(H_a+d_a)$. The extra time is $O(\log b)$ and
the linear drift margin gives the same exponential failure
bound. All successful visits are now certified on this prefix.

## 4. Visits and oscillation

Apply §4 there. In particular §1 there conditions the old
avoidance label on each whole prefix. The restart comparison
of [[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_index|L13790]] (3)
finishes before any tested rise except at summable cost.
The capped band masses still have divergent sum on some
separated subsequence. Consequently above any cutoff $Y$
one can choose a finite group in fresh intervals with
limiting probability of a visit before entry into $[1,Y]$
arbitrarily close to one.

Choose successive such groups with increasing cutoffs
tending to infinity and failure limits at most $2^{-j-1}$
at group $j$. For any fixed $Y,l$, take $l$ sufficiently
late groups. A union bound gives lower limiting probability
arbitrarily close to one for visiting all of them before
entry into $[1,Y]$. Their union over all groups is allowed.

For oscillation, at each stage take an increasing sample
size giving failure at most $2^{-j}$. Require the next
cutoff to exceed the preceding groups and all sites on
the finite successful prefixes through their group visits.
Color by the parity of the first group visited, zero on
a miss. The reserved prefixes give the two extremes and
every change lies in a group.
