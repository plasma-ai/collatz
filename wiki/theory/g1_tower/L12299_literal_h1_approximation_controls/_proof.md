---
name: theory/g1_tower/L12299_literal_h1_approximation_controls/_proof
title: "Literal deep-checkpoint controls for approximation and real mass: proof"
desc: Decreasing anchor scores prove H1 for two square-support literal words; exact leading valuations and harmonic real atoms distinguish their approximation and tail behavior.
tags: []
sources: []
created: 2026-10-29T18:45:00Z
updated: 2026-10-29T18:45:00Z
---

# Literal deep-checkpoint controls for approximation and real mass: proof

***

This proves
[[theory/g1_tower/L12299_literal_h1_approximation_controls/_index|L12299]]
at author standing. All logarithms below have base two. Write
\(\rho=2/3\), \(\alpha=\log_2 3\), and
\(\beta=\alpha-1\). In particular \(1/2<\beta<2/3\).

## Literal words and their exact checkpoint depths

Set \(A_0=0\), and take either
\[
A_i=\lfloor i^2/2\rfloor
\quad\text{or}\quad
A_i=\lfloor\beta i^2-\log_2 i\rfloor.                     \tag{1}
\]
In both cases \(A_1=0\), and \(r_i=A_i-A_{i-1}\) is positive
for \(i\ge2\). Insert a block of \(r_i\) even letters at odd
count \(i^2\), with no other even blocks. The first empty block
does nothing. The literal coefficient is exactly
\[
c_{i^2}=2^{A_{i-1}}(2^{r_i}-1)=2^{A_i}-2^{A_{i-1}}.
\]
The odd run following this block has length \(d_i=2i+1\), starts
at time \(t_i=i^2+A_i\), and has anchor score
\(a_i=3d_i-2t_i\). Scores within it decrease by five per odd
step. At its exit all remaining depths are zero until the next anchor.

For \(i\ge2\),
\[
a_i-a_{i+1}=4i-4+2r_{i+1}>0,\qquad a_i\longrightarrow-\infty.
\]
Moreover
\[
T_i=3d_{i+1}-2r_{i+1}>0.
\]
For the first choice, \(r_{i+1}\le i+1\). For the second,
\(r_{i+1}<\beta(2i+1)+1<(2/3)(2i+1)+1\). These bounds
also give \(T_i\longrightarrow\infty\) and \(T_i\le5d_i\)
for all sufficiently large \(i\). Thus the next anchor beats every
even time before it, and all still later anchors have smaller scores.

A point of remaining depth \(h\) in run \(i\), whose even exit
is \(e_i\), has score \(5h-2e_i\). The next anchor has score
\(T_i-2e_i\). Consequently that point attains the future maximum
exactly when \(5h\ge T_i\). The least such remaining depth is
\[
\left\lceil\frac{3(2i+3)-2r_{i+1}}5\right\rceil
\longrightarrow\infty.                                  \tag{2}
\]
This is the infinite formal H1 assertion: future maxima are attained
because the anchor scores tend to minus infinity. It is not a test that
truncates future competitors. Both choices have \(t_i\) of quadratic
order and \(d_i\) of linear order, so \(d_i/t_i\to0\).

The infinitely many increasing strings of zero coefficients between
nonzero coefficients also prove that \(F\) is not rational. An
eventual fixed-order linear recurrence for a rational power series
would propagate any sufficiently long such zero string forever.

## Finite mass with insufficient individual truncation precision

Take \(A_i=\lfloor i^2/2\rfloor\), and put
\(S_i=\sum_{j\le i}c_{j^2}\rho^{j^2}\). Each real atom is
at most \((2\sqrt2/3)^{i^2}\), so the positive real sum
\(S_\infty\) is finite and nonzero. The two-adic sum also
converges; call its negative \(C_*\). For \(i\ge2\), the
first term of \(C_*+S_i\) has exact valuation
\[
L_i=(i+1)^2+A_i.                                          \tag{3}
\]
Every later atom has strictly larger valuation, so no cancellation
changes (3).

