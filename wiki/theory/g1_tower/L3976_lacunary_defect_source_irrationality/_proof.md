---
name: theory/g1_tower/L3976_lacunary_defect_source_irrationality/_proof
desc: Moment-minor bounds give the exact Taylor stability threshold, while shifted row operators pay the entire earlier defect prefix.
tags: []
sources: []
created: 2026-10-28T20:19:31Z
updated: 2026-10-28T20:19:31Z
---

# theory/g1_tower/L3976_lacunary_defect_source_irrationality/_proof

Use the parameters $r,q,z_0,z_1,c_0,c_1,F,C,\xi$ in L3975's proof,
but allow arbitrary binary $\epsilon_i$. Thus
$f_i=r^{E_i}q^{\binom i2}(c_0z_0^i+c_1z_1^i)$,
$h_k=\sum_{i<k}f_i$, and $\xi=-(35+CF)/27$ after prefix 1110.
All $f_i$ are positive real and $F_{\mathbb R}<29$, uniformly in the
binary defects. This is only a real coefficient bound.

Suppose $\epsilon_i=0$ for $c\le i<m$. Put
$E=\sum_{i<c}\epsilon_i$ and replace every defect at or after $c$
by zero to define a reference source $F_0$. The actual prefix before
$c$ is unchanged. If there is a later defect, its first index $t\ge m$
gives

$$
v_2(F-F_0)=E+A_t,\qquad A_t=5t^2+33t.
\tag{1}
$$

Indeed the first changed term is $r^E(r-1)$ times the pure term
at $t$; $r-1=-1/3$ is a two-adic unit and all subsequent terms
have larger valuations. If there is no later defect, $F=F_0$.

## A clean head needs a future stability margin

Define pure moment orders by

$$
a_j=38+5j,\quad
t_{2\ell}=5\ell^2+33\ell,\quad
t_{2\ell+1}=5\ell^2+38\ell+28,
$$

$$
H_p(c)=\sum_{j=0}^{p-1}\{t_j+(c+2(p-1-j))a_j\},\qquad H_0(c)=0.
$$

The nodes are $z_uq^\ell$, with weights
$c_uz_u^\ell q^{\binom\ell2}$. Both valuation sequences strictly
increase. Therefore the unique least Cauchy--Binet term proves the
pure $p$-by-$p$ moment determinant at offset $c$ has valuation $H_p(c)$.

Take $N\ge2$, $k_{\max}=c+2N-2<m$, and form the complete-head
polynomial

$$
D_{N,c}(X)=\det\left(q^{-\binom{c+i+j}2}(X-h_{c+i+j})\right)_{i,j<N}.
$$

At $F_0$, the matrix is $r^E$ times the pure moment matrix, so its
determinant has valuation $NE+H_N(c)$. For its Taylor expansion in
$\delta=X-F_0$, write $D_{N,c}(F_0+\delta)=\sum_{j=0}^N B_j\delta^j$.
Set $K=\binom{k_{\max}}2$. Then

$$
v_2(B_j)\ge (N-j)E+H_{N-j}(c)-10jK.
\tag{2}
$$

To see this, expand by the $j$ chosen rows and columns from the
coefficient matrix $S_{ab}=q^{-\binom{c+a+b}2}$. Every $j$-minor
of $S$ has valuation at least $-10jK$. Any $p$-minor of the pure
moment matrix has valuation at least $H_p(c)$: in its Cauchy--Binet
expansion the ordered row and column exponents are at least
$0,\ldots,p-1$, and rearrangement bounds each alternant below by
the corresponding ordinary Vandermonde valuation. Increasing the
selected node indices only increases the weight and node valuations.
Sums cannot lower these bounds.

Let $\Delta_N(c)=H_N(c)-H_{N-1}(c)$. The increments increase, because

$$
\Delta_N(c)=t_{N-1}+ca_{N-1}+2\sum_{j=0}^{N-2}a_j.
$$

Thus (2) proves preservation of the exact source valuation whenever

$$
A_m>10K+\Delta_N(c).
\tag{3}
$$

The threshold is also the exact maximum Taylor slope:
$v_2(B_1)=(N-1)E+H_{N-1}(c)-10K$. The lower-right entry of $S$
is its unique smallest-valuation entry; its complementary minor is
the ordinary $(N-1)$ moment determinant. All other terms have larger
valuation. Consequently the maximum of
$(NE+H_N(c)-v_2(B_j))/j$ is exactly $E+10K+\Delta_N(c)$.
This equality describes the stability radius; it does not say all
perturbations on its boundary change the value.

