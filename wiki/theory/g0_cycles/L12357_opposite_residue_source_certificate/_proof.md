---
name: theory/g0_cycles/L12357_opposite_residue_source_certificate/_proof
desc: "Opposite valuation-one residues give a nonvanishing paid size certificate, with a finite dyadic repair."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L12357_opposite_residue_source_certificate/_proof

***

## Residue and ordinary contradiction

Since $3\equiv-1\pmod4$, the exact valuation of $3z+c$ is one exactly
when $z\equiv c+2\pmod4$. Otherwise the valuation is at least two and
$z\equiv c\pmod4$. Different indicators therefore imply
$Z-X_k\equiv2\pmod4$: this nonvanishing is supplied by residues, not
assumed for an adaptive form. At actual $c=1$, the strict bound
$|Z-X_k|<2$ is incompatible with that nonzero even integer.

All integrality and size hypotheses concern one complete source.
The canonical paid language is

$$
Z=c+\frac{2(X_i-c)-(X_j-c)}{2^h},\qquad
2^{h+1}\mid2(X_i-c)-(X_j-c),\quad Z>c.
$$

The finite tests further impose $Z\ge\min X_i/2$; that diagnostic floor
is not needed for the contradiction.

## First failure and exact repair

For $h=0$, $Z=2X_i-X_j\equiv X_j\pmod4$, so its indicator is that of
$X_j$. Literal replay of $11222$ at native $c=13$ gives the five stated
phases. Exhaustive comparison of all $i$ and differently colored $j,k$
has minimum absolute difference $30$, attained at $(4,0,3)$. The required
strict upper bound is $26$. Four of the retained presentations have this
same failure, and the other $202$ pass the unscaled test.

The paid division at $(i,j,k,h)=(2,3,1,1)$ gives

$$
Z=13+\frac{2(653-13)-(493-13)}2=413,\qquad Z-X_1=-18.
$$

Its actual valuation is two whereas the source phase has valuation one.
This repairs the first failure without changing the tested cell range.

All $206$ retained presentations pass after this dyadic repair, with roots
selected before repetitions. Five stress fixtures also pass: the retained
$306$-letter word, the seventeen-letter word of native forcing $14303$,
the source of L9075, $11222$, and the nonbinary word $111111324$.
Every one of the $211$ saved certificates is independently reconstructed.
On the long word, $(i,j,k,h)=(206,221,4,8)$ has
$0<(Z-X_4)/c<0.034$, indicators six versus one, and $Z/\min X_i>2.5$.
On the nonbinary word, $(5,6,2,1)$ has difference $142$ at $c=2617$,
with valuations three versus one.

## Exact remaining gap

A uniform theorem must select $i,j,k,h$ from all coupled integer rows and
real sizes of an arbitrary ordinary least source, with both residue
separation and the sub-two bound. This coexistence is unknown. Counting
coefficient tuples as distinct points is invalid: markers may coincide,
and an exact collision has the same valuation indicator. No random or
independent-sample premise is used here.

The nine signed, negative, multiplier-five and unit controls retain integer
spacing and give no false unit certificate. The ordinary binary supplier
and ordinary nonbinary supplier remain separate open obligations. No
strictly weaker keystone standing is claimed.
