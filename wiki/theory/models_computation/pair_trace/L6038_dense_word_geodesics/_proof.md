---
name: theory/models_computation/pair_trace/L6038_dense_word_geodesics/_proof
desc: "A discrepancy induction proves all-length low-count tightness, strict return exclusion and the exact higher-count boundary for variable dense words."
tags: []
sources: []
created: 2026-10-27T17:50:00Z
updated: 2026-10-27T17:50:00Z
---

# theory/models_computation/pair_trace/L6038_dense_word_geodesics/_proof

## Conventions and full guards

For a word $w$ in the shortcut positive $3x+1$ branches, write

\[
 F_w(n)=\frac{3^{O}n+C_w}{2^t},\qquad A(w)=\frac{3^O}{2^t}.
\]

Here $t=|w|$, $O=|w|_1$, and $C_w\geq0$ is the affine carry.
An incoming word $v$ of length $M$ and count $P$ is guarded at $x$
when its inverse path lies in $\mathbb Z_3$, equivalently
$2^Mx-C_v\in3^P\mathbb Z_3$. No digits of this guard are discarded.
For integer positive $x$, this guard gives an integer source and the
whole actual parity path: a first incorrect parity would create a
binary denominator that later odd multipliers cannot cancel.
Nonpositive integer states stay nonpositive, so a source reaching
positive $x$ is positive.

## Discrepancy induction

Read zero gaps after odd letters backwards. For a prefix of blocks
$1^d0$, $d\geq2$, the original gaps $e$ belong to $\{0,1\}$
and no two consecutive gaps equal one. The last processed gap, at
the start of the original word, is zero. The candidate gaps $f$ are
arbitrary nonnegative integers. Leading forward zeros of the candidate
are processed after its last odd inverse operation; they can only
increase its length and decrease its clock.

After equal odd inverse counts write the original and candidate states as

\[
 z=2^\delta q+h,\qquad
 \delta=\text{candidate length consumed}-\text{original length consumed}.
\]

Initially $(\delta,h)=(0,0)$; assign previous original gap zero.
One more pair of odd inverse operations gives the exact recurrence

\[
 \delta'=\delta+f-e,\qquad
 h'=\frac{2^{f+1}h+2^{\delta'}-1}{3}.                 \tag{1}
\]

Induct simultaneously on these conditions:

1. $\delta\geq0$ and $h$ is a nonnegative integer.
2. After gap zero, $h\leq5\cdot2^\delta-2$.
3. After gap one, $h\leq7\cdot2^\delta-2$.
4. At $\delta=0$, $h$ is even.

When $\delta'\geq0$, integrality in $\mathbb Z_3$ makes the
integer numerator in (1) divisible by three. Nonnegativity follows.
If $e=0$, the larger previous bound gives, with $D'=2^{\delta'}$,

\[
 h'\leq5D'-\frac{2^{f+2}+1}{3}<5D'-1.
\]

If $e=1$, the previous gap is zero and its sharper bound gives
$h'\leq7D'-(2^{f+2}+1)/3<7D'-1$. Integer values yield the stated
bounds with minus two.

The only possible first negative $\delta'$ has $\delta=0,e=1,f=0$.
The previous gap is zero, so $h\in\{0,2\}$. Formula (1) becomes
$(4h-1)/6$, which is not ternary integral for either value. This
transition is impossible. Finally, $\delta'=0$ allows only

\[
 (\delta,e,f)=(0,0,0),(0,1,1),(1,1,0).
\]

The new values are respectively $2h/3,4h/3,2h/3$, even whenever
integral. This closes the induction.

## Strict return exclusion

Whenever $\delta>0$, (1) makes $h$ odd. Until the two gap sequences
first differ, their state is $(0,0)$. A first difference cannot make
$\delta$ negative, so it makes it positive. At a first subsequent
return to zero, the preceding state has $\delta=1,e=1,f=0$.
Its previous original gap is zero; hence $h$ is odd, at most eight,
and divisible by three. Thus $h=3$.

But a gap-zero transition into $(1,3)$ can only come from $(1,4)$
with $f=0$, or $(0,2)$ with $f=1$. The former violates oddness of
$h$ at positive $\delta$. The latter is a previous nonidentical
return to zero, contrary to the choice of the first return. Therefore
no such return exists. In particular $\delta=0$ always forces the
original gap sequence and $h=0$.

## Counts at most the original count

For $1\leq P\leq O$, let $b$ be the original suffix beginning
at its $P$-th odd letter from the end, of length $s$, and write $w=ab$.
The induction gives $M\geq s$. Every nonempty dense prefix has
clock strictly greater than one: each full block has clock at least
$9/8$, and partial odd runs only increase it. Consequently

\[
 \frac{3^P}{2^M}\leq\frac{3^P}{2^s}
 =\frac{A(w)}{A(a)}\leq A(w).
\]

If $P<O$, then $a$ is nonempty and the last inequality is strict.
For $P=O$, equality forces $M=t$, no leading candidate zeros, and
the same gaps, hence $v=w$. For $P=0$ the clock is at most one;
the empty original has equality only with the empty incoming word.

## Higher counts and word consequences

For $P>O$ stop after $O$ inverse odd operations. The original is at
its initial coordinate $n$ and the last original gap is zero. Therefore

\[
 z=2^\delta n+h,\quad \delta\geq0,\quad
 h=0\ (\delta=0),\quad
 h\text{ odd},\ 1\leq h\leq5\cdot2^\delta-3\ (\delta>0).
\]

The relative clock of this exposed suffix is $2^{-\delta}$.
A strict gain requires the unexposed head at this very $z$ to have
clock greater than $2^\delta$. Not every $h$ in the interval is
claimed reachable; the full recurrence still determines reachability.

Choose block lengths $d_j=3$ at powers of two and $d_j=2$ elsewhere.
The resulting word is not eventually periodic, since its exceptional
block gaps are unbounded. Every prefix is low-count tight, and
$3O_t\geq2t$ implies $A_t^3\geq(9/8)^t$. For each $k$, the
$2^k$ choices of the first $k$ blocks from $\{110,1110\}$,
continued by $110$ forever, give distinct prefixes of length $4k$.
They therefore give at least $2^{\lfloor t/4\rfloor}$ length-$t$
prefixes. Neither statement supplies a positive integer realizing an
infinite prescribed word.

## Controls and verification

Reflection gives the corresponding discrepancy statement for $3x-1$;
it is compatible with that map's $110$ cycle. It proves no convergence.
The constants use denominator three in (1); a five-map conclusion
would require another induction. The word $111100$ has gap two,
and the 39-symbol shortening witness has adjacent gaps one; neither
is covered. This is a complete author argument, without an independent
verification tier.
