---
name: research/record_depth_duality/escaping_images/record_clocks/source_certificates/descent_repairs
desc: "Bounded divisor carries and an integer contraction filter preserve exact native arithmetic but do not supply coverage of one arbitrary positive source."
tags: []
sources: []
created: 2026-10-28T17:30:00Z
updated: 2026-10-28T20:30:15Z
---

# research/record_depth_duality/escaping_images/record_clocks/source_certificates/descent_repairs

***

Use $qg'=pg+a+\epsilon$ with $(p,q,a,R)=(243,128,106,115)$,
as in [[research/record_depth_duality/escaping_images/record_clocks/source_certificates/native_arithmetic|the ordinary-source dictionary]]. The aim of a
descent operation is to turn the least hypothetical positive infinite source
into a smaller positive source. An operation's admissible formal domain is
not a coverage theorem for that least source.

## Dividing the completion with bounded integer carries

For an integer $d\ge2$, seek a new chain $w$ with completion $C/d$.
Put $e_j=dw_j-g_j$. The exact bounded-carry equations are

$$qe_{j+1}=pe_j+(d-1)a+d\eta_j-\epsilon_j,\qquad
\frac{a-d(a+1)}R\le e_j\le\frac{a+1-da}R. \tag{1}$$

The bounds follow from $e=f-df_{\rm new}$ and the full shadow intervals.
The ordinary guard $d\mid(g_j+e_j)$ is also necessary. For odd $d$,
the recurrence propagates it from the initial index; for even $d$ every
index must retain it. A carry graph omitting that guard is only a necessary
relaxation. Conversely an infinite bounded carry path with binary output
and the ordinary guard gives the stated completion by telescoping. Its
integer $w_j=(C/d)r^j-f_{{\rm new},j}$ is greater than $-1$ and hence
nonnegative; zero fails both next guards. Thus $w_j>0$, and the negative
upper carry bound gives $w_0<g_0$. Coverage by such operations would prove
exclusion, but is unproved.

The complete finite graph of (1) has no recurrent branching for all
$d=2,\ldots,4096$, $d=q^k-1,q^k,q^k+1$ through $k=3$, and
$d=p^k-1,p^k,p^k+1$ through $k=2$. These are $4104$ divisors and
$129713$ states; every recurrent edge is a self-loop. This tested palette
has no nonperiodic domain even before its ordinary guards are imposed.

A necessary condition for recurrent branching is

$$d\in\{0,1,-1\}\pmod p,\qquad
d\in\{0,1,-1\}\pmod q. \tag{2}$$

Indeed distinct closed walks from one state can be repeated to the same
length. Subtraction gives a nonzero polynomial relation in $p/q$ whose
coefficients belong to $\{0,\pm1,\pm d,\pm(d-1),\pm(d+1)\}$.
After dropping zero end coefficients, reduction modulo $q$ and $p$
forces the first and last coefficients to be divisible by those respective
numbers. Since $d\ge2$, distinct digit pairs have distinct coefficients;
the relation is nonzero. This gives (2).

The further test of every divisor in these nine CRT classes through one
million, with $42664,42666$ added, covers $291$ divisors. None has recurrent
branching. At $d=42666$ there is a two-cycle
$-39454\xrightarrow{(0,0)}-39569\xrightarrow{(1,1)}-39454$.
It is periodic and cannot encode a positive infinite macro source by
[[theory/models_computation/L9567_binary_macro_interface/_index|periodic numerator divisibility]].
These bounded searches do not refute the unrestricted divisor family.
Neither a nonperiodic domain outside the palette nor source coverage is
supplied; increasing the cutoff alone gives no uniform argument.

## Integer polynomial filtering

The [[theory/spine_potential/L1550_integer_filter_completion_descent/_index|integer filter descent]]
uses $v=g+1$, so its normalization $128v'=243v-9+\epsilon$ is exactly
the same native grammar. Take

$$F(X)=-1-X^2+X^4+X^5+X^6+X^7-X^8,\qquad F(1)=1,$$

$$0<F(r)=\frac{804341908383071}{72057594037927936}<1.$$

If $\eta=F(S)\epsilon$ is binary at every index, then $w=F(S)g$
is an integer chain with smaller positive source and completion $F(r)C$.
The shadow and integer-separation argument proves positivity; it does not
show that any given actual tape lies in this filter's domain.

