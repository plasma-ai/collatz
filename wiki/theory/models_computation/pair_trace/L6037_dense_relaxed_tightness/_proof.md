---
name: theory/models_computation/pair_trace/L6037_dense_relaxed_tightness/_proof
desc: "First-hit weights for the negative 5,7,10 cycle and a prefix-free Haar flow bound all incoming gains on the independent 110 backbone."
tags: []
sources: []
created: 2026-10-27T15:22:09Z
updated: 2026-10-27T15:22:09Z
---

# theory/models_computation/pair_trace/L6037_dense_relaxed_tightness/_proof

All probabilities are on $u\in\mathbb Z_3$ with normalized Haar
measure. The binary letters are fixed independently as $(110)^\infty$.
For a word $v$ with length $M$, odd count $P$ and carry $C_v$, its
incoming source at $\beta_t$ is
$(2^M\beta_t-C_v)/3^P$. The full guard is divisibility by $3^P$ in
$\mathbb Z_3$. This is equivalent to integrality at every intermediate
backward state: after an illegal inverse odd edge a factor of three
in the denominator cannot be removed by any later inverse edge.
No real positivity or integer parity condition is imposed on these
ternary states.

## Side decomposition

The backbone clock $A_t$ is at least one and multiplies by $9/8$
per period. With $r_0=-5,r_1=-7,r_2=-10$,

\[
 \beta_t=r_{t\bmod3}+A_t(b+5+3u).
\]

For any gaining head, remove its longest common chronological suffix
with the original word. A proper original suffix has relative clock
$1/A_s\leq1$ and cannot gain. The remaining head either reaches
$\beta_0$, or first differs at an original step. At every original
even step the input is $2\pmod3$, so the alternate odd predecessor
of its output is illegal. At an original odd step the alternate even
predecessor is $2\beta_t$.

Write $t=3j+p$ with $p=1$ or $2$. Then $O_t=2j+p$ and the side's
negative center is $-14$ or $-20$. Reversing signs turns negative
three-plus paths into paths of

\[
 U(m)=\begin{cases}(3m-1)/2&m\text{ odd},\\m/2&m\text{ even}.
 \end{cases}
\]

Its cycle $\mathcal C=\{5,7,10\}$ is forward invariant. Every
negative integer ancestor of a side center corresponds to a positive
$U$ path first entering this cycle through $14\to7$ or $20\to10$.
It could not have entered the cycle earlier and then left it.
This first-hit convention removes arbitrary repeated circuits.

## A uniform first-hit weight

For $m$ that first hits $\mathcal C$ after $S$ odd and $E_{\rm tot}$
even steps, define $W(m)=2^S4^{-E_{\rm tot}}$. We claim

\[
 W(m)\leq\frac{100}{m^2}. \tag{1}
\]

For $m>10$, an even edge has weight $1/4=(U(m)/m)^2$. At an odd
edge its weight two satisfies $2\leq((3m-1)/(2m))^2$.
Multiply up to the first entrance into $\{1,\ldots,10\}$, which
must occur if the path hits $\mathcal C$. In this finite core only
$5,7,9,10$ reach $\mathcal C$; their values $m^2W(m)$ are
$25,49,81/2,100$. This proves (1). No assertion is needed about
an outside trajectory that never reaches the cycle.

Consider a guarded side path just after $P\leq O_t$ inverse odd
edges and $E$ other inverse even edges, in addition to the initial
side-even edge. The coefficient of $u$ still has a factor three,
so these guards are exactly the integer negative-center guards.
Immediately after an odd edge this center is $-m$ for an odd
noncycle ancestor $m\geq9$. Its first-hit path has $P$ odd and
$E+1$ even steps. Its relative clock $c$ is

\[
 c=\frac12\,2^{j-E}(2/3)^{O_t-P}
 \leq\frac{10}{m}\,2^{-p/2}
       (2\sqrt2/3)^{O_t-P}
 \leq\frac{10}{9\sqrt2}<1. \tag{2}
\]

Here (1) gives $2^{P/2-E}\leq20/m$, and $O_t=2j+p$.
Before the first odd edge and between odd edges, only contractions
occur. Thus a side cannot gain before its $(O_t+1)$-st inverse
odd edge. In particular it must pass through the following boundary.

## Exposure of the full ternary conductor

After $O_t$ inverse odd edges and $E$ other inverse evens, the state is

\[
 -m+2^{E-j+1}(b+5+3u). \tag{3}
\]

Its residue is $r=-m+(-1)^{E-j+1}(b+5)\pmod3$. If $i$ further
inverse evens precede the next odd edge, that edge is legal precisely
when $2^i r=2\pmod3$. Set

