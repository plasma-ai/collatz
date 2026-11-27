---
name: theory/g0_cycles/L2729_one_exception_s_conductor/_proof
desc: "The one-exception affine identity, a primitive positive full-U family with missing ordinary S, and the exact limit of the block-order extension."
tags: []
sources: []
created: 2026-10-28T21:10:00Z
updated: 2026-10-28T21:10:00Z
---

# theory/g0_cycles/L2729_one_exception_s_conductor/_proof

***

## The one-exception identity

For nonzero rational z let $H_6(z)=|z||z|_2|z|_3$, and for nonzero
integer n let $\operatorname{core}_6(n)$ be its absolute value with
all factors 2 and 3 removed.

Let $A(z)=(pz+q)/r$ and $B(z)=(Pz+Q)/R$ as on the card.
Since $p\ne r$,

$$
A^k(z)=\frac{p^kz+q(p^k-r^k)/(p-r)}{r^k}.
$$

The fixed point of $B\circ A^k$ therefore satisfies

$$
\delta z_0=Pq\frac{p^k-r^k}{p-r}+Qr^k,
\qquad \delta=Rr^k-Pp^k.
$$

Substitute this into $z_1-z_0=((p-r)z_0+q)/r$. The $p^k$ terms
cancel, leaving

$$
z_1-z_0=\frac{r^{k-1}\kappa}{\delta},\qquad
\kappa=(p-r)Q-(P-R)q.                         \tag{1}
$$

The integer $\delta$ is prime to 6. Thus ordinary $z_0,z_1$ force
$\delta\mid\kappa$. If $\kappa\ne0$, removing all 2- and 3-parts
from (1) gives

$$
H_6(z_1-z_0)=\frac{\operatorname{core}_6(\kappa)}{|\delta|}.
                                                               \tag{2}
$$

Consequently $|\delta|>\operatorname{core}_6(\kappa)$ excludes
ordinary S when A,B are literal S-block maps of a source. Positive
rational closure does not give this contradiction: it realizes (1).

## An exact full-U anticycle

The following states $(h_i,u_i)$, with the listed alpha word, run from
$(4,15)$ to $(-4,-15)$:

```text
(4,15), (6,15), (6,-9), (8,-45), (10,-195),
(10,-201), (10,-813), (12,-1731), (10,-1161),
(10,-2253), (10,-3891), (8,-1587), (6,-627),
(6,-243), (4,-99), (2,-39), (-4,-15)

alpha = (1,1,1,1,3,1,1,3,1,1,3,3,3,3,3,3)
```

Put $\ell_i=\max(-h_i,0)$ and $r_i=\max(h_i,0)$. Direct exact
substitution checks each edge equation and both physical exponents:

$$
2^{\alpha_i}u_{i+1}=3u_i+2^{\ell_i}-2^{r_i},\qquad
e_i=\alpha_i+\ell_{i+1}-\ell_i>0,\quad
e'_i=\alpha_i+r_{i+1}-r_i>0.                    \tag{3}
$$

Every physical exponent is odd. Negating both state coordinates
preserves (3) and interchanges the two physical strands. At $(4,15)$
an alpha=1 edge is fixed, since $30=45+1-16$; its reflection is fixed
too. Define A by prepending eleven fixed edges to this path and B by
prepending twelve. Their half lengths and totals are (27,43) and (28,44).

For odd $J\ge3$, concatenate $J-1$ copies of A followed by B, reflecting
alternate copies. This ends at the negative of its starting state. The
two physical strands in (3) give a full word of totals

$$
t=27J+1,\qquad a=43J+1.
$$

Its actual half heights equal the prescribed h: the first-half total is
$a+h_0$, and $e'_i-e_i=h_{i+1}-h_i$. Its full rational unit cycle is
positive once $D_J=2^a-3^t>0$. The lifted difference of that cycle and
the constructed u solve the same antiperiodic recurrence (3). Its
homogeneous half multiplier is $3^t/2^a>0$, so an antiperiodic solution
is unique. Hence every lifted U is the displayed integer u.

