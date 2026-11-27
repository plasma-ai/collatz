---
name: theory/g1_tower/L3967_mixed_gap_certificates/_proof
desc: "An elementary two-component cancellation with complete denominator, source valuation, shallow toll and prefix budgets."
tags: []
sources: []
created: 2026-10-28T07:31:25Z
updated: 2026-10-28T07:31:25Z
---

# theory/g1_tower/L3967_mixed_gap_certificates/_proof

Fix $d_0\ge1$, $n_0\ge0$ and concatenate the complete blocks

$$
1^{d_i}0(11010)^{n_i},\qquad d_i=d_0+5i,\quad n_i=n_0+i.
$$

All series below are interpreted separately over the reals and over
$\mathbb Q_2$. Their values at the two places are never identified.

## Every original deposit and its source

Enumerate all odd runs, including shallow ones, by $j$, with depths $D_j$.
Each is followed by exactly one even step. Put

$$
S_j=\sum_{r=1}^jD_r,\quad
a_j=\frac{2^{S_j+j}}{3^{S_j}},\quad
F=\sum_{j\ge0}a_j,\quad c=(2/3)^{d_0}.
$$

The complete run reset gives $s=-1-cF$ at the two-adic place. For
completeness, if $2^{D_j}m_j=x_j+1$, the reset is
$2^{1+D_{j+1}}m_{j+1}=3^{D_j}m_j+1$. Solving successively for $m_0$
gives the displayed source sum; the remaining term tends to zero
two-adically because the elapsed prefix length tends to infinity and
$m_j$ is integral at two. Equivalently, each finite parity prefix fixes
one residue of $s$ modulo its power of two, and these compatible cylinders
define its unique two-adic source. No finite positive realizers are
identified with an infinite integer orbit.

Let $J_i$ be the index of the $i$th deep run, $A_i=a_{J_i}$, and
$R=32/27$. The two moments in shallow cell $r$ after that run are
$(8/9)R^rA_i$ and $R^{r+1}A_i$. Summing the entire block gives

$$
f_i=A_i\left[1+(8/9+R)\sum_{r=0}^{n_i-1}R^r\right]
   =A_i\left[\frac{56}{5}R^{n_i}-\frac{51}{5}\right].
\tag{1}
$$

There are no omitted deposits. Moreover

$$
\frac{A_{i+1}}{A_i}=2(2/3)^{d_{i+1}}R^{n_i}=zq^i,
\qquad q=2^{10}/3^8,\quad z=2(2/3)^{d_0+5}R^{n_0}.
$$

With $z_0=z$, $z_1=zR$, $c_0=-51/5$, $c_1=(56/5)R^{n_0}$,

$$
f_i=q^{\binom i2}(c_0z_0^i+c_1z_1^i),\qquad F=\sum_{i\ge0}f_i.
\tag{2}
$$

Every $f_i$ is positive real by (1), and $F_{\mathbb R}=\sum_i f_i$
is finite because $0<q<1$ real. Set $w=d_0+6+5n_0$. Two-adically,

$$
\nu_2(q)=10,\quad \nu_2(z_0)=w,\quad \nu_2(z_1)=w+5,
\quad \nu_2(c_0)=0,\quad \nu_2(c_1)=3+5n_0.
$$

Thus $\nu_2(f_i)=10\binom i2+wi$. Grouping into consecutive complete
blocks preserves the original two-adic sum.

## Simultaneous cancellation and exact nonzero tail

For $n\ge1$ take $m=4n$ and define

$$
P(X)=\prod_{u=0}^1\prod_{r=m+1}^{m+n}(1-z_uq^rX),\qquad
b_j=q^{-j(j+1)/2}[X^j]P(X),\quad
B(X)=\sum_{j=0}^{2n}b_jX^j.
$$

For $k\ge2n$ the coefficient $r_k$ of $B(X)\sum_i f_iX^i$ equals

$$
r_k=\sum_{u=0}^1 c_uq^{\binom k2}z_u^k
       \prod_{v=0}^1\prod_{r=m+1}^{m+n}
            \left(1-\frac{z_v}{z_u}q^{r-k}\right).
\tag{3}
$$

Indeed the $u$th term of $f_{k-j}$ factors as
$c_uq^{\binom k2}z_u^k q^{j(j+1)/2}(q^{-k}/z_u)^j$.
Every component in (3) vanishes for $m+1\le k\le m+n$.

