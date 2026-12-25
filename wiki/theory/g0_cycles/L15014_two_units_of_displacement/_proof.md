---
name: theory/g0_cycles/L15014_two_units_of_displacement/_proof
desc: |
  The integer for a cut in L15013 does not vanish.
  For one displacement compare the two valuations. For two,
  read the first and last terms modulo eight and nine.
  The effective bound leaves 37 pairs for integer arithmetic.
tags: []
sources: []
created: 2026-12-24T11:34:59Z
updated: 2026-12-24T11:34:59Z
---

# theory/g0_cycles/L15014_two_units_of_displacement/_proof

***

For [[theory/g0_cycles/L15014_two_units_of_displacement/_index|L15014]]
Use the [[theory/g0_cycles/L15013_sums_of_consecutive_gaps/_index|cut and denominator identity of L15013]]
with $h\ell\equiv1\pmod k$ and the notation of the statement.
Put $U=\max(2^\ell,3^k)$. The phase $p_t=t\ell\bmod k$ permutes
the indices and $p_{t-h}=p_t-1\bmod k$. Write $\beta_{p_t}=B_t$,
where $B_t=c(2^{d_t}-2^{d_{t-h}-[p_t=0]})$.
For a distance $G$ between marks ending at time $s$,
put $m=k-G$ and

$$
 M=\sum_{i=0}^{m}\beta_{p_{s+i}}3^{m-i}2^{E_{s+i}-E_s}.
$$

The marks must include every nonzero coefficient. With
$W=\sum_p\max(0,\beta_p)$ and integral coefficients,
$M\ne0$ implies $q>3^G|D|/(2WU)$. The argument works also
if some gaps of the moved word are not positive.

## 1. A single position

Let $p$ be the phase of the change, $\delta$ its value,
$\mu=|\delta|$, $\eta=[p=k-1]$ and $z=2(2^\delta-1)$.
Mark the times of phases $0,p,p+1\bmod k$ even if a term cancels.
At $c=2$ add $1,z,-2^{-\eta}z$ at these respective phases.
For $\delta<0$ multiply the coefficients and $c$ by
$2^{\mu-1+\eta}$ to clear all denominators. For a raise the
positive mass is at most $1+z$. For a lowering it is at most
$2^{\mu-1+\eta}+2^\mu-1$. Both are at most $2^{\mu+1}-1$.

Take a largest gap between these marks. The complementary
interval $[s,s+m]$ contains exactly one lift of each marked
time. The lift at phase zero is a multiple of $k$. Divide
by its positive weight. At signed offset $i$ the weight ratio
is $V_i=2^{E_i}3^{-i}$ even for $i<0$. Take offsets $j,r$
for the two phases $p,p+1\bmod k$. Vanishing requires

$$
                 V_j-2^{-\eta}V_r=-1/z .
$$

The reduced denominator on the right contains $2^\mu-1$.
For $\mu\ge3$ this is seven modulo eight, hence has a prime
factor other than two and three. This is impossible.

For $\mu=1,2$, the offsets are distinct. Also $E_j\ne E_r-\eta$:
if $\eta=0$ the floors increase strictly, and if $\eta=1$
then $r=0$ and $E_j$ cannot be $-1$. The two terms have
different valuations at both 2 and 3, so

$$
 \max(j,r)=\mu-1,\qquad
 \min(E_j,E_r-\eta)=
 \begin{cases}\mu-1&(\delta<0),\\-1&(\delta>0).\end{cases}
$$

The lower sign of the change is impossible since the smaller
offset is at most $\mu-2$, with floor less than $\mu-1$.
For a raise one needs $\eta=1$, $r=0$, $j>0$, so $\mu=2$
and $j=1$. Then $V_1-1/2=1/6$, of the wrong sign.
This proves (i)'s bound with $G\ge\lceil k/3\rceil$.

For a convergent, the time difference $h$ between the two
successive phases is $\pm k_-\bmod k$ by the determinant
identity. The mark at zero divides the arc of length $k-k_-$
at most once, so $G\ge(k-k_-)/2$. Write the next complete
quotient as $a+\tau$, where $a$ is the next partial quotient
and $0<\tau<1$. The continued fraction identity gives

$$
 |\ell\ln 2-k\ln3|=\frac{\ln2}{k_++\tau k}>
                        \frac{\ln2}{k_++k}.
$$

Using $1-e^{-x}\ge x/(1+x)$ and $\ln2>2/3$ gives
$|D|/U>\ln2/(2k_++\ln2)>1/(4k_+)$. The condition in (i)
therefore implies $q>1$.

## 2. Two positions

Use $c=4$. Begin with $\beta_0=2$ and the other coefficients
zero. A raise adds $4$ and a lowering adds $-2$ at its phase.
Add the opposite contribution at the next phase, halved if
that phase is zero. Thus the sum of the coefficients is one,
two or four. Mark precisely the nonzero contributions after
combining terms. There are at least one and at most five.

Put $a=\ell-k$. In increasing time the phase advances by $a$
modulo $k$, and the binary exponent increases by one, or by
two at a wrap. Assume $M=0$. There is more than one mark.
Call the first and last phases of the marked arc $F,L$.

