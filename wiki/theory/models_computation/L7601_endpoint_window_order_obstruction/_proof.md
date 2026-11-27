---
name: theory/models_computation/L7601_endpoint_window_order_obstruction/_proof
desc: "An expanding orbit pair supplies endpoint data that can be repeated indefinitely; explicit collisions delimit the class."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T23:10:52Z
---

# theory/models_computation/L7601_endpoint_window_order_obstruction/_proof

All words are canonical finite positive numerals, least significant digit
first. Use the fresh right-padding symbol \(\_\) for comparison windows.
It remains distinct from the digit zero.

## A forced pair with separated endpoints

Choose a binary word \(u\) carrying \(D\) into a reachable bottom
strongly connected component \(C\). By the density part of
[[theory/models_computation/L7600_expanding_periodic_local_order/_index|L7600]],
there is an expanding periodic point \(\rho\) whose low binary prefix
is \(u\). Let its parity period have length \(L\), multiplier
\(A=3^k\), and expansion \(\lambda=A/2^L>1\).

Choose \(J\) so that \(\lambda^J\ge2^{c+2}\) and
\(m=JL>c+1\). Choose

\[
M>m+|u|+2c+1,
\qquad v_2(x_0-\rho)=M,
\qquad x_0\ge2^M,
\]

with \(x_0\) a positive integer. Such representatives exist: of the two
lifts of \(\rho\bmod 2^M\) modulo \(2^{M+1}\), take the one
different from \(\rho\bmod 2^{M+1}\), and increase it by multiples
of \(2^{M+1}\) if necessary. Put \(y_0=T^m(x_0)\). All sources
on this path exceed one, and transitivity and edge inclusion give
\(R(x_0,y_0)\). Since \(\rho<0\),

\[
y_0=\lambda^Jx_0+(1-\lambda^J)\rho\ge2^{c+2}x_0.
\]

Moreover

\[
y_0-x_0=\frac{A^J-2^m}{2^m}(x_0-\rho),
\qquad v_2(y_0-x_0)=M-m=:i_0,
\]

because \(A^J-2^m\) is odd. The digits at and near \(i_0\)
are within both words: \(|x_0|\ge M+1>i_0+c\), and \(y_0>x_0\).
Thus \(i_0\) is also their first differing *symbol* position.

The prefix below \(i_0-c\) extends \(u\). Let its state be
\(q\in C\), and write the two radius-\(c\) windows there as
\(A_0,B_0\). They agree in their first \(c\) symbols and differ at
their centres. Write \(H\) for the last \(c+1\) digits of \(y_0\),
in the same least-significant-first order. Its last digit is one.

The highest differing position is \(j_0=|y_0|-1\). The length gap
\(|y_0|\ge|x_0|+c+2\) makes the source window there entirely padding.
The target window is \(H\) followed by \(c\) padding symbols.

## Repeating exactly the same data

Start at the word \(z_1=x_0\), with its window \(A_0\) marked at
\(i_0\). Inductively, suppose \(z_t\) contains a marked \(A_0\)
whose preceding prefix state is \(q\). Replace that copy of \(A_0\)
by \(B_0\). Nothing below its centre changes. The run of \(D\)
through the modified word remains in \(C\), since it entered \(C\)
before the window and \(C\) is bottom.

Append a finite word steering the resulting state back to \(q\);
strong connectivity supplies it. Then append

\[
A_0\,0^{c+1}\,H.
\]

The new copy of \(A_0\) is the next marked window. Its preceding state
is \(q\), and the final one in \(H\) makes the full word canonical.
Call its positive integer value \(z_{t+1}\).

The first difference between \(z_t,z_{t+1}\) is the old marked centre,
with windows \(A_0,B_0\). Their last difference is the new highest bit,
where the source window is all padding and the target window is \(H\)
followed by \(c\) padding symbols. The common-prefix state is \(q\).
All data are therefore exactly those of \((x_0,y_0)\), so
\(R(z_t,z_{t+1})\). Lengths strictly increase, giving an infinite
\(R\)-chain of ordinary positive integers. This contradicts well-foundedness.

## Scope: bounded-offset comparisons are outside the class

Use the key \(b_d\) from L7600 and the comparison
\(R_d(x,y)\iff(b_d(x),x)>_{\rm lex}(b_d(y),y)\), with \(d\ge1\).
For arbitrary \(c,D\), put \(b=c+3\), choose \(N=2b+c+10\), and set

\[
y=2^N+2^b-1,\quad
x_-=2(2^{b-1}-1),\quad
x_+=2(2^{b+1}-1).
\]

The pairs \((x_-,y)\), \((x_+,y)\) have identical data. Their first
difference is at zero, so the prefix state is the initial state. Both source
windows start with zero then at least \(c\) ones, while the target
starts with at least \(c+1\) ones. At the last difference, position \(N\),
both source windows are padding and the target window is \(0^c1\)
followed by \(c\) padding symbols. But their keys are

\[
b_d(x_-)=b-1,\quad b_d(y)=b,\quad b_d(x_+)=b+1.
\]

Thus \(R_d(x_-,y)\) is false and \(R_d(x_+,y)\) is true. This
disproves membership in every \(W_c^D\). At \(c=0\), the integers
are \(6,30,65543\), with keys \(2,4,3\).

## Scope: leaving the class need not require arithmetic tail comparisons

The automatic well-founded order
\((|n|\bmod2,n)>_{\rm lex}\) is outside every \(W_c^D\).
For an odd \(N>c+3\), the pairs \((7,2^N)\) and \((7,2^{N+1})\)
have identical endpoint-window data: first difference zero, fixed low
windows, all-padding high source windows, and the same high target window.
The first comparison is true and the second false because the target length
parities differ. A two-state length counter and a numerical comparator
recognize the relation; lexicographic descent in a finite key and a natural
number proves well-foundedness. It fails the Collatz edge obligation.

Numerical order and low-digit lexicographic order are in an endpoint-window
class. So is \((v_2(n+1),n)>_{\rm lex}\): a prefix state records whether
a zero has occurred before the first difference. These examples do not
justify including arbitrary bounded-offset or middle-run comparisons.
