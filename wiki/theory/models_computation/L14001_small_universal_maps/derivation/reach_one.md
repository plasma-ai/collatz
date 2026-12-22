---
name: theory/models_computation/L14001_small_universal_maps/derivation/reach_one
title: Reaching 1 and diverging at modulus 18
desc: |
  Row 15 both runs a loop and exits the halving control. This frees
  row 1 for a reset. The first visit to that row gives the output.
tags: []
sources: []
created: 2026-12-16T17:55:11Z
updated: 2026-12-16T17:55:11Z
---

# Reaching 1 and diverging at modulus 18

***

**One map suffices for both reductions.** We construct a fixed map on the
positive integers with one rational affine formula per residue modulo 18
such that
$$
 \{z:\exists t\ge0,\ f^t(z)=1\}\text{ is }\Sigma^0_1\text{-complete},\qquad
 \{z:f^t(z)\to+\infty\}\text{ is }\Pi^0_1\text{-complete}.
$$
The reductions are computable many-one, with the same encoding of the starting integer.
The map fixes 1. Each encoded computation reaches 1 or tends to infinity. No
assertion about other cycles on arbitrary inputs is needed.

The [[theory/models_computation/L14001_small_universal_maps/derivation/six_controls|six-control construction]]
closes a separate cycle for each stop value. Here the exact exit from
D uses the same formula as the loop at C. That leaves a row for
$f(18q+1)=1$. A larger clock factor changes which term survives
modulo 9 when a subtraction passes zero.

## 1. Program and constants

Use Section 1 of the
[[theory/models_computation/L14001_small_universal_maps/derivation/six_cycle|two-action program]]
with its address scale $S$, $M=13+vS$, $\delta=4S$ and $C_*=C$.
The following properties suffice.

* The counters start at $(540n+10,2)$ at address $i_0=2S$ for a
  positive register $n$. Actions A and B add $(-1,2)$ and $(1,-1)$.
  A request that cannot decrement its counter performs the other action.
  Successes start with both counters positive. At failures the other
  counter is 11 modulo 30.
* At address $i$ the target $j=C_*\bmod(M+i)$ is zero precisely at
  stop on the simulated path. The next address is $j$ after actual A
  and $j+\delta$ after actual B. We have $M+i-j\ge13$.
  At ordinary instructions $\ell_1+j$ is even on request A and odd on B.
  Addresses and targets are multiples of 15 and $M\equiv13\bmod15$.
