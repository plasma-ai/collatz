---
name: theory/models_computation/tao_power_rate/L14535_first_missing_binary_extension
desc: |
  In a tree defined by a lower bound on all prefix odd
  counts, the first missing extensions at geometrically
  spaced depths characterize the paths representing positive
  integers. The test does not decide whether any path passes.
tags: []
sources:
- P. Corvaja and U. Zannier, On the length of the continued fraction for values of quotients of power sums, J. Théor. Nombres Bordeaux 17 (2005), p. 741, Subspace Theorem.
id: L14535
statement: |
  Use T(2u)=u, T(2u+1)=3u+2 on Z_2. Put theta=log_2 3
  and J_m(x)=#{0<=i<m : T^i x odd}. Retain the paths x
  with B_m=5 theta J_m(x)-4m>0 for every m>=1. They
  include a positive integer iff some positive integer
  never reaches one. Fix a retained path x, m>=1 and
  r_m=x mod 2^m. Let h_m be the least h>=1 for which
  some integer z in [0,2^h) gives no retained path
  congruent to r_m+2^m z mod 2^(m+h). Then h_m=ceil(B_m/4)
  and the missing z=z_m at this length is unique. Put
  w_m=(-3^(J_m(x)) z_m) mod 2^(h_m), all residues least
  nonnegative, and q_m=max(0,(4h_m-m)/5). Assume the
  finite-place rational Subspace Theorem for sufficiency
  of the following test. For any strictly increasing sequence
  of positive integer depths m_k with limsup m_(k+1)/m_k
  <=109/100, x is a positive integer iff for all sufficiently
  large k, at m=m_k, one has h_m>=6m/25 and
  log_2(1+w_m)<=q_m+m/200. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-24T04:47:00Z
updated: 2026-12-24T04:47:00Z
---

# theory/models_computation/tao_power_rate/L14535_first_missing_binary_extension

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14535_first_missing_binary_extension/_proof|_proof]]: The missing block encodes low bits of the iterate of the
least representative. Two nearby readings give a congruence
for the intervening digits. The rational Subspace Theorem
forces that block of digits to vanish at large depths.

***

**The first missing extensions along one path tell whether
its binary digits eventually vanish. It suffices to read
them at depths $\lfloor(109/100)^k\rfloor$ for all large $k$.**

## Statement

On $\mathbb Z_2$ use the shortcut $T(2u)=u$, $T(2u+1)=3u+2$.
Let $\theta=\log_2 3$ and let $J_m(x)$ count the odd inputs
among $x,Tx,\ldots,T^{m-1}x$. Keep the paths
$$
  \mathcal A=\{x: B_m(x)=5\theta J_m(x)-4m>0
                          \text{ for every }m\ge1\}.
$$
Then $\mathcal A$ contains a positive integer if and only
if some positive integer never reaches one.

Read each input from its least significant bit. Fix
$x\in\mathcal A$ and $m\ge1$. Take all residues least
nonnegative and put $r_m=x\bmod 2^m$. A block $0\le z<2^h$
of $h$ bits is missing at depth $m$ if no member of
$\mathcal A$ is congruent to $r_m+2^m z$ modulo $2^{m+h}$.
The first length with any missing block is
$h_m=\lceil B_m(x)/4\rceil$, and exactly one block $z_m$
is missing at that length. Put
$$
   w_m=(-3^{J_m(x)}z_m)\bmod 2^{h_m},\qquad
   q_m=\max(0,(4h_m-m)/5).
$$

For any strictly increasing sequence of positive integers
$m_k$ with $\limsup_k m_{k+1}/m_k\le109/100$, the path $x$
is a positive integer if and only if at $m=m_k$ for every
sufficiently large $k$ one has
$$
    h_m\ge6m/25,\qquad \log_2(1+w_m)\le q_m+m/200 .
$$
Sufficiency uses the finite-place rational Subspace Theorem.

## What it says

The depth $m$ and extra length $h_m$ determine $J_m$,
so the test uses just the length and position of the
first missing block at each sampled depth. Its position
gives a residue of $T^m(r_m)$. At two successive large
samples the bounds on these residues force all the input
bits between the samples to be zero. The geometric sequence
in the opening sentence is strictly increasing after
discarding a finite initial segment.

## What it does not give

The argument gives no effective cutoff for the two-depth
implication. It does not exclude a path passing every
sufficiently late test. Success on different paths at
different depths would not establish a positive integer
in $\mathcal A$.

## What was on file and what is new

[[theory/g0_cycles/L13060_paired_digit_hulls/_index|L13060]]
compares counts of rooted prefixes with the effect of
deleting digits in two other trees.
[[theory/g1_tower/L13539_alternating_ramp_exclusion/_index|L13539]]
excludes integer realization of a prescribed infinite
parity word and bounds the size of positive starts
realizing its prefixes.
[[theory/g2_divergence/L14067_unrestricted_visitors_on_least_binary_representatives/_index|L14067]]
samples least representatives of random continuations
after copying bits of a fixed escape. Here the residues
belong to one path throughout. The criterion uses the first
missing extension, including its position, to characterize
positive integers on every path satisfying the prefix bound.

**The search behind "new".** On 2026-12-23 the ledger,
theory, research, library and article were searched for
first missing and forbidden extensions, missing descendants,
first holes, sparse depths, sparse readings, $5\theta J_m$,
$6m/25$ and $109/100$. The ledger was also checked for
positive integer realizations and least representatives.
An outside search covered binary parity coding, stopping
times and positive integer paths in the 2-adic integers.
This comparison makes no claim of priority.

## Standing

Proved, tier 0. The statement and argument come from the
working text described in the
[[research/models_computation/tao_power_rate/first_missing_binary_extension|report on the first missing extension]].
That text does not identify its writer's model. Separate
readers using Claude Opus 5.5 and Claude Fable 5.2 examined
the text independently of each other, the writer and the
card author. No independent verification record is filed.

The GPT-6 card author read the text in full and derived the
missing block formula, the reduction from a start missing
one, the necessity estimates, the congruence for two depths
and the exclusion of the exceptional lines. The small starts
are checked by explicit odd paths. The supplementary numerical
experiments described in the text play no part in the proof.

**Dependency roles.** The
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
is held at **claims checked**. Its proof is taken as given.
Only sufficiency uses it, in dimension two at infinity, two
and three with exponent $1/6000$. It confines the pairs from
nonzero intervening blocks to finitely many rational lines.

## How to verify

Read the [proof](_proof.md). Check that every legal finite
prefix extends and that a first failure must use all even
steps. Check the odd paths through $100$, then the two
growth bounds in Section 2. In (5) use the intervening word
of the longer representative. Verify the exponent in (6)
and the valuation of $U$ before excluding a constant ratio.

## Roadmap

The criterion is proved on the stated input. To deduce
convergence one would have to force a failed test at
arbitrarily late samples on every retained path.
