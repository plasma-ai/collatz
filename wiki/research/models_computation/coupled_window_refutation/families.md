---
name: research/models_computation/coupled_window_refutation/families
title: "Complete fixed-tail inverse-family tests"
desc: "Exact one- and two-reset censuses pass G3 above 1939 specified tails but omit the retained integer counterexamples."
created: 2026-10-26T11:57:37Z
updated: 2026-10-26T11:57:37Z
---

# Complete fixed-tail inverse-family tests

These are finite, author-recorded construction tests.
[[theory/models_computation/L5140_finite_inverse_window_grafts/_index|The inverse-graft cutoff theorem]]
makes the parameter searches complete for the stated tail set.
It supplies no bound on other tails.

Let \(Y\) contain every state at least \(33\) before first core entry on
the actual integer trajectories from the following roots:

| Root | Time to first core entry | Total valuation | Core entry |
| --- | --- | --- | --- |
| \(3711\) | 83 | 139 | 23 |
| \(204447\) | 74 | 130 | 31 |
| \(29298405119\) | 255 | 434 | 31 |
| \(1136939359903\) | 340 | 574 | 31 |
| \(35140604398799008052524135\) | 860 | 1443 | 31 |
| \(52832768957887423\) | 499 | 842 | 23 |

Deduplicating shared tails gives \(1939\) target integers, each with
its own exact total valuation to first core entry. The auxiliary seed
\(27\) contributes none because it already lies in the core.

The one-reset family consists of all integral \(F_{r,a}(y)\ge33\),
\(y\in Y\), \(r\ge1\), \(a\ge2\), whose shifted windows avoid the
core. The two-reset family consists of all integral
\(z=F_{s,b}(y)\ge33\), \(m=F_{r,a}(z)\ge33\), with \(s\ge0\),
\(r\ge1\), \(a,b\ge2\), and the same avoidance for \(m\).
Both enumerate all parameters admitted by the proven finite cutoffs.
The case \(s=0\) includes adjacent resets.

| Family | Distinct core-avoiding starts | Eligible starts \(x>0\) | G3 violations | Eligible starts with any maximizing offset \(u>T\) |
| --- | --- | --- | --- | --- |
| One reset onto \(Y\) | 14025 | 5832 | 0 | 0 |
| Two resets onto \(Y\) | 202505 | 80352 | 0 | 0 |

The counts belong to separate, potentially overlapping families.
The second enumeration considered \(365309\) bounded integral inner
grafts before applying its outer filters.
Every eligible endpoint uses its own complete horizon; both earliest
and latest maximizing offsets are checked. The zero long-offset count
does not come from choosing an earlier member of a tie.

In both families the largest gain divided by \(T\) is \(539/270\),
attained at \(m=52832768957887423\). Its exact profile is

\[
H(m)=444,\quad H(Sm)=449,\quad J(m)=265,\quad T=270,\quad A_T=450,
\]
\[
n_T=12082146563,\quad H(n_T)=267,\quad J(n_T)=167,
\]
\[
x(m)=35,\quad \lambda(m)=595,\quad\lambda(n_T)=504,\quad
\min_{0\le t\le T}n_t=744970331.
\]

Its endpoint maximum has \(u=166\) and local valuation sum \(265\).
Thus the gain is \(539\), which still satisfies G3. A two-reset
representation has \((r,a,s,b,y)=(5,2,1,2,338511520637401747)\).
The largest latest-maximizer ratio \(u/T\) in the two-reset family is
\(228/335\), at \(m=346106756618885394927\).
These are exact finite-family maxima, not bounds on all integers.

## The missed targets

The
[[theory/models_computation/L5142_finite_core_window_counterexample/_index|actual counterexamples]]
do not belong to either family. The first has initial burst/reset
pairs \((1,4)\), \((5,2)\), landing at \(4614767551\) and
\(26282543323\). The second has pairs \((3,2)\), \((1,2)\), landing
at \(26282543323\) and \(29567861239\). All these targets lie outside
\(Y\).

A block with reset valuation at least \(2\) must end at the first
non-one valuation after its initial ones, so these one- and two-reset
decompositions cannot be replaced by other decompositions landing in
\(Y\). The passing panels and the counterexamples are compatible.

The
[[research/models_computation/coupled_window_refutation/evidence/_index|default evidence entry]]
regenerates the tails and both complete panels. A passing family
enumeration supplies no warrant for the universal G3 assertion.
