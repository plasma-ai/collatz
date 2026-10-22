---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/marked_digit_boundaries/local_cost_certificate
title: "An unbounded obstruction to a marked local cycle cost"
desc: |
  A fifty-row exact family balances bit lengths, every absolute bit
  position, and all marked binary word counts through length five,
  with a strictly negative exponent cost. A padding proof makes
  the obstruction valid above every finite input cutoff.
tags: []
sources: []
created: 2026-10-20T00:00:00Z
updated: 2026-10-20T00:00:00Z
---

# An unbounded obstruction to a marked local cycle cost

This is an author-recorded certificate and proof by Plasma AI.
It refutes one proposed sufficient link in the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/marked_digit_boundaries/_index|marked
boundary attack]]. It proves no statement excluding positive cycles.

## Exact function class and proposed inequality

Write \(H(n)\) for binary length, \(b_j(n)\) for bit \(j\) counted
from the least significant end, and \(W(n)\) for the usual binary
word, most significant bit first. For \(1\le q\le5\), pad this word
with \(q-1\) symbols \({}^{\wedge}\) on the left and \(q-1\)
symbols \(\$\) on the right. Let \(N_{q,u}(n)\) count occurrences
of the length-\(q\) word \(u\) in that padded word.

Allow arbitrary real numbers \(a_j,\theta_{q,u}\), and an arbitrary
function \(F\) on positive integer lengths. Set

\[
 V(n)=F(H(n))+\sum_{j=0}^{H(n)-1}a_j b_j(n)
       +\sum_{q=1}^{5}\sum_u\theta_{q,u}N_{q,u}(n).       \tag{1}
\]

The coefficients may be negative and have no size bound. The same
\(a_j\) is used at position \(j\) in every input; weights depending
jointly on \(H(n)\) and \(j\) are not included. The marked terms
include separate functions of the first and last four bits as well
as the specified interior counts.

**Certificate conclusion.** No function (1), and no finite \(X_0\),
can satisfy

\[
 V(\operatorname{Syr}(x))-V(x)
       \le v_2(3x+1)-2
 \quad\hbox{for every odd }x\ge X_0.                    \tag{2}
\]

This is stronger than a failure at a few small integers, but is
specific to (1).

## Retained integer circulation

The exact input
[`evidence/assets/cost_circulation.tsv`](evidence/assets/cost_circulation.tsv)
contains fifty rows \((p,s,e,m)\), with positive integer weights \(m\).
For every \(h\ge16\) define

\[
 x=p2^h+s,\qquad
 y=p'2^h+s',\qquad
 p'=\frac{3p}{2^e},\quad s'=\frac{3s+1}{2^e}.            \tag{3}
\]

In each row, \(p,p'>1\), \(s,s'\) are odd nonzero integers of the
same sign, and \(|s|,|s'|<2^{11}\). Both quotients in (3) are
integers. Therefore \(x,y>1\) are odd, \(3x+1=2^e y\), and
\(e\) is the exact valuation. These are genuine Syracuse steps.

At \(h=16\), the retained checker verifies, using integers only,

\[
 \sum m\bigl({\bf1}_{H(y)=\ell}-{\bf1}_{H(x)=\ell}\bigr)=0
       \quad\hbox{for every }\ell,
\]
\[
 \sum m(b_j(y)-b_j(x))=0\quad\hbox{for every }j,\qquad
 \sum m(N_{q,u}(y)-N_{q,u}(x))=0
       \quad(1\le q\le5,\ \hbox{every }u).               \tag{4}
\]

It also checks the exact totals

\[
 \sum m=236165663599,\qquad
 \sum m(e-2)=-109836728514<0.                            \tag{5}
\]

The weights encode multiplicities, not that many executed orbit
steps. Only the fifty displayed transition families are needed.
A linear optimization supplied candidate coefficients; exact
rational reconstruction supplied the integers in the asset.
The retained verification does not use an optimizer or trust its
feasibility verdict.

## Why one height certifies every larger height

Put \(B=11\). The binary word of \(p2^h+s\) has the exact form

\[
 U\,\tau^{h-B}\,L,                                    \tag{6}
\]

where \(L\) is a fixed word of length \(B\). If \(s>0\), then
\(U=W(p)\), \(\tau=0\), and \(L\) is the \(B\)-bit expansion of
\(s\). If \(s<0\), then \(U=W(p-1)\), \(\tau=1\), and \(L\)
is the \(B\)-bit expansion of \(2^B+s\). The same description
holds for \(y\), with the same \(\tau\) because \(s,s'\) have
the same sign. The checker verifies every one of these parameters.

In a row difference, the bits below \(B\) are fixed, the bits in
\([B,h)\) cancel individually, and the bits above that interval are
a fixed upper difference translated by \(h\). At \(h=16\), the
lower and upper differences occupy disjoint intervals. Their
separate zero sums in (4) therefore persist under every increase
of \(h\), even for the arbitrary absolute weights \(a_j\).
Similarly, every length is \(h+|U|\), so its balanced histogram
simply translates.

For \(q\le5\), the middle run in (6) has length at least five.
No length-\(q\) word meets both \(U\) and \(L\).
Increasing \(h\) by one adds just one occurrence of \(\tau^q\);
all occurrences meeting either junction or a marked endpoint
remain the same. This added occurrence cancels between the
source and target of each row. Thus each marked-word difference
is independent of \(h\). This proves all of (4) for every
\(h\ge16\), without extrapolating a finite sample.

Now choose \(h\) so that all fifty starts exceed any proposed
\(X_0\). Multiply (2) by the row weights and add. Equation (4)
makes the left side zero for every function (1), while (5)
makes the right side negative. This contradiction proves the
certificate conclusion.

A smaller illustration, for patterns through length three, is

\[
\begin{array}{c|c|c}
x&y&e\\ \hline
40\,2^h-1&60\,2^h-1&1\\
216\,2^h+1&162\,2^h+1&2\\
300\,2^h-1&450\,2^h-1&1\\
464\,2^h+1&348\,2^h+1&2
\end{array}
\]

with every weight equal to one. For \(h\ge5\) its corresponding
features balance and its total cost is \(-2\). The same padding
argument, with \(B=1\), proves this illustration.

## Scope and post-mortem

These steps need not concatenate. In particular they are not a
nontrivial cycle, a surviving integral word, or a refutation of
L526. They refute (2), whose hypothesis required the inequality
on every sufficiently large odd input. A cycle-specific hypothesis
needs a separate argument and is not contradicted by this witness.

The failure persists after retaining finite endpoints and allowing
arbitrary signs and absolute position weights. The discarded
information is not just an endpoint label: the certificate balances
the chosen features across different states while preserving none
of their full state matching. A successful replacement must use
additional information or a different implication. No assertion
about all finite pattern lengths follows, and no such replacement
is established here.
