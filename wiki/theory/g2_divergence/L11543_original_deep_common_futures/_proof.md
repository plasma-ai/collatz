---
name: theory/g2_divergence/L11543_original_deep_common_futures/_proof
desc: Original payment, guarded common-future identities and complete future depth.
tags: []
sources: []
created: '2026-10-29T00:00:00Z'
updated: 2026-10-29T07:12:31Z
---

# theory/g2_divergence/L11543_original_deep_common_futures/_proof

***

Work in shifted coordinates. The native maps are
\(F_1(z)=3z/2\), \(F_0(z)=(z+1)/2\). A bit 1 requires even z.
Write K=011. Then

\[
F_I(z)=gz+1/2,\quad F_J(z)=gz+3/4,\quad
F_K(z)=gz+9/8,\qquad g=9/8.
\]

The graph \(H(z)=(5z+12)/2\) intertwines I with I and J with K.
Its guards hold on the whole input cylinders, as in
[[theory/g2_divergence/L4936_first_run_paid_sources/_index|L4936's original graph construction]].
Thus H(Z) has the entire I/K future. At block boundaries its positive
values grow at least by g; its largest odd burst is four. It diverges,
with complete D at most 12 at every clock.

At the H cut corresponding to the input prefix \(I^kJ\), write X0.
Direct composition gives

\[
V=\frac56g^k(Z+4)-1=\frac8{27}X_0,\qquad
Q=\frac{27V+32}{64}=\frac{X_0+4}{8}.
\]

The following input \(I^rJ\) gives H word \(I^rK\).
Since \(F_I^r(X_0)+4=g^r(X_0+4)\), and the final K cylinder has
residue 7 modulo 8, \(v_2(X_0+4)=3r\). Consequently Q is a positive
integer of depth \(3r-3\). It is this Q, rather than V or V/4, that is
declared as the source original.

## Exact word certificate

For clarity the certificate first transports the algebraic ancestor V/4.
After its first three odd steps its value is X0/4. A state
\((a,b,u)\) means \(Y=aX+b\) and next H block u. If the source's
next three native letters form w, with \(F_w(Y)=qY+h\), then

\[
a'=qa/g,\qquad b'=qb+h-a'B_u,
\quad B_I=1/2,\ B_K=9/8.
\]

All states below have binary denominator at most four. The six-bit cylinder
u followed by the next H block determines the three source letters: changing
X by 64 changes Y by a multiple of 8 in the odd-denominator rationals.
This validates the full binary guard, retaining every odd denominator.

Starting at \((1/4,0,I)\), transport along the H path in the following
table, with K as the next block. The endpoint state is always
\((3/4,3/4,K)\), namely the graph of the first two letters 01 of K.

| r | H path before the final 01 | Source clock from Q |
| --- | --- | ---: |
| 5,6 | \(I^rK^4IK^2\) | \(3r+20\) |
| 7,8 | \(I^rK^sI^3K^4IK^2\), \(s\ge2\) | \(3r+3s+29\) |

Here are the finite transitions and loop that make the table an all-length
certificate. After the initial \(I^r\), the state is
\((27/4,111/4,K)\) for r=5,6 and
\((243/4,975/4,K)\) for r=7,8. The former followed by
\(K^4IK^2\) reaches \((3/4,3/4,K)\).
For the latter, \(K^sI^2\) reaches
\(C=(27/4,27,I)\) for every \(s\ge2\). The cases s=2,3 are
finite transitions. For s at least four, the first three K blocks reach
\(A=(3/4,11/4,K)\); each additional K before the final K self-loops
at A with source word 110; the final \(KI^2\) returns to C with source
word 101111111. From C, \(IK^4IK^2\) gives the same terminal merge.
The explicit state calculations use the recurrence above; their words and
both coordinates are replayed by the shared evidence.

The complete source word from V/4 starts 1110, whose value is Q. Delete
these four letters and begin at Q. The target word from V is 111,
followed by the table's H path and then 01. For r=5 the resulting identity is

\[
F_{11111111111101011110111010101001100}\left(\frac{27V+32}{64}\right)
=F_{11111011011011011001101101101111001101101}(V).
\]

Both affine coefficients agree, not merely one finite endpoint.
Integrality of Q and the final endpoint also determines all intermediate
binary guards, since the numerator slope of a native word is odd modulo
every power of two. Positivity is the positivity of the one ordinary source
under its native map. Thus this is a literal common future. Counting from
H(Z), rather than from X0, gives exactly the clocks in the statement.

For all four r values the source word starts with exactly \(3r-3\)
ones. No later burst, including the join to the whole H future, is longer.
For s at least four, inserting copies of 110 in the displayed loop cannot
increase this bound. Hence \(D(Q-1)=3(3r-3)\); equality is attained
at time zero. The joined source diverges and belongs to H2.

## Original price and sharp delay cutoffs

The initial \(I^kJI\) guard gives
\(Z+4=8^ku\), \(u\equiv6\pmod8\), so \(Z\ge6\cdot8^k-4\)
and \(d(n)=2\). Set \(a_k=(45/128)g^k\). The exact ratio is

\[
\frac{J_9(Q-1)}{J_9(n)}
=\frac{[a_k+(4a_k+5/64)/Z]^9}{2^{24r-40}}.
\]

A strict lower bound is \(a_k^9/2^{24r-40}\); an upper bound is

\[
\frac1{2^{24r-40}}
\left(\frac{135\cdot9^k+5}{64(6\cdot8^k-4)}\right)^9.
\]

Exact integer comparisons give the following table. The upper bounds for
every k from 1 to the indicated endpoint are less than one. At the next
k the lower bound exceeds one and thereafter increases.

| r | Last paid k | First unpaid k |
| ---: | ---: | ---: |
| 5 | 61 | 62 |
| 6 | 76 | 77 |
| 7 | 92 | 93 |
| 8 | 108 | 109 |

These are finite rational comparisons, supplied verbatim by the checker;
no floating logarithm decides a price. Therefore one fixed positive original
Q-1 is cheaper throughout each stated range. If n were the complete minimum
provided by [[theory/g2_divergence/L4523_depth_weighted_source_minimum/_index|L4523's proper-minimum principle]],
this cheaper member of DIV intersect H2 would contradict minimality.

## Controls and scope

For the signed ternary map, the r=5 identity has constant residual
\(-4236443047215/1099511627776\). For the quinary map its linear
residual is \(-14603137969970703125/1099511627776\).
The proof uses the literal plus-ternary coefficients and the positivity of
one ordinary input and source. The native signed and quinary cycles are
replayed by the evidence and are not excluded by this argument.

No arbitrary-H2 acquisition, unrestricted I/J exclusion, or theorem about
the existence of a positive infinite input in these languages is supplied.
The proof is author-recorded; it has no independent verification warrant.
