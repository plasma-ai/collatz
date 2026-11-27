---
name: research/models_computation/native_offset_descent/closed_decoders/delayed_limits
title: "Exact limits and repairs of delayed block decoding"
desc: "A prime-eleven repair, completed signed-tail tests and a residue-only obstruction delimit the live coupled-word construction."
tags: []
sources: []
created: 2026-10-28T13:45:00Z
updated: 2026-10-28T13:45:00Z
---

# Exact limits and repairs of delayed block decoding

Here $A=(1,2)$, $B=(1,2,4)$, and an ordinary macro cut is $x=48w-5$.
All symbolic statements below are author-recorded. The finite tests
have exactly the displayed domains.

## A prime-eleven conditional repair

The map

$$
H_{11}(x)=\frac{89x+5}{88}=\frac{534}{11}w-5
$$

has exact word substitutions $A\mapsto A$ and $B\mapsto(2,1,4)$.
At ordinary cuts its target is ordinary exactly when $11\mid w$.
The condition propagates under $w\mapsto9w/8$ and
$w\mapsto(27w+11)/128$. Closure gives $Dw=11K$ for an integer K;
hence $11\nmid D$ suffices, whereas resonance needs the quotient
condition $11\mid w$ itself.

Let U be the largest source macro cut. A increases positive cuts,
so U is an input to B. Both source block maxima are $(9x+5)/2$,
giving $M=(9U+5)/2$. Every target A peak is four times its ending cut.
The target $(2,1,4)$ peak is $(27y+29)/8$, which is at most $4y$
for $y\geq29/5$, as holds at all ordinary cuts. Therefore

$$
M'\leq4H_{11}(U)<M,\qquad M-4H_{11}(U)=\frac{5(U+5)}{11}.
$$

The preserved type with $E<2n$ excludes a terminal target. This is a
conditional ordinary descent on the entire A/B language when $11\mid w$.
For u A blocks and v B blocks,
$11\mid D$ exactly when $u\equiv v\pmod{10}$.

