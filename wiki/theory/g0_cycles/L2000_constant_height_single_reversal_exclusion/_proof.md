---
name: theory/g0_cycles/L2000_constant_height_single_reversal_exclusion/_proof
desc: "A common numerator, joint Bezout divisibility, an exponential discrepancy bound, and exact enumeration below the cutoff."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/g0_cycles/L2000_constant_height_single_reversal_exclusion/_proof

***

Rotate the unique reversal in the half word to its last position. Then
the full word is $(v,X,v,X-2H)$, where $v$ has length $t-1$ and every
letter is positive, and $X\ge2H+1$. In particular $a\ge t+H$.
The sum $R=\sum_{j=0}^{t-1}3^{t-1-j}2^{A_j}$ uses the prefix totals
$A_j$ of $v$; its value does not depend on the last letter of the half
word. Direct word concatenation gives

$$
x_0=\frac{(3^t+2^{a+H})R}{DM},\qquad
x_t=\frac{(3^t+2^{a-H})R}{DM},\qquad
D=2^a-3^t>0,\quad M=2^a+3^t.
$$

Let $g$ be the gcd of the two displayed numerator coefficients.
It is prime to three and divides their combination $(2^{2H}-1)3^t$;
hence $g\mid2^{2H}-1$. Joint ordinary integrality gives
$DM\mid gR$, so $DM\le(2^{2H}-1)R$.

Since $A_j\le a-H-t+j$, summing the geometric majorant gives
$R<2^{a-H-t}3^t$. Using $M>2^a$, we get

$$0<D<2^H(3/2)^t.                                               \tag{1}$$

Put $\lambda=3^t/2^a$ and $\beta=(3/2)^t/2^H$. The bound $a\ge t+H$
gives $\lambda\le\beta$, and the bound on $R$ gives

$$x_t<\frac{(\lambda+2^{-H})\beta}{1-\lambda^2}.$$

If $\beta\le1/2$, the last expression is at most $2/3<1$, since
$H\ge1$. This contradicts ordinary positivity and integrality of $x_t$.
Therefore $(3/2)^t>2^{H-1}$. Combined with (1),

$$0<2^a/3^t-1<2(3/4)^t.                                        \tag{2}$$

[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's explicit irrationality measure]]
implies $a-t\log_2 3>1/(360t^{133/10})$. Taking the natural logarithm
in (2) and using $\ln(1+x)<x$ forces

$$ (4/3)^t<720t^{133/10}/\ln2.                                 \tag{3}$$

The elementary positive series for $\ln2$ gives $\ln2>69/100$ and
that for $\ln(4/3)$ gives $\ln(4/3)>1/4$. At $t=286$ the exact
integer comparison

$$4^{2860}69^{10}>3^{2860}72000^{10}286^{133}$$

contradicts (3). The logarithmic difference increases thereafter, since
$1/4>133/(10\cdot286)$. Thus $t<286$.

For each $1\le t<286$, (2) implies $2^a/3^t<4$, so only the first
three integers starting at $\lceil t\log_2 3\rceil$ need be tested.
The integer comparisons $a\ge t+H$, (1), and $(3/2)^t>2^{H-1}$ leave
exactly

$$
(t,a,H)\in\{(1,2,1),(2,4,2),(3,5,1),(3,5,2),
(5,8,1),(5,8,2),(5,8,3)\}.
$$

For these seven triples enumerate the positive letters of $v$ and put
$X=a+H-\sum v$. Exactly 27 words satisfy $X\ge2H+1$. The retained
exact check computes $\rho(v,X,v,X-2H)$ and finds that none is divisible
by $DM$. This excludes every remaining case.

The integrality hypotheses enter separately in the joint Bezout step and
in $x_t\ge1$. A positive rational source supplies neither implication.
At forcing $d$ the numerators gain $d$, so this proof is not an exclusion
of the forcing-59 control. No independent review of this derivation is
asserted.
