---
name: theory/models_computation/tao_power_rate/L14024_three_bits_and_the_odd_count/_proof
desc: |
  Compare shifted prefixes by removing an odd modulus.
  On a cycle the count difference can be paid by whole
  laps. On escape the product restricts the input arc.
tags: []
sources: []
created: 2026-12-16T21:25:43Z
updated: 2026-12-16T21:25:43Z
---

# theory/models_computation/tao_power_rate/L14024_three_bits_and_the_odd_count/_proof

[[theory/models_computation/tao_power_rate/L14024_three_bits_and_the_odd_count/_index|..]]

***

Use the notation of the
[[theory/models_computation/tao_power_rate/L14024_three_bits_and_the_odd_count/_index|statement]].
Take logarithms to base two except for $\ln$. Put
$\theta=\log 3$ and $\gamma=1-\theta/2$.

## 1. Time to a fixed part of the component

Let $C$ be the component of $X$. Each component is invariant
under taking one step in either direction. By
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]]
each has positive natural density, and these densities sum to
one by the limiting law on the heads. On any fixed component
$V$ tends to uniform by subtraction at the nine endpoints of
the input intervals.

Let $D_0$ be the set of positive integers $z$ for which
$2^{i/128}T^i z\ge z$ for all $i\ge0$. From an input drawn
uniformly through $D$ with $\log D=b+o(b)$, the first site
$z$ in $D_0$ has a tight law and the date $m$ of that visit
satisfies
$$
                     m/b\longrightarrow 1/\gamma
                     \quad\text{in probability}.               \tag{1}
$$
Indeed use $D_0$ itself as target in
[[theory/models_computation/tao_power_rate/L13817_local_times_at_sparse_targets/_index|L13817]].
Its [[theory/models_computation/tao_power_rate/L13817_local_times_at_sparse_targets/_proof|proof, Sections 1 and 5]]
gives sparsity and the harmonic comparison on
$(2^l,3\cdot2^l]$. The added heads are already in the target,
so the comparison has no remaining delay. Its time law is
Gaussian up to vanishing summed error, centered at
$\lfloor l/\gamma\rfloor$ with width $O(\sqrt l)$.
The uniform law on the octave $(2^l,2^{l+1}]$ is bounded by
an absolute constant times that harmonic measure. Discard
inputs below $D/2^A$ at cost $O(2^{-A})$, cover the rest by
at most $A+2$ octaves for each fixed positive integer $A$,
then let $A$ increase. This proves (1). Tightness is also
part of L13817. The same facts hold on our octave by domination,
and conditionally on each fixed component by positive density.

On a fixed cyclic component the remaining time from $z$ to
the cycle is tight. As $1/\gamma<5$, entry occurs by any
date $5b-o(b)$ with conditional probability tending to one.
This holds uniformly for $|\log D-b|\le C_0\sqrt b$ at any
fixed $C_0$ and any such common deadline, since (1) holds
on every sequence in this range.

We will use that for an eight-valued label, independence in
total variation up to $o(1)$ implies mutual information $o(1)$,
even with a growing observation space. Indeed the distance
to the product of marginals is the mean distance between
the posterior and prior label laws. Use uniform continuity
of entropy on the fixed simplex and the bound of three bits.

## 2. An escaping component

Fix one such component with representative $z_0$. For each
$z$ in a fixed finite selection of its heads choose dates
$a_z,b_z$ with $T^{a_z}z=T^{b_z}z_0$. After that meeting the
observation from $X$ is on the representative at date
$$
                     5b+U-m-a_z+b_z.
$$
Compare the conditional law of $Y$ given $X$ to the law on
the representative at dates $5b+U-\lfloor b/\gamma\rfloor$.
On our finite selection the mass with $m+a_z>5b$ tends to
zero by (1). Otherwise the distance in total variation is
at most
$$
     \min(1,|m+a_z-b_z-\lfloor b/\gamma\rfloor|/b)
$$
by overlap of the two intervals. This tends to zero in mean.
Exhaust the tight head law. Thus on this component $V$ and
$Y$ are asymptotically independent and $H(V\mid Y)\to3$.

All odd departures on escape are distinct and exceed one.
Write $P$ for the product of $1+1/(3u)$ over such departures
before $t$. Use the
[[theory/g0_cycles/L13889_distinct_odd_product/_proof|product proof of L13889]].
There is no odd input below $2^{39}$ on escape. Indeed below
$2^{24}$ the low check gives arrival at one. From the intervening
range the middle check gives a decrease by a factor at most
$19/20$, which can be repeated until below $2^{24}$. Hence the
log cost estimate before the second cut applies throughout.
$$
            1\le P<\exp(1451/10000).
