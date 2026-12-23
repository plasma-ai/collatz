---
name: theory/g2_divergence/L14335_binary_followers_from_correlated_digits
desc: |
  For a fixed irreducible finite Markov chain with positive
  binary output entropy rate, exponentially little mass admits a
  follower at 9/8 through a fixed proportion of extra steps.
  Two arbitrary choices per fixed length block also give an
  exponential saving. Isolated words can remain.
tags: []
sources: []
id: L14335
statement: |
  Assume the finite-place rational Subspace Theorem at infinity,
  2 and 3. Fix real delta,C>0. For integers m>=1 and 1<=q<=m^C
  put n=ceil((1+delta)m). Let E(m,q) consist of binary words
  of length m admitting a binary extension w of length n and
  integers P_0,...,P_n with |P_0|<8^m and
  8 P_(i+1)=9 P_i-q w_i for 0<=i<n. Fix an irreducible Markov
  chain on a finite directed graph with fixed transition
  probabilities on edges labeled 0 or 1. Allow parallel edges.
  Assume positive entropy rate of the output labels under the
  stationary law. For some c>0 and all sufficiently large m the
  first m labels belong to E(m,q) with probability at most
  2^(-c m), uniformly in q and the initial law. Only the prefix
  is sampled. Separately, for each fixed integer r>=1 and r
  dividing m prescribe two distinct r-bit words at each of the
  m/r successive blocks. At most 2^(m/r-c_r m) concatenations
  belong to E(m,q), for some c_r>0 and all sufficiently large m
  uniformly in q and the pairs. The constants and thresholds
  may depend on delta,C and the chain or r respectively.
  [map: binary followers at 9/8]
status: proved
tier: 0
depends_on: []
created: 2026-12-23T00:43:03Z
updated: 2026-12-23T01:03:31Z
---

# theory/g2_divergence/L14335_binary_followers_from_correlated_digits

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14335_binary_followers_from_correlated_digits/_proof|_proof]]: Recover independent choices at fixed path lengths. Replace a
small fraction of large blocks by uniform base-nine integers.
Use the finite-place rational Subspace Theorem to distinguish
their residues in a short octal observation.

***

**With any fixed positive output entropy rate, an irreducible
finite Markov source assigns exponentially small probability to
prefixes that admit enough further binary steps at $9/8$.**

## Statement

Assume the finite-place rational Subspace Theorem at infinity,
two and three. Fix $\delta,C>0$. For integers $m\ge1$ and
$1\le q\le m^C$ put $n=\lceil(1+\delta)m\rceil$.
A binary prefix belongs to $E(m,q)$ if it has length $m$ and
can be continued to a binary word $w$ of length $n$ admitting
integers $P_0,\ldots,P_n$ with
$$
    |P_0|<8^m,\qquad 8P_{i+1}=9P_i-qw_i\quad(0\le i<n).
$$
No sign condition is imposed on the $P_i$. There is no
coprimality condition on $q$.

**Markov labels.** On a fixed finite directed graph choose each
next edge according to fixed probabilities at the current state.
Parallel edges are allowed. Suppose the chain is irreducible
and each edge has a binary label. For the first $m$ labels
$W_m$ assume $\lim_{m\to\infty}H(W_m)/m>0$ under the stationary
law, with entropy in bits. There is $c>0$ such that for all
sufficiently large $m$,
$$
                   \Pr(W_m\in E(m,q))\le 2^{-cm}.               \tag{1}
$$
This holds uniformly in $q$ and the initial distribution. The
constant and threshold may depend on $\delta,C$ and the source.
The continuation need not be an output of the source.

**Prescribed pairs.** Fix an integer $r\ge1$. For $r\mid m$
prescribe two distinct $r$-bit words in each of the $m/r$ blocks.
The pairs may vary from block to block and with $m$. Among the
$2^{m/r}$ concatenations at most
$$
                         2^{m/r-c_r m}                          \tag{2}
