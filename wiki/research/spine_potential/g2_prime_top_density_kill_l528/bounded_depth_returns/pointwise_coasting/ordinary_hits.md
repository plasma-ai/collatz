---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/ordinary_hits
title: "Ordinary sparse hits, source banks, and full-depth controls"
desc: "Fixed ordinary histories test a finite-source sparse supplier, expose two last-bit palette failures, and separate canonical boundary repairs from noncanonical long resets."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Ordinary sparse hits, source banks, and full-depth controls

***

This is an author-recorded construction attempt within the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/_index|original-source descent sketch]].
Write $x_t=T^t(n)$, $d(z)=v_2(z+1)$, $u(z)=(z+1)/2^{d(z)}$, and
$D(z)=\sup_{h\ge0}(3d(T^h(z))-2h)$. A source is *paid* when its original
$(u,d)$ order is strictly smaller than that of $n$. A minimum through a
finite cut means that no input state through that cut has smaller order;
it does not assert the global minimum of a divergent orbit.

## Sparse supplier and its completed consumer

For $B=\operatorname{bitlength}(n)$, fix the bank

$$
M(n)=\{\lfloor n/2^j\rfloor:1\le j<B\}.
$$

[[theory/g2_divergence/L9336_sparse_source_bank/_index|L9336 proves original payment for every member and the following consumer]].
One fixed finite positive rational palette $P$, one fixed bound $W$, and
unbounded input times with

$$
T^s(m)=a x_t+b,\quad m\in M(n),\quad (a,b)\in P,\qquad
\max_{0\le h\le13\operatorname{bitlength}(T^s(m)+1)}
\bigl(3d(T^{s+h}(m))-2h\bigr)\le W \tag{1}
$$

force one fixed $m$ to be divergent H2 when the input diverges. The finite
maximum is the full future envelope, not a truncated proxy. A pigeonhole
subsequence fixes $m$; positive slopes force its output values to infinity.
This avoids full-time bridge coverage, output-clock ordering between
certificates, and a checkpoint-frequency hypothesis.

**Open supplier.** For every hypothetical divergent H2 minimum, produce
(1) cofinally with one $P,W$ that may depend on $n$ but not on the horizon.
Neither changing among the fixed finite bank's members nor relaxing
coverage to isolated hits permits a growing bank, palette, or depth bound.
The following first tests do not prove that supplier.

## A genuine long reset after both last source bits

Take $n=507$, $m=253$, with original orders $(127,2)$ and $(127,1)$.
Their bit lengths are 9 and 8. The actual orbits satisfy

$$
x_9=724,\quad y_8=728=x_9+4,\qquad
x_{10}=362,\quad y_{55}=122=(x_{10}+4)/3.
$$

The output advance is 47 with 28 odd steps. Its multiplicative defect is

$$
R=\frac{3^{29}}{2^{46}}=
\frac{68630377364883}{70368744177664}\ne1.
$$

Both original binary tails are already zero, the input retains its
original minimum through time 10, and the full envelopes are
$D_x(9)=0$, $D_x(10)=1$, $D_y(8)=0$, $D_y(55)=1$.
Also $D_x(0)=6$. Thus zero source tails and finite forward minimality
do not prohibit depth-certified nonexact resets. The input loses its
original minimum at time 11; this is not an infinite bridge or a
divergent orbit.

One isolated noncanonical certificate for the same pair is

$$
t=9,\quad s=56,\quad y_s=61=\tfrac1{12}x_t+\tfrac23,
\qquad D_x(t)=0,\quad D_y(s)=3.
$$

The coefficient induced by the original half-source identity at these
two clocks is $22876792454961/281474976710656$, not $1/12$.
The distinction is explained in the [canonical carry audit](canonical_carries.md).

## Two palettes generated at the original bit boundary

Prescribe the half-source identity $\phi(z)=(z-1)/2$ and its normalized
row $y_{t-1}=A_t x_t+B_t$. Let $P(n)$ contain its pairs through input
time $B$, its initial pair, and identity. Try pointwise continuation
with any nonnegative output advances and this one fixed palette.

| source $n$ | first failed input cut | scope |
| --- | ---: | --- |
| 507 | 14 | after its original minimum was lost |
| 17948509257119 | 46 | original minimum retained through the failure |
| $8^7-5$ | 22 | original minimum retained through the failure |
| $8^{15}-5$ | 46 | original minimum retained through the failure |
| $8^{31}-5$ | 94 | original minimum retained through the failure |