**First test.** Only $\beta_0$ can be odd, and reaching phase
zero takes a wrap. After the first term all terms are divisible
by four, and after offset one all are divisible by eight.
Since $|\beta_p|\le7$, we must have $\beta_F=\pm4$. The term
at offset one must be present. Its phase $C$ either equals
$F+a<k$ with $\beta_C\equiv2\bmod4$, or is zero with $\beta_0$
odd.

**Last test.** Reduction modulo three requires $\beta_L$ to
be one of $3,6,-6$. Modulo nine the immediately preceding time
must also be marked. Write $P=L-a\bmod k$ for its phase and
$e$ for the binary exponent increment on the last step. Then

$$
             \beta_P+2^e\beta_L/3\equiv0\pmod3.
$$

So $3\nmid\beta_P$. With at least three marks, $C\ne L$.
With four or more, $P\ne C$ as well.

**Nonzero last phase.** The two changes must occur at
consecutive phases $u,u+1=L$ with opposite signs. For
$1\le u\le k-3$ we have $\beta_0=2$ and the other marks are
$u,u+1,u+2$. The phase $u+2$ cannot be first since no
larger mark is available and $\beta_0$ is even. Thus $F=u$,
and the three coefficients are $4,-6,2$. Then $C=u+2$,
so $a=2$ and $P=u-1$. Only $u=1$ gives such a mark, when
the last test fails as $2-4\not\equiv0\bmod3$.

For $u=0$ the lists at $0,1,2$ are $(6,-6,2)$ or $(0,6,-4)$.
Neither passes the first test. For $u=k-2$ the lists at
$0,k-2,k-1$ are $(0,-2,6)$ or $(3,4,-6)$. Only the second
allows a first phase, $F=k-2$. It forces $C=0$, $a=2$, and
$P=k-3$ is unmarked.

**Last coefficient three at zero.** There is a lowering at
$k-1$ and a change at $1\le u\le k-2$. For $u=k-2$ a second
lowering supplies no coefficient of magnitude four. A raise
gives $(3,4,-6)$ at $0,k-2,k-1$, so $C=k-1$, $a=1$ and
$\beta_P=-6$, impossible.

For $u\le k-3$ we need a raise at $u$ to get a first phase.
The list at $0,u,u+1,k-1$ is $(3,4,-4,-2)$. Thus $C=k-1$
and $P=k-a=F+1$. With $F=u+1$ this is unmarked or equals $C$.
With $F=u$ the offsets $0,1,m-1,m$ carry $4,-2,-4,3$.
The last two cancel by the wrap and the first two sum to
$8\cdot3^{m-1}$.

**Last coefficient six at zero.** There is a raise at zero
and a change at $1\le u\le k-2$. For $u=1$ the lists
$(6,0,-4)$ and $(6,-6,2)$ at $0,1,2$ fail the first test.
For $u\ge2$ a raise leaves no possible $C$. A lowering gives
$(6,-4,-2,2)$ at $0,1,u,u+1$. Then $F=1$, $C=1+a$ and of
$u,u+1$ only $P=u$ passes $\beta_P+8\equiv0\bmod3$.
Thus $k-a=u$ and $C=u+1$, which forces $a=k-a$, impossible
by coprimality.

This proves nonvanishing. For a lowering at $k-1$ the positive
mass is at most $2+1+4=7$. Otherwise the coefficients are all
even with positive mass at most $2+4+4=10$. Halving $c$ then
gives positive mass at most five without changing the marks
or nonvanishing. Taking a largest gap proves (ii).

## 3. The finite calculation

In both cases with total size at most two,

$$
 q>\frac{3^{\lceil k/5\rceil}|D|}{14U}
   >\frac{3^{\lceil k/5\rceil}}{28(2k)^{13.3}}.
$$

The second comparison uses the effective estimate in part 4
of the proof of L15013. At $k=424$ we have
$3^{848}>28^{10}848^{133}$. The logarithmic derivative
$(\ln3)/5-13.3/k$ of $3^{k/5}/(28(2k)^{13.3})$ is positive
thereafter. Thus $q>1$ for all $k\ge424$.

At $4\le k<424$ retain only $3^{\lceil k/5\rceil}|D|\le14U$.
The [[theory/g0_cycles/L15014_two_units_of_displacement/evidence/_index|integer calculation]]
retains 37 pairs, all admissible counts through $k=10$ and

$$
 (11,17),(11,18),(12,19),(13,20),(13,21),
 (14,23),(15,23),(17,27),(19,30).
$$

Compute $S=\sum_t3^{k-1-t}2^{2+H_t}$ over $0\le t<k$.
This is $2^{2+d_0}Dx_0$, so $q=1$ exactly when $D\mid S$.
The $4k$ single changes and $4\binom{k}{2}$ pairs per cell
give 1,332 and 6,204 tests respectively. In the order stated
the five hits give $x_0=37,14,28,20,35$, with gaps

$$
 (3,0,1,2,2),\ (0,1,2,2,3),\ (0,4,0,2,2),\
 (0,3,1,1,3),\ (1,3,0,3,1).
$$

Every row has a zero entry. Positive gaps require odd states
of odd denominator, and an integer return requires $q=1$.
For $3x-1$, replace all states by their negatives.
