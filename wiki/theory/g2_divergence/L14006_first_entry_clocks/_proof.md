---
name: theory/g2_divergence/L14006_first_entry_clocks/_proof
desc: |
  Compare first visits on two counters by subtracting
  the next return. A change in the cost of each path
  gives a shift determined by its terminal site.
tags: []
sources: []
created: 2026-12-16T16:31:24Z
updated: 2026-12-16T16:31:24Z
---

# theory/g2_divergence/L14006_first_entry_clocks/_proof

[[theory/g2_divergence/L14006_first_entry_clocks/_index|..]]

***

Use the notation of the [statement](_index.md). We need the
strict arrival estimate with both the duration and odd count
retained until the final summation. We first describe the
extension to all terminals.

## 1. Strict arrivals with costs

For $z\ge1$ say that $v$ arrives strictly at $z$ at time $t$
if $T^t v=z$ and
$$
        T^i v>2^{(t-i)/128}z\qquad(0\le i<t).
$$
Write $G_{z,k}^{p,q}$ for the sum of $z/v$ over these arrivals
at cost $k$. Include $t=0$. The row is zero at negative indices.
There are bounded $\kappa_z\ge0$ independent of the costs with
$$
     \sum_{k\ge0}|rG^{p,q}_{z,k}-\kappa_z|\ll_{p,q}1 .          \tag{4}
$$

To see this, let $K_i(t)$ count the strict odd starts with
$i$ odd departures at time $t$ with weight $z/v$, using
$K_0=\delta_0$ for the empty path even when $z$ is even.
Use the gap law $P(g)=2^{-g}$ on $g\ge1$ and
$$
       E_0=K_0,\qquad E_i=K_i-K_{i-1}*P\quad(i\ge1),
$$
with convolution on the time coordinate. We use
$$
       \sum_{i,t\ge0}(1+t)|E_i(t)|\ll1,\qquad E_i(t)=0
                    \quad(t<i).                               \tag{5}
$$
This follows for odd nonperiodic $z$ by summing the
$O((1+n)^{-8})$ absolute tail over $t\ge n$ in
[[theory/g2_divergence/L14003_odd_and_shortcut_counts/_proof|L14003, Section 1]].

Here is why the same proof gives (5) for every $z$.
Periodicity never enters the strict word estimate. A strict
path cannot have reached $z$ earlier. For an even terminal
the first inverse gap $g$ counts only the steps taken from
the last odd departure to $z$. The equation $3x+1=2^g z$
still gives a positive odd $x$ whenever integral. All
intervening steps after the odd one are halvings, since
the intermediate states are positive powers of two times
$z$. From then on the inverse gaps are full odd returns.
For a fixed duration the integer encoding in Section 1
still recovers the gaps, including the first one by the
remaining duration. The congruence modulo a power of three,
the strict inequalities and the bound on the correction
product are unchanged. Thus the packing and extra digit
comparison there apply before any initial halvings. The
empty word with $e$ initial halvings now represents $2^e z$,
with weight $2^{-e}$. Every nonempty word starts at an odd
site before adjoining those halvings. Adjoining them preserves
strictness. This accounts for every path exactly once.

Send each $E_i(t)$ to index $pi+q(t-i)$ and sum to obtain
the signed sequence $U_z$. By (5) its absolute first moment
and norm are uniformly bounded. Put
$\kappa_z=\sum_k U_z(k)=\sum_{i,t}E_i(t)$. Each additional
gap of length $g$ costs $p+q(g-1)$. Expanding
$K_i=\sum_{l=0}^i E_l*P^{*(i-l)}$ and adjoining initial
halvings gives
$$
 \sum_{k\ge0}G^{p,q}_{z,k}u^k
 =\frac{1}{1-u^q/2}\frac{1}{1-u^p/(2-u^q)}
                  \sum_k U_z(k)u^k
 =\frac{2}{2-u^p-u^q}\sum_k U_z(k)u^k .
$$
The convolutions converge absolutely for $0<u<1$, also
when $p=0$. On the closed unit disk the rational factor
has only the simple pole at one, by coprimality. Removing
$1/(r(1-u))$ leaves exponentially decreasing coefficients
for fixed $p,q$. For $p=0$ necessarily $q=1$ and the
remainder vanishes. This proves (4) by summing the absolute
tails of $U_z$. In particular $\kappa_z\ge0$.

Let $D$ be the set of $z$ with $2^{i/128}T^i z\ge z$ for
every $i\ge0$. Let $\pi$ be the law in
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]
of the first global minimum site for this tilt. For $z\in D$,
$$
                      \kappa_z/z=c\pi(z).                     \tag{6}
$$
Indeed $z$ is odd. The odd strict mass limit at fixed odd
count is $\lim_i\sum_t K_i(t)=\kappa_z$ by (5). As in the
last paragraph of L14003 Section 1, the odd strict density
constant $b_z$ in
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814]]
gives $\kappa_z=2cb_z$ and $2b_z=z\pi(z)$. This uses the
strict count for positive odd terminals, including periodic
ones. For multiples of three only the empty word occurs
before initial halvings and $\kappa_z=0$.

