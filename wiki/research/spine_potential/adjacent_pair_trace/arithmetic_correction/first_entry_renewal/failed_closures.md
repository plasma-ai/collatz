---
name: research/spine_potential/adjacent_pair_trace/arithmetic_correction/first_entry_renewal/failed_closures
desc: "Exact failures of fresh-entry, local-potential, Haar-transfer, and geometric closures, with the scope of each counterexample preserved."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# research/spine_potential/adjacent_pair_trace/arithmetic_correction/first_entry_renewal/failed_closures

***

## First-entry geometry and multiplicity

A rising path passes near every large scale: if its first crossing of
\(y\) is an odd step from below \(y\), the crossing is at most
\((3y+1)/2\). Requiring a source to be far from *every* earlier backbone
state therefore tests the wrong condition. Nor does assigning a basin
to a nearby earlier state prove injectivity.

The useful comparison is between the basin's first actual entrance
\(e_s\) and its least positive source \(m_s\). Complete first-entry
censuses through source 200000, for prefixes ending at the first descent
below the start, give:

| Start | Occupied groups, root included | e_s>4m_s | e_s>16m_s | e_s>64m_s |
|---|---:|---:|---:|---:|
| 27 | 43 | 1 | 0 | 0 |
| 703 | 59 | 3 | 0 | 0 |
| 77671 | 5 | 0 | 0 | 0 |
| 255 | 11 | 1 | 0 | 0 |
| 4095 | 24 | 2 | 1 | 1 |
| 65535 | 10 | 2 | 1 | 1 |

The source 159 first enters the 27 prefix at time 41, value 911;
1819 first enters the 4095 prefix at time 14, value 132860; and
32767 first enters the 65535 prefix at time 18, value 10761680.
Assigning each basin to the first prefix state in \([m_s,3m_s/2]\),
when present, has multiplicity 6, 7, and 5 for starts 27, 703, and 4095.
An injective occupancy estimate must retain that missing multiplicity.
The examples are finite and are not minimum-completion divergent orbits.

