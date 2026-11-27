---
name: theory/g1_tower/L3473_binary_burst_nonvanishing_coset/_proof
desc: Row normalization gives disjoint parity pivots, and an odd final coordinate is the unique least-valuation term throughout the infinite remainder.
tags: []
sources: []
created: 2026-10-27T22:25:00Z
updated: 2026-10-27T22:46:29Z
---

# theory/g1_tower/L3473_binary_burst_nonvanishing_coset/_proof

***

## Complete source and one bank

Let $\delta_b\in\{0,1\}$ and $D_b=\sum_{i<b}\delta_i$.
The deep depth is $15b+3$ and the following shallow block has
$7b+\delta_b$ depth-two runs. Every even gap is one. Enumerate
all odd runs by $d_j$, with $d_0=3$, and set

$$
 S_{j+1}=S_j+d_j,\qquad T_{j+1}=T_j+1+d_{j+1},
 \qquad S_0=T_0=0.
$$

The compatible bank and reset source are

$$
 \rho=-\sum_{j\ge0}\frac{2^{T_j}}{3^{S_{j+1}}}
 \quad\hbox{in }\mathbb Q_2,
 \qquad \Phi(X)=\sum_{j\ge0}2^j X^{S_{j+1}-3}.
$$

The identity $T_j=S_{j+1}-3+j$ gives
$\Phi_2(2/3)=-27\rho$. At the first coefficient of block $b$,
the source exponent and coefficient clock are

$$
 E_b=29\binom b2+18b+2D_b,
 \qquad J_b=7\binom b2+b+D_b.
$$

Cancelling the finite geometric shallow block gives

$$
 (1-2X^2)\Phi(X)
 =\sum_{b\ge0}2^{J_b}X^{E_b}
       (1-2^{7b+\delta_b+1}X^{2(7b+\delta_b+1)}).       \tag{1}
$$

At $X=2/3$, (1) is the series $H(1)=\sum h_b$ of the
statement. Thus $H_2(1)=-3\rho$. Both places converge: the
successive evaluated reset coefficients have ratio at most $8/9$
over the reals, and their dyadic valuations increase. In particular
the real source value is not identified with the dyadic bank.

Since $v_2(U)=3$ and $7b+\delta_b+1\ge1$,

$$
 v_2(h_b)=36\binom b2+19b+3D_b.                       \tag{2}
$$

## The integer contact kernel

Fix $n\ge1$, $m=4n$, and use $w_j,s_j$ from the statement.
Every $s_j$ is nonnegative: $s_j\ge j(4n-(j+1)/2)\ge0$
for $0\le j\le2n$. All coefficients involved therefore have
denominators that are powers of three.

For row $r$, write $k=m+r$. Its entry $C_{rj}=w_jh_{k-j}$ has
valuation

$$
 36\left(\binom k2-rj+\left\lfloor\frac{(j-1)^2}{4}\right\rfloor\right)
 +19k+21\left\lfloor\frac j2\right\rfloor+3D_{k-j}.    \tag{3}
$$

Let $\mu_r$ be the valuation of entry $j=2r+1$:

$$
 \mu_r=36\left(\binom k2-r^2-r\right)
            +19k+21r+3D_{4n-r-1}.                    \tag{4}
$$

Divide the row by $2^{\mu_r}$, and clear its odd denominators.
The resulting integer row reduces modulo two to

$$
 e_{2r+1}+(1-\delta_{4n-r-1})e_{2r}.                  \tag{5}
$$

Here $e_j$ denotes a coordinate row. To verify every entry of (5),
put $a=l-r$. At an odd index $j=2l+1$, the valuation difference
from (4) is

$$
 36a^2+21a+3(D_{4n-r-1-2a}-D_{4n-r-1}).              \tag{6}
$$

It is zero for $a=0$. For $a>0$ it is at least
$36a^2+15a>0$, and for $a<0$ it is at least
$36a^2+21a>0$. At an even index $j=2l$, the difference is

$$
 36(a^2-a)+21a
       +3(D_{4n-r-2a}-D_{4n-r-1}).                    \tag{7}
$$

For $a=0$ this is $3\delta_{4n-r-1}$; for $a=1$ it is at
least $18$. For $a\le-1$ it is at least $36a^2-15a>0$,
and for $a\ge2$ at least $36a^2-21a+3>0$. These bounds use
only that every increment of $D$ lies in $\{0,1\}$.

The odd columns $1,3,\ldots,2n-1$ of the normalized matrix
are the identity modulo two. Their square minor is consequently
odd and nonzero. The contact matrix has rank $n$, so its integer
kernel has rank $n+1$.

Set all free even coordinates except $t_{2n}$ to zero, and set
$t_{2n}$ equal to this odd determinant. Cramer's rule then gives
integer odd coordinates satisfying all contact equations. This
proves that the class $t_{2n}\equiv1\pmod2$ is nonempty. It
gives no useful small-height bound on that Cramer vector.

## Exact nonvanishing in the parity class

Let $t$ be any integer contact vector with $t_{2n}$ odd.
Set $Q(Y)=\sum w_jt_jY^j$ and truncate $QH$ below $m$ to
obtain $P$. Contact gives $QH-P=O(Y^{5n})$.

For every $k=5n+u$, $u\ge0$, the term with $j=2n$ is the
unique least-valuation term of $[Y^k]QH$. Indeed, compare the
unweighted entries $w_jh_{k-j}$ with $w_{2n}h_{k-2n}$.
For $j=2(n-a)$, $a\ge1$, their valuation difference is at least