Let $k_0=m+n+1=5n+1$. When $k\ge k_0$, the argument of every factor
in (3) has valuation at most $-10+5<0$. Thus its factor valuation is
exactly that argument valuation. The component indexed by $u$ has
valuation

$$
\nu_2(c_u)+10\left[\binom k2-2nk+n(2m+n+1)\right]
 +\nu_2(z_u)(k-2n)+n\bigl(\nu_2(z_0)+\nu_2(z_1)\bigr).
\tag{4}
$$

Component one exceeds component zero by $3+5n_0+5(k-2n)>0$, so they
cannot cancel at the least valuation. That least valuation increases
from $k$ to $k+1$ by $10(k-2n)+w>0$. Consequently the tail is nonzero
with exact valuation

$$
P_n=10\left[\binom{5n+1}{2}-n(n+1)\right]+w(5n+1)+5n.
\tag{5}
$$

Let $A(X)$ be the truncation of the product through degree $m$, and
write $A=A(1)$, $B=B(1)$. Then $\nu_2(BF-A)=P_n$. Every monomial of
$b_j$, $j>0$, has valuation at least
$j[10(m+1)+w]-10j(j+1)/2>0$. Its exponent of $q$ is nonnegative,
so all denominators are odd and $B$ is odd at two.

## A common denominator that pays every coefficient

The $q$ exponents selected in $[X^j]P$ are sums of $j$ entries from
two copies of $m+1,\ldots,m+n$. For $j=2\ell$, the largest exponent
in $b_j$ is $2\ell(m+n)-3\ell^2$; for $j=2\ell+1$ it is
$(2\ell+1)(m+n)-3\ell^2-3\ell-1$. Multiplication by
$q^{\binom{k-j}{2}}$, with $j\le k\le m$, increases these to at most

$$
\binom m2+2\ell n-\ell^2+\ell,
\qquad \binom m2+(2\ell+1)n-\ell^2,
$$

respectively. Both are at most

$$
E=\binom m2+n(n+1)=9n^2-n.\tag{6}
$$

This also bounds exponents in $b_j$ alone. The combined $z$ degree in
$b_jf_{k-j}$ is $k\le m$. The largest denominator exponent among
$z_0,z_1$ is $\beta=d_0+8+3n_0$, and the component denominators divide
$5\cdot3^{3n_0}$. Hence

$$
D_n=5\cdot3^{8E+\beta m+3n_0+d_0}\tag{7}
$$

clears all $b_j$, $B$, and every individual contribution to $B+cA$.
Let $L$ be the least denominator of $(B,B+cA)$, and $G$ the full gcd
after clearing. Since $L$ and $LB$ are odd, $G$ is odd. The primitive
pair $(U_n,V_n)=(L/G)(B,B+cA)$ therefore has nonzero source value of
exact valuation $H_n=P_n+d_0$.

Put $\mathrm{head}_{m-j}=\sum_{i=0}^{m-j}f_i$. The original column is
$(1,1+c\,\mathrm{head}_{m-j})$, with full charge
$W_j=2+c\,\mathrm{head}_{m-j}$. Use

$$
h_n=\frac LG\sum_j|b_j|W_j.\tag{8}
$$

If $T$ clears the complete coefficient vector and the image, its image
gcd is $(T/L)G$, so (8) is exactly the primitive image's integral lift
price. Removing a common coefficient gcd first cancels from that ratio.
It follows that $h_n\ge|U_n|+|V_n|$. Although $c_0$ in (2) is negative,
the head weights in (8) contain the sum of every positive original
deposit in (1). The algebraic grouping introduces no free absolute-value
discount and ignores no shallow toll.

## Real charge, roots and the integer ceiling

Set $z_{\max}=\max(z_0,z_1)$. Since $0<q<1$,

$$
|b_j|\le\binom{2n}{j}z_{\max}^j q^{j(m+1-(j+1)/2)}
       \le\binom{2n}{j}(z_{\max}q^{3n+1/2})^j.
$$

Thus $\sum_j|b_j|\le(1+z_{\max}q^{3n+1/2})^{2n}\to1$.
All heads are bounded by $F_{\mathbb R}$. As $L\le D_n$ and $G\ge1$,
equations (7) and (8) give $h_n\le C D_n$ for a fixed $C$. Also
$B\to1$ and $A\to F_{\mathbb R}$: the nonconstant coefficient mass
tends to zero and the constant head tends to $F_{\mathbb R}$.
Both primitive coordinates are therefore eventually positive; their
root is negative.

