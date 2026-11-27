---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/transport_scope
title: "Scope of exact and normalized affine transport"
desc: "Literal counterexamples separate bounded raw coefficients, normalized bounds, clock lag and output divergence; finite-palette rigidity does not exhaust adaptive paid constructions."
tags: []
sources: []
created: 2026-10-27T15:55:00Z
updated: 2026-10-27T15:55:00Z
---

# Scope of exact and normalized affine transport

***

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/adaptive_transport/_index|adaptive source sketch]]
uses literal ordinary integer pairs. Several broader reductions of
such constructions to bounded exact affine palettes fail. The
following arguments identify their precise scope; none excludes all
paid companions or proves L528.

## A merger remains a possible descent contradiction

If $x+1=2^i3^j w$ with $\gcd(w,6)=1$, then

\[
 m=2^{i+j}w-1>0,\qquad T^{i+j}(m)=T^i(x),\qquad u(m)=w.
\]

This follows directly by taking the indicated odd runs, including the
cases $i=0$ or $j=0$. Therefore the least odd part within a grand
orbit equals the least $\{2,3\}$-rough part of $x+1$ over that
grand orbit. A lexicographic minimum also needs the depth tie-break:
$n=3$ has the smallest possible rough part, one, but the joined
integer $1$ has the same odd part and smaller depth.

A hypothetical minimum imposes restrictions on every joined source.
It does not prevent proving that a cheaper joined source exists from
additional hypotheses: such a construction gives the desired
contradiction. A theorem classifying an operation as a merge needs a
separate price obstruction before it excludes that proof strategy.

Word-completeness is tail invariant. If every word occurs, each $w^N$
occurs for arbitrarily large $N$, forcing occurrences of $w$ beyond
any prescribed finite cutoff. Thus the finite-palette merger theorem
[[theory/g2_divergence/L4520_finite_affine_transport_rigidity/_index|L4520 applies on word-complete tails under its bounded-clock and finite-palette hypotheses]].
It is not a classification of unbounded palettes or a payment theorem.

## When exactness is forced

At adjacent anchors let $y=ax+b$ and $y'=a'x'+b'$, with input
and output words of lengths $\tau,\sigma$ and odd counts $E,F$.
Set $h=\max(\tau,\sigma)$ and write their affine constants as
$c_x,c_y$. Substitution gives

\[
 x\Delta=a'c_x+b'-(3^F/2^\sigma)b-c_y,\qquad
 \Delta=a3^F/2^\sigma-a'3^E/2^\tau.
\]

If both rational slopes have numerator and denominator at most $H$
and both offsets have absolute value at most $M$, the right side has
absolute value at most $(H+2M+1)(3/2)^h$. A nonzero $\Delta$
has absolute value at least $1/(H^2 2^h)$. Hence

\[
 x>(H+2M+1)H^2 3^h
\]

forces $\Delta=0$. This is a sufficient synchronization bound;
unbounded edge lengths may prevent it from applying eventually.

Under exactness the normalized slope
$r=a_jP_x(t_j)/P_y(s_j)$ is constant. It is rational if the
initial slope is rational. If both completions are finite and
$b_j/P_y(s_j)\to0$, then $\kappa_y=r\kappa_x$. This relation
does not construct $m$ or prohibit choosing a new output with a
different leading component. A real analytic slope need not be
rational when the integer output has already been constructed.

Checkability alone does not force exactness. On any actual positive
input take $y_t=x_t$, $a_t=1+1/x_t$, $b_t=-1$. The relation is
literal, its slopes lie in $[1,2]$, and the defect is bounded. Exact
synchronous transport would require $a_{t+1}=a_t$, which fails
when $T(x_t)\ne x_t$. This construction pays no source price; it
refutes only the claimed necessary exactness condition.

## An unbounded normalization loses the needed bounds

For $k\ge3$, let $h=\lfloor\log_2 3^k\rfloor$ and

\[
 a=2^h/3^k,\quad b=-1-a,\quad x=3^k+1,\quad y=2^h-1.
\]

These are positive integer witnesses to $y=ax+b$, with
$1/2<a<1$, $-2<b<-3/2$, and pole gap $b+1-a=-2a\in(-2,-1)$.
The first $h$ output steps are odd. Removing them gives

\[
 T^h(y)=Ax+B,\qquad A=3^{h-k},\quad B=-1-A.
\]

Both $A$ and $|B|$ are unbounded, as is the normalized pole gap.
A bounded original slope strip, offset bound and negative gap do not
survive an unbounded output-prefix normalization. These are finite
ordinary witnesses, not an infinite divergent family of realizers.