\[
 w(r)=\sum_{i\geq0,\ 2^ir=2\ (3)}4^{-i}
 =\begin{cases}16/15&r=2,\\4/15&r=1,\\0&r=0.\end{cases}
\]

After this edge the coefficient of $u$ is $2^{i+E-j+2}$, a ternary
unit, so the state is Haar. Its relative clock is

\[
 c=\frac34\,2^{j-E-i}. \tag{4}
\]

For a continuation from a Haar state with $P$ odd and $Q$ even
edges, the full guard has measure $3^{-P}$. The clock factor is
$3^P/2^{P+Q}$, so guard measure times squared clock factor is

\[
 (3/4)^P(1/4)^Q.
\]

These are the weights of a probability flow on binary words. Words
at their first crossing above clock one are prefix-free. For each
such word, its guard probability is less than $c^2$ times its flow
weight; summing gives a probability at most $c^2$ for any gain.
If $c>1$, the empty continuation is already a gain and the same
upper bound holds. Overlap between guarded cylinders or dependence
between boundary nodes is harmless: only a union bound is used.

An odd noncycle ancestor $m$ has a unique first-hit path. Its endpoint
is either seven, in which case $S=2j+1$, or ten, in which case
$S=2j+2$. Only these phase/count matches contribute. Hence $j$ is
uniquely determined. With $E=E_{\rm tot}-1$, the sum of (4) squared
over the admissible $i$ contributes

\[
 h_b(m)=\frac9{16}4^{j-E}w(r)
       =\frac94\,2^{-p}W(m)w(r)
       \leq\frac{120}{m^2}. \tag{5}
\]

Every gaining side at every original time is covered by this single
sum over $m$. No earlier conductor has been discarded in (3).

## Initial heads, finite sum and infinite tail

For $b=0$, initial inverse evens stay divisible by three, so no
initial odd inverse edge is legal and no initial head gains.
For $b=1$, the first odd edge follows an odd number $i\geq1$ of
inverse evens. Its state is Haar and its clock is $3/2^{i+1}$.
The same flow therefore bounds the initial event by

\[
 \sum_{i\geq1,\ i\ {\rm odd}}\frac9{4^{i+1}}=\frac35. \tag{6}
\]

The [executable evidence](evidence/_index.md) resolves all odd
$m\leq B=10000$ by a first hit of $\mathcal C$ or by a detected
disjoint cycle. An exhausted time limit is an error, not nonmembership.
It finds 1621 noncycle first-hit members, of which 811 have the
required phase/count match. The exact sums in (5) are

\[
 H_0(B)=\frac{5494136277}{21474836480},\qquad
 H_1(B)=\frac{3667781943}{21474836480}.
\]

For even $B$, comparison on intervals of length two gives
$\sum_{m>B,\ m\ {\rm odd}}m^{-2}\leq1/(2(B-1))$.
Thus (5) bounds the omitted tail by $60/(B-1)=20/3333$, whether
or not those omitted integers ever hit the cycle. Including (6),

\[
 \Pr_0(\mathrm{gain})\leq
 \frac{18741452940841}{71575629987840}<\frac{131}{500},
\]

\[
 \Pr_1(\mathrm{gain})\leq
 \frac{55599591938323}{71575629987840}<\frac{777}{1000}.
\]

The finite computation plus (1)--(6) proves the all-time assertion.
A separate direct enumeration solves every full affine guard for
$M\leq16$ and $t\leq12$. Its union measures $523/6561$ and
$2671/6561$ are lower bounds on the full event and provide a
refutation check, not the infinite upper bound.

## Integrality and controls

An independent formal positive real initial coordinate $n$ has
completion $L=n+5$, and shadow $LA_t-x_t$ cycling through $5,7,10$.
Thus even a bounded real shadow does not repair separated coordinates.
However the infinite binary word belongs to the 2-adic integer $-5$.
Any positive integer with prefix $(110)^j$ satisfies

\[
 n\equiv-5\pmod{2^{3j}},\qquad 2^{3j}\leq n+5.
\]

In the class $n=1\pmod3$ the least positive representative is
$n_j=3\cdot8^j-5$ and its endpoint is $3\cdot9^j-5$.
These growing starts are not one fixed positive integer.
The theorem supplies no positive-integer counterexample and does
not rule out a construction exploiting the joint coordinates.

For five-plus the squared-clock weights would be $5/4$ and $1/4$,
whose sum is $3/2$; the probability-flow argument above fails.
The cycle $5,7,10$ of three-minus is used explicitly in (1); its
existence is consistent with this relaxed obstruction and with the
failure of a universal convergence conclusion from these estimates.