The exact first-domain graph has $36$ recurrent states, with component
sizes $1,1,4,7,7,16$. The $16$-state component branches. Thus the formal
domain has positive entropy. Among polynomials of degree at most eight
with coefficients in $\{-1,0,1\}$, coefficient sum one and $0<F(r)<1$,
the complete finite search returns exactly this polynomial. No exhaustion
of larger-degree or larger-coefficient filters is claimed.

Uniform coverage is false for this operation. The finite native digit prefix
$100000000$ has least positive source $g_0=1771072261576766039$, hence
$x_0=63758601416763577435$. Its filtered candidates are

$$w_0=19769569908359117,\qquad w_1=37531292872900512,$$

$$128w_1-243w_0=105=a-1.$$

The first output digit is $-1$, not binary. This is an actual finite
positive native witness to failed domain coverage, not an infinite source.

No integer correction with the same paid completion repairs this output.
Such a corrected output would differ from $F(S)g$ by $F(S)f-f_{\rm new}$.
Writing $f=a/R+t$ with $0\le t\le1/R$, the positive and negative
coefficient masses of $F$ are four and three, so this difference belongs
to $[-4/R,4/R]$. Its integer value is zero. A different completion would
require a different payment argument.

Enlarging to all native seven-step words with five odd inputs also fails
on the same lattice. Exact composition of the $21$ words gives only offsets
$251$ and $287$ congruent to $251\pmod{36}$, precisely the two original
words. There is no additional same-profile digit to absorb $-1$ or $2$.

Repeated filtering has its separate retained obstruction:
[[theory/g2_divergence/L4517_paired_filter_square_collapse/_index|the exact first-and-second filter domain]]
is eventually constant or periodic $0011$, hence has no positive native
source. The [[theory/spine_potential/L1549_finite_uniform_filter_budget/_index|finite uniform-filter budget]]
also limits strong uniform contraction on its stated independent-block
family. Neither result is a theorem against every adaptive or nonlinear
operation. The unpaid link is an operation with actual-source coverage,
all native guards and a smaller original positive source.

## A rational-palette continuation

A larger arithmetic operation than pure division uses a reduced ratio
$0<u/v<1$ and seeks completion $(u/v)C$. With $e=vw-ug$ its exact
necessary carry system is

$$qe'=pe+(v-u)a+v\eta-u\epsilon,\qquad
\frac{ua-v(a+1)}R\le e\le\frac{u(a+1)-va}R,$$

with the ordinary guard $v\mid(ug+e)$ retained at every index. The
case $u=1$ is the divisor family above. The polynomial filter supplies
one admissible partial domain at its reduced ratio $F(r)$, so the
general rational family already has a tested branching domain. That fact
does not give a union-cover theorem.

If a full guarded output exists, its bounded binary shadow is less than
one, so it is a positive integer chain as above. Moreover
$w_0-g_0=(u/v-1)C+f_0-f_{{\rm new},0}<1/R<1$, hence $w_0\le g_0$.
Equality would force identical deterministic futures and identical positive
completions, contrary to $u/v<1$. Thus it is strictly smaller. The remaining
problem is existence and coverage of such outputs, not their descent once
they have been constructed.

The [[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/palette_failures|exact palette test]] gives a
26-symbol uncovered cylinder for 16143 rational ratios and 73011
ratio/delay pairs. The [[theory/models_computation/L9571_formal_rational_descent_domains/_index|formal-domain theorem]]
shows that every fixed ratio has nowhere-dense domain among
predecessorless formal sources, even after restricting inputs to the
no-triples language. This rules out formal open-cylinder coverage.
It does not show that every actual positive integer avoids the union:
arithmetic selection of the ordinary source remains unproved.

The [[research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/_index|native-compiler construction]] changes the output
grammar and clock. It gives actual smaller comparison orbits and a
conditional fixed-source floor for a family with maximal slope tending
to zero. That family remains open; the one- and two-symbol optima are
both 153/16.

For the $5x+1$ multiplier $3125/128$, this particular $F$ is negative;
the positive ternary contraction does not transfer. The controls' cycles
remain intact. All finite graph, coefficient and native-witness assertions
here are reconstructed by [[research/record_depth_duality/escaping_images/record_clocks/source_certificates/evidence/_index|the exact evidence suite]].