For the 45-bit source, $P(n)$ has 43 pairs and fails at
$x_{46}=1417914319854923$ after output time 44. Its initial full envelope
is 15. Every failure here searches the complete output future, including
the infinite eventual cycle. Earliest-output selection is complete:
a later feasible choice only removes future options.

The immediate repair fills the coefficient box: take every power-of-three
slope between the smallest and largest normalized prefix slopes, adjoin
$1/2$ and $1$, and allow every offset of magnitude at most the largest
prefix magnitude $H$ (at least $1/2$) on their common denominator grid.
This is still a finite palette. It repairs some finite exits but fails
already for $n=7,m=3$. Its slopes are $\{1/3,1/2,1\}$ and $H=2/3$
on the denominator-six grid. At input time 4 it reaches $x_4=13,y_3=4$.
At time 5, $x_5=20$, while every later output value belongs to
$\{4,2,1\}$; no allowed strip contains any of them. The input retains
its original order $(1,3)$ through time 5 and $D_x(0)=9$.

There is also a failure for $n=8^{31}-5$ at time 101, before its first
smaller input order at 104. Here
$a_{\min}=1/9$, $a_{\max}=22876792454961$,
$H=114383962274804$,
$x_{101}=13412827423017626893194723005$, and the previous output clock
is 99. Filling all missing offsets within the observed bound therefore
does not establish closure after the last original bit. These are
counterexamples to the specified finite-history rules; an eventual
source-dependent theorem for a divergent minimum remains open.

## Switching among fixed proper prefixes

For a precise small-palette test use the 735 pairs

$$
P_{735}=\{(2^i3^j,\ell/12): -2\le i\le2,\ -1\le j\le1,
\ -24\le\ell\le24\}.
$$

Let $\tau$ be the first input time of smaller original order. Search
cuts $B\le t<\tau$ with $D_x(t)\le6$, using complete output futures.

| source | $\tau$ | shallow cuts | any half-source hit | certified bank hits, $D_y\le6$ |
| --- | ---: | ---: | ---: | ---: |
| 507 | 11 | 2 | 2 | 2 |
| 17948509257119 | 75 | 25 | 0 | 0 |
| $8^7-5$ | 26 | 5 | 0 | 5 |
| $8^{15}-5$ | 52 | 7 | 0 | 7 |
| $8^{31}-5$ | 104 | 10 | 0 | 10 |
| $8^{63}-5$ | 223 | 28 | 0 | 28 |
| $8^{127}-5$ | 435 | 39 | 0 | 39 |

The bank repairs every tested power-family cut missed by the half-source.
It does not repair the 45-bit source. Sources 27 and 6171 have smaller
forward order already at time 3, so post-bit hits for them do not test
this minimum restriction.

The bank repair has a simple exact boundary identity. For $N\ge3$ put
$n=8^N-5$ and $m=n\mathbin{\mathrm{div}}2^N=2^{2N}-1$. The input
has initial word $(110)^N$, and $m$ has $2N$ odd steps. Therefore

$$
x_{3N}=9^N-5,\qquad T^{2N}(m)=9^N-1=x_{3N}+4. \tag{2}
$$

This source is paid, has $u(m)=1$, and both original binary tails are
zero at these clocks. It is one hit for each separate fixed pair,
not cofinal hits on one orbit. The pair $(1,4)$ is outside $P_{735}$;
the table uses other prefixes, including $m=2^{2N-1}-1$ with
$y=(x_{3N}+2)/3$ at the boundary.

All 91 selected bank certificates in the table have the canonical
leading coefficient induced by their respective original prefix identity.
Searching every source choice and every palette hit with $D_y\le6$
for a *different* leading coefficient leaves respectively
$2,0,0,0,0,0,0$ certified input cuts. Thus the power-family repair is
not evidence for noncanonical cofinal incidence. All output candidates
in these windows exceed 2; the representation of the eventual cycle
does not omit a later noncanonical visit to 1 or 2.

## The entire original-bit carry palette still fails

For each $m_j=\lfloor n/2^j\rfloor$, put $r_j=n\bmod2^j$ and
prescribe $\phi_j(z)=(z-r_j)/2^j$. Normalize at input time $j$ and
output time zero:

$$
A_j=3^{-O_x(j)},\qquad B_j=m_j-A_jx_j.
$$

