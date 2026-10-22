---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/central_involution
desc: |
  The exact reflected involution in an even-weight central fiber,
  its repeated-word diagonal, and a bounded-window counterexample
  to an order-preserving supplier.
tags: []
sources: []
created: 2026-10-20T23:39:44Z
updated: 2026-10-20T23:39:44Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/central_involution

***

**Standing.** Author derivations and finite check by Plasma AI, tier 0.
This page studies a central fiber conditionally; it supplies neither
an unrestricted reduction to that fiber nor a signed phase estimate.
The full [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/repetition_consumer|consumer]]
requires total counts, including repeated words.

## An involution that retains both conductor factors

Let `A=2a`, `K=2k`, `q=2^a`, `b=3^k`, `q>b`, `k>=1`, and
`D=q^2-b^2`. In the central fiber both half-words have weight `k`.
The two located laws from the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/located_packets|packet
page]] are the laws of `b T(u)` and `-q T(v)` modulo `D`.
Multiplying by the unit `b^(-1)` compares one half-law with its image
under

\[
 r=-q b^{-1}\pmod D,\qquad r^2=1\pmod D.                 \tag{1}
\]

The odd factors `q-b` and `q+b` are coprime: their common divisor
divides both `2q` and `2b`. The involution is

\[
 r=-1\pmod{q-b},\qquad r=1\pmod{q+b}.                    \tag{2}
\]

Thus both conductors matter. A comparison modulo only one factor
loses half the condition. Formula (1) is a useful description of the
actual reflection, not a contraction theorem.

The diagonal `u=v` has full carry `S(uu)=(q+b)S(u)`. Therefore

\[
 D\mid S(uu)\quad\Longleftrightarrow\quad q-b\mid S(u).
                                                                  \tag{3}
\]

Writing `n=binom(a,k)`, `H_c` for the central closing count, and
`Q_c=D H_c/n^2`, this gives the exact diagonal contribution

\[
 H_c\ge H(a,k),\qquad
 Q_c\ge \frac{q+b}{n}\,Q_{a,k},\qquad
 Q_{a,k}=\frac{(q-b)H(a,k)}n.                            \tag{4}
\]

This is a lower bound, not a useful upper bound for the consumer.
It shows why excluding only off-diagonal or primitive coincidences
leaves an essential obligation: normalization amplifies the repeated
diagonal by `(q+b)/n`.

## A proposed order supplier fails in its actual window

One possible way to use (1) would be to show that the `a`-step shortcut
map is order preserving on integer boundary values with exactly `k`
odd steps. Then no distinct two-cycle of those boundaries could occur.
The relevant positive fixed-point window follows from

\[
 3^k-2^k\le S(u)\le2^{a-k}(3^k-2^k).
                                                                  \tag{5}
\]

For a central closing pair, the two boundary values solve
`q y=b x+S(u)` and `q x=b y+S(v)`. Applying (5) to these equations
places both values in

\[
 \left[\frac{3^k-2^k}{q-b},
       \frac{2^{a-k}(3^k-2^k)}{q-b}\right].              \tag{6}
\]

Restricting the proposed order supplier to (6) does not repair it.
At `(a,k)=(18,11)`, the integer window in (6) is `[3,263]`, and
the shortcut map has

\[
 T^{18}(218)=155>152=T^{18}(219).                        \tag{7}
\]

Both starts and endpoints lie in the window. The respective actual
parity words, each of weight eleven, are

\[
 010010111110101101,\qquad110111001010011011.             \tag{8}
\]

Their composition is read from left to right; every odd step is
`(3x+1)/2`, retaining its literal one. The corresponding global cell
`(A,K)=(36,22)` lies on the positive deep strip.

This is a counterexample to order preservation, not a cycle.
Both particular trajectories descend. The broken implication is the
attempt to infer order from the common affine slope `b/q`: the
intercept `S(u)/q` changes with the parity word and can reverse
nearby starts even inside (6). A weaker assertion excluding precisely
all crossing two-cycles would need a new supplier; it is not a
consequence of the slope comparison.

The next bet keeps (1)-(4) as exact interface information and returns
to located packets. It does not use the false order supplier or
discard the diagonal. A central-fiber estimate would still need a
separately justified passage to the total closing count.
