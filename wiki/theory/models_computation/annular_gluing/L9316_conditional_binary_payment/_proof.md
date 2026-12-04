---
name: theory/models_computation/annular_gluing/L9316_conditional_binary_payment/_proof
title: "Conditional binary-bank payment"
desc: "A source-height clock, bounded carry, and exact falling-tail costs establish the stated stopped path without bank renewal."
tags: []
sources: []
created: 2026-10-28T15:00:00Z
updated: 2026-10-28T15:00:00Z
---

# Conditional binary-bank payment

***

## The initial binary clock

If N>=2 complete native binary blocks occur, begin the y dictionary at
the endpoint n_1 of the first block. The remaining N-1 blocks give N-1
legal y steps, hence N-2 signed steps. Their initial signed source is

\[
 k=\frac{115n_1+251+36\delta}{4608},\qquad
 n_1=\frac{243m+b}{128},\quad b\le287.
\]

Since delta<=1, substitution gives k<=m+3 for m>=1. GH therefore gives
64^(N-2)<=m+3 and N<=Ncap. An infinite binary prefix is impossible
under the same hypothesis. A partial block and the first incompatible
edge require at most five further odd steps, so the exit time T satisfies

\[
 T\le5(Ncap+1).
\]

The bound also covers zero or one complete block. Stop immediately if 1
is reached; no later expense is asserted.

## Mass and integer height through the exit

At every accepted partial binary block, x<=1. Each complete block has
scale128/243 and carry at most 287/243. Its positive partial carries
are bounded by those of its symbolic completion. The geometric sum
from L9307 thus gives E<287/115 at every accepted prefix, including
partial blocks. The first incompatible odd edge adds x/3 to E, so

\[
 S=m+E<m+\frac{287}{115}+\frac13<m+3.
\]

At its positive integral endpoint, including n=1,

\[
 S+x=S(1+1/n)\le2S<2(m+3).
\]

This bounds all earlier funded masses as well. Every native odd step
increases j by at most one because (3n+1)/2<=2n. Consequently

\[
 s+8j(n_s)\le9s+8J\le45(Ncap+1)+8J
\]

through the exit. The estimate uses the actual starting height J and
the same original scale throughout.

## Falling tail, terminal singleton and one rise

At an exit above 1 set W_exit=x(n-1)<m+3. For valuation a,

\[
 W_{s+1}-W_s=x_s(4-2^a)/3.
\]

Thus W is nonincreasing on the falling tail a>=2. At a nonterminal
odd state n>=3, x(n+1)<=2W_exit. If a falling edge reaches 1, its
predecessor is odd n>=5 and 3n+1=2^a, giving terminal mass at most
8W_exit/3. This prices the singleton without dividing by n_next-1.
One optional a=1 edge preserves x(n+1) exactly. All masses on the
stopped extension are therefore less than 3(m+3).

Three falling edges give n_new-1< (n_old-1)/2. Odd integrality forces
n_new<n_old/2, so j drops by at least one. A remainder of at most two
falling edges does not increase j. Hence the entire tail increases
s+8j by at most 2. It is finite by positive integer descent. A following
a=1 edge adds at most 9 further units. These are the falling inequalities
proved in L9306, used here without its separate mixed-language hypothesis.

Throughout this continuation,

\[
 s+8j(n_s)\le45(Ncap+1)+8J+11,
 \qquad S_s+x_s<3(m+3).
\]

The stated K leaves a spare unit, hence H_s>=S_s+x_s. Its exact
decrement is 1+8 Delta j by definition. L9283 supplies the compatible
center and liability lift within this finite funded domain. No claim is
made for unfinished climbs extending beyond the final rise.

## Controls and limitations

The native source coset and GH are essential inputs. The normalized mass
calculation alone cannot pay infinite time. On the native 3n-1 cycles
through 5,17 and5n+1 cycles through 13,17, the analogous unrestricted bank
fails with the following exact clock values:

| Map | Original | One-lap D | K | Laps | Time plus 8j |
| --- | --- | --- | --- | --- | --- |
| 3n-1 | 5 | 4 | 187 | 86 | 188 |
| 3n-1 | 17 | 2224 | 239 | 30 | 242 |
| 5n+1 | 13 | -36 | 219 | 66 | 222 |
| 5n+1 | 17 | -48 | 239 | 70 | 242 |

These disprove an unconditional extension to those maps, not the native
conditional theorem. No skip-free assumption for the five map is used.
The same-original construction tests do not remove the uniform GH gap
or establish subsequent renewal.
