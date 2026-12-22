---
name: theory/models_computation/L14001_small_universal_maps/derivation/reset
title: Tables with a separate halt residue
desc: |
  At moduli 35 and 36 a countdown reads the incoming instruction
  and recovers its next address. A reserved row can reset, fix or
  expose the final register.
tags: []
sources: []
created: 2026-12-15T22:58:41Z
updated: 2026-12-15T22:58:41Z
---

# Tables with a separate halt residue

***

Use $a,b,i,S,M,C,d_i,j(i)$ from the
[[theory/models_computation/L14001_small_universal_maps/derivation/_index|pass and address construction]].
Write $D$ for the modulus. The parameters in the two columns are
$$
\begin{array}{c|cc}
 D&35&36\\ \hline
 p&31&11\\
 e&2&1\\
 u&5&2\\
 v_0&7^4&9\\
 \epsilon&6&2
\end{array}
$$
Here $p$ is the second data prime and $u,v_0$ are encoding bases.
Put $J=2^{M-1}5^{eC}$ and $G=3^{2S}$.

## Which letter to execute

Enter L with $X=Z3^i$, $Y=0$, where $Z=7^a p^b$.
Multiply by $2J$ and exchange every factor of 3 for a factor of 2.
This gives $Z2^{d_i}5^{eC}$. One consumption takes the quotient $h$
on division by $2\cdot5^e$ and returns $3h$. While $5\mid h$, repeat.
Whenever $3h$ is odd and the countdown must continue, first exchange
all its threes for twos again. The sum of the two exponents stays
$d_i$. Thus the countdown makes exactly $C$ exact divisions.

For a nonzero target $j=j(i)$ the final value is
$$
 X=3h=Z2^{d_i-j}3^j,\qquad
 h\equiv 2^{a+M+i-j+3(j-1)}\equiv2^{a+i+2}\pmod5 .
$$
Indeed $p\equiv1\bmod5$, $M\equiv1\bmod4$ and $j$ is even.
So $X$ is even and $h\bmod5$ is 1 or 2 for A and 3 or 4 for B.
For the halt target zero there is no final exchange. The result
$X=Z3^{d_i}$ is odd, and $a\equiv1$, $i\equiv2$ modulo four give
$h\equiv2^{1+3(1+2-1)}\equiv3\bmod5$.

## Updating the data

For A and B take the following divisor $l$, quotient multiplier
$\delta$ and failure multiplier $f$.

| Letter | $l$ | $\delta$ | $f$ |
| --- | ---: | ---: | ---: |
| A | $7$ | $p^2$ | $p^3$ |
| B | $p$ | $7$ | $49$ |

On success use $\delta X/l$. In the failure case $X\equiv1\bmod l$.
Indeed $i,j$ are multiples of 30 and $M\equiv\mu\bmod30$.
At the failed A, $a=0$ and $b\equiv h_0\bmod60$, with
$h_0=24,4$ at 35, 36 respectively. At the failed B, $b=0$ and
$a\equiv c-2\bmod60$. For both columns, direct reduction gives
$$
 2^\mu p^{h_0}\equiv1\pmod7,\qquad
 2^\mu 7^{c-2}\equiv1\pmod p .
$$
On failure use $fGX$. The identity for a dividend $X=lh'+1$ is
$$
                   fGX=fG+7pG\delta h'.
