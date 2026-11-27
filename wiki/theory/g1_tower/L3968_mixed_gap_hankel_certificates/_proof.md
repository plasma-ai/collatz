---
name: theory/g1_tower/L3968_mixed_gap_hankel_certificates/_proof
desc: Complete mixed-gap deposits, a unique least Cauchy-Binet term, integer polynomial clearing, original-prefix price and rational-source exclusion.
tags: []
sources: []
created: 2026-10-28T09:00:54Z
updated: 2026-10-28T09:00:54Z
---

# theory/g1_tower/L3968_mixed_gap_hankel_certificates/_proof

Write $d_i=7+6i$, $n_i=5+i$, and concatenate the complete blocks
$1^{d_i}0(11010)^{n_i}$. All series are interpreted separately over
the reals and over $\mathbb Q_2$; their values at the two places are
never identified.

## Complete deposits and the original source

Enumerate every odd run, including shallow runs, by $j$, with depth
$D_j$. Each is followed by one even step. Set

$$
S_j=\sum_{r=1}^jD_r,\qquad a_j=2^{S_j+j}/3^{S_j}.
$$

The reset equation, with $x_j+1=2^{D_j}m_j$, is
$2^{1+D_{j+1}}m_{j+1}=3^{D_j}m_j+1$.
Solving backwards and passing to the compatible two-adic source gives
$s=-1-(2/3)^7\sum_{j\ge0}a_j$. This is a statement about the unique
source of the formal word. Each finite prefix fixes a residue class;
no choices of different positive finite realizers are combined.

Let $J_i$ index deep run $i$, and $A_i=a_{J_i}$. In the shallow cell
$r$ of block $i$, the two successive deposits are
$(8/9)R^rA_i$ and $R^{r+1}A_i$, where $R=32/27$. Hence the sum of
every deposit in that block is

$$
f_i=A_i\left[1+(8/9+R)\sum_{r=0}^{n_i-1}R^r\right]
   =A_i\left[-\frac{51}{5}+\frac{56}{5}R^{n_i}\right].
$$

Since $A_0=1$ and
$A_{i+1}/A_i=2(2/3)^{d_{i+1}}R^{n_i}=z_0q^i$, this is exactly

$$
q=\frac{2^{11}}{3^9},\quad z_0=\frac{2^{39}}{3^{28}},\quad
z_1=Rz_0,\quad c_0=-\frac{51}{5},\quad c_1=\frac{56}{5}R^5,
\qquad f_i=q^{\binom i2}(c_0z_0^i+c_1z_1^i).
\tag{1}
$$

Thus $F=\sum_i f_i$ is the complete source sum, including every
shallow toll. Each $f_i$ is positive real. Also $0<q<1$, $0<z_1<1$,
and $c_1/(1-z_1)<27$, all by rational arithmetic. Consequently

$$
0<F_{\mathbb R}<27.\tag{2}
$$

The factor five in (1) is removable: the finite geometric sum preceding
it has denominator a power of three. Every $f_i$ therefore has only
three-power denominators. At two, its valuation is
$11\binom i2+39i$; the other component has an additional $28+5i$.

## The determinant and its exact nonzero value

Put $h_{k-1}=\sum_{i<k}f_i$, including $h_{-1}=0$, and

$$
v_k(X)=q^{-\binom k2}(X-h_{k-1}),\qquad
D_N(X)=\det(v_{i+j}(X))_{0\le i,j<N}.\tag{3}
$$

At the two-adic source, direct reindexing of the convergent tail gives

$$
v_k(F)=\sum_{u=0}^1\sum_{\ell\ge0}
\omega_{u,\ell}\alpha_{u,\ell}^{,k},\quad
\alpha_{u,\ell}=z_uq^\ell,\quad
\omega_{u,\ell}=c_uz_u^\ell q^{\binom\ell2}.\tag{4}
$$

