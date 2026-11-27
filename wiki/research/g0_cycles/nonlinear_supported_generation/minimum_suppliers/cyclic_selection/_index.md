---
name: research/g0_cycles/nonlinear_supported_generation/minimum_suppliers/cyclic_selection
desc: "Actual-source cyclic graphs, a variable-count minimum supplier, and the open ordinary recurrent-dip selector."
tags: []
sources: []
created: 2026-10-29T11:16:16Z
updated: 2026-10-29T11:19:00Z
---

# research/g0_cycles/nonlinear_supported_generation/minimum_suppliers/cyclic_selection

[[research/g0_cycles/nonlinear_supported_generation/minimum_suppliers/_index|..]]

[[research/g0_cycles/nonlinear_supported_generation/minimum_suppliers/cyclic_selection/evidence/_index|evidence/]]: Exact literal witnesses, native chart failures, ten complete phase-graph boxes and finite bridge checks.

[[research/g0_cycles/nonlinear_supported_generation/minimum_suppliers/cyclic_selection/minimum_charts|minimum_charts]]: Initial minimum-chart integrality, exact failures of eventual descent, and an actual-source translated repair.

[[research/g0_cycles/nonlinear_supported_generation/minimum_suppliers/cyclic_selection/run_extensions|run_extensions]]: Literal variable-run extensions, vacuous contracting languages, and corrected finite bridge tests.

***

The target is [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]].
The [[research/g0_cycles/nonlinear_supported_generation/minimum_suppliers/_index|least-minimum sketch]]
fixes one hypothetical nontrivial positive ordinary cycle with globally
least odd minimum $m$. The required supplier is a closed ordinary literal
target with one state below $m$. A transient dip does not suffice.

[[theory/g0_cycles/nonlinear_supported_generation/L12422_variable_count_minimum_supplier/_index|L12422]]
proves such a supplier for an infinite variable-count language. It is
obtained from paths conditioned on a complete cyclic input. The
[minimum-chart tests](minimum_charts.md) exhibit exact failures of simpler
selectors and a translated repair on the whole source. The
[run-extension analysis](run_extensions.md) separates literal coverage
from recurrent descent and records the finite bridge tests.

## The actual-source graph

Let one positive rational source be $x_i=X_i/d$, rotated to its global
minimum at phase zero and parsed into fixed blocks. A vertex is
$(i,H)$, where $i$ is a source block phase. An edge reads only that
phase's actual next block $u$ and requires a literal nonempty word $v$
and the full identity

$$
T_vH=G T_u,\qquad T_a(x)=\frac{3x+1}{2^a}.
$$

It does not demand an outgoing edge for every artificial continuation.
The finite panels use

$$
H(x)=b3^u2^v x+\frac{M}{L},\qquad
L=2^{12}3^2,\quad -2\le u\le2,\quad -12\le v\le4,\quad |M|\le128L.
$$

For each phase, retain exactly the maps for which $dH(X_i/d)$ is a
positive odd integer. Follow its forced native map $Y\mapsto
(3Y+d)/2^{v_2(3Y+d)}$. Accept an edge only when the changes in odd-step
count and total halvings both have absolute value at most 2 and the
resulting map remains in the declared box. Check every edge as an affine
identity, rather than only at its source value.

Strongly connected components determine which vertices return to
themselves. A recurrent dip is a returning vertex at the distinguished
minimum phase with $H(x_0)<x_0$. A closed path automatically uses a
positive number of complete source periods. The graph's slope product
forces equality of both total clocks. These are complete finite boxes,
not completeness assertions outside their stated ranges.

## Controls and a binary witness

The native-five control word is

$$
(1,1,1,1,1,2,1,1,2,1,2,3,2,1,1,1,5).
$$

The native-thirteen source is $11114$. The reconstructed panels give:

| Source, base $b$ | Vertices | Cyclic vertices | Minimum-phase dips | Recurrent dips |
|---|---:|---:|---:|---:|
| Native thirteen, $b=1$, minimum $211/13$ | 6433 | 297 | 614 | 13 |
| Native five, $b=1$, minimum $187/5$ | 6775 | 248 | 1322 | 0 |