$$
 36a^2+(72u+15)a>0.                                 \tag{8}
$$

For $j=2(n-b)+1$, $b\ge1$, it is at least

$$
 36\bigl(b^2+u(2b-1)\bigr)-21b>0.                  \tag{9}
$$

The omitted $D$ differences are nonnegative in both cases.
Multiplying the other terms by integer $t_j$ cannot decrease their
valuation. Multiplying the final term by odd $t_{2n}$ preserves its
valuation. Thus

$$
 v_2([Y^k]QH)
 =36\left(7n^2-2n+\binom{k-2n}{2}\right)
       +19k+21n+3D_{k-2n}.                           \tag{10}
$$

The successive difference in (10) is
$36(k-2n)+19+3\delta_{k-2n}>0$. The first surviving coefficient
is therefore the unique least-valuation term of the entire convergent
remainder at $Y=1$. Substitution of $k=5n$ gives exactly

$$
 v_2(Q(1)H_2(1)-P(1))
     =414n^2-10n+3D_{3n}.                            \tag{11}
$$

In particular it cannot vanish at any compatible bank. This statement
does not require a rationality assumption about that bank.

## What an ordinary cost estimate would buy

Choose an odd $c_n$, a power of three, clearing all coefficients
of $P,Q$, and set

$$
 C_n=c_n\left(\sum_k|P_k|+\sum_j|Q_j|\right),
 \qquad \mathcal E_n=414n^2-10n+3D_{3n}.              \tag{12}
$$

If $H_2(1)=a/b$ for fixed integers $a,b$, $b>0$, then
$c_n(aQ(1)-bP(1))$ is a nonzero integer with valuation
$\mathcal E_n+v_2(b)$ and ordinary absolute value at most
$(|a|+|b|)C_n$. Thus an unbounded surplus
$\mathcal E_n-\log_2 C_n$ along such rows would prove irrationality.
Dividing out the full common coefficient content replaces the surplus
by $\mathcal E_n-\log_2 C_n+\log_2\operatorname{odd}(g_n)$.
The dyadic part of the content cancels from this expression. Additional
evaluation content may help, but is not presumed.

No such uniform estimate is proved here. The Cramer existence argument,
rank, and a product of successive minima do not establish it.

There is a useful exact coefficient denominator bound. For the present
integer $t_j$, one may take

$$
 J_n=261n^2-31n-1+2D_{2n},\qquad c_n=3^{J_n}.        \tag{13}
$$

Indeed, the three-denominator exponent of $w_jh_{k-j}$ is

$$
 29\left(\binom k2+(m-k)j+\left\lfloor\frac{(j-1)^2}{4}\right\rfloor\right)
 +32k-14j+14\left\lfloor\frac j2\right\rfloor
 +2D_{k-j+1}+2.                                     \tag{14}
$$

For fixed $k<m$, it increases with $j\le\min(k,2n)$:
the increment is at least $29-14-2=13$. The maxima then increase
with $k$, reaching $k=4n-1,j=2n$, which gives (13).
The coefficients of $Q$ alone have smaller denominators.

Also $H_{\mathbb R}(1)<1/4$ uniformly in $\delta$: its constant
term is at most $17/81$, and its remaining terms sum to at most
$z/(1-z)<1/99$, since $z<1/100$ and $q,U<1$. Hence

$$
 C_n\le\frac54\,3^{J_n}\sum_j|w_jt_j|.              \tag{15}
$$

The contact kernel depends only on the $3n$ bits with indices
$2n,\ldots,5n-1$. Changing the earlier bits multiplies every
contact entry by the common factor $U^{D_{2n}}$. For a fixed tail
word put $r=\sum_{b=2n}^{3n-1}\delta_b$. If the same $Q$ is used
for every earlier prefix, (11), (13) and (15) give the lower bound

$$
 \frac{2^{\mathcal E_n}}{C_n}
 \ge
 \frac{2^{414n^2-10n+3r+6n}}
 {(5/4)3^{261n^2-27n-1}\sum_j|w_jt_j|}.              \tag{16}
$$

The worst earlier prefix has $D_{2n}=2n$, because its multiplicative
factor in this ratio is $(8/9)^{D_{2n}}$. Formula (16) permits an
exhaustive finite test using $2^{3n}$ kernels. It is not an all-order
bound on their specified parity class.

## H1, finite prefixes and controls

The gap from deep exit $b$ to the next deep start is
$G_b=1+21b+3\delta_b$. Its clearance is

$$
 3(15(b+1)+3)-2G_b=3b+52-6\delta_b\longrightarrow\infty.
$$

Successive deep-start discounted scores differ by
$37-72b-6\delta_b$, eventually negative, and tend to minus
infinity. Late deep starts are present dominated. The intervening
shallow points have depth at most two and are dominated by the next
deep start, whose clearance exceeds six. A present-dominated point
inside deep run $b$ with remaining depth $r$ must satisfy
$5r\ge3b+52-6\delta_b$. This proves positional H1 and recurrence
of deep checkpoints.

The integer consumer concerns one original bank. A fixed prefix
transports it by $m_s=(3^S M+E)/2^T$ with integers $S,T,E$;
rationality at the original bank would imply rationality at this
tail. Changing finite positive realizers supplies no such premise.

Constant-bank cycles are outside these growing-depth hypotheses. Their
own geometric source filters still give constant values and captured
bank polynomials. The local valuation argument also works after
replacing three by five, but then the ordinary denominator price is
larger; no cost estimate or cycle exclusion follows. The fixed control
$\Delta(s)=9(s-7)/4096$ is unchanged.
