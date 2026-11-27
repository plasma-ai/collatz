---
name: theory/models_computation/burst_compression/L11443_single_pivot_support_obstruction/_proof
title: Proof of L11443
desc: "Exact argument and limitations for no single small-order pivot in a strict window."
tags: []
sources: []
created: 2026-10-29T14:33:47Z
updated: 2026-10-29T14:33:47Z
---

# Proof of L11443

***

Let $A(Y)$ be the four-row, seven-column native matrix determined by
the local bits $000001100$ at indices $-7,\ldots,1$, with $c=2$.
For every four-column set $J$, compute $D_J=\det A_J$ exactly.
The retained witness enumerates all $\binom74=35$ sets and gives the
coefficient arrays of every nonzero minor.

Put $C(Y)=Y\prod_{d=1}^8(Y^d-1)$. For each $D_J$, repeatedly divide
by $\gcd(D_J,C)$ until the gcd has degree zero. Every resulting
polynomial has positive degree. This proves precisely the failure of
selecting a minor whose nonmonomial factors are all cyclotomic of
orders at most eight. It does not assert that the surviving factors
are noncyclotomic: larger cyclotomic orders are outside the tested set.

The exact expanded polynomial vector retained for the same matrix has
degree at most 41, satisfies $AT=0$, and evaluates as $9^{41}T(8/9)=r$
with the specified terminal coordinate odd. Its height is
$2^{42.270\ldots}<R_4$. All coordinates and the integer inequality are
checked. Thus combined divided-minor arithmetic repairs this finite
case even though no single proposed pivot exists. The witness refutes
only that pivot-selection simplification, not a bound on the collective
determinantal ideal.
