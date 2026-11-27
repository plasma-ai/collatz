---
name: research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/local_charges
title: Local charge failures and complete-word repairs
desc: Actual finite counterexamples to local ternary budgets and logarithmic pole-switch costs, with exact cumulative ledgers and their remaining gap.
created: 2026-10-28T15:31:21Z
updated: 2026-10-28T15:31:21Z
---

# Local charge failures and complete-word repairs

The source-charge gap in the
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/_index|complete ancestry sketch]]
is not resolved by either of the following local mechanisms. Each failure
has an ordinary positive-integer witness. None is an infinite H1 orbit.
The [[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/_index|exact evidence]]
reconstructs the complete prefixes and checks all identities below.

## Ternary cancellation at a tie

For a maximal odd run of depth $d$ followed by $g$ evens,

$$
2^{d'+g}m'=3^dm+2^g-1.
$$

Writing $w=v_3(m)$, $b=v_3(2^g-1)$ and $w'=v_3(m')$, the ordinary
valuation rule gives $w'=\min(d+w,b)$ if $d+w\ne b$. At a tie it
gives only $w'\geq d+w$. Here $b=0$ for odd $g$, and
$b=1+v_3(g/2)$ for even $g$. This is the local valuation mechanism
already recorded in L826; it is not a new cumulative estimate.

For any $r\geq1$, $H\geq2$, take

$$
m=2^{r+2}3^{H-1}-1,\qquad x=2m-1.
$$

The source has depth one and $v_3(m)=0$. Its exit is
$3m-1=4(2^r3^H-1)$, so exactly two even steps lead to an anchor of
depth $r$ and bank $3^H$. Thus incoming valuation and local even cost
are fixed while outgoing debt $H$ is arbitrary. At $r=H=2$ the
actual prefix is $93\to140\to70\to35$.

This refutes payment by the local even cost and incoming valuation alone.
The source height grows with $H$, so it does not refute a source-charged
bound. Its initial depth is one, so it is not itself a late deep-pd test.
The [[theory/g1_tower/L10441_complete_block_ancestry/_index|complete block identity]]
is the ancestry-aware repair: a normalized endpoint debt equals the
valuation of the entire composed carry, which must satisfy its full source
congruence. That identity still does not bound the accumulated debts.

## Fixed poles drain binary precision; changing poles can create it

A raw unit stretch has
$bn=am+1$, where $a=3^d$, $b=2^{d'+1}$ and $\delta=a-b$.
For a nonzero argument define $\sigma_\delta(m)=v_2(\delta m+1)$.
The exact identity

$$
b(\delta n+1)=a(\delta m+1)
$$

gives $\sigma_\delta(n)=\sigma_\delta(m)-(d'+1)$. Repeated use of
a fixed pole is paid by its initial finite valuation.

A monotone bank-logarithm potential cannot substitute for that arithmetic
valuation. Choose $d'=d\geq4$ and odd $M$ with
$3^dM+1\equiv2^{d+1}\pmod {2^{d+2}}$. This is an actual unit-stretch
edge, and its next bank exceeds $M$. A nonnegative multiple of the
bank-logarithm difference is therefore nonpositive, while a depth-only
potential difference vanishes. Its endpoint-priced edge loss is

$$
(1-\epsilon)(d+1)+\epsilon\log_2(M/n)
>(1-\epsilon\log_2 3)d+1-\epsilon,
$$

which is unbounded. Thus such a potential plus a fixed bounded edge cost
cannot supply the loss bound. The small example is
$32\cdot119=81\cdot47+1$.

Now take the complete actual two-edge word with depths $d,d+1,d+2$,
single-even stretches and $d\geq4$, realized from one source. Put

$$
\delta_0=3^d-2^{d+2},\qquad
\delta_1=3^{d+1}-2^{d+3}.
$$

Their difference has valuation one. At the middle odd bank $m_1$,
$\delta_1m_1+1=2^{d+3}(m_2-m_1)$, so its valuation is at least
$d+4$. It follows that the old valuation there is exactly one, and

$$
J_1=\sigma_{\delta_1}(m_1)-\sigma_{\delta_0}(m_1)\geq d+3.
$$

Thus a local switching cost logarithmic in the depth and its unit
increment is false. At $d=4$, one witness has banks
$9359,11845,22487$, clocks $6,7$, and middle valuations $1,8$.
For any finite chain with nonzero pole arguments, the repaired ledger is

$$
\sum_i K_i=\sigma_{\delta_0}(m_0)
 +\sum_{i=1}^{k-1}\bigl(\sigma_{\delta_i}(m_i)
                      -\sigma_{\delta_{i-1}}(m_i)\bigr)
 -\sigma_{\delta_{k-1}}(m_k).
$$

The identity keeps every switch. It provides no bound for their total
from the original positive integer. Twelve-edge finite depth ramps
exercise the same source at every prefix; their finite source height pays
for the examples and supplies no infinite integer realizer.

## The paid prefix and the concatenation debt

The [[theory/g1_tower/L10442_integer_companion_cut/_index|integer-companion cut]]
prices a complete block by $\log S-G=T+\Lambda$. Its logarithmic
$\Lambda$ bound survives, but the prefix price $T$ is necessary:
the word $0\,1^{20}\,0$ has carry $3488881553$, zero ternary valuation,
and violates the integer-start sixth-power bound without that prefix.

Companions of adjacent blocks are not one negative-map orbit. For literal
concatenation,

$$
\operatorname{Car}(uv)=3^{o_v}\operatorname{Car}(u)
                     +2^{G_u}\operatorname{Car}(v).
$$

The companion of $uv$ reaches $\operatorname{Car}(v)/3^{o_v}$ after
$u$, whereas the companion of $u$ alone reaches zero there. Their initial
difference is $2^{G_u}\operatorname{Car}(v)/3^{o_u+o_v}$, generally
rational. The intervening deep run must be included in one of the pieces.
This transported tail has no proved cumulative source payment.

Normalized unit carries also have genuinely long actual-word controls.
Take a terminating companion from $3^u+1$, retain its entire word of
length $G$ and odd count $o$, and realize it between two selected native
anchors of depth $d=\max(u+1,G+2)$. Its raw carry is $3^{u+o}$, and
normalization gives $C=1$, endpoint debt $e=u+o$, phase drop $D'=d-u$
and clock $K'=G+d$. Two exact instances are:

| $u$ | $G$ | $o$ | $d$ | $e$ | $D'$ | $K'$ | Source bank bits |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 38 | 271 | 133 | 273 | 171 | 235 | 544 | 546 |
| 99 | 672 | 325 | 674 | 424 | 575 | 1346 | 1346 |

The evidence reconstructs each whole source and checks all intermediate
letters. These finite prefixes satisfy the selected exit-depth inequality;
that does not prove their anchors remain pd against an unexamined infinite
future. The sources differ between examples and pay the finite losses.

Even the constant nonunit word $0100$ has the same companion
$6\to3\to4\to2\to1$ at every reset while admitting arbitrarily
long finite increasing-depth prefixes with growing sources. Counting
companion changes misses their clock cost. On the simpler unit-stretch
face all companions are $2\to1$, and the complete charge is exactly
$K$, with zero ternary debt. A complete supplier must control this face
and then arbitrary internal words and absorbed source prefixes.

The unresolved input is a cumulative arithmetic estimate from one fixed
source, not another local identity. These counterexamples invalidate only
the specified local budgets; they do not refute that global estimate.
