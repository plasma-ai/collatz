---
name: theory/models_computation/burst_compression/L4498_uniform_integral_graph/_proof
title: "Uniform integral graphs: proof"
desc: "Binary slope bounds give an 8^L lift with full integer specialization and conditional source consumers."
tags: []
sources: []
created: 2026-10-28T18:40:00Z
updated: 2026-10-28T18:40:00Z
---

# Uniform integral graphs: proof

***

## Setup and exact residual

Fix a binary word $\epsilon$, put $C_j=\sum_{a<j}\epsilon_a$,
$q=8/9$, $z=128/243$, $M=18n$, and

$$u_h=\binom h2+C_{M+h}-C_M,\qquad
A(Y)_{ik}=Y^{u_{i-k}}\quad(1\le i\le n,\ 0\le k\le2n).$$

The exponents are nonnegative integers. Write $K_L$ for the integral
polynomial kernel with coordinate degrees at most $L$. A coefficient
height is the maximum absolute coefficient of all indicated polynomials.
Put $R_n=9^{n^2+1}2^{16n^2}$.

Let $h$ be the largest zero of $u_h$: it is 1 if $\epsilon_M=0$ and 0
otherwise. Set $c=1-h$, choose pivot columns $J=\{c,\ldots,c+n-1\}$,
and let $F$ contain the other $n+1$ columns. Write $A=[B\ C]$ in that
column order. The constant matrix $B(0)$ is upper triangular with diagonal
one, hence $G=B^{-1}C\in\mathbb Z[\![Y]\!]$. Also $B(q)$ is nonsingular:
its determinant is congruent to one modulo two.

Every exact polynomial relation has $R_F=f$, $R_J=-Gf$. This is not
an existence assertion for polynomial $Gf$. For $\deg f\le L$ form
$R_L=(-[Gf]_{\le L},f)$, in the original column positions. The coefficients
of $AR_L$ through $L$ vanish. Let $\Psi_L(f)$ be all remaining
coefficients, through $L+\max u_{i-k}$. Then

$$\Psi_L(f)=0\quad\Longleftrightarrow\quad R_L\in K_L.$$

The inverse is injective over the power-series fraction field, so a zero
residual also implies $Gf$ terminates at degree $L$. This is an integral
bijection; no equation or odd-prime coefficient content is discarded.

## Full-support estimate

For $k\ge1$, the binary increments give

$$u_{h+k}\ge\frac{k(k-1)}2+1,\qquad
u_{h-k}\ge\frac{(k-1)(k-2)}2.$$

For the first inequality, $h=0$
uses $\epsilon_M=1$, and $h=1$ uses $\epsilon_M=0$. For the second,
summing at most one from each negative-index increment gives the bound;
the known bit at zero supplies the endpoint when $h=1$.

On $|Y|=1/8$, conjugate the pivot matrix by weights $(5/2)^j$, with
$p=0,\ldots,n-1$ aligned to actual column $c+p$. The weighted entries
of $B-I$ have row sums bounded by the sum of

$$S_+=\frac25+\frac4{25}+\frac{1/125}{1-1/160}
       =\frac{2258}{3975},$$

$$S_-=\frac5{16}+\frac{25}{256}
       +\frac{125/32768}{1-5/1024}
       =\frac{107995}{260864}.$$

The first two terms in each direction are explicit; the subsequent
ratios decrease, so the displayed geometric tails are upper bounds.
Their sum is $1018311037/1036934400<63/64$. The inverse has weighted
infinity norm at most 64. Every free-column entry has a nonzero diagonal
offset and is among the same bounded sums, so the weighted graph norm
is also at most 64. Cauchy's coefficient estimate gives, using actual
column labels,

$$|[Y^t]G_{jk}|\le64(5/2)^{k-j}8^t\quad(j\in J,k\in F).$$

Since $0\le j,k\le2n$, the weight is at most $2^{3n}$. Summing the
$n+1$ free coordinates and the geometric convolution in $t$ proves

$$\|R\|_{\rm coeff}\le128(n+1)2^{3n}8^L H_f.\tag{UG}$$

The complex estimate bounds an already integral formal graph; it
introduces no coefficient denominators. Evaluation and the entire $9^L$
clearing cost yield

$$\|9^LR(q)\|_\infty\le
128(n+1)(L+1)2^{3n}72^L H_f.\tag{UP}$$

## Adjacent terminal estimate

Assume $n\ge6$ is divisible by three. Put
$c_0=n-\lceil n/2\rceil+1$, $h_0=1-c_0$. Choose $c=c_0+1$ if
$(\epsilon_{M+h_0-1},\epsilon_{M+h_0})=(1,0)$, and $c=c_0$ otherwise.
Use the support $c,\ldots,2n$, and put

$$h=1-c<0,\quad s=h+\epsilon_{M+h}\le0,\quad
b_\ell=u_{h+\ell}-u_h-s\ell.$$

Thus $b_0=b_1=0$ and $\epsilon_{M+h}\ge\epsilon_{M+h-1}$. Summing
the binary bits directly gives

$$b_k\ge\frac{(k-1)(k-2)}2,\qquad
b_{-k}\ge\frac{k(k-1)}2+1\quad(k\ge1).$$

For the positive direction, when $\epsilon_{M+h}=1$ the first bit
cancels one subtraction; the resulting bound is
$k(k-1)/2-(k-1)$. When it is zero the stronger $k(k-1)/2$ holds.
For the negative direction,
$b_{-k}=k(k+1)/2-\sum_{a=h-k}^{h-1}\epsilon_{M+a}
+k\epsilon_{M+h}$; the adjacent inequality supplies the extra one.

Normalize the first $n$ columns by

