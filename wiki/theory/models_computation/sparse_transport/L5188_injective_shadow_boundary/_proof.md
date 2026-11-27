---
name: theory/models_computation/sparse_transport/L5188_injective_shadow_boundary/_proof
title: "L5188: Injective transport through a negative-five shadow \u2014 proof"
desc: "A complete positive original-family parameterization preserves coupled valuations and both clocks through arbitrarily many quotient bursts."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# L5188: Injective transport through a negative-five shadow — proof

***

## Actual compressed shadow

Let $z=t-5$ be a $DP^p$ exit with $M=v_2(t)\ge4$.
Since $z\equiv-5\pmod {16}$, none of D, P, E applies.
The coupled conditions are $v_3(t)=0$, $v_3(z+1)=1$ and
$v_3(z+7)=3$, obtained from $v_3(z+61)=7p\ge7$.
Write $M=3q+r$ with $q\ge1$ and $r\in\{1,2,3\}$.
For $0\le i\le q$, direct composition gives

$$ X_i=(9/8)^i t-5,\qquad Y_i=(3/4)^i t+1. $$

Each source block is OOE and each companion block OE. The remaining
power of two makes the words literal through $i=q$, and each block
completes one quotient burst. The initial quotient clocks at this
exit are $19+2p$ and $13+2p$. Thus the literal clocks after $i$
are $67+11p+3i$ and $65+11p+2i$; the quotient clocks each increase
by $i$. They are not synchronous literal paths after $i>0$.

For $i\ge1$, the ranks are $X_i+1=(9/8)^it-4$ and
$Y_i+1=(3/4)^it+2$. At $i=0$ they are instead
$(2/3)(t-4)$ and $(8/27)(t+2)$. These factors cannot be omitted.
For $t>48$, every source rank with $i\ge1$ exceeds every companion
rank in the window. For source $i=0$, compare companion $j=0$,
$j=1$ and $j\ge2$ separately: the source rank exceeds the first,
is smaller than the second, and exceeds the latter group, where the
smallest gap is $(5/48)t-14/3>0$.
Hence no two states in the two windows agree, even at unequal Q clocks.
Also $t=z+5>6R$, by $z+61=b^p(y+61)$ and $6R<y+61$;
all source ranks in this window exceed $R$.

These comparisons concern the two post-exit windows. They exclude
neither meetings with earlier companion states nor a different partner.
The literal source shadows the negative cycle through $-5$, with
finite positive binary fuel; it is never that negative orbit.

## Complete coupled parameterization

Compose the fixed prefix and $DP^p$ source word as
$z=(3^a n+B)/2^L$, where $a=44+7p$, $L=67+11p$.
The carry $B$ is specified without ambiguity by the word recursion:
start $a=B=0$; at an odd letter in position $t$, replace
$(a,B)$ by $(a+1,3B+2^t)$; at an even letter leave it unchanged.
The prefix is the literal first 53 letters from $N_0$ and the D/P
words are those of L5184.

The requirement $z=2^{3q+r}u-5$, $n\equiv0\pmod3$, is exactly

$$ u\equiv(B+5\cdot2^L)2^{-(L+3q+r)}\pmod {3^{a+1}}. $$

The residue is a 3-unit. Take a positive odd representative with
$n=(2^Lz-B)/3^a\ge N_0$. Integrality and the specified endpoint
parity imply the full source-word binary cylinder, which is the joint
cylinder of L5184. In particular $n\equiv N_0\pmod {2^{59}}$.
The ternary congruence then gives the original progression and the same
$m=(3n+11)/4$. Conversely any original of this type gives precisely
these parameters. Arbitrarily large odd representatives exist, so every
$p,q,r$ has positive realizations; this is more than a finite panel.

At the boundary one has

$$
X=2^r3^{2q}u-5,\quad Y=2^{q+r}3^q u+1,
\quad X+5=(3/2)^q(Y-1).
$$

The literal clocks are $L+3q,L-2+2q$; the quotient clocks are
$19+2p+q,13+2p+q$. Since $v_3(X+1)=0$, $X$ is canonical.
The next quotient is the projection of the odd part of the displayed
integer in the following table.

| r | Burst exponent | Integer before stripping its even tail |
| --- | --- | --- |
| 1 | $j=1$ | $3^{2q+1}u-7$ |
| 2 | $j=2+v_2(3^{2q}u-1)$ | $3^j(3^{2q}u-1)/2^{j-2}-1$ |
| 3 | $j=2$ | $3^{2q+2}u-5$ |

These are transported forms, not original-rank descent statements.

## Inverse at the boundary

The state $\pi(X)$ recovers its canonical representative $X$.
Then recover in order

$$
r=v_2(X+5),\quad q=v_3(X+5)/2,\quad
u=\frac{X+5}{2^r3^{2q}},\quad z=2^{3q+r}u-5,
\quad p=v_3(z+61)/7,\quad n=\frac{2^Lz-B}{3^a}.
$$

All quotients must be integers with the stated signs, parities and guards. These filters are
part of the inverse. Thus $n\mapsto\pi(X)$ is injective on the whole
family. Pushforward under this map preserves every $\ell^p$ norm,
including $p=\infty$, for functions supported on the original family.
It excludes mergers at this boundary only, not subsequent unequal-time
mergers or one persistent source's diagonal energy.


## Verification scope

This is an author-recorded proof. The linked evidence checks exact
finite identities and witnesses; no independent review, all-source
coverage or global positive occupation bound is asserted.
