---
name: research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/sum_height
desc: "The conditional sum-height exclusion, its unbounded cancellation gap, bounded diagnostic domains and changed-multiplier controls."
tags: []
sources: []
created: 2026-10-27T02:00:00Z
updated: 2026-10-27T11:57:28Z
---

# research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/sum_height

***

## The supplier and its use of an actual ordinary source

[[theory/g0_cycles/L2341_sum_denominator_height_bound/_index|SH]] asserts that for
$H\ge3$, every primitive positive rational odd $3x+1$ cycle with
actual denominator $\delta>1$ dividing $2^H+1$ and every phase above
one has every exact odd exponent at most $H$. Rational odd means odd
numerator and odd reduced denominator. This assertion is open.

Suppose the target $E_{\min}$ in the [conductor sketch](_index.md) exists.
Its actual sum has

$$z_i=\frac{l_i+B\sigma_i}{B+1}>1,\qquad
2^{\alpha_i}z_{i+1}=3z_i+1.$$

The actual common reduced denominator $\delta$ divides $B+1$. If
$\delta=1$, the sum supplies a positive ordinary cycle above one of
primitive period at most $t<2t$, contradicting the source's globally
least primitive period. Thus $\delta>1$. At least one reversal has
normalized exponent $\alpha_i>H$. The primitive sum cycle, even if its
period properly divides $t$, contains the same exponent. This contradicts
SH. Hence SH would exclude the target at that height.

This conditional argument uses the full sum of the actual ordinary source.
The same $W$, un-oriented $U$, all inverse phases and original rank
remain attached to that source. Sum integrality alone does not reconstruct
such a source. The implication uses no reversal-count estimate or imported
logarithmic-form bound, and proves no strict-strength classification.

## The first analytic bound and the open input

For a primitive sum cycle let $n,b,m,L$ be its period, exponent total,
least phase and largest exponent. Multiplying its equations gives

$$1<q=\frac{2^b}{3^n}=\prod_i\left(1+\frac1{3z_i}\right)
 <\left(\frac43\right)^n.$$

Thus $n\log_2 3<b<2n$. Also $\log q\le n/(3m)$ and
$\log q\ge(q-1)/q$, so

$$m\le\frac{n2^b}{3(2^b-3^n)}.$$

If $L>H$, then $b\ge n+H$, hence $n>H$. These inequalities do not
bound $n$ above. For the positive affine numerator $N$, the precise
remaining arithmetic is

$$\delta=\frac{2^b-3^n}{\gcd(2^b-3^n,N)}>1,\qquad
\delta\mid2^H+1.$$

One must control that *actual* cancellation jointly with $m>1$ and
$L>H$, or use a different argument with these same hypotheses. The
anti-period $2^H=-1\pmod\delta$ alone bounds neither period nor phase
range. No necessity or equivalence with an equidistribution theorem is
established.

For indexing only, define $h_-(\delta)$ as the least positive exponent
with $2^{h_-}=-1\pmod\delta$. All compatible heights are odd multiples
of $h_-$. Cycle denominators are prime to six, so $h_-=1$ cannot occur,
and $h_-=2$ forces $\delta=5$. Thus SH for all $H\ge3$ asks for
$L\le h_-(\delta)$ when $h_-\ge3$, and $L\le6$ for $\delta=5$.
This re-indexes the same unproved bound; it does not supply it.

## Finite tests and their exact consequence

The exact maps $S\mapsto\operatorname{oddpart}(3S+2^H+1)$ are run
from every odd $S\le8(2^H+1)$ for $2\le H\le20$. They reach 275
cycles without an unresolved start. Of these, 21 have actual nontrivial
sum denominator and $S_{\min}>2^H+1$, and 19 of those occur at $H\ge3$.
All 19 satisfy SH. This is a statement about the specified starts, not
every cycle of these maps.

A further exact traversal from every odd $S\le20000000$ at the ten
heights below reaches 76 cycles; 27 have nontrivial actual denominator
and all phases above one. No SH violation or unresolved start occurs.
The traversal checks every arithmetic overflow and path cap, and only
marks trajectories resolved after reaching a cycle or a resolved path.
The [evidence entry point](evidence/_index.md) re-runs these searches;
a saved success log is not used to establish completeness.

These searches also have a bounded-period consequence. For a possible
SH violation with period $n$, consider every integer $b$ with

$$2^b>3^n,\quad n+H\le b<2n,\quad
\gcd(2^b-3^n,2^H+1)>1.$$

The product bound puts its least integral sum at most
$(2^H+1)n2^b/[3(2^b-3^n)]$. This decreases as $b$ increases. The
gcd test is periodic in $b$ with period $2H$, so the least compatible
$b$ is found within one such period; if absent there, it is absent for
all subsequent $b$. When the displayed upper bound is at most 20000000,
the cycle must be reached by the finite seed search. The exact ranges are:

| $H$ | All possible violation periods checked through | First uncovered $(n,b)$ |
| --- | --- | --- |
| 4 | 13605 | $(13606,21565)$ |
| 5 | 6596 | $(6597,10456)$ |
| 6 | 1941 | $(1942,3078)$ |
| 7 | 14270 | $(14271,22619)$ |
| 8 | 12639 | $(12640,20034)$ |
| 9 | 1117 | $(1118,1772)$ |
| 10 | 505 | $(506,802)$ |
| 11 | 9826 | $(9827,15576)$ |
| 12 | 705 | $(706,1119)$ |
| 14 | 146 | $(147,233)$ |

The first uncovered pair is where this particular upper-bound reduction
no longer guarantees inclusion, not a counterexample. No bound on every
primitive period follows. These are diagnostics for a new supplier and
add no height exclusion to the held $E_{\min}$ residual
$H\ge40$, $H\ne43$.

## Controls and scope

The lower endpoint cannot be changed to $H=2$. The exact cycle
$(19/5,31/5,49/5)$ has word $(1,1,3)$ and denominator $5\mid2^2+1$.
A length-17 denominator-5 cycle has minimum $187/5$ and largest exponent
5, compatible with height 6. Thus denominator divisibility and closure
alone do not force a phase at most one.

For the natural multiplier-five analogue, the cycle
$(43/3,109/3,137/3)$ has word $(1,2,4)$, every phase above one and
$3\mid2^3+1$, but its largest exponent exceeds 3. Generic positive
affine closure therefore does not prove SH. The [coarse-guard controls](controls.md)
show independently why the actual denominator cannot be weakened.

The conditional implication and bounded reductions are author-recorded;
SH itself remains open. The next mathematical input is unbounded actual
sum cancellation, not a larger seed cutoff.

## Repetition-aware suppliers

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/_index|The source-transport split]] gives a weaker sufficient demand than excluding every high letter: $\mathrm{SH}_{10}$ in the repeated-sum branch and $\mathrm{SH}_{18}$ in the primitive-sum branch. [[theory/g0_cycles/L2347_ten_high_letter_repeated_sum_exclusion/_index|The ordinary repetition theorem]] excludes the complementary small-high-letter cases with the L328 and L2004 qualifications. Neither supplier is proved, and the original SH statement remains open.


[[theory/g0_cycles/L2349_antiperiodic_repeated_row_packing/_index|Complete signed closure and lattice packing]] give the stronger necessary count $h>2^H$
on every repeated ordinary source, with still larger bounds for more copies.
The proof retains complete odd-parity difference closure and uses no
power-separation premise. This restriction supplies no upper count for the
rational sum family in SH. The primitive-sum branch still needs the
actual-difference-conditioned sum arithmetic.
