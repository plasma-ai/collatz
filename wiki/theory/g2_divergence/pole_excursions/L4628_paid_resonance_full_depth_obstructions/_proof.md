---
name: theory/g2_divergence/pole_excursions/L4628_paid_resonance_full_depth_obstructions/_proof
title: "Paid resonances and post-burst cuts have unbounded full depth \u2014 argument"
desc: "Paid resonances and post-burst cuts have unbounded full depth."
tags: []
sources: []
created: "2026-10-27T10:50:00Z"
updated: 2026-10-27T11:06:55Z
---

# Paid resonances and post-burst cuts have unbounded full depth — argument

Use $E,F$ from
[[theory/g2_divergence/pole_excursions/L4627_resonance_and_zero_budget/_index|L4627's exact entrance]]:
$|E|=|F|=258$, $O(E)=137$, $F=0^{40}1^{218}$, and
$P_0\longrightarrow P_{81}$. All subsequent finite words are owned
in `evidence/assets/words.json` under the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/resonant_shadows/evidence/_index|shared evidence]].
The one-step pole recursion checks each displayed endpoint, every bit
of its input word, and the whole affine identity.

## A long negative shadow after a resonant entrance

Starting at $(J,c)=(81,-1)$, take $176$ output zeros. Their input word
has $87$ ones and ends at $(-6,-1367)$. Follow by $52$ output ones.
The complete input word $W_-$ has length $228$, weight $117$, and ends
at $(16,-61)$. Its output word is $Z_-=0^{176}1^{52}$.

The literal negative cycle

$$
C=11000111101,\qquad T_C(-61)=-61,\qquad
|C|=11,\quad O(C)=7
$$

paired with eleven output ones increases $J$ by four. Its input
multiplier $3^7/2^{11}$ is greater than one. After $q$ cycles, the
output odd burst has length $52+11q$ and the state is
$(16+4q,-61)$. Take input guard $G=1100001$. It agrees with the pole
for five bits and differs at the sixth, so $v_2(x+61)=5$ at its start.
Consequently the output at that start is an even integer, terminating
the burst exactly.

The complete input word is

$$
W_q=1^{148}E W_- C^qG.
$$

The exact prefix calculation for $q=0$ gives input multiplier at least
one throughout. The minimum within one inserted $C$ is no lower than
the existing terminal-guard minimum, and a complete $C$ increases the
multiplier. These two finite inequalities, checked on the owned words,
prove the same prefix bound for every $q\ge0$.

At the cut $407=148+258+1$, the actual input begins with four ones.
Every repetition of $C$, including its boundaries with itself and $G$,
has odd runs at most four. At its entrance the input depth is two and
the remaining envelope is at most twelve. Backward evaluation through
the fixed word $W_-$, starting one step after its start, gives depth
four and envelope twelve. Hence a terminal continuation of full depth
zero gives the exact complete input value $D_x(407)=12$ for every $q$.
The checker verifies this finite boundary computation, not just a grid
of values of $q$.

The output burst starts at $582=148+258+176$, which is $175$ steps
after the cut. Therefore

$$
D_y(407)\ge3(52+11q)-2\cdot175=33q-194.
$$

At time $406$ the original prices satisfy
$K_m(406)=(17/32)K_n(406)$. The preceding $148$ steps are included.

## One positive ordinary completion for every parameter

For any word $W$ ending in one, let $L,A,C_W$ be its length, weight
and carry. Its last odd contribution shows $C_W$ is a unit modulo three.
Two generates the unit group modulo $3^A$: its order is
$2\,3^{A-1}$, by induction using
$v_3(2^{2\cdot3^{a-1}}-1)=a$. Thus there are arbitrarily large $M\ge6$
with

$$
2^{L+M}\equiv C_W\pmod {3^A},\qquad
n=\frac{2^{L+M}-C_W}{3^A}>0.
$$

Modulo $2^L$, this $n$ lies in the literal input cylinder of $W$;
its endpoint is exactly $2^M$. That endpoint has full depth zero,
including its eventual $1,2$ cycle. This proves the full-depth assertion
without assuming convergence of arbitrary inputs.

