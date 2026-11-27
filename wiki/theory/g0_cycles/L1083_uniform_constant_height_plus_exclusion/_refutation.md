---
name: theory/g0_cycles/L1083_uniform_constant_height_plus_exclusion/_refutation
desc: "An exact odd return at height 31, its positive primitive word, and the failed ordinary integrality of its sum coordinate."
tags: []
sources: []
created: 2026-10-25T02:30:00Z
updated: 2026-10-25T02:30:00Z
---

# theory/g0_cycles/L1083_uniform_constant_height_plus_exclusion/_refutation

***

## The exact return

Set $H=31$, $B=2^{31}$, $c=B-1=2147483647$, and $z_0=1$.
Define, using exact ordinary integers,

$$
\alpha_i=\nu_2(3z_i-c),\qquad
z_{i+1}=\frac{3z_i-c}{2^{\alpha_i}}.
\tag{1}
$$

The executable evidence verifies the following single finite trajectory:

$$
t=11545611,\quad a=\sum_{i<t}\alpha_i=23091106,
\quad z_{t-1}=-715827883,\quad \alpha_{t-1}=32,
\quad z_t=-1.
\tag{2}
$$

Every earlier exponent is at most 24. The largest absolute state is
$4948022932601471$. The first exponent is 2 and $z_1=-536870911$;
all subsequent $z_i$ are negative, since (1) preserves negativity.
The seed satisfies $0<3z_0<c$.

The height-31 difference graph permits the normal edge in (1), and also
its negative when $\alpha_i>31$. At the last step the negative of the
normal output is 1. Taking this reversal closes a walk from 1 to 1 with
exactly one reversal. Thus neither the unrestricted all-height graph
condition nor strict decrease of the crossing seed can hold.
This is an exact return certificate, not evidence inferred from an
unfinished search or a numerical approximation.

## Reconstruction of the positive word

Let $v=(\alpha_0,\ldots,\alpha_{t-2})$, and form

$$
w=(v,63,v,1),\qquad \beta=(v,32).
\tag{3}
$$

The two halves of $w$ have sums $a+31$ and $a-31$.
Their paired exponents agree except at their last positions, where
they differ by 62. Hence its half discrepancies are 31 throughout
the first half and $-31$ throughout the second. The letter 63 occurs
exactly once, so $w$ is primitive. All letters are positive.

Write $A=2^a$, $C=3^t$, $D=A-C$ and $M=A+C$.
The integer $t$ is divisible by three, and

$$
a-5t/3=3848421>2,\qquad
C=27^{t/3}<32^{t/3}=2^{5t/3}<A/4.
\tag{4}
$$

In particular $D>0$, so $w$ is a positive admissible rational cycle word.
Unrolling (1) and using its endpoints gives

$$
-A=C-c\rho(\beta),\qquad
R:=\rho(\beta)=M/c\in\mathbb Z_{>0}.
\tag{5}
$$

The last exponent does not occur in a word's numerator. Thus each half
of (3) has numerator $R$, and concatenating them gives

$$
\rho(w)=(C+BA)R
        =(cA+M)\frac{M}{c}
        =M(A+R).
\tag{6}
$$

Therefore $M\mid\rho(w)$, contrary to the stated uniform exclusion.
This deduction requires no expansion of an integer with millions of digits.
The finite recurrence and its exact endpoints supply (5); the remaining
identities are symbolic.

## Why this is not an integer cycle

At the chosen cut, the two source values are

$$
x_0=\frac{BA+C}{cD},\qquad
x_t=\frac{A+BC}{BcD},\qquad x_0-Bx_t=1.
\tag{7}
$$

Their normalized coordinates are consequently

$$
U_0=1,\qquad
S_0=\frac{(B+1)M}{cD}.
\tag{8}
$$

Equation (4) and $c>3$ imply

$$
1<x_0<2,\qquad 0<x_t<1/B.
\tag{9}
$$

For the upper bound in (9), $x_0<2$ is equivalent to
$(2c+1)C<(c-1)A$, which follows from $A>4C$ and $c>3$.
The lower bound and the bound on $x_t$ then follow from (7).
Thus ordinary positive integer closure fails, despite the full $M$ condition.
In particular $D$ does not divide $\rho(w)$.
The evidence also verifies $\gcd(D,B+1)=1$ by modular exponentiation;
the existing coprime sum fold would apply to a hypothetical fully integral
source with these totals.

There is also a uniform check for any seed-1 normal return of this kind.
Put $\Lambda=2^a/3^t$. The first normal step has absolute numerator
$c-3$, and all remaining normal states are negative. Multiplying the
absolute step ratios gives

$$
\Lambda=\frac{c-3}{3}
 \prod_{i=1}^{t-1}\left(1+\frac{c}{3|z_i|}\right)
 >\frac{B-4}{3}.
\tag{10}
$$

For odd $H\ge5$, where $c=B-1$, this is greater than one. Therefore

$$
1<S_0=\frac{B+1}{B-1}\frac{\Lambda+1}{\Lambda-1}
 <\frac{B+1}{B-7}<2.
\tag{11}
$$

This rejects the whole seed-1, one-reversal class by ordinary
sum-coordinate integrality, independently of its length or the numerical
total in (2). It does not exclude larger seeds or general switched walks.

All formulas concern forcing $+1$ and multiplier 3. The failure has been
obtained inside those choices, rather than by transferring a different map's
cycle. It neither removes the negative $3x+1$ and positive $3x-1$ controls
nor the $5x+1$ controls. Those cycles have no primitive positive even-even
word with the displayed constant nonzero half discrepancy. The unresolved
full-integer reconstruction link must retain both conductor conditions.