Write the unreduced rational \(S_i\) over denominator \(3^{i^2}\).
The last numerator term has three-adic valuation
\[
v_3(2^{r_i}-1)=1+v_3(r_i/2),                              \tag{4}
\]
since \(r_i=i\) for even \(i\) and \(r_i=i-1\) for odd
\(i\), in particular \(r_i\) is even. Formula (4) follows by
factoring \(4^m-1\): if \(3\nmid m\), its geometric sum has
valuation zero, while replacing \(m\) by \(3m\) introduces
one further factor of three. All earlier numerator terms contain
\(3^{2i-1}\), greater than (4). Thus exactly the number of
three-powers in (4) cancels, an \(O(\log i)\) loss.

With \(H(a/b)=\max(|a|,|b|)\) for a reduced rational, convergence
to \(0<S_\infty<\infty\) gives
\[
\log_2 H(S_i)=\alpha i^2+O(\log i),\qquad
\frac{L_i}{\log_2 H(S_i)}\longrightarrow\frac{3/2}{\alpha}<1.
                                                               \tag{5}
\]
Hence the direct individual long-run truncations do not supply a
precision-to-height ratio above one on this family. This does not
bound all rational approximants, combinations of truncations, or
periodic extensions.

## Logarithmic mass inside a polynomial prefix envelope

For the second choice in (1), put \(b_i=2^{A_i}\rho^{i^2}\).
The floor gives the exact inequalities
\[
\frac1{2i}<b_i\le\frac1i.
\]
For \(i\ge2\), the real atom is
\[
c_{i^2}\rho^{i^2}=b_i-\rho^{2i-1}b_{i-1}.                \tag{6}
\]
The sum of the subtracted terms converges, while \(\sum b_i\)
grows as \(\Theta(\log i)\). The finite initial block does not
affect this conclusion. Thus the real prefix sums grow as
\(\Theta(\log n)\) in the power-series index \(n\). In
particular they obey \(O(n^{1/6})\), yet the total mass is infinite.

This refutes the implication from the stated **formal** properties to
finite real mass. It does not refute the possibility that the arithmetic
of an actual divergent positive integer source imposes stronger bounds.

## A finite mass does not give a uniformly small scaled tail

Return to the first choice, with finite \(S_\infty\). Let \(E_k\)
count even letters already completed at odd count \(k\), and include
their atoms in \(S_{\mathrm{prefix},k}\). Define
\[
\theta_k=\frac{3^k}{2^{k+E_k}},\qquad
\beta_k=\theta_k(S_\infty-S_{\mathrm{prefix},k}).
\]
At the run start \(k=i^2\), \(E_k=A_i\) and
\(\theta_k=1/b_i\). For this choice of \(A_i\),
\[
\frac{b_{i+1}}{b_i}\le q_i:=\frac43(8/9)^i\longrightarrow0.
\]
The same bound \(q_i\) bounds all subsequent ratios. For large
\(i\), therefore,
\[
0\le\beta_{i^2}\le\frac{q_i}{1-q_i}\longrightarrow0.     \tag{7}
\]
Immediately before the next even block, at \(k=(i+1)^2-1\),
still \(E_k=A_i\). Its first omitted atom alone gives
\[
\beta_{(i+1)^2-1}\ge\rho(2^{r_{i+1}}-1)
\longrightarrow\infty.                                  \tag{8}
\]
So a fractional-part argument requiring a uniformly small real tail
cannot be inferred even from formal H1 and finite mass. A theorem for
selected times and the varying scale \(\theta_k\), using any
additional actual-source arithmetic it needs, is a different input.

The shared [exact checker](../L12298_native_source_root_division/evidence/main.py)
replays the formulas through \(i=64\). Equations (2)--(8), rather
than a finite sample, establish the infinite claims. No ordinary positive
integer is asserted to realize either entire word.
