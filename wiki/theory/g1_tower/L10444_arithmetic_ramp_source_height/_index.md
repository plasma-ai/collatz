---
name: theory/g1_tower/L10444_arithmetic_ramp_source_height
title: Original-source height for arithmetic-depth unit-stretch prefixes
desc: An explicit quadratic lower bound on a fixed source bank for finite arithmetic-depth prefixes, using unbalanced Gaussian auxiliaries.
id: L10444
statement: |
  In the positive shortcut-T convention, suppose one positive integer
  2^d M-1 has a finite prefix with selected anchor depths d_i=d+ri
  for 0<=i<=k, where d,r>=1 and M is odd, and with exactly one even
  letter between every selected odd run and the next anchor. For every
  integer t>=3 with k>=13t+1,
  log2 M>(4/5)t^2+(98/5)t-1.
  More generally, no ordinary positive-integer orbit has an infinite
  tail with a fixed complete exit-to-next-anchor word and anchor depths
  d_i=d+ri, d,r>=1. The full raw carry of that word is retained.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T15:31:21Z
updated: 2026-12-04T02:20:51Z
---

# Original-source height for arithmetic-depth unit-stretch prefixes

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10444_arithmetic_ramp_source_height/_proof|_proof]]: Exact Gaussian cancellation produces a nonzero integer whose dyadic valuation forces a quadratic original-bank height.

***

The shortcut map is $T(x)=(3x+1)/2$ at odd $x$ and $T(x)=x/2$ at
even $x$. Anchor depth is $v_2(x+1)$ at the start of a maximal odd run.
In the general clause, the fixed word starts and ends with an even letter
and contains every intervening shallow run. The selected anchors need not
include all anchors within that word.

This is a restricted source-height calibration, not the general supplier
in [[theory/g1_tower/L10443_actual_ancestry_loss_consumer/_index|L10443]].
The [[theory/g1_tower/L10444_arithmetic_ramp_source_height/_proof|proof]]
rederives the needed Gaussian identities. The mechanism is already present
in [[theory/g2_divergence/L774_weighted_tschakaloff_pade/_index|L774's weighted Gaussian construction]]
and [[theory/g1_tower/L3482_unsigned_theta_value/_index|L3482's unbalanced theta calculation]];
no novelty of method is asserted. Those results are context, not premises
for the self-contained proof here.

For orbits of odd density one,
[[research/g2_divergence/growth_ceiling_l984/surviving_class|the page on the surviving class of the growth ceiling reads this claim at $d=r=1$ with unit stretches, the word $1\,0\,11\,0\,111\,0\cdots$]].
The irrationality of $F_q(x)$ in the proof makes the 2-adic integer with
that word irrational, so no rational number with odd denominator has it.

**A remark: a cost linear in the number of steps, uniform in $r$ and
$d$.** This remark was rederived here from inequality (7) of the proof
page and the display after it. It is not part of the statement, and
no second reader has checked it. Let

$$
N=(k+1)\,d+\frac{r\,k(k+1)}2+k
$$

be the number of letters of the word $1^d0\,1^{d+r}0\cdots0\,1^{d+rk}$
of the claim. For $t\ge3$ and $k\ge13t+1$ the proof gives

$$
\log_2M>\frac{4r}5\,t^2+\Bigl(\frac{33r}5+13\Bigr)t+\frac{d\,(t-3)}5+r-2 .
$$

For $k\ge40$ take $t=\lfloor(k-1)/13\rfloor\ge3$, so that
$k\le13t+13$. Comparing the terms in $r$, the terms in $d$ and the
rest, one by one, gives $d+\log_2M>\tfrac8{845}N$. So the start
$2^dM-1$ has more than $N/105.625$ bits, for all $r,d\ge1$ and all
$k\ge40$.

The constant is a quotient of quadratic parts: at $k=13t$ the margin
has $72-\tfrac85\cdot\tfrac{89}2=\tfrac45$ and $N$ has $\tfrac{169}2$.
With $\log_23$ in the place of $8/5$ the same pair of degrees gives
$0.01738...$ of $N$ in the limit. With $k$ as small as $K_k>V$
allows, about $12t$, it gives $0.02040...$. No pair of degrees
$(m,n)$ of this construction gives more than
$1-\tfrac12(\sqrt5-1)\log_23=0.02043...$ of $N$ in the limit.
*Computed, and not rerun:* a working note reports twelve cases in
which the least start has between $N-3$ and $N$ bits.

Standing is author-recorded, tier 0. The
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/_index|shared exact evidence]]
recomputes cancellation, primitive evaluations and finite source witnesses,
including a repeated nonunit word with raw carry 15.

## Roadmap

The restricted bound is proved at author standing. H1 does not supply the
arithmetic-depth hypothesis from its word conditions alone. The
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/irregular_sources|irregular-source tests]]
record where the tested extensions lose their height margin.
