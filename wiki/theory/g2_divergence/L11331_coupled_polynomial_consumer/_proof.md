---
name: theory/g2_divergence/L11331_coupled_polynomial_consumer/_proof
desc: "A complete elementary coupling and localization argument, conditional on Evertse's published qualitative finiteness theorem."
tags: []
sources: []
created: 2026-10-29T07:47:36Z
updated: 2026-10-29T07:47:36Z
---

# theory/g2_divergence/L11331_coupled_polynomial_consumer/_proof

This is the author proof of
[[theory/g2_divergence/L11331_coupled_polynomial_consumer/_index|L11331's conditional consumer]].
Write $\operatorname{nonS}(z)=|z|/(2^{v_2(z)}3^{v_3(z)})$ for nonzero
integers $z$. Throughout $a,c>0$, both rows are primitive, their evaluations
are nonzero, and $D=ae-bc\ne0$. Set

$$Z_1=aX+b,\quad Z_2=cX+e,\quad
P_1=\max(a,|b|),\quad P_2=\max(c,|e|),\quad B=\max(P_1,P_2),$$

$$K_i=\operatorname{nonS}(Z_i),\quad M=P_1P_2K_1K_2,\quad
U=cZ_1,\quad V=aZ_2,\quad g=\gcd(U,V).$$

The fully primitive tuple and its two sizes are

$$\boldsymbol{x}=(U/g,-V/g,(V-U)/g),\quad
H=\max_i|x_i|,\quad C_S=\prod_i\operatorname{nonS}(x_i).$$

Since $V-U=D$, all entries are nonzero, their sum is zero and every
proper nonempty subsum is nonzero. Their complete gcd is one. For $X>B$,
both $U,V$ are positive, so $H=\max(U,V)/g$.

## Exact content and localization

Multiplicativity of the part prime to 6 gives

$$C_S=\frac{\operatorname{nonS}(acD)K_1K_2}
 {\operatorname{nonS}(g)^3}. \tag{1}$$

Keep the complete $g$ in the difference coordinate. The three bounds
$\operatorname{nonS}(U/g)\leq cK_1$,
$\operatorname{nonS}(V/g)\leq aK_2$ and
$\operatorname{nonS}(D/g)\leq |D|/g$ imply

$$C_Sg\leq acK_1K_2|D|,\qquad Hg\geq ac(X-B),\qquad
\frac{C_S}{H}\leq\frac{2M}{X-B}. \tag{2}$$

Here $|D|\leq2P_1P_2$. Also

$$B\leq M,\qquad H\leq P_1P_2(X+B)\leq M(X+B),\qquad
X\leq B(1+2H). \tag{3}$$

For the last bound, $g\mid D$ and
$|D|\leq ac(|b|/a+|e|/c)\leq2acB$. Hence
$H\geq(X-B)/(2B)$. This retains the full common divisor; no small-content
hypothesis is imposed.

## Published input and exponent

The only non-elementary input is
[[../library/evertse_1984_sums_of_s_units/corollary_1|Evertse (1984), Corollary 1, page 227, equations (9)–(12)]].
At $S_0=\{2,3\}$, dimension parameter $n=2$ (three coordinates), $c=1$
and any fixed $0\leq d<1$, it gives finitely many primitive nondegenerate
integer zero-sum tuples with $C_S\leq H^d$. Its proof is an imported
published premise, not part of this reconstruction.

It suffices to prove the claim for $0<\theta<1$: any smaller exponent
has a stronger hypothesis. If $M\leq X^\theta$, then eventually
$B\leq X/2$. Choose once and for all
$2\theta/(1+\theta)<d<1$. Equations (2)–(3) give

$$\frac{C_S}{H^d}
\leq4(3/2)^{1-d}X^{\,2\theta-(1+\theta)d}\longrightarrow0.$$

The published theorem therefore bounds the possible tuple heights by
some $H_0(d)$. Equation (3) now gives
$X^{1-\theta}\leq1+2H_0(d)$, which bounds $X$. There is no effective
height or onset claimed.

The polynomial exponent one is a boundary for these map-free hypotheses:
at $X=2^m$, rows $(1,0),(1,1)$ give
$M=\operatorname{nonS}(2^m+1)\leq X+1$. This family varies $X$ and is
not a construction on one fixed divergent orbit.

## One ordinary source

For $2^tX_t=3^{s_t}n+C_t$ and a primitive original $(A,B_0)$, put
$E=An+B_0\ne0$. By
[[theory/g2_divergence/L11328_literal_joint_potential/_index|L11328's complete normalization]],

$$g_t=2^{\min(t+v_2(A),v_2(E))}3^{\min(s_t,v_3(A))},\qquad
Z_t=3^{s_t}E/g_t.$$

Thus $K_t=\operatorname{nonS}(E)$ is constant on that ray and

$$QK_t\leq\frac{|E|}{A+|B_0|}\leq n,\qquad M\leq n^2R. \tag{4}$$

Positivity and ordinary integrality enter the fixed $n\geq1$ bound.
If $R\leq C X^{1-\delta}$ for fixed $C,\delta>0$, choose an exponent
strictly between $\max(0,1-\delta)$ and 1 and absorb $n^2C$ for large
$X$. The preceding result excludes unbounded $X$. If both qualities have
a fixed lower bound, a sublinear product $P_1P_2$ suffices; equal prices
are unnecessary. Zero evaluations and proportional rows cannot be used.

## Transport does not renew a tuple

An actual parity letter $\epsilon$ takes a row to the primitive
normalization of $(2a,3^\epsilon b-\epsilon a)$. For the two rows,
$U,V,D$ all acquire the same positive rational factor
$2\cdot3^\epsilon/(g_1g_2)$. Their primitive tuple is unchanged. It is
already the primitive normalization at the source of

$$(A_2E_1,-A_1E_2,A_1B_2-A_2B_1).$$

For a fixed pair, (3) implies $B\geq X/(1+2H)$, and consequently
$R\geq X/((1+2H)Q_1Q_2)$. A finite bank of stored original rays
therefore cannot satisfy a cofinal sublinear bound. This forces infinitely
many new directions in a successful supplier; it does not acquire them.

## Necessary opposite valuation roles

Let $\beta_i=v_2(Z_i)$ and $\alpha_i=v_3(Z_i)$. The single integer
$L=2^{\min\beta_i}3^{\min\alpha_i}$ divides $D$. Hence

$$2^{\max\beta_i}3^{\max\alpha_i}
\geq\frac{ac(X-B)^2}{2M}. \tag{5}$$

If one row carries both maxima, its smooth part is at most
$\max(a,c)(X+B)$, so

$$2M(X+B)\geq\min(a,c)(X-B)^2. \tag{6}$$

This is impossible when $M=o(X)$, since $B\leq M$. The maxima must
then be strict and opposite. Dividing (5) by
$3^{\max\alpha_i}\leq\max(a,c)(X+B)$ also gives

$$2^{\max\beta_i}\geq
\frac{\min(a,c)(X-B)^2}{2M(X+B)}. \tag{7}$$

These are necessary restrictions, not supply statements. For example,
let $m\geq80$ be divisible by 8, $X=2^m-1$, $k=m/8$ and choose
$b=(-X\bmod3^k)+j3^k$, $1\leq j\leq6$, so that $X+b$ is odd
and has ternary order exactly $k$. Such $j$ exists by parity and reduction
modulo 3. Rows $(1,1),(1,b)$ have $b^4<X$, opposite orders $(m,0)$
and $(0,k)$, and $(2^m3^k)^{10}>(X-b)^{11}$, but
$M=b(X+b)/3^k\geq X$. Large opposite windows alone do not pay the
product. For the stated size inequalities, $b<7\cdot3^k$,
$7^4 3^{40}<2^{80}-1$, and the bases $3^4<2^8$ propagate the
price bound to every $k\geq10$; also $3^{10k}>2^{8k}$ proves the
window inequality. These are finite integers, not a purported divergent source.

All elementary identities have native-five analogues with 3 replaced
by 5. Signed-three cycles satisfy the map-free identities too. Neither
control is contradicted because the consumer requires unbounded positive
states and the supplier has not been proved.
