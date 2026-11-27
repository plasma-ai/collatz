---
name: theory/g2_divergence/L4511_refined_ternary_source_pullbacks/_proof
title: "Refined ternary pullbacks — argument"
desc: "Exact source congruences and branch identities prove two strict original-source contractions; a whole D23 future supplies transfer."
tags: []
sources: []
created: 2026-10-26T20:22:08Z
updated: 2026-10-26T20:22:08Z
---

# Refined ternary pullbacks — argument

***

Use the [statement's](_index.md) conventions. For a bit word $W$ of
length $l$ and weight $a$, write its affine branch composition as

\[
 T_W(x)=\frac{3^a x+c(W)}{2^l},\qquad
 c(\varnothing)=0,\quad
 c(W0)=c(W),\quad c(W1)=3c(W)+2^l.
\]

An integer $x$ follows the literal word $W$ exactly when
$3^a x+c(W)\equiv0\pmod{2^l}$. This follows inductively by taking
the congruence modulo two and then dividing the first branch. Thus an
integer endpoint in an affine word identity forces the whole word; it
does not merely check its final value.

The input prefixes give

\[
 T^6(n)=\frac{243n+211}{64},\qquad
 T^9(n)=\frac{2187n+2219}{512}.
\]

The additional bits 11011 give the actual integer formula
$B(x)=(17x-75)/32$ at the chosen endpoint. Hence the targets are

\[
 Y_1=\frac{4131n-1213}{2048},\qquad
 Y_2=\frac{37179n-677}{16384}.
\]

For the two output words $V_1,V_2$ in the statement, direct use of the
carry recurrence gives the exact polynomial identities

\[
 T_{V_1}\!\left(\frac{35651584n-69920577}{43046721}\right)=Y_1,
 \qquad
 T_{V_2}\!\left(\frac{139264n-270459}{177147}\right)=Y_2.
\]

Their lengths and weights are respectively $(32,21)$ and $(27,18)$.
The retained checker recomputes both coefficients of each identity from
the displayed words, independently of the inverse search that finds them.

The denominators are $3^{16}$ and $3^{11}$. The respective congruences
$n=37502676\pmod{3^{16}}$ and $n=32076\pmod{3^{11}}$ make the
sources integral. Each target is an integer combination of the actual
input iterates. The preceding word-congruence fact therefore proves
literal output dynamics from that same integer $m$.

Both sources are $alpha n+\beta$, with

\[
 (\alpha,\beta)=
 \left(\frac{35651584}{43046721},-\frac{10657}{6561}\right)
 \quad\hbox{or}\quad
 \left(\frac{139264}{177147},-\frac{371}{243}\right).
\]

In both cases $0<\alpha<1$, $\beta<0$ and $31\alpha+\beta>0$.
The first five input bits are ones, so $n\ge31$ and $0<m<n$.
The least joint parity/congruence fixtures are

| formula | $n$ | $m$ | target |
| --- | ---: | ---: | ---: |
| (i) | 77650740639 | 64310865919 | 156628520302 |
| (ii) | 1339440543 | 1053000319 | 3039493405 |

These fixtures verify a finite cylinder, not an infinite D23 future.
Under the entire-tail hypothesis, every input return of depth two or
three expands a positive value by a factor at least $9/8$ and adds a
positive constant. The input tail is divergent. L4500 gives a literal
divergent B orbit with bounded odd runs, hence H2, at either target.
The finite prefix from $m$ preserves divergence and H2. Minimality of a
hypothetical divergent H2 source then gives a contradiction on the stated
domains.

Appending any intervening literal B word also reaches a later point of
the same transformed orbit with the same $m$ and the same source guard.
It does not require repaying the source inequality.

## Controls and scope

With the signed $3x-1$ branches and the corresponding signed B recipe,
the constant residuals of the two identities are
$-16990700211/2147483648$ and $-591493833/67108864$.
With $5x+1$, B has leading coefficient $-563/32$, and both identities
fail. The formulas use the positive ternary carries, not just parity-word
counts. Neither guard is inferred from H2, and these two accepted
arithmetic progressions do not constitute a covering argument.
