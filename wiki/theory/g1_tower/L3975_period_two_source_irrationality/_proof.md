---
name: theory/g1_tower/L3975_period_two_source_irrationality/_proof
desc: Four exact Gaussian components, unique least source valuation, a general finite-forcing divisor, and the complete cubic height comparison.
tags: []
sources: []
created: 2026-10-28T20:19:31Z
updated: 2026-10-28T20:19:31Z
---

# theory/g1_tower/L3975_period_two_source_irrationality/_proof

## The one complete source

Use the complete block identity of L3969. Write

$$
r=2/3,\quad q=2^{10}/3^8,\quad
z_0=2^{38}/3^{27},\quad z_1=(32/27)z_0,
\quad c_0=-51/5,\quad c_1=(56/5)(32/27)^5.
$$

For $E_i=\sum_{j=0}^i\epsilon_j$ put
$f_i=r^{E_i}q^{\binom i2}(c_0z_0^i+c_1z_1^i)$ and $F=\sum_i f_i$
in $\mathbb Q_2$. After the complete prefix 1110 the original source is
$\xi=-(35+CF)/27$, where $C=16r^7$. All shallow deposits are in $f_i$.
The same series converges over the reals, with $0<F_{\mathbb R}<29$;
indeed $0<q,z_1<1$, $f_i>0$, and $c_1/(1-z_1)<29$ by rational
arithmetic. Its real and two-adic sums are never identified.

For $\epsilon_i=i\bmod2$, $E_{2k}=k$ and $E_{2k+1}=k+1$. Thus

$$
f_{2k}+f_{2k+1}=\bar q^{\binom k2}\sum_{u=0}^3d_u a_u^k,
\qquad \bar q=q^4=2^{40}/3^{32},
$$

where, in this order,

$$
(a_u)=(rqz_0^2,rqz_1^2,rq^3z_0^2,rq^3z_1^2),\qquad
(d_u)=(c_0,c_1,rc_0z_0,rc_1z_1).
$$

Their two-valuations are $(87,97,107,117)$ and $(0,28,39,72)$.
This groups actual deposits, without introducing independent branch values.

## Exact nonzero evaluation

Let $h_k=\sum_{j<k}(f_{2j}+f_{2j+1})$,
$v_k(X)=\bar q^{-\binom k2}(X-h_k)$, and
$D_N(X)=\det(v_{i+j}(X))_{0\le i,j<N}$. At $X=F$,

$$
v_k(F)=\sum_{u=0}^3\sum_{\ell\ge0}
d_u a_u^\ell\bar q^{\binom\ell2}(a_u\bar q^\ell)^k.
$$

Order the nodes by $j=4\ell+u$. Their valuations $a_j^*=87+10j$
strictly increase. The corresponding weight valuations are

$$
t_{4\ell+u}=b_u+(87+10u)\ell+20\ell(\ell-1),
\qquad (b_0,b_1,b_2,b_3)=(0,28,39,72).
$$

These strictly increase too: successive differences inside a level are
$28+10\ell$, $11+10\ell$, $33+10\ell$, and across levels the
difference is $15+10\ell$.

Cauchy--Binet expresses the determinant as a convergent sum of selected
weights times squared Vandermonde determinants. A selected increasing
list $j_0<\cdots<j_{N-1}$ has valuation
$\sum_i(t_{j_i}+2(N-1-i)a_{j_i}^*)$. The unique minimum selects
$j_i=i$. Consequently $D_N(F)\ne0$ and, for $N=4n$,

$$
v_2(D_{4n}(F))=240n^3+1356n^2-333n.
\tag{1}
$$

This proves nonvanishing at the source, not merely that $D_N$ is a
nonzero polynomial.

## Finite-forcing divisor, including a shifted initial condition

The following elementary lemma is used also for clean windows. Let $Q$ be
an indeterminate, $s\ge1$, $c\ge0$, and $g_n=\sum_{u=1}^s d_u a_u^n$.
Suppose $v_c\in R[Q,X]$ and, on the indices used,

$$
v_n=Q^{n-1}(v_{n-1}-g_{n-1})\quad(n>c).
$$

Here $R$ is a characteristic-zero coefficient ring containing the $a_u,d_u$.
Let $B$ denote backward shift and
$L_\ell=\prod_{h=0}^{\ell-1}\prod_{u=1}^s(1-a_uQ^hB)$. Then

$$
\operatorname{ord}_Q(L_\ell v)_{c+n}
\ge \ell n-\frac{s+1}{2}\ell(\ell+1),\qquad n\ge s\ell.
\tag{2}
$$

To prove this, set $u_n=v_n-g_n$, so
$u_n=Q^{n-1}u_{n-1}-g_n$. For $\ell=0$ all entries are polynomials.
For $n\ge s\ell+1$, the $h=0$ factors annihilate $g$, and commuting
the other factors through $Q^{c+n-1}$ gives terms

$$
Q^{c+n-1-j}(-1)^j e_j(a_1,\ldots,a_s)
(L_{\ell-1}u)_{c+n-1-j},\qquad 0\le j\le s.
$$

