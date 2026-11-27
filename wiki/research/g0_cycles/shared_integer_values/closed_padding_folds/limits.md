---
name: research/g0_cycles/shared_integer_values/closed_padding_folds/limits
desc: "Exact resonant controls, complete carry failures, bounded chart components, and successful grouped-return repairs."
created: 2026-10-28T15:30:00Z
updated: 2026-10-28T15:30:00Z
---

# research/g0_cycles/shared_integer_values/closed_padding_folds/limits

The [[theory/g0_cycles/L8684_uniform_padding_fold/_index|uniform padding chart]]
leaves the exact integral-source branch $v_{43}(J)=v_{43}(D)-1$.
The primitive rational source with padding

$$(4,2,0,3,2,3,3,2,3,2,2,3,2,3,3,3,3,1,3,2,2,3,4)$$

has full length 300, sum 484 and minimum above five. Its half return has
$k=150,e=242$ and

$$D=6697399774078410345408489220519977419123462487112752858671240399868730855,$$
$$C=81202077148375337900431625868815693443530144336647774617363472430888362297,$$
$$J=340695646986254838162170988718355313421138010944808246031142297793632144.$$

Here $v_{43}(D)=v_{43}(C)=1$, $v_{43}(J)=0$, and the source denominator
is $q=D/43$. The uniform target denominator is $D/5=43q/5$.
This demonstrates the missing factor on an actual connected rational source;
it is not an integer-cycle counterexample. Clearing by $q$ keeps forcing $q$.
[[theory/g0_cycles/L8685_three_chart_padding_fold/_index|The three-chart fold repairs this source]]
and joins at every actual block boundary.

For a base word $w_0$ of length four and sum eight, numerator $c_0$, every
padding has the centered fold

$$H_{c_0}(X)=\frac{c_0+175}{258}(X+1)-1,
\qquad P_a\longmapsto 1^a w_0.$$

All 35 values $c_0+175$ are nonzero modulo 43, so this variation alone
cannot repair the exceptional factor.

A proposed local repair of $H=(40X-3)/43$ adds $t_r/43$, where $t_r$
is the even representative in $[-42,42]$ of $-40r$ modulo 43 and
$r=X+1\pmod{43}$. It fails on an ordinary positive paired transient.
The anchor $X=1181597$ has next anchor $X'=373865$, with actual rows

| Sheet | Values | Exponents |
|---|---|---|
| Left | $1181597,443099,664649,498487,747731$ | $(3,1,2,1)$ |
| Right | $2363195,3544793,2658595,3987893,373865$ | $(1,2,1,5)$ |

The left endpoint is $2X'+1$, so the exchange is actual. Here
$r=1,r'=24$, and the corrections are $-40,-14$. The lifted anchors
are $1099159,347781$, requiring numerator
$256\cdot347781-81\cdot1099159=57$, below the literal minimum 65.
Closure is absent; this refutes the local correction, not an integer-cycle
supplier conditioned on closure.

The stronger repair chooses all carries jointly around the 300-row source.
For each of the 35 templates, allow arbitrary even integers $t_i$ with
the actual residue needed to cancel 43, and put

$$y_i=H_{c_0}(X_i)+t_i/43.$$

For the prescribed block length $l_i=a_i+4$ and sum $B_i=a_i+8$,
the necessary literal numerator is

$$c_i=c_{\rm base}(a_i)+
\frac{2^{B_i}t_{i+1}-3^{l_i}t_i}{43},\qquad
c_{\rm base}(a)=81\,3^a+(c_0-81)2^a.$$

Every positive literal numerator lies between the minimum and maximum
over all positive words of these exact lengths and sums. Compose the
maps with the minimum at every position, and separately the maxima.
All slopes are positive and the total slope is below one. Their fixed
points bound every closed target anchor. Propagating these two bounding
orbits gives a finite interval for every carry. Thus the cyclic finite
graph on all allowed carries is complete, with no carry cutoff.
It has no closed path for any of the 35 templates.

Allowing cuts

