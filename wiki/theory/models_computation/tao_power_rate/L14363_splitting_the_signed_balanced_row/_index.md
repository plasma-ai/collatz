---
name: theory/models_computation/tao_power_rate/L14363_splitting_the_signed_balanced_row
desc: |
  Split a signed reciprocal sum at (4/3)^N on the row of
  2N departures with N odds. The lower part measures entry
  into extra cycles and the upper part measures escape.
  Permuting only unbalanced weights can reverse both signs
  after quarter-period translations.
tags: []
sources: []
id: L14363
statement: |
  Use T(2u)=u, T(2u+1)=3u+2 on positive integers and let
  J_h(x) count odd departures before h. For integers N>=2
  set L=4^N, m=2N-2, R=(4/3)^N, gamma=1-log_2(3)/2 and
  c=ln(4/3)/2. Put sigma_N(x)=[J_(2N)(x)=N] times
  (J_(2N)(x)-J_m(x)-1), extended periodically modulo L.
  Write rho, mu_-, mu_+ for the natural densities of
  reaching 1, entering a cycle other than {1,2}, and
  escaping to infinity. These densities exist and each
  is positive if its set is nonempty. As N tends to infinity,
  the sums of sigma_N(x)/x over 1<=x<=R and R<x<=L tend
  respectively to c mu_- and c mu_+. For t in {-1,1} let
  S_t(P) sum sigma_N(x+t(-1)^N L/4)/P(x) over 1<=x<=L.
  S_t(id)/sqrt(N) tends to 2t c rho/sqrt(pi). For each
  fixed gamma<beta<1 there are involutions P_N of 1,...,L
  for which S_t(P_N)/sqrt(N) tends to
  -t(beta-gamma)ln(2)/(2 sqrt(pi)) for both t. They move
  at most 2^(1+beta m) addresses, all above 2^(m^(1/3)),
  preserving the first m parity bits and J_(2N). They
  only interchange endings 01 and 10 within the rows
  J_(2N)=N-1 or N+1. [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L13807, L13897, L14132]
created: 2026-12-23T00:41:21Z
updated: 2026-12-23T01:03:31Z
---

# theory/models_computation/tao_power_rate/L14363_splitting_the_signed_balanced_row

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14363_splitting_the_signed_balanced_row/_proof|_proof]]: Split at the first visit to a sparse set. Telescope a
Gaussian primitive on the remaining path. Remove the
initial departure on paths still waiting, keeping both
cutoffs. Exchange mixed endings for the translated signs.

***

**One odd count and the last two parity bits suffice to separate
the two failure densities. The split uses only the starting value.**

## Statement

Use $T(2u)=u$, $T(2u+1)=3u+2$ on the positive integers.
Let $J_h(x)$ count odd $T^i x$ for $0\le i<h$. For integers
$N\ge2$ put
$$
 L=4^N,\quad m=2N-2,\quad R=(4/3)^N,\quad
 \gamma=1-\tfrac12\log_2 3,\quad c=\gamma\ln2.
$$
Call a word balanced if $J_{2N}=N$. Give each start the sign
$$
 \sigma_N(x)=[J_{2N}(x)=N]\big(J_{2N}(x)-J_m(x)-1\big).
$$
This is $+1$ on balanced words ending in $11$, $-1$ on those
ending in $00$ and zero otherwise. Use representatives $1,\ldots,L$
for arguments modulo $L$.

Write $\rho,\mu_-,\mu_+$ for the natural densities of starts
reaching one, entering a cycle other than $\{1,2\}$, and tending
to infinity, respectively. They exist, and each nonempty outcome
has positive density. As $N\to\infty$,
$$
 \sum_{1\le x\le R}\frac{\sigma_N(x)}x\longrightarrow c\mu_-,
 \qquad
 \sum_{R<x\le L}\frac{\sigma_N(x)}x\longrightarrow c\mu_+ .       \tag{1}
$$

For $t=\pm1$ and a permutation $P$ of $1,\ldots,L$ put
$$
 S_t(P)=\sum_{x=1}^L\frac{\sigma_N(x+t(-1)^N L/4)}{P(x)} .
$$
For every fixed $\gamma<\beta<1$ the same involution $P_N$
works for both translations in
$$
 \frac{S_t(\mathrm{id})}{\sqrt N}\longrightarrow
        \frac{2tc\rho}{\sqrt\pi},\qquad
 \frac{S_t(P_N)}{\sqrt N}\longrightarrow
        -\frac{t(\beta-\gamma)\ln2}{2\sqrt\pi}.                 \tag{2}
$$
It moves at most $2^{1+\beta m}$ starts, all above $2^{m^{1/3}}$.
It keeps the first $m$ parity bits and the total count of each
word, interchanging only $01$ and $10$ endings within the rows
$J_{2N}=N-1$ and $J_{2N}=N+1$.

## What it says

The two limits in (1) apply even if both kinds of failure occur.
For a path entering a fixed small or atypical site, the starting
value relative to $R$ is comparable to the multiplier accumulated
after that visit times the site. This quantity tends to zero on
a cyclic tail and to infinity on escape. The last pair cancels
the contribution from starts still waiting for such a visit.

## What it does not give

There is no rate here for either part of (1), or upper bound
forcing it to vanish. The involution in (2) fixes every summand
of (1). A comparison using the translated sums must account for
the actual assignment of weights even on the neighboring rows.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13784_balanced_first_visits/_index|L13784]]
keeps balanced first visits to one.
[[theory/g2_divergence/L14039_signed_sources_and_odd_count_jumps/_index|L14039]]
separates the same two densities by the parity after the count
at two different slopes. Here the pair lies inside one balanced
word. Summing (1) over both ranges measures only the total density
of misses. The two separate limits retain their outcomes without
a visit test. The translations in (2) test the role of the weights.

**The search behind "new".** The search on 2026-12-23 covered
the ledger, theory, research and library pages for balanced rows,
balanced first visits, signed sources, last two departures,
$J_{2N}$, $(4/3)^N$ and quarter shifts. The comparison concerns
the results above. No outside literature search was made.

## Standing

Proved, tier 0. The statement and argument come from working
notes on balanced words and translations of their last pair.
Two readers (Astra), separate from the original writers and
the card's author, independently checked the split, the tails
over first visits and the two shifts. The card's author derived
both limits and the involution, using the same sparse set for
both waiting estimates. The inputs below are used at tier 0
without rederiving their proofs. No independent verification
record is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13807_sharp_joint_first_arrivals/_index|L13807]]
gives the first-target law and joint local limit. Its
[[theory/models_computation/tao_power_rate/L13807_sharp_joint_first_arrivals/_proof|proof, (1), (2) and (4)]]
bounds the product correction and supplies the summable source
for the binomial convolution.
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (2)]]
at modulus three cancels the restriction on the odd inverse.
[[theory/models_computation/tao_power_rate/L14132_predecessors_in_every_dyadic_interval/_index|L14132]]
gives positive visitor density at a target prime to three.

## How to verify

In the [[theory/models_computation/tao_power_rate/L14363_splitting_the_signed_balanced_row/_proof|proof]],
check the absolute sum over late suffixes before truncating the
labels. In the waiting estimate retain the extra half unit at the
odd inverse cutoff. For (2) read both residues of each swapped
pair under each shift. The argument requires no numerical input.

## Roadmap

For each failure type separately, a nonpositive lower limit for
its part of (1) would exclude that outcome. The needed comparison
of the two weighted pair classes remains to be proved.
