---
name: research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/coarse
title: "Progression certificates and quantitative coarse suppliers"
desc: "Infinite matched-prefix certificates, the refuted c=16 guard supplier, and the explicit logarithmic stopping consequence of a c=32 replacement."
tags: []
sources: []
created: 2026-10-27T09:49:39Z
updated: 2026-10-27T13:16:09Z
---

# Progression certificates and quantitative coarse suppliers

The results here are author-recorded. The infinite-family implication is
proved. Universal c=16 coarse coverage is refuted by
[[theory/models_computation/annular_gluing/L5723_coarse_horizon_coverage/_index|L5723]];
universal c=32 coverage is open. Neither finite source counts nor a
change of constants supplies an integer closure theorem.

## A certificate on an infinite arithmetic progression

Let \(m_0>1\) be odd with an actual prefix through \(t\), cumulative
valuation \(A\), carry \(C\), and \(b(m)=3^tm+C\). Suppose
\(A-a_0\le H_{16}(S m_0)\) and

\[
b(m_0)^{10}<m_0^{10}2^{19t},\qquad
2^9b(m_0)^{154}<m_0^{154}2^{19t+135A}.                  \tag{1}
\]

Then every \(m\ge m_0\) in this exact prefix's residue class has a P16
rank drop at that same time \(t\).

To prove it, put \(L=\log_2(b(m)/m)\) and let \(\eta\) be the
difference of the two horizon floor errors, so \(-1<\eta<1\). The
coarse record bound uses \(D=\max(0,16L-15A+\eta)\). If \(D=0\), the
first inequality (1) suffices. Otherwise
\(10L+9D<154L-135A+9\), and the second suffices. Since \(C>0\), both
guards persist as \(m\) increases. The first image also increases, so
the candidate-time condition persists. Exact prefix membership is kept
by its residue class. This proves the implication for an unbounded
parameter, not merely a tested finite range.

Examples include \(m\equiv3\pmod {64}\) at \(t=2,A=5\),
\(m\equiv7\pmod {256}\) at \(t=4,A=7\), and
\(m\equiv27\pmod {2^{71}}\) at \(t=41,A=70\), starting at the displayed
least sources. Seven bases are tested at parameters \(0,1,2,17,2^{20}\),
with all 35 same-time comparisons replayed. This family cannot be a
universal supplier: (1) implies the coarse c=16 guard, which fails at
1723519. Certificates using actual later records lie outside that failure.


## Transfer from a specified finite orbit

[[theory/models_computation/annular_gluing/L5728_terminal_padding/_index|L5728 supplies a uniform terminal-padding family]].
If an odd \(y>1\) reaches 1 in \(d\) steps with total valuation \(D\),
put \(r=6d+1\), \(t=d+r\), \(A=D+2r\).
Every \(m=y+2^Kz\), \(K\ge A+1\), \(z\ge1\), shares those
\(d\) letters followed by \(r\) twos and satisfies both guards (1).
Its comparison time is allowed and lies inside its original horizon.

The identity \(3\cdot1+1=4\) and the literal drift prove the family.
The tests include \(y=1723519\), which has no coarse guard in its
own window: the larger source is certified at a new, later time.
Arbitrary deep sources need not have the required padding exponent,
so this positive transfer leaves the uniform gap open.

## The general coarse guard

For \((c,W)=(16,19)\) or \((32,30)\), write \(g=W-10\) and consider

\[
b_t^{10}2^{g\max(0,A_t+H_c(n_t)-H_c(m))}<m^{10}2^{Wt},\qquad
1\le t\le T_c(m),                                     \tag{2}
\]

where \(H_c(n)=\lfloor\log_2(n^c)\rfloor\) and
\(T_c=\max\{j:A_j\le a_0+H_c(n_1)\}\).
Its record interpretation uses weights \(w_t=Wt-10A_t\) and the
same nesting argument as
[[theory/models_computation/annular_gluing/L5721_prefix_tail_completion/_index|L5721]],
with \(g\) in place of 9.

A successful guard gives quantitative decrease of the ordinary source.
Put \(x=\log_2(n_t/m)\), \(L=A_t+x=t\log_2 3+E_t\), with \(E_t>0\).
When \(D=\max(0,A_t+cx+\eta)>0\), taking logarithms of (2) and
substituting \(A_t=L-x\) gives

\[
WL+g(c-1)x+g\eta<Wt,\qquad
x<-\theta t+\frac1{c-1},\quad
\theta=\frac{W(\log_2 3-1)}{(W-10)(c-1)}.              \tag{3}
\]

When \(D=0\), \(L+(c-1)x+\eta\le0\) gives the stronger bound
\(x<-(\log_2 3)t/(c-1)+1/(c-1)\). It is stronger because
\(W\ge10\log_2 3\) for both displayed choices.

For \(t\ge2\), absorb the constant term of (3) into
\([\theta-1/(2(c-1))]t\). For \(t=1\), a guard cannot hold with
\(n_1\ge m\): then \(D\ge A_1\) and its left side is at least
\(m^{10}2^{WA_1}\ge m^{10}2^W\). Thus \(a_0\ge2\), and
\(n_1/m\le5/6\). The exact inequalities \(3^{12}>2^{19}\) and
\((6/5)^4>2\) now imply

\[
\begin{array}{ll}
(c,W)=(16,19):& n_t^{1620}2^{79t}<m^{1620},\\
(c,W)=(32,30):& n_t^{248}2^{3t}<m^{248}.
\end{array}                                                       \tag{4}
\]

If the respective guard were available at every positive odd \(m>1\),
successive guarded jumps would strictly decrease positive integers and
reach 1. Telescoping (4) would bound the number \(\tau(m)\) of odd
shortcut steps to 1 by

\[
\tau(m)<\frac{1620}{79}\log_2 m
\quad\hbox{or}\quad
\tau(m)<\frac{248}{3}\log_2 m,
\]

respectively. These are conditional implications, with no claimed strict
logical separation from Collatz.

## Exact scope of the tests

The retained 523-source check finds eleven c=16 guard failures, including
1723519, while every tested source has a c=32 guard. It checks (4) by
integer powers whenever a guard exists. Universal c=32 availability
remains an unproved pointwise quantitative supplier. It is a separate
same-frame alternative, not a replacement already established for the
c=16 source exclusion.

The twelve additional sources on the
[[research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/deep|deep-source page]]
also pass the c=32 guard and its exact quantitative inequality. This
extends the finite calibration without proving universal availability.

The native control cycles retain a state without a guard for each
parameter choice. For c=16 the minimum-rank states are used; for c=32
one may take their least ordinary states 5, 17, 13, and 17. Applying the
rules in their own arithmetic does not certify convergence of those
cycles. Positive carry and three-times drift enter the literal proofs;
no cycle exclusion follows from a shared congruence identity.
