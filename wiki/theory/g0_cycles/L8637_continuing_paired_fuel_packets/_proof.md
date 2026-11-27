---
name: theory/g0_cycles/L8637_continuing_paired_fuel_packets/_proof
desc: "An ordinary continuing erasure has unbounded fuel cost; fifteen parameter classes have complete paid native tails."
created: 2026-10-29T13:40:00Z
updated: 2026-10-29T13:40:00Z
---

# theory/g0_cycles/L8637_continuing_paired_fuel_packets/_proof

***

## A continuing erasure from one ordinary seed

Let $d=24m+8$, $n=4m+2$, $u=16m+9$ and
$L=(5\cdot2^d-73)/17$, with phases $(O_1,B)$.
Since $2^d\equiv1\pmod{17}$, $L$ is an odd positive integer;
$3L+1<2^d$. Its shifted carry is $U_0=3\cdot2^{d+5}$.

Follow left $(1221)^n$ and right $(1122)^n$. These are the
zero-kick edges at the respective phases. The debt changes within
each four-row block by $0,1,1,0$, and the first row makes the carry
negative. Each whole block multiplies $U$ by $81/64$.
The divisibility of $U_0$ pays every displayed binary division, so
every row is native. At the end,

$$d_{\rm end}=d,\quad(p,q)=(O_1,B),\quad U=2\cdot3^u,\quad S=2.$$

The next row $(1,2)$ is native. The right $B$ kick is 210 and the
left kick is zero, giving

$$U_*=\frac{3(3^u-35)}2,\qquad
(d_*,p_*,q_*)=(d-1,O_2,T),\qquad v_3(U_*)=1.\tag{1}$$

Using the
[[theory/g0_cycles/L8635_ternary_free_paired_fuel/_index|exact fuel increment]],

$$\Delta\Phi=-(1-\lambda)
-(1+\lambda)\log_2(1-35/3^u)-\lambda u\log_2 3
\longrightarrow-\infty.\tag{2}$$

Below $v_2(U_*)\ge5$, which guarantees at least three further native
rows. Thus bounded cost per continuing kick is false.

For an ordinary lift of any displayed finite branch, choose $X$ in its
exact left cylinder and with $X\equiv2\pmod3$, and put $Y=2^dX+L$.
The conditions are compatible because the cylinder modulus is a power
of two. Carry integrality and oddness force every right native row.
Also $L\equiv2\pmod3$, hence $Y\equiv1\pmod3$. The positive odd
predecessors $(2X-1)/3,(4Y-1)/3$ have native exponents $(1,2)$ and
phases $(B,T)$ leading to $(O_1,B)$. A sufficiently large cylinder
representative keeps every value positive. This constructs an ordinary
open pair with an actual past, not a closed source.

## Complete tails on fifteen classes

Set $R=(3^{16m+9}-35)/64$. The identities

$$\frac{3^9-35}{64}=307,\qquad
\frac{3^{16}-1}{64}\equiv13\pmod{16}$$

and the binomial expansion give $R\equiv3+7m\pmod{16}$.
All terms of degree at least two vanish after division by 64 and
reduction modulo 16. Consequently $f_*=v_2(U_*)=5+v_2(R)$:

| Parameter class | f at (1) | Complete right tail | States including root | Leaves |
|---|---:|---|---:|---:|
| m even | 5 | 211 | 5 | 2 |
| m=1 modulo4 | 6 | 211 | 5 | 2 |
| m=7 modulo8 | 7 | 2112 | 8 | 3 |
| m=3 modulo16 | 8 | 2112 | 8 | 3 |
| m=11 modulo16 | at least 9 | not covered by this table | — | — |

To check completeness, the first two left rows after (1) are forced
twos ($O_2,T$). For $f_*=5,6$, the right rows $211$ reach $O_2$
with valuation one or two, so its required next two is impossible.
The third left row has the two allowed choices at $B$, and both stop.
For $f_*=7,8$, right $2112$ instead reaches $T$ with valuation one
or two, again forcing termination. The third left choice gives three
fourth-row branches, all stopped by the same right obstruction.

Any left kick is divisible by $2^{d_{\rm current}+1}$ before the
right division. Throughout these tails $d_{\rm current}\ge d-1$,
so it cannot change the low valuations used above. The least case
$m=0,d=8,f_*=5$ also has more than enough divisibility. Thus the
table exhausts all left choices, not just the pure-left route.

## The original entrance pays the whole packet

Along the pure prefix,

$$U\le\frac94(81/64)^n\,96\cdot2^d<2^{d+2m+9},$$

