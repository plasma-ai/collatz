---
name: research/models_computation/automatic_order_compatibility/boundary_ranks
title: "The unpaid boundary of finite parity-prefix ranks"
desc: "An exact drawdown formula locates failures of parity lookahead ranks without excluding all carry-register constructions."
created: 2026-10-27T08:54:53Z
updated: 2026-10-27T08:54:53Z
---

# The unpaid boundary of finite parity-prefix ranks

***

Let \(L=\operatorname{bitlength}(n)\), let \(W_j\) be three times
the number of odd steps minus the number of even steps in the
first \(j\) halted steps, and put

\[
 G_H(n)=2L+\max_{0\le j\le L+H}W_j,\qquad G_H(1)=0.
\]

Stop counting when one is reached. Every even edge strictly
decreases this function: its length decreases by one, its new
horizon is the old one with the first even bit removed, and its
maximum can increase by at most one.

Odd edges fail. For \(H=0\), \(7\to11\) raises \(G\) from 15
to 16. More generally, for odd \(L\ge3\), \(n=2^L-1\) has
\(L\) initial odd steps, while \(Tn\)'s horizon includes
\(L-1\) odds followed by \(E,O\). Thus \(G(n)=5L\) and
\(G(Tn)=5L+1\).

The relevant boundary datum is the terminal drawdown, not the
location of the old maximum. At \(49\to74\), \(G\) rises
\(17\to19\), although the last old maximum is at position three
of six. At \(700757\to1051136\), it rises \(43\to45\) with the
old maximum at position one of twenty.

More precisely for \(H=0\), on an odd edge without a halt inside
the compared windows, put \(d=L(Tn)-L(n)\in\{0,1\}\),
\(M=\max_{j\le L}W_j\), and \(D=M-W_L\). Let \(U\) be the
largest partial sum, including zero, of the \(1+d\) newly
exposed increments. Since the removed first increment is three,

\[
 G(Tn)-G(n)=2d-3+\max(0,U-D).
\]

The new increments are determined by the actual residual \(T^L(n)\);
they are not free coins in a pointwise inequality. A carry-register
repair would need an invariant paying for this boundary term.
No such invariant is supplied.

Fixed extra lookahead also fails. Exact finite enumeration through
\(2^{20}\) gives:

| Extra horizon \(H\) | Nondecreasing edges | Strictly increasing edges |
| --- | ---: | ---: |
| 0 | 260496 | 184762 |
| 1 | 260428 | 185238 |
| 2 | 259661 | 184740 |
| 4 | 259814 | 184100 |
| 8 | 258605 | 183899 |

No even edge is among the nondecreasing ones. The strict increases
defeat even an even-strict rank that permits odd equalities.
These failures concern the stated coefficients and horizons,
not every pushdown or carry-register interpretation.
The finite enumerator and exact small witnesses are retained with
the [[research/models_computation/automatic_order_compatibility/ternary_evidence/_index|evidence]].

## Inverse normalization is a different obligation

The direct forward candidate
\(R(n)=2^{v_3(\operatorname{oddpart}(n)+1)}
\operatorname{core}_3(\operatorname{oddpart}(n)+1)\)
fails at \(17\to26\), with values eight and fourteen.
The rank-aware inverse normalizations L5264 and L5265 compare
chosen inverse words at fixed remaining odd depth. They do not
by themselves define a single forward Lyapunov function.

The literal unequal-clock and equal-clock paths of L5266,
and the precision-trap paths of L5267, remain exact tests;
all seven selected paths are replayed with their parity guards.
For the supplementary constructor, \(z\equiv2\pmod9\) and
\(s=v_3(4z+1)\) give
\(p+1=2^{s-1}(4z+1)/3^s\). This pays a threshold precisely
when that value is below it. There is no new coverage theorem.
The unresolved input is selection of a paying inverse word at
an actual meeting of every original integer, with the needed
precision retained. Universal selection has not been made
weaker than the convergence target.