The absolute-height set is $\{2,4,6,8,10,12\}$. The full physical
word has exactly J occurrences of the letter seven and length $54J+2$.
Any repetition count divides both integers, whose gcd is one for odd J.
Thus the word is primitive. All physical exponents remain odd, and
$a<2t$.

## Ordinary-S exclusion and positive minimum

The S recurrence for (3) is
$2^{\alpha_i}S_{i+1}=3S_i+1+2^{|h_i|}$. Reflection does not change it.
The unpadded path has the affine data

$$
(p_0,r_0,q_0)=(43046721,4294967296,66919948177).
$$

Composing its fixed-edge padding gives the S maps A,B with

$$
\begin{aligned}
p&=7625597484987,& r&=8796093022208,& q&=265188496472939,\\
P&=22876792454961,& R&=17592186044416,& Q&=660012150190657.
\end{aligned}
$$

Here $p=3^{27}$, $r=2^{43}$, $P=3p$, $R=2r$, and $Q=17p+2q$.
Therefore

$$
\kappa=p2^{11}\bigl(17(p_0-r_0)-q_0\bigr)
=-2173958104773483964306685952,
\qquad \operatorname{core}_6(\kappa)=26852353.       \tag{4}
$$

For the circuit $A^{J-1}B$,

$$
D_J=2r^J-3p^J\ge r^{J-3}D_3\ge D_3
=30850002954640544008749537869623167415>26852353.
$$

The first inequality follows by subtracting the right side and obtaining
$3p^3(r^{J-3}-p^{J-3})\ge0$, since $r>p$. This proves the positive
band and, by (2), the absence of ordinary S for every odd $J\ge3$.

These sources also have minimum greater than six. A has positive fixed
point $S_*=q/(r-p)$ and multiplier below one; B has multiplier above
one and $B(S_*)>S_*$. The closed composition has multiplier below one,
and maps $S_*$ strictly above itself, so its fixed point is above $S_*$.
Every subsequent block boundary remains above $S_*$. Each physical
phase in a block is an increasing affine function of its entering S,
because its u path is fixed. Evaluating both strands of both finite
blocks at $S_*$ gives the exact common lower bound

$$
\frac{7738470731707}{1170495537221}>6.
$$

The evidence checks every finite inequality needed for this bound.
Monotonicity then supplies it for every J. The J=3 physical word is the
one used by L2728; that claim's positive-triple obstruction is not needed
here. No leastness or ordinary competing cycle is used.

## Why arbitrary block order remains open

For multiple exceptional blocks the fixed commutator norm in (2) need
not hold. In the same exact construction, the order A,A,B,A,A,A,B gives
a primitive positive full-U word with $(t,a)=(191,303)$. The smooth
numerator of its first S-block difference is

$$
26852353\cdot
22116797153582935734715250566788514007616981747605075.
$$

The extra order factor is nontrivial, although this particular difference
still has norm below one. A general order introduces polynomials in the
smooth block multipliers. A bound or selection theorem for them is not
proved here.

The bare divisibility inference without the one-exception hypothesis is
false even for positive integral affine circuits. With

$$
A(z)=(3z+233)/4,\qquad B(z)=(9z+466)/8,
$$

the order A,A,B,B,B has the cycle
$1721\to1349\to1070\to1262\to1478\to1721$.
Here $\delta=1631$ and $\kappa=-699$, so
$\delta\nmid\kappa$. This is a changed-forcing affine comparison,
not a unit Collatz source.

Native positive integer cycles for $3x-1$ and $5x+1$ satisfy the
commutator identity with their own forcing and multiplier; their
nonzero normalized differences retain norm at least one. The evidence
checks these controls. The present exclusion uses the specific positive
unit S block data and the exact inequality (4). It does not infer sign
or multiplier separation from a missing even-even antecedent.
