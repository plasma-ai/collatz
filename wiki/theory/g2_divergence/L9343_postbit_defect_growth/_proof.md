---
name: theory/g2_divergence/L9343_postbit_defect_growth/_proof
title: "A four-unit defect and its next literal return"
desc: "An exact congruence fixes the two ordinary histories; a state-sized next defect outruns every fixed monomial normalization."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# A four-unit defect and its next literal return

***

This is an author-recorded proof. Write $A=61\,3^h$.
The exact congruences

$$
61\,3^{6894}\equiv71509\pmod{2^{18}},\qquad
3^{65536}\equiv1\pmod{2^{18}}
$$

give $8A-1\equiv572071\pmod{2^{21}}$ for every stated $h$.
Both originals have $h$ initial odd steps, reaching
$N=8A-1$ and $M=4A-1$. Their next literal words are

$$
w=1110110\,1101110\,1101110,\qquad v=11001111111.
$$

The residue 572071 is the legal input cylinder for $w$, and its
half-prefix residue gives $v$. These small word maps and both full
base histories are checked in the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/ordinary_returns/evidence/_index|finite evidence]].
Applying their initial segments gives

$$
x=T^{10}(N)=\frac{2187A+89}{128},\quad
y=T^9(M)=x+4,
$$

$$
x'=T^7(x)=\frac{243x+251}{128},\quad
y'=T^2(y)=\frac{9x+41}{4}.
$$

The return input word is $1110110$ and the output word is $11$.
All denominators divide their numerators on these cylinders.

## Clocks, price and first crossings

The original bit lengths are $h+9$ and $h+8$. Thus both cuts
$h+10,h+9$, and the next cuts $h+17,h+11$, are strictly beyond
the corresponding bit boundaries. No later original digit is free.

The values on the output word before its cut 9, written as
$(\alpha A+\beta)/2^r$, have slopes

$$
4,\ 6,\ 9,\ 9/2,\ 9/4,\ 27/8,\ 81/16,
\ 243/32,\ 729/64.
$$

Their additive constants are at most $179/64<3$. Each slope is
less than 12, whereas $x>17A$ and $A\ge1$. Hence each value is
less than $x$, and $y=x+4$
is the first crossing after the common prehistory. Next,
$y<x'$, $T(y)=(3x+13)/2<x'$, and $T^2(y)=y'>x'$.
For example the middle inequality is $51x>581$; the other
inequalities follow directly for $x\ge128$. Our $x$ is much larger.
Both selected values and clocks therefore grow.

During the initial odd run the input's odd part is successively
$61\,3^a$. Every partial GE block has multiplier at least one and
nonnegative deposit. Until the last specified endpoint, its depth is
at most three, since the remaining literal word reaches a zero within
three letters. Thus the odd part in this window is at least
$(N+1)/8=61\,3^h>61$. In particular neither return cut lowers the
original price $(61,h+3)$. The endpoint after all 21 prescribed letters
is not needed for the family argument; its price is checked for the base.

## Defect growth and the strongest monomial repair

Subtraction gives

$$
g'=y'-x'=\frac{45x+1061}{128},\qquad
\frac{g'}{x'}=\frac{45x+1061}{243x+251}>\frac4x.
$$

For the last inequality the difference after clearing denominators is
$45x^2+89x-1004>0$ for $x\ge4$. The base $x$ has 10937 bits,
and $g'$ has 10936 bits.

Fix any real exponents in the statement. Since the two literal return
words add respectively five and two odd steps, the ratio is exactly

$$
\frac{\Phi'}{\Phi}
=\frac{g'}4
 \left(\frac{x'}x\right)^a
 \left(\frac{y'}y\right)^b
 2^{7c+2d}3^{5e+2f}.                            \tag{1}
$$

As $h\to\infty$, $x\to\infty$, $x'/x\to243/128$ and
$y'/y\to9/4$. All factors after $g'/4$ tend to a finite positive
constant, whereas $g'$ is proportional to $x$. Thus (1) tends to
infinity. A positive multiplicative factor depending only on the fixed original
pair cancels. The same argument applies to any fixed positive power of
$g$. In particular division by a fixed power of $x$ cannot repair this
local descent assertion.

## Full-future base check and controls

For $h=6894$, evaluation through L9336's finite cutoff, with exact
1,2-tail handling, gives the full values

| cut | $D(x)$ | $D(y)$ |
| --- | ---: | ---: |
| 6904/6903 | 9 | 6 |
| 6911/6905 | 9 | 1 |

The input first loses original price at 58493. These full-future
certificates show that a local gap-decrease assertion can fail even
with $D\le9$ at both ends. They do not give uniform depth control over
the infinite $h$-family, which the monomial statement does not assume.

Signed three and native five take an even step after the first odd
step of these same original integers, so they fail the common long odd
prehistory used here. Literal native histories at all displayed cuts
are retained. The ternary depth cutoff relies on $27<32$ and is not
transferred to five. No exclusion of a native control is asserted.
