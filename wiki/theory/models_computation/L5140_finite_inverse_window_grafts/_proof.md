---
name: theory/models_computation/L5140_finite_inverse_window_grafts/_proof
title: "Exact inverse blocks and their finite bounds"
desc: "Integer divisibility and core-entry valuation budgets bound one- and two-reset inverse constructions."
created: 2026-10-26T11:57:37Z
updated: 2026-10-26T11:57:37Z
---

# Exact inverse blocks and their finite bounds

This is an author-recorded proof of the [claim](_index.md).
Let \(y\ge33\) be odd, with a finite first entry into the core
\(\{1,3,\ldots,31\}\), and let \(E\) be its total valuation to that entry.

## Exact inverse block

For integers \(r\ge0\), \(a\ge2\), put

\[
F_{r,a}(y)=
\frac{2^{r+1}(2^{a-1}y+1)}{3^{r+1}}-1.
\]

This is a positive odd integer exactly when
\(3^{r+1}\mid 2^{a-1}y+1\). Indeed the numerator is coprime to \(2\)
apart from the displayed power, so divisibility is necessary and the
quotient

\[
Q=\frac{2^{a-1}y+1}{3^{r+1}}
\]

is a positive odd integer when divisibility holds. For \(0\le j\le r\),
the resulting orbit is

\[
n_j=3^j2^{r+1-j}Q-1.
\]

For \(j<r\), its valuation is \(1\); at \(j=r\) the next numerator
is \(2^a y\). Thus its exact valuation prefix is
\((1,\ldots,1,a)\), with \(r\) ones, followed by the actual orbit of \(y\).
The divisibility constructs one integer with its future fixed.

## One reset

Suppose \(r\ge1\), \(m=F_{r,a}(y)\ge33\), and every state through
\(T=1+J(Sm)\) is at least \(33\). The initial valuation is \(1\).
All intermediate states before the reset grow, and the reset reaches
\(y\ge33\). Hence the first core entry has total valuation \(r+a+E\).
Writing \(K=1+H(Sm)\), core avoidance is exactly

\[
K<r+a+E.
\]

Since \(Q\) is a positive odd integer,
\(Sm=3\cdot2^rQ-1\ge2^{r+1}\). Therefore
\(K\ge8r+9\), and the integer inequality \(K\le r+a+E-1\) yields

\[
a\ge7r+10-E.
\]

Also

\[
Sm+1=\frac{2^r(2^{a-1}y+1)}{3^r}
\ge2^{a-r-1}.
\]

The last bound follows from \(y\ge1\) and \(3^r\le2^{2r}\).
As \(Sm\ge1\), it follows that \(Sm\ge2^{a-r-2}\), including when
this power has a negative exponent. Consequently
\(K\ge8a-8r-15\), so

\[
7a\le9r+E+14.
\]

Combining the lower and upper bounds on \(a\) gives
\(40r\le8E-56\). This proves

\[
1\le r\le\left\lfloor\frac{E-7}{5}\right\rfloor,\qquad
\max\{2,7r+10-E\}\le a\le
\left\lfloor\frac{9r+E+14}{7}\right\rfloor.
\]

Enumeration of these pairs, followed by divisibility and core-avoidance
checks, covers the entire stated one-reset family.

## Two resets

Suppose \(z=F_{s,b}(y)\ge33\) and \(m=F_{r,a}(z)\ge33\) are integral,
with \(r\ge1\), \(s\ge0\), \(a,b\ge2\), and the same core avoidance.
Put \(L=\log_2 m\). Every state before reaching \(y\) is at least \(33\).
The exact inequality \(100^5<33^5 2^8\) implies

\[
\log_2(3+1/n)<\frac85\qquad(n\ge33).
\]

The inverse formula gives \(v_2(m+1)=r+1\) and \(r<L\).
Summing the logarithmic orbit identity through the first block gives

\[
\log_2 z<L+\frac35r+\frac85-a<\frac85L.
\]

Similarly \(s<\log_2 z\), including \(s=0\). If \(t=r+s+2\) and
\(D=r+a+s+b\) are the total time and valuation of the two blocks, then

\[
t<\frac{13}{5}L+2,\qquad
D<L+\frac85t-\log_2 y
<\frac{129}{25}L+\frac{16}{5}-\log_2 y.
\]

Since \(a(m)=1\), \(Sm>m\). Thus
\(K=1+H(Sm)>8L\), while core avoidance implies \(K<D+E\).
Combining the two inequalities proves

\[
L<\frac{25E+80-25\log_2 y}{71}
<\frac{25E+80}{71}.
\]

For a finite enumeration using integer bounds, take

\[
B_0=\left\lceil\frac{25E+80}{71}\right\rceil,\qquad
B_1=\left\lceil\frac{8B_0}{5}\right\rceil.
\]

Then \(m<2^{B_0}\), \(z<2^{B_1}\), and \(0\le s<B_1\).
The inverse formula also gives \(z+1\ge2^{b-s-2}\), hence
\(z\ge2^{b-s-3}\). Together with \(z<2^{B_1}\) and \(s\le B_1-1\),
this yields \(b\le2B_1+1\).

Enumerate \(0\le s<B_1\), \(2\le b\le2B_1+1\), retaining integral
\(33\le z<2^{B_1}\). Its total valuation to first core entry is
\(E_z=s+b+E\), so the one-reset bounds enumerate every outer graft.
Retain \(m<2^{B_0}\) and check the actual windows. The case \(s=0\)
allows adjacent resets and is included.

## Limits

Both reductions use positive integer quotients and a specified finite tail.
Neither supplies finite tails uniformly. The
[[research/models_computation/coupled_window_refutation/families|complete tests above a fixed finite target set]]
are therefore finite-family conclusions only.
