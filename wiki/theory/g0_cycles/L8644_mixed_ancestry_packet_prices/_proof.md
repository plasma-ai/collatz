---
name: theory/g0_cycles/L8644_mixed_ancestry_packet_prices/_proof
desc: "Original-debt bounds pay repeated mixed inverse blocks and one unbounded-precision switch."
created: 2026-10-29T15:50:00Z
updated: 2026-10-29T15:50:00Z
---

# theory/g0_cycles/L8644_mixed_ancestry_packet_prices/_proof

***

## The two frozen mixed families

For the original seed of the statement, the
[[theory/g0_cycles/L8643_unbounded_mixed_ordinary_pasts/_index|mixed R1 past]]
has

$$L_N=23/5-Q/2^N+(32/27)^N\,2(50Q-553)/85.$$

An ordinary carry requires $3^{3N}\mid50Q-553$. Since this is a positive
nonzero integer and $27>16$,

$$27^N\le50Q-553<64Q\quad\Longrightarrow\quad
N\le\left\lfloor\frac{e+5}{4}\right\rfloor<e.$$

The backward right pattern221 decreases debt only at the last row, so
there is no partial-block zero omitted by this price.

For right $R_2=1122$ the unit-forcing fixed point at $B$ is $-73/17$.
The exact corresponding formula is

$$d_N=e-2N,\qquad
L_N=-73/17-Q/4^N+(64/81)^N\,10(2Q-7)/17.$$

Ordinary admission requires $3^{4N}\mid2Q-7$. Since $81>64$,
$81^N\le2Q-7<2Q$ gives $N\le\lfloor e/6\rfloor$.
An unfinished backward2211 block loses at most one more unit of debt;
the total $2\lfloor e/6\rfloor+1$ is less than $e$.

The phase conditions from
[[theory/g0_cycles/L8641_closed_source_phase_admission/_index|L8641]]
are respectively $v_3(50Q-553)\ge3N+r_N$ and
$v_3(2Q-7)\ge4N+2$. Each gives one nonempty ternary class for every $N$.
Thus an unbounded finite past and a bound relative to the original debt
are compatible conclusions.

## A complete switch with unbounded precision refill

After one inverse222/122 block, switch to inverse2222/1122. The offset
from the new fixed points is

$$T=L_1+Q/2+73/17=\frac{4(160Q-749)}{17\cdot27}.$$

After $N$ new blocks,

$$d=e-1-2N,\qquad
L=-73/17-Q/2^{1+2N}+(64/81)^NT,$$

at phases $(T,B)$. The exact compulsory phase condition is
$v_3(160Q-749)\ge4N+4$. Since its required $Q$ is 8 modulo 9 and 160
is a unit at three, this defines one class modulo $3^{4N+2}$.
It meets $m=70\pmod{128}$, and the simultaneous ordinary lift construction
in L8643 applies to this prescribed finite path too.

For $N\ge1$ the identity

$$50Q-553=\frac5{16}(160Q-749)-\frac{5103}{16},\qquad
5103=7\cdot3^6$$

gives $v_3(50Q-553)=6$. The new cleared motif numerator
$-700(160Q-749)/27$ has valuation at least $4N+1$.
A switch therefore need not have a bounded precision refill.

But ordinary admission requires $3^{4N+3}\mid160Q-749$, hence
$27\cdot81^N\le160Q-749<256Q$. Using $27>16$ and $81>64$ gives
$6N<e+4$ and $N\le\lfloor(e+3)/6\rfloor$. Including one final
partial block, the entire packet loses at most
$2+2\lfloor(e+3)/6\rfloor<e$, since $e\ge27$.
This pays the full packet from the original height parameter $Q$.

The exact evidence checks 12 parameter classes for each frozen family and
12 for the switched packet, retaining the same dyadic parameter class.
The all-parameter bounds are the integer inequalities above. No price for
arbitrary switches or other source seeds follows from these cases.
