---
name: theory/models_computation/tao_power_rate/L14442_first_cuts_at_consecutive_reflected_levels/_proof
desc: |
  Retain both counts when propagating a model row. Compare
  blocks at decreasing distances from first passage. Use
  separated pairs to count first cuts and to arrange the
  first returns at several levels in decreasing order.
tags: []
sources: []
created: 2026-12-23T03:08:46Z
updated: 2026-12-23T03:08:46Z
---

# theory/models_computation/tao_power_rate/L14442_first_cuts_at_consecutive_reflected_levels/_proof

***

Use the excursion and hypotheses of
[[theory/models_computation/tao_power_rate/L14442_first_cuts_at_consecutive_reflected_levels/_index|L14442]].
Write $\tau_j$ for first reaching positive level $j$,
with value infinity on failure. We first condition on reaching
the lowest level $d$ tested. We will obtain a common sampling
law just below $d$, before any of the cuts to be tested.
Translated labels enter only after this reduction. We use
the extra hypotheses (S) and (V) only for (1a).
Use $\|\cdot\|_1$ for summed or integrated absolute mass.

## 1. A model for the approach to the first level

Use the rows of L14123 with reference level $d$. For independent
gaps $g_i$ of law $2^{-g}$ on $g\ge1$, put $H_i=\sum_{l\le i}g_l$
and $Y_q=\sum_{i=1}^q3^{i-1}2^{-H_i}$. Let $f$ be the
left-continuous density of the real limit, zero on $x\le0$,
and put $R_q(A)=3^q\Pr(Y_q\equiv A\bmod 3^q)$, interpreting
powers of two by inversion. For $j\sim d$, write $\nu_j$ for
the probability at level $j$ obtained by normalizing
$$
         3^{-j}R_v(A)f(A/3^j),\qquad
         v=\lfloor\sqrt d\rfloor,\quad A\ge1.                  \tag{2}
$$
By L14123, proof §1 (Grid), the normalizer is $1+O_P(d^{-P})$
for every $P>0$. The scaled intercept has tail $O(1/x)$ above
$x\ge1$. By L13756 (E3) replacing $v$ by any $1\le u\le v$
costs $O_P(u^{-P})$ in absolute mass before normalization.
Indeed on each block of $3^j$ integers the average of
$|R_v-R_u|$ is this small. The bounds for $f$ on successive
blocks are summable by $f(x)\ll(1+x)^{-2}$ on $x>0$.

By L14124, proof §1, from positive levels the stopped level
is a martingale with increments of magnitude at most one.
Its moves form a simple symmetric walk and the conditional
mean wait through a move is at most four.
A move occurs when $A$ is odd. In particular the first step
enters $(1,2)$ with probability $1/2$ and otherwise dies, so
$\Pr(\tau_j<\infty)=1/(2j)$ by ruin. Set
$$
 D_0=\lfloor d^{13/25}\rfloor,\qquad j_0=d-D_0 .
$$
Replacing conditioning on reaching $d$ by conditioning on reaching
$j_0$ costs at most $D_0/d$ in total variation. At $\tau_{j_0}$
the intercept has $O(d)$ bits with probability tending to one.
Indeed L14124, proof §7 (A), from $(1,2)$ bounds the expected
sum of $\sqrt{A/3^{j_0}}$ over all visits there by an absolute
constant. Even after multiplication by $2j_0$ this controls the
tail above $A=3^{j_0}2^d$.

At this entrance replace the intercept $A$ by an independent
$A^*$ of law $\nu_{j_0}$. Couple the futures by using the
same unread bits. For $h=\lfloor d^{51/50}\rfloor$ take these
as the shortcut parities of $Y$ uniform modulo $2^h$.
Parity words are uniform by successive lifting, since changing
an input by $2^i$ preserves the first $i$ bits and changes
the next state by an odd number. The other stream starts at
$A-3^{j_0}Y$ or $A^*-3^{j_0}Y$, also uniform on binary periods.
The affine relation after each step is
$$
       T^i(A-3^{j_0}Y)=A_i-3^{j_i}T^iY
