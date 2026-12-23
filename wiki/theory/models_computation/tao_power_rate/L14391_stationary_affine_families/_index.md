---
name: theory/models_computation/tao_power_rate/L14391_stationary_affine_families
desc: |
  Classify the stationary laws for finitely many affine starts
  with odd slopes. Allow a biased choice when every parity agrees.
  On each component with disagreements the distinct lines give
  independent uniform disagreement bits across tracks and dates.
tags: []
sources: []
id: L14391
statement: |
  Fix d>=1 and p in [0,1]. On the 2-adic lines Y_i=a_i X+b_i
  for 0<=i<d take odd unit slopes, 2-adic integer intercepts and
  (a_0,b_0)=(1,0). At each step put m_i=b_i mod 2 and draw
  e_0=1 with probability p if all m_i=0 and 1/2 otherwise,
  using fresh randomness. Set e_i=e_0 xor m_i, a_i'=3^(e_i-e_0)a_i,
  b_i'=(3^e_i b_i+e_i-a_i'e_0)/2. The stationary laws are exactly
  mixtures of the following laws. (1) Point masses with all lines
  the identity for 0<p<1. For p=0 or p=1 take any fixed odd
  slopes with all b_i=0 at p=0 or all b_i=a_i-1 at p=1.
  (2) Partition the tracks into r+1>=2 groups and copy
  the same line within each group. The group of zero has the
  identity. In each other group take the slope Haar on a fixed
  coset of the closure of the powers of 3 in the 2-adic units
  and the intercept Haar on the 2-adic integers, all 2r draws
  independent. Under each law (2) the initial slopes are independent
  of the parity record. Its columns are independent with the r
  disagreement bits uniform jointly and e_0 drawn as above.
  [map: shortcut T on the 2-adic integers]
status: proved
tier: 0
depends_on: []
created: 2026-12-23T02:39:55Z
updated: 2026-12-23T02:43:52Z
---

# theory/models_computation/tao_power_rate/L14391_stationary_affine_families

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14391_stationary_affine_families/_proof|_proof]]: Select linearly independent parity differences. Their sums
force large joint entropy of the slopes. Counting words with
equal intercepts then determines the law of the columns and
identifies the omitted lines.

***

**On each stationary ergodic component with positive probability
of disagreement, the distinct lines other than the reference
give independent fair disagreement bits.**

## Statement

Fix $d\ge1$ tracks over $\mathbb Z_2$,
$$
 Y_i=a_iX+b_i,\qquad 0\le i<d,\qquad
 a_i\in\mathbb Z_2^\times,\quad b_i\in\mathbb Z_2,\quad
 (a_0,b_0)=(1,0).
$$
The state consists of the coefficients. At each date put
$m_i=b_i\bmod 2$ and draw $e_0$ using fresh randomness with
probability of one equal to a fixed $p\in[0,1]$ when $m=0$
and $1/2$ otherwise. With $\oplus$ denoting addition modulo
two, update by
$$
 e_i=e_0\oplus m_i,\qquad
 a_i'=3^{e_i-e_0}a_i,\qquad
 b_i'=\frac{3^{e_i}b_i+e_i-a_i'e_0}{2}.
$$
These are the coefficients relating $T(Y_i)$ to $T(X)$ under
the shortcut map $T(x)=(3^e x+e)/2$ for $e=x\bmod 2$ when
$X$ has parity $e_0$.

The stationary state laws are exactly mixtures of the following
two kinds of laws.

**Permanent agreement.** Take a point mass at the identity
family if $0<p<1$. For $p=0$ take any fixed odd slopes and
$b_i=0$ for all $i$. For $p=1$ take any fixed odd slopes and
$b_i=a_i-1$ for all $i$. Track zero stays the identity in all
cases.