The known native-thirteen state $(x+145)/16$ is recurrent. Its literal
target word is $(1,1,1,3,1,1,1,1,1,2,1,2,1,2,5)$, with clocks $(15,24)$
and minimum $131/13$. The translation bound 128 includes its necessary
intermediate states; the smaller bound 64 does not.
The native-five graph result is only a bounded absence. The separate
[[research/g0_cycles/nonlinear_supported_generation/minimum_suppliers/nonlinear_closure|native same-clock minimum certificate]]
has its own all-period scope.

For the positive binary benchmark set

$$
P=1^4 2^4,\qquad Q=1^3 2^6,\qquad W=PQ,\qquad
\min W=q=\frac{325806947}{5077565}>33.
$$

Its source clocks are $(17,27)$. The graph gives:

| Base $b$ | Vertices | Cyclic vertices | Minimum-phase dips | Recurrent dips |
|---|---:|---:|---:|---:|
| 1 | 14277 | 62 | 2218 | 1 |
| 11 | 16489 | 27 | 1658 | 5 |
| 121 | 18671 | 64 | 1106 | 6 |
| 175 | 19002 | 36 | 1020 | 0 |
| 529 | 19921 | 13 | 763 | 0 |

The unit-class path is

$$
H_0=\frac{8x-17}{9}
\xrightarrow{P}H_0
\xrightarrow{Q}H_1=8x-13
\xrightarrow{P}H_2=\frac{16x-67}{3}
\xrightarrow{Q}H_0.
$$

The target starts at $280015219/5077565<q$ and has minimum
$121630339/5077565$. Its primitive odd period is 34, while the source's
primitive odd period is 17. Thus this is actual literal period doubling,
not a target word merely written twice. The
[[research/g0_cycles/nonlinear_supported_generation/minimum_suppliers/cyclic_selection/evidence/_index|exact inputs and checker]]
retain every affine state and the full literal target.

## An all-count consequence and the remaining selector

Put $R_r=P^rQ$. The four identities in
[[theory/g0_cycles/nonlinear_supported_generation/L12422_variable_count_minimum_supplier/_proof|L12422's proof]]
close on every cyclic parse
$R_{r_1}R_1\cdots R_{r_s}R_1$, with arbitrary $r_j\ge1$.
The proof also locates a source global minimum at an $H_0$ boundary;
closure alone would not establish this. The strict inequality
$0<H_0(m)<m$ then supplies the least-minimum consumer.
The positive native word $R_2R_1^{13}$, clocks $(246,390)$ and minimum
above $q$, checks variable counts beyond repetitions of $W$.

**[GAP A]** Arbitrary binary ordinary source words are not covered by this
grammar. **[GAP B]** Words containing an exponent at least 3 have no
universal supplier here. **[GAP C]** A closed recurrent dip must still be
selected for every possible least-minimum ordinary source. These finite
native graphs neither prove nor refute that universal ordinary statement.

By the consumer and vacuity, GAP C's full availability statement is
equivalent to L526. Full Collatz implies it through L526; no converse
to full Collatz or other recognized-problem equivalence is asserted.
The [[../library/lagarias_1990_rational_cycles/_index|published rational-cycle context]]
does not turn a native cycle into the required ordinary source.
The gap has not been independently classified as a strictly weaker keystone.

The next concrete construction is joint selection of affine translations
from the complete source. The [four-map translated repair](minimum_charts.md)
already supplies a recurrent dip on a native input where every fixed
run-chart fails. A useful further test is to vary that path's actual run
blocks and solve for all boundary translations jointly, requiring each
full affine identity and a returning minimum-phase dip. Allowing arbitrary
translations without such a selector would only rename the open problem.

Free closure uses an actual integer source: target phases are both in
$\mathbb Z[1/6]$ and in a closed-word denominator class coprime to 6.
It does not pay target support or original primitive rank. The paid
complete-maximum consumer remains a separate open route.
All results here are author-recorded; no whole-target solution is asserted.
