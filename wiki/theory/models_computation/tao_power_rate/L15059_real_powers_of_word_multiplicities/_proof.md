---
name: theory/models_computation/tao_power_rate/L15059_real_powers_of_word_multiplicities/_proof
desc: |
  Estimate small classes with three starting indices at
  geometrically spaced times. A change of count table
  costs only a binomial atom on the first half.
tags: []
sources: []
created: 2026-12-24T23:44:42Z
updated: 2026-12-24T23:44:42Z
---

# theory/models_computation/tao_power_rate/L15059_real_powers_of_word_multiplicities/_proof

***

For [[theory/models_computation/tao_power_rate/L15059_real_powers_of_word_multiplicities/_index|L15059]]
## The class at a fixed table

Write $U$ for a Haar binary integer and use the first $t$
parities to define the odd count $J_t$. For integer $d$ use
$U_d=3^d U+h_d$, with $h_d\in\mathbb Z[1/3]$, $h_0=0$.
Suppose $h_e-3^{e-d}h_d$ is integral and bounded in absolute
value by $A(1+3^{e-d})$ for $e\ge d$. Track $d$ has count
$d+J_t(U_d)$. Two tracks coalesce on equality of counts and
sites, which persists and is known from the common $t$ bits.
Indeed each input is a unit affine transform, and the unread
bits cancel at equal counts. Write $C_t(d)$ for the set of
indices coalesced to $d$.

The proof of `word_small_classes` applies the pair chain as
follows. Recenter at $d=0$, round $s$ up, take large integral
$R$ and $B=R^\eta\ge8$ for small $\eta>0$. At times
$t_j=s^2R^{2j}$ up to $n$, draw independently one index from
each of $\pm[B\sqrt{t_j},2B\sqrt{t_j}]$, uniformly.
Test that neither has coalesced to zero by $t_{j+1}$ when this
time is available. If $\#C_n(0)<s$, avoiding this final
set at all draws has conditional probability at least
$\prod_{j\ge0}(1-2/(BR^j))^2>0$.

Fix the draws. When the three odd counts differ from
$t_j/2$ by at most $B\sqrt{t_j}/4$, adjusted counts are
ordered with both gaps below $3B\sqrt{t_j}$. Exclude the
three events that the height $\Gamma_{t_j}$ of
`eng_pair_chain` exceeds $t_j^4$. Each costs $O_A(t_j^{-4})$
by that lemma. Conditional on the prefix the pair law
applies to the remaining steps with integral intercepts
of logarithmic height $o(t_j)$. Write $x,y$ for the two gaps
divided by $\sqrt{t_{j+1}-t_j}$. By L14135 and inclusion
and exclusion the chance of passing is at most
$$
 \operatorname{erf}(x)+\operatorname{erf}(y)
  -\operatorname{erf}(x+y)+o(1)\ll (B/R)^3
$$
for sufficiently large times at fixed $R$. Both middle
coalescences imply the outer coalescence. The linear terms cancel.

To pay for count deviations set $V_j$ equal to one plus
the sum of the $r$th powers of the absolute centered counts
divided by $\sqrt{t_j}$ before raising to the power, using
weight one on the center and $2^{j-i}$ on each future draw
at stage $i\ge j$. For $r,b\ge2$ fixed its $b$th norm is
bounded. The next conditional $b$th norm is
$O_{r,b}(1+R^{-r}V_j)$ by fresh marginal binomial
increments. On failure of a count bound $V_j\ge(B/4)^r$.
Elsewhere use conditional Hölder. Outside the height
exclusions the expected next weight times the indicator
of passing is bounded by the current weight times
$$
 O_{r,b}\big((B/R)^{3(1-1/b)}+B^{-r}+R^{-r}\big).
$$
For any $a<3$ choose $\eta$ small, $b,r$ large and then
$R$ large so this is at most $R^{-a}$. Restrict to
earlier successes. Averaging the height exclusions costs
$O(t_j^{-2})$ by Cauchy–Schwarz. Iteration through
$\lfloor\log_R(\sqrt n/s)\rfloor$ stages, absorbing finitely
many small times in the constant, proves the stated tail
bound for the fixed class.

## Selecting the table

Let $Q=J_n(U)$. At a deterministic count $q$ set
$h_d=3^{d-q}(r_{q-d}-r_q)$, extending the shifts by zero
below zero and $r_n$ above $n$. Compatibility gives the
intercept conditions. Now select $q=Q$. A partner of count
$Q-d$ must be the parity word of $U_d$, since its affine
value differs from that at $U$ by the difference of the two
integer labels divided by $2^n$. It is a residue partner
exactly at equal adjusted counts, and an integer partner
exactly at coalescence.

The choice by $Q$ costs at most $O(1+D)$ times the largest
fixed-table probability for an event through $\lfloor n/2\rfloor$,
plus $2e^{-2D^2}$. Sum over counts within $D\sqrt n$ of
$n/2$ and use the maximum atom of the remaining binomial.
Each earlier coalescence persists, so taking $D^2=1+2\ln(\sqrt n/s)$
and starting with a slightly larger exponent gives the bound.

## Moments

For $|d|=O(\sqrt n)$ compare $U_d$ and $3^d U$ at equal
initial count through half time. The pair bound with
denominator exponent at most $|d|$ gives failure probability
$O_A(\sqrt{(1+|d|)/n})$ at a fixed table. Transfer to the
selected one by the preceding estimate, first taking $D$
fixed and then increasing it. A fixed number of indices
therefore have the same terminal sites and counts as at
zero shifts up to an event of probability tending to zero.
By the order conclusion of `two_paths_common_bits_order`
and the two-path limit, a common label for all indices
including zero has limiting probability
$\operatorname{erfc}(r)$ when their range divided by
$\sqrt n$ tends to $r$.

At a fixed count difference the match of words is injective
since a label and count recover a word. The binomial tail
on either side bounds a match by $4e^{-d^2/(2n)}$. In the
$l$th moment this gives Gaussian domination in the largest
absolute scaled index. The volume at range at most $r$,
including zero, is $(l+1)r^l$ by choosing the minimum.
Integration gives the moment $2\Gamma((l+3)/2)/\sqrt\pi$.
These determine the stated word density by exponential
integrability. Positive moments follow by interpolation,
negative ones by the small class estimate and truncation,
including divergence by truncation from below. Reweighting
by $1/K$ gives the uniform label density.
