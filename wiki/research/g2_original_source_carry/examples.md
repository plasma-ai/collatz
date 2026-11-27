---
name: research/g2_original_source_carry/examples
title: Finite return repairs and their limits
desc: Twelve actual return certificates, the three-source 333 escape, all-odd acquisition
  failure, and the translated negative-carry repair.
tags: []
sources: []
created: '2026-10-27T18:00:00Z'
updated: '2026-10-27T18:00:00Z'
---

# Finite return repairs and their limits

***

All proofs and computations on these pages are author-recorded, tier 0.
No independent review or formal verification is asserted. A theorem whose
hypotheses include a carry-return condition proves the conditional implication
only; none of these pages supplies that condition for every divergent H2 orbit.

For the positive shortcut map $T$, write $x_t=T^t(n)$,
$y_t=T^t(y_0)$, $z_x(t)=x_t+1$ and $z_y(t)=y_t+1$. Let $O_x(t)$ and
$O_y(t)$ count odd steps before clock $t$, and put $\Delta_t=O_y(t)-O_x(t)$.
For any fixed $a_0>0$ define the actual coordinates

$$
a_t=a_0 3^{\Delta_t},\qquad z_y(t)=a_tz_x(t)+b_t.
$$

These coordinates always refer to the same two ordinary positive integers.
With their actual parities $\epsilon_t,\eta_t$, substitution into
$z'=3^\epsilon z/2+(1-\epsilon)/2$ gives

$$
a_{t+1}=a_t3^{\eta_t-\epsilon_t},\qquad
b_{t+1}=\frac{3^{\eta_t}b_t+1-\eta_t-a_{t+1}(1-\epsilon_t)}2.
$$

Set $d(x)=v_2(x+1)$, $J(x)=2^{d(x)}\operatorname{oddpart}(x+1)^9$, and
$D(x)=\sup_{s\ge0}(3d(T^s(x))-2s)$. The last supremum is finite:
$z(T^sx)\le(3/2)^sz(x)$ and $27<32$. H2 means cofinal pd clocks of
bounded depth; a clock at $x$ is pd when $D(x)=3d(x)$.

## Finite returns

Twelve retained return certificates are replayed on positive completions,
with the original source unchanged and n prescribed to be zero or one modulo
three. The certificates pass for 22,333,334,34,433,434,44, a depth-five or
depth-six excursion, two or three even steps, and depth one. Return lengths
are 12--29, the count defect at the final graph anchor is exactly zero,
and both affine coordinates agree throughout. The 24 new inputs have full
D(n)=9 or 12; their paid sources have full D=9 or 15.

This confirms that one forbidden edge is not an obstruction to a changing-count
return. It proves neither that a prescribed actual continuation takes that
return nor that the arbitrary original has infinitely many such returns.
Longer finite extensions do not supply a universal continuation.
## A shared three-source escape

Let P be the depth word `(4,2,3,2,4)`, i.e. the parity word
`11110110111011011110`, of length 20 and weight 15. Follow it by R depth-three
returns. Every source in this cylinder has the following original bank:

    m43=(129n-239)/256 = T^2(H4(n)),
    m23=(23n-25)/32 = C4(n),
    m17=(1377n-1295)/2048 = T(B2(T^5(n))).

The displayed formulas define the sources; they agree with the restricted recipes of L4500. Their fixed original price map is:
m43 has the price proved by the full guard; m23<n has depth four; m17<n has depth
five against d(n)=4. Positivity and all finite cuts are forced by the initial
`4,2,3,2` guard. No price is paid at a later input.

For synchronous bookkeeping against original n, use auxiliary y0 and cut r:

| Bank member | a0 | b0 in z | r |
| --- | --- | --- | --- |
| m43 | 43/64 | -5/4 | 2 |
| m23 | 23/32 | -1/2 | 0 |
| m17 | 1377/1024 | -103/64 | 1 |

The exact rational input shadow of `P (1110)^infinity` is

    n*=-9700235/5845851,

obtained by pulling the fixed point -19/11 of 1110 back through P. Its three
output shadows are, respectively,

    -15742829/5845851, -11539115/5845851, -252310/72171.

Their actual rational shortcut orbits have the following eventual cycles:

* first: `4/11,2/11,1/11,7/11,16/11,8/11`, word 001100;
* second: the same cycle from 16/11, word 000011;
* third: `31/11,52/11,26/11,13/11,25/11,43/11,70/11,35/11,
  58/11,29/11,49/11,79/11,124/11,62/11`, word 10011101011100.

The input density is 3/4, the first two output densities are 1/3 and the
third is 4/7. Thus their odd-count defects at a common clock t are

    Delta43=-5t/12+O(1),
    Delta23=-5t/12+O(1),
    Delta17=-5t/28+O(1).

