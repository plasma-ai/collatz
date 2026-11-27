---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/source_quotient/selection
title: "Classifying the short line or pricing adaptive odd companions"
desc: "The quotient-area estimate is uniform; its line arithmetic and the cofinal adaptive packet price remain open."
tags: []
sources: []
created: 2026-10-28T15:00:00Z
updated: 2026-10-28T18:52:15Z
---

# Classifying the short line or pricing adaptive odd companions

***

Use the full support $0,\ldots,2n$, $M=18n$, and $R_n=9^{n^2+1}2^{16n^2}$
from [[theory/models_computation/burst_compression/L4493_source_quotient_interface/_index|L4493]].
No assertion about six directions on a smaller terminal support is needed.
The exact integral quotient removes the pair-zero space before measuring
a necessary source image. It avoids inflating a head or tail excess by
adding a cheap pair-zero component.

## The held reduction and the open arithmetic

Let $K$ be a saturated integer kernel basis, $G=KK^t$,
$g_A=\gcd_j A(K_j)$, $g_B=\gcd_j B(K_j)$, and let $I$ have rows
$(A(K_j)/g_A,B(K_j)/g_B)$. Set
$S=(I^tG^{-1}I)^{-1}$, $\alpha=v_3(g_A)$, $\beta=v_3(g_B)$,
$T=\beta-\alpha$. The image lattice has HNF $((1,h),(0,c))$;
the necessary source lattice is $J_3$ with basis
$((3^T,3^Th),(0,c))$. All primes in both gcds are retained.

[[theory/models_computation/burst_compression/L4494_source_quotient_area/_index|The area theorem]]
proves $T\ge(16n)^2+64n+2C_{16n}-\lfloor8n^2/3\rfloor$ and
$\operatorname{area}_S(J_3)>(2n+1)R_n^2$ uniformly.
It does not imply that the first minimum exceeds that budget. Exact Gauss
reduction either proves this stronger finite inequality or identifies the
only line that can contain a paid source image. The actual slope on that
line includes $g_A/g_B$.

The open sufficient condition L4497 asks that, for each fixed word,
cofinally many orders have no paid candidate line or have a line whose
slope is not an integer at least 129. The weaker condition that no fixed
integer $w\ge129$ equals every sufficiently late short-line slope also
suffices, by [[theory/models_computation/burst_compression/L4495_quotient_line_consumer/_index|L4495]].
These conditions are not known equivalent to each other or to restricted
source exclusion. No strictly-weaker keystone classification is claimed.

The retained direct computations recompute the full saturated kernel
and exact quotient for Thue-Morse, the repeated word $1010010101$, and
one fixed seeded binary word, at $n=6,12,24,36$. All twelve have their
necessary first minimum above the budget. At Thue-Morse $n=36$,
$T=334656$, and the projected norm exceeds $2^{228873}$ while $R_n$
has bit length 24848. The ordinary unconstrained quotient has a very
small first minimum, so the three-adic restriction is substantive.
These finite facts prove no cofinal inequality. A full-kernel determinant
mean cannot settle the issue: many short directions may lie entirely
in the pair-zero space.

## Actual prefix changes and a false relaxation

Fix the bits from $L=16n$ onward and the weight $C_L$. Changing the
earlier bits leaves the local lattice and pair-zero space unchanged, but
changes the pair map by

$$P_{\rm new}(z)=P_{\rm old}(z)+\delta Q(z),\qquad
\delta=F_{{\rm new},\le L}(z)-F_{{\rm old},\le L}(z).$$

The image and metric must be transported by this same rational shear.
Holding one fixed while changing the other would give a different norm
problem. For each of $n=3,6$, all 51 retained actual prefixes (the original,
both ordered weight extremes and 48 deterministic shuffles) pass both
the necessary minimum test and the exact three-integral minimum test.
Respectively 10 and 16 of these require the second Gauss vector in the
exact minimum procedure.

A rational replacement satisfying only the real prefix range and the
original power-of-three denominator is insufficient. The retained
$n=6$ fixture has a primitive 477-bit vector inside the 694-bit budget.
Its original pair ratio has valuation $-9491$. A shift with denominator
$3^{9491}$ and $v_2(\delta)=9$ makes the ratio a three-adic unit, while
the new prefix scalar lies inside the exact real range of weight-48,
length-96 binary prefixes. Every shifted pair column remains integral
after the same $3^E$ clearing, and its complete archimedean bound remains
$5\cdot3^E$. Thus the uniform first-minimum assertion is false on this
explicitly relaxed domain.

