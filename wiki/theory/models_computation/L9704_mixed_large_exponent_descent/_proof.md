---
name: theory/models_computation/L9704_mixed_large_exponent_descent/_proof
title: "Proof of L9704"
desc: "A compatible previous-letter state gives exact closure and a uniform maximum for mixed large-exponent runs."
tags: []
sources: []
created: 2026-10-28T22:14:00Z
updated: 2026-10-28T22:14:00Z
---

# Proof of L9704

***

Words are positive exponent words in application order, so
$F_{uv}=F_v\circ F_u$. Set $A=12$ and $B_e=12e$ for $e\in\{5,6\}$.
The cut maps are

$$
H(x)=\frac{23x-5}{24},\qquad
G_e(x)=\frac{23\,2^{e-4}x+1}{9}.
$$

Let $C_5=161,C_6=351,D_5=142,D_6=332$. Direct composition gives

$$
F_{12}H=HF_A,\qquad F_{31}H=G_eF_{B_e},\qquad
F_{C_e}G_e=G_fF_{B_f},\qquad F_{D_e}G_e=HF_A
$$

for all $e,f\in\{5,6\}$. In particular

$$
G_fF_{B_f}(x)=J(x):=\frac{69x+73}{128}
$$

is independent of f. The loop output is indexed by the previous B,
not by the next one.

## Integral closure for every mixed run

Pure A fixes $-5$. Each $B_e$ strictly decreases every integer $x\geq1$,
so an ordinary positive source cannot consist only of B letters. It
therefore has a cyclic partition into maximal mixed B-runs followed by
nonempty A-runs. For $q,r\geq1$ the target row is

$$
B_{e_1}\cdots B_{e_q}A^r
\longmapsto31\,C_{e_1}\cdots C_{e_{q-1}}D_{e_q}(12)^{r-1}.
$$

It has $3q+2r$ steps and exponent sum $\sum_j(e_j+3)+3r$,
the exact source type. The identities close the row from H to H.

Every source macro cut starts with 12, so $x\equiv11\pmod{16}$.
At a B-run input the incoming A also gives $x\equiv1\pmod3$;
thus $x=48w-5\geq43$ there and H(x) is positive odd. The same
conditions hold at the output of the first following A and at all
remaining A-to-A cuts. Internal B outputs need not be in this same
modulo-three class: a B with exponent five has odd incoming exponent
at the next cut. No common $48w-5$ lattice is asserted for those cuts.

A positive word between positive odd integer endpoints has only ordinary
native intermediate labels. Forward denominators divide powers of two,
backward denominators divide powers of three, and hence all labels are
integers. Positivity is preserved forwards; the next even numerator
forces each nonfinal label to be odd, while the final label is odd by
hypothesis. The valuation of each production is therefore exact.
Applying this fact to each excursion and neutral A gives the closed
positive ordinary target.

As every source label exceeds one, $2^E=\prod_j(3+1/x_j)<4^n$.
The unchanged type with $E<2n$ excludes a terminal target.

## The complete maximum

All three source macros have full production maximum $(9x+5)/2$
at a positive ordinary input; the third B production is
$(27x+23)/8\leq(9x+5)/2$ for $x\geq1$. Thus
$M=(9X+5)/2$ for the greatest macro cut X.

The source cuts decrease throughout each B-run. The target loop input
after a B is J(x) at that B's input, independently of its exponent.
These target inputs therefore decrease even when exponents five and
six mix. Since all productions increase with the input, the complete
excursion is bounded by the four entry-plus-loop-or-exit words

$$
31161,\quad31351,\quad31142,\quad31332
$$

from H(x) at the first B. Every production in these words is at most
$(23x+3)/8$ for $x\geq43$. Expanding all affine productions verifies
that their slopes are at most $23/8$ and that the bound holds at 43;
this proves the whole half-line, not selected inputs.

X follows an A-run of length at least two. For if a single A followed a
B, monotonicity and $e\geq5$ would give, for some $z\leq X$,

$$
X=F_A(F_{B_e}(z))\leq\frac{243X+1487}{2048}<X
\qquad(X\geq43).
$$

On a neutral A the two target productions are

$$
\frac{23x+3}{8},\qquad\frac{69x+25}{16}.
$$

The endpoint bound $F_A(x)\leq X$ makes both at most $(23X-5)/6$.
This dominates $(23X+3)/8$ for $X>29/23$. The last A before X
is neutral and attains it. Consequently

$$
M'=\frac{23X-5}{6}=\frac{23M-80}{27}<M.
$$

This is one compatible construction for every mixed B-run, with every
unhalved production included. The signed A cut is fixed by H, and the
coefficient-three identities do not transfer to coefficient five.
The integer endpoint conditions distinguish the ordinary conclusion
from a rational word identity.
