---
name: theory/g2_divergence/L14336_fourier_magnitudes_and_binary_survival
desc: |
  Two integer systems change the map M + floor(M/8) at only
  logarithmically many dates. Every past and future residue test
  has the same Fourier magnitudes in both systems and in the
  original. Exactly one start survives forever in one system and
  none in the other. The changes depend on time.
tags: []
sources: []
id: L14336
statement: |
  On Z let X_(i+1)=X_i+floor(X_i/8)+b_i with a common integer b_i
  for all starts at date i>=0. Read w_i=X_i mod 8 in {0,...,7}.
  A digit is valid if it is 0 or 1. For integers t>=a>=0, m>=0
  and any set of pairs of binary words of lengths a,m, test
  whether X_t admits one such past on [t-a,t) and its paired
  future on [t,t+m), allowing all integers at t-a. For every b
  this is a residue test modulo 9^a 8^m. Its set is a translate
  of the one for b=0, by a residue independent of the word set,
  so the indicator has the same Fourier magnitudes at all
  frequencies. There are two sequences of nonpositive integer
  displacements supported on a common set with O(log(2+N))
  dates below N. In the first system 8^90 is the only integer
  start at date zero reading valid digits forever. In the
  second there is no such integer. The orbit from 8^90 in the
  first system is positive and strictly increasing, with ratios
  at most 9/8 tending to 9/8. In that system let A_m be the
  largest integer a>=0 for which some integer X_0>=2 has a+m
  valid initial digits and 8^(m-1)<=X_a<(9/8)8^(m-1). For all
  sufficiently large m this maximum exists and A_(m+1)-A_m
  belongs to {17,18}. [map: integer M + floor(M/8) + b_i]
status: proved
tier: 0
depends_on: []
created: 2026-12-23T00:41:28Z
updated: 2026-12-23T01:03:31Z
---

# theory/g2_divergence/L14336_fourier_magnitudes_and_binary_survival

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14336_fourier_magnitudes_and_binary_survival/_proof|_proof]]: Translate the two congruences at each date. Prescribe a binary
sequence that eliminates every competing start by differences,
then realize it in blocks by adjusting the incoming steps. At
the same dates another choice eliminates every integer.

***

**Two systems have identical Fourier magnitudes for all finite
binary word tests. Only one admits an integer start that survives
forever.**

## Statement

At date $i\ge0$ apply the same map to all integer states,
$$
 X_{i+1}=X_i+\lfloor X_i/8\rfloor+b_i,\qquad w_i=X_i\bmod8,
$$
where $b_i$ is an integer and the residue is in $\{0,\ldots,7\}$.
A valid digit belongs to $\{0,1\}$. Survival forever means that
every digit from date zero onward is valid.

Fix integers $t\ge a\ge0$ and $m\ge0$. Choose any set $E$ of pairs
of binary words of lengths $a,m$. Admit an integer at date $t$ if
some integer at $t-a$ reaches it with past word $u$ on $[t-a,t)$
and it reads future word $v$ on $[t,t+m)$, for some $(u,v)\in E$.
An empty word imposes no restriction on its side.

**Residues.** For every displacement sequence $b$ the admitted set
is periodic modulo $Q=9^a8^m$. On $\mathbb Z/Q\mathbb Z$ it is a
translate of the set for $b=0$, with the same translation for every
$E$ at these parameters. At every frequency the absolute value of
the Fourier coefficient of its indicator is unchanged.

**Survival.** There are two sequences of nonpositive displacements
supported on a common set with $O(\log(2+N))$ dates below $N$.
In the first system exactly one integer, $8^{90}$, survives forever.
Its orbit is positive and strictly increasing, with successive ratios
at most $\lambda=9/8$ and tending to $\lambda$. In the second system
no integer survives forever.

**Depth.** In the first system, for $m\ge1$ put $H_m=8^{m-1}$.
Maximize $a\ge0$ over integer starts $X_0\ge2$ reading $a+m$
valid digits with $H_m\le X_a<\lambda H_m$. For all sufficiently
large $m$ the maximum $A_m$ exists and
$$
 A_{m+1}-A_m\in\{17,18\}.
$$

## What it says

One choice of displacements works at every date and every length
simultaneously. The magnitudes agree even when the allowed future
word depends on the past word. In the first system the same integer
start attains the depth maximum at every sufficiently large width.

## What it does not give

The translations concern full residue sets. The result gives no
such equality after restricting the start to a specified interval.
The modified maps depend on time and need not preserve positivity
or fix zero and one. The displacements have no required uniform
size bound. The comparison leaves survival for the original map
from starts at least two undecided.

## What was on file and what is new

[[theory/models_computation/fixed_source_rigidity/L11294_integer_intersection_prices/_index|L11294]]
combines the past and future congruences for a fixed recurrence.
[[theory/g2_divergence/L11096_absolute_fourier_admission_floor/_index|L11096]]
and
[[theory/models_computation/fixed_source_rigidity/L11319_absolute_fourier_envelope/_index|L11319]]
give lower bounds on absolute Fourier sums. The Fourier estimates in
[[theory/models_computation/burst_compression/L13722_folded_tapered_three_step_counts_and_centered_power_exceedance/_index|L13722]]
and
[[theory/g2_divergence/L14056_short_intervals_for_binary_followers/_index|L14056]]
serve counting problems at $9/8$. Here two different answers to
infinite survival are compatible with identical magnitudes for all
finite word restrictions. The centers along one tape in
[[theory/g2_divergence/L13777_compact_certificates_and_least_rational_followers/_index|L13777]]
retain information about the locations of the residue classes.

**The search behind "new".** A search on 2026-12-23 covered the
ledger, theory, research and library pages for binary followers,
eternal starts, past and future words, absolute Fourier estimates,
Fourier magnitudes and the map with $\lfloor M/8\rfloor$. The
comparison is internal. No outside literature search was made.

## Standing

Proved at tier 0. The argument comes from working notes on the
longest valid past at $9/8$. Two Astra readers separate from the
writer and the card's author reconstructed and challenged the
argument independently. The card's author derived the two residue
translations, the simultaneous constructions and the depth
comparison. No step relies on a report alone.

**Dependency roles.** The proof is self-contained. The cited
results provide context only.

## How to verify

In the [proof](_proof.md), check the converse congruences from
opposite ends of each word. Then check that the difference between
two states evolves independently of the displacement once the
intended digit is known. The correction at a block boundary must
preserve the last digit of the preceding block. For the maximum,
compare larger starts at the same date and use both endpoints of
the next interval.

## Roadmap

[[theory/g2_divergence/L13773_block_collision_reduction_of_the_two_block_problem/_index|L13773]]
relates the original map with $b=0$ to the two-block question
[[theory/models_computation/burst_compression/L9960_three_step_binary_macro_exclusion/_index|L9960]].
An exclusion there could use the exact location of the residue
classes or the same rule at every date.
