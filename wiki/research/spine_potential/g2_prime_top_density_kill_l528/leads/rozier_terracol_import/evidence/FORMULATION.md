---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/rozier_terracol_import/evidence/FORMULATION
title: Formulation fixed before probing
desc: The formulation frozen before probing, quoted verbatim.
tags: []
sources: []
created: 2026-07-29T22:21:23Z
updated: 2026-07-29T22:21:23Z
---

# Formulation fixed before probing

***

Original formulation, fixed before probing (verbatim):

> **P1 rozier_terracol_import** — the strategic head; filing is gated on
> exactly this. Input: `tmp/experiment_inputs/rozier_terracol_2502.00948.pdf`
> (pdftotext works on it). (a) Read the paper's bracket theorem (the 6.5 row
> cites Thm 4.2) and its exceptional/paradoxical-window definition; restate
> the bracket exactly in our (d, g, m)/pd vocabulary. (b) Re-derive the
> tail-min pinch exactly — the 6.5 05 §G claim: bracket restarted at tail
> minima + L326-cap upgrade ⟹ candidate Div-only exclusion law (tail-window
> slopes subcritical) — as an explicit finite inequality chain, every step
> exact; no o(1) left symbolic: state the finite form with its constants.
> (c) Independently enumerate the exceptional windows per the paper's
> definition — reproduce the count 593 or record the deviation exactly — and
> scan endpoints for shallow-pd structure (v2(x+1) ≤ 3; full distribution
> recorded). Controls: perturb the bracket constant (must break); drop the
> L326 cap (must break the pinch). Verdict decides: filable / exact gap named.

The input named above is the paper carded on the library card
[[../library/rozier_terracol_2026_paradoxical_behavior/_index|Rozier–Terracol
2026]] (arXiv 2502.00948); the `tmp/` path was the commission's private copy.

Sharpening actually tested:

1. For the shortcut Collatz map \(T(x)=x/2\) for even \(x\) and
   \(T(x)=(3x+1)/2\) for odd \(x\), let a length-\(j\) window have \(q\)
   odd terms, \(C=3^q/2^j\), affine remainder \(E=T^j(n)-Cn\), and harmonic
   mean \(h\) of its odd terms.  Check the paper's exact definition and
   Theorem 4.2 against its PDF.
2. Test the finite implication, for a tail-minimum \(n\) of a hypothetical
   divergent orbit and every \(j\ge1\),
   \[
   \max(0,j\log 2-q\log 3)
      \le q\log(1+1/(3n))\le q/(3n).
   \]
   The first inequality is tested in exact product/rational form
   \(C\ge(1+1/(3n))^{-q}\); logarithms are only its displayed consequence.
3. Separately test the claimed "`L326`-cap upgrade": whether L326(ii)'s
   finite bound
   \(\sum_{i<q}1/x_i<1581/1000+(2/5)\log(3q-2)\)
   is uniformly at most the elementary tail-minimum bound \(q/n\), or is
   otherwise needed for the implication in item 2.
4. Exhaustively enumerate every paradoxical start/window in the paper's
   stated finite range \(n\le4614\), using the definition itself and a
   source-derived stopping bound; report both window-pair count and distinct
   start count.  A claimed "593 exceptional windows" is treated as ambiguous
   until the theorem text resolves which object 593 counts.

An obstruction to item 3 or a mismatch in item 4 falsifies this full
instantiation as probed, without falsifying the underlying published bracket
or the elementary tail-minimum specialization.