Continue each exact coefficient row to input time $B$. Its output time
$B-j$ is also the last-bit boundary of $m_j$. Define $P_{\rm bit}(n)$
to be the union of all those coefficient pairs and $P_{735}$.
This fixes the bank and palette wholly from the original source.

For $n=17948509257119$ there are 44 sources, 1093 distinct values in
their complete output futures, and 1038 pairs in $P_{\rm bit}(n)$.
There is **no hit** at any of the 25 shallow cuts
$46,\ldots,52$, $55,\ldots,66$, $69,\ldots,74$.
The first is $x_{46}=1417914319854923$, still before any smaller
forward source. This refutes the finite-window law for this explicitly
defined carry palette, not every eventual finite palette.

## Output depth cannot be inferred from the boundary identity

The canonical half-source for $n=8^N-5$ instead has
$y_{3N-1}=3^{3N-3}-1$. Take $N=4\ell+1$ with $\ell$ odd. Then
$v_2(y_{3N-1})=4$, and after four even steps

$$
z=(3^{12\ell}-1)/16,\qquad
d(z)=v_2(3^{12\ell}+15)-4. \tag{3}
$$

Since $v_2(3^{12}-1)=4$, the order of $3^{12}$ modulo $2^{k+4}$
is $2^k$. Its powers exhaust the residues congruent to 1 modulo 16.
For each $k\ge1$ there is consequently one $\ell\bmod2^k$ with
$3^{12\ell}\equiv-15\pmod{2^{k+4}}$. This representative is odd,
as both the base and target are 17 modulo 32. Equivalently, successive
lifting changes exactly the next bit. Formula (3) gives
$D_y(3N-1)\ge3k-8$, unbounded across these separate sources.
No uniform input envelope on that entire infinite family is asserted.

Finite full-depth certificates give:

| $N$ | $D_x(3N)$ | $D_y(3N-1)$ for the half-source | $D(x_{3N}+4)$ | first smaller input order |
| ---: | ---: | ---: | ---: | ---: |
| 5 | 10 | 10 | 0 | 17 |
| 261 | 10 | 13 | 0 | 974 |
| 773 | 10 | 16 | 0 | 2973 |
| 1797 | 10 | 19 | 10 | 6724 |
| 3845 | 10 | 22 | 0 | 15407 |

Each input retains its original minimum through $3N$ and has $D_x(0)=6$.
The local finite cutoff proves these full depths without assuming
convergence. The table shows why changing the paid source can repair
a failed output certificate. It does not prove a uniform bound for
every $N$, nor refute a bound depending on one fixed $n$ and its palette.

## Cousin controls and the remaining link

The single-hit identity has cousin versions. For signed three, set
$n=8^N+5$, $m=2^{2N}+1$. Then
$x_{3N}=9^N+5$ and $y_{2N}=9^N+1=x_{3N}-4$; the source is paid in
the native $x-1$ order. Here the input bit length is $3N+1$, so the
displayed cut is one bit before its last-bit boundary. For positive five
and $N$ a multiple of 8, set

$$
n=\frac{7(8^N-1)}{17},\quad m=\frac{4^N-1}{3},\qquad
x_{3N}=\frac{7(25^N-1)}{17},\quad
y_{2N}=\frac{25^N-1}{3}=\frac{17}{21}x_{3N}.
$$

These are integers; the input has word $(110)^N$, and the output has
$2N$ initial odd steps. Its native odd part is 1, strictly below the
input's, and both bit boundaries have passed. Signed cases
$N=3,5,7,15$ and quinary cases $N=8,16,24$ are checked exactly.
Neither identity supplies the cousin full-depth premise. Positive-three
arithmetic enters L9336's cutoff through $27<32$, not through a
general exclusion of post-bit hits.

**Post-mortem and next link.** The finite source bank removes the need
to preselect the half-source and gives exact original payment. Recording
all its coefficients before the last bits vanish still supplies no
closure after that boundary. Canonical sparse recurrence would require
a completion equality; a genuinely noncanonical supplier instead owes
cofinal solutions of the [two-source carry equation](canonical_carries.md).
That return estimate is unknown. It must pass the 45-bit zero-hit test,
permit source switches when output depth fails, and keep one finite
bank, palette, and bound for all horizons.

The [evidence entry point](evidence/_index.md) recomputes these witnesses
from the literal integers and specified palettes. Finite successes or
failures establish neither an ordinary divergent orbit nor L528.