The nodes, in strictly increasing two-adic valuation, are
$\alpha_{0,0},\alpha_{1,0},\alpha_{0,1},\alpha_{1,1},\ldots$.
Their valuations are $39+11\ell$ and $44+11\ell$. The weights have
valuations

$$
t_{0,\ell}=11\binom\ell2+39\ell,\qquad
t_{1,\ell}=t_{0,\ell}+28+5\ell.\tag{5}
$$

These also increase strictly in the same order, since
$t_{0,\ell+1}-t_{1,\ell}=6\ell+11>0$.

Apply the finite Cauchy-Binet identity to truncated (4), then pass to
the two-adic limit. Each term is the product of its selected weights
and the square of the Vandermonde determinant of its selected nodes.
Distinct node valuations give
$v_2(\alpha_b-\alpha_a)=v_2(\alpha_a)$ for $a<b$ in this order.
For a selected ordered list $j_0<\cdots<j_{N-1}$, its valuation is

$$
\sum_{r=0}^{N-1}
\bigl(t_{j_r}+2(N-1-r)v_2(\alpha_{j_r})\bigr).\tag{6}
$$

Because $j_r\ge r$ and both sequences strictly increase, the unique
minimum is the first $N$ nodes. The infinite sum converges and this
unique least term cannot cancel. For $N=2n$, summing (6) gives

$$
v_2(D_{2n}(F))
=\frac{55}{3}n^3+\frac{327}{2}n^2-\frac{455}{6}n.
\tag{7}
$$

This proves nonvanishing at the actual formal source, rather than
merely nonvanishing of the polynomial.

## Integer coefficients and the complete height

For a permutation $\pi$ of $0,\ldots,N-1$, rearrangement gives

$$
\sum_i\binom{i+\pi(i)}2\le
E_N:=\sum_i\binom{2i}2=\frac{N(N-1)(4N-5)}6,
\tag{8}
$$

with equality only for the identity permutation. All heads are
integral at two. Thus $2^{11E_N}$ clears every two-power denominator
of $D_N$. In its leading coefficient the identity permutation has
the unique least valuation $-11E_N$. The determinant has degree $N$,
and its leading coefficient is odd after this clearing and any odd
clearing.

At three the final term dominates each nonempty head:

$$
v_3(h_{k-1})=-9\binom{k-1}2-31(k-1)-15\quad(k\ge1).
$$

Indeed component one of $f_i$ has this valuation at $i=k-1$;
component zero is strictly higher, and the valuations of preceding
$f_i$ strictly decrease. Consequently the constant coefficient of
$v_k$ has three-denominator exponent $22k-7$ for $k\ge1$;
$v_0(X)=X$. The slope coefficient has no three-denominator.
For any permutation, the sum of these possible exponents is at most

$$
C_N=22N(N-1)-7N+7=22N^2-29N+7.\tag{9}
$$

The extra seven allows the one possible entry with $i+\pi(i)=0$,
whose exponent is zero instead of minus seven. No other primes
occur in the denominators. Therefore

$$
P_N(X)=2^{11E_N}3^{C_N}D_N(X)\in\mathbb Z[X].\tag{10}
$$

Its leading coefficient is odd, so its full coefficient gcd is odd.
No bound on this gcd is needed below; division by it preserves exact
two-adic precision and can only improve the height.

The coefficient 1-norm of $X-h_{k-1}$ is at most $28$ by (2).
Expand the determinant by permutations, use (8) and $0<q<1$, and
then multiply by (10)'s clearing. This gives

$$
\|P_N\|_1\le N!28^N,2^{11E_N}3^{C_N}q^{-E_N}
             =N!28^N3^{9E_N+C_N}.\tag{11}
$$

For $N=2n$, (7)--(11) become

$$
v_2(P_{2n}(F))=77n^3+\frac{195n^2-115n}{2},\qquad
9E_{2n}+C_{2n}=48n^3+34n^2-43n+7.\tag{12}
$$

