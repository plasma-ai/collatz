---
name: theory/models_computation/tao_power_rate/L13806_sharp_threshold_for_defects/oscillation
desc: |
  Choose sites at the ends of short rises. Arrange the
  trials by starting height and alternate the labels of
  successive groups.
tags: []
sources: []
created: 2026-12-12T20:14:13Z
updated: 2026-12-12T20:14:13Z
---

# theory/models_computation/tao_power_rate/L13806_sharp_threshold_for_defects/oscillation

[[theory/models_computation/tao_power_rate/L13806_sharp_threshold_for_defects/_index|..]]

***

Use the notation of
[[theory/models_computation/tao_power_rate/L13806_sharp_threshold_for_defects/_proof|the convergence proof]].
We construct a binary label with lower mean zero and upper
mean one when the square-root sum diverges.

## 1. Uniformity of a lower label given the first parities

Fix large real $b$. Let $G$ be a binary label with defects only
at sites $\le 2^{b/2}$ and mean $d_G$ at infinity. Existence
follows from convergence for finite defects. For a sufficiently
small absolute $\eta>0$, $s=\lfloor\eta b\rfloor$, $b-1<v\le b$,
choose uniformly in
$$
                       2^{v-.05}<x\le2^v .
$$
Uniformly over $G,v$ and **every** prescription of the first
$s$ parity bits, one has
$$
                        \mathbb E(G\mid\text{bits})=d_G+o(1).
                                                               \tag{1}
$$

First, the average $g(w)$ through $2^w$ equals $d_G+o(1)$
uniformly for $w\ge.85b$. To see this, use
[[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_proof|L13790, Section 1]].
For $w\ge.7b$ this gives, uniformly in $G$,
$$
  g(w)-\tfrac12 g(w-1)-\tfrac12 g(w-1+\theta)=O_L(w^{-L}) .
$$
Indeed both trajectories in that comparison stay above all
defects before agreeing except at exponentially small cost,
since each step at worst halves its input. For $w\ge.8b$
iterate $\lfloor w/16\rfloor$ times at $w$ and $w+\theta$.
The binomial weights differ by a shift of one, so translation
by $\theta$ costs $O(w^{-1/2})$. The displayed estimate gives
the unit translation as well. As in the proof of convergence,
a finite net now gives uniform $o(1)$ variation on intervals
of length two about $w\ge.85b$. Integrate the display from
$w$ to infinity with $L=3$. The integrals on the left reduce
to the boundary terms
$$
 \gamma d_G-\tfrac12\int_{w-1}^w g(t)\,dt
       +\tfrac12\int_w^{w-1+\theta}g(t)\,dt
    =\gamma(d_G-g(w))+o(1).
$$
Here the upper endpoint tends to infinity for fixed $G$.
The resulting bound is uniform since the lower endpoint
estimates are uniform.

