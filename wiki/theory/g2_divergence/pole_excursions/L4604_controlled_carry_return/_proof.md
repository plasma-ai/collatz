---
name: theory/g2_divergence/pole_excursions/L4604_controlled_carry_return/_proof
title: "Every integral carry at slope 17/32 has a controlled pole return \u2014 argument"
desc: "Exact proof, controls and limitations of L4604."
tags: []
sources: []
created: 2026-10-26T21:36:42Z
updated: 2026-10-26T21:36:42Z
---

# Every integral carry at slope 17/32 has a controlled pole return — argument

***

Let $k=\max(-d,0)$, and let $e,f$ be input and output bits. Actual
integrality forces $e=B\pmod2$, since the slope numerator is odd and
the denominator is even. Put $d'=d+f-e$ and $k'=\max(-d',0)$.
Substituting the two actual branches gives the exact transition

$$
B'=\frac{3^{f+k'-k}B+32f3^{k'}-17e3^{\max(d',0)}}2.  \tag{1}
$$

The exponent is nonnegative and the numerator is even. For each input parity
the output bit specifies a source cylinder; it is not a free alteration of
the next output of one fixed integer.

At $d=0$ an equal-weight pair of length 10 has the carry action

$$
B'=\frac{3^O B+C}{1024},\qquad C=32C_Z-17C_U.        \tag{2}
$$

The exact table `carry_cover.json`, under the linked evidence's `assets/`,
has one row for each residue $b=0,\ldots,1023$. Each row specifies
$U,Z,O,C$, has $O\le6$ and $|C|\le328631$, and satisfies (1) throughout
and (2) at its endpoint. The checker recomputes all carries, all coefficient
paths, literal positive realizers, and the complete residue domain.

The table can be constructed directly: for each $b$, try ascending
$x\in[0,1023]$ with $17x+b\equiv0\pmod{32}$. Take the ten input bits of
$x$, provided their weight $O$ is at most six. For $y=(17x+b)/32$ take
its first five output bits, then append $O$ minus their weight ones followed
by zeros, provided the remainder is between zero and five. The first such
choice supplies the row. Every residue succeeds. Lifting $x$ by a multiple
of $2^{10}$ leaves its input word fixed and changes $y$ by $17\cdot32$
times that multiple, so the remaining five output bits can be realized.
This uses the odd unit 17. The row for $b$ applies also to $B=b+1024h$:
the final carry changes by $3^O h$ and each current input parity remains
the stipulated one. Formula (1) or coefficient induction proves this lift
for every integer $h$, not only the sample lifts in the checker.

The exact inequality

$$
729\cdot1115+328631<1024\cdot1115                 \tag{3}
$$

makes $[-1115,1115]$ invariant and makes $|B|$ strictly decrease outside
that interval. A finite exhaustive replay of this specified policy for all
2231 integers in the interval reaches $0$ or $-4$ in at most eleven steps.
This is the theorem-critical finite certificate; it is rechecked from its
inputs, not inferred from stored success output. The terminal escapes are

| Initial B | Input | Output |
|---|---|---|
| 0 | `0000011001` | `1100010000` |
| -4 | `00101101` | `10101100` |

Each ends at $(0,-15)$ by (1). Thus (3), finite integer descent, the core
certificate and these escapes prove the assertion for every integer $B$.
Every policy block has at most six ones in either word. Both escapes begin
with input zero, have input and output runs of length at most two, and end
with output zero; these facts are useful for bounding later depth envelopes.

For ordinary realization, append a five-one input guard at the final pole.
Any sufficiently large positive lift of the resulting input residue class
has terminal $P(x)\in\mathbb Z_{>0}$. The composed identity solved backwards
in $\mathbb Z_2$ gives the specified output word. The initial map has only
a power-of-two denominator, so its integral 2-adic value is an ordinary
integer; large lifts make it positive. Deterministic forward iteration then
justifies every division, including any intermediate ternary denominator.
This proves arbitrary large finite ordinary realizability and nothing about
one source following an infinite sequence of chosen controls.

The recurrence and table are specific to the coefficients 3, 1, 17 and 32.
For $qx+c$ they must be recomputed with that multiplier and additive term.
General word-control constructions can also exist for the cousins; this
reachability claim does not itself exclude their cycles or divergent behavior.