The scalar is **not** a binary prefix: greedy two-adic reconstruction
fails at the second digit, with valuation 9 outside its allowed digit
class. This is not a counterexample to L4497 or to an actual source.
Moreover the line-or-gap repair succeeds on the same relaxed fixture.
The first line has rational slope strictly between one and two, while
the perpendicular second-direction norm exceeds the whole paid budget.
It therefore contains no permitted ordinary source. The exact rational
shift, integer vector and source line are retained in the evidence.

## Direct spaced columns and their complete price

The even-column cofactor construction in L4494 uniformly has negative
three-adic ratio and a unique two-adic first-tail minimum. Its vector may
nevertheless be too large. The retained primitive even-column relations
check the entire pair gcd, not merely the coefficient budget.

| Word | Order | Vector bit length | Budget bit length | Primitive margin interval |
| --- | ---: | ---: | ---: | --- |
| Thue-Morse | 24 | 13293 | 11046 | $(2623,2624]$ |
| Period ten | 24 | 11354 | 11046 | $(4605,4606]$ |
| Seeded binary word | 24 | 17041 | 11046 | $(-1100,-1099]$ |
| Thue-Morse | 36 | 42066 | 24848 | $(-6936,-6935]$ |
| Period ten | 36 | 35425 | 24848 | $(-257,-256]$ |
| Seeded binary word | 36 | 54436 | 24848 | $(-19294,-19293]$ |

Here the margin is exact first-tail precision minus the logarithm of
the fully primitive pair height. At orders 3, 6 and 12 all three words
also pass the coefficient budget. The negative intervals refute an
automatic all-order price, not cofinal existence of a useful order.

The tested repair adds odd columns within the original support, then
saturates the selected kernel jointly. All denominators, guard and
budget remain $E,V,R_n$.

| Word and order | Odd columns added | Joint basis bit lengths | Paid pair rank |
| --- | --- | --- | ---: |
| Seeded word, 24 | 25 | 9139, 9142 | 2 |
| Thue-Morse, 36 | 37 | 23440, 23444 | 2 |
| Seeded word, 36 | 37 | 28706, 28706 | 0 |
| Seeded word, 36 | 1, 37 | 20619, 20619, 20621 | 2 |

The failed one-companion case is retained beside its two-companion repair.
All displayed nonzero pairs have negative three-adic ratio. These are
ordinary integer kernels with exact saturation and actual pair ranks;
polynomial independence or a modular rank is not substituted for either.
An adaptive odd-column rule with a proved cofinal price remains open.

## Whole-target sketch and post-mortem

The positive-burst identity and full finite-place product are held, as
are their exceptional-subspace consumers. The original grouping supplier
L4466 is open. L4496 makes GE motifs a precise obstruction to invoking
that supplier for free on a hypothetical positive source of those motifs.
The arithmetic alternative still needs all of the following:

1. **Open:** extract no-33 or another handled class from one actual
   divergent H2 original. GE motifs can include consecutive depth-three
   bursts and are not already in that class.
2. **Held:** L4467 represents guarded no-33 schedules by an exact series.
   **Open:** exclude arbitrary schedules $m_j\ge1$, including bounded
   aperiodic schedules. A growing binary ramp is only a subfamily.
3. **Held:** for binary ramps, one paid nonzero pair exists, all paid
   source candidates have at most one quotient line, and the line-or-gap
   consumer retains the complete original price.
4. **Open:** classify that line cofinally using actual binary prefix
   arithmetic, or prove a cofinal price for the adaptive odd packet.
5. **Open:** the separate [GE source target](ge_bin.md) needs a bounded-exponent supplier; the ramp's quadratic saving does not supply it.

The area and shape questions are now separated. The false rational-prefix
relaxation shows exactly which early-bit arithmetic a line classifier must
retain. The packet tests show a concrete way to obtain source-avoiding paid
directions after the canonical line becomes too large. The next attempt
can compare these two constructions on the same original prefix, rather
than assume a short full basis or discard the current price failures.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/integral_graphs/_index|The integral-graph alternative]] prices a full free frame or one specified odd terminal input uniformly. Its cofinal terminating-input supply remains open; it does not establish the quotient-line classifier or the whole L528 implication.
