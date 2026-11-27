---
name: theory/g1_tower/L3181_weighted_carry_ceiling/_proof
desc: Positive carries dominate earlier normalized orbit values, and distinct positive integer states bound the accumulated even-step product.
tags: []
sources: []
created: 2026-10-26T12:16:26Z
updated: 2026-10-26T12:16:26Z
---

# theory/g1_tower/L3181_weighted_carry_ceiling/_proof

***

In coordinates $y=x+1$, odd steps act by $y\mapsto3y/2$ and
even steps by $y\mapsto(y+1)/2$. Set

$$
W_j=2^{E_j}y_{t_j}/2.
$$

Composing the steps up to $t_j$ gives

$$
2^{t_j}y_{t_j}=3^j\bigl(Y+f_{\le j}(2/3)\bigr),\qquad
2W_j=3W_{j-1}+c_j\quad(j\ge1).
$$

The initial relation is $2W_0=Y+c_0$. Since $c_j\ge0$,
$W_{n-i}\le(2/3)^iW_n$. Expanding the convolution defining $B$ gives

$$
\Lambda_P(Y)=2^{n+1}\sum_{i=0}^n p_iW_{n-i}.
$$

All denominators have been cleared, so this is an integer. Therefore

$$
|\Lambda_P(Y)|
\le 2^{n+1}W_n\sum_i|p_i|(2/3)^i
=D_n(P)\bigl(Y+f_{\le n}(2/3)\bigr).
$$

In the real affine orbit each even step contributes the positive factor
$1+1/y_s$ relative to its linear multiplier. Consequently

$$
Y+f_{\le n}(2/3)
=Y\prod_{\substack{s<t_n\\s\text{ even step}}}(1+1/y_s).
$$

The factors use distinct integers $y_s\ge2$. If there are $m$ factors,
sorting them bounds their product by
$\prod_{j=2}^{m+1}(1+1/j)=(m+2)/2\le m+1\le t_n+1$.
This proves the first bound. Also $y_{t_n}\ge2$, and the prefix identity
gives $2^{t_n+1}\le3^nY(t_n+1)$.

For integer $t\ge1$, $\log_2(t+1)\le(t+1)/2$. Taking logarithms
of the last inequality gives $t_n+1\le2n\log_2 3+2\log_2Y$;
the case $t_n=0$ is harmless. Thus for fixed $Y$ one has
$t_n+1\le C_Y(n+1)$. If $\Lambda\ne0$ and $v_2(\Lambda)=\nu$,
integer divisibility gives $2^\nu\le|\Lambda|$. Combining these
inequalities proves the remaining conclusions.

## Exactness and coefficient content

For a fixed formal word with infinitely many odd steps, a compatible
two-adic initial value satisfies $Y+f(2/3)=0$. If $Pf-B$ starts in
degree $N>n$, then
$\Lambda_P(Y)=-3^n(Pf-B)(2/3)$. Every omitted coefficient is integral,
so terms of degree at least $b$ vanish modulo $2^b$.

For any finite integer basis of a kernel of such polynomials, compute
its evaluations modulo $2^b$. If the gcd of those residues and $2^b$
has valuation $\nu<b$, this is the exact minimum valuation on the
kernel. The functional $\Lambda_P/2^\nu\bmod2$ is nonzero. An odd
value certifies nonvanishing for every integer realizing that prefix.
If all residues vanish, no finite exactness assertion follows.

Writing the cleared affine pair as $(\alpha,\beta)$ in $Y$, put
$g=\gcd(\alpha,\beta)=2^a g_{\rm odd}$. Dividing the form by $g$
and its bound by $g$ improves the right side of the integer lower bound
to $2^\nu g_{\rm odd}/D_n(P)$. The two-part cancels. This is useful
only when the complete projected gcd, rather than the polynomial gcd,
has actually been calculated.

## Controls and integrality

Distinct states follow for a divergent orbit; no density hypothesis is
being substituted for them. All certificates evaluate at the same
original positive integer $Y=M+1$.

For $3x-1$, the recurrence has $-c_j$, so its domination inequality is
unavailable. For $5x+1$ the same positive-carry argument uses
$D_n=\sum_i|p_i|2^i5^{n-i}$ and $y=3x+1$. The coefficient supplier
must be re-established with these weights. On the actual cycles the
nonzero finite valuation bit can fail. This theorem supplies no such
bit or short vector merely from rank or a determinant.
