---
name: theory/g2_divergence/L13879_smaller_units_on_successive_rises
desc: |
  In a fixed class modulo 27, most starts avoid all smaller
  sources prime to three through successive rising runs. A
  smaller multiple of three always reaches the start.
tags: []
sources: []
id: L13879
statement: |
  Use T(2v)=v and T(2v+1)=3v+2 on positive integers. Let B_3(x)
  be the first i>=0 with T^i x=T^n y for some n>=0 and positive
  y<x prime to three, or infinity if none exists. Let k>=1.
  Take k successive blocks of r_j odd departures then one even
  departure, with r_j>=2 for j<k and r_k>=1. Put N=k+sum r_j.
  For N<=p<=m/100, take all x in [2^m,2^(m+1)) congruent to 4
  modulo 27 in any one class modulo 2^p prescribing those blocks.
  Uniformly for sufficiently large m, more than 4/5 satisfy
  B_3(x)>=N. For those starts B_3(x)>N if 3^(N-k)>2^N and
  B_3(x)=N otherwise. Every x in the sample is reached by a
  smaller multiple of three in three steps.
  [map: shortcut]
status: proved
tier: 0
depends_on: []
created: 2026-12-15T06:00:42Z
updated: 2026-12-15T06:10:27Z
---

# theory/g2_divergence/L13879_smaller_units_on_successive_rises

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13879_smaller_units_on_successive_rises/_proof|_proof]]: Carry a signed offset backwards through each earlier rise.
Close a finite set of possible offsets and count reverse
words compatible with the first three ternary digits.

[[theory/g2_divergence/L13879_smaller_units_on_successive_rises/evidence/_index|evidence/]]: Reconstruct the signed offsets and reverse word costs at levels zero through seven.

***

**Successive rises can exclude all smaller starts prime to three even when a smaller multiple of three reaches the original start.**

## Statement

On positive integers put $T(x)=x/2$ for even $x$ and
$T(x)=(3x+1)/2$ for odd $x$. A unit is an integer prime to three.
Define
$$
 B_3(x)=\min\{i\ge0\mid T^ix=T^ny
       \text{ for some }1\le y<x,\ 3\nmid y,\ n\ge0\},
$$
with minimum $\infty$ for the empty set. The other start may be
even or odd and has unrestricted time.

**Theorem.** Let $k\ge1$, $r_j\ge2$ for $j<k$, $r_k\ge1$ and
$N=k+\sum_{j=1}^k r_j\le p\le m/100$, all integers. In
$[2^m,2^{m+1})$ take $x\equiv4\pmod{27}$ in any one class modulo
$2^p$ whose input parities begin with
$$
                   1^{r_1}0\,1^{r_2}0\cdots1^{r_k}0.
$$
For all sufficiently large $m$, more than $4/5$ of this sample
satisfy $B_3(x)\ge N$. For these starts
$$
 \begin{cases}
 B_3(x)>N &\text{if }3^{N-k}>2^N,\\
 B_3(x)=N &\text{if }3^{N-k}<2^N .
 \end{cases}
$$
The threshold is uniform in the class, its length and all the rises.

The restriction to units is essential. For $x=4+27t$ the smaller
nonunit $3+24t$ goes through $5+36t,2x,x$. Units stay units since
an odd step ends at two modulo three and halving preserves units.

## What it says

Neither the number of rises nor the competitor's time has a fixed upper bound. The earlier rises must each contain at least two odd steps.

## What it does not give

Keeping only the final height above the initial height is not among the hypotheses. Nothing here proves avoidance for an infinite trajectory.

## What was on file and what is new

The [[theory/g2_divergence/L13878_first_contact_after_a_rise/_index|first-contact bound for a single rise]]
counts all smaller sources and averages over a full binary class.
Here the residue condition makes that kind of avoidance impossible
at the starting site. Restricting the smaller sources to units
allows a uniform bound through an arbitrary number of the indicated
blocks. An estimate for repetitions of two odd steps and one even
step over the full binary class does not control this residue class.

## Standing

Tier 0, author-recorded. The proof derives the signed inverse calculation and the long-approach estimate independently. The single-rise result is a comparison. The offset and residue counts use finite integer arithmetic.

## How to verify

Follow the cut backwards in the [[theory/g2_divergence/L13879_smaller_units_on_successive_rises/_proof|proof]] and check that the starting site is still a unit. The [[theory/g2_divergence/L13879_smaller_units_on_successive_rises/evidence/_index|finite replay]] checks the retained graph and its charges. The large-level and rounding estimates are in the proof.

## Roadmap

The stated exclusion is complete. A later meeting with a smaller unit on every fixed candidate would be a further result.
