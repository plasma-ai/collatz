---
name: theory/g0_cycles/L2050_constant_height_one_reversal_exclusion/_proof
desc: "Proof of L2050: One reversal per half period cannot occur in a positive integral constant-height source; the infinite tail uses L328."
tags: []
sources: []
created: 2026-10-26T07:00:00Z
updated: 2026-10-26T07:00:00Z
---

# theory/g0_cycles/L2050_constant_height_one_reversal_exclusion/_proof

***

Put $B=2^H$, $D=2^a-3^t$, $M=2^a+3^t$ and $\Delta=DM$.
If $\Delta\mid\rho(w)$, the unique rational orbit of the word consists of
positive odd integers: its values are the rotation numerators divided by the
odd number $\Delta$, and forward evaluation can introduce only powers of two
into a denominator. Thus one integral phase forces all phases to be integral.

Rotate so that the differing aligned letters are the last letters of the two
halves, whose totals are $a+H$ and $a-H$. Their preceding letters agree.
Since a word numerator does not use its last letter, both half numerators
equal a positive integer $R$, and

$$\rho(w)=(3^t+2^{a+H})R.$$

Reduction modulo $D$ and $M$ gives $D\mid(B+1)R$ and $M\mid(B-1)R$.
The odd integers $D,M$ are coprime. Consequently

$$R\ge\frac{\Delta}
 {\gcd(D,B+1)\gcd(M,B-1)}\ge\frac{\Delta}{B^2-1}.$$

For the partial exponent sums $E_j$ of either half, $0\le j<t$, positivity
of the remaining letters in the smaller half gives $E_j\le a-H-t+j$.
Therefore

$$R\le 2^{a-H-t}(3^t-2^t)<2^{a-H-t}3^t.$$

Since $M>2^a$, combination yields the necessary inequality

$$D<2^H(3/2)^t(1-4^{-H}). \tag{1}$$

Every ordinary source value $x_j$ is at least one, so

$$\frac{2^{2a}}{3^{2t}}
 =\prod_{j<2t}\left(1+\frac1{3x_j}\right)
 \le(4/3)^{2t}.$$

Equality would make every $x_j=1$, hence $h=0$. Thus $a<2t$. Also
$H\le a-t$. Inequality (1) implies

$$1-\frac{3^t}{2^a}<(3/4)^t. \tag{2}$$

Write $r=\log_2 3$. L328 gives $a-tr>1/(360t^{133/10})$.
The elementary bound $1-e^{-u}>u/2$ for $0<u<1$, with monotonicity when
$u\ge1$, implies

$$1-\frac{3^t}{2^a}>\frac{\log 2}{720t^{133/10}}.$$

This exceeds $(3/4)^t$ for $t\ge400$. At $t=400$ the comparison follows
from $\log2>842/1215>69/100$ and the exact integer inequality

$$4^{4000}69^{10}>3^{4000}72000^{10}400^{133}.$$

The logarithm of the ratio increases thereafter: its derivative is
$\log(4/3)-13.3/t>0$, using $\log(4/3)>1/4$.

For $1\le t<400$, the exact necessary conditions
$3^t<2^a<4^t$ and $(2^a-3^t)4^t<2^a3^t$ leave only
$(t,a)=(3,5),(5,8)$. The evidence enumerates every positive composition
of $2a$ into $2t$ letters: respectively 126 and 5005 words. None has
$\Delta\mid\rho(w)$. This finite enumeration is the remaining part of
the proof; it does not assume the constant-height condition.

## Integrality and controls

Both conductor divisibilities and $x_j\ge1$ use a single ordinary integer
source. For forcing $d$, the numerator is $d\rho(w)$, and the divisibility
and size conditions change. The positive forcing-59 example at $H=2$ is
retained as a guard. For multiplier five, (2)'s decay factor becomes $5/4$,
which gives no contradiction. The evidence checks the literal affine return
on the $3x-1$ cycles through 5 and 17, the $5x+1$ cycles through 13 and 17,
and the negative $3x+1$ cycles through $-1,-5,-17$. Their even representations
used in that check have $h=0$, outside this statement.

**External premise.** The tail consumes
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's effective bound]]
$|\log_2 3-p/q|>1/(360q^{143/10})$. L328's normalization is independently
reviewed; Rhin's published source proof is consumed as published and is not
verified in the corpus. This argument inherits that qualification.


**Verification record.** Author-recorded proof and exact author checks; no independent review.
