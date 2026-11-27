---
name: research/cofactor_approximation/donor_extensions/rational_entries
title: "Exact ordinary entrances and the remaining arithmetic selection"
desc: "Finite rational entries have explicit price and clock criteria, but the useful all-parameter encounter is still unproved."
tags: []
sources: []
created: 2026-10-28T11:10:00Z
updated: 2026-10-28T11:10:00Z
---

# Exact ordinary entrances and the remaining arithmetic selection

***

Use the parameters of the [[research/cofactor_approximation/donor_extensions/_index|actual donor construction]], and let
\(X_D=A/3^D-1\), \(e=H+D\). The
[[theory/models_computation/L9249_rational_companion_entrance/_index|entrance theorem]]
provides a first ordinary integer \(M_D\), with counts \(a_D=D,b_D\)
and \(M_D+1=(A+C_D)/2^{b_D}\). It proves finite entry, not convergence
of the later ordinary trajectory.

## Exact price and completed clocks

The necessary and sufficient ordinary price is

\[
A+C_D<2^{b_D}(n+1).
\]

Dropping \(C_D\) gives only the necessary inequality
\(b_D>\log_2(A/(n+1))\). It must not replace the full price test.

For paths actually completed at zero, put \(J=b-2a\). Formal absorption
of \((Z,X_D)\) occurs if and only if

\[
J(Z)-2H=b_D+J(M_D).
\]

Indeed the completed rational clock is \(b_D-2D+J(M_D)\); the difference
from \(J(Z)\) must be \(2(H+D)\), so \(D\) cancels. Conversely the
identity gives completed binary clocks of the same parity. Padding by
\(u\) at zero makes both binary clocks equal and the ternary counts differ
by \(H+D\). Their ordinary endpoint identities then give the same affine
constant. This is an all-depth decision only for completed paths; it assigns
no clock to an unfinished trajectory.

For \(A\equiv1\pmod4\), the first \(p\) from \(A/3^{2j-1}-1\)
and first \(u\) from \(A/3^{2j}-1\) have the same \(v=x+1\) value

\[
\frac{A+3^{2j-1}}{4\cdot3^{2j-1}}.
\]

Thus their first ordinary donor and binary entry clock coincide. Adjacent
depths cannot be treated as independent choices. All normalized \(A_h\)
satisfy this congruence.

## Exact retained-cofactor algorithm

At an odd numerator \(A\) and remaining denominator exponent \(D>0\),
let \(\epsilon=1\) if the native even branch is \(u\), and zero if
it is \(p\). Put \(q=D-\epsilon\) and \(K=v_2(A+3^q)\ge2\).
The even step and following odd run give two cases:

\[
\begin{cases}
M+1=(A+3^q)/2^{q+2},\quad b_{\rm block}=q+2,
&K\ge q+2,\\
(A',D')=((A+3^q)/2^K,\ q-K+2),\quad b_{\rm block}=K,
&K<q+2.
\end{cases}
\]

To derive this, after the even letter the numerator is
\((A+3^q)/4\) over \(3^q\). Each following \(o\) divides that
numerator by two and removes one denominator factor three. There are
\(K-2\) available even-numerator steps, unless ordinary entry at \(q\)
steps occurs first. A \(p\) block with \(K=2\) can leave \(D\)
unchanged, but its repeated \(p\) run is finite by the entrance proof.
This is an auxiliary denominator descent, not descent of the original
integer's actual successor pair.

Initially \(A_h\equiv5\pmod8\), so \(q\) is odd. The unique odd
2-adic root \(3^{\theta_h}=-A_h\) gives
\(K=2+v_2(q-\theta_h)\). The limiting root is
\(\theta=-\eta-3\), since \(3^{\eta+3}L=-1\). The exact cofactor
valuation and the isometry of the odd exponent component give

\[
v_2(\theta_h-\theta)=v_2(A_h-L)-2=h.
\]

