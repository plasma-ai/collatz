---
name: research/record_depth_duality/escaping_images/record_clocks/source_certificates/native_arithmetic
desc: "The binary macro has exact integer ceiling conjugacies; equal factors force nonzero integer divisibility, while paired CRT does not provide an independent source budget."
tags: []
sources: []
created: 2026-10-28T17:30:00Z
updated: 2026-10-28T17:30:00Z
---

# research/record_depth_duality/escaping_images/record_clocks/source_certificates/native_arithmetic

***

Use $p=243,q=128,R=115,a=106,r=p/q$. The
[[theory/models_computation/L9567_binary_macro_interface/_index|guarded native macro interface]]
has $\epsilon=0$ for $1110110$ and $\epsilon=1$ for $1101110$:

$$q x'=p x+251+36\epsilon,$$

with native guards $39$ and $91$ modulo $128$. Every block image is
$4\pmod9$, and every continuing anchor starts with two odd inputs,
so is $3\pmod4$. Thus all anchors after the first in an infinite chain
are $31\pmod{36}$. Set

$$g=(x-31)/36,\qquad y=115g+106=(115x+251)/36.$$

Then exactly

$$qg'=pg+106+\epsilon,\qquad qy'=py+115\epsilon.$$

The guards for $g$ are $18$ and $87$ modulo $128$. They give
$g'=\lceil pg/q\rceil$. The guards for $y$ are $0$ and $127$
modulo $128$, giving $y'=\lceil py/q\rceil$ and preserving
$y\equiv106\pmod{115}$. An infinite positive native chain has
$g\ge0$, and $g=0$ satisfies neither next guard. Conversely any infinite
positive $g$ chain gives $x=36g+31>0$ and every native guard. Any positive
$y\equiv106\pmod{115}$ gives $g\ge0$; its sole zero candidate is
$y=106$, which fails the next guard. This proves the infinite exclusion
equivalence with the stated restricted ceiling map, including the initial
finite shift. For finite prefixes the terminal entry lattice must also be
imposed: unrestricted native minima at a fixed depth need not equal the
normalized $g$ minima at that same depth.

## Joint incoming and outgoing cylinders

For an $s$-block prefix of the $g$ recurrence, let its source class be
$r_s\pmod{q^s}$, image $h_s$, and offset $B_s$. All its realizers are

$$g_0=r_s+q^s t,\qquad g_s=h_s+p^s t,\qquad
q^s g_s=p^s g_0+B_s.$$

A fixed $t'$-block future requiring $g_s=u\pmod{q^{t'}}$ gives

$$t=(u-h_s)(p^s)^{-1}\pmod{q^{t'}}.$$

The incoming anchor is already $B_s(q^s)^{-1}\pmod{p^s}$. Intersecting
these two anchor classes has period $p^s q^{t'}$; converting back to the
source gives period $q^{s+t'}$, exactly the complete word's cylinder.
The apparent extra ternary precision is not an independent payment at the
original source. This identity is verified for all $4096$ internal splits
of the nine-block language. A useful joint inequality would need a lower
bound for the location of the actual CRT class inside its allowed real
interval; no such lower bound follows from its period alone.

The retained [[research/record_depth_duality/escaping_images/record_clocks/excursion_charges|deep-past and mixed excursion fixtures]]
also keep the whole original root. The complete $120$ words of length at
most four over $(7,12),(31,53),(389,665)$ and the fixed-word and deep-past
calibrations have their existing rerunnable checks. The stronger floor
$x\ge2^{m-1}$ fails on $((31,53),(7,12),(7,12))$, with $m=122$
and a source of $121$ bits. A weaker uniform joint floor remains open.

## What factor complexity does prove

For one divergent positive shortcut orbit let
$\rho=\limsup_n\log_2 x_n/n\ge0$, and let $P(m)$ count length-$m$
factors of its parity word. Equal factors starting at $i<j$ imply
$2^m\mid x_j-x_i$. Distinctness makes this a nonzero integer. For every
$\delta>0$ there is a constant $c$ with
$\max_{j\le N}x_j\le2^{(\rho+\delta)N+c}$. Hence the factors
at the first $N+1$ positions are distinct whenever
$(\rho+\delta)N+c<m$. It follows that

$$\liminf_{m\to\infty}\frac{P(m)}m\ge\frac1\rho,$$

with infinite lower bound when $\rho=0$. Since $\rho\le\log_2 3-1<1$,
an actual divergent word cannot be Sturmian. Applied directly to equal
macro factors, the same argument gives complexity slope at least
$\log q/\log r$ for an infinite $g$ tape. It gives no upper complexity
bound on that tape, so an exponential formal language is consistent with
the inequality. Any use of this argument to exclude the actual tape still
needs an arithmetic theorem forcing lower complexity.

All divisions in this section occur at one ordinary integer source. The
formal full shift and varying CRT sources do not meet that hypothesis.
