---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/affine_coverage
title: "Full cylinders, finite closures and the real window"
desc: "Fixed-filter correction scope, prefix substitution, two-context B retimings, the F-square graph and the unresolved global fractional-window implication."
tags: []
sources: []
created: 2026-10-26T22:40:00Z
updated: 2026-10-26T22:40:00Z
---

# Full cylinders, finite closures and the real window

***

## Fixed filters and their actual scope

For two integer paired chains with digits $e,\eta$, put
$p=243$, $q=128$, $r=p/q$. For fixed $F\in\mathbb Z[X]$ and
positive odd $D$, let $h_j=Dw_j-\sum_i F_iv_{j+i}$. Then

$$
qh_{j+1}-ph_j=E_j,
\qquad E_j=D\eta_j-(F(S)e)_j+9F(1)-9D.
$$

The right side is bounded. Solving gives

$$
h_j=r^j\kappa_h+O(1),\qquad
\kappa_h=h_0+\sum_{i\ge0}\frac{E_i}{qr^{i+1}}.
$$

If $\kappa_h=0$, the exact tail formula bounds
$|h_j|\le\sup|E|/115$, so the integral correction has finite range.
Otherwise its magnitude is of leading order $r^j$. In the bounded case
the completed components satisfy
$\kappa_w=F(r)\kappa_v/D$. Given $h$ and its finite input window,
integrality modulo 128 determines the output digit uniquely, if a digit
exists, because $D$ is odd. This is a deterministic finite-state rule
with finite anticipation. It still needs the initial ordinary guard
$D\mid(F(S)v)_0+h_0$; an integral correction path alone does not
pay the odd denominator in an ordinary output.

This dichotomy fixes $D,F$. It does not classify unbounded adaptive
choices of them, non-affine operations or arbitrary profile changes.
Nor is a growing correction's real leading coefficient freely selectable
with an automatically integral output.

## A contraction can be a prefix join

[[theory/g2_divergence/L4516_paired_affine_prefix_substitution/_index|Full-cylinder affine prefix substitution]]
classifies positive rational affine identities on **every** binary
continuation of one paired cylinder. It permits contraction: the sharp
$D=243,F=128$ two-state transducer prepends a bit, with guards
$v_0\equiv167$ or $36\pmod{243}$. It is an ordinary predecessor
where its guard holds. It is not a new unrelated orbit, and its guard
cannot hold at an original least positive H2 seed. The shared evidence
checks all four transitions, every periodic word of lengths 1 through
12 with either initial state, and two guarded positive integer fixtures
with 24 literal paired macros each.

For finitely many fixed-filter transducers with finite state sets, each
fixed-state survivor language is closed. If their union contains a dense
subset of a cylinder, the union contains the cylinder. One member then
has interior there: otherwise successively choose smaller cylinders
avoiding the first, second and each remaining closed set, contradicting
coverage. L4516 applies on that interior. In particular no such dense
formal cover by contracting rules with odd $D<243$ exists.

Actual least-H2 counterexample tapes have not been shown dense in any
paired cylinder. Finite positive completions do not prove that density.
One member's interior also need not contain the unknown counterexample
or classify other members' boundary tapes. Thus this result supplies no
exhaustive dichotomy for all possible source operations.

## Exact two-context varying-slope closure test

Consider states $s=(d_0,d_1)\in\{2,3\}^2$ and edges
$(d_0,d_1)\to(d_1,d_2)$. A candidate map composed with A has
$y=a_sx+b_s$, $0<a_s<13/16$, and one fixed literal output word per
edge. Whole-cylinder integrality is required. The cylinder fixes the
two return words $1^{d_0}0\,1^{d_1}0$, optionally followed by the
two forced bits $11$ of every entire D23 future. Its edge cylinder
fixes three returns and the same optional bits. Output clock increments
may be zero.

On a cycle, unique factorization of two and three makes the differences
between output and input lengths and odd counts integral vertex
coboundaries. With state 22 as base there are integers $u_s,v_s$ with

$$
\frac{a_s}{a_{22}}=\frac{3^{u_s}}{2^{v_s}},\qquad
\ell_{s,t}=d_0+1+v_t-v_s,\qquad o_{s,t}=d_0+u_t-u_s.
$$