These are **negative** even integer approximants \(-q-3\) to \(\eta\).
The one-sided positive approximation question does not control them;
a reflected or two-sided bound is an additional input. Moreover the next
\(A'\) need not be a normalized cofactor and may not admit a root in the
same power-of-three component. No common center or useful all-block height
gain is established.

## Finite tests and the repair they select

All 49 actual entries for even \(h=2,\ldots,14\), at depths
\(\lceil r/4\rceil,\lceil r/2\rceil,r,2r,3r,4r,5r\), satisfy the
guaranteed price. Nine odd-unit cases \(h=2,4,6\), \(u_0=1,3,5\),
do too. Independent Fraction replay on the 420 pairs of odd
\(1\le A<64\), \(3\nmid A\), \(1\le D\le20\), finds exactly
the two excluded traps \(A=1,D=1,2\). The block algorithm agrees with
single-letter evaluation in 2080 additional small cases and all 49 actual
entries.

Each target and donor in these complete bands was run to zero, so the
formal-failure counts are permanent rather than capped:

| \(h\) | Depths \(\lceil r/4\rceil\le D\le5r\) | Distinct donors | Formal captures | Meetings before target descent |
| --- | --- | --- | --- | --- |
| 2 | 15 | 6 | 0 | 0 |
| 4 | 72 | 15 | 0 | 0 |
| 6 | 300 | 30 | 0 | 0 |
| 8 | 1212 | 60 | 0 | 0 |

The seven selected depths for each of \(h=10,12,14\) likewise give zero
formal and pre-descent meetings. This refutes universal all-\(h\) formal
occurrence in the coarse band, not eventual occurrence or convergence.

Exact individual pricing for all \(1\le D\le\lceil r/4\rceil\) gives:

| \(h\) | Tested depths | Priced entries | First priced \(D\) | Formal captures | Meetings before descent |
| --- | --- | --- | --- | --- | --- |
| 2 | 1 | 1 | 1 | 0 | 0 |
| 4 | 4 | 4 | 1 | 0 | 0 |
| 6 | 16 | 16 | 1 | 0 | 0 |
| 8 | 64 | 48 | 11 | 0 | 0 |
| 10 | 256 | 172 | 77 | 10 | 0 |
| 12 | 1024 | 664 | 353 | 50 | 0 |

The retained full certificate at \(h=10,D=77,e=89\) has a 3073-bit
ordinary donor, entered at binary clock 161. After padding both completed
paths, their common binary clock is 15560 and ternary counts are 7765 and
7854, with the same affine constant. Its meeting follows literal descent.
It validates the high-excess consumer, not a new universal supplier.

The [[theory/models_computation/L9250_formal_capture_depth_bound/_index|pre-descent
bound]] forces exponentially many nonodd letters for the uniformly cheap
band. For an earlier exactly priced candidate it also requires
\(D\le1+\log_3(2L_TA/(n+1))\) when \(L_T\le(n+1)/2\).
The next problem is to make this necessary depth condition intersect the
actual entry-price condition and an attained formal excess, or to supply an
asynchronous encounter. These are coupled arithmetic conditions, not random
independent choices. No uniform selection theorem is held.

## Native controls and integrality

In the native shortcut \(3x-1\) map, positive rationals \(5/3,11/3\)
enter integers two and five, whose orbits belong to distinct cycles through
one and through five and seven. For \(5x+1\), the rationals \(207/5\)
and \(107/5\) enter 104 and 54, in distinct cycles through
\(13,33,83\) and \(17,43,27\). These exact controls show why finite
ordinary entrance does not force common orbit. Price below the same original
is an additional constraint, and even price does not imply occurrence.

All retained evidence uses actual \(A_h\), or a justified residue for a
specified finite word followed by an exact integer affine identity. Rational
prehistory, density, and independent representatives never replace the
original positive integer or its eventual paying donor.
