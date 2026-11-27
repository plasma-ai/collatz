---
name: theory/g2_divergence/L9336_sparse_source_bank/_proof
title: "Sparse source-bank consumer — proof"
desc: "The ternary growth ceiling gives a finite full-depth test; finite pigeonhole extraction fixes one ordinary output, and binary truncation lowers its original order."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Sparse source-bank consumer — proof

***

Use the notation of [[theory/g2_divergence/L9336_sparse_source_bank/_index|L9336]].
All iterates are those of one specified positive integer, and $T$ denotes
the shortcut map, with one division by two on either branch.

## The finite full-depth test

For $X=z+1$, the odd branch multiplies $X$ by $3/2$, and the even branch
sends it to $(X+1)/2\le(3/2)X$. Consequently

$$
T^h(z)+1\le(3/2)^h(z+1),\qquad
3d(T^h(z))-2h\le3\log_2(z+1)-\delta h,
\quad \delta=2-3\log_2(3/2)>0. \tag{1}
$$

The integer inequality $3^{200}<2^{317}$ gives
$\delta>49/200$. Since $600/49<13$ and
$\log_2(z+1)<\operatorname{bitlength}(z+1)$, the right side of (1) is
negative for every $h>J(z)=13\operatorname{bitlength}(z+1)$.
The value at $h=0$ is nonnegative. Thus omitting the whole tail beyond
$J(z)$ cannot change the supremum, and the stated finite maximum equals
$D(z)$. No convergence assumption or search for an eventual cycle is used.

In particular, a certificate at an output point $y_s$ checks
$D_y(s)=D(y_s)$ over its full future. It does not check only the sampled
depth $d(y_s)$ or a fixed externally chosen horizon.

## Extracting one ordinary output

Choose a certified event at each time in an unbounded subset of the
input times. Finiteness of $M$ gives one $m$ used at unbounded times
$t_i\to\infty$. Put $a_* =\min\{a:(a,b)\in P\}>0$ and
$b_* =\min\{b:(a,b)\in P\}$. At these events,

$$
T^{s_i}(m)=a_i x_{t_i}+b_i\ge a_*x_{t_i}+b_*\longrightarrow\infty. \tag{2}
$$

An ordinary deterministic integer orbit with an unbounded subsequence
must tend to infinity: otherwise some finite set is visited infinitely
often, one state repeats, and the entire subsequent orbit is periodic
and bounded, a contradiction. This proves divergence of the fixed $m$.
Also $s_i\to\infty$, since every finite initial portion of that fixed
orbit contains only bounded values. The clocks can therefore be made
strictly increasing by passing to a subsequence; ordering the original
finite certificates was unnecessary.

The first part gives $D_y(s_i)\le W$ for all selected events.
[[theory/g2_divergence/L4506_depth_envelope_h2_transfer/_index|L4506's depth-envelope criterion]]
now proves H2 for this same divergent orbit. Neither a frequency lower
bound nor control of the input intervals between events was used.

## Original payment for proper binary prefixes

Write $n+1=2^d u$ with $u$ odd. Fix $1\le j<\operatorname{bitlength}(n)$
and $m=\lfloor n/2^j\rfloor>0$. If $j\le d$, then

$$
m+1=2^{d-j}u,
$$

so $u(m)=u(n)$ and $d(m)=d(n)-j<d(n)$. If $j>d$, put $k=j-d>0$.
Then

$$
m+1=\left\lceil\frac{u}{2^k}\right\rceil<u.
$$

The strict inequality holds because $m>0$ forces $u\ge3$.
The odd part $u(m)$ is at most $m+1$, so $u(m)<u(n)$. This proves
the lexicographic decrease in both cases, including even $n$.
These sources are the proper most-significant binary prefixes of one
fixed $n$, obtained by discarding its low bits. The bank is finite and
is not enlarged with the horizon.

## Controls and scope

The extraction argument works for other deterministic integer maps when
its genuine full-envelope premise is supplied. The finite cutoff (1)
uses the positive ternary inequality $27<32$. For the positive quinary
map the native coordinate is $3z+1$ and the analogous coefficient is
$3\log_2(5/2)-2>0$, so this argument gives no such cutoff. For the signed
ternary map the native coordinate is $z-1$, and its positive fixed point
$1$ has an infinite odd tail; the same predicate cannot be imported there
unchanged.

The literal floor-prefix payment is also specific to the order from
$n+1$. In the signed native order, $n=9$ has order $(1,3)$ but prefix
$4$ has $(3,0)$. In the quinary native order from $3n+1$, $n=5$ has
order $(1,4)$ but prefix $2$ has $(7,0)$. Neither observation is an
exclusion theorem for those maps.

The infinite conclusion fixes both $n$ and the extracted $m$ throughout.
A family of formal tapes, densities, or ordinary representatives changing
with the horizon does not meet the hypotheses.
