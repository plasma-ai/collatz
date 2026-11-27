---
name: theory/g0_cycles/L2107_two_run_seed_macro_nonintegrality/_proof
desc: "A fixed-point identity forces divisibility by the full conductor; L328 and an elementary exponential bound make that divisor larger than the positive numerator."
tags: []
sources: []
created: 2026-10-26T08:59:22Z
updated: 2026-10-26T08:59:22Z
---

# theory/g0_cycles/L2107_two_run_seed_macro_nonintegrality/_proof

***

Write

$$
p=3^{12}=531441,\quad q=2^{17}=131072,\quad
r=2^{16}=65536,\quad s=3^{10}=59049,
$$

$$d=p-q=400369,\quad e=r-s=6487,\quad c=607537,\quad b=70025.$$

Thus $A(Y)=(pY+c)/q$ and $B(Y)=(sY+b)/r$.
The shared constant is

$$C=ec+db=31976931744.$$

## The conductor condition

Set $Z=eY-b$. Direct substitution gives

$$Z(A(Y))=(pZ(Y)+C)/q,\qquad Z(B(Y))=(s/r)Z(Y).$$

Iterating $k$ copies of A and then $\ell$ copies of B yields at a fixed
point

$$
D Z=s^\ell C E_k,\qquad
D=q^kr^\ell-p^ks^\ell,\qquad
E_k=\frac{p^k-q^k}{p-q}=\sum_{j=0}^{k-1}p^{k-1-j}q^j.
\tag{1}
$$

All affine offsets are positive. A positive fixed point therefore requires
the slope $p^ks^\ell/(q^kr^\ell)$ to be below one, so $D>0$.
Since $D$ is coprime to three, an ordinary integer $Y$ makes $Z$ an integer
and forces $D\mid C E_k$ in (1). This is the only use of ordinary
integrality in the exclusion. Congruences for finite local lifts do not
impose (1).

## Separation of denominator and numerator

Put $u=17k+16\ell$ and $v=12k+10\ell$. The exact inequality
$3^{12}>2^{19}$ gives $\log_2 3>19/12$. Since $2^u>3^v$, it follows that

$$12u>19v,\qquad \ell>12k,\qquad \ell\ge13,\qquad v<11\ell.$$

Let $\Lambda=u\log2-v\log3>0$. Apply
[[theory/g1_tower/L328_rhin87_effective_measure/_index|the qualified L328 measure]]
with numerator $u$ and denominator $v$. Since $\log2>1/2$,

$$
\Lambda>\frac{\log2}{360v^{133/10}}
>\frac{1}{720v^{14}}.
$$

The elementary bound $\log2>1/2$ follows, for example, by integrating
$1/x>1/2$ over $1\le x<2$. Therefore

$$D=3^v(e^\Lambda-1)>\frac{3^v}{720v^{14}}.$$

For every integer $\ell\ge13$,

$$d\,3^{10\ell}>720C(11\ell)^{14}. \tag{2}$$

At $\ell=13$ this is the exact integer comparison
$400369\cdot3^{130}>720\cdot31976931744\cdot143^{14}$, whose difference
is positive. To pass from $\ell$ to $\ell+1$, the ratio on the left of
the equivalent inequality $3^{10\ell}/\ell^{14}>720C11^{14}/d$ increases:
$3^{10}>2^{14}\ge(1+1/\ell)^{14}$. This proves (2) uniformly, without a
numerical logarithm approximation or a finite-range extrapolation.

Combining the inequalities and $v=12k+10\ell$ gives

$$
D>\frac{3^{12k}3^{10\ell}}{720(11\ell)^{14}}
>\frac{C}{d}p^k
>C\frac{p^k-q^k}{d}=CE_k>0.
$$

This contradicts the required divisibility and proves the theorem.

## Regrouping complete return blocks

Set $\mathcal C=B^{13}\circ A$ and $\mathcal E=B^{14}\circ A$. Their
slopes are $3^{142}/2^{225}>1$ and $3^{152}/2^{241}<1$. For $j=13,14$ put

$$c_j=607537\cdot59049^j+
131072\cdot70025\frac{65536^j-59049^j}{6487}.$$

Thus $\mathcal C(Y)=(p'Y+c_{13})/q'$ and
$\mathcal E(Y)=(s'Y+c_{14})/r'$, where
$p'=3^{142}$, $q'=2^{225}$, $r'=2^{241}$ and $s'=3^{152}$.
Write $d'=p'-q'>0$, $e'=r'-s'>0$ and
$C'=e'c_{13}+d'c_{14}>0$. The argument for (1), now in
$Z'=e'Y-c_{14}$, gives the necessary condition

$$D'\mid C'\frac{(p')^k-(q')^k}{d'},
\qquad D'=2^{225k+241\ell}-3^{142k+152\ell}>0.$$

Here $3^{53}>2^{84}$ implies $5\ell>3k$ and
$v'=142k+152\ell<389\ell$. The same qualified logarithm estimate gives
$D'>3^{v'}/(720(v')^{14})$. The exact integer base comparison is

$$d'3^{304}>720C'778^{14}.$$

Its ratio of left side to right side exceeds $10^{27}$, and is checked
directly from the displayed integer definitions. Since $3^{152}>2^{14}$,
the same induction proves $d'3^{152\ell}>720C'(389\ell)^{14}$ for all
$\ell\ge2$. Therefore the required positive numerator is below $D'$,
as in the first family.

For $\ell=1$, the inequality $5\ell>3k$ leaves only $k=1$. The fixed point
then has numerator $s'c_{13}+q'c_{14}$ and denominator $q'r'-p's'$.
These integers are coprime and the positive denominator has 460 binary
digits, by the exact Euclidean-algorithm certificate. In particular this
last fixed point is nonintegral. This completes the second family.

## Scope

For the original pair, the algebra and strict size inequality apply to every
$k,\ell\ge1$ with positive fixed point. Both nonintegrality conclusions
hold without a primitivity or parity restriction. For the literal
paired interpretation, an odd number of macros swaps the two coordinates;
that restriction only narrows the application. Interleaving A runs separates
the terms in (1) by additional powers of two. The single geometric quotient
$E_k$ no longer describes that numerator. Regrouping the complete blocks
$AB^{13}$ and $AB^{14}$ gives another uniformly excluded family, but not every
macro word. The L328 source qualification is a load-bearing premise
throughout both denominator lower bounds.
