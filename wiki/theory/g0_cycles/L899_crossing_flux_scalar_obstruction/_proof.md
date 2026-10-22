---
name: theory/g0_cycles/L899_crossing_flux_scalar_obstruction/_proof
desc: |
  Exact reconstruction of four crossing overlap tables at (24,14)
  and the two incompatible real-coefficient constraints they impose.
tags: []
sources: []
created: 2026-10-21T00:31:17Z
updated: 2026-10-21T00:31:17Z
---

# theory/g0_cycles/L899_crossing_flux_scalar_obstruction/_proof

***

Use the notation of the [claim](_index.md). There are
`binom(10,6)=210` left words and `binom(12,7)=792` right words,
so the product denominator is `N_a=166320`.

Direct composition of the literal carry gives

\[
\begin{aligned}
 S(0u1v)&=2(6561S(u)+2239488+2048S(v)),\\
 S(1u0v)&=3^{13}+4374S(u)+4096S(v).
\end{aligned}
\]

The modulus `D` is odd and
`2*6794285=D+3^13`. Dividing by two modulo `D` proves the two
actual closing-law formulas on the card. No translated target or
replacement modulus is involved. The strip assertions follow from
`7*14>4*24` and `2*3^14<=2^24`, the latter also proving the
deep-conductor assertion.

For a level `s` and interval size `n`, let `P^+_(s,n)`, respectively
`P^-_(s,n)`, be the sum of the left and right occupancy counts
multiplied together over intervals of that size. Complete enumeration
of the two half-word domains yields:

| `s` | `n : P^+_(s,n)` | `n : P^-_(s,n)` |
| --- | --- | --- |
| 13 | `1464:18, 1465:3` | `1464:15, 1465:5` |
| 14 | `732:13, 733:1` | `732:13, 733:1` |
| 16 | `183:4` | `183:7` |
| 17 | `91:3` | `91:2, 92:2` |

The table can be reconstructed by the exact carry recurrence:
starting at the single empty carry zero, appending a zero keeps
`S` and appending a one at position `i` replaces it by
`3S+2^i`. Retain the desired final weight, apply the three affine
maps from the card, and put residue `x` into cell
`floor(((x+1)2^s-1)/D)`. That cell's size is
`floor((i+1)D/2^s)-floor(iD/2^s)`. These finite domains and the
four exact tables are the retained computational inputs.
The evidence additionally compares the generated carries against
the defining sum over positions for every word in both domains.

The normalized values follow without rounding:

\[
 Q^\pm_s=\frac D{N_a}\sum_n\frac{P^\pm_{s,n}}n.
\]

Put `a=Q^+_(s+1)-Q^+_s` and `b=Q^-_(s+1)-Q^-_s`.
The proposed nonincrease is exactly `b+theta(a-b)<=0`.
For `s=13`, the table gives `a-b<0` and

\[
 -\frac b{a-b}=\frac{8591495}{1075311}.
\]

For `s=16`, it gives `a-b>0` and

\[
 -\frac b{a-b}=-\frac{4187}{4323}.
\]

The first threshold is positive and the second negative, so the
required lower and upper constraints are incompatible. This proves
the stated failure for every real fixed coefficient. No assertion
about a coefficient varying with scale or an eventual growth bound
is made.