$$
until death, by the update. On the stated size range for both
intercepts, L13744(b1) gives probability $O(\sqrt{d/h})$ of
failing to meet by $h$ with equal odd counts. Adding a common
multiple of $2^h$ to the inputs preserves their parity words.
At equal counts the two affine multipliers agree, so the
difference of the iterates is unchanged. One can therefore
use positive representatives with the given shift. Equal counts
and images imply equal levels and intercepts.
By the martingale maximal inequality either path reaching zero
or $d$ before coupling costs at most $O(h/D_0^2)$ in addition.
Both errors vanish. Thus for the lists at $d$ and above we may
start at $\nu_{j_0}$ without further conditioning, up to $o(1)$
in total variation. This also compares the intercepts at the
first visit to $d$, with a separate symbol on failure.

## 2. Propagating one row with both counts

From a model row at $|j-d|\le d^{11/20}$ run
$1\le n\le d^{49/50}$ steps. Write $a',c$ for the counts of
ones in the $e,b$ words and $p_n(l)=2^{-n}\binom nl$.
Let $P_{a',c}$ be the sublaw of the terminal state with these
counts, including level $j'=j+a'-c$. We claim
$$
 \sum_{a',c}\|P_{a',c}-p_n(a')p_n(c)\nu_{j'}\|_1
                 \ll n^{-1/3}.                                \tag{3}
$$
Zero cannot be reached during these steps. We impose no
restriction about reaching $d$. We give the proof for large
$n$, since the left side is always at most two.

Write $V(w)$ for the image of zero under the successive maps
$x\mapsto(3^{w_i}x+w_i)/2$. First use **independent** fair
words $e,b$ with counts $a',c$. Independently draw $Z_0$ with
law $3^{-u}R_u$ modulo $3^u$ and $W_0$ with density $f$, where
$u=\lfloor n^{1/4}\rfloor$. Form
$$
 \begin{aligned}
 Z&=V(e)+3^{a'}2^{-n}Z_0\pmod {3^{a'+u}},\\
 W&=V(b)+3^c2^{-n}W_0 .
 \end{aligned}                                                 \tag{4}
$$
We compare these coordinates separately and then justify the
integer sampling that relates them to the actual pair.

### The ternary coordinate

