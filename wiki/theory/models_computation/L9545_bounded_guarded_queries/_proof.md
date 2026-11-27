---
name: theory/models_computation/L9545_bounded_guarded_queries/_proof
desc: "Monotone alternating intersections with finite coordinate ceilings preserve all guards, signed corrections and the original source interval."
tags: []
sources: []
created: 2026-10-28T05:32:03Z
updated: 2026-10-28T05:32:03Z
---

# theory/models_computation/L9545_bounded_guarded_queries/_proof

Author-recorded proof using L9541's exact guarded graph. Work over
nonnegative integer coordinates; querying sources starting at one gives
the positive survivor floor. Every partial map is strictly increasing on
its domain. Its graph has periods $(Q_w,P_w)$, where
$Q_w=3^{|w|}$ and $P_w=2^{\#A+2\#B}$, with rows
$(r,v)$ satisfying $0\le r<Q_w$, $0\le v<P_w$.

## Coordinate ceilings

Define total monotone functions

$$\widehat F_A(x)=\lfloor2x/3\rfloor,\quad
\widehat F_B(x)=\lfloor(4x+1)/3\rfloor,$$
$$\widehat H_A(y)=\lfloor3y/2\rfloor,\quad
\widehat H_B(y)=\lfloor(3y+1)/4\rfloor.$$

Compose the $\widehat F$ functions in the word's order and the
$\widehat H$ functions in reverse order. If $(a,b)$ is a valid graph
pair, $a\le X$ implies $b\le\widehat F_w(X)$, and $b\le Y$ implies
$a\le\widehat H_w(Y)$. The first assertion is monotonicity and equality
of $\widehat F$ with the native maps at every valid intermediate point.
For one letter the second follows directly by solving its integer
inequality; induction through the actual intermediate points proves it
for a word. In fact, among valid pairs, $b\le Y$ is equivalent to
$a\le\widehat H_w(Y)$: each one-letter threshold is exact and
monotone, and thresholds compose in reverse order.

## Recursive bounded queries

A source query $\operatorname{seek}_s(w,l,h)$ returns the graph pair
with least first coordinate in $[l,h]$, or EMPTY. An image query
$\operatorname{seek}_i$ uses the second coordinate. Single letters are
explicit: $A$ rounds a source upward to a multiple of three, or an image
upward to a multiple of two; $B$ accepts every source and its images
omit precisely the residue two modulo four. The paired coordinate is
then computed exactly.

For $w=UV$, a source query first gets the least $U$ pair $(a,b)$ with
$a\in[l,h]$. Set $H=\widehat F_U(h)$. Ask $V$ for its least source
$c\in[b,H]$, with image $d$. If $c=b$, return $(a,d)$. If $c>b$, ask
$U$ for its least image in $[c,H]$ and repeat. Any EMPTY answer, or a
returned $U$ source above $h$, certifies no composite pair in the interval.
Each strict jump increases the integer intermediate coordinate, which
never exceeds $H$. The process therefore terminates.

No omitted composite pair can precede the returned pair. Initially the
first $U$ source is least. At each step an excluded middle interval either
contains no image of $U$ or no source of $V$. Their intersection has no
valid composite pair. Strict monotonicity transfers this ordering back
to sources and forward to images.

For the dual query, first get the least $V$ pair $(c,d)$ with
$d\in[l,h]$, and set $H=\widehat H_V(h)$. Ask $U$ for its least image
$b\in[c,H]$. If $b=c$, return the paired source and $d$; otherwise ask
$V$ for its least source in $[b,H]$ and repeat. An image above $h$ is
also failure. The same increasing bounded intermediate coordinate proves
termination, and the same intersection argument proves minimality and
the EMPTY answer. Structural induction on the concatenation tree now
proves both queries.

An interval already proved empty may be cached and skipped in later
queries of the same word and coordinate type. Only overlapping or
adjacent empty integer intervals may be merged. Their absolute coordinates
are retained. An execution cap is a third outcome, INCONCLUSIVE; it is
never EMPTY.

## Exact periodic batching

Suppose the children have rows $(r_i,v_i)$ for $U$ and $(a_j,b_j)$ for
$V$. A source $r_i+Q_U t$ reaches $v_i+P_Ut$. It survives $V$ exactly when

$$P_U^{-1}v_i+t\in P_U^{-1}\{a_j\}\pmod{Q_V}.$$

The inverse exists since $P_U$ is a power of two. At a source threshold
$x=Q_Ut+r$, inspect only rows with $r_i\ge r$, in increasing source
order; if none pass, increment $t$ and start at row zero. The phase
condition supplies the true intermediate value and hence the suffix's
paired image. This is an exact successor search.

Dually an image $b_j+P_Vt$ has intermediate predecessor $a_j+Q_Vt$,
and it belongs to the image set of $U$ exactly when

$$Q_V^{-1}a_j+t\in Q_V^{-1}\{v_i\}\pmod{P_U}.$$

Inspect suffix rows in increasing image order and keep the corresponding
source. The inverse exists because $Q_V$ is a power of three. A finite
group tree of phase bitsets can answer these row queries without changing
the condition. Some phase always matches, for example the translated
zero row when the middle coordinate is a common multiple of $P_U$ and
$Q_V$, so the unbounded small-block successor terminates too.

The method need not form the $3^{\#B(UV)}$ composite rows. However its
phase universe has size $Q_V$ or $P_U$ and grows exponentially with the
base word. Neither batching nor termination is a polynomial complexity
theorem. Still less is it a uniform exclusion theorem near source zero.

## Integrality and controls

Every match uses the same actual middle integer and returns the same
original source. Guards and signed corrections are preserved by the graph,
not discarded as independent density conditions. The method can search
other ordered partial maps when their exact graphs and bounds are given;
it proves no boundedness theorem by itself. The native control cycles
remain intact. In particular the coefficient-three autonomous difference
law cannot be silently transferred to $5x+1$.
