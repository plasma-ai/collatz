---
name: theory/models_computation/L14001_small_universal_maps/derivation/six_cycle
title: Two requests and one division modulo 18
desc: |
  Both requests divide by 341. Rows 3, 6 and 9 handle several
  transitions apiece. Every halt reaches a six-cycle and the first
  visit to 115 modulo 162 preserves the answer.
tags: []
sources: []
created: 2026-12-16T00:05:29Z
updated: 2026-12-16T00:05:29Z
---

# Two requests and one division modulo 18

***

A fixed table on the positive integers divides multiples of 18 by
18. On every other class it has integer coefficients and a positive
slope and sends each input to a strictly larger multiple of 18.

The key change from the [[theory/models_computation/L14001_small_universal_maps/derivation/_index|other two-letter programs]]
is that a failed request performs the other action. Every successful
request starts with both counters positive. Thus the two tests can
use the same division by 341. Three ways of passing zero share row
9, and rows 3 and 6 each do two jobs. The number of divisions
by 18 after a row determines which transition it performs.

## 1. The fixed program

Use the [[theory/models_computation/L14001_small_universal_maps/_proof|clocked guarded interpreter]].
Here $n$ denotes the positive register. The guard tests a prime $p\le17$,
producing $103un/p$ if $p\mid n$ and $103wn$ otherwise. The prime 103
records elapsed steps. It affects neither the tests nor the output.

### The two actions

Use the data $(\ell_1,\ell_2)=(540n+10,2)$ at guard boundaries. Request A to
decrement $\ell_1$ or B to decrement $\ell_2$. A successful A adds $(-1,2)$, a
successful B adds $(1,-1)$, and a failed request performs the other action. In
particular **every action flips the parity of $\ell_1$**. A successful BA pair
adds $(0,1)$.

For positive multiples $d,k_0$ of 540 put $W_0=2d+k_0$. A pass starts at
$(dG+10,2)$ with $G\ge1$.

1. Execute $A^{d+9}(BA)^{k_0-11}A$. The result is $(d(G-1),W_0+11)$. Indeed
   the $d+10$ unpaired As add $2d+20$ to $\ell_2$ and the pairs add $k_0-11$.
2. Repeat $A^{d-1}(BA)^{k_0}A$. Each full group subtracts $d$ from $\ell_1$
   and adds $W_0$ to $\ell_2$. Only the first A of each group can fail. The
   first failure occurs at $(0,GW_0+11)$, performs B, and leaves the loop at
   $(1,GW_0+10)$.
3. Execute BB repeatedly until the first B of a pair fails. The starting
   $\ell_2$ is even, so the second B is always successful. Failure occurs at
   $(GW_0+11,0)$, performs A, and finishes the pass at $(GW_0+10,2)$.

Every successful request starts with **both counters positive**. In the first
two parts $\ell_2$ starts positive and remains positive. All BA runs start
with $\ell_1$ odd and at least 1, and the paired operations restore that value
of $\ell_1$. A final unpaired A can reach zero, in which case the next request
is the test A. During the BB loop, $\ell_1$ starts at 1 and increases until
failure.