**Positive probability of disagreement.** Fix a partition into
$r+1\ge2$ groups. Use identical lines within a group and the
identity for the group containing track zero. For each other
group prescribe a coset of $G=\overline{3^{\mathbb Z}}$ in
$\mathbb Z_2^\times$. Draw its slope uniformly on that coset
and its intercept uniformly on $\mathbb Z_2$, all $2r$ draws
independent. Uniform means Haar, equivalently uniform at every
finite precision.

Under each law of the second kind the parity columns are
independent in time. The $r$ disagreements with track zero,
one per other group, are jointly uniform. Given them, $e_0$
has the stated choice probabilities. The initial slopes are
independent of the entire column record.

## What it says

At $p=1/2$ a uniform $2$-adic input independent of the initial
state gives the choice rule. Under a law of the second kind the
distinct groups then have independent fair parity records.

For general $p$ only the two constant columns change probability.
A pair from different groups under a law of the second kind has
probabilities in order $00,01,10,11$ given by
$$
 \left(\tfrac14-\delta,\tfrac14,\tfrac14,\tfrac14+\delta\right),
 \qquad \delta=(p-\tfrac12)2^{-r}.
$$
Indeed full agreement has probability $2^{-r}$ and its two
orientations have probabilities $1-p,p$ conditional on it.
For $r=1$ this gives $((1-p)/2,1/4,1/4,p/2)$.

## What it does not give

The classification assumes stationarity. It gives no rate of
approach from a specified family or conclusion for an individual
positive integer. Outside full agreement the proof requires a
fair choice. At $p=0,1$ distinct lines can agree forever at
the common fixed input.

## What was on file and what is new

For two tracks the section “Reflected parity words” in
`paper/parts/p03_long_parity_words/reflected_words.tex` gives
the stationary column law in “Stationary records”
(`reflection_stationary`) and the stationary state law for
interior biases in “The stationary lines” (`reflection_lines`).
Its two bias parameters allow more choices at disagreements
for a pair. The present rule uses $(p_0,p_1)=(p,1/2)$ there.
The [[theory/models_computation/tao_power_rate/L14163_reflection_of_parity_words/_proof|stationary argument for L14163]]
uses a single bias at both types of date to study reflection.
Here the joint law for a finite family needs control of the whole
slope vector, including possible linear dependence of the parity
differences. The argument also identifies the state laws at
both endpoints of the agreement bias.

**The search behind "new".** On 2026-12-23 the ledger, theory,
research, library and paper were searched for stationary lines
and records, affine tracks and starts, reflected parity, parity
rows and streams, slope entropy and cosets, mismatch patterns,
$Y_i=a_iX+b_i$ and the slope factors $3^{e_i-e_0}$ and
$3^{F_i-E_i}$. No outside literature search was made. The
comparison makes no claim of priority.

## Standing

Proved, tier 0. The [[research/models_computation/tao_power_rate/stationary_affine_families|report on the working proofs]]
describes the fair case and the extension to a bias at full
agreement. The GPT-6 card author read both proofs in full and
derived the joint classification from the second argument,
including the conditional displacement bound, the entropy
comparison and the recovery of the lines. The pair probabilities
above count the groups of the full family.

An Opus 5.5 reader independent of both writers and the card
author read the two working proofs, checked the joint entropy
and collision estimates and found that the pair formula in the
second text needs the number of groups. The formula here follows
from the full column law. A separate Fable 5.2 reader checked
the derivation for this card, including the entropy comparison,
the omitted rows and both endpoint cases. Neither reader wrote
the working texts or the card. These readings carry no tier.

**Dependency roles.** The proof derives the probability and
entropy estimates it uses. The paper and L14163 supply context.
The separate maximal estimate in the fair argument is unused.

## How to verify

Read the [[theory/models_computation/tao_power_rate/L14391_stationary_affine_families/_proof|proof]].
Check that the selected differences detect full agreement,
that the cost of wrapping the exponents is bounded independently
of the subdivision, and that the collision estimate transfers
to the actual slopes. Check the omitted rows and the states
with permanent agreement separately at $p=0,1$.

## Roadmap

The classification covers every finite number of tracks under
the stated choice rule.