These shadows only calculate forced finite prefixes. If the ordinary n has
the first L input bits, its affine output has the corresponding rational
shadow's first L-6, L-5, or L-10 output bits. Hence, for every fixed box,
large enough R forces all three **actual fixed sources** out of it during
that same finite input prefix. This is an exact unbounded-R conclusion, not
an entropy estimate.
Passing from an auxiliary y0 to its paid fixed cut m changes a synchronous
odd count by at most a constant depending on that cut. It therefore preserves
these linear deficits; the assertion is about the paid originals themselves.

The finite prefixes have ordinary positive pd completions with n=0 or 1 mod3.
For any such prefix w of length L and weight O, choose

    c=floor(bitlength((5*3^O+1)^3)/2)+2,
    M=L+c,
    n=seed(w 0^c)+h*2^M,  h in {1,2,3},

with h selecting the desired residue modulo three. The terminal value is
less than 5*3^O, so `(T^M n+1)^3<2^(2M)`. The universal future growth
bound at M makes every later contribution to the original D negative.
All prefix depths are at most four and the first is four; the zeros have
depth zero. Therefore the **whole** D(n) is exactly 12.

Throughout w, every actual input value is at least n: every unit-gap return
of depth at least two expands, including its final even step. Every depth
there is at most four. Thus `J(T^t n)>=J(n)` throughout the displayed
escape prefix. These examples satisfy the finite forward floor, not full
minimality among all divergent H2 originals.

The exact new checks use R=4,12,32,80,160 and both ternary classes. For
R=160 the minimum observed defects are -266,-269,-117 for the three
sources. Every original price and full input D check passes. Full output
D in these finite examples is 15,12,15; this is not a cofinal-exit theorem
for a fixed original.

**What failed.** Escape cannot be prohibited from the finite pd, ternary,
and forward-J-floor conditions used here. This particular three-source bank
does not cover even all such long prefixes by bounded states. The examples
do not satisfy the divergent-minimum premise and do not refute the unrestricted
supplier, a larger original bank, later returns, or unbounded-state transfer.
## The all-odd acquisition test

At the end of P put `x=T^20(n)` and try to acquire the source
`y=B3(x)=(17x-55)/32`, which would follow the constant-three language.
This is a different original-source choice, so its price must be recalculated.
In z coordinates,

    z_x=(3^15 z_n+8698160)/2^20,
    lambda=3^15/2^20=14348907/1048576,
    y+1=(17z_x-40)/32.

The last input depth four gives `z_x=1/2 mod81`. Hence `v3(y+1)=2`
exactly. The maximum consecutive odd inverse lift has

    m+1=(17z_x-40)/72,  d(m)=3.

For every positive input in this cylinder, `m+1>3(n+1)`; the comparison
already follows at n+1>=16 from `17lambda-216>40/16`. Consequently
`J(m)/J(n)>256*3^9`. It cannot pay.

At the other essential output phase, `T^2(y)+1=(51z_x-56)/128`, its depth
is three and its ternary valuation is zero; it is also more than three
times n+1 and unpaid. All four phases of the repeated B3 output word 1011
reduce under maximal consecutive odd inverse lifting to these two bases.
Every further input three-return increases x, preserves the exact valuation
two in the first base, and only increases these prices. Thus waiting farther
along this tail does not repair this all-odd acquisition.

The shared exact evidence checks the guards, original prices and literal
joins at R=0,1,4,12,40. A mixed inverse word is not ruled out. No mixed-word
donor or all-word price obstruction at this precise phase is provided.
Results about another endpoint, a larger odd-part allowance, or a minimum
stable for arbitrarily large exponents do not supply this fixed-J_9 price.

## A translate with unbounded count defect

The source [[theory/g2_divergence/L4675_paid_translate_full_depth_escape/_index|m_330 has an originally paid formula and a literal repeating three-tail state]].

The constant-two tail is more informative. For `P 2^infinity`, m_330's
rational output reaches at clock 27 the cycle

    -34,-17,-25,-37,-55,-82,-41,-61,-91,-136,-68.

The input density is 2/3 and the output density is 7/11. Hence
`Delta_t=-t/33+O(1)`: every finite count-defect box fails. Nevertheless,
for every t>=27 the exact carry lies in

    -136 <= b_t <= -15.

To prove the last statement, check one common 33-clock period. There
Delta<=-4, input z is one of -4,-6,-9 and output z lies between -135 and
-16. Each following 33-clock period fixes these two phases and divides a
by three; b moves monotonically between its checked value and output z.
Both endpoints lie in the stated negative interval.

Thus the negative-annulus instrument handles an explicit changing-count
escape that the finite-state instrument does not handle. This is an
algebraic distinction witnessed on arbitrarily long **actual positive
prefixes**, not a claimed infinite divergent integer realization of a
periodic shadow. The 12 new fixtures have input full D=12 and original
source depth five. They check 16,040 finite renewal inequalities, including
nonuniform selected-cut spacings. Their truncated gap envelopes are never
used as whole-future E_i.
