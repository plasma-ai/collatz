---
name: theory/g1_tower/L3460_complete_release_image_index/_proof
desc: Sparse monomial relations determine both primary parts of the released image index and expose the missing index in a capture converse.
tags: []
sources: []
created: 2026-10-27T14:58:22Z
updated: 2026-10-27T14:58:22Z
---

# theory/g1_tower/L3460_complete_release_image_index/_proof

At $L=D+1$, every integral $Q$ of degree at most $D$ is allowed and
$P=[Q\Phi]_{\le D}$. Index the monomial images by $Q=X^{D-j}$:

$$
 v_j=2^{D-j}\left(\sum_{i=0}^j c_i2^ia^{j-i},\ a^j\right),
 \qquad 0\le j\le D.
$$

They generate the full image $\Lambda_D$ and satisfy

$$
 2v_j-av_{j-1}=(2^{D+1}c_j,0). \tag{1}
$$

Their second coordinates have gcd one, since they include $2^D$ and
$a^D$. Put $C_D=\gcd(c_1,\ldots,c_D)>0$. Every image satisfies
$C_D\mid A-c_0B$, so $C_D$ divides $[\mathbb Z^2:\Lambda_D]$.
Bezout applied to (1) gives $(2^{D+1}C_D,0)\in\Lambda_D$.
Together with surjectivity of the second-coordinate projection this
shows that the index divides $2^{D+1}C_D$. In particular the image
has rank two and its odd index is exactly $\operatorname{odd}(C_D)$.

Let $f=\Phi_2(2/a)\in\mathbb Z_2$ and $e_D=D+1+\gamma$.
Every omitted term in a monomial error has degree at least $D+1$
and uses a nonconstant coefficient of valuation at least $\gamma$.
Thus all errors $A-fB$ are divisible by $2^{e_D}$.
For $Q=X^{D-j_0+1}$, the first omitted term is from $c_{j_0}$
at degree $D+1$. It has exact valuation $e_D$; every later term
has higher valuation. The exact common precision is consequently $e_D$.

The graph lattice
$\Gamma_{e_D}(f)=\{(A,B)\in\mathbb Z^2:A\equiv fB\pmod{2^{e_D}}\}$
has index $2^{e_D}$. Containment forces this power of two to divide
the image index. Conversely its index divides $2^{D+1}C_D$, whose
valuation is $e_D$ because $D\ge j_0$. Therefore

$$
 [\mathbb Z^2:\Lambda_D]
   =2^{D+1+\gamma}\operatorname{odd}(C_D),\qquad
 [\Gamma_{e_D}(f):\Lambda_D]=\operatorname{odd}(C_D).
$$

The second quantity divides the fixed integer
$\operatorname{odd}(c_{j_0})$. No odd-unit assumption is needed.

## What this index bound repairs

For any rank-two $\Lambda\subseteq\Gamma_e(f)$, write
$\iota=[\Gamma_e(f):\Lambda]$. Its Euclidean successive minima obey

$$
 \lambda_2(\Lambda)
 \le\frac{2}{\sqrt3}\frac{\iota 2^e}{\lambda_1(\Gamma_e(f))}. \tag{2}
$$

Indeed Gauss reduction gives a basis attaining the two minima and
angle with sine at least $\sqrt3/2$. Its determinant is $\iota2^e$,
and $\lambda_1(\Lambda)\ge\lambda_1(\Gamma_e(f))$.
If $f$ is not rational, the latter minimum tends to infinity: otherwise
a bounded nonzero integer pair occurs at unbounded precisions, forcing
$A=fB$, with $B\ne0$. Thus
$\iota=o(\lambda_1(\Gamma_e(f)))$ suffices for two independent
$o(2^e)$ image rows. The proved uniform bound for $\Lambda_D$ supplies
this hypothesis on the fully released windows.

For a fixed original-bank linear form, two independent rows cannot both
vanish at the same bank. This is a family with no common root; it does
not assert that each row is individually free of positive integer roots.
If $f=p/q$ is rational in lowest terms, $q$ odd, then $(p,q)$ lies in
every $\Gamma_e(f)$. Multiplication by $\iota$ puts it in $\Lambda$.
For bounded $\iota$ this is a bounded direction, and is usable only if
its associated bank root is inadmissible. Every independent direction
satisfies $|qA-pB|\ge2^e$, so two independent $o(2^e)$ rows are
not obtained in the rational case.

Dropping the index hypothesis for arbitrary windows is false. For
$f=-1/3$, take $\Lambda_e=2^e\mathbb Z^2$. Its exact common
precision is $e$ and its rank is two, but its first minimum is $2^e$;
its index inside $\Gamma_e(f)$ is also $2^e$. Nonintegrality of $f$
alone does not repair this example.

For an integer source $f=-\beta$, an off-line vector instead satisfies
$|A+\beta B|\ge2^e$. This is the capture ceiling on a fixed integer
bank. The released image formula respects it. Neither the index formula
nor (2) bounds the coefficient lifts or supplies the H1 exclusion.
