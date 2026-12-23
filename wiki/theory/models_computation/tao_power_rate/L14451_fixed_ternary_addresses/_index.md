---
name: theory/models_computation/tao_power_rate/L14451_fixed_ternary_addresses
desc: |
  For geometric gaps of parameter p above one third, take
  the limiting Syracuse mass at each fixed ternary address
  relative to minus one. The maximum away from minus one
  equals (1-p)+(1-p)^2. The maximizing addresses are explicit.
tags: []
sources: []
id: L14451
statement: |
  For a list of positive integer gaps g_i put H_i=sum_(j<=i) g_j,
  Y_h=sum_(i=1)^h 3^(i-1) 2^(-H_i), E=H_h-h. For v in Z_3 let
  N_(h,e)(v) count lists of length h and excess E=e with
  Y_h=v mod 3^h. As e tends to infinity, sup_(h>=1,v) N_(h,e)(v)
  =(3/2)^e exp(o(e)). Fix 1/3<p<1, lambda=1-p and independent
  gaps with Pr(g_i=g)=p lambda^(g-1). Set D_h(v)=p^(-h)
  Pr(Y_h=v mod 3^h). As B tends to infinity, the supremum
  over h>=1,v of sum_(e>=B) N_(h,e)(v) lambda^e is
  (3 lambda/2)^B exp(o(B)). D_h(-1) increases to a finite
  positive limit. For each fixed v, D_h(v)/D_h(-1) tends to
  c_p(v), the sum of lambda^E over lists taking v to -1 for
  the first time by steps u -> (2^g u-1)/3 in Z_3. Use only
  the empty list at -1. Other ordinary integers have limit zero.
  The maximum of c_p over v != -1 equals lambda+lambda^2,
  attained exactly at -1+3^(b-1)/2^b for integers b>=2.
  Thus -1 uniquely maximizes c_p above p=(3-sqrt(5))/2,
  ties with these addresses there and loses to them below.
  [map: Syracuse offset law]
status: proved
tier: 0
depends_on: [L14046]
created: 2026-12-23T03:38:24Z
updated: 2026-12-23T03:43:22Z
---

# theory/models_computation/tao_power_rate/L14451_fixed_ternary_addresses

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14451_fixed_ternary_addresses/_proof|_proof]]: Cut a list at the largest multiplier to bound the count at
fixed excess. Split at the first visit to minus one. The
reduced denominator then fixes the duration, and the positions
of the zeros bound the possible excesses.

***

**The largest limiting mass at a fixed address other than $-1$
overtakes the mass at $-1$ as the gap parameter falls below
$(3-\sqrt5)/2$.**

## Statement

For a list of $h$ positive integer gaps put
$$
 H_i=\sum_{j=1}^i g_j,\qquad
 Y_h=\sum_{i=1}^h3^{i-1}2^{-H_i},\qquad E=H_h-h .
$$
Use $H_0=Y_0=0$. An address $v\in\mathbb Z_3$ specifies one
residue modulo each $3^h$, consistent under reduction. In these
residues take powers of two by modular inversion. Let $N_{h,e}(v)$
count the lists of length $h$ with excess $E=e$ and
$Y_h\equiv v\bmod 3^h$. Then
$$
 \sup_{h\ge1,v} N_{h,e}(v)=(3/2)^e\exp(o(e))\qquad(e\to\infty).
 \tag{1}
$$

Fix $1/3<p<1$ and put $\lambda=1-p$. Take independent gaps with
$\Pr(g_i=g)=p\lambda^{g-1}$ for $g\ge1$. Write
$$
 D_h(v)=p^{-h}\Pr(Y_h\equiv v\bmod 3^h)
       =\sum_{e\ge0}N_{h,e}(v)\lambda^e .
$$
The supremum over $h\ge1,v$ of the part with $e\ge B$ is
$(3\lambda/2)^B\exp(o(B))$ as the integer $B$ tends to infinity.

The masses $D_h(-1)$ increase to a finite positive limit. Let
$\mathcal F(v)$ consist of the gap lists that first reach $-1$
from $v$ by applying $u\mapsto(2^{g_i}u-1)/3$ at step $i$,
staying in $\mathbb Z_3$. A visit means exact equality in
$\mathbb Z_3$. At $-1$ use only the empty list. For every fixed
$v$,
$$
 c_p(v)=\lim_{h\to\infty}\frac{D_h(v)}{D_h(-1)}
       =\sum_{\alpha\in\mathcal F(v)}\lambda^{E(\alpha)} .
 \tag{2}
