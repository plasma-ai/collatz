---
name: theory/g1_tower/L3978_dyadic_defect_source_irrationality/_proof
desc: A mixed moment expansion pays the earlier prefix, exact Taylor coefficients handle the later defect, and cyclotomic content makes the cubic gain positive.
tags: []
sources: []
created: 2026-10-28T21:03:33Z
updated: 2026-10-28T21:03:33Z
---

# theory/g1_tower/L3978_dyadic_defect_source_irrationality/_proof

Use $r,q,z_u,c_u,F,C,\xi$ and $H_p(c)$ from L3976's proof.
Thus $r=2/3$, $q=2^{10}/3^8$,
$f_i=r^{E_i}q^{\binom i2}(c_0z_0^i+c_1z_1^i)$,
$h_k=\sum_{i<k}f_i$, and the complete prefix 1110 gives
$\xi=-(35+CF)/27$, with $C=16r^7$.

Take $N=2^a$, $a\ge1$, and put

$$
t=2N-1,\quad m=4N,\quad E=a+2,\quad c\in\{2N,2N+1\}.
$$

The last earlier defect is at $2N$, and the next is at $m$.
Forcing is $g_k=r^E(c_0z_0^k+c_1z_1^k)$ for
$2N\le k<m$. All head indices satisfy $c+i+j\le4N-1$.
Let $F_0$ retain the complete past through $2N$ and have no later
defects. Then $v_2(F-F_0)=E+A_m$, where $A_m=5m^2+33m$.

## Every source Taylor coefficient

Put

$$
D_{N,c}(X)=\det\bigl(q^{-\binom{c+i+j}2}(X-h_{c+i+j})\bigr)_{i,j<N}.
$$

Write $D_{N,c}(F_0+\delta)=\sum_{j=0}^N B_j\delta^j$.
For $p=N-j$ the exact valuation is

$$
v_2(B_j)=pE+H_p(c)
       -10\sum_{i=p}^{N-1}\binom{c+2i}2.                 \tag{1}
$$

To prove this, expand by mixed minors of the pure moment matrix
and $S_{ab}=q^{-\binom{c+a+b}2}$. Among $j$-minors of $S$, the
bottom-right minor has uniquely smallest valuation; its diagonal
permutation is uniquely smallest by strict convexity of $\binom k2$.
Every complementary $p$-moment minor has valuation at least
$pE+H_p(c)$. The top-left minor attains that bound, by the unique
least Cauchy--Binet term of L3976. The uniquely optimal pair of
minors therefore proves (1).

Let $\Delta_p(c)=H_p(c)-H_{p-1}(c)$ and

$$
L_p(c)=10\binom{c+2p-2}2+\Delta_p(c),\qquad
E_N(c)=\sum_{i=0}^{N-1}\binom{c+2i}2.
$$

The $L_p(c)$ strictly increase in $p$. By (1), after clearing the
binary denominator the minimum source order, less $NE$, is

$$
\min_{0\le p\le N}
\left[H_p(c)+10\sum_{i=0}^{p-1}\binom{c+2i}2+(N-p)A_m\right]. \tag{2}
$$

This minimum is unique unless $A_m=L_p(c)$ for some $1\le p\le N$.
The two allowed offsets remove all such ties. Indeed
$L_p(c)<L_p(c+1)$ and, for $p\ge2$,

$$
L_p(c)-L_{p-1}(c+1)
=10(c+2p-3)+(t_{p-1}-t_{p-2})+5c+a_{p-2}>0,
$$

where $a_j=38+5j$ and $t_j$ are L3976's moment orders.
Thus $L_{p-1}(c+1)<L_p(c)<L_p(c+1)$; for $p=1$ the
lower endpoint is absent. If $c=2N$ has a tie, $c=2N+1$ has a
unique minimum. Choose that offset when needed. The unique least
Taylor term proves nonvanishing and the exact order (2) for the
actual source with all its future defects.