At the rational word $BA^{11}$, the source w is an 11-adic unit.
The map $H_{11}$ gains denominator eleven. In contrast,
[[theory/models_computation/L9698_integral_delayed_block_descent/_index|L9698's integral delayed map]]
retains the denominator and gives

$$
x=\frac{1391644034717}{22929365303}
\longmapsto\frac{1328881915499}{22929365303},\qquad
M=\frac{6319721569484}{22929365303}
>\frac{5315527661996}{22929365303}=M'.
$$

Large rational labels do not remove the residue issue. For grouped
$A^uB^v$, its cut is reconstructed by

$$
w=\frac{11\,8^u(128^v-27^v)}
 {101(2^{3u+7v}-3^{2u+3v})}.
$$

At $(u,v)=(5853,443)$, all labels exceed 100 and w is an 11-adic
unit. More generally A/B rational words can have arbitrarily large
common label floors: choose positive u,v with
$v(7-3\log_2 3)-u(2\log_2 3-3)>0$ tending to zero, and use
$N\geq3^n-2^n$. The ratio of the two coefficients is irrational,
so irrational rotation supplies such choices. The smaller exact
fixture $(u,v)=(66,5)$ already has every label above 100.
Neither fixture is an ordinary cycle.

## Integral scales: what decoding and height separately reject

For even $J>0$, put $H_J(x)=J(x+5)/48-5$.
The transformed numerator of a block P is

$$
N'_P=\frac{J}{48}(N_P+5D_P)-5D_P.
$$

For B this is $11J-505$. Among even $0<J<54$, only J=48 gives
a positive single-B decoder; it is the identity. J=54 gives
$(4,1,2)$, an A time shift that preserves whole-cycle height.
For $A^jB$ the numerator is
$(11J-640)8^j+135\,9^j$. Whenever peeling survives its first pair,
that pair is forced to be $(1,2)$ and leaves the expression with
j reduced by one. If B fails for that even J, prepending any number
of A's therefore cannot repair it.

The finite test of $BA^jB$, $0\leq j\leq80$, even $6\leq J\leq52$,
finds only $(J,j)=(40,6),(52,0)$ beyond identity. Their respective
target production lines are

$$
\frac{645700815w-22149377}{1048576},\qquad351w-29,
$$

both above the source-block maximum $216w-20$ for $w\geq1$.
Appending $A^{20}$ and $A^{26}$ respectively gives positive rational
closed witnesses of type $(58,92)$ with strict complete height increases.
This bounded test does not exclude other couplings.

[[theory/models_computation/L9699_signed_preimage_decoder/_index|L9699's signed return and count criterion]]
decides every A tail for each fixed block whose signed path completes.
For BB, all even $2\leq J\leq52$ complete without an unresolved cap.
The only successful scales and tail thresholds are
$J=44,j\geq1$; $J=48,j\geq0$; $J=52,j\geq0$.
The first and last have whole-height-increasing productions
$(891w-85)/2$ and $351w-29$; J=48 is identity.
At J=46 the signed preimage enters 1, so no A tail works.

This failure does not prohibit coupling: BBAB at J=46 succeeds with
the fully charged L9698 row. In the separate finite middle-gap test
$BBA^jB$, $1\leq j\leq12$, J=46, only j=1,8,9 decode after some A
tail. Their first tails are respectively 0,2,2; the latter two fail
the height envelope. The all-tail conclusion applies to each fixed
tested j, not to every possible middle gap or adjacent-B cluster.

## A precise obstruction to residue-only affine rounding

The natural rounded states

$$
y=\frac{534w+r_s}{11}-5,\qquad
r_s\equiv-6s\pmod{11},\quad -22<r_s<0,\quad r_s\text{ even},
$$

have only two admissible A transitions, no B transition and no
$A^{10}$ transition. The obstruction extends beyond those particular
representatives, within the following explicitly restricted model.

The state is only $s=w\bmod11\ne0$, and its cut map is
$(\kappa_s w+r_s)/11-5$ with integers $\kappa_s,r_s$ and
$11\nmid\kappa_s$. Each edge is required to be an identity of affine
functions, represented by a positive word. Ordinary integrality makes
$r_s$ nonzero modulo eleven. Under A the residue is multiplied by 8,
of order ten. A closed ten-A state path would have slope $(9/8)^{10}$,
forcing type $(20,30)$, and fixed point $r_s/11-5$.
A positive word at that type has a negative fixed point. Negation
would give a positive signed 3x-1 cycle of reduced denominator eleven
and exponent ratio $3/2$.

There is no such signed cycle of any period. Scale to positive odd
numerators U for $3U-11$. If the least U were at least 65, then
$(3-11/65)^2=(184/65)^2>8$ and multiplication of the cycle equations
would force $E/n>3/2$. A possible minimum is therefore one of the
eighteen odd numbers from 5 to 63 coprime to three and eleven.
Exact native paths give:

$$
\begin{gathered}
5\to1,\quad7\to5,\quad13\to7,\quad17\to5,\\
19\to23\to29\to19,\quad23\to29\to19,\quad25\to1,\quad29\to19,\\
31\to41\to7,\quad35\to47\to65\to23,\quad37\to25,\quad41\to7,\\
43\to59\to83\to119\to173\to127\to185\to17,\\
47\to65\to23,\quad49\to17,\quad53\to37,\\
59\to83\to119\to173\to127\to185\to17,\quad61\to43.
\end{gathered}
$$

Every path ends below its proposed minimum except the cycle
$(19,23,29)$, which has type $(3,4)$ and ratio $4/3$.
The argument retains that cycle; it excludes only ratio $3/2$.

Every ordinary A/B cycle contains at least eleven consecutive A blocks.
Indeed w is positive integer at each cut, so a B multiplier is
$27/128+11/(128w)\leq19/64$. If $u\leq10v$, then

$$
1\leq(9/8)^u(19/64)^v<1,
$$

since $19\cdot9^{10}<64\cdot8^{10}$. Thus $u>10v$, and one A run
has length at least eleven. On a resonant source with w an 11-adic
unit, the ten-A state obstruction applies.
It does not cover richer states, nonlinear maps, equalities at one
specific source value, or rules grouping A runs with B's before decoding.

Fixed offsets $(x-1)/2$ and $(x+3)/2$ on $A^jB$, $0\leq j\leq80$,
also fail the finite positive-decoder test. No all-j assertion is
inferred from that absence.

## Native controls and the open selector

The exact signed cycles through 5 and 17 have words $(1,2)$ and
$(1,1,1,2,1,1,4)$ and complete maxima 20 and 272. Signed shadows may
reach either; arriving at a known cycle does not dispense with the
required return counts. The coefficient-five cycles through 13 and 17
have words $(1,1,5)$ and $(1,3,3)$ and complete maxima 416 and 216.
The same-type neighbor $33\to17$ is a genuine one-off descent, while
the cycle through 17 has no successful same-type neighbor at any phase.
Terminal coefficient-three repetitions remain at height four.

These controls rule out extending the conditional suppliers by
coefficient-independent reasoning. The new positive construction uses
the source's coefficient-three, offset-one ordinary lattice and exact
whole-height inequalities. No universal coverage statement is proved.