Since $3^{48}<2^{77}$, the precision minus log height, divided by
the degree $2n$, tends to infinity. This is a positive cubic budget
before any extra content saving. It is not a conclusion from finite
short-vector samples.

## Rational exclusion and fixed original prefixes

If $F=a/b\in\mathbb Q$ in lowest terms, then $b$ is odd because
$F\in\mathbb Z_2$. The nonzero integer $b^NP_N(a/b)$ has valuation
equal to (12), but absolute value at most
$\max(|a|,b)^N\|P_N\|_1$. Equation (12) contradicts this for large
$n$. Thus $F$, and hence $s=-1-(2/3)^7F$, are irrational.

The original seed and every fixed prefix can also be paid directly.
For any fixed affine relation $F=(uM+v)/w$, with integers $u\ne0$,
$v$ and $w>0$, use

$$
Q_N(M)=w^NP_N((uM+v)/w)\in\mathbb Z[M].\tag{13}
$$

Its value has precision $v_2(P_N(F))+Nv_2(w)$ and its coefficient
1-norm is at most
$\max(w,|u|+|v|)^N\|P_N\|_1$. Thus the complete transformation
changes the gain per degree by only a fixed constant. If the full
coefficient gcd is $2^ag$ with $g$ odd, primitive division changes
the gain by $\log_2g\ge0$: the binary loss cancels exactly between
precision and height. This pays every coefficient and every prime.

For the original source one can take $(u,v,w)=(-3^7,-3^7,2^7)$.
After a fixed complete shortcut prefix
$x=(3^oM+b_0)/2^t$, take
$(u,v,w)=(-3^{7+o},-3^7(b_0+2^t),2^{7+t})$.
The same one integer $M$ is used for every order. A moving prefix
would incur its own order-dependent cost; no such free transfer is
asserted.

These are genuine finite certificates: to determine $P_N(F)$ modulo
$2^{H+1}$, where $H$ is (12), it suffices to know $F$ to that
precision. The first $L$ complete macroblocks have length
$(11L^2+55L)/2$ and determine $F$ to that length minus seven bits.
Taking this length at least $H+8$, and retaining every block needed
for the coefficient heads, therefore fixes the exact nonzero value
for every compatible finite integer realizer. It does not identify
those different realizers with an infinite orbit.

## H1, controls and remaining scope

Let the depth score be $B_t=3d_t-2t$. The gap from deep exit $i$ to
deep anchor $i+1$ is $G_i=26+5i$. At that exit the next deep anchor
has score advantage

$$
Q_i=3d_{i+1}-2G_i=8i-13\longrightarrow\infty.
$$

Deep-anchor scores strictly decrease, with successive drop
$48+22i$. Every intervening shallow anchor has advantage at most
four over the preceding deep exit. Eventually only deep runs can
contain pd points, and their smallest pd depth is
$\lceil Q_i/5\rceil$. Thus the full word has tending formal H1.
This is a formal word statement, not an assumption of an integer
realizer.

For $3x-1$ the source is $s=1+(2/3)^7F$; the substitution in (13)
changes its signs and has the same absolute cost. The actual
seventeen-cycle has bounded depths and does not satisfy this word's
hypotheses. For multiplier five, replace three by five in the complete
source algebra and use $3s+1=-(2/5)^7F$. The two-adic node and weight
orders stay the same, but the cubic height budget becomes
$77-48\log_2 5<0$. The positive-gain proof fails at exactly that
estimate; the cycle at one also has bounded depth. The actual
seed-seven zero $\Delta(s)=9(s-7)/4096$ remains zero and is never
counted as a nonzero certificate.

The determinant requires the exact two-component expansion (4).
The bounded depth defect $d_i=7+5i+(\operatorname{popcount}(i)\bmod2)$
breaks that expansion. The finite checks record the resulting
valuation and paid-gain losses. Neither those losses nor the positive
calibration bound all alternative determinants. Selection on every
H1 word, including arbitrary shallow and even gaps, remains open.
