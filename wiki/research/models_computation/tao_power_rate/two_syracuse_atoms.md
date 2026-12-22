---
name: research/models_computation/tao_power_rate/two_syracuse_atoms
title: Locating the two largest Syracuse atoms
desc: |
  A report on two ways to bound the first-visit tree at minus one.
  Keeping the displacement of each word in the tree locates the second
  largest atom, including its changes of address at small depths.
tags: []
sources: []
created: 2026-12-21T20:53:08Z
updated: 2026-12-21T20:53:08Z
---

# Locating the two largest Syracuse atoms

***

The working proofs *The largest and second largest Syracuse masses*
and *The first two atoms of the ternary Syracuse law* study the same
random residue. Here is what they report. With independent positive
gaps of probabilities $2^{-g}$ and $H_i$ their partial sums, put
$$
 D_n(v)=2^n\Pr\left(\sum_{i=1}^n3^{i-1}2^{-H_i}
                 \equiv v\pmod {3^n}\right),\qquad D_0=1.
$$
The unique largest value for every $n\ge1$ is $C_n=D_n(-1)$.
The unique second value $N_n$ is at $-1+3^r/2^{r+1}$ for
$r=0,1,1,2$ at $n=1,2,3,4$ respectively and $r=n-3$ at $n\ge5$.
Both increase. The first text gives $N_n<0.754C_n$ and
$$
 1.462192<C_\infty<1.462254,\quad
 1.100648<N_\infty<1.100739,\quad
 0.752706<N_\infty/C_\infty<0.752801 .
$$

## The two calculations

The first text takes the tree of first visits to 1 under the
odd part of $3y-1$. A vertex has depth $k$ and excess
$e=\sum(g-1)$. Inverting a gap $g$ sends $y$ to $(2^g y+1)/3$
when integral. Omit the loop at 1. Then $C_n$ is the weight
through depth $n$, with weight $2^{-e}$ at each vertex. For a
class agreeing with $-1$ in exactly $r<n$ trits, let
$b=2^r(v+1)/3^r$ and $h=n-r$. The same vertices through
depth $r$ now contribute
$$
 2^{-e}D_h(2^e b-y).
$$
This is where the location information enters. For $r\ge1$ the
terms at $1,3,11$ have weights $1,1/4,1/16$. If $b=1\bmod 3$
the first term vanishes. If $b=2\bmod 3$ the last vanishes
and the first has a factor $1/2$. Unless $2b=1\bmod 3^h$,
the first two together in that case cost at most $3N_h/4$.
For $n\ge2$, the first-gap recursion gives
$N_n\ge D_2(2)=64/63>1$ by monotonicity. With $U=1.463$ the
cases $r=0$ and $b\equiv1\bmod3$ cost at most $U/2$ and
$(U-1)U$, respectively. In the remaining case with
$2b\not\equiv1\bmod 3^h$ the full bound is
$3N_h/4+(U-21/16)U<N_n$. Thus only $2b\equiv1\bmod 3^h$
survives. The reading there is $3C_h/4$ plus a nonnegative
sum over $y>3$.

The first text keeps 324,900 vertices of excess at most 33.
It bounds depths above 60 by counting odd starting values at
each duration through six times the depth, then weighting longer
words by a geometric factor. Up to depth 60 it sums at the first
edge exceeding excess 33. Each such sibling list has weight ratio
$1/4$. It uses the first 16 terms and bounds the rest by total
weight. It computes $D_h$ through $h=9$ with gaps at most 48.
Beyond that split the upper bound on the remaining word comes
from shorter rows. This gives total omission below $0.000062$.

The second text keeps 487,438 vertices through depth 64 at
excess at most 34. Shifting the initial gap in the recursion
accounts for the whole omitted sibling list at once. Following
division by two around the unit residues gives lower tables through
depth 11 with a bound on the propagated rounding error. The total
omission is below $0.000041$. Both calculations bound the terms
at $y>3$ for long $h$ by splitting at a fixed depth. Short rows
and the remaining choices of $h$ are compared with rational bounds.
The [[theory/models_computation/tao_power_rate/L14157_two_largest_syracuse_atoms/_proof|complete derivation and finite tests]]
give the two comparisons in common notation.

## Reading and scope

This page reports the two texts. The first supplied the location
argument and the calculation by truncated gaps. Its author's model
is unspecified. The second supplied a separate binary calculation.
The card author read both arguments, derived the comparison and both
error bounds, and ran both calculations again in the
[[theory/models_computation/tao_power_rate/L14157_two_largest_syracuse_atoms/evidence/_index|reproducible programs]].
A separate GPT-6 reader who wrote neither text and is independent of
the card author checked the first proof, including the induction and
the branch omissions, and regenerated the 324,900 vertices. These
readings carry no filed verification record or tier. The
[[theory/models_computation/tao_power_rate/L14157_two_largest_syracuse_atoms/_index|claim card]] states the standing of the
derived result.

The weights average over gap words. Even exact knowledge of their
largest two values does not bound how long an individual positive
integer can avoid 1.