* At stop $i$ is even and $(\ell_1,\ell_2)=(540n'+12,0)$ for
  the final register $n'>0$. Infinite runs have unbounded first
  counters at guard boundaries.

The [[research/models_computation/compact_guard_program|3,722-instruction example]]
also works. Take $M=864913$, $\delta=60$, its stored $C_*$ and
$(30n-20,2)$ at $i_0=90$. Its stop has $(180n'-12,3)$ at $i=450$.
Both versions have $M$ odd and $\ell_1$ even at stop.

Set
$$
\begin{aligned}
 \gamma &=81^{28831},& A&=5\gamma,& R&=\gamma^{C_*}5^M,& N&=11\cdot5^\delta R,\\
 \eta&=(3N-109)/(8\cdot31^3),&
 \alpha&=11^2 5^\delta\eta,& \beta&=31^3\eta,& W&=31^2N\eta,\\
 g&=5(3N-16)/31,& k&=g+1093,& L&=k+4,& I&=256\gamma\alpha,\\
 a&=k+16\gamma,& b&=k-1083+35N.
\end{aligned}
$$
Here $N$ is a table constant independent of the input register $n$.
The constant $A$ is the H overrun depth, distinct from action A. The clock satisfies
$\gamma\equiv81\bmod31^3$ since $\varphi(31^3)=28830$.
The pairs $(C_*,M+\delta)$ modulo 28830 are $(4258,13)$ and
$(25558,73)$ respectively. Both give $N\equiv19897\bmod31^3$.
Also $M+\delta\equiv1\bmod4$ and $\gamma\equiv1\bmod16$,
so $N\equiv7\bmod16$ and $3\mid N$. All constants are positive integers,
$g\equiv1\bmod6$, $k\equiv2\bmod6$ and $a,b$ are even. By substitution, with
$(p,q)=(11,31)$,
$$
 W/\alpha=Rq^2/p,\quad W/\beta=N/q,\quad
 (\beta+2)g=15(W+2),\quad 1085W=35N\beta.
$$

## 2. The full table

Define the offsets by
$$
\begin{aligned}
 B&=16(18^g-18^{15}),&
 o_H&=3-18^{g+2},&o_J&=16(1-18^g),\\
 e&=18^{A-1100}o_H+16(18^{g-15}-1),&
 o_E&=2^k e,&o_U&=16\cdot2^k(1-18^{15}).
\end{aligned}
$$
Here $e<0$, $v_2(e)=4$ and $e\equiv-16\bmod9$. Put $e_0=e/16$. Choose the
largest negative $o_C$ satisfying
$$
 o_C\equiv15\pmod {18},\qquad
 9^L o_C\equiv e_0-2^{25}161^I\pmod {2^{26}161^I}.
$$
The congruences agree modulo 2, the gcd of their moduli. Define
$$
 o_D=o_C+3^{I-2L}\frac{e_0-9^L o_C}{2^{25}161^I}.
$$
The fraction is an odd integer. Thus $o_D$ is even and $o_D\equiv o_C\pmod9$.
It is negative since for $\sigma=2^{25}161^I/3^I>1$,
$$
 o_D=(1-1/\sigma)o_C+18^{-L}o_E/\sigma.
$$
The key identity is **$18^L G(o_D)=o_E$** for $G(z)=o_C+\sigma(z-o_C)$.

Set
$$
 h_H=1+1100\alpha-2(A-1100),\quad h_J=1+2\beta,\quad
 h_D=1+I-2L+\alpha(a-L-25).
$$

| control $s$ | H | J | D | C | E | U |
|---|---:|---:|---:|---:|---:|---:|
| $K_s$ | $3^{h_H}$ | $3^{h_J}$ | $3^{h_D}$ | $2$ | $3\cdot2^a$ | $3\cdot2^b$ |
| $o_s\bmod18$ | 3 | 16 | 6 | 15 | 8 | 10 |

Use $r=z\bmod18$ and define
$$
 f_0(z)=z/18,\qquad f_1(z)=1,\qquad f_9(z)=2^k(z+18^{1085}B).
$$
For every remaining row use its entry $(s,d,u,v)$ below and set
$$
 f_r(z)=18^P\left(o_d+\frac{K_d}{K_s}2^u3^v161^{c_r}(z-o_s)\right).
$$
Take $c_{15}=I$ and $c_r=P+[r=3]$ on all other listed rows. Choose $P$ as
the least even integer greater than $L+2$ such that $161^P>1+\max_s|o_s|$
and each listed formula has integral coefficients divisible by 18 and
positive value at 1.

| $r$ | $s$ | $d$ | $u$ | $v$ |
|---:|:---:|:---:|---:|---:|
|2|E|D|0|0|
|3|H|H|$-25\gamma$|$80\gamma\alpha$|
|4|U|D|0|0|
|5|C|J|0|0|
|6|D|D|$-2$|$\alpha$|
|7|J|E|0|0|
|8|E|E|1|$-\alpha$|
|10|U|U|1|$-\beta$|
|11|C|J|$-1100$|$1100W$|
|12|H|C|0|0|
|13|C|H|$-A$|$16\gamma\alpha$|
|14|E|H|$-A$|$16\gamma\alpha$|
|15|C|C|25|$-I$|
|16|J|J|$-1705$|$1705W$|
|17|C|H|0|0|

All $h$ exponents exceed 2, $L>A$ and $I>2L+2$ by $C_*>10$, $N>\gamma^{10}$
and $\alpha>N$. Only 2 and 3 occur in the denominators. All offsets are
negative, so increasing $P$ suffices for positivity on every listed row
except possibly 15. On row 15 the normalized map is $G$, with $G(1)>1$. Thus
$P$ exists and the table is positive on every positive input.
Each listed slope is at least 18, so positivity at 1 implies strict increase
above the input. Row 9 also increases its input and sends it to a multiple
of 18 since $9\mid z$ on that row and $k>0$.

The least affine modulus is 18. If another modulus $d$ worked, the class of
1 modulo $d$ would intersect row 1 infinitely often. Its affine formula
would then be constant. It cannot intersect any other row since a nonempty
intersection is infinite and the other slopes are positive. Thus $18\mid d$.
The same argument with slope one works when row 1 is the identity.

## 3. What the scalar rows do

Write
$$
 [s;X,Y,t]=o_s+K_s2^X3^Y161^t.
$$
The working exponent $X$ can be negative at E or U. The exponent
of 2 including the scale $K_s$ stays nonnegative. Call $Y$ the
scratch exponent and $t$ the marker. When a listed row takes a
represented state to a positive state of nonzero residue,
exactly $P$ subsequent divisions reach $[d;X+u,Y+v,t+c_r]$. This is
direct substitution. Two transfers need different division counts.

**D exact exit on row 15.** At $[D;0,Y,t]$ the input is odd and is
15 modulo 18. Use $18^L G(o_D)=o_E$. After just $P-L$ divisions the
result is
$$
 o_E+2^{L+25}3^{2L-I+h_D+Y}161^{t+I}
 =[E;L+25-a,\ Y+\alpha(a-L-25),\ t+I].
$$
Here $a-L-25=16\gamma-29>0$. The scratch is positive, the physical exponent
of 2 is $L+25$ and the residue is 8. Thus E returns precisely $Y/\alpha$
units of working exponent. This explains why one row suffices for both
transfers.

**Overruns.** After a subtraction with formal $X=-d<0$ at H or J,
divide only $P-d$ times. The resulting integer has residue 9 and is
$$
 z=18^d o_s+3^{h_s+Y+2d}161^t ,
$$
where $Y,t$ include that subtraction. At H, $d=A$. Apply row 9 and divide by
$18^{1100}$. The offset is $o_E$ by the formula for $e$. If the original
dividend was $V$, then $Y=16\alpha(V+A)/5$. The output is
$$
 [E;-1100-16\gamma,\ \alpha(16V/5+1100+16\gamma),\ t].
$$
Indeed the power of 2 is $k-1100$, and $h_H+Y+2(A-1100)$ gives exactly the
indicated power of 3 including the scale. This restores $16V/5$ through E.

At J the pairs $(d,m)$ of depth and subsequent division count are
$(1085,1085)$ and $(1100,1085+g)$. In either case
$$
 18^d o_J+18^{1085} B=18^m\cdot16(1-18^{15}).
$$
The scratch amount is $Y=W(V+d)$. Applying row 9 and dividing $m$ times
therefore gives
$$
 [U;k-m-b,\ WV+\beta(b-k+m),\ t].
$$
For the powers of 3 this uses $h_J+Wd+2(d-m)=1+\beta(b-k+m)$, which follows
for the first case from $1085W=35N\beta$ and for the difference from
$(\beta+2)g=15(W+2)$. This restores $WV/\beta$. On these arrivals the
physical exponent of 2 is positive since $k>1100$ and $k-(1085+g)=8$. Both
scratch amounts are positive multiples of their decrements on the paths
below, so the arrivals use rows 8 and 10 respectively.

**Residues.** At H, J and D the loop runs for $X>0$. At $X=0$ the
odd term adds 9 to the loop residue. At C, E and U the loop runs
while the scratch is positive. On the paths below $Y$ is an exact
multiple of the decrement and the physical exponent of 2 stays
positive. At zero scratch the exits are as follows.

* C has even $t$. The expression $15+2^{1+X}161^t$ modulo 18 for
  $X\equiv0,3,2,4,1\pmod6$ gives respectively $17,13,5,11,1$.
* E has residue $8+3\cdot2^{a+X}161^t\bmod18$. It goes to D on
  row 2 for $X+t$ even and H on row 14 for $X+t$ odd.
* U finishes with even $X,t$. It goes to D at
  $10+3\cdot2^{b+X}161^t\equiv4\bmod18$.

Here $161\equiv-1\bmod9$. Only turns on row 3 change marker parity. At H entry
$t\equiv X\bmod2$ and this is preserved by subtraction of $25\gamma$. Thus
an exact H exit has even marker and an overrun has odd marker. Exact J
exits, J overruns and D transfers all have even marker. The entry invariant
at H follows from the odd reload shift $A$, the parity of the C output and
the E test just given. In particular on an E reload return the restored
exponent is even and the marker is odd.

## 4. Simulation and reduction

Set $Z=11^{\ell_1}31^{\ell_2}$. Each lookup begins with $V=5RZ5^i$.

Write $V=Z16^u5^{v+1}\gamma^w$ with $u+v=M+i$, initially $u=0,v=M+i,w=C_*$.
A reload enters H at $(V-A,16\gamma\alpha)$ and direct consumption at
$(V,0)$. Both satisfy $Y=16\alpha(V-X)/5$. For a reload with $v>0$,
$25\gamma\mid V$ and H overruns by $A$. This replaces $V$ by $16V/5$ and
calls H again. When $v=0$, $V\equiv5\gamma\bmod25\gamma$ since the remaining
factors after dividing by $5\gamma$ are 1 modulo 5. The shifted exit is then
exact. A direct consumption is also exact since $v,w>0$. In either exact
case, C receives $16\alpha V/5$ and returns $5V/(16\gamma)$, consuming one
16 and one clock factor. The C decrement $I=256\gamma\alpha$ divides the
received amount since $80\gamma\mid V$.

With clock remaining the C result is divisible by 3. Even results give
direct consumption, odd results reload. Each reload exchanges fives for
sixteens until $v=0$. Each consumption moves one unit from $u$ to $v$ and
decreases $w$ by one. Thus each full block uses $M+i$ consumptions. At clock
exhaustion the result is
$$
 V=Z16^{M+i-j}5^{j+1}\quad(j>0),\qquad
 V=Z5^{M+i+1}\quad(j=0).
$$
For $j>0$ this is even and its residue modulo 3 is $(-1)^{\ell_1+j+1}$. Thus
the requests A and B correspond to 2 and 4 modulo 6. At stop $j=0$, $M+i+1$
and $\ell_1$ are even, so $V\equiv1\pmod6$. This is **row 1**, which sends
the value to 1 and fixes it.

On request A enter J at $(V,0)$ and on B at $(V-1100,1100W)$. The invariant
is $Y=W(V-X)$. On success $1705\mid V$ and on failure the remainders are 620
for A and 1100 for B. Indeed $1705=5\cdot11\cdot31$, the nonzero failure
counter is 11 modulo 30, and $16,5$ have orders dividing 15 modulo both
primes. As $M\equiv13\pmod{15}$ and $i,j$ are multiples of 15, the residues
on failure are $5\cdot16^{13}31^{11}$ or $5\cdot16^{13}11^{11}$ respectively
modulo 1705. Hence successful A and failed B are exact, restoring
$WV/\alpha$ through E. Failed A and successful B overrun by 1085 and 1100
respectively, restoring $WV/\beta$ through U.

Indeed $W/\alpha=R31^2/11$ implements A and
$W/\beta=R5^\delta 11/31$ implements B. The required divisor is
present even on a failed request because the other action is taken.
Both results are even multiples of $R$. For even $X$ the D loop takes
$X/2$ turns and accrues $\alpha X/2$ scratch. Its row 15 exit
and the E loop therefore return $X/2$. The E exit repeats this until the first odd result, which
initiates a reload. Stripping the factors of 2 leaves $5RZ'5^j$ or
$5RZ'5^{j+\delta}$, respectively, with $Z'$ updated by actual A or B. The
shifts at H and J are safe because the initial address supply is large, and
the nonterminal exponent $M+i-j$ is at least 13.

For the starting register $n$ take
$$
 z_0(n)=[H;5R\,11^{540n+10}31^2 5^{i_0}-A,\ 16\gamma\alpha,\ P].
$$
For the compact example replace $540n+10$ by $30n-20$ and use $i_0=90$.
Every represented state before reset exceeds 1. Indeed $t\ge P$, the
physical powers of 2 and 3 are nonnegative, and $161^P>1+\max_s |o_s|$.
Partially normalized overrun values are positive because they result from
positive scalar steps.

All individual transfers are finite, and so are all lookups. A simulated
halt reaches 1. In an infinite computation the guard-boundary values are
unbounded by the first-counter growth. A deterministic positive-integer
orbit with an unbounded subsequence cannot repeat, so it tends to infinity
and cannot visit the fixed point 1. This proves both hardness assertions.
Iterating until a visit to 1 semidecides reachability, and iterating until
any repetition semidecides nondivergence, proving completeness.

### Output on the first visit

Until stop the listed controls and their exits avoid row 1. Intermediate
divisions use row 0 and the three overruns use row 9. At stop the first
visit to row 1 therefore has value
$$
 z=o_C+2^{1+V}161^t,\qquad
 V=11^{\ell_1}31^{\ell_2}5^{M+i+1}.
$$
Stop before applying the reset. From the raw output $z-1$ restore $z$ and read
$$
 V=v_2(z-o_C)-1,\qquad n'=\frac{v_{11}(V)-12}{540}.
$$
The [[theory/models_computation/L14001_small_universal_maps/_proof|guarded interpreter]] gives the answer $v_2(n')$. For the compact example take
$n'=(v_{11}(V)+12)/180$ and use its decoder $v_2(v_3(n'))$. Return zero for
a nonpositive valuation argument or an inexact division. This gives a total
decoder. Translating by one puts the stop at residue zero on the nonnegative
integers. The other rows are still affine on their classes, so the stopped
table is a one-state linear operator algorithm.

Alternatively replace row 1 by the identity and keep iterating. Encoded
halts then reach fixed points, while all infinite runs of the program are
unchanged. Divergence remains $\Pi^0_1$-complete.

The [[theory/models_computation/L14001_small_universal_maps/evidence/_index|arithmetic checks]] evaluate the compact program, short lookups and the exceptional
transfers. The two finite fields test identities whose exact forms were
proved above.

## 5. Why the two decision problems can differ

On positive integers every orbit that fails to tend to infinity visits some
finite set infinitely often. It must repeat, hence become periodic.
Conversely a periodic tail precludes divergence. Thus for a map fixing 1,
reaching 1 implies nondivergence. The converse holds on all inputs exactly
when there is no other cycle.

For any fixed computable map with 1 periodic, a divergence oracle suffices
to decide reachability of 1. On a divergent orbit answer no. Otherwise
simulate until the first repeated value and check whether 1 occurred. The
reverse inference fails even at modulus 18. For the map $f$ of this note
define
$$
 g(1)=1,\qquad g(x)=1+f(x-1)\quad(x\ge2).
$$
This is still affine modulo 18. The formula $g(18q+1)=q+1$ already includes
$q=0$. Every input greater than 1 stays greater than 1, so the reachability
set is exactly $\{1\}$. Yet $g^t(x+1)=1+f^t(x)$ for $x\ge1$, so divergence
remains complete. The shift works equally well on the
[[theory/models_computation/L14001_small_universal_maps/derivation/six_controls|table with strictly positive slopes]].
