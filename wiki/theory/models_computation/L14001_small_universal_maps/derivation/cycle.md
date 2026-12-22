---
name: theory/models_computation/L14001_small_universal_maps/derivation/cycle
title: A five-cycle for halting at modulus 28
desc: |
  One division row clears powers of 28. At a simulated halt two
  ordinary exit rows return to the same value in five scalar steps.
tags: []
sources: []
created: 2026-12-15T22:58:41Z
updated: 2026-12-15T22:58:41Z
---

# A five-cycle for halting at modulus 28

***

Use the [[theory/models_computation/L14001_small_universal_maps/derivation/_index|two-letter program and its addresses]]
for $D=28$. Set $K=81^C$ and $Z=11^a31^b$. At address $i$ enter H
with counters $X=KZ5^{M+i}$ and $Y=0$.

## Reading the outgoing address

Exchange all factors of 5 for factors of 16. The other factors
$11,31,81,16$ are all 1 modulo 5, so the final failed division leaves
remainder one. Initially the result is $Z16^{d_i}81^C$.

One consumption divides by $1296=16\cdot81$ to obtain a quotient $h$
and returns $5h$. While $3\mid h$, factors of 81 remain. Continue if
$5h$ is even and first exchange all the fives for sixteens if it is
odd. Thus a factor 16 is available for every consumption. The sum of
the counts of fives and sixteens stays $d_i$. When
$0<j=j(i)=C\bmod d_i<d_i$, after $C$ consumptions
$$
 X=Z16^{d_i-j}5^j,\qquad h=X/5\equiv(-1)^{a+j-1}\pmod3 .
$$
The result is even. The address rule selects A for $h\equiv2$ and B
for $h\equiv1$ modulo 3. When $j=0$ there is no last exchange.
The odd result $X=Z5^{d_i}$ is the stop case below.

## Arithmetic of the two letters

At A divide by 11 and at B by 31. On success multiply the quotient
by $K31^2 5^M$ and $K11\,5^M$ respectively. On failure the original
dividend has remainder one. In fact $i,j$ are multiples of 15 and
$M\equiv29\bmod15$. Both 5 and 16 have orders dividing 15 modulo
11 and 31. At a failed A we have $a=0$ and $b\equiv9\bmod60$.
At a failed B we have $b=0$ and $a\equiv12\bmod60$. Hence
$$
 16^{29}\cdot31^9\equiv1\pmod{11},\qquad
 16^{29}\cdot11^{12}\equiv1\pmod{31}.
