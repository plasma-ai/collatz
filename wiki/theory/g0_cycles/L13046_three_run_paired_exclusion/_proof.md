---
name: theory/g0_cycles/L13046_three_run_paired_exclusion/_proof
desc: "Block divisibility gives exponential growth, incompatible with the retained polynomial height bound."
tags: []
sources: []
created: 2026-10-29T23:55:00Z
updated: 2026-10-29T23:54:08Z
---

# theory/g0_cycles/L13046_three_run_paired_exclusion/_proof

***

Suppose the word gives an ordinary positive odd cycle. It contains an
exponent one, so it is not the base cycle. Use the cyclic order
$E=(1122)^r$, $B=(22)^p$, $C=(122)^{2s}$, and let $x$ be the state
immediately before $E$, $y$ the state after $E$, and $z$ the state after
$B$. The three affine maps, with respective slopes
$a_E=(81/64)^r$, $a_B=(9/16)^p$, $a_C=(27/32)^{2s}$, are

$$E(v)=a_E(v+73/17)-73/17,\quad
B(v)=1+a_B(v-1),\quad
C(v)=23/5+a_C(v-23/5).$$

All source states are odd integers greater than one. Integrality of $z$
forces $16^p\mid y-1$, since $9^p$ is odd, and hence $z\ge1+9^p\ge10$.
It follows that $x=C(z)>23/5$. The $C$ blocks decrease their boundary
states to $x$, the $B$ blocks decrease to $z$, and the $E$ blocks increase
from $x$. Within a block $22$ every row decreases. Within $122$ the
smallest value is an endpoint: its two interior values exceed its initial
value for positive input. Within $1122$ the interior values exceed its
initial value and its endpoint also exceeds that value. Therefore $x$ is
the minimum of the entire cycle.

Put $t=\log_2x$. The block equations also give

$$5x-23=\frac{27^{2s}(5z-23)}{32^{2s}},\qquad
17y+73=\frac{81^r(17x+73)}{64^r}.$$

The first positive integer is divisible by $3^{6s}$; the second identity
forces $64^r\mid17x+73$. Using $\log_2 3>3/2$ and $x>23/5$ gives

$$s<\frac{t+3}{9},\qquad r<\frac{t+6}{6}.$$

Also $z-23/5\ge9^p-18/5\ge(3/5)9^p$. Since
$(27/32)^2>1/2$, $9>8$ and $3/5>1/2$,

$$x>\frac35 9^p(27/32)^{2s}>2^{3p-s-1},\qquad
p<\frac{t+s+1}{3}.$$

Combining these bounds yields

$$K=2p+6s+4r
 <\frac{56}{27}t+\frac{62}{9}<3t+12.$$

The full map starting at $x$ is $C\circ B\circ E$, with slope
$\lambda=a_Ca_Ba_E=3^K/2^A<1$. Positivity gives the last inequality
also directly from the ordinary cycle product. Its intercept is

$$b=a_Ca_B\frac{73}{17}(a_E-1)
       +a_C(1-a_B)+\frac{23}{5}(1-a_C)
   <\frac{73}{17}+\frac{23}{5}<9.$$

Here the first term is less than $(73/17)\lambda<73/17$, and the last
two terms together are less than $23/5$. Thus $x=b/(1-\lambda)$.

Write $\Lambda=A\ln2-K\ln3>0$. The stated measure in L328 gives
$\Lambda>1/(720K^{133/10})$, using $\ln2>1/2$. The elementary inequality
$1/(1-e^{-v})<1+1/v$ for $v>0$ then gives

$$x<9+6480K^{133/10}<8192K^{14}.$$

Consequently $K/3-4<13+14\log_2K$. This fails at $K=8192$:
the right side is $195$, while the left side exceeds $2700$.
The difference of left and right has derivative
$1/3-14/(K\ln2)>1/3-28/K>0$ for $K\ge8192$.
L12550 supplies that lower bound for the primitive period, hence also
for this displayed word even if it were a repetition. This is the
contradiction.

The proof is conditional on the two retained inputs. The finite residual
calibration in the shared evidence does not replace either premise.
The fixed points, positive minimum, and divisibility relations all use
ordinary $3x+1$; they are not valid with the same constants for $3x-1$,
$5x+1$, or negative cycles. No claim about those controls is made.