Uniformly in $0\le p\le N$, writing $u=p/N$, (2) plus $NE$ is

$$
\bigl(80-60u+25u^2+(35/4)u^3\bigr)N^3+O(N^2\log N).
                                                               \tag{3}
$$

The function in (3) has second derivative at least 50 on $[0,1]$.
Its value at $5/6$ minus the square of its derivative there divided
by 100 is $1449437/27648>2621/50$. This proves the convenient
lower bound $(2621/50)N^3-O(N^2\log N)$.

## A coefficient divisor that pays every earlier defect

Now $Q=q^{-1}$ is an indeterminate; all forcing amplitudes and
nodes remain fixed rational numbers. Let

$$
v_k(Q,X)=Q^{\binom k2}X
 -\sum_{n<k}g_n Q^{\binom k2-\binom n2},
$$

with the actual $g_n=r^{E_n}(c_0z_0^n+c_1z_1^n)$.
Extend the clean two-mode forcing to every earlier index to define
a reference $v_k^*$. The entire difference in its earlier history
has the form

$$
v_k(Q,X)=v_k^*(Q,0)+Q^{\binom k2-\binom t2}U(Q,X),
\qquad U\in\mathbb Q[Q,X].                              \tag{4}
$$

There is no omitted earlier deposit: (4) follows by collecting every
forcing difference at $n\le t$ and the original source term.
Write $d_u=r^Ec_u$, $a_u=z_u$. In $v_k^*$, retain the finite
exponential sum with $1\le\ell\le t$:

$$
M_k=-\sum_{u=0}^1\sum_{\ell=1}^t
d_u a_u^{-\ell}Q^{-\binom{\ell+1}2}(a_uQ^\ell)^k.
$$

The remaining terms have order at least
$(t+1)k-\binom{t+2}2$. On $c\le k\le4N-1=2t+1$ this
is at least $\binom k2-\binom t2$, since their difference is
$\binom t2-\binom{k-t-1}2\ge0$. Consequently

$$
v_k=M_k+R_k,\qquad
\operatorname{ord}_Q R_k\ge\binom k2-\binom t2.          \tag{5}
$$

The order of the $j$-th smallest moment node is
$\ell_j=\lfloor j/2\rfloor+1$. Define

$$
J_p(b)=\sum_{j=0}^{p-1}
\left[-\binom{\ell_j+1}2+(b+2(p-1-j))\ell_j\right].
$$

Every $p$-moment minor has the lower order obtained from the first
$p$ node orders and rearrangement of its row and column indices.
Increasing a selected node order cannot lower that bound: all such
orders are at most $t<c$, whereas the coefficient multiplying that
order is at least $c$. Tied node orders can raise a valuation, but
cannot lower it.

Expand the determinant using $j$ rows and columns from $R$ and the
complement from $M$. For $R$, convex rearrangement minimizes the
entry orders at the reversed permutation. The minimizing row and
column sets are the first $j$ indices. Here is an exchange argument:
moving an $R$ index one place to the left lowers its bound by at
least $c$, while moving the complementary moment index right raises
its bound by at most $\lceil p/2\rceil<c$. Repeat this exchange in
both row and column sets. Their first-$j$ minor has lower bound
$j(\binom{c+j-1}2-\binom t2)$, and the remaining moment minor
has lower bound $J_{N-j}(c+2j)$. Therefore, coefficient by coefficient,

$$
Q^{b_{N,c}}\mid D_{N,c}(Q,X),\quad
b_{N,c}=\min_{0\le j\le N}
\left[J_{N-j}(c+2j)
       +j\left(\binom{c+j-1}2-\binom t2\right)\right].  \tag{6}
$$

Only a lower bound is claimed in (6); cancellation between minimum
terms may add more content. With $v=j/N$, its cubic term is

$$
b(v)=(5-7v+15v^2+7v^3)/8.
$$

