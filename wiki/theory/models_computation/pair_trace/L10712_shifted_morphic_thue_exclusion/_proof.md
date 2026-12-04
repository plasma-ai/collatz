---
name: theory/models_computation/pair_trace/L10712_shifted_morphic_thue_exclusion/_proof
desc: "Integral dyadic inverse columns, signed nonvanishing and a paid shift prove the restricted exclusion."
tags: []
sources: []
created: 2026-10-29T04:08:12Z
updated: 2026-10-29T04:08:12Z
---

# theory/models_computation/pair_trace/L10712_shifted_morphic_thue_exclusion/_proof

***

## Integer inverse columns

Let $t_i=(-1)^{\operatorname{popcount}(i)}$ and, for $s=2^n$, let
$T_s=(t_{i+j})_{0\leq i,j<s}$. Let $R_s$ have columns
$e_1,e_2,\ldots,e_{s-1},-e_0$. Then $R_s^s=-I$ and
$T_sR_s=(t_{i+j+1})$: the last column uses $t_{i+s}=-t_i$ for $i<s$.
Putting even indices first gives

$$
T_{2s}=\begin{pmatrix}T_s&-T_s\\-T_s&T_sR_s\end{pmatrix}.
$$

Thus all $T_s$ are invertible, by induction from $T_1=(1)$ and the
invertibility of $R_s-I$. Define $u_s=T_s^{-1}{\bf1}$. If $u=u_s$, then

$$
w=2(R_s-I)^{-1}u=-\sum_{j=0}^{s-1}R_s^ju,
\qquad u_{2s}(2j)=u(j)+w(j),\quad u_{2s}(2j+1)=w(j).
\tag{1}
$$

Both block equations verify this formula. In particular all $u_s$ are
integer vectors and

$$
\|u_{2s}\|_1\leq(2s+1)\|u_s\|_1,\qquad
\|u_{2^n}\|_1\leq3^n2^{n(n-1)/2}=\exp(O((\log s)^2)).
\tag{2}
$$

## A small carry-kernel row

Put $C_i=c_{\tau_i}$, $\alpha=c_0+c_1>0$, $\beta=c_0-c_1\ne0$,
$\sigma_s=\sum_j u_s(j)$, $d_s=\beta+\alpha\sigma_s$, and

$$
U_s(X)=\sum_{j<s}u_s(j)X^j,\qquad
f_s(X)=d_s(1+X^s)-2\alpha U_s(X).
\tag{3}
$$

The first $s$ columns of the $s$ by $(s+1)$ carry matrix are
$H_s=(\alpha J+\beta T_s)/2$; its last column is
$(\alpha{\bf1}-\beta T_se_0)/2$. Direct substitution gives

$$
H_s(d_se_0-2\alpha u_s)+d_s(\alpha{\bf1}-\beta T_se_0)/2=0.
\tag{4}
$$

Since $|\beta|<\alpha$ and $\sigma_s$ is integral, $d_s\ne0$.
The rank-one determinant identity also makes $H_s$ invertible:
its determinant relative to $(\beta/2)T_s$ is
$1+(\alpha/\beta)\sigma_s=d_s/\beta$.
Consequently the coefficient vector of $f_s$, after division by its whole
coefficient gcd, is the primitive signed cofactor row. Before or after
this division its norm is bounded by

$$
\|f_s\|_1\leq2|\beta|+4\alpha\|u_s\|_1.
\tag{5}
$$

No estimate for the unnormalized determinants is required.

## Sign of the endpoint evaluation

For $s=2\cdot4^r$, the vector $u_s$ has initial entry zero; its other entries
are nonzero, all have a common sign $\varepsilon_s$, and satisfy
$u_s(j)=u_s(s-j)$ for $1\leq j<s$. Moreover
$L_s=|\sigma_s|=\|u_s\|_1\longrightarrow\infty$.
Here is a proof of these sign assertions. The base is $u_2=(0,-1)$.
For any input $u$, (1) has the coordinate form

$$
w(j)=\sigma-2\sum_{l=0}^j u(l).
\tag{6}
$$

Change the overall sign of a one-signed palindromic input so it is positive,
with initial zero and sum $L$. Its next vector $v=u_{2s}$ decreases from
$v(0)=L$, satisfies $v(2s-j)=-v(j)$ for $j\geq1$, and has sum $L$.
These properties follow by subtracting adjacent coordinates in (6): the
successive differences are $-u(j)$ and $-u(j+1)$.
Its partial sums $P_j=\sum_{l\leq j}v(l)$ satisfy $P_j\geq L$:
the nonnegative half first increases the sum, and the antisymmetric half
removes exactly the same entries in reverse order. Also
$P_{2s-1-j}=P_j$.

Apply (6) once more. The initial even coordinate is zero. Every odd
coordinate is $L-2P_j\leq-L$. For an even coordinate with $j\geq1$,
if $v(j)\geq0$ use $L-2P_{j-1}-v(j)\leq-L$; if $v(j)\leq0$ use
$L-2P_j+v(j)\leq-L$. The displayed symmetry of $v$ and $P$ gives
palindromicity of this second lift. Thus its sign reverses and
$L_{4s}\geq(4s-1)L_s$. This proves all assertions inductively.

For $A=P/Q>1$, pairing palindromic coordinates, or maximizing the convex
function $A^j+A^{s-j}$ on $1\leq j\leq s-1$, gives

$$
2\varepsilon_s U_s(A)\leq L_s(A+A^{s-1}).
$$

Write $\eta_s=1-(A+A^{s-1})/(1+A^s)$. Then
$\eta_s\to1-A^{-1}>0$, and