For even $N$,

$$
H_N(c)=\frac{25}{12}N^3+\frac{325}{8}N^2-\frac{451}{12}N
       +c\left(\frac52N^2+\frac{71}{2}N\right).
\tag{4}
$$

In particular, if $c/N\to\alpha$, the leading threshold in (3)
is $5(\alpha^2+5\alpha+21/4)N^2$.

## The earlier prefix is paid in the coefficient divisor

Treat $Q=q^{-1}$ as an indeterminate, with every $r^{E_i},c_u,z_u$
fixed. The entry $v_c=Q^{\binom c2}(X-h_c)$ is a polynomial in
$Q,X$, even when the entire earlier defect history is arbitrary:
each prior head exponent is $\binom c2-\binom i2\ge0$.
On the clean interval its recurrence has forcing
$r^E(c_0z_0^n+c_1z_1^n)$. The shifted finite-forcing lemma of L3975
therefore applies with $s=2$. It gives a coefficientwise divisor
$Q^{b_{2,N}}$, where

$$
b_{2,N}=\frac7{54}N^3+O(N^2).
$$

Put

$$
E_N(c)=\sum_{i=0}^{N-1}\binom{c+2i}2
       =\frac{N(N-1)(4N-5)}6+cN(N-1)+N\binom c2.
$$

This is the maximum $Q$-degree of the determinant. A sufficient
three-denominator bound is $C_N(c)=N(31(c+2N)+16)$: the coefficient
of the $i$th head term has three-denominator exponent at most
$30i+15+E_i\le31i+16$. The five-part is cleared by $5^N$.
Consequently

$$
P_{N,c}(X)=2^{10E_N(c)}3^{C_N(c)-8b_{2,N}}5^N D_{N,c}(X)
\in\mathbb Z[X].
\tag{5}
$$

As in L3975, this follows by first dividing in the polynomial ring;
a negative displayed exponent on three is harmless. The leading
coefficient is odd because the identity permutation uniquely gives
the highest $Q$-degree. Thus $\deg P_{N,c}=N$ and its full content
is odd. Under (3), its exact source precision is

$$
10E_N(c)+NE+H_N(c).
\tag{6}
$$

Every real head is between zero and 29. Determinant expansion gives

$$
\|P_{N,c}\|_1\le N!150^N3^{8(E_N(c)-b_{2,N})+C_N(c)}.
\tag{7}
$$

No moving prefix has been discarded. Its quadratic cost appears in
$E_N(c)$, and all earlier defects appear in $h_c$ and $C_N(c)$.

## Powers of four

Now take defects exactly at $1,4,16,\ldots$. For $N=4^j$, $j\ge1$,
choose $c=N+1$ and $m=4N$. The interval $[c,m)$ is clean and
$k_{\max}=3N-1<m$. Formula (3) holds at every such $N$: its right
side is $225N^2/4+68N-28$, whereas $A_{4N}=80N^2+132N$.
The actual defect at $4N$ is therefore beyond the required valuation
radius. It is not erased from the source.

Here $E=j+1=O(\log N)$ and $c/N\to1$. Equations (4)--(7) imply

$$
v_2(P_{N,c}(F))-\log_2\|P_{N,c}\|_1
\ge \left(\frac{105}{4}-\frac{440}{27}\log_2 3\right)N^3
-O(N^2\log N).
$$

The coefficient is positive: $\log_2 3<8/5$ gives the lower bound
$19/108$. The nonzero integer ceiling excludes a rational $F$,
exactly as in L3975. Its fixed original-source pullback costs $O(N)$,
and full primitive division cannot decrease the gain. This proves
the stated irrationality and positive-integer exclusion.

The family is aperiodic and is formal H1 by L3969. The proof also
explains a possible clean-window criterion, but does not select clean
windows on arbitrary H1. In particular, the constants just proved do
not settle defects at powers of two or the Thue--Morse source.

Under sign transport the absolute costs are the same; the known 3x-1
cycles have bounded depth and do not satisfy this family. Replacing
three by five in the complete source algebra changes the cubic height
term to $(440/27)\log_2 5$, making the gain negative; the 5x+1 cycle
through one is not excluded. The actual seed-seven zero remains
$9(s-7)/4096$. All source evaluations concern the same original
integer, never independently chosen finite realizers.
