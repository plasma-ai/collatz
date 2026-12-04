---
name: theory/models_computation/L9637_geometric_weight_selection_failure/_proof
desc: "Exact derivation and scope of the claim."
tags: []
sources: []
created: 2026-10-28T04:05:31Z
updated: 2026-10-28T04:05:31Z
---

# theory/models_computation/L9637_geometric_weight_selection_failure/_proof

***

Let \(H_0=2001\), \(g_-=9827/10000\), \(g_+=9828/10000\).
Exact cubing gives \(g_-^3<243/256<g_+^3\). Odd rounding has error at
most one. For \(H\ge H_0\), put

\[
r_1=8g_-/9-1/H_0,\qquad r_2=(8g_-/9)^2-1/H_0,
\quad u_0=g_++9/(8H_0),\quad u_2=(3/4)/r_2.
\]

Both \(u_0,u_2<1\). If the scaled maps contract, monotonicity of
\(r/(1-cr)\) on its positive denominator range gives

\[
\frac{p_0}{H}\ge\frac{(5/8)r_1}{1-(9/8)r_1}
=\frac{32754295}{1072269},\qquad
\frac{p_2}{H}\le\frac{1/4}{1-u_2}
=\frac{64369955143}{4228258072}.
\]

Also

\[
\alpha_0+\alpha_2\le
\frac{1+u_0}{1-u_0}+\frac{1+u_2}{1-u_2}
=\frac{7038352529639375}{29326669455133}.
\]

Exact rational comparison shows \(H_0\) times the difference of the first
two bounds exceeds the last bound. Thus
\(p_0-p_2>\alpha_0+\alpha_2\) throughout this tail, and the two
intervals are disjoint. The retained evidence checks every odd
\(1\le H<2001\), computing rounding by exact integer cube comparisons.
Each of those 1000 choices either fails contraction or fails strict overlap.
This finite computation, together with the displayed tail bound, covers all
positive odd scales.

For the replacement weights, exact substitution gives

\[
\mu=(3231/3304,2817/2872,1239/1252),
\quad p=(741335/73,112367/11,129269/13),
\]
\[
\alpha=(6535/73,5689/55,2491/13).
\]

Their open intervals intersect in
\((556146/55,131760/13)\), which is nonempty. The source word is
\((1,2,1,2,2)\), with \(D=13\); direct recurrence gives the cuts
\((319,367,421)/13\). Thus its differences are
\((6/13,20/13,-2)\). In particular
\(359x_2-413x_0=6/13\), with mass \(772\), height \(413\), and
coefficient sum \(-54\).

The exact boundary value \(-2\) is retained rather than discarded.
The cruder sufficient condition \(\max p-\min p<2\min\alpha\)
fails here: it compares \(38812/143\) with \(13070/73\).
The sharp intersection in [[theory/models_computation/L9633_complete_source_energy_residual/_index|L9633]] is essential to this repair.
No all-word weight-selection theorem follows from the example.