Whole-cylinder integrality puts each slope on a finite dyadic grid under
the strict cap. The 22 self-loop has three steps, two odd, and carry
$c\in\{5,7,10\}$, forcing $b_{22}=5a_{22}-c$. Propagating
literal words along a spanning tree determines all remaining offsets.
Checking every other edge, its counts and its cylinder period completes
the finite reduction. Every cycle has positive total clock, so allowing
zero-length individual edges does not affect cofinality.

The evidence enumerates 167626 slope tuples without the extra forced
bits and 1217723 with them, finding 48 and 96 maps respectively.
Every map is exactly $T^{k_s}(B(x))$ state by state. With the two
extra bits the independent choices are

| State | Allowed k |
| --- | --- |
| 22 | 0, 1, 3 |
| 23 | 0, 1, 2, 3 |
| 32 | 0, 1 |
| 33 | 0, 1, 2, 3 |

The smaller model omits $k=3$ at 22 and 23. The Cartesian products
are the exact returned sets; the evidence independently identifies each
affine form and edge length as a B retiming. Every map is positive and
below A on its whole source cylinder, but $a_{22}\ge17/32$, so none
strictly improves B at every state. Exact output-automaton containment
finds no starting context whose whole output language is D23 or A's
phase image. Sixteen of the 96 maps have the B-image language at every
starting state; they give retimings, not a closed new descent.

This is a scoped finite model, not an all-context variable-slope
classification. Larger arithmetic domains, genuinely different state
information and non-affine operations remain outside it. Formal image
membership would also need an ordinary inverse-image congruence.

## The fixed filter's smaller invariant domain

[[theory/g2_divergence/L4517_paired_filter_square_collapse/_index|The simultaneous binary F and F-squared graph]]
has only three recurrent simple cycles. All accepted tapes are eventually
zero, one or periodic 0011, and none has a positive ordinary integer
paired realizer. Hence this particular F has no positive integer
subdomain on which its first two successive literal applications work.
Changing the filter or its domain is not covered by that obstruction.

## The fractional window and its missing converse

For a positive integer paired chain,

$$
v_j=\kappa r^j+9/115-V_j,\qquad
V_j=\sum_{k\ge0}\frac{e_{j+k}}{128r^{k+1}}
\in[0,1/115].
$$

Its initial integer is at least one, so $\kappa>0$; this forces
$\{\kappa r^j\}\in[106/115,107/115]$.
Conversely a positive $\kappa$ satisfying that fractional window at
every index defines positive integers
$N_j=\lfloor\kappa r^j+9/115\rfloor$ and residuals
$V_j\in[0,1/115]$. The induced integer digits obey

$$
e_j=128N_{j+1}-243N_j+9=243V_j-128V_{j+1}
\in\{-1,0,1,2\}.
$$

Adding the requirement that these digits are binary is exactly sufficient
for a positive paired chain. No $\kappa$ satisfying the entire infinite
window with a nonbinary digit has been constructed here. In particular
the formal string $0^6(-1)1^\infty$ is not such a counterexample:
an eventually-one ordinary recurrence would force its eventual integer
state to equal $8/115$, by the same 2-adic periodic-tail calculation as
L4517. Bounded real residuals alone cannot supply ordinary integrality.

There are exact **two-window** nonbinary examples:

| Digit | N_0 | N_1 | V_0 | V_1 | kappa |
| --- | --- | --- | --- | --- | --- |
| -1 | 78 | 148 | 1/10000 | 10243/1280000 | 17922023/230000 |
| 2 | 29 | 55 | 1/120 | 1/5120 | 79847/2760 |

The evidence checks their two fractional windows exactly. It asserts no
infinite extension. A nonzero integer multiple of $128X-243$ has lowest
nonzero coefficient of magnitude at least 243 and highest of magnitude
at least 128. Hence its coefficient norm is at least 371. The crude
coefficientwise window interval then has width at least $371/115>3$,
so that interval alone cannot avoid all integers. This says nothing
about more precise correlated or nonlinear window arguments.

## Consequence for the sketch

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/_index|supplier gap]]
survives these tests. The fixed-filter and full-cylinder mechanisms are
now classified at their stated scopes, the variable-clock two-context
repair only rephases B, and fixed-F invariant closure is empty on ordinary
positive realizers. None makes the unknown counterexample language
dense or excludes adaptive, nonlocal source construction. These are
limitations of specific attempted links, not a refutation of L528.
