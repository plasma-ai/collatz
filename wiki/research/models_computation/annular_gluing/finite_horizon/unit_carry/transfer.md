---
name: research/models_computation/annular_gluing/finite_horizon/unit_carry/transfer
title: "Why word rarity does not count the original integer"
desc: "Exact occupied cylinders and a scaled positive integer cycle refute two proposed transfers; the absolute unit carry removes only the second control."
tags: []
sources: []
created: 2026-10-26T15:00:00Z
updated: 2026-10-26T15:00:00Z
---

# Why word rarity does not count the original integer

***

The [[theory/models_computation/annular_gluing/L5012_two_window_information_bound/_index|two-window cost bound]]
assigns small independent geometric weight to possible failing word
types. For a source annulus \([2^k,2^{k+1})\), its coarse necessary
inequalities permit at most

\[
M(k)=27(16k+27)\left\lceil\frac{848k+1376}{5}\right\rceil^2
\]

types. Indeed \(16k+1\le A\le16k+27\), \(1\le T\le16k+27\),
and \(1\le u\le B<(848k+1376)/5\). The last bound follows by
using \(T\le A\), \(A\le16K+11\) and \(K<k+1\) in the
endpoint budget. The union has word weight at most
\(M(k)2^{43/10-(7/5)k}\). This is not its positive-integer count.

## A single occupied cylinder

A word of length \(L\), valuation \(A\) and carry \(C\) has the
unique odd residue \((2^A-C)3^{-L}\bmod2^{A+1}\). All preceding
congruences are nested in this one. In the following actual integer
prefixes, that least residue is exactly the original source:

| Source | Prefix length | Valuation | Annulus index | Actual occupancy | Odd Haar prediction |
| --- | --- | --- | --- | --- | --- |
| 16408062403 | 320 | 510 | 33 | 1 | \(2^{-478}\) |
| 10383226991 | 318 | 511 | 33 | 1 | \(2^{-479}\) |
| 36211143151 | 383 | 616 | 35 | 1 | \(2^{-582}\) |

The prediction multiplies the annulus's \(2^{k-1}\) odd integers by
the conditional odd cylinder weight \(2^{-A}\). It is false as a
pointwise occupancy bound. These examples do not refute an aggregate
bound for the narrower, currently unknown integer \(P_{16}\) failure
class. They prevent treating compatible records as independent samples.

## Small relative carry with actual integer cycles

The positive rational \(3x+1\) cycle with word forty 1s followed by 25
has common reduced denominator \(d=420491770248316829\). Multiply all
its states by \(b=d(2^{100}+1)\). The resulting positive odd integers
form an actual period-41 cycle of \(n\mapsto\operatorname{oddpart}(3n+b)\),
with unchanged valuations. Every state satisfies \(n/b>33\), so
\(\log_2(3+b/n)<8/5\).

One failing coefficient-sixteen window starts at

\[
\begin{aligned}
b&=533036644946309562330009981257877441203352389533,\\
m&=354611840058177618143425469239471477128671988267107.
\end{aligned}
\]

Here \(k=167\), \(T=1713\), \(A=2697\), \(u=1882\),
\(B=2986\), \(10X=99\), and \(\mu_T-\mu_0=5997>3T\).
No future rank in the shifted window is smaller than the original one.
Nevertheless the word-weight bound times the number of odd integers in
the annulus is less than 1: the exact check is
\(M(167)^{10}<2^{4\cdot167-33}\).

Thus a transfer uniform in the additive constant, using only the listed
scale-covariant growth, joint-word, positivity and integrality data, is
false. This is a control for a proposed argument, not a counterexample
to \(3x+1\).

## The absolute unit repair and its limit

For the literal map, no rank drop gives
\(n_t\ge\ell=\lfloor m^{5/77}\rfloor\) and
\(E_T<T/(2\ell)\). For the scaled control above, \(\ell=1916\)
and \(b\ell>m\); even its first relative carry violates the new
per-step bound. The repair therefore supplies genuinely different
arithmetic information.

The [[theory/models_computation/annular_gluing/L5013_periodic_height_coverage/_index|compact literal-unit rational witness]]
still passes the small-carry hypotheses and defeats the proposed
primitive-period and real-interval certificates. Exact modular inversion
excludes that individual word from the integer annulus. The remaining
uniform estimate cannot be replaced by either of the transfers refuted
above.

These are author-recorded exact controls. The
[evidence entry point](evidence/main.py) reconstructs the cycles,
prefixes, residues and integer comparisons without cached results.
