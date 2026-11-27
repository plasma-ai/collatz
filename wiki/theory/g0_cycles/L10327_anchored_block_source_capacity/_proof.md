---
name: theory/g0_cycles/L10327_anchored_block_source_capacity/_proof
desc: A global minimum and a two-class capacity cut exclude all anchored block schedules in the stated depth band.
tags: []
sources: []
created: 2026-10-29T15:25:00Z
updated: 2026-10-29T15:25:00Z
---

# theory/g0_cycles/L10327_anchored_block_source_capacity/_proof

***

Put $n=1410123943$. The exact input is
`wiki/theory/g0_cycles/L10323_literal_window_cost/evidence/assets/blocks.json`.
All constant comparisons below are checked by the evidence entry point.
The proof's quantification over block counts and schedules is mathematical,
not a finite enumeration of concatenations.

## The minimum is a block boundary

The first 38 letters of $P$ have least ordinary source $n$ and modulus
$2^{54}$. If the proposed assignment exists at depth $t\ge38$, every
block-boundary value is at least $n$, by nesting of the outgoing classes.

Every homogeneous prefix gain of $P$ is at least one. Its positive
additive terms therefore keep each prefix value above its block input.
The following exponent-one ascent increases the value. Reading $Q$
backwards from its endpoint $n$, every ordinary integer value and every
inverse homogeneous gain are respectively at least $n$ and one.
Consequently, if the actual endpoint is $x\ge n$, every point of the
suffix is at least $x$: its value is its native value plus its inverse
gain times $x-n$. This includes the point immediately after the large
drop. Thus the minimum of the whole cycle is a block boundary.

Some homogeneous record has value below $H$. One elementary proof chooses
a minimum among the cyclic proper prefix gains; every incoming gain there
is less than one. Summing the $K$ incoming positive unit terms gives
$(1-\rho)y<K/3$. Hence the least block boundary $x$ satisfies $x<H$.

## Three low boundaries and two classes

Write the $B_0$ map as $f_0(x)=ax+b$. Exact arithmetic gives

$$
1<a<2,\qquad 2<a^2<3,\qquad 0<b<4.
$$

The $B_1$ map is below $f_0$ on positive inputs: it divides the positive
value at the large drop by one additional power of two, and then follows
the same increasing suffix. The next two boundaries after $x$ are therefore
strictly below

$$
2H+4,\qquad a^2H+b(a+1)<3H+12<4H.
$$

Here $t\ge38$ gives $H>2^{36}$. The first and second boundaries are
also below $4H$. Since $t=\lceil\log_2 H\rceil+1$, every depth-$t$
window modulus is at least $2^{t+1}\ge4H$. A nonempty source set at any
of these three boundaries is thus a singleton.

Both blocks have length 302 and a common prefix of length $143+120=263$.
For $t\le302+263=565$, a window starting at a block boundary depends
only on the block beginning there, even when it crosses the next boundary.
There are at most two such source classes. Among three consecutive low
boundaries two have the same singleton, contradicting injectivity.

There are at least three blocks in the stated domain. With one or two
blocks, any word containing $B_0$ is expanding: the mixed two-block gain
is $a^2/2>1$. The remaining words are $B_1$ and $B_1B_1$; their heights
are at most $2\cdot302/[3(1-a^2/4)]<2^{36}$, inconsistent with $t\ge38$.
This proves the statement, without needing the stronger rank ordering.

## Why the integer offset clearing is not excluded

For a native offset $q>0$, the affine constants and record height become
$qb$ and $H_q=qH$; outgoing residues use $qN(V)$. They are not the
literal-unit constants and source representatives used above.

There is a sharper calibration for the particular L10323 witness. If $q$
is its reduced denominator, its integer clearing is simple and each dip
is at least $qn$. The preceding minimum argument scales by $q$. Its next
two dips are below $3H_q+12q<4H_q$, since the unit height $H>12$.
If $H_q\le2^{564}$, use fixed depth 565. Every native modulus is at least
$2^{566}\ge4H_q$, and there are still only two boundary words. Three
distinct actual integers would again occupy two singleton classes, a
contradiction. Therefore

$$
qH>2^{564},\qquad q>2^{527},
$$

where the last inequality uses the certified unit bound $H<2^{37}$.
The clearing lies beyond the depth band in the theorem. A separate finite
check also rules out every denominator at most $2^{18}$ directly from
the fixed-source enclosure; it is a cross-check, not the proof of the
stronger denominator bound.

The negative-unit controls lack the positive record-height argument.
Multiplier-five controls change the literal block maps. The native
offset-five and offset-59 controls use their own source representatives
and do not have these block words. The trivial unit cycle has neither
the stated period nor the protected excursion. None is excluded.

The same actual boundary value occurs in both incident blocks throughout
the proof. Injectivity is the ordinary integer input: a simple integer
cycle assigns its distinct actual values to the source sets. No independent
edge-moment or density premise supplies this condition.