$$y_i=2^{-n_i}\bigl(H_{c_0}(X_i)+t_i/43\bigr)$$

changes the target sum to $B_i+n_{i+1}-n_i$. The same bounding proof
uses effective numerators $2^{n_i}c_i$. The state test also imposes the
exact binary congruence for an odd target anchor. Complete searches with
$n_i\in\{0,1\}$ and $n_i\in\{0,1,2\}$ have no closed path for any
template; the largest layers have 297 and 710 states. These results fix
the 35 slopes, the original per-block odd lengths and the indicated clocks.
Other slopes, larger clocks, grouped blocks and integer-only constructions
are outside their scope. The retained checker reconstructs the bounds and
graphs, not only their success summaries.

At the successful three-chart slope, let

$$\lambda_n=2^n(3230/2187),\qquad
\mu=\frac{m}{2187\,2^{\max(-n-1,0)}}.$$

For an odd integer source to have an odd integer image, $m$ must be even
when $n=-1$ and odd otherwise. This is necessary, not a substitute for
higher binary source congruences. With $n=0,\ldots,4$, the reachable
chart graph from $G,A,B$ has only those three states. With
$n=-5,\ldots,4$, it has 15 states, and every added state is acyclic.
The only recurrent component remains $G,A,B$. This finite range result
does not address all clocks. The stronger
[[theory/g0_cycles/L8687_previous_label_decoder/_index|complete five-label obstruction]]
uses a different finite reduction without a clock cutoff, while still
fixing the number of target odd steps in each block.

There are explicit repairs outside finite chart catalogues. A common
chart $\lambda X+\mu$ folds the return $(4)$ and the second return in
each row below. Arbitrary concatenations within one row join.

| Second return | $\lambda$ | $\mu$ |
|---|---|---|
| $4023$ | $614266399/4478976$ | $1610806783/4478976$ |
| $4131$ | $59275289/663552$ | $153409337/663552$ |
| $4132$ | $230062169/2985984$ | $588124025/2985984$ |
| $4302$ | $11468705333/35831808$ | $30291206357/35831808$ |

Their literal words are uniquely reconstructed from
$\lambda C+\mu(2^B-3^l)$ by the exact decoder. The evidence checks
both affine coefficients. Different rows cannot be spliced without a
joining identity.

Initial centeredness is not necessary for unbounded padding. The
suffix-$(2)$ conjugate $h=(59X+29)/18$ of the centered chart
$59(X+1)/24-1$ satisfies, for every $a\ge3$,

$$hP_a=T_{(2,1^{a-3},2,1,1,3,1,1)}h.$$

The numerator identity, or conjugation by the common suffix, proves the
whole range; finite preperiod tests alone do not forbid this behavior.

At the padding-3 hub, $h=(1615X+1823)/1024$ folds the three families
$(3,2^r)$, $(3,2^r,1)$ and $(3,2^r,4,4,2,0)$, for every $r\ge0$;
here $2^r$ means $r$ padding labels. Put $U=T_{(1,1,1,1,5,1)}$,
$V=T_{(1,1,1,3,1,2,2)}$, $A=P_3$, $B=P_2$.
The two identities $hA=Vh$ and $hBA=VU h$ imply
$hA^{-1}BAh^{-1}=U$. After a temporal prefix $(3,2^r)$ this leaves
the fixed terminal word for $(3)$, $(3,1)$ or $(3,4,4,2,0)$.
Those three base identities give all $r$. The simpler cyclic
three-chart theorem covers these families as well.

Grouping the missing pairs gives
[[theory/g0_cycles/L8686_grouped_padding_fold/_index|the common chart $(4031X+911)/1536$ on $\{3,32,304,314\}^*$]].
Its slope core 4031 differs from 1615 for the three-chart component.
For any literal transition between affine charts, comparing slopes forces
$\lambda'/\lambda=3^{l'-l}/2^{B'-B}$, so these two components do not
join. A source may choose a component covering its entire closed language;
the general supplier cannot be inferred by taking their unjoined union.
