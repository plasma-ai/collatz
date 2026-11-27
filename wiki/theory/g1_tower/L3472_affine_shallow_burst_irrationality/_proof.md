---
name: theory/g1_tower/L3472_affine_shallow_burst_irrationality/_proof
desc: A fixed shallow-run filter gives two partial-theta components whose simultaneous Gaussian remainder has a positive quadratic precision surplus.
tags: []
sources: []
created: 2026-10-27T21:30:00Z
updated: 2026-10-27T22:46:29Z
---

# theory/g1_tower/L3472_affine_shallow_burst_irrationality/_proof

***

## The source of the complete tape

Write $d_b^*=Ab+D$ for a deep run and $m_b=Bb+C$ for its following
number of shallow runs. The superscript distinguishes deep runs from
the enumeration $d_j$ of all runs in the statement. Each even gap is
one. Let $x=2/3$ and define the reset series

$$
 \Phi(X)=\sum_{j\ge0}2^jX^{S_{j+1}-D}.
$$

Since $T_j=S_{j+1}-D+j$, its dyadic value is
$\Phi_2(x)=-3^D\rho$. At the coefficient following deep run $b$, the
exponent and coefficient clock are

$$
 E_b=\frac{(A+2B)b(b-1)}2+(A+D+2C)b,
 \qquad J_b=\frac{Bb(b-1)}2+(C+1)b.
$$

Its whole shallow block contributes
$2^{J_b}X^{E_b}\sum_{r=0}^{m_b}2^rX^{2r}$. Consequently the fixed
filter gives the formal identity

$$
 (1-2X^2)\Phi(X)
 =\sum_{b\ge0}2^{J_b}X^{E_b}
       (1-2^{m_b+1}X^{2m_b+2}).                         \tag{1}
$$

This includes every shallow coefficient. Except possibly the initial
run, all run depths are at least two. Successive positive evaluated
source terms therefore have ratio at most $2x^2=8/9$. The real reset
source converges. Its dyadic convergence follows from increasing
$T_j$.

Put

$$
 \begin{aligned}
 \alpha&=A+3B=5B+1,& \beta&=A+2B=4B+1,\qquad
 u=A+D+3C+1,\\
 q&=\frac{2^\alpha}{3^\beta},&
 z_1&=\frac{2^u}{3^{A+D+2C}},\\
 z_2&=z_1\frac{2^{3B}}{3^{2B}},&
 c&=(8/9)^{C+1},\qquad
 f_q(z)=\sum_{k\ge0}q^{k(k-1)/2}z^k.
 \end{aligned}
$$

Here $0<q<1$ and $v_2(q)=\alpha>0$, so both partial-theta series
converge over the reals and over $\mathbb Q_2$. Equation (1) at $x$
becomes

$$
 H:=f_q(z_1)-c f_q(z_2)
    =\Phi(x)/9=-3^{D-2}\rho.                            \tag{2}
$$

Each equality is taken separately in its convergent place. The real
and dyadic values of an infinite series are not identified with one
another. We prove that the dyadic value $H_2$ is irrational.

## Simultaneous finite cancellation

For $n\ge1$ set $m=4n$ and expand

$$
 F_n(t)=\prod_{h=m}^{m+n-1}(1-z_1q^h t)(1-z_2q^h t)
       =\sum_{j=0}^{2n}a_jt^j.
$$

In an auxiliary variable $Y$, define

$$
 Q_n(Y)=\sum_{j=0}^{2n}a_jq^{-j(j+1)/2}Y^j,\qquad
 H(Y)=f_q(z_1Y)-c f_q(z_2Y).
$$

Let $P_n$ be the truncation of $Q_nH$ to degrees less than $m$.
For $i\in\{1,2\}$ and $k\ge2n$, division of each convolution term
by $q^{k(k-1)/2}z_i^k$ gives

$$
 \begin{aligned}
 [Y^k](Q_nf_q(z_iY))
 &=q^{k(k-1)/2}z_i^k F_n(q^{-k}/z_i)\\
 &=q^{k(k-1)/2}z_i^k
   \prod_{h=m}^{m+n-1}(1-q^{h-k})
          (1-(z_{3-i}/z_i)q^{h-k}).                    \tag{3}
 \end{aligned}
$$

For $m\le k<m+n$, the factor with $h=k$ vanishes. Thus
$Q_nH-P_n$ starts in degree $5n$.

## The exact nonzero dyadic error

Set $u_1=u$, $u_2=u+3B$ and $\eta=3B$. Since $0<\eta<\alpha$,
both $q^{h-k}$ and $(z_{3-i}/z_i)q^{h-k}$ have strictly negative
dyadic valuation when $k\ge5n$ and $m\le h<m+n$. Formula (3)
therefore has valuation

$$
 e_i(k)=\alpha\left(\frac{k(k-1)}2-2nk+2nm+n(n-1)\right)
         +u_i k+n(u_{3-i}-u_i).                       \tag{4}
$$

After multiplication of the second component by $c$, its valuation
minus the first is

$$
 \eta(k-2n)+3(C+1)>0.                                 \tag{5}
$$

There is no cancellation between the two components. Moreover,
$e_1(k+1)-e_1(k)=\alpha(k-2n)+u>0$ for $k\ge5n$.
The first term is the unique least-valuation term of the convergent
remainder at $Y=1$. Hence

$$
 v_2\bigl(Q_n(1)H_2-P_n(1)\bigr)
 =\mathcal E_n
 :=\frac\alpha2(23n^2-7n)+(5u+3B)n.                  \tag{6}
$$

In particular this error is nonzero for every $n$. Its nonvanishing
is proved at the compatible dyadic bank, rather than inferred from
nonzero polynomial coefficients.

