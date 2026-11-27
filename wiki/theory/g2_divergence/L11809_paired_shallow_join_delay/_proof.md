---
name: theory/g2_divergence/L11809_paired_shallow_join_delay/_proof
title: Proof by complete smaller-original orbit unions
desc: Every smaller source is followed to a certified cycle component; exact membership and
  finite cycle tails decide the join and pd questions.
tags: []
sources: []
created: '2026-10-29T07:10:42Z'
updated: '2026-10-29T07:10:42Z'
---

# Proof by complete smaller-original orbit unions

***


Let $S_n=\bigcup_{1\le m<n}\{T^L(m):L\ge0\}$. Then a positive source
$m<n$ joins $T^t(n)$ at some inverse length if and only if $T^t(n)\in S_n$.
There is no restriction on $L$ in this equivalence.

The evidence constructs $S_n$ exactly for the three stated $n$. Begin with
$1\mapsto2\mapsto1$. For every $m=1,\ldots,n-1$, follow its actual orbit
until it reaches a vertex already certified to enter this cycle, then add
every new vertex with its original and its clock. Every such computation
terminates on these finite inputs. A new cycle causes failure, not an
assumption of convergence. Every added vertex lies in an enumerated source
orbit; every source is included and every successor edge stays in the union.
These two inclusions prove exact equality with $S_n$.

The resulting membership data are:

| $n$ | $|S_n|$ | $T^7(n)$ | In $S_n$ at 7? | First hit | Smaller witness and clock | First descent |
|---|---:|---:|---|---:|---|---:|
| 60507 | 96014 | 114871 | no | 12 | $57435,4$ | 31 |
| 92583 | 147122 | 175765 | no | 10 | $43941,1$ | 10 |
| 247131 | 392941 | 469165 | yes | 4 | $160347,43$ | 10 |

The checker verifies every source trajectory to its first visit to one,
every witness, exact first membership and first descent. The inputs retained
in `evidence/assets/sources.json` include these complete source trajectories;
the complete smaller unions are reconstructed rather than read as cached
success results.

For each source the complete depth envelope at clock seven is computed from
its finite trajectory through the first one. All later points alternate one
and two, with depths one and zero; another cycle visit decreases the discounted
score by four. Thus the finite computation covers the whole future. It gives
$(d,D)=(3,9),(1,3),(1,3)$ respectively, proving present domination.

For the first source, the later join has source word $110111011100$, output
word $1101$ and original formula $m=(243n+159)/256$. Its actual value is
57435. This demonstrates why no increase of inverse length at time seven
can replace changing the source position. For the second source the later
output word is $1$ and $m=(243n+123)/512=43941$.

All sources converge. These local counterexamples therefore do not satisfy
the divergence hypothesis of a least divergent H2 original, and do not refute
that conditional acquisition statement.