For $d_0=7,n_0=5$, equations (5) and (7) become

$$
H_n=115n^2+210n+45,\qquad
D_n=5\cdot3^{72n^2+112n+22}.
$$

For arbitrary fixed $d_0,n_0$ their quadratic coefficients are unchanged.
Since $3^{72}<2^{115}$,

$$
H_n-\log_2 h_n\ge(115-72\log_2 3)n^2-O(n)\longrightarrow\infty.
$$

If the same source were $s=p/q_0$ rational in lowest terms, $q_0$ would
be odd because $s$ is integral at two. The nonzero integer
$U_np+V_nq_0$ would have valuation $H_n$ but absolute value at most
$\max(|p|,q_0)h_n$, a contradiction. This uses one fixed source for
every form.

In the concrete family the first $5n+2$ complete blocks have length
$J_n=125n^2+240n+76>H_n$. Their parity cylinder determines $s$ modulo
$2^{H_n+1}$. Thus the exact nonzero form value already holds for any
integer realizing that finite prefix, whatever its later continuation.

After a fixed complete positive-map prefix
$x_t=(3^oM+b_0)/2^t$, pull back to
$(3^oU_n,b_0U_n+2^tV_n)$. Its source value has valuation $H_n+t$;
its first coordinate is odd, so its full gcd is odd. Its full charge
is at most $(3^o+b_0+2^t)h_n$ before primitive division and only decreases
afterwards. The fixed factor preserves the leading gain and the eventual
negative root. A moving prefix must pay its factor anew; no such
selection theorem is asserted.

## Formal H1 and the multiplier regime

Use the depth score $B_t=3d_t-2t$ and the suffix-maximum definition of pd.
The complete time gap from a deep-run exit to the next deep anchor is
$G_i=1+5n_i$. Set

$$
Q_i=3d_{i+1}-2G_i=5i+3d_0+13-10n_0\longrightarrow\infty.
$$

Successive deep-anchor scores eventually strictly decrease: the drop is
$5d_i+2G_i-3d_{i+1}=20i+2d_0+10n_0-13$. Every intervening shallow
anchor has score at most four above the preceding exit. For example the
first depth-two anchor has relative score $6-2=4$; subsequent cells
subtract ten, and their depth-one anchors are lower. Once $Q_i>4$,
no shallow anchor is pd and the next deep anchor maximizes the future
score after that exit. Inside a deep run, a point of remaining depth
$d$ has score $5d$ above that exit. Its minimum pd depth is therefore
$\lceil Q_i/5\rceil$, which tends to infinity. Initial exceptions are
finite. This proves formal H1, including every intervening shallow step.

For $d_0=7,n_0=5$, the odd-step count and time before deep anchor $i$
are $4i^2+18i$ and $5i^2+28i$. Hence the logarithm of the real affine
multiplier is $(4\log_2 3-5)i^2+O(i)$, with positive quadratic
coefficient, while all depths are $O(i)$. The scale inequality
$2^d\le(|p|+q)(3^o/2^t+C/2^t+1)$ for a rational realizer
$p/q$ does not exclude this word: its depth minus scale logarithm is
bounded above. The certificates prove more than that elementary test.

## Controls and exact scope

For $3x-1$ the source is $1+cF$ and the form is $(B,-B-cA)$.
All absolute charges and exact nonzero tail valuations are unchanged.
The actual cycle through seventeen has bounded alternating depths and
does not satisfy this family's growing-depth hypothesis. For multiplier
five use the state $3s+1$, $R=32/125$, and $q=2^{10}/5^8$.
The leading budget is then $115-72\log_2 5<0$, so the positive-gain
argument fails. Its cycle at one has depth two, gap three and bounded
clearance. Finally $\Delta(s)=9(s-7)/4096$ retains the actual zero at seven.

The bounded perturbation $d_i=7+5i+(\operatorname{popcount}(i)\bmod2)$
still satisfies formal H1 but breaks (3)'s prescribed cancellations.
Recomputing its complete kernel is a different construction; the finite
repair checks prove no cofinal gain for it. The arbitrary-H1 height and
selection link remains open.