$$
Since $2^tY=3^J X P$, we have
$$
          \log Y-\theta J=\log(X/M)+\log P\pmod 1 .
$$
Given $Y,J$ the possible $\log(X/M)$ lie on a circular arc
of length at most $\log(\exp(u))$ with $u=1451/10000$.
Under $v\mapsto2^v$ on $[0,1)$, with the ends of $[1,2)$
identified, this gives an interval of length at most
$$
                2-2\exp(-u)\le 2u<3/8 .
$$
Indeed the derivative increases, so a terminal interval
maximizes the image length even among wrapping arcs. Meeting
five bins of length $1/8$ would require crossing three entire
bins. Thus $H(V\mid Y,J)\le2$, proving the lower bound on the
component. Using only $P<29/20$ from the
[[theory/g0_cycles/L13889_distinct_odd_product/_index|statement of L13889]]
gives image length at most $18/29<5/8$ and at most six bins.

## 3. A cyclic component

Fix a component with cycle period $p$ and $k\ge1$ odd steps
per lap. For each fixed $0\le a\le1$ let $\mu_a$ be the
subprobability law of $(Y,J)$ restricted to this component
from uniform starts through $2^{b+a}$, always with the clock
$5b+U$. We show
$$
                     \|\mu_a-\mu_0\|_1=o(1).                  \tag{2}
$$

Fix $\epsilon>0$. By irrationality of $k\theta$, choose
fixed integers $d,h$ with
$$
                   |a-d+\theta hk|<\epsilon .
$$
Compare prefixes of lengths $r=\lfloor\sqrt b\rfloor$ and
$r+d$ at heights $b$ and $b+a$ respectively. For length $l$
and input cutoff $D$ the parity word is within $O(2^l/D)$
of fair in total variation. Indeed each word specifies one
class modulo $2^l$, since adding $2^i$ preserves the first
$i$ bits and changes the state at $i$ by $3^{J_i}$,
which is odd. Couple the
two odd counts as $j$ and $j+hk$ except at cost $o(1)$.
A fixed shift of a binomial costs $O(1/\sqrt r)$ by
unimodality and the central binomial estimate. A fixed length
difference gives a bounded mixture of shifts of the shorter
binomial. Either sign of $d,h$ is allowed.

Given a prefix of length $l$ with $j$ odd departures, the
state is uniform in one residue modulo $3^j$ through
$\lfloor D3^j/2^l\rfloor$, up to $O(2^l/D)$ error. Indeed
successive starts differ by $2^l$ and successive states by
$3^j$. The additive term in the state is between zero and
$3^j$, by summing the contributions bounded by $3^j/2^i$
at distances $1\le i\le l$ from the end. This changes the
progression by only a bounded number of terms.

Apply
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897]]
with multiplier one and modulus $3^j$ after $\lfloor b/2\rfloor$
additional steps. This drops the residue condition at cost
$o(1)$ jointly for the state and the additional odd count.
The interval has binary log $b+O(\sqrt b)$ and $j=O(\sqrt b)$,
so the size and time conditions hold uniformly. This comparison
persists at all later dates by deterministic evolution. The
component is determined by the state. Make the replacement
on each side.

The unrestricted intervals have length ratio
$2^{a-d+\theta hk}(1+o(1))$. Couple their uniform draws to be
equal except at cost $O(\epsilon)+o(1)$. Independently couple
the clocks by $U'=U+d-hp$ except at cost $O_{d,h,p}(1/b)$.
From the common draw the second observation now uses exactly
$hp$ fewer steps. On this component both dates are past cycle
entry except for $o(1)$ mass by Section 1, since the smaller
remaining date is at least $5b-O(\sqrt b)$. The sites are equal
and the loss of $hk$ odd steps cancels the prefix difference.
Thus the two sublaws differ by $O(\epsilon)+o(1)$. Let $b$
increase first and then let $\epsilon$ decrease to prove (2).

Subtract initial intervals at the nine bin boundaries, allowing
$O(2^{-b})$ error for the two endpoints of each bin. By (2)
the law of $(Y,J)$ on each bin restricted to this component
differs from $\mu_0$ by $o(1)$ in summed distance. Dividing
by the component probability is valid since its limit is
positive. Thus $V$ and $(Y,J)$ are asymptotically independent
on the component and $I_b\to0$ there.

## 4. Assembly

The component is determined by $Y$. Therefore $I_b$ is the
average over components of their conditional informations.
Truncate to finitely many components, with error bounded by
three times the omitted mass, then exhaust their limiting
densities. Sections 2 and 3 give the two bounds. A positive
orbit that never repeats tends to infinity since every bounded
set is finite. A single escape would give a whole component
of positive density, proving the equivalence.