$$Y^{u_{h+i-j}}=Y^{u_h+si}Y^{b_{i-j}}Y^{-sj}.$$

The normalized pivot has unit lower triangular constant term. Let $H$
be its graph. On $|Y|=1/8$ use weights $(2/5)^{i-j}$. The same two
row sums, with directions reversed, give inverse and graph norm at most
64, hence

$$|[Y^t]H_{pj}|\le64(2/5)^{j-p}8^t\quad(p<n,\ j\ge n).$$

The original graph is $G_{pj}=Y^{s(p-j)}H_{pj}$. Its exponent shift
is nonnegative, so it preserves integrality and only improves this
coefficient bound at a fixed degree. Because
$\sum_{j\ge n}(2/5)^{j-p}\le2/3$ and
$\sum_{a=0}^t8^a<(8/7)8^t$, every exact degree-$L$ relation satisfies

$$\|R\|_{\rm coeff}\le\frac{1024}{21}8^LH_f<64\,8^LH_f.$$

The free coordinates themselves satisfy the same bound. Since
$\sum_{a=0}^Lq^a\le9$, the complete specialization price is

$$\|9^LR(q)\|_\infty\le576\,72^LH_f.\tag{TP}$$

The original $A$ has nonnegative entry exponents, so the same truncated
residual $\Psi_L$ as above, on this support, is exact despite the
normalizing Laurent monomials.

## The two conditional consumers

The full-frame condition **FS** asks, for each fixed word and cofinally
many $n$, for $n+1$ inputs with $\Psi_L(f_j)=0$,

$$L\le2n^2,\qquad H_f\le2^{6n^2},\qquad
f_0(q),\ldots,f_n(q)\text{ independent over }\mathbb Q.$$

Free projection at $q$ is an isomorphism, so these give $n+1$
independent integral kernel vectors. Their bound (UP) divided by $R_n$
is at most

$$\frac{128(n+1)(2n^2+1)}9\,2^{3n}(9/16)^{n^2}<1\quad(n\ge10).$$

Indeed the bracket is at most $32n^3\le2^{n+5}$ for $n\ge10$;
$9^4<2^{13}$ bounds the whole ratio by
$2^{4n+5-3n^2/4}<1$. An odd determinant of the free constant vectors
is a sufficient way to ensure the displayed independence, since $q$
reduces to zero modulo two. It is not necessary for independence.

The single-input condition **TO** instead asks cofinally among multiples
of three for an adjacent terminal input with

$$f_0(0)\text{ odd},\quad\Psi_L(f)=0,\quad
L\le\lfloor5n^2/2\rfloor,\quad H_f\le2^{\lfloor7n^2/2\rfloor}.$$

The bound (TP) divided by $R_n$ is at most
$64(27/32)^{n^2}<2^{6-n^2/5}<1$ for $n\ge6$, since $27^5<2^{24}$.
The actual coordinate $c+n$ of $9^LR(q)$ is odd. The proof of L4486
extends to this adjacent support: $c\ge2$, $c+n\le2n$ and $h<0$.
Explicitly, both the first $n$ and first $n+1$ consecutive normalized
blocks have unit lower triangular constant matrices. Their valuations
are $3nu_h$ and $3(n+1)u_h$. Monge uncrossing bounds every competing
minor below by these same assignment costs. For free column $c+n+j$,
$j>0$, the augmented cost increases by at least $u_{h-j}-u_h>0$.
The determinantal image-ideal argument of L4486 therefore gives

$$2^{-3u_h}m_{n+1}(r)\equiv r_{c+n}\pmod2,\qquad
\min_{r_k\ne0}\{v_2(r_k)+3u_{n+1-k}\}\ge3u_h.$$

An odd coordinate makes the first equality's valuation exactly $3u_h$;
the nonarchimedean inequality forces equality in the second bound.
Thus the first-tail excess is zero, and L4485 supplies a nonzero entire
remainder. The restriction to multiples of three is retained in TO,
although the chosen lower triangular normalization suffices here.

To complete either conditional implication, retain the original series

$$F(X)=\sum_{j\ge0}q^{\binom j2+C_j}X^j,\quad
Q_r(X)=\sum r_kq^{kM}X^k,\quad P_r=[Q_rF]_{\le M},$$

and the integral pair $(A_r,B_r)=3^E(P_r(z),Q_r(z))$ with
$E=328n^2+106n$ and $V=540n^2+160n+7$. L4493 supplies
$\max(|A_r|,|B_r|)\le5\|r\|_\infty3^E$ and
$v_2(B_rF(z)-A_r)\ge V$. For each fixed ordinary integer $w=F(z)$,
its consumer forces every paid pair onto $A_r=wB_r$ eventually.
Under FS this contradicts pair rank two on the full kernel. Under TO
it contradicts the nonzero entire remainder just obtained. The threshold
may depend on $|w|$; there is no universal finite-order exclusion of all
integers. Neither cofinal selector is proved here.

## Controls, integrality and verification

The graph and odd determinant algebra also work at $q=8/25$. The
specialization factors become $200^L$, and the retained complete
multiplier-five leading margin is $524-330\log_2(5)<0$. Reflection
changes the original source to $1-b_0$. Native cycles of the reflected
and multiplier-five maps have bounded periodic schedules, outside the
growing ramps. No control cycle is excluded.

The use of one ordinary integer occurs at the simultaneous real bound
and two-adic divisibility of $B_rw-A_r$. A formal word, a rational
source, or varying finite positive realizers does not supply that input.
The conclusions concern binary ramps only. Arbitrary no-33 schedules,
positive GE motif sources and actual H2 extraction remain separate gaps.
The proof is author-recorded; the finite evidence tests the formulas and
retained exact inputs and grants no independent or formal verification.