Use this construction with $W_q$ and set $m=(17n-15)/32$. Its initial
binary guard makes $m$ integral, and sufficiently large $M$ gives
$0<m<n$. At the terminal guard, $J=16+4q\ge0$ and
$v_2(x+61)=5$ make $y+1=(17/32)3^J(x+61)$ an odd integer.
This also certifies the entire preceding output word. Indeed the formal
output, starting at the integer $m$, can have only powers of two in its
denominators. Inverting any prescribed output branch from an integer
endpoint gives only an odd denominator. Their intersection forces the
previous value to be an integer; its parity is then the prescribed bit.
Induction proves literal integrality at every earlier step. Positivity
follows from the positive starting value and the positive branch maps.
These are one fixed pair for each $q$, not replacements during its orbit.
The input converges; all-parameter output convergence is not asserted.

For the finite parameters $q=0,1,2,8,16,32,64$, the checker also uses
the first positive binary-residue lift, without a completion search.
Both original orbits converge. At $q=8,16,32,64$ the full output depths
at $407$ are $70,334,862,1918$, and their first $D\le12$ exits are
$718,806,982,1334$. These examples permit later exits.

## The first post-burst repair also has unbounded full depth

Fix $q=8$. At the end of its burst the state is $(48,-61)$.
One output-even step, with input odd, gives

$$
(J,c)=\left(47,-91-\frac{16}{17\,3^{47}}\right).
$$

An output coast of $124$ ones has an input word $W_+$ of weight $58$
and ends at $(113,10/17)$. The literal positive cycle is

$$
V=0100001,\qquad T_V(10/17)=10/17,\qquad P(V)=9/128.
$$

While output stays odd, each such cycle increases $J$ by five.
After $k$ repetitions take guard $H=010001$, which again agrees for
five bits and differs at the sixth. It ends the second output burst
of length $124+7k$ exactly. Its final one permits the same ordinary
power-of-two completion. The endpoint integrality argument now uses
$17x-10$ divisible by $32$ with exact valuation five and $J=113+5k$.

Let $B=E W_- C^8 1 W_+$, where the isolated one is the input of the
output-even step. The complete unpadded input is $BV^kH$.
The minimum prefix multiplier of $H$ is $g=3/32$. Exact finite
comparisons give

$$
\min_{\text{prefix of }BV^kH}P
=P(B)(9/128)^k g.
$$

For clarity, the comparisons are
$P(B)g\le\min_{\text{prefix of }B}P$ and
$(9/128)g\le\min_{\text{prefix of }V}P$; since $9/128<1$ they
control every earlier cycle as well. Choose the least integer $p(k)$
with $(3/2)^{p(k)}P(B)(9/128)^kg\ge1$ and prepend $1^{p(k)}$.
This pays every prefix, and the original P81 price is still $17/32$.

The tail $V^kH$ has no consecutive ones and starts even, so its depth
is zero and its envelope at most three. Backward evaluation through
the fixed part from the post-P81 cut gives exactly full input depth
twelve. The output candidate four steps before the first burst ends
has present depth four, but its second burst begins five steps later.
Thus its full depth is at least

$$
3(124+7k)-2\cdot5=362+21k.
$$

For $k=0,1,2,4,8,16,32$, the least paddings are
$201,208,215,228,254,306,411$. Both first-lift original orbits converge,
and the displayed lower bounds are their exact candidate full depths.

## The fixed-source restriction and controls

These families change their original input when a parameter changes.
At one fixed entry, if the original multiplier is $B_0$ and must remain
at least one, then $k$ complete positive cycles require
$B_0(9/128)^k\ge1$. They cannot be repeated without limit at that entry.
The padding $148$ of the first family is already insufficient to pay
the whole fixed transient of the second. Later growth or another phase
could restore the budget; no universal exit theorem follows.

With the exact negative cycle at $-61$, unchanged endpoint residuals
for $3x+1,3x-1,5x+1$ are respectively
$0,-8479/1024,-2292659/1024$. For the positive cycle at $10/17$ they
are $0,-35/32,57/544$. These specific arithmetic transitions therefore
fail unchanged for both controls. The multiplier accounting itself is
transport and is not a source-exclusion theorem. Neither family realizes
an infinite ordinary H2/H1 pair or defeats later adaptive full-depth cuts.
