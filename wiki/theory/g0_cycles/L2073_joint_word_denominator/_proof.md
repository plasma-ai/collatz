---
name: theory/g0_cycles/L2073_joint_word_denominator/_proof
desc: "Proof of L2073: Two reduced conductors give the exact ordinary-source denominator; clearing their product alone does not impose unit forcing."
tags: []
sources: []
created: 2026-10-27T02:00:00Z
updated: 2026-10-27T02:00:00Z
---

# theory/g0_cycles/L2073_joint_word_denominator/_proof

***

Put $P=3^t$, $Q=2^a$, $D=Q-P$, $M=Q+P$. Composing the unsigned and
signed recurrences gives

$$\bar x=\rho/D,\qquad v=\rho_R/M.$$

Here $\rho$ is a sum of positive odd-word terms; $\rho_R$ uses the same
terms with signs. The final-letter term is even unless the word has
length one, while the first term is odd. Thus both numerators are odd,
and reduction modulo 3 shows that they and both denominators are prime
to 3. This holds at each cyclic rotation. Also

$$\gcd(D,M)=1,\qquad q\mid D,\qquad d\mid M,$$
$$|v|\le\frac{\rho}{M}=\frac DM\bar x<\bar x.$$

In particular $\bar x>0$, and both slots

$$z=(\bar x+v)/2,\qquad w=(\bar x-v)/2$$

are positive. Write $\bar x=s/q$ and $v=r/d$ in lowest terms. Both $s$
and $r$ are odd. The slot numerators $(ds\pm qr)/2$ are integers and
coprime to $qd$: for a prime dividing one denominator, the other term is
a unit modulo that prime. Therefore each slot has reduced denominator
exactly $qd$.
The reduced denominators $q,d$ are unchanged along the word: multiplication
by 3 and division by powers of two preserve coprimality to each odd
denominator, which is prime to 3.

On a normal edge the slots evolve as

$$z'=\frac{3z}{2^f},\qquad w'=\frac{3w+1}{2^f};$$

on a reversal those two outputs are interchanged. In a block from one
reversal output to the next, of length $n_j$ and total $A_j$, the
homogeneous slot gives

$$w_{j+1}=\frac{3^{n_j}z_j}{2^{A_j}}.$$

The denominators of both slots are odd, so $2^{A_j}$ divides $qd z_j$.
Since $A_j\ge H+1\ge2$, $z_j$ is even in the 2-adic sense and
$w_j=\bar x_j-z_j$ is odd. The displayed identity then proves that

$$u_j=\frac{qd z_j}{2^{A_j}}$$

is a positive odd integer coprime to $qd$. At intermediate normal phases,
the remaining final reversal exponent is at least $H+1$, so $z$ remains
divisible by $2^{H+1}$ in the odd-denominator rational ring and $w$ remains
odd.

Now put

$$X=Bz+w,\qquad Y=z/B+w.$$

These are positive odd-denominator rationals with odd reduced numerator,
and $0<Y<X<B^2Y$. On a normal edge they both use exponent $f$. On a
reversal they satisfy

$$X'=\frac{3Y+1}{2^{f-H}},\qquad
Y'=\frac{3X+1}{2^{f+H}}.$$

Both exponents are positive. Following one branch through two copies of
the normalized word returns to its starting phase because the number of
interchanges in one copy is odd. This is one closed ordinary rational
source. The oddness of every output proves that the exponents are
literal valuations, not upper bounds. The exponent differences alternate
at the reversals, so the two half totals are $a+H$ and $a-H$, and the
cyclic half discrepancies have magnitude $H$.

The reduced denominators of $(B+1)\bar x$ and $(B-1)v are respectively
$q/\gcd(q,B+1)$ and $d/\gcd(d,B-1)$. They are coprime. Their sum or
difference cannot cancel a prime from one denominator against the other.
Division by $2$ or $2B$ introduces no new odd denominator, and the
construction above already proves that no even denominator remains.
Consequently every $X,Y$ has exact reduced denominator

$$\delta=
\frac q{\gcd(q,B+1)}
\frac d{\gcd(d,B-1)}
=\frac{qd}{\gcd(qd,G_H)}.$$

Since $\gcd(u_j,qd)=1$, the height-normalized core $(G_H/qd)u_j$ has
the same denominator $\delta$. This proves all the equivalences.

The normalization is consistent with
[[theory/g0_cycles/L2051_constant_height_integer_difference_return/_index|L2051's height-normalized cores]]:
its factor is $G_H$, not $G_{\rm den}$. This is a comparison with that
result, not an additional premise in the proof.

For $f=(2)$, $R=\{0\}$ and $H=1$, one has
$\bar x=1$, $v=1/7$, $G_{\rm den}=7$, $G_H=1$, $u=1$ and
$(X,Y)=(11/7,5/7)$. The height-normalized core is $1/7$.
Clearing the denominator gives the genuine forcing-7 cycle through
$5,11$. Thus automatic integrality of $u$ cannot exclude non-unit
forcing or imply ordinary source integrality.

## A necessary local floor for a negative reversal

For an ordinary integer source at a reversal with $U<0$, put
$u=|U|$ and $S=X+BY$. Divisibility at the reversal gives
$3S+B+1\equiv0\pmod{2B}$ and $3u+B-1\equiv0\pmod{2B}$,
while positivity gives $u<(B-1)S/(B+1)$.
If $H$ is odd, $B\equiv2\pmod3$, so the least positive admissible
$S$ in its residue class is $(5B-1)/3$. If $H$ is even,
the first two possibilities are $(B-1)/3$ and $(7B-1)/3$.
The former contradicts the cone because the least admissible positive
$u$ is $(5B+1)/3$. Hence necessarily

$$S\ge
\begin{cases}
(5B-1)/3,&H\text{ odd},\\
(7B-1)/3,&H\text{ even}.
\end{cases}$$

These inequalities give $\bar x=S/(B+1)>1$ except at the possible
boundary $H=1,S=3$. There the cone requires $u<1$, impossible for a
positive integer, so $S\ge7$ instead and $\bar x>1$ still holds.
These are necessary coarse bounds; attainment by a complete ordinary
source is not asserted, and they do not exhaust possible local coupling.