Since $b''\ge15/4$ on $[0,1]$, evaluation at $1/5$ gives
$b(v)\ge b(1/5)-b'(1/5)^2/(15/2)=4987/9375>5319/10000$.
Thus $b_{N,c}\ge(5319/10000)N^3-O(N^2)$.

## Cyclotomic content and complete integer clearing

L3977 applies on this same clean head, retaining the arbitrary
initial value $v_c$. Let its divisor be $\Psi_N(Q)$, its degree
$\delta_N$, and its odd homogeneous value $\Omega_N$.
Because $Q$ and $\Psi_N$ are coprime, both divisors can be removed.
Put $C_N=N(31(c+2N)+16)$, the sufficient three-denominator exponent
from L3976; $5^N$ clears the five-part. Polynomial division by the
monic $Q^{b_{N,c}}\Psi_N(Q)$ preserves these denominator bounds.
After specializing $Q=3^8/2^{10}$ we obtain the integer polynomial

$$
P_N(X)=\frac{2^{10E_N(c)}3^{C_N-8b_{N,c}}5^N}{\Omega_N}
             D_{N,c}(X)\in\mathbb Z[X].                 \tag{7}
$$

Equivalently clear $2^{10(E_N(c)-b_{N,c}-\delta_N)}$ after
specializing the divided polynomial; this proves (7) even when the
displayed exponent on three is negative. Its degree is $N$. The
highest-$Q$ contribution to the $X^N$ coefficient is the unique
diagonal permutation and is monic. Its cleared leading coefficient
is therefore odd. Full primitive division is allowed and cannot
decrease the precision-minus-height gain.

The real heads lie between zero and 29. The same determinant bound
as in L3976, now divided by $|\Omega_N|$, gives

$$
\log_2\|P_N\|_1
\le \log_2(N!150^N)+[8(E_N(c)-b_{N,c})+C_N]\log_2 3
       -\delta_N\log_2 5537.                            \tag{8}
$$

No real sum is substituted for the two-adic source. Since
$E_N(c)=(14/3)N^3+O(N^2)$, equations (2)--(8),
$\delta_N\ge N^3/576-O(N^2)$,
$\log_2 3<317/200$ (certified by $3^{200}<2^{317}$), and
$\log_2 5537>12$ imply

$$
v_2(P_N(F))-\log_2\|P_N\|_1
\ge\left[\frac{2621}{50}
 -8\frac{317}{200}\left(\frac{14}{3}-\frac{5319}{10000}\right)
 +\frac1{48}\right]N^3-O(N^2\log N)
=\frac{1499}{125000}N^3-O(N^2\log N).                   \tag{9}
$$

All source values are nonzero by the selected Taylor minimum. If
$F=A/B$ were rational, $B^N P_N(A/B)$ would be a nonzero integer.
Its valuation is bounded by its real logarithmic height, giving
$v_2(P_N(F))\le\log_2\|P_N\|_1+O_{A,B}(N)$, contrary to (9).
Thus $F$ and $\xi$ are irrational. Pulling every polynomial through
the fixed complete original prefix costs only $O(N)$ and preserves
the conclusion. No finite realizer is chosen independently of that
one source.

## Controls and remaining scope

The actual seed-seven zero remains $9(s-7)/4096$; the proof does not
assert nonvanishing for arbitrary source forms. The 3x-1 cycle through
five has bounded depth and fails the specified dyadic-defect grammar.
Sign transport alone does not supply that missing hypothesis. Replacing
three by five in the height comparison makes its cubic cost larger
than the source precision even with the displayed cyclotomic saving;
the 5x+1 cycle through one is not excluded. The shared evidence also
checks the signed coordinate identity on these actual cycles.

This argument settles the stated fixed aperiodic word. Finite exponential
forcing and these clean windows have not been selected on arbitrary H1.
In particular, the proof supplies no recurrence for a Thue--Morse head.