The induction bound for each is at least
$c+\ell n-(s+1)\ell(\ell+1)/2$. At the boundary $n=s\ell$, use
$L_\ell=\prod_u(1-a_uQ^{\ell-1}B)L_{\ell-1}$ instead. Every term has
order at least $(s-1)\ell(\ell-1)/2$, which exceeds the claimed
boundary bound by $\ell$. This closes induction for $u$; for
$\ell\ge1$, $L_\ell g=0$ on the stated domain, giving (2) for $v$.
Only recurrences at indices greater than $c$ are used.

For the determinant with entries $v_{c+i+j}$ choose

$$
\ell_i=\min\left(\lfloor i/s\rfloor,
                 \lfloor(N-1)/(s+1)\rfloor\right),\qquad
b_{s,N}=\max\left(0,\sum_{i=0}^{N-1}
 [(N-1)\ell_i-(s+1)\ell_i(\ell_i+1)/2]\right).
$$

Replacing row $i$ by its $L_{\ell_i}$ transform is a unit lower
triangular row operation. Since $\ell_i$ is nondecreasing, reverse
matching minimizes $\sum_i\ell_i\pi(i)$. Equation (2) therefore
proves divisibility by $Q^{b_{s,N}}$ coefficient by coefficient. Direct
summation, or the integral of the piecewise quadratic function, gives

$$
b_{s,N}=\frac{2s+3}{6(s+1)^2}N^3+O_s(N^2).
\tag{3}
$$

For $s=4$, this is $11N^3/150+O(N^2)$. No recurrence is presumed
for arbitrary binary forcing.

## Clearing and the positive cubic budget

Apply the lemma with $c=0$, $s=4$, and $Q=\bar q^{-1}$.
Put $E_N=N(N-1)(4N-5)/6$. As a polynomial in $Q$, $D_N$ has degree
at most $E_N$: rearrangement maximizes
$\sum_i\binom{i+\pi(i)}2$ at the identity. Its coefficients have only
three- and five-power denominators. For example
$C_N=N(170N+46)$ bounds the exponent at three, and $5^N$ clears
the five-part: a forcing term $d_u a_u^k$ has three-denominator
exponent at most $85k+46$.

After the coefficientwise division supplied by (3), specialization shows

$$
P_N(X)=2^{40E_N}3^{C_N-32b_{4,N}}5^N D_N(X)\in\mathbb Z[X].
\tag{4}
$$

This remains valid when the displayed exponent on three is negative:
equivalently specialize $D_N/Q^{b_{4,N}}$ and clear its degree
$E_N-b_{4,N}$. Its highest-$Q$ leading coefficient is one, and all
coefficient denominators are odd. Thus $P_N$ has odd leading
coefficient and degree $N$; its full coefficient gcd is odd.

The real coefficient norm of $X-h_k$ is less than $30$. Since
$0<\bar q<1$, determinant expansion gives

$$
\|P_N\|_1\le N!150^N3^{32(E_N-b_{4,N})+C_N}.
$$

Together with (1), for $N\in4\mathbb Z$ this yields

$$
v_2(P_N(F))-\log_2\|P_N\|_1
\ge \left(\frac{365}{12}-\frac{1424}{75}\log_2 3\right)N^3
-O(N^2\log N).
\tag{5}
$$

The coefficient is positive already using $\log_2 3<8/5$, which follows
from $3^5<2^8$. Dividing the full odd gcd can only improve (5).

If $F=a/b\in\mathbb Q$ with coprime integers $a,b$ and $b>0$, then
$b$ is odd since $F\in\mathbb Z_2$. The nonzero integer
$b^NP_N(a/b)$ has absolute value at most
$\max(|a|,b)^N\|P_N\|_1$, contradicting (5). Hence $F$ is irrational.

For any fixed complete prefix, write $F=(uM+v)/w$, with integers
$u\ne0$, $w>0$. The polynomial $w^NP_N((uM+v)/w)$ has integer
coefficients and norm at most $\max(w,|u|+|v|)^N\|P_N\|_1$.
Its source precision changes by $Nv_2(w)$. Full primitive division
changes the gain by the logarithm of the odd content, never decreasing
it. Thus the complete original-prefix version retains (5).

## Scope and controls

All polynomials evaluate at the same formal source and, conditionally,
the same original integer. Independent finite realizers are not an orbit.
L3969's H1 conclusion applies to the specified bounded defect grammar;
it does not select this grammar from arbitrary H1.

Under the signed coordinate $(a-2)x+\eta$, changing $\eta$ changes the
source signs and preserves absolute costs. The 3x-1 cycles have bounded
depths and do not satisfy this word. Replacing three by five in the
complete algebra changes the cubic height term in (5) to
$(1424/75)\log_2 5$; the gain is negative. The 5x+1 cycle through
one also has bounded depths. The actual seed-seven form
$\Delta(s)=9(s-7)/4096$ still vanishes at seven and is never counted
as a nonzero certificate.
