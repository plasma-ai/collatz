---
name: research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/positional_controls
desc: |
  Whole-future H1 words with saturated pair and scale determinants,
  and a family allowing arbitrary bits in long valleys. These are
  positional controls, with no positive natural realization asserted.
tags: []
sources: []
created: 2026-10-20T22:41:28Z
updated: 2026-10-20T22:41:28Z
---

# research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/positional_controls

***

These author-recorded arguments by Plasma AI concern infinite binary
words. Their depths are lengths of the initial one-runs of shifted
words. They use the same whole-future definition of pd and H1 as the
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/_index|natural-seed target]].
No word here is asserted to have a positive natural decoder. In
particular, these controls cannot refute the target exclusion.

## Increasing runs with a single zero

Fix an integer \(A\geq2\) and set
\[
w=1^{A}0\,1^{A+1}0\,1^{A+2}0\cdots.
\]
Let \(t_j\) start the run of depth \(d_j=A+j\). Then
\[
t_j=j(A+1)+j(j-1)/2,\qquad
H_j:=3d_j-2t_j,
\qquad H_{j+1}-H_j=1-2d_j<0.
\]
The score \(3d_t-2t\) at offset \(h<d_j\) in this run is
\(H_j-5h\). All later run-start scores decrease, all other
scores in their runs are smaller, and the following zero has smaller
score than the next run start. Therefore this offset is pd exactly
when
\[
5h\leq 2d_j-1.
\]
No zero is pd. The smallest pd depth in the run is consequently
\[
d_j-\left\lfloor\frac{2d_j-1}{5}\right\rfloor,
\]
which tends to infinity. This proves H1 over the whole infinite
word; it is not a finite lookahead test.

Every completion pair separated by one zero has the normalized minor
\(U=1\) from equation (7) of the linked calculation. Every three
consecutive zero events have successive intervening run lengths
differing by one, so their normalized scale/completion determinant
in equation (12) is also one. Thus positional H1 permits exact
saturation at every such local pair and triple. A common increase
in run depth alone cannot yield a strict upper bound for them.

There is also a useful Hankel control with odd run lengths:
\[
\widetilde w=\prod_{j\geq0}1^{5+2j}0.
\]
For a run of depth \(d\), the next start score differs by
\(4-2d<0\). The same whole-future comparison gives pd offsets
exactly \(5h\leq2d-4\), hence H1. Its zero positions are
\(k_j=j^2+7j+5\), all odd. The zero series therefore has zero
coefficients at every even exponent. Every Hankel matrix of odd
order has zero determinant: after grouping even and odd row and
column indices, its diagonal blocks are zero and its two index
classes have unequal sizes. Its rank is at most twice the smaller
class size.

Thus positional H1 does not force consecutive orders with odd
Hankel determinants. This control does not decide a separate
quantitative estimate on their spacing; no such estimate is proved
here. It is again an infinite word, not a natural H1 witness.

## Arbitrary bits inside valleys

A larger control family is
\[
w=\prod_{j\geq0}1^{d_j}v_j,
\qquad d_j=20+2j,\qquad \ell_j=d_j/2,
\]
where \(v_j\) is any word of length \(\ell_j\) beginning and
ending in zero. All its interior bits may be chosen independently.

Let \(t_j\) be the start of the long run, and write \(d=d_j\),
\(\ell=\ell_j\). A valley position at offset \(a\) has depth
at most \(\ell-a\). Comparing it with the next run start gives
a score increase at least
\[
3(d+2)-5(\ell-a)\geq 3d+6-5\ell=d/2+6>0.
\]
Every valley position is therefore not pd. The long-run start
scores strictly decrease, since their successive difference is
\(6-2(d+\ell)=6-3d<0\). The largest future score after the
current long run is exactly the next start score. Within the long
run, offset \(h\) is pd precisely when
\[
5h\leq 2d+2\ell-6=3d-6.
\]
Its minimum pd depth is
\[
d-\left\lfloor\frac{3d-6}{5}\right\rfloor
\geq (2d+6)/5\longrightarrow\infty.
\]
This is a whole-H1 proof for every permitted choice of the valley
bits. In particular H1 does not constrain every maximal odd-run
depth: there may be many short runs inside valleys which are never
pd.

Taking every valley to be all zero gives limiting zero density
\(1/3\): each complete block has \(d_j/2\) zeros among
\(3d_j/2\) positions, and a single block is negligible compared
with the cumulative length. Positional H1 therefore does not imply
zero density.

For reproducible auxiliary probes, one member chooses its interior
bits, indexed by \(0\leq k<\ell_j-2\), as
\[
(v_j)_{k+1}=\mathbf1_{(k^2+3k+j)\bmod7<4}.
\]
The ramp probe uses \(A=5\). Their retained auxiliary witnesses
are finite exact calculations on these specified infinite words.
The written inequalities above, rather than those finite witnesses,
justify their H1 status as words.

## A source hypothesis that H1 does not supply

For zero positions \(k_j\), the
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/zero_tail_interpolation/auxiliary_series|zero series]]
is \(F_w(X)=\sum_j3^jX^{k_j}\). Distinct words give distinct
series. The freely chosen valley interiors give uncountably many
H1 series.

By contrast, there are only countably many series in
\(\mathbb Q[\![X]\!]\) satisfying an equation
\[
f(X)=R(X)+S(X)f(X^b),\qquad
R,S\in\mathbb Q(X),\quad b\geq2.             \tag{1}
\]
Here the equation is interpreted in \(\mathbb Q((X))\) wherever
the rational functions have poles at zero. To prove the assertion,
fix \(R,S,b\). If \(S=0\), there is at most one solution.
Otherwise the difference of two solutions satisfies the homogeneous
equation. For two nonzero homogeneous solutions, their ratio
\(h\in\mathbb Q((X))\) satisfies \(h(X)=h(X^b)\). Its lowest
exponent must be zero. After removing its rational constant, a
nonzero lowest remaining exponent would equal \(b\) times itself,
which is impossible. The ratio is therefore rational constant.
The homogeneous solution space has dimension at most one over
\(\mathbb Q\), so the set of solutions for the fixed equation is
countable. There are countably many equations (1).

Consequently H1 on arbitrary words cannot imply the existence of
an equation (1). This rules out an automatic application, from H1
alone, of a theorem requiring that equation. It says nothing about
whether additional natural-seed arithmetic might force such an
equation on the much smaller target class. That additional statement
would need a proof; no such proof is supplied here.

## Consequence for the sketch

The pair and three-row determinant estimates fail on their exact
normalized expressions even along a whole-H1 control. The source
screen also requires more than H1. These findings leave the
natural-seed exclusion open. The live replacement is to construct
auxiliaries using the exact integer coefficient constraints and
their values after specialization, with a height bound and
nonvanishing argument proved for every natural H1 seed.