$$
On failure multiply the original dividend by $K31^3 5^{M+4S}$ for A
or $K11^2 5^{M+4S}$ for B. These changes give the extra three or
two units and the address displacement $4S$. Remove the powers of
two by repeated halving. The result is $K11^{a'}31^{b'}5^{M+i'}$
with the prescribed data and address. Each exchange reduces the number
of fives and each consumption removes one factor of 81.

## The twenty-eight rows

Work with $z\ge 0$ and set $T(z+1)=F(z)+1$. Use row $r=z\bmod 28$ of
the [affine table](../evidence/assets/table28.csv). Write $U_A$ and
$\tau$ for the entries denoted by UA and T in the table. With $\delta=4S$
the constants are

$$
\begin{aligned}
U_A&=31^2\,5^M, & V&=11\,5^M,\\
P&=31^3 K5^{M+\delta}, & Q&=11^2 K5^{M+\delta},\\
\tau&=341K5^\delta.
\end{aligned}
$$

The identities $\tau U_A=11P$ and $\tau V=31Q$ will let a single
control handle both failed tests.

Row 0 sets $F(z)=z/28$. In each other row the five entries after $r$
are $\alpha,\beta,m,o,o'$ and give the rule

$$
F(z)=2^\alpha 7^\beta(z-o)+28^m o'.
$$

All these rows have $\alpha,\beta\ge0$, $\alpha+\beta>0$, $m\ge1$,
$0<o\le r$ and $o'>0$. Consequently $F(z)$ is an integer and exceeds
$z$ on every nonzero residue. In fact each such image is a multiple of
28. To check this directly it suffices to check

$$
28\mid 2^{\min(\alpha,2)}7^{\min(\beta,1)}(r-o)
$$

in the table. For example row 15 has $r-o=14$ and $\alpha=5$.
Row 0, including $F(0)=0$, completes the definition on the whole
domain. All slopes are positive.

The least affine modulus of this map is 28. Indeed, for any other
affine modulus $d$, the progression of multiples of $d$ contains
infinitely many multiples of 28, forcing its affine rule to be $z/28$.
It also contains infinitely many integers congruent to $d$ modulo 28.
Every slope off row 0 is at least 2, so $28\mid d$. Translating by one
preserves the affine moduli.

### How to check the table

At control $s$ represent the counters $X,Y$ by

$$
z_s(X,Y)=k_s\,2^X49^Y+o_s.
$$

The following table lists the constants and the rows used by each control.
The continuing step adds the displayed pair to $(X,Y)$ and stays in the
same control unless an arrow directs it elsewhere. An exit preserves both
counters except for the two changes at A and B given below. Subscripts
$0,1$ mean even and odd in the C and E controls.

| Control | $(k_s,o_s)$ | Continuing row and change | Exit rows and destinations |
| --- | --- | --- | --- |
| D | $(14,1)$ | $1\ (-2K,1)$ | $15\to\mathrm E_0$ |
| F | $(14,12)$ | $12\ (-1296,1)$ | $26\to\mathrm C_0$ |
| H | $(7,2)$ | $2\ (-5,1)$ | $9\to\mathrm R$, $16\to\mathrm C_1$ |
| A | $(7,4)$ | $4\ (-11,U_A)$ | $11\to\mathrm E_0$, $18\to\mathrm U$ |
| B | $(7,13)$ | $13\ (-31,V)$ | $20\to\mathrm E_0$, $27\to\mathrm U$ |
| R | $(8,17)$ | $17\ (16,-1)$ | $25\to\mathrm H$ |
| U | $(16,3)$ | $3\ (\tau,-1)$ | $19\to\mathrm D$ |
| $\mathrm C_0$ | $(4,6)$ | $6\ (5,-1)\to\mathrm C_1$ | $10\to\mathrm F$, $14\to\mathrm A$, $22\to\mathrm B$ |
| $\mathrm C_1$ | $(16,7)$ | $7\ (5,-1)\to\mathrm C_0$ | $23\to\mathrm H$ |
| $\mathrm E_0$ | $(16,5)$ | $5\ (K,-1)\to\mathrm E_1$ | $21\to\mathrm D$ |
| $\mathrm E_1$ | $(16,8)$ | $8\ (K,-1)\to\mathrm E_0$ | $24\to\mathrm H$ |

Row 18 adds $P-1$ to $X$ and row 27 adds $Q-1$ to $X$. At a stop the
encoding of $\mathrm C_1$ uses row 15, as shown below.

For any listed move from $s$ to $t$ with changes $(x,y)$, factor

$$
(k_t/k_s)2^x49^y=2^u7^v.
$$

To reproduce the row use $o=o_s$, $o'=o_t$ and

$$
m=\max(0,\lceil-u/2\rceil,-v),\qquad
\alpha=u+2m,\qquad \beta=v+m.
$$

For example the continuing step at F has $(u,v)=(-1296,2)$, giving
$(\alpha,\beta,m)=(0,650,648)$. At A the move to U has
$(u,v)=(P+3,-1)$, giving $(P+5,0,1)$. This calculation checks the
coefficient columns without expanding any program constant. It gives

$$
F(z_s(X,Y))=28^m z_t(X+x,Y+y).
$$

The next $m$ steps divide by 28. We check that on the simulated paths
the resulting state always selects the intended nonzero row.

### Divisions and returns

At D and F the residue is $o_s$ for $X>0$ and $o_s+14$ for $X=0$.
At H, A and B the three cases $X\ge2$, $X=0$ and $X=1$ give
$o_s,o_s+7,o_s+14$, since $49^Y\equiv1\pmod4$. Thus the first five
controls divide by repeated subtraction. D and F divide exactly.
The only possible remainders at H, A and B are zero and one, so any
continuing subtraction is safe.

At the remaining controls $Y>0$ gives residue $o_s$. At $Y=0$ the
residue is $o_s+k_s 2^{X\bmod 3}$ modulo 28 since $4\mid k_s$ and
$2^3\equiv1\pmod7$. The C and E subscripts record the parity of $X$.
Each transfer changes that parity because both 5 and $K$ are odd.

**Reload.** H takes $5h$ to $(0,h)$ at R. The transfer there gives
$(16h,0)$ and returns to H by row 25. Throughout a reload at least one
factor of 81 remains, so $3\mid h$. When H instead receives $5h+1$ it
passes $(1,h)$ to $\mathrm C_1$. The C transfers add back $5h$ and
restore the dividend. At this point the dividend is even, since the
reload has replaced at least one factor of 5 by 16. It is still divisible
by 3, so $\mathrm C_0$ takes row 10 to F.

**Countdown.** F takes $1296h$ to $(0,h)$ at $\mathrm C_0$. After the
transfer $X=5h$. If $3\mid h$, even $X$ uses row 10 for the next
division, and odd $X$ uses row 23 to reload. If $3\nmid h$ and $X$ is
even, then $h\equiv2\pmod3$ gives $X\equiv1\pmod3$ and row 14 to A.
The other case $h\equiv1\pmod3$ gives $X\equiv2\pmod3$ and row 22 to B.
The odd final result occurs only at stop.

**Tests.** Exact division of $11h$ at A or $31h$ at B gives
$(0,U_Ah)$ or $(0,Vh)$ at $\mathrm E_0$. For a dividend $11h+1$,
row 18 takes $(1,U_Ah)$ to $(P,U_Ah)$ at U. For $31h+1$, row 27
takes $(1,Vh)$ to $(Q,Vh)$ there. After the transfer the respective
values are

$$
P+\tau U_Ah=P(11h+1),\qquad Q+\tau Vh=Q(31h+1).
$$

These are the required failure products. Both are divisible by $K$,
hence by 3, so U exits by row 19. Both are even since the dividends
are even.

**Halving.** The E transfers multiply the amount received by $K$, so
the result is divisible by 3. Even results go by row 21 to D. Odd
results go by row 24 to H. Every entry to D is an even multiple of
the odd integer $K$. Thus D divides exactly by $2K$ and sends the
quotient through $\mathrm E_0$, halving the original value. All
transfers empty a finite counter, and each halving removes a factor
of 2. The next instruction starts in H with $Y=0$ and the required
$X=K11^{a'}31^{b'}5^{M+i'}$.

### The five-cycle

At stop the address $i$ is even, so $d_i=M+i\equiv29\pmod6$.
Writing $N_f$ for the final register, the C transfers end at
$\mathrm C_1$ with $Y=0$ and

$$
X=11^{60N_f+10}31^{10}5^{d_i}
\equiv11^{10}31^{10}5^{29}\equiv20\pmod{21}.
$$

Here the three bases are units modulo 21 and their sixth powers are
1 there. Since $2^{21}\equiv1\pmod{49}$, the raw value satisfies

$$
z=16\cdot2^X+7=15+8(2^{X+1}-1)\equiv15\pmod{196}.
$$

Row 15 gives $28w$ with $w=(8z+27)/7$. In particular
$w-21=8(z-15)/7$ is a multiple of 28. Row 21 then gives
$2\cdot7^3(w-5)+28^2=28^2z$. Including the divisions, the raw orbit is

$$
z\longrightarrow28w\longrightarrow w\longrightarrow
28^2z\longrightarrow28z\longrightarrow z.
$$

The first step changes the residue, and five is prime. The least
period is therefore five.

## From a register to a seed

Enter H at address $2S$ with $a=60N+14$, $b=0$ and $Y=0$. The positive
seed is given by

$$
X_0=K11^{60N+14}5^{M+2S},\qquad n(N)=7\cdot2^{X_0}+3.
$$

This is computable with all map coefficients fixed. A halting computation
reaches the five-cycle just proved. In an infinite computation the register
after $s$ guards is at least $103^s$, giving an unbounded subsequence
of the orbit at guard entries.

A repeated value in a deterministic orbit implies eventual periodicity.
An unbounded orbit therefore visits each bounded set of positive integers
only finitely often and tends to infinity. This gives the reduction from
nonhalting to divergence. On arbitrary seeds, failure to diverge can be
semidecided by waiting for a repetition. Thus divergence for this one
map is $\Pi^0_1$-complete under computable many-one reductions.