## 2. The two visits that remain

For every $z$ let $[0,l_z]$ be the interval of integer times
through which $2^{i/128}T^i z\ge z$ holds without interruption.
It is infinite on $D$. Otherwise $l_z<128\log z$ since after
that threshold the inequality follows from $T^i z\ge1$.

Keep $z$ if it visits $A$ at some time in $[0,l_z]$. Take
the first such time with sign $+1$. If $l_z$ is finite take
also the first visit strictly after $l_z$ with sign $-1$,
if there is one. For each retained term write $t$ for its
time, $\varepsilon$ for its sign, $y=T^t z$ for its site
and $k_z(t)$ for its cost. With $\delta_y$ a point mass,
$$
 B_k=\sum_{z,t}\frac{\varepsilon}z
           G^{p,q}_{z,k-k_z(t)}\delta_y .                      \tag{7}
$$
The formula with $p=q=1$ gives $F$.

First work at fixed shortcut duration and odd count. To count
all visits, cut at the first minimum of $2^{i/128}T^i x$
through the visit. This gives a strict prefix to $z$ followed
by a visit at some $t\le l_z$. Conversely each such pair
has the stated cut. To leave only first visits, subtract
from the array of all visits the same visits sent to their
next visit, when it exists, advancing both counters. Each
nonfirst visit has exactly one immediately preceding visit.
For a fixed strict prefix, all visits in the allowed interval
after the first now cancel. The last visit there can leave
a subtraction at the first visit after that interval. This
gives precisely the two terms of (7), even if the sites differ.

For later use the retained origins satisfy, for some $\eta>0$,
$$
          \sum_{z\ge M,\ z\ {\rm kept}}1/z\ll M^{-\eta}.       \tag{8}
$$
In $[2^j,2^{j+1})$ take $s=\lfloor dj/100\rfloor$. If the
first visit is before $s$, its site is below $2^{j+1+s}$.
Each such site has at most $2^s$ inverse histories in total
of lengths below $s$. The contribution in this octave is
at most $C2^{-j+s+(j+1+s)(1-d)}$. Otherwise the tilt holds
through $s$. For large $j$ the first $s$ inputs exceed 16.
With $i$ odd departures we get
$(49/16)^i\ge 2^{127s/128}$, hence $i\ge 3s/5$.
The first $s$ parities occur equally often in the octave
by the parity bijection. The binomial bound gives reciprocal
mass $O(2^{-s/50})$. These bounds sum geometrically, proving
(8) with constants depending only on $C,d$. The latter
argument also gives a power tail for $\sum_{z\in D}1/z$.

For each fixed $k$ the two signs in (7) now have separately
finite absolute sums by (4) and (8), including at zero odd
cost. Hence one may sum the identity at fixed counters over
all pairs of that cost. Each strict cost row has uniformly
bounded variation and supremum by (4). Summing over $z$
proves the asserted variation bound for the arrays.

## 3. Comparing the dates

The sum of reciprocals of the sites in any finite segment
of distinct states is bounded by an absolute constant. Here
is an elementary proof. In octave $[2^j,2^{j+1})$ set aside
at most the last $j$ dates of the segment. The other sites
have distinct images after $j$ steps. Those with more than
$3j/5$ odd departures number $O(2^{49j/50})$ by parity
bijection. For the others the images are at most
$3\cdot3^{3j/5}$. Indeed with $i$ odd departures from $v$
at positions $h_1<\cdots<h_i$ starting at zero,
$$
 T^jv=3^i2^{-j}\left(v+\sum_{l=1}^i 2^{h_l}/3^l\right),
 \qquad \sum_{l=1}^i 2^{h_l}/3^l<2^j .
$$
The three counts times $2^{-j}$ sum over $j$ since
$3\theta/5<1$.

For a positive term in (7) the states before $t$ are
distinct. For a negative term they are distinct from
$l_z+1$ through $t-1$. Thus in both cases
$$
 E=\sum_{0\le i<t,\ T^i z\ {\rm odd}}\log(1+1/(3T^i z))
                    \ll 1+\log z .
$$
Taking logarithms along the path gives the exact cost
$$
            k_z(t)=a t+b(\log y-\log z-E).                    \tag{9}
$$
In (7) replace the contributions to the two arrays of (1)
by steps of size $\varepsilon\kappa_z/z$ starting respectively
at $an+b\log y\ge k_z(t)$ and $n\ge t$. The floor disappears
since the cost is integral. By (4) each replacement costs
$O_{p,q}(1/z)$ in absolute sum over $n$, since the sampled
index occurs at most $1+\lceil 1/a\rceil$ times. Equation
(9) puts the two steps within $O_{p,q}(1+\log z)$ dates.
The logarithmic moment in (8) proves (1).

Without the shift the same proof gives the following useful
description in the sum of absolute values over $n\ge0$ and
$y\in A$. Up to a total error $O(1)$, the unshifted difference
$rB_{\lfloor an\rfloor}-F_n$ is
$$
 \sum_{z,t}\frac{\varepsilon\kappa_z}z
  \left([n\ge t+(b/a)\log y]-[n\ge t]\right)\delta_y,          \tag{10}
