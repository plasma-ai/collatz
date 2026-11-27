---
name: research/spine_potential/fixed_source_phase_discrepancy/six_weight/source_payment/failures
desc: "Coprime scalar atoms and frozen-head countermodels expose exactly the ordered source histories discarded by two insufficient relaxations."
tags: []
sources: []
created: 2026-10-28T06:20:00Z
updated: 2026-10-28T06:20:00Z
---

# research/spine_potential/fixed_source_phase_discrepancy/six_weight/source_payment/failures

The countermodels below refute specified relaxations. They are not
positive-integer Collatz prefixes and do not refute the actual window
conjecture or the full source-compatible matching.

## Scalar parent windows, even with terminal coprimality

A formal atom at time $20$, height $17$ and endpoint $439$ has
$\theta=460324864/129140163$. It is positive and coprime to three.
Its scalar mass passes every parent window, with largest ratio
$$
443656277/903981141<1/2.
$$
Its next two integer steps are $439\to659\to989$, both odd.
At child $(n,h,j)=(22,19,9)$ its ratio is
$$
6312186547/10460353203>1/2.
$$
The preceding height history is formal; no small original source
realizes it here. The
[[research/spine_potential/fixed_source_phase_discrepancy/six_weight/source_payment/evidence/_index|checker]]
verifies all parent windows and both actual subsequent steps.
Thus a terminal integer, the correct two next carries, and a nonzero
ternary residue do not repair scalar propagation.
The stronger
[[theory/models_computation/pair_trace/L7790_six_weight_summary_propagation/_index|full-summary counterexamples]]
also preserve source packing, fixed top layers and short suffix counts.
None retains the full preceding-source slots.

## A frozen head does not constrain an unrestricted new slot

Fix $M\ge1$, keep the source label $m=M+1$ fixed, and for $k\ge1$ define
$$
j=2m3^k,\quad h=2(j+k+1),\quad q=3^h,\quad
n=\lfloor\log_2q\rfloor-j+1,\quad o=h+k,\quad D=2^n.
$$
Then $0\le h\le o\le n$ and $\lceil\log_2(q/D)\rceil=j$.
Indeed $\log_2 3>3/2$ gives $n-h>h/2-j=k+1$.
Let $U=q/D$, $R=jU$, and choose the least integer
$x\ge3^kUm$ that is not divisible by three. Then
$$
x=R/2+\varepsilon,\quad 0\le\varepsilon<2,\quad
b=Dx-3^om\in[0,2D)\cap\mathbb Z,\quad
\theta=Dx/3^o\ge m.
$$
Since $R>12$, the own-window contribution is
$$
6^{o-h}(1-x/R)>6^k/3.
$$
It grows as a fixed positive multiple of $j^\alpha$.
All actual data for sources $1,\ldots,M$ may be kept untouched in this
formal relaxation. A frozen-head moment and the remaining pointwise
condition $\theta\ge m$ therefore do not force a uniform supplier.

This construction preserves a positive integer terminal endpoint,
coprimality to three, an integer nonnegative affine carry and the
coefficient lattice. It does **not** preserve a parity word realizing
that carry from $m$, a coherent orbit through all the horizons, full
word-height multiplicities, or the preceding-source/suffix matching.
The missing input is precisely that ordered history.
The same fixed label $33$ is tested for $k=0,1,2,3$; label $32769$
with $k=1$ gives
$$
(n,h,o,j)=(426644,393232,393233,196614)
$$
and a benefit greater than two. The short generating parameters, not
cached large integers, are the rerunnable witness.

## Why bounded sectors do not give the diagonal

The
[[theory/models_computation/pair_trace/L7793_bounded_scale_time_budget/_index|time budgets]]
bound each finite scale sector, but allow the critical lower profile
along increasing scales. The
[[research/spine_potential/fixed_source_phase_discrepancy/six_weight/source_payment/sector_extension|gluing inequality]]
pays a finite band from an actual finite-source moment; for a fixed head
its unknown-source tail grows with $j$. Neither observation is a
general prohibition on cross-scale arithmetic relations.

The repair left open is the original full
[[research/spine_potential/fixed_source_phase_discrepancy/six_weight/ordered_matching|source-compatible assignment]]
or its explicit source price on the actual slots.
The full-suffix multiplicities and actual preceding heights are not
premises of the countermodels. The
[[theory/models_computation/pair_trace/L7794_six_weight_bounded_scale/_index|certified sector]]
settles the actual small-scale cases, so a sufficient induction for the
whole window theorem needs the head payment only when $j\ge65$.

## Strength is not method exclusion

The
[[theory/models_computation/pair_trace/L7791_six_weight_rate_equivalence/_index|rate theorem]]
identifies uniform $o(j^\alpha)$ with no divergence at L6000.
A constant budget implies an exponential excursion law, but there is
no converse identifying an arbitrary constant budget with S6's $1/2$.
For a fixed finite source set, bounded window sums have the same
conditional strength as boundedness of its orbits.

These statements do not imply that an ordered phase identity cannot
estimate the positive sum. The signed initial and terminal phases are
an exact alternative representation of that sum. Only a specified norm,
cone or propagation rule is ruled out by its counterexample. No general
exhaustion of the ordered arithmetic construction has been proved.