$$
In either case remove all factors of 2. The result is
$7^{a'}p^{b'}3^{i'}$, including the address displacement $2S$ on a
failure. Every consuming, exchanging or halving loop has a decreasing
nonnegative count.

## Affine realization

Set $T(z+1)=F(z)+1$ for $z\ge0$. At control $s$ encode
$z=k_s u^X v_0^Y+o_s$. The following pairs are $(k_s,o_s)$.

| Control | $D=35$ | $D=36$ |
| --- | --- | --- |
| L | $(7,13)$ | $(18,8)$ |
| H | $(7,19)$ | $(18,10)$ |
| F | $(7,15)$ | $(18,4)$ |
| D (halving) | $(7,27)$ | $(18,14)$ |
| A | $(49,-31)$ | $(9,2)$ |
| B | $(2401,-26)$ | $(9,16)$ |
| R | $(5,5)$ | $(4,3)$ |
| E | $(5,1)$ | $(12,9)$ |
| U | $(5,24)$ | $(12,23)$ |
| C0, C1, C2, C3, C4 | $k=5$, offsets $3,12,11,2,23$ | $k=12$, offsets $5,15,12,6,1$ |

The key $w$ of a transition means the row
$r=(o_s+k_s w)\bmod D$. It suffices to know $u^X v_0^Y$ modulo
$D/\gcd(D,k_s)$. The table gives destinations and changes in $(X,Y)$.
An omitted pair is zero. The index $t$ in Ct runs cyclically modulo 5.

| Control | Key 0 | Key 1 | Other keys |
| --- | --- | --- | --- |
| L | L $(-1,J)$ | R | |
| H | H $(-3,1)$ | R | |
| F | F $(-2\cdot5^e,1)$ | C0 | |
| D | D $(-2,1)$ | E | |
| R | R $(2,-1)$ | H | 4 to F, also 7 to F at 36 |
| Ct | C$(t+1)$ $(3,-1)$ | respectively F, A, A, B, B | $\epsilon$ at C0 to H, at C3 to reset |
| A or B | same $(-l,\delta)$ | E | at 36 only, 2 to U $(fG-1,0)$ |
| U | U $(7pG,-1)$ | D | |
| E | E $(1,-1)$ | D | $\epsilon$ to L |

At L, H, F and D, key zero detects $X>0$, and key one detects
$X=0$. L transfers $J$ per unit and R returns twice the total.
H and R exchange one 3 for one 2. At R, $Y>0$ gives key zero.
At $Y=0$ the returned $X$ is even. Modulo 9 the possible powers
$2^X$ are $1,4,7$, with 1 exactly when $3\mid X$. At 35 the
power $5^X$ modulo 7 is 1 for $3\mid X$ and otherwise 4 here.
Indeed after the last exchange $X=Z2^{d_i}5^{2h'}$ for some $h'>0$,
which is 2 modulo 3 since $d_i$ is odd and $7,31\equiv1\bmod3$.

F divides into $Y$ and the C controls return three units per count,
finishing at index $h\bmod5$. At C, U and E, positive $Y$ gives
key zero. At $Y=0$, $X$ is a multiple of 3 at 35, so $5^X$ modulo
7 is 1 or 6 according to parity. This holds at C by construction,
at U by $3\mid G$, and at E since positive target addresses supply
a factor of 3 which division by 7, $p$ or 2 never removes. At 36
the corresponding test is $2^X\bmod3$. Thus the C exits implement
the quotient and halt tests above. E transfers the quotient unchanged
and uses D to halve until the result is odd. U implements the second
term of the failure identity and always reaches D with even $X$.

At A and B, full subtractions count $\delta$ per unit of quotient
in $Y$. An exact division exits at $X=0$. At 36 the key is
$2^X9^Y\bmod4$, so $X=1$ gives key 2 and U starts at $X=fG$.
At 35 the key is taken modulo 5 and $X=1$ still gives key zero.
We specify the two extra rows for this case below.

## Clearing denominators

On a move from $s$ to $t$ by $(x,y)$, put
$$
 \lambda=(k_t/k_s)u^x v_0^y,\qquad
 F(z)=D^m\big(\lambda(z-o_s)+o_t\big).
$$
At 35 choose $m\ge0$ least making $D^m\lambda$ integral.
At 36 require only that $D^m\lambda D$ and $D^m\lambda(r-o_s)$
be integral. All denominators divide powers of $D$. Row 0 sets
$F(z)=z/D$. When the new counters are nonnegative, $m$ visits to
row 0 remove the extra factor and reach the new control.
The reset row sets $F(z)=0$.

At 35 a subtraction with $X=1$ in A or B takes $m=l$.
After that row and **one** division by 35 the value is
$$
 k_* v_0^Y+o_*,\qquad
 k_*=k_s7^{4\delta+l-1},\qquad o_*=35^{l-1}o_s ,
$$
where $Y$ is the value before the subtraction. Indeed the factor
$5^{1-l}$ cancels $5^{l-1}$. The resulting residues are 21 for A
and 14 for B since $v_0\equiv1\bmod5$. At either extra row use
$(k_*,o_*)$ with key 1, destination U and change $(fG,0)$ from
$(0,Y)$. This gives the same U initialization as at 36.

The [[theory/models_computation/L14001_small_universal_maps/evidence/_index|row check]] enumerates the displayed
keys. They occupy every nonzero residue exactly once. To check
positivity on the entire progression $z=Dq+r$, remove the factors
$u^G$ and $v_0^J$ symbolically wherever they occur. Each rule has
the form $(Aq+B)f_0+c_0$ with an integer factor $f_0\ge1$,
$A>1$, $B\ge0$ and $B+c_0>0$, apart from division and reset.
These inequalities follow by substitution of the listed offsets
and ratios and are checked with integer fractions. In particular
the negative offsets are harmless even at $q=0$. The only row of
slope $1/D$ is row 0, including when reset is replaced by identity.
As in the [[theory/models_computation/L14001_small_universal_maps/derivation/cycle|28-row slope argument]], every
affine modulus of this map must be a multiple of $D$.

## Seed and stop value

At the first L use $X=7^{60N+c}3^{2S}$ and $Y=0$, so the seed is
$1+o_{\rm L}+k_{\rm L}u^X$. The only reset is at C3 with key
$\epsilon$, residue 32 at 35 and 30 at 36. Before resetting, the
raw integer is
$$
 z=k_{\rm C3}u^X+o_{\rm C3},\qquad
 X=7^{60N+c}3^{M+i},
$$
where $N$ now denotes the final clocked register. Indeed the second
data counter was drained before the halt letter. No earlier step
uses this residue. Testing for a power of $u$ recovers $X$, and
$N=(v_7(X)-c)/60$. This furnishes the output used in the
[[theory/models_computation/L14001_small_universal_maps/_proof|reduction]].
