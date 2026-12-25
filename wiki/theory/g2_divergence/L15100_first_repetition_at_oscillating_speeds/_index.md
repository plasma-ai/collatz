---
name: theory/g2_divergence/L15100_first_repetition_at_oscillating_speeds
desc: |
  On any positive shortcut escape the first repeat date
  divided by word length has upper limit above 5.93.
  A bounded interval of length ratios suffices to find
  distinct words even when the starting integer varies.
tags: []
sources: []
id: L15100
statement: |
  Assume the rational Subspace Theorem at infinity, 2 and 3,
  used through repeated summands T3. Use T(2v)=v and
  T(2v+1)=3v+2. Fix a positive integer x with distinct
  x_i=T^i x. Let b(n) be the first zero-based date of
  a length-n parity block having an earlier occurrence,
  allowing overlap. Then B=limsup b(n)/n > 593/100.
  Write beta=1/log_2(3/2). If B<=8.723411 then
  liminf (log_2 x_i)/i=0 and limsup (log_2 x_i)/i
  >=1/(B-beta-1). Along every subsequence with log_2 x_N=o(N)
  the lower limit of max_{0<=i<=N} (log_2 x_i)/N is then
  at least 1/(B-beta). Also some integer R>1 works for
  all large integers N and varying positive x<=2^N with
  the first floor(6.93RN) inputs distinct. At some integer
  n in [N,RN] the length-n parity words starting at 0 through
  floor(5.93n) are pairwise distinct. [map: shortcut T]
status: proved
tier: 0
depends_on: [L14546]
created: 2026-12-25T02:26:49Z
updated: 2026-12-25T02:32:09Z
---

# theory/g2_divergence/L15100_first_repetition_at_oscillating_speeds

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L15100_first_repetition_at_oscillating_speeds/_proof|_proof]]: Charge all earlier copies against a positive interval of
scaled log height. At a length with an early first repeat,
the previous two groups of copies constrain where the
last zero of the height can lie.

[[theory/g2_divergence/L15100_first_repetition_at_oscillating_speeds/evidence/_index|evidence/]]: Check all eleven polynomial inequalities and the endpoint
estimates for the first repetition bound.

***

**On any escape the first $\lfloor5.93n\rfloor+1$ starts
give pairwise distinct parity words of length $n$ for
infinitely many $n$.**

## Statement

Assume the rational Subspace Theorem at infinity, 2 and 3.
Write $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers.
For one fixed positive $x$ with distinct $x_i=T^ix$,
let $b(n)$ be the least $j$ such that for some $0\le i<j$
the inputs at $i+l$ and $j+l$ have the same parity throughout
$0\le l<n$. Overlap is allowed. Then
$$
              B=\limsup_{n\to\infty} b(n)/n>593/100.
$$
With $\beta=1/\log_2(3/2)$, if $B\le8.723411$ then
$$
 \liminf_i\frac{\log_2 x_i}i=0,\qquad
 \limsup_i\frac{\log_2 x_i}i\ge\frac1{B-\beta-1}.
$$
Along every subsequence on which $\log_2 x_N=o(N)$
we then have
$$
        \liminf_N\frac{\max_{0\le i\le N}\log_2 x_i}{N}
          \ge\frac1{B-\beta}.
$$

For some integer $R>1$, every sufficiently large integer
$N$ and every positive integer $x\le2^N$ with distinct
$x_i$ for $0\le i<\lfloor6.93RN\rfloor$, there is an
integer $n\in[N,RN]$ with $b(n)>5.93n$.

## What it says

The time of the first repeat is constrained even when
the orbit repeatedly returns to sublinear log height.
A large initial integer of a matched pair may occur
before such a return. Counting the earlier marks when
estimating a later positive interval controls that case.

## What it does not give

The argument supplies no effective $R$ or upper bound
forcing an early repeat. It does not exclude escape.
A periodic tail fails the infinite distinctness hypothesis.

## What was on file and what is new

The search of the ledger, theory, research and library
pages on 2026-12-24 used `b(n)/n`, `first repetition`,
`first later start`, `8.723411` and `oscillating growth rate`.
L14402 counts factors at one length ratio. L14545 uses a
limiting odd frequency. L14546 gives a stronger first
repeat bound assuming positive lower log speed. Here the
bound $593/100$ requires no growth hypothesis. The finite
statement allows both the start and the length to vary.

## Standing

Proved, tier 0, recorded by Plasma AI. Working notes gave a
bound of 5.8. The author and a separate Astra reader derived
the stronger estimate. The reader checked the rational
inequalities independently and proposed the finite extension.
The [proof](_proof.md) derives the bounds
from the stated inputs. The coverage argument extends the
partition of L14546 to positive intervals within a profile
that may vanish elsewhere. The proof uses two preceding
components of the union of repeated intervals.

**Dependency roles.** Proposition T3 (`prop_repeated_summands`)
in `paper/parts/p07_machinery/separation_lemmas.tex`
charges each generator once. It uses the rational
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|finite-place Subspace Theorem at infinity, 2 and 3]],
held at statement level. For the speed corollary only,
[[theory/g2_divergence/L14546_schedule_of_first_repetitions/_index|L14546 rules out positive lower log speed at the stated cutoff]].

## How to verify

In Section 2 fix the number of pieces before applying T3.
In Sections 5 and 6 check which copy is high and which
marked interval covers an endpoint. Section 8 gives the
exact rational checks as coefficient inequalities.
The [[theory/g2_divergence/L15100_first_repetition_at_oscillating_speeds/evidence/_index|coefficient check]]
replays those inequalities. In
Section 10 check that the dates used for lower limits
stay away from both ends on a multiplicative scale.

## Roadmap

To exclude escape by this bound it would suffice to force
$b(n)\le(5.93+o(1))n$ for all large $n$ along any escaping
positive integer orbit. An upper bound only at a sparse
subsequence of lengths would not suffice.