There is a valid necessary count: along a distinct backbone,
\(\#\{s:m_s\leq Y,\ e_s\leq CY\}\leq4(2CY)^{39/40}\)
for fixed \(C>0\), by counting the distinct entrance states with L6000.
A hypothetical lower count of order \(Y^{999/1000}\) would therefore
need many entrances above every fixed multiple of \(Y\). No such lower
count is supplied. Summability of an upper bound does not logically rule
out a separately proved divergent lower bound; the missing input is that
lower bound, not a contradiction between the words 'sum' and 'source'.

## Dual potentials and discount

For the inverse operator
\((Pf)(x)=f(2x)/2+(3/2)\mathbf1_{x=2\ (3)}f((2x-1)/3)\), a finite
nonnegative supersolution \(\Phi\geq1/x+P\Phi\) would dominate the
harmonic Green sum. If also \(\Phi(x)=o(x)\) on noncyclic endpoints,
L7550's positive boundary would contradict divergence.

[[theory/models_computation/pair_trace/L7553_sublinear_profile_obstructions/_index|L7553 refutes two particular suppliers]]:
positive finite ternary profiles \(x^\theta\phi(x\bmod3^k)\),
\(\theta<1\), fail on explicit odd edges ending at powers of two;
\((x+1)^\theta(3/2)^{(1-\theta)v_3(x+1)}\) fails on the actual word
110, also in a noncyclic power-of-two subfamily. These do not refute an
arbitrary nonlocal potential. The broader reset issue is consistent with
[[theory/models_computation/L5115_valuation_corrected_flow_obstruction/_index|L5115's failure of a valuation correction to pay all resets]]
and
[[theory/models_computation/L5130_no_finite_power_transport_cone/_index|L5130's obstruction to finite power transport cones]];
neither is used as a blanket prohibition.

Fixed discount is unconditionally sublinear but loses its exponent near
one. For \(0<q<1\), set \(\eta=-\log q/\log(3/2)\), assuming
\(0<\eta<1\). Since \(T(y)+1\leq(3/2)(y+1)\), a length-\(m\)
path \(y\to x\) with \(y\leq x\) gives
\(q^m\leq((y+1)/(x+1))^\eta\). Positive carry and the remaining
source tail give

\[
G_q(x)/x\leq2^\eta\zeta(2-\eta)(x+1)^{-\eta}+1/x.
\]

For smaller \(q\), comparison with a larger discount gives an exponent
in \((0,1)\). This estimate does not control the layer
\(q=e^{-1/N}\). A genuinely sufficient replacement would be
\(G_q(x)\leq C(1-q)^{-a}x^{1-\delta}\), uniformly near one, with
\(\delta>(39/40)a\). At record heights, the factor would be
\(O(X^{(39/40)a-\delta})\), contradicting L7550's Abel limit. That
uniform bound is open, not a consequence of the fixed-discount estimate.

## Moment horizons, pairs, and interval transfer

A finite test with \(M=O(\log X)\) does not reach all record times.
Indeed a source reaching \(x\geq X/2\) at depth \(M\) satisfies
\(y+1\geq(X/2+1)/(3/2)^M\). For example at
\(M\leq\log_2X+O(1)\) this forces \(y\) to grow like a positive
power of \(X\). Such a screen eventually omits every fixed original
source, precisely the atoms a no-divergence consumer must retain.

The square identity is critical over complete ternary periods, but the
scalar pair bound \(C_M(a,b)\leq1\) is false already at
\(C_1(3,2)=C_1(9,5)=2\). A supremum over all pairs is unbounded:
\(C_M(3^k,3^k-1)=S_M(-1)\geq(3/2)^M\) for \(k\geq M\).
The focal assertion \(C_M(3,1)=O(1)\) remains open here.
Cauchy--Schwarz gives only
\(C_M(3,1)^2\leq(3/4)E_ME_{M-1}\), which closes geometrically,
not linearly in \(M\).

For an exact word pair \(w,v\), compatible endpoint classes meet in one
class modulo \(3^{\max(p_w,p_v)}\). Its count on an integer interval
\(I\) is \(|I|/3^{\max(p_w,p_v)}+\Delta_{w,v}(I)\), with
\(|\Delta|<1\). Therefore

\[
\sum_{x\in I}S_M(x)^2=|I|E_M+
4^{-M}\sum_{w,v\text{ compatible}3^{p_w+p_v}\Delta_{w,v}(I).
\]

The naive absolute error is at most \(4^M\), unusable at polynomial
record times. Equidistribution without a bound for this weighted error
assumes the missing input. Removing small sources discards its original
atom. The exact moving-lattice recursion in
[[theory/models_computation/pair_trace/L7551_coupled_square_transport/_index|L7551 preserves this boundary rather than bounding it]].
The all-odd singleton family \(x=3^k-1\), source \(2^k-1\), and its
partner show why a successful guard cannot cost one third of a point;
their pair mass divided by \(x\) is only of order \((3/4)^k\), so
this family does not refute the proposed moment bound.

## Geometric and aggregate repairs

The real/ternary rectangles in L7551 have individual measure \(2^{-M}\)
and total mass one. Disjoint tiling is false at depth four: words 1100
and 0001 overlap in measure \(1/48\), realized by sources 19 and 56
at noncyclic endpoint 11. Aggregate product area alone gives no bound
for sampling the positive integer diagonal. A required integer-sampling
inequality is unknown.

The trace in
[[theory/models_computation/pair_trace/L7552_normalized_source_trace/_index|L7552 keeps the actual positive-carry loss]].
Its strict loss is not coercive: the affine ray \(2y+1\) has positive
carry, strict loss, and a positive surviving trace. Uniform operator
contraction is also false, but its witness changes the source with time.
Neither fact refutes strong decay from the fixed measure \(1/y^2\).
The latter is exactly the no-divergence-equivalent open link.

## Controls

The minus-sign cycle destroys the positive inverse-clock attainment and
trace domination used here; its complete ternary-period moments can still
agree with those of the plus-sign map. The five-multiplier finite all-odd
family refutes the unweighted quantitative moment bound and its square
operator has diagonal coefficient \(3/2\), rather than 1. Neither
argument presumes a divergent five-multiplier orbit. Acyclic doubling
and affine rays refute a generic graph argument from disjointness,
positive source terms, or strict positive carry. The final supplier must
use the actual positive-integer arithmetic, beyond those properties.