For either initial interval through $2^{v'}$, with
$v'=v$ or $v-.05$, conditioning on $s$ parities with $u$
ones gives one progression modulo $3^u$ through
$2^{w'}$, $w'=v'-s+\theta u$, up to $O(2^{s-v'})$ variation
from removing the real translation. The state after
$t=\lfloor b/8\rfloor$ further steps agrees in law up to
$o(1)$ with that from the full interval through $2^{w'}$.
Here are the details of the precision used.

- For each count $j$ of ones in these $t$ steps, the real
  interval after removal of translation has length
  $2^{w'-t}3^j$. The progression has stride $3^{j+u}$
  and residue $Y_j+3^j2^{-t}r$ for the prescribed class $r$,
  with $Y_j$ the reverse offset. The parity word and rounding
  costs are $O(2^{s+t-v'})$ in total.
- Discard $j<t/4$ at exponential cost. On the remaining
  counts use the linear excess form of
  [[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_index|L13756 (E2)]] at
  precision $j$ with $u$ extra trits, keeping the sum of
  the $j$ reverse gaps. Specifically,
  [[theory/models_computation/tao_power_rate/L13734_linear_lag_pair_cancellation_and_postcritical_survival/_proof|L13734, Step 0.1]] gives
  information $O(j^{-12})$ on each digit of index $j+i$,
  $1\le i\le\eta_{12}j$ for an absolute $\eta_{12}>0$.
  Choose $\eta$ so $s\le\eta_{12}t/4$. The sum of the norm
  errors by Pinsker is $O(b^2 b^{-6})$ over counts and digits.
  The restriction to $t$ steps weights the geometric gaps by
  $[H_j\le t]2^{H_j-t}\le1$ where $H_j$ is their total.
  The extra trits are thus replaceable by uniform trits, so
  the class shift has no effect. The full interval is a
  mixture of the different initial classes.
- In all comparisons $G$ can be evaluated after the additional
  steps. By halving, starts that could visit a low defect before
  then cost exponentially little even on any of the specified
  progressions. The full interval average is $g(w')=d_G+o(1)$.

Subtract the two intervals. Their counts on the prescribed
parity class differ by a fixed positive fraction of the larger
count. This proves (1).

## 2. A set of endpoints for each allowed interval

Assume divergence of the square-root sum. Retain only large $a$ with
$\sqrt{\delta_a}\ge a^{-2}$, losing a summable sequence.
Set
$$
 k_a=K+\left\lceil\log(1/\sqrt{\delta_a})\right\rceil,\qquad
 H_a=\lceil 100\log a\rceil
$$
for a large absolute integer $K$. Take as $A_a$ every
$y\in I_a$ reached within $H_a$ steps from **some** positive
integer $x\le 2^{a-k_a+1}$. Then
$$
                       |A_a|\le C 2^{a-2k_a}\le m_a              \tag{2}
$$
where $K$ absorbs the absolute constant $C$. More precisely,
if $T^i x\in I_a$ in this time, the affine slope
$L_i=3^{J_i(x)}2^{-i}$ is at least $2^{k_a-2}$ since the
intercept is at most $(3/2)^{H_a}=o(2^a)$. The probability
of each parity word in the starting interval is its fair
probability for large $a$. For the fair product martingale,
$$
            \sum_{i\ge0}\Pr(L_i\ge R)\ll1/R\qquad(R\ge1).
$$
Indeed first crossing costs at most $1/R$ and leaves product
at most $3R/2$. A further $l$ steps have probability at most
$\sqrt{3/2}((1+\sqrt3)/(2\sqrt2))^l$ of keeping or regaining
the threshold, by the square-root moment. Sum and count
pairs $(x,i)$ to prove (2).

## 3. Opportunities in a short part of the descent

Choose a small constant $\lambda>0$ with
$4\lambda<\gamma\eta$. Consider the allowed indices
$$
                  (1-2\lambda)b\le a<(1-\lambda)b.             \tag{3}
$$
Put $u_a=a-k_a$. When several indices give the same $u_a$,
keep one with least $k_a$. This keeps at least half the sum
of $2^{-k_a}$ by the geometric series. Keep one residue class
of the remaining $u_a$ modulo ten with at least a tenth of
their remaining sum. Write $M_b$ for the sum of
$\sqrt{\delta_a}$ in (3) **before** these two selections.
The retained sum of $2^{-k_a}$ is $\gg M_b$.

Take $b-1<v\le b$. On fair bits let $V_i=v+\log L_i$.
Test in descending order of the selected $u_a$. At first
downcrossing of $u_a$ the position lies in $(u_a-1,u_a]$.
Look for an upcrossing of $a+.1$ before falling below $u_a-5$
and within $H_a$ further steps. Stop the test as soon as any
condition is decided. The next downcrossing under consideration
cannot have occurred by then, since the selected $u_a$ are
separated by ten and a single drop is at most one.

Each test succeeds with conditional probability $\gg 2^{-k_a}$.
Tilt the fresh bits to odds with probability $3/4$. The
reciprocal likelihood is a martingale, so falling below the
lower barrier costs at most $2^{-4}$. The mean log increment
under the tilt exceeds $.18$, and $k_a\le K+2\log a+1$.
Hence failing to reach the upper barrier within $H_a$ even
without the lower barrier costs $o(1)$. At success the likelihood
ratio is at most $2^{k_a+2}$ by the overshoot bound
$\theta-1<.59$. Sum the stopped cylinders. Under the fair
law the downcrossings all occur almost surely. Successive
conditioning and a binomial tail now give
$$
 \Pr(\text{some test succeeds by time }s)
           \ge c\min(M_b,1)-O(e^{-c' b}).                       \tag{4}
$$
In fact $V_s$ lies below all $u_a-6$ except at exponential
cost, since $\gamma\eta>4\lambda$. This ensures that the
tests have finished by $s$.

For an actual start in $(2^{v-.05},2^v]$ with these first
$s$ parities,
$$
            V_i-.05\le\log T^i x\le V_i+o(1)\qquad(0\le i\le s)
$$
uniformly by halving and the product of the odd corrections.
Thus at a successful downcrossing the start of the rise is
at most $2^{a-k_a+1}$ and the end is in $I_a$. In particular
success implies a visit to $A_a$. These tests take place after
time $\lambda b/2$ for large $b$, by the unit drop bound.

## 4. Combining widely separated blocks

Take $b$ in a geometric progression of ratio
$(1-\lambda)/(1-2\lambda)$ so the intervals (3) partition
all large heights. The sum of $\min(M_b,1)$ diverges.
Pass to one residue class of the progression indices so it
still diverges and successive $b$ have ratio at least four.

Fix a finite lower level $Y$. Begin arbitrarily far along
this last progression with $2^{b/2}>Y$. At each block add
the sets (2) for its retained indices to the union. Take
$G$ to indicate no visit to the previous union before first
entering $[1,Y]$, using the whole path if there is no
entrance. Its defects are below $2^{b/2}$. The means of
these successive indicators exist by finite defects and
decrease. Suppose their limit is $d>0$.

From arbitrarily high integer log height use
[[theory/models_computation/tao_power_rate/L13790_critical_odd_count/_proof|L13790 (3)]] to
restart at $b$. Conditional on the stopped fair walk this
gives a uniform start through $2^v$ with $b-1<v\le b$.
The original and restarted states match within $O(b^{1/8})$
further steps, before any tested rise, with failure $O(b^{-3})$.
Neither path meets $[1,2^{b/2}]$ before the match except at
the same cost. Indeed starting at height $B$ the input
exceeds $2^{B-b/10}$ with exponentially small failure, and
the simultaneous count comparison gives log size at least
$V-b/10-O((1+V)^{1/4})$ at each fair height $V$ through
the stop. Use halving during the final delay, also for the
restart. The old labels therefore agree.

On the restart interval the top slice in (1) has probability
bounded below absolutely. Its first $s$ parities are fair up
to exponentially small total error. By (1) every such prefix
has conditional old mean at least $d/2$ on that slice for all
large $b$. By (4) the decrease in the means in passing to the
new block is at least
$$
                      c d\min(M_b,1)-O(b^{-3}).
$$
In this comparison the gain counts only $G=1$ paths which
visit a new site before reaching $[1,Y]$. No condition on
visits to the new sites before the match is needed. The lower
bound contradicts divergence. This proves that a finite group
above any given height suffices for a visit before $[1,Y]$
with limiting probability arbitrarily close to one.

Finally alternate the colors of successive finite groups
of sites. Choose the next
lower cutoff above earlier groups. Take each group large
enough for a visit before that cutoff with limiting probability
above $1-2^{-k-1}$ at stage $k$. Pick increasing integer
sampling heights with success fraction above $1-2^{-k}$
and reserve all the finite prefixes through the successful
visits before placing any later groups. Color every integer
by its first visited site in the resulting union, zero on
no visit. Only members of the union can be defects, so (2)
respects the individual budgets. The extreme subsequences of
averages follow from the reserved prefixes.