A bounded **normalized** offset does give slope restrictions in the
synchronous unit-slope game, but such an assumption cannot be supplied
by the raw bounds just refuted. Likewise sparse sampled anchors with
unbounded input gaps cannot automatically be interpolated into the
finite palette of L4520: pausing output while traversing an omitted
input prefix introduces factors $2^i/3^{A(i)}$, potentially unbounded
in number. A separate interpolation theorem would be needed.

## Sublinear lag is a literal intermediate possibility

During a zero input run of length $\tau$ and an output edge of
length $\sigma$ with $F$ odd steps, exact transport satisfies

\[
 \log_2(a'/a)=F\log_2 3+\tau-\sigma.
\]

Bounded real slopes do not force either almost all initial output
zeros or linear lag. For even $r\ge2$, set

\[
 D=2^{r+1}-3,\quad u=(D+2)/D,\quad
 \ell=\lceil\log_2 3^r\rceil,\quad
 \sigma=r(r+1),\quad\tau=\sigma-\ell,
 \quad a=u2^\ell/3^r,\quad b=1/D.
\]

Choose $x>0$ divisible by $2^\tau$ and satisfying
$2^\ell(D+2)x+3^r\equiv0\pmod{3^rD}$. This is possible by
CRT since $r$ is even and the relevant coefficient is invertible
modulo the odd integer $3^rD$. Then $y=ax+b$ is a positive
integer. The input follows $0^\tau$ and the output follows
$(10^r)^r$. The rational shadow $b$ is fixed by $10^r$ and all
its branch values lie in $(0,1)$. Also $v_2(a)=\ell$, so the
ordinary output agrees with that shadow through all $\sigma$ bits.

In each output block match its first $1+\Delta$ steps to one input
step, choosing $\Delta=1$ if the current slope divided by $u$ is
below $4/3$, and $\Delta=2$ otherwise. Match the other zeros one
for one. The slope changes by $3/2^\Delta$ and remains in
$[u,2u)$; the offset remains in $(0,1)$. At the $r$th block end
the slope divided by $u$ is a power of two in $[1,2)$, hence one,
so the total $\Delta$ is exactly $\ell$. Output advances are
at most three, every input step is anchored, and the total lag is
$\ell=O(\sqrt\tau)$, unbounded and sublinear. The output starts
with a one. This refutes the proposed zero-prefix/linear-lag dichotomy,
not a variant imposing an additional negative pole strip.

## A shrinking normalized slope can hide a periodic output

Conditionally on any divergent ordinary input $x_t$, let $y_t=T^t(1)$.
Its multiplier $P_y(t)$ decays exponentially. Distinctness of the
input values gives

\[
 \kappa_x(t)=x_t/P_x(t)
 \le n\exp(H_t/3)=O_n((t+1)^{1/3}).
\]

Choose an integer $K$ so that
$3^{-K}\sup_t P_y(t)\kappa_x(t)\le1/2$, and put

\[
 A_t=3^{-K}P_y(t)/P_x(t),\qquad B_t=y_t-A_tx_t.
\]

These exact synchronous rational relations satisfy $A_t\in3^{\mathbb Z}$,
$1/2\le B_t\le2$, $A_tx_t\to0$, and $A_t\to0$.
The normalized palette is infinite while the output is the known
cycle through one. Thus bounded normalized offsets and a slope
approaching zero do not exclude the word-complete input alternative.
The negative pole strip is missing: $B_t+1-A_t$ is eventually
positive. The original positive lower slope bound is missing too.

There is a finite check for every binary word of length $L$: choose
its positive representative $n\le2^L$ and $K=L+2$. The estimates
$\kappa_x(t)\le n+(2^t-1)/3$ and $P_y(t)\le3/2$ give the
same bounded-offset inequalities for $0\le t\le L$. Arbitrarily
long survivable words at increasing denominator depth are therefore
not themselves evidence of a divergent companion.

Finally, repeated visits to a finite high-slope layer need not make
that layer word-complete. The abstract graph on $k\ge0$, with
$0$ taking $k$ to $k+1$ and $1$ taking positive $k$ to $k-1$,
has a word-complete path returning to zero infinitely often: prepend
enough zeros to each enumerated word and append ones to return.
The singleton layer at zero is not complete. This is a graph
countermodel, not an affine Collatz counterexample. A successful
return-layer argument must supply additional affine restrictions.

The exact source and reset construction remains outside these failed
reductions. Its missing input is a whole-future feasible certificate
at one paid ordinary source, not a classification of all formal words.