$$
where brackets are indicators. A step starting before zero
loses only $O_{p,q}(1+\log z)$ dates by (9) and $k_z(t)\ge0$.

## 4. One target

For $A=\{y\}$ we first identify $\lim_n F_n(y)=c\lambda_y$.
The limit exists by bounded variation. To identify it use
[[theory/models_computation/tao_power_rate/L13817_local_times_at_sparse_targets/_index|L13817]].
The first site in $A\cup D$ determines whether $y$ is ever
visited. Its limiting law gives the density $\lambda_y$.
Write $\gamma=1-\theta/2$. For each fixed $\epsilon>0$ the
reciprocal mass of hits from $2^j<x\le2^{j+1}$ with date
outside $j/\gamma\pm\epsilon j$ is $o(1)$ as $j\to\infty$.
Indeed enlarge to $2^j<x\le3\cdot2^j$ and use (1) there.
Truncate the limiting law to finitely many sites. On hits
their delays are fixed, and the Gaussian widths are
$O(\sqrt j)$. The sum of the errors in that comparison
tends to zero.

Consequently $\sum_{n=0}^H F_n(y)$ differs by $o(H)$ from
the reciprocal mass of all hits from $x\le2^{\lfloor\gamma H\rfloor}$.
For fixed $y$ no hit by $H$ starts above $2^H y$. The octaves
with $|j-\gamma H|\le\epsilon H$ cost $O(\epsilon H+1)$.
For the remaining octaves through $j\le2H$, the date
estimate with tolerance $\epsilon/(2\gamma)$ gives $o(H)$
in total. Let $\epsilon$ decrease to zero. By partial
summation the reciprocal mass is
$\gamma H\ln(2)\lambda_y+o(H)$. This proves the asserted
limit since $c=\gamma\ln 2$. No rate uniform in $y$ is needed.

By (7), (4) and (8) the sum of the signed coefficients
$\varepsilon\kappa_z/z$ in (10) is therefore $c\lambda_y$.
All indicator differences in (10) have the same sign.
The number of dates on which each is nonzero is
$|b|\log(y)/a+O_{p,q}(1+\log z)$, including the possible
loss at zero. Negative coefficients have bounded total cost
here. Indeed their site is the same $y$ as at the first
visit before expiry, so $y\le 2^{l_z}z\le z^{129}$.
Apply (8) with $C=d=1$. We may thus replace the sum of
absolute values by the absolute value of the signed sum
at bounded cost. This proves (2).

## 5. The finite sums

For $A_X$ the image count in Section 3 with $m$ in place
of $j$ applies to $1\le v\le X$. There is no need for
distinct images to bound their number. Thus $\#A_X\ll X^{49/50}$
and since its sites are at least $X$, the sparsity hypothesis
holds with fixed constants at every height.

With $p=0,q=1$ the indicator difference in (10) is one on
$$
                  t-\log_{3/2}y\le n<t
$$
and zero elsewhere. Restrict to $0\le n\le X$. Both the
absolute sum $J_X$ and the corresponding signed sum change
by $O(1)$ on replacing the difference by (10). For $z>M$
the displayed intervals cost $O((1+D_X)M^{-\eta})$ by (8).

Take $M$ fixed. For all large $X$, only $z\le M$ in $D$
on escaping paths contribute among these bounded origins.
All other origins in that list have finite allowed duration
or bounded range. For each remaining $z$, the first crossing
to $[X,\infty)$ lands below $2X$ since $Tv\le2v$. It occurs
after $m$ steps since $T^i z\le(3/2)^i(z+1)$ for $i\le m$.
The site $m$ steps before the crossing is below $X$, so
the landing belongs to $A_X$. The crossing date $t$ is at
most $X$ by distinctness of the earlier states. Therefore
the whole interval contributes except possibly for an
initial length at most $\log_{3/2}(z+1)$ by the same growth
bound. It contains $D_X+O_M(1)$ tested dates.

All these terms have positive sign. By (6), their total
divided by $D_X$ tends to $c$ times the sum of $\pi(z)$
on the retained escaping heads. Increase $M$ and apply
the invariant density law in L13778. Both normalized sums
tend to $c\delta_e$. Every escape has a fertile head in
its component. Indeed after an odd departure the state
and all later ones are prime to three, and the first global
tilted minimum from there is odd. Its positive mass in
L13778 shows that one escape implies $\delta_e>0$.

Finally the multiplicities of $\lfloor an\rfloor$ for
$0\le n\le X$ have partial sums through $k\le\lfloor aX\rfloor$
equal to $(k+1)/a+O(1)$, including the last partial block.
By bounded variation and bounded supremum of $\sum_y B_k(y)$,
summation by parts replaces the signed sum by $S_X$ at cost
$O(1)$. This proves (3). Both sums are finite computations.
For $k$ even departures and $i$ odd departures to $y\in A_X$,
$2X>y\ge 2^{-k}(3/2)^i x$. This bounds both $x$ and $i$
at each tested even count.
