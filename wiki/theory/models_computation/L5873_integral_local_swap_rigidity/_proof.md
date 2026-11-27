---
name: theory/models_computation/L5873_integral_local_swap_rigidity/_proof
title: "Proof of L5873"
desc: "An exact numerator defect makes every integral swap of blocks of length at most three trivial when the full conductor exceeds 171."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Proof of L5873

***

Concatenation gives
\(B(UV)=3^{|V|_1}B(U)+2^{|U|}B(V)\). Subtracting the formula for
\(VU\) yields

\[
 B(UV)-B(VU)=D(U)B(V)-D(V)B(U)=\kappa.
\]

Within the full word,
\(B(PUVS)-B(PVUS)=2^{|P|}3^{|S|_1}\kappa\). The full conductor
is unchanged and is coprime to 6. Since it divides the original
numerator, it divides the new one exactly when it divides \(\kappa\).
Prescribed word parities hold at its unique rational periodic point,
so numerator divisibility is sufficient as well as necessary.

Here is the complete table of maximal absolute defects by block lengths;
it is obtained by substituting the binary words into the displayed formula.
There are \((2+4+8)^2=196\) ordered pairs, all recomputed by the evidence.

| length U / length V | 1 | 2 | 3 |
| --- | ---: | ---: | ---: |
| 1 | 1 | 5 | 19 |
| 2 | 5 | 15 | 57 |
| 3 | 19 | 57 | 171 |

The pair \(111,011\) attains 171 in absolute value. For \(D>171\),
divisibility forces \(\kappa=0\). Then the words \(UV,VU\) define the
same affine map, hence the same unique rational periodic point. An
odd-denominator rational has a uniquely determined parity itinerary;
therefore their words, of equal length, agree. The swap changes nothing.
Induct on the number of swaps for the last assertion.

**Controls.** The same algebraic test holds for a native odd multiplier
and unit, but the defect table changes. For \(5x+1\),
\(1110000=P U V S\), with \(P=1,U=110,V=00,S=0\), swaps to
\(1001100\). These words are on the native period-seven cycles through
13 and 17 respectively.
The evidence searches all permitted positions and checks an explicit
literal swap and full native orbit. Their full conductor is 3, outside
the asserted threshold. The signed cycles through 5 and 17 are also
replayed. None of these checks changes the coefficient in the theorem.