At positive count $a'$ the gaps read from the end of $e$ give $Y_{a'}$
with the additional weight
$[H_{a'}\le n]2^{H_{a'}-n}$. This accounts for the remaining
zeros. For $a'\ge n/4$ apply L13756 (E2) with gap count $a'$,
retained precision $u$ and total precision $a'+u$. Indeed
$u\le\sqrt{a'}$ for large $n$. The weight is at most one and
depends only on the retained gap total.
Thus replacing the digits above $u$ by uniform lifts costs
$O_P(nu^{-P})$ summed over these counts. The added term from
$Z_0$ preserves each such uniform lift. Smaller counts cost
exponentially little in $n$.

Set $s=\lceil n^{1/3}\rceil$. The final $s$ bits have at least
$u$ ones except with probability exponentially small in $s$.
The low $u$ trits then agree with those obtained by extending
this suffix backwards by fresh fair bits, which gives exactly
the $Y_u$ residue law. To separate that law from the count,
replace the suffix count in the total by an independent copy.
For two independent suffix counts $D,D'$ the cost is at most
$$
         2\max_l p_{n-s}(l)\,\mathbb E|D-D'|
                    \ll\sqrt{s/n}\ll n^{-1/3}.                 \tag{5}
$$
Indeed the prefix count is independent of the retained data,
and a unit translation of its unimodal mass costs twice its
peak. Restoring uniform lifts at the retained total gives
target masses $p_n(a')3^{-a'-u}R_u(z)$ for $(a',Z)$.

### The density and its samples

We detail the approximation used both for the real coordinate
and for rounding. For an integer parameter $N$, take
$l=\lfloor N^{1/4}\rfloor$ and $M=\lfloor\sqrt N\rfloor$.
Apply $L^l$ of L13786 to a fixed smooth probability density
supported on $[1,2]$, where
$$
             LF(x)=\tfrac13\sum_{g\ge1}F((2^g x-1)/3).
$$
Keep only terms with every gap at most $M$, giving $F_N\ge0$
of variation at most $(M/3)^l$ times the initial variation,
hence $\exp(o(N))$. For fixed $\eta>0$, mesh $0<h\le e^{-\eta N}$
and any translate $w$ we have, for every $P>0$,
$$
 \|f-F_N\|_1+
 h\sum_{x\in w+h\mathbb Z}|f(x)-F_N(x)|\ll_{\eta,P}N^{-P}.       \tag{6}
$$
Indeed the full iterate has the common quadratic envelope of
L13786, proof §5, and converges uniformly to $f$ to every
inverse power of $l$. Use the envelope beyond $N^{P+2}$ and
uniform convergence inside. The omitted terms are covered by
$O(M^l)$ intervals of length $O((3/2)^l2^{-M})$ each. Read
the maps $x\mapsto(3x+1)/2^g$ from the outside. The first
gap above $M$ maps the full inner range into an interval
starting at zero, since each inner map multiplies $x+1$ by
at most $3/2$. The preceding outer maps stretch by at most
$3/2$ each and their list determines the interval. The cost
under the uniform density bound is therefore at most
$O(M^l((3/2)^l2^{-M}+h))$, proving (6).

### The real coordinate

Let $W_c$ be the subdensity at count $c$. Put $t=n^{1/4}$
and let $J$ be uniform density on $[0,2^{-t}]$. We show
$$
               \sum_c\|W_c-W_c*J\|_1\ll_P n^{-P}              \tag{7}
$$
for every $P>0$. First replace $f$ at the input by $F_n$,
using (6). At count $c$ the transform becomes
$$
 \widehat F_n(3^c2^{-n}\xi)B_{n,c}(\xi),\qquad
 B_{n,c}(\xi)=\mathbb E\big[\mathbf1_{\{|b|_1=c\}}
                              \exp(2\pi i\xi V(b))\big],
$$
where $|b|_1$ counts ones. Set $\theta=\log_2 3$ and
$\gamma=1-\theta/2$. For small fixed $\epsilon>0$ keep
$|c-n/2|\le\epsilon n$, discarding exponentially little mass.
Bound the squared integral of these transforms multiplied by
$1-\widehat J$, summing over retained counts.

Through $|\xi|\le2^{t/2}$ the bound
$|1-\widehat J|\ll2^{-t}|\xi|$ gives $O(2^{-t/2})$ using
$\sum_c|B_{n,c}|\le1$. Up to $R=2^{(\gamma+2\epsilon)n}$
use L13786, proof §2 (4). For any $P'>0$ and some $\delta>0$
it gives
$$
 \int_U^{2U}\left(\sum_c |B_{n,c}(\xi)|\right)^2d\xi
   \ll_{P'}(\log_2 U)^{-P'}
 \quad\text{if }n\ge (1-\delta)\log_2 U/\gamma .
$$
Take $P'>16P+20$, then choose $\epsilon$ so
$(1-\delta)(\gamma+2\epsilon)\le\gamma$ and
$\gamma+2\epsilon<1$. Dyadic summation costs $O_{P'}(n^{1-P'/4})$.

Above $R$ use
$|\widehat F_n(3^c2^{-n}\xi)|\ll
\operatorname{Var}(F_n)2^n3^{-c}/|\xi|$.
On a period of length $2^n$ the squared integral of $B_{n,c}$
is $p_n(c)$ by orthogonality. At fixed count the integers
$2^n V(b)$ are distinct, since successively removing the
least power of two with its known power of three recovers
each one position. On the first partial period and the
subsequent full periods the bound at count $c$ is therefore
$$
 \ll p_n(c)\operatorname{Var}(F_n)^2
   \left((2^n3^{-c}/R)^2+3^{-2c}\sum_{l\ge1}l^{-2}\right).
$$
This sums to exponentially little since
$2^n3^{-c}/R\le2^{-(2-\theta)\epsilon n}$.

By Plancherel and Cauchy-Schwarz on the counts and
$[0,n^{2P+2}]$ we lose at most a factor $O(n^{P+3/2})$
after taking square roots, which gives (7) on that interval.
On the complement use the bounded aggregate
half moment, also after convolution. It follows from the input
envelope and the mean square root of a one-bit multiplier
$\rho=(1+\sqrt3)/(2\sqrt2)<1$. Restore the original density
by contraction in first norm.

As $Lf=f$ gives $f(x)=f(2x)+f((2x-1)/3)/3$, a fair bit
preserves $f$. Thus $\sum_c W_c=f$ and (7) also bounds
$\|f-f*J\|_1$. In the smoothed output replace the real input
just before the final $s$ bits by a fresh $f$ draw, keeping
the count. The expected square root of the displacement is
$O(\rho^s)$ by the independent suffix and bounded half moments.
Translating $J$ by $y$ changes it by at most $2\sqrt{2^t|y|}$
in first norm. The replacement therefore costs $O(2^{t/2}\rho^s)$
summed over counts. Now (5) separates the count from this
suffix output of density $f*J$. Removing the smoothing gives
$$
                \sum_c\|W_c-p_n(c)f\|_1\ll n^{-1/3}.          \tag{8}
$$

### Integer intercepts

In (2) replace $v$ by $u$ and use $F_d$ for $f$. The error
is smaller than every inverse power of $n$ by (6), averaged
over classes with weights $3^{-u}R_u$, and (E3). Temporarily
use the unnormalized row.

For given words $e,b$ and residue $A\equiv z\bmod 3^u$ the starting
intercepts $A$ are one class modulo $2^n3^u$. Indeed at fixed
$b$ changing $A$ by $2^i$ preserves the first $i$ choices of
$e$ and changes the intercept after them by an odd number.
The terminal intercept is
$$
       A'=3^{a'}2^{-n}A+V(e)+3^{j'}V(b),\qquad j'=j+a'-c.
$$
Extend to all integers with zero weight at nonpositive starts.
The resulting progression has step $3^{a'+u}$ and residue
$Z$ from (4) with $Z_0=z$, since $j'-a'=j-c\ge u$ for large $d$.
In real coordinates write
$$
 x=A'/3^{j'},\qquad \Delta=3^{a'+u-j'},\qquad
 \delta_0=3^{-j'}V(e),\qquad \lambda=3^c2^{-n},\qquad
 G(x)=\lambda^{-1}F_d((x-V(b))/\lambda).
$$
The actual mass at this point is exactly
$$
 2^{-n}3^{-j}R_u(A)F_d(A/3^j)
     =2^{-2n}3^{-u}R_u(z)\,\Delta G(x-\delta_0).
$$
The evaluation point lies in $(x-\Delta,x]$, since
$0\le V(e)\le(3/2)^{a'}-1<3^{a'+u}$ by dropping the
zero steps. Replace the last factor $\Delta G(x-\delta_0)$
by the integral of $G$ over this cell. The summed error for
a fixed grid before weighting is at most
$$
 \Delta\operatorname{Var}(G)
     =2^n3^{u-j}\operatorname{Var}(F_d)=\exp(-\Omega(d)).
$$
The outside weights sum to one over the words and $z$.

Restoring $f$ for the continuous input now gives exactly
the experiment (4) with $W$ rounded upwards to the grid for
$Z$. This rounding depends only on the two counts and the
two coordinates, so it contracts the errors already proved.
After the comparisons the residue weight times the mesh is
$3^{-a'-u}R_u(A')\Delta=3^{-j'}R_u(A')$. Replacing integrals of
$f$ by point values times $\Delta$ costs $O_P(d^{-P})$ by
(6) and the variation estimate for $F_d$, since $a'+u=o(d)$
and $j'\sim d$. Restoring $v$ and normalizing proves (3).
No independence of the two words at a given intercept or
relative estimate for rare counts is required.

## 3. Stopping below the first tested level

Start at $\nu_{j_0}$ as in §1. Use distance $D=d-j$ and fix
a large integer $B$. At block boundaries stop if $D\le B$
and abort if $D\ge D_*=\lceil d^{27/50}\rceil$. Otherwise run
$n=\lfloor D^{9/5}\rfloor$ steps. Abort if the path reaches
$d$ during these steps, including the endpoint. The martingale
bound for increments of magnitude at most one gives cost
$O(\exp(-c_0D^{1/5}))$ for this event, with $c_0>0$ absolute.
The block fits (3), since $(27/50)(9/5)<49/50$.

Compare with a lazy walk on the distance, taking independent
increments equal to the difference of two independent fair
bits, with the same stopping and abort rules. Draw a fresh
independent model intercept at each block endpoint given its
level. From a model row, the untested endpoint laws differ by
$O(D^{-3/5})$ by (3). Charging the within-block hit on each
side separately adds only the exponential bound. In particular,
we never apply (3) conditional on avoiding a boundary.

For a bounded test of the outcome, including the intercept at
a successful stop, telescope by running the model up to each
compared block and the true continuation afterwards. Each
comparison starts with a fresh row given the model distance.
The error is bounded by the expected sum of the block costs
under the model. One can truncate the number of blocks first.
Both procedures terminate almost surely since the embedded
walk hits the target or dies almost surely, and the free lazy
walk hits distance zero almost surely.

The free lazy walk killed at zero has expected occupation
$4\min(D_0,l)$ at distance $l>0$. Indeed ruin gives probability
$\min(1,D_0/l)$ to reach $l$, each embedded visit is the last
with probability $1/(2l)$, and its mean duration is two.
For $R\ge B$, a block begun at $R\le D<2R$ contributes in
expectation at least a constant times $R^{9/5}$ visits in
$[R/2,3R]$ before killing. With probability
$1-O(\exp(-c_1R^{1/5}))$ it stays there throughout the block.
Count the disjoint blocks begun before termination and charge
their visits to the free walk. Its expected occupation there
is $O(R^2)$, so the expected number of such blocks is
$O(R^{1/5})$. The dyadic sum of costs is consequently
$O(B^{-2/5})$, also bounding the model's within-block aborts.
An exit at $D_*$ or beyond costs at most $D_0/D_*=o(1)$ by ruin.

Thus under conditioning on reaching $d$, all lists at or above
$d$ have law within
$$
                        O(B^{-2/5})+o_d(1)                      \tag{9}
$$
in total variation of a mixture of true continuations from
$\nu_{d-D}$, $1\le D\le B$. On a successful stop no relevant
level has yet been visited. We can put the model's small abort
mass on any one of these rows. We may also record the intercept at $\tau_d$ and completion
times measured from this first visit, using a missing symbol
and infinite delay on failure.

### The first entrance intercept

Let $\lambda_d$ be the law of the intercept at $\tau_d$ given
$\tau_d<\infty$. For each $\epsilon>0$ and all sufficiently
large $d$ there is a submeasure $\lambda'_d\le\lambda_d$ of mass
at least $1-\epsilon$ such that
$$
 \operatorname{supp}\lambda'_d\subset 3^d I_\epsilon,\qquad
 \sup_A\lambda'_d(\{A\})\le C_\epsilon 3^{-d},                \tag{9a}
$$
for a fixed compact interval $I_\epsilon\subset(0,\infty)$.
First take $B$ large in (9). From the finitely many distances
$1\le D\le B$, a fixed number of moves reaches $d$ except
with arbitrarily small probability by recurrence of the simple
walk. The mean wait bound allows a fixed cutoff in steps as
well. Replace $R_v$ in each initial row by $R_l$ at large
fixed precision $l$ using (E3). By the envelope of §1 we can
restrict the scaled initial intercept to a compact positive
interval. Near zero use boundedness of $f$ and mean one for
the periodic trit weights, charging one extra period.

At this fixed precision every initial atom is $O_l(3^{D-d})$.
For each pair of words and duration through the cutoff, the
terminal intercept is an injective affine function of the
initial one. The formula in §2 keeps the output in a compact
positive range after scaling by $3^d$, since the initial
coefficient is positive and the offsets are nonnegative and
bounded on this scale. Summing over the finitely many words
and dates preserves the bound in (9a). Choose the distance,
time and precision cutoffs and the compact range to make
the total error less than $\epsilon$ in summed mass. Taking
the pointwise minimum of the resulting measure and $\lambda_d$
gives the claimed submeasure. This argument does not divide
an absolute occupation error by the first visit probability.

## 4. One list across several levels

Fix a finite set of nonnegative offsets including zero. At the
levels $d$ plus these offsets take the first $m$ cuts each,
using a separate symbol for a missing cut. Write $q$ for the
total number requested. We show that the joint law of their
component labels tends to $\mu^{\otimes q}$ for $q\le2$.
Under the additional hypotheses of (1a) the same proof works
for every fixed $q$.

Start first from a row $\nu_j$, $j=d-D$ with $1\le D\le B$.
For fixed $B$ the time needed for all these cuts is tight in
the limit $d\to\infty$. The unrestricted embedded simple walk
almost surely completes $m$ upward excursions from each of the
specified levels. A return from above has incoming $b=1$.
Choose a fixed number of moves sufficient except on arbitrarily
small probability. Death in that many moves is impossible for
large $d$. By the conditional mean wait bound, a sufficiently
large fixed number $H$ of calendar steps then suffices with
arbitrarily small additional error.

Fix the driver word $b_0,\ldots,b_{H-1}$ and $A\bmod 2^H$ at
the initial level $j$. This determines all levels and cut dates
through $H$. At each recorded date $i$ the label is
$$
 C(A+3^j r_i),\qquad
 r_i=\sum_{0\le t<i} b_t 2^t 3^{-\sum_{u=0}^t b_u}.            \tag{10}
$$
Indeed the rational $Y=-r_i$ follows the first $i$ driver
bits and ends at zero, by reversing the branches using
$y\mapsto(2y-b_t)/3^{b_t}$. Parity on odd denominators is
read by inversion. Thus $A-3^jY$ is a positive integer for
$j\ge H$ and maps to the recorded intercept by the relation
in §1. The same $A$ and $3^j$ work at every tested level.
For any two recorded dates $i<i'$ the last bit at $i'$ is
one. Hence $r_{i'}-r_i\ge3^{-H}$, and all $r_i$ lie in
$[0,2^H]$.

We justify applying the shift comparison with this fixed
geometry. Replace $R_v$ in (2) by $R_l$ for a large fixed
$l$ using (E3). Restrict $A/3^j$ to a compact positive
interval and approximate $f$ there by a step function on
finitely many fixed intervals. The tail at infinity follows
from §1 and the cost near zero from boundedness and the mean
one weights on successive complete periods. For the step
approximation use (6) first with a large fixed parameter and
then the bounded variation of the approximant. Indeed the
integrated oscillation on a partition of mesh $\delta$ is at
most $\delta$ times its variation, with the same bound up to
a vanishing mesh error on each fixed residue grid. All these
errors can be made arbitrarily small in summed mass.

It remains to sample $A$ uniformly on a fixed residue modulo
$M=2^H3^l$ in one interval $3^j I$. Add one common independent
integer uniform on $[0,M)$, **keeping the shifts in (10)
fixed**. This makes the base uniform on the whole interval
up to negligible end effects. Each translated integer and
its perturbed copy have equal component with probability
$1-o(1)$. For each possible perturbation apply L13744(b1) on
complete binary periods of length $2^{\lfloor j/2\rfloor}$,
losing at most a fixed factor for the residue restriction and
a vanishing fraction at the ends. Sum over the fixed list.
For two labels use L14165 with empty target set at scale
$3^j$. Shift the smaller translate into the base interval.
The new interval is fixed since the shifts in (10), divided
by $3^j$, are fixed on this pattern. The second site is to
its right by at least $3^{j-H}$. Add a third site another
$3^j$ to the right and project it out. This also gives the
one-site law. For longer lists use L14122 (1) under (S)
and (V). All scaled intervals lie in a fixed compact positive
range and the separations follow from (10). The resulting
product law is the same for every completed pattern. Only
finitely many patterns occur at fixed $H,l$. Let $d$ grow,
release the approximations and the time cutoff, then take $B$
large in (9). This proves the joint law conditional on reaching
$d$, and tightness of completion time after $\tau_d$.

## 5. Conditioning at the top and averaging

Take $ak\le d$ with all tested levels at most $k$. Given
arrival at $d$, the probability to reach $k$ is $d/k$ at
every intercept. Thus the past through $\tau_d$ has the
same law under the two conditionings. For histories through
$\tau_d+H$, the likelihood ratio for conditioning on reaching
$k$ relative to reaching $d$ is the level at
$$
                     (\tau_d+H)\wedge\tau_k\wedge\zeta
$$
divided by $d$, with $\zeta$ the death time. This follows
by ruin and remains valid for $d=k$. The ratio differs from
one by at most $H/d$. Truncating by the tight completion
time from §4 therefore gives the same joint law under the
required conditioning. For fixed offsets this is uniform in
the indicated band since the argument holds along every
sequence of such $d$.

First take $r=m=1$. For the assertion with the extra hypotheses
allow any fixed $r,m\ge1$. Write $X_d=X_d(r,m)$ for the test
until death. On a fixed block $J$ of $R$ consecutive starts in
$J_k(r)$ consider the mean square
$$
 \mathbb E\left[\left(\frac1R\sum_{d\in J}
                   (X_d-p^{rm})\right)^2
              \ \middle|\ \tau_k<\infty\right]
                    \ll r/R+o_R(1).                            \tag{11}
$$
Indeed at most $2rR$ ordered pairs of runs overlap. Each
other pair uses $2rm$ labels at offsets in a fixed range.
By §4 and the conditioning comparison its joint success
probability tends to $p^{2rm}$ and each success probability
to $p^{rm}$. The error in (11) tends to zero at fixed $R$
uniformly in the location of the block. For $r=m=1$ only
the $R$ diagonal terms overlap, giving $1/R+o_R(1)$ with
just the pair comparison.

Tile $J_k(r)$ by blocks of length $R$. The expected absolute
error is at most the square root of the bound in (11) plus
$R/|J_k(r)|$ by the triangle inequality. No independence between
blocks is needed. Take $k$ large first and $R$ large last
to prove (1) and, with the extra inputs, (1a).

Both limits persist when cuts must occur strictly before
$\tau_k$. Completion of the fixed lists within $H$ steps of
$\tau_d$ has probability arbitrarily close to one for $H$
large, uniformly at large $k$. If $d+H<k$, no visit to $k$
is possible within these steps. At most $H+1$ starting levels
are left at the top. Their fraction tends to zero at fixed
$H$. Thus the expected difference in frequencies vanishes.

## 6. A growing square using only pairs

We now use only the pair comparison of §4. For fixed $r,m$
we will find at least one successful run with probability
tending to one, completing it before $\tau_k$. Positivity of
$p$ is assumed for the chosen component and follows for $C(1)$
from L13778 since one is a fertile head.

### One return

Start at level $l$ with intercept $A$. Fix a target $j$ with
$|l-j|\le r$. Choose a large integer $n$ with $n/4>r$. Force
the next $n$ driver bits $b$ to be zero. Require a total rise
of at least $n/4$, then take fresh fair bits until first reaching
$j$ from above. Require this return within $n^4$ steps of the
start of the stage. The descent into $j$ is a cut. Let $F_n(A)$
be the probability that these requirements hold and the cut
intercept belongs to $C_*$. We suppress $l,j$ in the notation.

For $A$ uniform on the integers of $3^l I$, with $I$ any fixed
compact positive interval of nonzero length, we have
$$
 \lim_{n\to\infty}\limsup_{l\to\infty}
              \mathbb E |F_n(A)-p|=0,                            \tag{12}
$$
uniformly in the indicated offsets. First ignore the label.
The forced part has no cuts and its rise is the number of odd
departures from $A$ in $n$ shortcut steps. At fixed $n$ this
has the limiting binomial law by binary coding, so the chance
of an insufficient rise vanishes in the iterated limit.

After a sufficient rise the distance $s$ above $j$ lies in
$[n/4-r,n+r]$. Stop the embedded walk at distances zero or
$n^2$. Ruin gives chance $s/n^2$ of the upper exit and mean
$s(n^2-s)$ moves to exit, by the linear and quadratic
martingales. Each needed move has conditional mean wait at
most four. The probability of failing to return in the
remaining $n^4-n$ steps is at most
$$
         \frac{s}{n^2}+\frac{4s(n^2-s)}{n^4-n}
                 \ll\frac{n+r}{n^2}.
$$

At fixed $n$ put $H=n^4$ and fix $A\bmod 2^H$. All returning
driver words up to the deadline, before testing labels, now
have fixed probabilities $w_i$. Their sum is at most one,
and each is at most $2^{-n/4+r}$ since at least $n/4-r$
fair steps are needed for the descent. Each word ends in one.
The shifts $r_i$ given by (10) for these words are distinct.
Pad shorter words on the right with zeros. There is a first
different bit, say at $t$. Its term in the difference has
binary valuation $t$ and all later terms have strictly larger
valuation. Hence no cancellation to zero is possible. At fixed
$n$ the finitely many shifts are separated by positive distances.

By (10) the successful labels test $C(A+3^l r_i)=C_*$. Keep
these shifts fixed when removing the binary restriction, just
as in §4. The pair law there gives
$$
 \mathbb E\left|F_n(A)-p\sum_i w_i\right|^2
         \le \sum_i w_i^2+o_n(1)\le 2^{-n/4+r}+o_n(1)
$$
on each class, where the error tends to zero as $l$ grows
at fixed $n$. There are finitely many classes at this step.
Average and use the preceding bounds for the mean of
$1-\sum_i w_i$ to obtain (12).

### The order of the cuts

Start a trial at $\tau_d$. In decreasing order take the levels
$d+r-1,\ldots,d$, repeating each $m$ times. At each stage run
the procedure just proved from the present level to the next
target. Stop the trial at the first failure. The level change
needed at the start of any stage is at most $r$ in absolute
value. On success the trial ends at $d$.

There was no cut at $d$ on the first upward arrival. In a
stage targeting $j$, the forced bits cause no cuts. All
incidental cuts before the tested descent are strictly above
$j$. There the prescribed lists are already complete or the
levels are outside the requested run. Thus on success we have
tested precisely the first $m$ cuts at each required level.

Put $q=rm$ and fix $0<\eta<1/2$. Use (9a) with
$\epsilon=\eta/2$. Choose the $q$ stage lengths $n_i$ in
succession, independently of $d,k$. Given the initial
intercept $A$, let $P_i(A)$ be the probability of success
through stage $i$ with the specified bits forced, $P_0=1$.
With previous lengths fixed, let $\beta_i$ be the sublaw of
the intercept just before stage $i$ under $\lambda'_d$,
retaining only earlier successes. At that stage's starting
level $l$, its atoms are $O(3^{-l})$ on a fixed compact positive
scaled interval. Indeed there are only finitely many previous
word pairs and durations. Each gives an injective affine map
as in (9a), with $|l-d|\le r$. Restricting to successes can
only decrease the masses.

The conditional expectation at the start of stage $i$ gives
$$
 \int |P_i-pP_{i-1}|\,d\lambda'_d
       \le \int |F_{n_i}-p|\,d\beta_i .
$$
The right side is bounded by a fixed multiple of the uniform
average in (12), using a compact interval containing the
support and the bound on the atoms. Choose $n_i$ to make its
limsup as $d\to\infty$ less than $\eta p^q/(4q)$. Thus for
large $d$, telescoping gives
$\int |P_q-p^q|\,d\lambda'_d\le\eta p^q/4$. Markov's inequality
and the discarded entrance mass give
$$
        \lambda_d\{A:P_q(A)<p^q/2\}\le\eta .                    \tag{13}
$$
Only uniform sampling in (12) used the pair comparison. No
product law conditional on earlier successes was assumed.

### Repeating the trial before the top

Put $H_*=\sum_{i=1}^q n_i^4$. In the actual fair walk require
all the forced bits to have their prescribed values. Each
successful path acquires the factor $2^{-\sum_i n_i}$, since
all stages are then completed and each stage starts after the
previous one ends. At a good entrance in (13) the chance of
success is therefore at least
$$
                  c=2^{-\sum_i n_i}p^q/2>0 .
$$
If $d+H_*<k$, every success ends at $d$ before reaching $k$.
The chance to reach $k$ from the final state is $d/k$, the
same as at the start of the trial. Conditioning on reaching
$k$ therefore preserves this success probability. By §5 it
also preserves the entrance law $\lambda_d$.

Take starting levels in $I_k$ spaced $H_*+1$ apart, leaving
$H_*+1$ levels at the top of the interval. The runs fit since
$H_*\ge r$. The number $M$ of trials tends to infinity at fixed
$\eta,r,m$. Under the conditioning the expected fraction of bad
entrances is at most $\eta$ for large $k$, hence at least half
are good except with probability at most $2\eta$. Each outcome
is known by the next entrance since a step moves at most one
level. Subtracting the conditional probability given the history
at its own entrance from each success indicator gives orthogonal
differences bounded by one. Their sum has second moment at most
$M$. Consequently, outside probability $2\eta+o(1)$, at least
$cM/4$ trials succeed. The constants and spacing depend on
$\eta$. Sending $\eta$ to zero proves existence with probability
tending to one.

Finally take $r=m=h$ fixed. Choose increasing integer thresholds
$k_h$ beyond which the failure probability is at most $1/h$
and $|I_k|\ge h$. Put $\ell_k=h$ for $k_h\le k<k_{h+1}$.
This gives the stated deterministic lengths without a uniform
estimate in $h$.
