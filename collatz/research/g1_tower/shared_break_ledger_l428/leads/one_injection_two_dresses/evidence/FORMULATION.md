---
name: research/g1_tower/shared_break_ledger_l428/leads/one_injection_two_dresses/evidence/FORMULATION
title: Formulation fixed before probing
desc: The P3 formulation frozen before execution; P/Q notation repair recorded.
tags: []
sources: []
created: 2026-07-29T22:21:23Z
updated: 2026-07-29T22:21:23Z
---

# Formulation fixed before probing

***

Original formulation, fixed before the probe ran (verbatim):

> **P3 one_injection_two_dresses** — Fraction check of both identities: H1
> upper law and H2 excursion law as two quantifier dresses of ONE injection;
> window-bank determinism (bank column determined by endpoints + word;
> tameness IS a bank floor). Controls: word mutation, endpoint swap.

Sharpening actually tested:

The phrases “H1 upper law” and “H2 excursion law” name open quantified
targets of the originating formulation, not two explicit identities.  The
checkable common substrate is sharpened to the following two exact window
identities for a shortcut-orbit window \([e,k)\), \(N=k-e\), and \(O\)
odd letters:

\[
P_{[e,k)}
=\prod_{\substack{e\le i<k\\x_i\ {\rm odd}}}
 \left(1+\frac1{3x_i}\right)
=\frac{x_k}{x_e}\frac{2^N}{3^O},
\]

\[
Q_{[e,k)}
=\prod_{\substack{e\le i<k\\x_i\ {\rm even}}}
 \left(1+\frac1{x_i+1}\right)
=\frac{x_k+1}{x_e+1}\frac{2^N}{3^O}.
\]

The second is the `(x+1)`-clock “even bank” identity (the originating
formulation uses `P` once for this column, but the carrying route calls
it `Q`).
At a \(W\)-tame prefix \(k\), test the exact equivalent bank floor

\[
3^{O(k)}\le2^{k+W}
\quad\Longleftrightarrow\quad
Q_k\ge\frac{x_k+1}{2^W(x_0+1)}.
\]

This can verify the substrate and its face-asymmetric availability.  It
cannot establish that the two still-open H1/H2 quantitative targets follow
from one unstated injection theorem; that organizational assertion remains a
proof obligation rather than a machine-testable identity.