## Complete odd denominators and ordinary height

Regard each coefficient of $Q_n$ as a polynomial in $q,z_1,z_2$.
Its monomials have total $z$-degree $j$. Their $q$-exponents are
nonnegative: selecting $j$ factors gives exponent at least
$4nj-j(j+1)/2\ge0$. The largest exponent at degree $j$ is

$$
 D_Q(j)=j(5n-1)-\left\lfloor\frac{(j-1)^2}{4}\right\rfloor
                    -\frac{j(j+1)}2,                 \tag{7}
$$

where the floor is zero for $j=0$. This selects the largest $j$
members of the multiset in which each $h=4n,\ldots,5n-1$ appears
twice.

A contribution to $P_n$ at degree $k<4n$ and index
$j\le\min(k,2n)$ has largest $q$-exponent

$$
 D_Q(j)+\frac{(k-j)(k-j-1)}2.
$$

Its increase from $j$ to $j+1$ is
$5n-1-k-\lfloor j/2\rfloor>0$ in the allowed range.
For $k<2n$ the maximum $D_Q(k)$ increases with $k$; for $k\ge2n$
the maximum is $D_Q(2n)+(k-2n)(k-2n-1)/2$, which is nondecreasing.
Both $P_n$ and $Q_n$ are therefore bounded by

$$
 D_q=9n^2-5n+1                                       \tag{8}
$$

in $q$-degree. Their total $z$-degree is at most $4n-1$; the second
component of $P_n$ also has the factor $c$.
Let $v=A+D+2C+2B$ and $w=2C+2$. The odd integer $3^{\mathcal J_n}$,
with

$$
 \mathcal J_n=\beta(9n^2-5n+1)+v(4n-1)+w,             \tag{9}
$$

clears every coefficient, hence both evaluations, completely.
This bound includes both component denominators and the filter factor.
Removing additional full coefficient content could only help and is
not needed for the argument.

All monomial $q$-exponents of $Q_n$ are nonnegative. Since $0<q<1$,
the sum of its coefficient absolute values is at most

$$
 K^n,\qquad K=(1+z_1)(1+z_2).
$$

The absolute convolution bound gives

$$
 |Q_n(1)|\le K^n,\qquad |P_n(1)|\le C_H K^n,
 \quad C_H=f_q(z_1)_{\mathbb R}+c f_q(z_2)_{\mathbb R}<\infty.
                                                               \tag{10}
$$

These real values are used only as ordinary upper bounds.

## Irrationality and the original integer

Suppose $H_2=a/b$ with fixed integers $a,b$ and $b>0$. Then

$$
 N_n=3^{\mathcal J_n}(aQ_n(1)-bP_n(1))
$$

is an integer. By (6) it is nonzero and has valuation
$\mathcal E_n+v_2(b)$. By (10),

$$
 2^{\mathcal E_n+v_2(b)}\le |N_n|
 \le 3^{\mathcal J_n}(|a|+bC_H)K^n.                  \tag{11}
$$

The quadratic coefficient of
$\mathcal E_n-\mathcal J_n\log_2 3-n\log_2K$ is

$$
 \Delta(B)=\frac{23}{2}(5B+1)-9(4B+1)\log_2 3.       \tag{12}
$$

At $B=7$, positivity is exactly $2^{46}>3^{29}$.
The increase $\Delta(B+1)-\Delta(B)$ is positive because
$2^{115}>3^{72}$. Both are strict integer inequalities, so
$\Delta(B)>0$ for every $B\ge7$. Thus (11) is impossible for large
$n$. Equations (2) and (11) prove irrationality of $\rho$.

For a finite reset prefix the elementary identity

$$
 2^{g_j+d_{j+1}}m_{j+1}=3^{d_j}m_j+2^{g_j}-1
$$

composes to $m_s=(3^{S_s}M+E_s)/2^{T_s}$ with an integer $E_s$.
A rational original $M$ would make $m_s$ rational. Applying the
proved irrationality at any eventual tail of the stated form excludes
that possibility. The prefix is fixed; this is not a change of bank
as the certificate order grows.

## Positional H1 and controls

Let $c_b$ and $e_b=c_b+d_b^*$ be the deep start and exit times.
The gap to the next deep start is $G_b=1+3m_b$. Its clearance is

$$
 Q_b=3d_{b+1}^*-2G_b
     =3b+3A+3D-6C-2\longrightarrow\infty.             \tag{13}
$$

The difference between successive deep-start scores
$3d_b^*-2c_b$ is $3A-2(A+3B)b-2D-6C-2$, eventually negative.
These scores tend to minus infinity. Every depth-two run or even
point between deep runs is eventually dominated by the next deep
start, since $Q_b>6$. Within a deep run the discounted score drops
by five each step. A pd point with remaining depth $r$ must beat the
next deep start, giving $3r\ge Q_b-2r$, hence $r\ge Q_b/5$.
Deep starts themselves are eventually pd. Therefore the maximum is
attained, pd times recur, and all late pd depths tend to infinity.
Meanwhile $m_b=Bb+C$ tends to infinity.

The deep-time proportion is $(2B+1)/(5B+1)$, tending to $2/5$ as
$B$ grows. This proportion is a property of the specified tapes,
not an inference about arbitrary H1.

The integer step in (11) concerns one fixed rational bank. Changing
finite positive realizers cannot supply it. Constant-bank cycles are
outside the growing-block hypotheses; their own geometric source is
annihilated to a constant and stays on its bank line. Replacing the
multiplier three by five changes the quadratic coefficient to
$(23/2)(5B+1)-9(4B+1)\log_2 5<0$, so this certificate gives no
corresponding five-map exclusion. The fixed control
$\Delta(s)=9(s-7)/4096$ is unaffected.