In the first pass set $d=k_0=540$ and count completed groups, including the
compulsory first group, modulo $p$. This yields $n\bmod p$ and the pair
$(1620n+10,2)$. In the second pass use $(s,t')=(p,103u)$ on the divisible
branch and $(1,103w)$ otherwise. Put
$$
d=1620s,\qquad k_0=540t'-2d.
$$
Here $k_0\ge540$ because $s\le17$ and $t'\ge103$. This pass has $G=n/s$ and
ends at $(540t'n/s+10,2)$, the required encoding. Both passes terminate. At
label 0 alone, perform two final successful Bs and then stop at
$(540n'+12,0)$, where $n'$ is the final register.

### Names and addresses

Number the guards with the entry guard first. Give each expanded letter
a name, starting at 1 and taking the guards in order. The first-pass prefix is
followed by $p$ repeating groups in residue order $0,1,\ldots,p-1$, with the
prefix entering group 1. Then come the divisible and nondivisible arms in that
order, each consisting of a BB loop, the second-pass prefix, one repeating
group and the final BB loop. Append the two terminal Bs and one stop. With $m$
the total number of names, put
$$
 v=20\left\lceil\frac{8m+8}{20}\right\rceil.
$$
Take $S$ to be the square of the product of odd integers from 1 through $v$,
and put $M=13+vS$ and $\delta=4S$. Address $i=tS$ is allowed for $1\le t\le v$
with $t\not\equiv3\pmod4$. Place name 1 at $2S$.

The parity of $\ell_1$ at each name is fixed by the construction. For each
nonterminal name $s$, choose $j_s$ among $(8s+1)S,(8s+2)S$ so that
$\ell_1+j_s$ is even for a request A and odd for a request B. Place the
successor after the **actual action** A at $j_s$ and the successor after the
actual action B at $j_s+\delta$. Thus the ordinary and failure targets are in
opposite orders for the two requests. Use only the ordinary target when there
is no failure. Distinct names have disjoint blocks. Define $j(i)$ to be $j_s$
at any copy of $s$, zero at stop and $2S$ at unused addresses.

Every odd address has an even target. An odd target comes from A at odd
$\ell_1$ or B at even $\ell_1$. The former is always followed by A at even
$\ell_1$. The latter is always followed by B at odd $\ell_1$, including in the
terminal BB. Neither of these two cases can fail. Adding $\delta$ preserves
parity. The second terminal B acts at odd $\ell_1$, so the stop address is
even.

### The constant C

Take the least positive simultaneous solution of
$$
 C\equiv j(i)\pmod{M+i}\quad\text{for every allowed address},\qquad
 C\equiv4258\pmod{28830}.
$$
For the address congruences write $C=13C'$, since all their targets and moduli
are divisible by 13. The reduced moduli are $1+(v+t)S/13$. Any common odd
prime divisor of two such moduli must divide the difference of their indices
and be coprime to $S/13$, which contains every odd prime up to $v$. This is
impossible. Each reduced modulus is also coprime to $3,5,31$, the odd prime
divisors of $28830=30\cdot31^2$. The extra congruence can be divided by 13
using its inverse modulo 28830. For odd $t$ the reduced modulus is 2 modulo 4
because $t\equiv1\pmod4$ and $S/13\equiv1\pmod4$. Its target is even, as is
the required residue of $C'$. All other reduced moduli are odd. Hence the
generalized Chinese remainder theorem applies. Each $j(i)$ is below $M$, so it
is the exact remainder. Also $M+i-j(i)\ge13$.

Since $M+\delta\equiv13\pmod{28830}$, Euler's theorem gives
$$
 3^{4C}5^{M+\delta}11\equiv
 3^{4\cdot4258}5^{13}11\equiv19897\equiv31+16/3\pmod{31^3}.
$$
Here $1/3$ is a modular inverse. This explicit congruence avoids any
assumption about generators of a group.

## 2. Reading a request

From now on $p=11$ and $q=31$. Define

$$
 K=81^C,\qquad R=K5^M,\qquad N=R5^\delta p,\qquad Z=p^{\ell_1}q^{\ell_2}.
$$

Here $N$ is a fixed constant, independent of the source input $n$. At address
$i$ start with a working counter $X=RZ5^i$ and a scratch counter $Y=0$. Put
$d=M+i$ and $j=j(i)$.

**Reload.** Exchange every factor of 5 in $X$ for a factor of 16, one at a
time. While any 5 remains the division by 5 is exact. When the last one is
gone the remainder is 1 because $p,q,16,81$ are all 1 modulo 5.

**Consume.** Divide by $1296=16\cdot81$ and multiply by 5. While factors of 81
remain, consume again if $X$ is even and reload first if $X$ is odd. The
exponents of 5 and 16 sum to $d$. There are $C$ consumptions, and $d$
consumptions exhaust a full supply of factors of 16. Divisibility by 3 detects
whether any of the 81s remain.

For $j>0$ the final value after consumption is

$$
 V=Z16^{d-j}5^j.
$$

It is even, and modulo 3 it is $(-1)^{\ell_1+j}$. Thus $X\bmod6$ specifies
what to do after any consumption.

| Residue | Next operation |
|---|---|
| 0 | Consume again |
| 3 | Reload |
| 4 | Request A |
| 2 | Request B |

For $j=0$ the final consumption instead gives $V=Z5^d$, with no 81 left. This
occurs only at stop. Since $i$ is then an even multiple of 135,
$M+i\equiv13\pmod{18}$. The orders of the units modulo 54 divide 18, so
$V\equiv11^{12}5^{13}\equiv5\pmod{54}$.

**One division for both requests.** On success both data counters are
positive, hence $341\mid V$. A failed A has $\ell_1=0$ and
$\ell_2\equiv11\pmod{540}$. A failed B has $\ell_2=0$ and
$\ell_1\equiv11\pmod{540}$. Since $i,j$ are multiples of 135,
$M\equiv13\pmod{135}$ and $16^{135}\equiv5^{135}\equiv1\pmod{341}$, the
failure residues are

$$
16^{13}31^{11}\equiv124\pmod{341},\qquad
16^{13}11^{11}\equiv220\pmod{341}.
$$

In the first congruence, the exponent of 31 only matters modulo 10 for the
factor 11 of the modulus, and the expression is already divisible by 31. The
analogous period for 11 modulo 31 divides 30.

On request A start subtracting 341 from $V$. On request B subtract 220 first,
then subtract 341 repeatedly. Stop on reaching or crossing zero. The initial
shift is safe because $V\ge16^{13}$. The following table is the reason the
division can be shared.

| Request | Outcome | $V\bmod341$ | Value at end of subtraction | Actual action |
|---|---|---|---|---|
| A | Success | 0 | 0 | A |
| B | Failure | 220 | 0 | A |
| A | Failure | 124 | $-217$ | B |
| B | Success | 0 | $-220$ | B |

The negative values describe how many divisions by 18 to perform in Section 4.
All iterates of the map are positive integers.

For actual action A multiply the original $V$ by $Rq^2/p$. For actual action B
multiply by $N/q$. Then halve until odd. The two possible results are

$$
 R\,p^{\ell_1-1}q^{\ell_2+2}5^j,\qquad
 R\,p^{\ell_1+1}q^{\ell_2-1}5^{j+\delta}.
$$

The data and next address are precisely those in Section 1. Both results
before halving are even multiples of $R$, and each halving starts at a
multiple of $2R$. All these operations take finite time.

## 3. Exact specification of the map

The choices below specify the map without expanding its coefficients.

### Transfer rates and scales

Put

$$
 \eta=\frac{3N-109}{8q^3},\qquad W=Nq^2\eta,\qquad
 \alpha=p^2 5^\delta\eta,\qquad \beta=q^3\eta,\qquad
 \Delta=\frac{3N-16}{q}.
$$

Section 1 gives $N\equiv31+16/3\pmod{31^3}$. Also $N\equiv7\pmod{16}$ because
$M+\delta\equiv1\pmod4$. Thus $\eta$ is an odd positive integer coprime to 3,
and $\Delta$ is integral. Direct substitution gives the three identities

$$
 \frac W\alpha=\frac{Rq^2}{p},\qquad
 \frac W\beta=\frac Nq,\qquad
 (\beta+2)\Delta=3(W+2).
$$

The first two give the desired multipliers. The third allows the two negative
outcomes in the table to use the same affine return.

Choose the smallest integer $k\in[N/8,N/7]$ with $k\equiv1\pmod6$ and
$2k\equiv1\pmod\eta$. The interval has length $N/56>6\eta$, so it contains a
solution. The formulas give

$$
 k>217+\Delta,\qquad \alpha>\beta>2k+2.
$$

Indeed $\beta=(3N-109)/8$, $p^2 5^\delta>q^3$, and $N>10^6$ suffices for the
numerical inequalities.

Choose the least $a>k+20$ for which an integer $b>k+20$ with $b\equiv4\pmod6$
satisfies

$$
 h_J=1+\alpha(a-k+11)-2k=\beta(b-k+217)-217W.
$$

This determines $b$. Integer solutions exist because $\gcd(\alpha,\beta)=\eta$
divides $2k-1$ and $W$. Solutions may be increased by multiples of
$(q^3,p^25^\delta)$, and $p^25^\delta$ is coprime to 6. The equality modulo 2
forces $a$ even. Put

$$
 h_H=1+\alpha(a-k+1),\qquad h_D=1+\alpha(a-k)-2k+2+\beta.
$$

All three $h$ values exceed 2.

### Offsets

Define

$$
 L=\frac{18^3-1}{18^\Delta-1},\qquad P=161^{16\alpha},\qquad
 Q=32P-3^{16\alpha},\qquad B_*=144PQ.
$$

Take $o_J$ to be the greatest integer below $-B_*$ that is a multiple of
$2(18^\Delta-1)$ and is $669\bmod81$. The two moduli are coprime. Set $o_U=2^k
L o_J$. Choose the unique $e$ in $[-B_*,0)$ satisfying

$$
\begin{aligned}
 e&\equiv1\pmod9, & e&\equiv5\pmod{16},\\
 e&\equiv3^{2k-2}o_U/2\pmod P, &
 3^{16\alpha-2k}e&\equiv32P o_J\pmod Q.
\end{aligned}
$$

Here $o_U$ is an even integer and $P$ is coprime to 6. The last modulus $Q$ is
coprime to $6P$, so this is a Chinese remainder problem of period $B_*$. Put

$$
\begin{aligned}
 o_H &= e-18^{216}(L-1)o_J, & o_E&=2^k e,\\
 o_D &= o_U+\frac{3^{\beta-2k+2}}P\left(e-3^{2k-2}o_U/2\right),\\
 o_C &= \frac{32P o_J-3^{16\alpha-2k} e}{Q}, &
 o_F&=(9o_C+11)/8.
\end{aligned}
$$

These offsets are negative integers. For $o_C$ the congruence gives
integrality, and $|e|<|o_J|$ gives negativity. Modulo 81 it equals $o_J$.
Modulo 16 it is $3^{-2k}e\equiv9\cdot5\equiv669$, since $k$ is odd. Thus
$o_C\equiv669\pmod{1296}$ and $o_F\equiv754\pmod{162}$. For $o_D$ integrality
follows from the congruence modulo $P$, and negativity follows by writing it
as $(1-3^\beta/(2P))o_U+3^{\beta-2k+2}e/P$. The other signs and integrality
follow directly from $0<L<1$ and the choice of $o_J$.

### Reading the 18 rows

For an input $z>0$ take $r=z\bmod18$. If $r=0$ return $z/18$.
On each other row of [the table](../evidence/assets/table18.csv)
use the source and target labels $s,s'$ and columns $u,v,c,m$ to
return

$$
 \boxed{\displaystyle f(z)=2^{m+u}3^{2m+v}161^c(z-o_s)+18^m o_{s'}.}
$$

The CSV uses `hJ,hH,hD` for $h_J,h_H,h_D$. For row 9 alone use
$o_{\text{0}}=0$ and $o_{\text{B}}=o_U-2^k o_J$. For rows marked `pad` set
$m=\max(k+1,1-u,1-v)$. The parameters $u,v,m$ are local to the row. Write
$m_{\max}$ for the largest such $m$ over all rows. With $O$ the largest
absolute value among all the offsets, including $o_{\text{B}}$, choose $I$ as
the least positive even integer such that

$$
 161^I>(O+1)18^{m_{\max}}.
$$

The last two columns of the CSV are explanatory. No control or marker needs to
be stored externally.

**Global arithmetic.** For a `pad` row the slope is an integer multiple of 18.
Divide the formula by $18^m$ and write the resulting slope as $A=2^u3^v161^c$.
When $c=I$ or $I+1$ we have $A>O+1$ by the bound on $I$. Since $o_s\le-1$,
$A(z-o_s)+o_{s'}>z$. In rows 3 and 6 the source and target offsets coincide,
and the slopes before padding are $32P/3^{16\alpha}$ and $2P/3^\beta$, both
greater than one. With negative offsets these rows also strictly increase
every positive input.

The three remaining nonzero rows simplify to

$$
\begin{aligned}
 f_7(z)&=18(8z-11)/9,\\
 f_{11}(z)&=18^3(9z+11)/8,\\
 f_9(z)&=2^k z+18^{217}2^k(L-1)o_J.
\end{aligned}
$$

Their coefficients are integers. For $z\equiv7\pmod{18}$ the numerator $8z-11$
is divisible by 9. For $z\equiv11\pmod{18}$ the numerator $9z+11$ is even. At
residue 9 the first term is divisible by 18 and the second term is a positive
multiple of 18. All three increase the least input in their class, and their
slopes exceed one. This proves the global claims even for inputs outside the
simulation.

## 4. Why the table implements Section 2

Encode a label $s$, two working counters $X,Y$ and a marker exponent $t$ by

$$
 R_s(X,Y,t)=o_s+k_s2^X3^Y161^t.
$$

Here C names a control when used as a label, and $C$ in $81^C$ is the program
constant. The initial input at guard register $n$ is

$$
 \boxed{\displaystyle z_0(n)=R_H(R\,11^{540n+10}31^2 5^{2S}-1,0,I).}
$$

It is positive by the choice of $I$. The subtraction of 1 is part of every
entry to H.

| Label | Scale $k_s$ | $o_s\bmod18$ | Repeated step $(\Delta X,\Delta Y)$ | Exit rows |
|---|---|---|---|---|
| H | $3^{h_H}$ | 1 | $(-5,16\alpha)$ | 10, or 9 after passing zero |
| F | $9$ | 16 | $(-1296,16\alpha)$ | 7 |
| J | $3^{h_J}$ | 12 | $(-341,341W)$ | 3, or 9 after passing zero |
| D | $3^{h_D}$ | 15 | $(-2R,R\alpha)$ | 6 |
| C | $8$ | 3 | $(5,-16\alpha)$ | 11, 13, 5, 17, or 7 at stop |
| E | $3\cdot2^a$ | 2 | $(1,-\alpha)$ | 14, 8 |
| U | $2^b$ | 6 | $(1,-\beta)$ | 4 |

The third column follows from the offset congruences. In particular
$L\equiv1\pmod9$ using the inverse of its denominator, $2^k\equiv2\pmod9$, and
$o_D-o_U$ is an odd multiple of 9. Thus $o_U\equiv6$ and $o_D\equiv15$ modulo
18.

For each standard transition in the CSV with counter changes $x,y$, the two
exponents $u,v$ satisfy

$$
 2^u3^v=(k_{s'}/k_s)2^x3^y.
$$

Consequently $f(R_s(X,Y,t))=18^m R_{s'}(X+x,Y+y,t+c)$. Whenever that
destination is integral and has nonzero residue, exactly $m$ divisions by 18
undo the extra factor. We next justify the cases with a different number of
divisions.

### Rows 3 and 6 each have two interpretations

The formulas on these rows, divided by their respective $18^m$, are

$$
 g_3(z)=o_C+32P\,3^{-16\alpha}(z-o_C),\qquad
 g_6(z)=o_U+2P\,3^{-\beta}(z-o_U).
$$

First consider J finishing at $X=0$. Its scalar has residue 3. The intended
transition is to E, adding $k+5-a$ to $X$, $\alpha(a-k-5)$ to $Y$, and
$16\alpha$ to $t$. The desired unpadded map equals $18^k g_3(z)$ because

$$
 1+\alpha(a-k-5)-h_J=2k-16\alpha,\qquad 18^k g_3(o_J)=o_E.
$$

The scale at E contributes $2^a$ and the change in $X$ contributes
$2^{k+5-a}$, giving a factor $2^k$ over the C loop. The first equality
gives the remaining factor $3^{2k}$. The second matches the values
at $o_J$ by the definition of $o_C$. Thus the table gives exactly $18^{m-k}$
times the desired E state.

Next consider D finishing at $X=0$. Its scalar has residue 6. Move to E with
changes $k-a,\alpha(a-k),16\alpha$. This time

$$
 1+\alpha(a-k)-h_D=2(k-1)-\beta,\qquad 18^{k-1}g_6(o_D)=o_E.
$$

The second equality uses the term $3^{2k-2}o_U/2$ in the offset $o_D$. The
output is $18^{m-k+1}$ times the desired E state. Both counts of divisions are
positive by the definition of `pad`.

### Row 9 handles all three cases that pass zero

H starts with the reload dividend minus 1. For dividend $5r+1$ the loop
reaches $X=0,Y=16\alpha r$. Row 10 enters C at $X=1$, which restores the
original dividend. For $5r$ the final subtraction gives a formal $X=-1$ and
$Y=16\alpha r$.

J starts with $(V,0)$ on request A and $(V-220,220W)$ on request B. Throughout
the subtractions $Y=W(V-X)$. At $X=0$, row 3 therefore receives $Y=WV$. The
two cases that pass zero have formal $X=-217$ or $-220$ from Section 2.

Let $-d$ be the formal negative $X$ in one of these three cases. The table
still has its factor $18^m$. After $m-d$ divisions, the integer is exactly

$$
 z=3^{h_s+Y+2d}161^t+18^d o_s,\qquad s\in\{H,J\}.
$$

Here $t$ includes the marker increment of the last subtraction. The first term
is an odd multiple of 9, the second a multiple of 18. This proves the exact
number of divisions to row 9.

For H, direct substitution gives

$$
 f_9(z)=18\,R_E(k-1-a,\ Y+\alpha(a-k+1),\ t).
$$

Indeed $o_H+18^{216}(L-1)o_J=e$ and $h_H=1+\alpha(a-k+1)$. E will transfer
$Y/\alpha=16r$ after the two constant adjustments cancel.

For J, write $\sigma=0$ when $d=217$ and $\sigma=\Delta$ when $d=220$. Then

$$
 f_9(z)=18^{217+\sigma}
 R_U\big(k-b-217-\sigma,\ WV+\beta(b-k+217+\sigma),\ t\big).
$$

To verify the constant term use

$$
 18^d2^k o_J+18^{217}2^k(L-1)o_J=18^{217+\sigma}o_U,
$$

which for $d=220$ reduces to $18^3+L-1=18^\Delta L$. The net power of 2 on
both sides is $k$. The power of 3 after removing $18^{217+\sigma}$ is

$$
 h_J+W(V+d)+2(d-217-\sigma)=WV+\beta(b-k+217+\sigma).
$$

The $d=217$ case is the second definition of $h_J$. The difference between the
two cases is exactly $3(W+2)=(\beta+2)\Delta$.

### Checking all transitions and residues

For H, F, J and D, $X>0$ gives $o_s\bmod18$ and $X=0$ gives $o_s+9\bmod18$.
This follows from the scale being divisible by 9 and the other factors being
odd except for $2^X$. For C, E and U the net power of 2 is positive. While
$Y>0$ the lower bounds on $Y$ are $16\alpha,\alpha,\beta$ respectively, so at least two
factors of 3 remain. At the end $Y=0$ and the factor $161^t$ is $(-1)^t$
modulo 9. The following checks also prove that each transfer stops at exactly
$Y=0$.

* **F and C.** F always starts at a multiple of 1296. It accumulates
  $16\alpha$ per subtraction and enters C by row 7. C adds 5 per $16\alpha$
  removed. This realizes one consumption, or restores a reload dividend on the
  other entry from H. The marker is even in C and F. At the end of C the
  residue is $3+8\cdot2^X\bmod18$. The cases $X\equiv0,3,4,2\pmod6$ give rows
  $11,13,5,17$ respectively, hence F, H, J for A, and J for B. Row 13 performs
  the initial H decrement, and row 17 includes the initial B shift.
* **E.** The initial values of formal $X$ can be negative, but the net
  exponents of 2 are $k+5,k,k-1$ on entry from J, D, H respectively, and only
  increase. E adds one to $X$ per $\alpha$ removed from $Y$. From the ordinary
  J exit this gives $(k+5-a)+(WV+\alpha(a-k-5))/\alpha=WV/\alpha=Rq^2V/p$.
  This is integral because the actual action is A. From D the two adjustments
  also cancel and the result is the input to D divided by 2. The H case gives
  the $16r$ already calculated. Thus each scratch amount is a positive
  multiple of $\alpha$. At $Y=0$, since $a$ is even, $X+t$ even gives row 14
  to D, and $X+t$ odd gives row 8 to H with the initial decrement.
* **U.** Its initial net exponent of 2 is $k-217-\sigma>0$. U adds one to $X$
  per $\beta$ removed from $Y$. The row 9 formula gives $WV/\beta=NV/q$,
  integral because the actual action is B. Thus the scratch amount is a
  positive multiple of $\beta$. The resulting $X$ is an even multiple of $R$,
  hence divisible by 6. With $t$ even and $b\equiv4\pmod6$ this gives row 4 to
  D.
* **D.** Each input is a positive multiple of $2R$. The repeated step builds
  $R\alpha$ units of scratch for every $2R$ removed. The shared exit by row 6
  and the E transfer give the desired halving. This continues until the first
  odd result, which enters H.

To check marker parity, the only odd increment is $I+1$ on the H loop. At H
entry $t$ has the parity of the adjusted $X$. Initially the unadjusted input
is odd. Entry from C also has an odd dividend and even marker. Entry from E
has $X+t$ odd before the decrement. Each H subtraction by 5 preserves the
equality of parities. Thus the ordinary exit from H to C has even marker, and
the case passing zero enters E with odd marker. That E transfer produces an
even $16r$, so row 8 returns it to H. All other E transfers have even marker,
giving the required even/odd test. This closes the induction and shows that
the exits used above are nonzero residues. Positivity of the represented
states follows from the positive seed and the global arithmetic in Section 3.

## 5. Six-cycles, output and divergence

At stop, C finishes with $X\equiv5\pmod{54}$ and even $t$. Since
$161\equiv-1\pmod{162}$ and $2^{54}\equiv1\pmod{81}$,

$$
 z=o_C+8\cdot2^X161^t\equiv669+8\cdot2^5\equiv115\pmod{162}.
$$

Every $z=115+162l$ for $l\ge0$ lies on a six-cycle. With $w=101+144l$, the two
formulas from Section 3 give $f_7(z)=18w$ and $f_{11}(w)=18^3z$. Hence

$$
 z\to18w\to w\to18^3z\to18^2z\to18z\to z.
$$

Only the first entry before return is 7 modulo 18, proving exact period six.
For $l=0$ the cycle is
$$
 115\to1818\to101\to670680\to37260\to2070\to115.
$$

Before halt every visit to row 7 is an exit from F. Since its dividend
was a positive multiple of 1296, at least one subtraction has placed
$16\alpha$ units in $Y$. After row 7 and one division, C therefore uses
row 3. An input congruent to 115 modulo 162 would give row 11 at that
point. Thus the first visit to this progression occurs exactly at halt.

On that first visit $Y=0$ and $161^t$ is odd. The terminal BB left
$(\ell_1,\ell_2)=(540n'+12,0)$, so
$$
 X=v_2(z-o_C)-3,\qquad n'=\frac{v_{11}(X)-12}{540}.
$$
Return $v_2(n')$ for the interpreter. On arbitrary inputs return zero
if any valuation would have a nonpositive argument or the division
is inexact. The output test uses modulus 162. Stopping at every visit
to row 7 would interrupt ordinary computations.

On an infinite computation the register after $s$ guards is at least $103^s$.
At those guard boundaries the H encodings form an unbounded subsequence. Any
repeated scalar would force a bounded periodic tail, so no scalar repeats.
Distinct positive integers eventually leave each finite initial interval. Thus
the orbit tends to infinity.

The computable function $n\mapsto z_0(n)$ reduces nonhalting to divergence of
this single fixed map. Conversely, on the positive integers an orbit fails to
diverge exactly when a value repeats. Waiting for a repeat semidecides the
complement. This proves $\Pi^0_1$-completeness.

For this function, 18 is the least modulus admitting an affine description.
Otherwise, if $18\nmid d$, the multiples of $d$ include infinitely many
multiples of 18 and infinitely many nonmultiples. The same affine row would
have to equal $z/18$ identically and strictly increase some inputs.
