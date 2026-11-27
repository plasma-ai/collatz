---
name: research/spine_potential/fixed_source_phase_discrepancy/arithmetic_boundaries
desc: "Exact shifted carry and past-future incidence formulas retain the source, while ratio and compressed-carry tests rule out two small-height shortcuts."
tags: []
sources: []
created: 2026-10-27T11:25:00Z
updated: 2026-10-27T11:25:00Z
---

# research/spine_potential/fixed_source_phase_discrepancy/arithmetic_boundaries

***

The following calculations delimit proposed arithmetic implementations of
the [[research/spine_potential/fixed_source_phase_discrepancy/factorial_supplier|open signed supplier]].
They do not exclude every source-dependent estimate.

## The shifted identity is a complete integer encoding

For odd branch $(ax+c)/2$ and even branch $x/2$, put $h=c/(a-2)$ and
$\lambda_u=a^{o_u}/2^u$. Direct substitution proves

$$
x_u+h=\lambda_u\Gamma_u,\qquad
\Gamma_u=m+h+h\sum_{v<u,\ x_v\text{ even}}\lambda_v^{-1}. \tag{1}
$$

The $3x+1$ shift is one. The $5x+1$ shift is $1/3$, not one:
at $m=7$ its first state is 18, with $18+1=19\ne(5/2)(7+1)$.
For $3x-1$ the shift is $-1$, and $\Gamma$ decreases to zero on
the cycle $5,7,10$.

For $3x+1$, any bit sequence satisfying (1), its corresponding updates
of $\lambda,\Gamma$, and positive integer states from one initial
$\Gamma_0=m+1$ is already the actual orbit. The two branches force
$x_{u+1}=(3x_u+1)/2$ or $x_u/2$, and integrality forces the requested
parity. Resetting the source is not a counterexample under those hypotheses.

The relaxed scalar construction $110110\cdots$ from 27 instead has

$$
\lambda_{3j}=(9/8)^j,\quad
x_{3j}=32(9/8)^j-5,\quad
\Gamma_{3j}=32-4(8/9)^j.
$$

Its positive even-step increments $(4/9)(8/9)^j$ sum to four.
It satisfies the formal scalar identity and survives, but first requests
the wrong parity at time 5, state 71; its next formal state is $71/2$.
It refutes an estimate from bounded scalar $\Gamma$ alone. It is not an
integer-orbit counterexample.

## The eventual least-residue range

For an actual orbit, let $R=o_u$ and let $j_0<\cdots<j_{R-1}<u$ be the
odd times. Expanding its affine carry gives

$$
\frac{x_u}{3^R}
=\frac m{2^u}+\sum_{r<R}\frac{2^{j_r-u}}{3^{r+1}}
\le\frac{m+1}{2^R}-\frac1{3^R}. \tag{2}
$$

Indeed $u\ge R$ and $u-j_r\ge R-r$, and the remaining terms sum
geometrically. Once $2^R\ge m+1$, (2) gives $0<x_u<3^R$. In
$2^ux_u=3^Rm+B_u$, the residue therefore identifies the ordinary state:

$$
x_u=[2^{-u}B_u\bmod3^R]. \tag{3}
$$

Every positive integer orbit has infinitely many odd inputs: an eventually
all-even orbit would make a nonzero integer divisible by arbitrarily large
powers of two. Thus (3) eventually applies. It is a congruence and a range
bound, not a polynomial upper bound on $x_u$ in terms of $u$.

## Bounded real size does not remove rational height

For every odd positive $m$, the actual odd-step ratio lies in $(3/2,2]$,
but

$$
\gcd((3m+1)/2,m)=1,
$$

so its reduced denominator is $m$. Bounded real ratios do not give bounded
rational height, even on a single actual branch. The sources $2^q-1$ for
$q=10,20,40,60,120$ are exact tests of this failure.

Compressing the shifted carry to one rational term has a related problem.
For a parity word of length $H$ ending with an even input, set

$$
D_H=\sum_{v<H,\ \text{even letter}}\frac{2^v}{3^{o_v}}.
$$

If the last even input has a strictly larger odd count than every earlier
even input, then $D_H$ has reduced denominator exactly $3^{o_H}$.
Over that common denominator the final numerator term is $2^{H-1}$;
every earlier numerator term is divisible by three. There is no cancellation
of a factor three.

For example take alternating blocks of eight or nine odd letters and one
even letter, with length choice $8+(\operatorname{popcount}(j)\bmod2)$
at block $j\ge0$. Successive even contributions are bounded by a geometric
sequence, giving

$$
0<D_H<\frac{(2/3)^8}{1-2^9/3^8}=\frac{256}{6049}<1.
$$

At 4, 8, 16, 32 and 64 blocks the $(H,o_H)$ pairs are
$(38,34),(76,68),(152,136),(304,272),(608,544)$.
Since $D_H<1$, its logarithmic rational height is exactly $o_H\log3$,
despite bounded real size. Each finite word has a constructed positive
ordinary residue realizer, replayed by the evidence. These realizers are
different sources, not one asserted infinite orbit. Runs of lengths $K$
and $K+1$ give the same denominator obstruction at arbitrarily high odd
densities. Raising numerator and denominator to a common power scales both
heights; it does not create a small moving coefficient.

The failed implementations are bounded-height short-block ratios and
small-height compression of the whole positive carry. A different
Diophantine presentation would have to explain exactly how it avoids this
full denominator and preserves one source. No general obstruction to
higher-dimensional arithmetic methods follows, and no external theorem is
used as a premise here.

## An exact two-place count retains the incoming coefficient

For $0\le u\le H$, let $P_{N,u}(o,x)$ count original sources
$m\in(N,2N]$ with $\sigma(m)>u$, $o_u=o$, $x_u=x$.
Let $F_{o,u,H}(x)$ test the actual future parity against
$3^{o+\text{new odd count}}\ge2^{u+j}$ at every remaining time.
For fixed $o,u$, this test depends only on $x\bmod2^{H-u}$. Exactly,

$$
C_N(H)=\sum_o\sum_x P_{N,u}(o,x)F_{o,u,H}(x). \tag{4}
$$

A coefficient-positive past word $w$ of length $u$, with $P=3^o,Q=2^u$
and carry $B_w$, contributes to $P_{N,u}(o,x)$ exactly

$$
1_{x\equiv Q^{-1}B_w\pmod P}
\,1_{(PN+B_w)/Q<x\le(2PN+B_w)/Q}. \tag{5}
$$

The congruence and the original endpoints reconstruct
$m=(Qx-B_w)/P\in(N,2N]$. Divisibility by $Q$ in the affine formula
identifies the unique parity cylinder of $w$, so no arbitrary endpoint
distribution is inserted. Sum (5) over the positive words to obtain (4).

One cannot drop $o$ in general: 47 and 143 both survive through time 6
and reach 182, with coefficients $243/64$ and $81/64$ respectively.
Their coefficient stopping times are 54 and 7; the next even step survives
for one and kills the other. These sources lie in different dyadic
intervals, so this is not a counterexample restricted to one $I_N$.

Complete word enumeration versus direct integer counting at
$(N,u,H)=(16,6,22),(16,8,55),(64,4,30),(64,8,30),(128,12,55)$
gives counts $2,2,4,4,0$. Formula (4) concerns $C_N$ only; it does not
replace the separately selected original cuts defining $\mu_0$.
Its missing input is an ordered incidence upper bound at fixed source
endpoints, not a large-modulus or singleton impossibility theorem.