$$
In particular $c_p(-1)=1$ and $c_p(v)=0$ at every other ordinary
integer. Among the remaining addresses,
$$
 \begin{aligned}
 \max_{v\ne-1} c_p(v)&=\lambda+\lambda^2,\\
 \operatorname*{argmax}_{v\ne-1} c_p(v)
     &=\left\{-1+\frac{3^{b-1}}{2^b}: b=2,3,\ldots\right\}.
 \end{aligned}                                                  \tag{3}
$$

## What it says

At $p_0=(3-\sqrt5)/2$ the addresses in (3) and $-1$ are all
the maximizers. Above $p_0$ only $-1$ maximizes the limit.
For $1/3<p<p_0$ exactly the family in (3) does. At $p=1/2$
the best fixed ratio away from $-1$ is $3/4$. Two first visits
at $-1/4$ already account for this value.

## What it does not give

Taking a maximum at each depth can give a larger limit. For
$p=1/2$ the ratio of the second largest mass to the largest
tends to a value above $0.752706$ by
[[theory/models_computation/tao_power_rate/L14157_two_largest_syracuse_atoms/_index|L14157]].
The second class there moves with depth. The pointwise
calculation does not locate the largest finite-depth masses
for general $p$. It also gives no test of convergence from
one prescribed positive integer.

## What was on file and what is new

[[theory/models_computation/moving_scale_hubs/L5974_climbing_residue_multiplicity/_index|L5974]]
obtains the lower exponential base $3/2$ at a given even count
by averaging over residues of unrestricted parity words. Here
the forward word begins with an odd departure. The upper bound
in (1) is uniform in the number of gaps.

[[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_index|L13779(b)]]
bounds the high-excess part of $D_h$ at $p=1/2$ by
$O(2^{-B/20})$. Here the sharp exponential base for the
supremum at that parameter is $3/4$. For unrestricted words of
length $n=h+e$ with $h/n\ge1/3$, the fixed-count estimate in
[[theory/models_computation/tao_power_rate/L14046_power_sums_of_ternary_offsets/_index|L14046]]
gives $(3/2)^e\exp(o(n))$ for the largest multiplicity.
The gap estimate in that same claim, or the article's lemma
“The largest offset mass”, gives the direct bound
$N_{h,e}(v)\le(3/2)^e\exp(o(h))$ as $h$ grows. Indeed each list
has mass $3^{-h}(2/3)^e$ at gap parameter $1/3$. This gives the
upper exponential rate when $h=O(e)$. The error in (1) is
$\exp(o(e))$ even when $h/e$ tends to infinity.

[[../library/pratiher_2016_residue_automata/_index|Pratiher, Proposition 4.7]]
gives the limiting ratio $3/4$ at $-1/4$ for $p=1/2$.
The discussion following that proposition identifies the
family in (3) and gives its mass order for fair gaps. The
article's section “The two largest Syracuse classes” in
`paper/parts/p04_backward_tree/two_largest_classes.tex` also
gives $D_h(y)\to0$ for each fixed positive integer $y$ at
$p=1/2$. Here (2) gives the limit ratio at every fixed
ternary address for $1/3<p<1$, and (3) identifies exactly
which addresses maximize it away from $-1$.

**The search behind "new".** On 2026-12-23 the ledger, research,
theory, library cards and paper were searched for Syracuse
atoms, ternary offsets and densities, fixed addresses, excess
counts, first visits to minus one, runner-up, $D_h(-1)$,
$N_{h,E}$, $\lambda+\lambda^2$ and $(3-\sqrt5)/2$.
No outside literature search was made. This comparison makes
no priority claim.

## Standing

Proved, tier 0. The [[research/models_computation/tao_power_rate/fixed_ternary_addresses|report on the working arguments]]
records the count by induction and the separate proof by cutting
at the largest multiplier. The GPT-6 card author read the full
working proof using the latter cut and derived (1) through (3),
including the normalization at $-1$ and the equality cases.
The induction is not needed in this derivation.

The working texts do not specify their writers' models. An
Opus 5.5 reader independent of the writers and the card author
read the fixed-address argument through (3), taking the entropy
estimate as an input. A separate GPT-6 reader checked the
derivation on this card, including all equality cases. These
readings carry no verification tier.

**Dependency roles.** The card author used
[[theory/models_computation/tao_power_rate/L14046_power_sums_of_ternary_offsets/_index|L14046]]
at order infinity for geometric gaps of parameter $1/3$ to bound
a suffix sum. That tier 0 estimate was read as stated and is
not derived here. L5974, L13779, L14157 and Pratiher supply
context.

## How to verify

Read the [[theory/models_computation/tao_power_rate/L14451_fixed_ternary_addresses/_proof|proof]].
Check that the count of possible cuts is uniform in $h$, that
bounded excess forces an exact visit on an infinite path and
that a first visit fixes the total duration from the reduced
denominator. Then compare the excesses at one address.

## Roadmap

All three assertions follow on the stated entropy input.