using $(81/64)^4<4$ and $(81/64)^2<2$.
Since $M<U/17$, this gives $M<2^{d+2m+5}$.
Row (1) decreases $U$ and keeps the same larger bound on $M$.
In the at-most-four-row complete tail the debt lies in
$[d-1,d+1]$. Direct substitution in the carry recurrence gives

$$M<2^{d+2m+6},\qquad U<2^{d+2m+11}.\tag{3}$$

For example, after the first three right rows $211$,

$$M_3=\frac{27}{16}M_*+\frac{37}{32}2^d-\frac{29}{16}.$$

The third left choice affects the new debt but not this expression.
The optional fourth right two has
$M_4=(3M_3+2^{d_3}-1)/4$, with $d_3\le d+1$, preserving (3).
The intermediate one- and two-row expressions satisfy the same bound.
The estimate for $U$ then follows from $h_p\le143$.

Using $S\le U$, $\lambda<1/16$ and the least debt $d-1$ throughout,

$$\Psi>
2(d-1)-(d+2m+6)-\frac{d+2m+11}{16}
=\frac{326m-19}{16}>0\quad(m\ge1).\tag{4}$$

For $m=0$, the entire eight-row pure prefix, row (1), and both
complete tails pass the exact integer predicate
$M^{16}S<2^{32d_{\rm current}}$. The evidence reconstructs all of
these states and their native ordinary lifts. No reset of entrance
height occurs in (3)--(4).

## Selected next returns in the residual class

Retain $m=11+16r$ and the original $d=24m+8$. Put

$$W=\frac{3^{185+256r}-35}{1024}>0,\qquad U_*=3\cdot512W.$$

The binomial coefficients
$(3^{256}-1)/1024\equiv29\pmod{32}$ and
$(3^{185}-35)/1024\equiv9\pmod{32}$ yield

$$W\equiv9+23r\pmod{32}.\tag{5}$$

The following statements select the zero-left-kick route from (1);
they do not cover an intervening left kick.

If $r\equiv0\pmod4$, $W\equiv1\pmod4$ and the right suffix
$21122$ reaches $B$ with a forbidden next exponent.

If $r\equiv2\pmod4$, then $W\equiv3\pmod4$ and the native
six-row pair is left $221122$, right $211222$. Both division sums
are ten. At its actual endpoint,

$$d'=d-1,\quad(p',q')=(B,T),\quad
U'=\frac{3^7W-105}{2},\quad v_3(U')=1.\tag{6}$$

The next native row exists exactly when
$W\equiv11\pmod{16}$, equivalently $r\equiv14\pmod{16}$ or
$m\equiv235\pmod{256}$.

If $r\equiv3\pmod8$, $W\equiv6\pmod8$ and the native seven-row
pair is left $2211221$, right $2112212$, both division sums eleven.
It gives

$$d'=d-1,\quad(p',q')=(O_1,T),\quad
U'=\frac{3^8W-126}{4},\quad v_3(U')=2.\tag{7}$$

Continuation is equivalent to $W\equiv30\pmod{32}$, hence
$r\equiv19\pmod{32}$ or $m\equiv315\pmod{512}$.
For $r\equiv7\pmod8$ the seventh right row is already forbidden.
The higher-precision class $r\equiv1\pmod4$ remains open.

Equations (6)--(7) follow by multiplying $U$ by three and dividing by
the actual right powers of two until the one right kick; the final
$T$ row is allowed precisely when $v_2(U')\ge3$. This gives the
stated residue domains. The actual carry is always

$$M'=\frac{U'-h_{p'}2^{d-1}+103}{17},$$

not a new small-carry entrance.

## Evidence and exact remaining scope

The replay checks all pure-left continuations at $m=0,\ldots,127$,
and all left branches of the 120 parameters in the table: 672 tail
states in total. It constructs ordinary lifts, including the native
past, at $m=0,1,2,3,7$.

Selected returns (6)--(7) are checked at $r=2,6,14,3,19$.
Separately every left branch is exhausted at
$m=11,27,43,59,75,91,107,123,235,315$; the respective component
sizes are $12,59,18,27,12,27,18,18,27,59$. All pass the exact fuel
predicate, and actual ordinary lifts retain the complete crossing
prefix. These tests do not extend the all-parameter table to its
residual class.

The open link is cumulative payment for successive residue-bearing
returns, including high precision and every intervening left kick.
One complete packet can pay an unbounded continuing loss. No theorem
yet supplies such packets for every seeded history, or for the two
actual antipodes of a closed ordinary source.