$$
\varepsilon_sf_s(A)\geq(1+A^s)(\alpha L_s\eta_s-|\beta|).
\tag{7}
$$

## Every fixed shift, with its source retained

Suppose that the stated shifted infinite history exists, with $x_0=m>0$.
For the unshifted prescribed carries define

$$
B_0=0,\quad B_{j+1}=PB_j+Q^jC_j,\quad
D=P^q,\quad Y_0=Q^qm-B_q,\quad
Y_j=(P^jY_0+DB_j)/Q^j.
\tag{8}
$$

For $j\leq q$, the identity
$B_q=P^{q-j}B_j+Q^j\sum_{i=j}^{q-1}P^{q-1-i}Q^{i-j}C_i$
proves integrality of $Y_j$. For $j\geq q$ it is $D x_{j-q}$.
Hence all $Y_j$ are integers and $QY_{j+1}=PY_j+DC_j$.
The virtual values before $q$ need not be positive or have native guards.
They are algebraic expressions in this one actual source, not substitute
2-adic or changing residue-class sources.

Let $S=\max(c_0,c_1)/(P-Q)$. The convergent real interpolation is

$$
Z_Y=Y_0+D\sum_{i\geq0}\frac{C_i}{QA^{i+1}}
=Q^q\left(m+\sum_{r\geq0}\frac{C_{q+r}}{QA^{r+1}}\right)>0,
\qquad Y_j=A^jZ_Y-e_j,\quad 0<e_j\leq DS.
\tag{9}
$$

Furthermore $|Y_j|\leq A^jK$, where
$K=Q^qm+B_q+P^qS$ is fixed. For the raw coefficient row in (3), define
$V_i=\sum_{j=0}^s f_s(j)Y_{i+j}$. Equation (4) yields
$QV_{i+1}=PV_i$ for $0\leq i<s$. Integrality and coprimality give
$Q^s\mid V_0$. By (5), (7) and (9),

$$
\varepsilon_sV_0\geq
 Z_Y(1+A^s)(\alpha L_s\eta_s-|\beta|)
 -DS(2|\beta|+4\alpha L_s)>0
\tag{10}
$$

for all sufficiently large $s=2\cdot4^r$. Exponential growth of $A^s$
and $\eta_s\to1-A^{-1}>0$ justify the last inequality. Thus

$$
Q^s\leq |V_0|\leq KA^s\|f_s\|_1,\qquad
K\geq\frac{(Q^2/P)^s}{\|f_s\|_1}\longrightarrow\infty,
\tag{11}
$$

contradicting fixed $K$. Complementation just exchanges $c_0,c_1$.
A primitive row is also permissible, but its divisibility must be proved
again from its integral recurrence, not divided out of a prior congruence.

To make every source price explicit, set
$U_f=\sum_j f_jP^jQ^{s-j}$ and $V_f=\sum_j f_jB_jQ^{s-j}$.
Then

$$
Q^qU_fm+(DV_f-B_qU_f)=Q^sV_0.
\tag{12}
$$

The content is the gcd of both coefficients on the left. If an actual
prefix gives $m=(P_0m_0+C_0)/Q_0$, the original pair is
$(Q^qU_fP_0,\ Q^qU_fC_0+Q_0(DV_f-B_qU_f))$ and its value is
$Q_0Q^sV_0$. No prefix multiplier or content is discarded.

## Arbitrary two-word native morphisms

Let $u,v$ be any fixed nonempty binary words. After deleting finitely many
actual steps, a suffix of their Thue concatenation starts at an even symbol
index. Since $\tau_{2n}=\tau_n$ and $\tau_{2n+1}=1-\tau_n$, grouping pairs
makes a fixed shifted Thue sequence of the two words $U=uv$ and $V=vu$.
If $F_w(x)=(P_wx+C_w)/Q_w$, their common multipliers and carries are

$$
P=P_uP_v,\quad Q=Q_uQ_v,\quad
C_U=P_vC_u+Q_uC_v,\quad C_V=P_uC_v+Q_vC_u.
$$

For shortcut Collatz, $P=3^o$, $Q=2^\ell$ with
$\ell=|u|+|v|>0$ and $0\leq o\leq\ell$. Thus $P\ne Q$ and $Q^2>P$.
If $P<Q$, bounded carries give
$x_n\leq(P/Q)^nm+\max(C_U,C_V)/(Q-P)$; the finitely many intermediate
positions are bounded too, so divergence is impossible.
If $P>Q$, both carries are positive. Distinct carries are excluded by
(11). Equal carries $C$ are excluded directly: iteration gives

$$
Q^n((P-Q)x_n+C)=P^n((P-Q)m+C).
$$

The fixed positive integer $(P-Q)m+C$ would be divisible by every $Q^n$.
This proves the corollary in all cases, including $u=v$.

## Controls and scope

For $3x-1$, pairing `110` and `110110` gives $P=729,Q=512,C=-1085$;
$5$ is fixed at each paired block and $(P-Q)5+C=0$.
The actual cycle $5,7,10$ therefore defeats the positive-carry argument.
For $5x+1$, take $u=1^{18},v=10$: $P=5^{19}$ and $Q=2^{20}$ have
$Q^2<P$. The fair quarter-power factor also exceeds one, since
$((1+5^{1/4})/(2\,2^{1/4}))\geq(5/4)^{1/8}>1$.
No divergent five-map orbit is assumed.
Translated all-odd sources $2^H-1$ reach $3^H-1$ after $H$ steps and pay
$2^H$ through their initial-source factor. No translation-uniform bound
follows. The proof excludes the specified structured tails; it supplies no
reason for an arbitrary divergent ordinary-integer history to have one.