$$
belong to $E(m,q)$ for all sufficiently large $m$. Here $c_r>0$
and the threshold depend only on $r,\delta,C$.

## What it says

The extra length may be any fixed positive fraction of $m$.
The [proof](_proof.md) conditions on the states at fixed intervals.
A positive share of the conditional paths then supplies independent
binary choices. The entropy estimate counts the base-nine digits
that these choices affect.

Positive entropy of the hidden chain alone would not work. A
chain can choose between two states fairly at each step and
label every edge zero. Its output has the follower $P_i=0$
at all times.

## What it does not give

Each particular word already has exponentially small probability
under the source, as shown in Section 1 of the proof. Adding
$2^{o(m)}$ arbitrary words to each tested set would preserve an
exponential bound with possibly smaller exponent. Thus the
bounds leave room for individual infinite followers. For $q=1$
the recurrence forces $w_i=P_i\bmod8$ and
$P_{i+1}=P_i+\lfloor P_i/8\rfloor$.
[[theory/g2_divergence/L13773_block_collision_reduction_of_the_two_block_problem/_index|L13773]]
relates an infinite binary follower starting at $P_0\ge2$ to
the open shortcut problem
[[theory/models_computation/burst_compression/L9960_three_step_binary_macro_exclusion/_index|L9960]].
The estimates here do not exclude one or give effective thresholds.

## What was on file and what is new

[[theory/models_computation/burst_compression/L13722_folded_tapered_three_step_counts_and_centered_power_exceedance/_index|L13722 (b)]]
counts starts with an infinite two-block parity word.
[[theory/g2_divergence/L14056_short_intervals_for_binary_followers/_index|L14056]]
gives relative counts for ordinary followers on progressions
modulo $8^n$ of odd step and length from $8^n\exp(-C n^b)$
through $8^n$ for fixed $C>0$ and $0<b<1$. The size bound
$8^m$ here removes a linear number of octal digits from $n$.
The conclusions concern prefix probabilities and counts, without
a relative asymptotic.

The proof adapts the entropy replacement in
[[theory/models_computation/tao_power_rate/L13839_entropy_from_block_numerators/_proof|L13839, Section 4]]
and the interval rank argument in
[[theory/models_computation/tao_power_rate/L13840_binary_windows_of_a_shortcut_endpoint/_proof|L13840, Section 2]].
Those claims treat shortcut parities close in relative entropy
to product laws. Here even low entropy labels with fixed Markov
dependence give the loss. Uncovered digits enter the estimate
only in proportion to the fraction of blocks replaced.

**The search behind "new".** The search on 2026-12-23 covered
the ledger, theory, research and library for binary followers,
$M+\lfloor M/8\rfloor$, $9P_i-qw_i$, Markov sources at $9/8$
and positive output entropy. The comparison is internal. No
outside literature search was made.

## Standing

Recorded at tier 0. The statement and argument come from working
notes on correlated digits and a preceding calculation for fair
bits. Two Astra readers separate from the writer and the card's
author checked the argument independently by reconstruction and
by testing the uniformity and arithmetic bounds. The card's
author derived (1) and (2), including the entropy and rank
arguments for this recurrence. No independent verification record
is filed.

**Dependency roles.** The
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
has library read status **claims checked**. Its statement is
assumed in both parts for fixed rational forms at infinity, two
and three in Section 5. Its proof is not rederived. The claims
above are comparisons.

## How to verify

Check the conditional path law also for periodic chains. In
Sections 2 to 4 track the two modular reductions and the factor
on uncovered digits. In Section 5 check that all forms are fixed
before the Subspace Theorem is applied. In Section 6 undo the
multiplier before decoding the full residue. No computation is
needed.

## Roadmap

The [[research/kills_and_linear_floor/critical_rate_tie|comparison of sums along a single follower]]
concerns one possible route to the individual exclusion. To use
(1) or (2) for that purpose one would need to force many
admissible prefixes from a single infinite follower.
