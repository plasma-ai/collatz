---
name: theory/models_computation/tao_power_rate/L14454_sharp_modular_lines/_proof
desc: |
  One polynomial gives a rank bound for all the slopes.
  Repeating interpolation nodes at prescribed frequencies
  gives the weighted inequality. Products give the general
  modulus, and lines through zero give equality.
tags: []
sources: []
created: 2026-12-23T04:18:56Z
updated: 2026-12-23T04:18:56Z
---

# theory/models_computation/tao_power_rate/L14454_sharp_modular_lines/_proof

***

We prove [[theory/models_computation/tao_power_rate/L14454_sharp_modular_lines/_index|the three modular line bounds of L14454]]
by counting polynomial conditions at a prime power. The
argument needs no other claim.

For integers $N,d\ge2$ put $R=\mathbb Z/N\mathbb Z$.
For $f:R^d\to[0,\infty)$ write
$$
 H_a=H_a(f)=\max_{b\in R^{d-1}}\sum_{v\in R}f(v,b+av),
 \qquad a\in R^{d-1}.
$$
We first prove the weighted inequality for a prime power.
Each slope sets its own cutoff for the number of conditions.
The upper bound on their rank must hold for all slopes together.

## 1. A common rank bound

Take $N=q=p^m$ with $p$ prime and $m\ge1$. Use representatives
in $[0,q)$ for exponents. For now let $f$ take nonnegative
integer values. Fix nonempty sets $A_i\subseteq R$ for
$1\le i<d$ and put $A=\prod_i A_i$.

For a polynomial $P$ in $X=(X_0,\ldots,X_{d-1})$ let
$D^\beta P$ be the coefficient of $T^\beta$ in $P(X+T)$,
the Hasse derivative of order $\beta$. For a transverse
index $j=(j_1,\ldots,j_{d-1})$ of nonnegative integers set
$\widehat j=(0,j)$ and $|j|=\sum_i j_i$. Over $\mathbb F_p$
put $u=1+z$ and form a matrix with all monomials as columns.
Its rows are the functionals
$$
 P\longmapsto [z^k](D^{\widehat j}P)
                   (u,u^{a_1},\ldots,u^{a_{d-1}}),
 \qquad a\in A,\quad k\ge0,\quad k+q|j|<H_a ,
$$
where $k$ is integral. The row set is finite. We claim the
rank is at most
$$
 B(f)=\sum_{x\in R^d}\binom{f(x)+d-1}{d}.
$$

Suppose there are $B(f)+1$ independent columns. Let $\zeta$
be a primitive $q$th root of unity. On the span of the chosen
monomials over $\mathbb Q(\zeta)$ require multiplicity at least
$f(x)$ at each point
$$
 \xi_x=(\zeta^{x_0},\ldots,\zeta^{x_{d-1}}),\qquad x\in R^d.
$$
The conditions at $x$ set $(D^\beta P)(\xi_x)=0$ for
$|\beta|<f(x)$. Their number is the summand of $B(f)$ at $x$,
by counting monomials of degree less than $f(x)$ in $d$
variables. Thus there is a nonzero $P$ satisfying all of them.

Clear denominators into $\mathbb Z[\zeta]$. Reduction modulo
$1-\zeta$ sends $\zeta$ to one and gives the field $\mathbb F_p$.
Indeed the minimal polynomial is
$$
 \Phi_q(U)=\sum_{r=0}^{p-1} U^{r p^{m-1}}.
$$
It vanishes at $\zeta$. The monic polynomial $\Phi_q(1+U)$
has constant term $p$ and reduces modulo $p$ to $U^{q-q/p}$,
since multiplying it by $(1+U)^{q/p}-1$ gives $(1+U)^q-1$
and these two differences reduce to $U^{q/p}$ and $U^q$. Thus
it cannot split into monic integer factors of positive degree,
as both constant terms would be divisible by $p$. This gives
irreducibility over $\mathbb Q$ as well, since clearing a
rational factorization gives primitive integer factors whose
product is primitive by reduction modulo each prime. Hence
$$
 \mathbb Z[\zeta]/(1-\zeta)
 \simeq\mathbb Z[U]/(\Phi_q(U),1-U)
 \simeq\mathbb Z/p\mathbb Z.
$$
Divide all coefficients by $1-\zeta$ as long as possible.
The determinant of multiplication by any fixed nonzero
coefficient on the free integer module $\mathbb Z[\zeta]$ is
a nonzero integer. Each division divides that determinant
by $\Phi_q(1)=p$, since multiplication by $\zeta$ in the
power basis has characteristic polynomial $\Phi_q$. Thus
the process ends with a nonzero reduction $\overline P$.
The multiplicity conditions still hold before reduction.

For any $a\in A$ choose an intercept $b$ attaining $H_a$.
Substitute
$$
 X=(Z,\zeta^{b_1}Z^{a_1},\ldots,\zeta^{b_{d-1}}Z^{a_{d-1}})
$$
in $D^{\widehat j}P$. At $Z=\zeta^v$ this tuple equals
$\xi_{(v,b+av)}$, since exponents of $\zeta$ reduce modulo
$q$. The derivative has multiplicity in all $d$ variables at
least
$$
 m_v=(f(v,b+av)-|j|)_+,\qquad s_+=\max(s,0).
$$
Indeed expanding two successive translations gives
$$
 D^\beta D^{\widehat j}=\binom{\beta+\widehat j}{\beta}
 D^{\beta+\widehat j}
$$
with the product of the coordinate binomial coefficients.
Each coordinate difference from the point is divisible by
$Z-\zeta^v$, so the substituted polynomial vanishes to order
at least $m_v$ there.

The $\zeta^v$ are distinct. Their factors
$(Z-\zeta^v)^{m_v}$ therefore divide the polynomial as a
product, also when it vanishes identically. Division by this
monic product keeps the quotient in $\mathbb Z[\zeta][Z]$.
Reducing the identity gives
$$
 (Z-1)^{\sum_v m_v}\mid
 (D^{\widehat j}\overline P)(Z,Z^{a_1},\ldots,Z^{a_{d-1}}),
 \qquad \sum_v m_v\ge H_a-q|j|.
$$
Here coefficient extraction commutes with reduction. Taking
$Z=1+z$ shows that every row for $a$ vanishes on $\overline P$.
The same $\overline P$ works for all $a$, contradicting
independence of the chosen columns.

## 2. Repeated nodes

Write $K(r,s)=\gcd(r-s,q)$, including $K(r,r)=q$. For each
$i$ start with a positive rational probability vector $\alpha_i$
on $A_i$ and take a periodic list $a_i(n)$, $n\ge0$, whose
frequencies over a period are $\alpha_i$. Put
$$
 \kappa_i(r)=(K\alpha_i)(r)=\sum_{s\in A_i} K(r,s)\alpha_i(s).
$$
In $\mathbb F_p[X_0,X_i]$ set
$$
 F_{i,n}=\prod_{0\le s<n}(X_i-X_0^{a_i(s)}),\qquad
 j_i(n)=\#\{0\le s<n:a_i(s)=a_i(n)\}.
$$
Take the Hasse derivative in $X_i$ of order $j_i(n)$ and
evaluate at $X_0=u$, $X_i=u^{a_i(n)}$. Applied to $F_{i,n}$
this gives the product of $u^{a_i(n)}-u^{a_i(s)}$ over the
unequal nodes, since the equal factors supply the entire
power of the translation variable. Applied to any $F_{i,n'}$
with $n'>n$ it gives zero, since there is at least one more
equal factor.

For $0\le s<r<q$ write $r-s=p^e w$ with $p\nmid w$. Then
$$
 u^r-u^s=u^s\big((1+z^{p^e})^w-1\big)
$$
has order $p^e=K(r,s)$ at $z=0$. Thus if $V_i(n)$ is the
order of the evaluated derivative of $F_{i,n}$, then
$$
 \begin{aligned}
 W_i(n)&=V_i(n)+qj_i(n)\\
       &=\sum_{0\le s<n}K(a_i(n),a_i(s))\\
       &=n\kappa_i(a_i(n))+O(1).
 \end{aligned}
$$
The error is uniform in $n$ since only an incomplete period
contributes to it. Each term in the sum is at least one, so
$W_i(n)\ge n$.

For $\ell\in\mathbb Z_{\ge0}^{d-1}$ put
$a(\ell)=(a_i(\ell_i))_i$. For each integer $r$ with
$$
 0\le r<H_{a(\ell)}-\sum_i W_i(\ell_i)
$$
pair the polynomial $(X_0-1)^r\prod_i F_{i,\ell_i}$ with the
row of slope $a(\ell)$ and indices
$$
 j=(j_i(\ell_i))_i,\qquad k=r+\sum_i V_i(\ell_i).
$$
The inequality on $r$ puts this row below its own cutoff.
The slope and $j$ determine $\ell$, since they specify which
occurrence of each node to use. Then $k$ determines $r$.

Order the vectors $\ell$ by increasing $\sum_i\ell_i$ with
ties broken arbitrarily, and within each vector take $r$ in
increasing order. On its own polynomial the row gives a
nonzero value, since the transverse derivatives act on
separate factors and the orders add to $k$. A later distinct
vector has a larger index in some coordinate, so the row
vanishes on its polynomial. Increasing $r$ at the same vector
raises the order above $k$ and also gives zero. The resulting
matrix is triangular with nonzero diagonal. Its columns
are linear combinations of the monomial columns restricted
to the chosen rows. Therefore
$$
 B(f)\ge\sum_{\ell\in\mathbb Z_{\ge0}^{d-1}}
 \left(H_{a(\ell)}-\sum_i W_i(\ell_i)\right)_+ .
$$

## 3. The weighted inequality

Replace $f$ by $tf$ for positive integers $t$, divide by
$t^d$ and let $t$ tend to infinity. The left side tends to
$\sum_x f(x)^d/d!$. On the right $H_a$ becomes $tH_a$.
Only $\ell_i\le t\max_a H_a$ can contribute, both before and
after replacing $W_i(\ell_i)$ by $\ell_i\kappa_i(a_i(\ell_i))$,
since $\kappa_i\ge1$. The replacement costs $O(1)$ per term,
hence $O(1/t)$ after division.

Write $L_i$ for the length of a period in list $i$. Fix the
residue of each $\ell_i$ modulo $L_i$, thereby fixing the slope
$a$. With $x_i=\ell_i/t$, the sum for these residues converges
by Riemann sums of mesh $L_i/t$ in each coordinate to
$$
 \frac1{\prod_i L_i}
 \int_{\mathbb R_{\ge0}^{d-1}}
    \left(H_a-\sum_i x_i\kappa_i(a_i)\right)_+\,dx
 =\frac{H_a^d}{d!\prod_i (L_i\kappa_i(a_i))}.
$$
Indeed rescale by $y_i=x_i\kappa_i(a_i)$ and integrate one
more coordinate from zero to $(H_a-\sum_i y_i)_+$. This gives
the volume $H_a^d/d!$ of the simplex in the nonnegative
orthant with coordinate intercepts $H_a$.

There are $\prod_i (L_i\alpha_i(a_i))$ choices of residues
giving slope $a$. Summing and cancelling $d!$ gives
$$
 \sum_{a\in A} H_a(f)^d
      \prod_i\frac{\alpha_i(a_i)}{(K\alpha_i)(a_i)}
 \le\sum_{x\in R^d} f(x)^d .
$$
Homogeneity extends the result to nonnegative rational $f$.
Each $H_a$ is a maximum of finitely many linear functions,
so continuity gives all nonnegative real $f$. The denominators
are at least one for all probability vectors. Approximation
therefore allows all real probability vectors on the $A_i$,
with zero weights contributing nothing.

## 4. Uniform slopes at every modulus

For any $N$ put
$$
 C_N=\sum_{h\mid N}\frac{\varphi(h)}h
     =\frac1N\sum_{v\bmod N}\gcd(v,N).
$$
Indeed $\gcd(v,N)=\sum_{h\mid N,\ h\mid v}\varphi(h)$ by
grouping the elements of a cyclic group of order $\gcd(v,N)$
by their orders. There are $N/h$ residues divisible by $h$.
For $N=q$ a prime power and all $\alpha_i$ uniform on $R$,
we have $(K\alpha_i)(r)=C_q$ for each $r$. The weighted
inequality gives
$$
 \mathbb E_a H_a(f)^d\le C_q^{d-1}\sum_x f(x)^d .
$$

Let $N=N_1N_2$ with coprime factors greater than one and
suppose the uniform bound holds for each factor. By the
Chinese remainder theorem points, slopes and intercepts
split into pairs over the two rings. A line of slope
$(a',a'')$ is the product of the corresponding lines, since
its parameter runs over all pairs of residues. For a point
$x'$ over the first ring set
$$
 g_{a''}(x')=H_{a''}(f(x',\cdot)).
$$
The sum over the second line at each $x'$ on the first line
is at most $g_{a''}(x')$. Hence
$H_{(a',a'')}(f)\le H_{a'}(g_{a''})$. The two slopes are
independent and uniform, so
$$
 \begin{aligned}
 \mathbb E_{a',a''}H_{(a',a'')}(f)^d
 &\le C_{N_1}^{d-1}\sum_{x'}\mathbb E_{a''}g_{a''}(x')^d\\
 &\le (C_{N_1}C_{N_2})^{d-1}\sum_{x',x''} f(x',x'')^d .
 \end{aligned}
$$
The divisor sum defining $C_N$ is multiplicative since
$\varphi(h)/h$ is. This proves the bound by induction on
the number of distinct prime divisors.

To attain it let $g(v)=\gcd(v,N)$ and set $f(v,y)=g(v)$
if $g(v)$ divides every coordinate of $y$, and zero otherwise.
Every line through zero in the chart attains the largest
possible weight at every $v$. Thus $H_a=NC_N$ for all slopes and
$$
 \sum_x f(x)^d
 =\sum_v g(v)^d\left(\frac N{g(v)}\right)^{d-1}
 =N^d C_N .
$$
The ratio is $C_N^{d-1}$.

## 5. Unit cosets of the powers of three

Let $q=2^m$ with $m\ge3$. In each coordinate take $\alpha_i$
uniform on a prescribed coset $A_i$ of $\langle3\rangle$ in
the unit group. Reduction modulo $2^h$ is uniform on the
image of each coset, since the fibers of a group homomorphism
over its image have equal size. The image size $s_h$ is the
order of three modulo $2^h$ for $1\le h\le m$. We have
$$
 s_0=1,\qquad s_1=1,\qquad s_2=2,\qquad
 s_h=2^{h-2}\quad(3\le h\le m),
$$
where $s_0$ counts the single residue modulo one. Indeed the
order is a power of two since the unit group has order
$2^{h-1}$. For $k\ge1$ we have $v_2(3^{2^k}-1)=k+2$,
starting with $3^2-1=8$ and using $3^{2^k}+1\equiv2\bmod4$
at each squaring.

For $r\in A_i$ the chance that a draw agrees with $r$
modulo $2^h$ is $1/s_h$. Expanding the gcd as above gives
$$
 (K\alpha_i)(r)
 =1+\sum_{h=1}^m\frac{2^{h-1}}{s_h}
 =1+1+1+2(m-2)=2m-1 .
$$
The weighted inequality now gives the coefficient
$(2m-1)^{d-1}$ for uniform slopes on $\prod_i A_i$.

For $\gcd(v,q)=2^{m-h}$ the size $D(v)=|vA_i|$ equals $s_h$
in every coordinate. Indeed $vr=vs$ modulo $q$ exactly when
$r=s$ modulo $2^h$, including $v=0$ at $h=0$. There are
$2^{h-1}$ such $v$ for each $h\ge1$, so
$\sum_v 1/D(v)=2m-1$. Set $f(v,y)=1/D(v)$ when
$y_i\in vA_i$ for every $i$, and zero otherwise.
Every permitted line through zero attains the pointwise
maximum at each $v$. Hence $H_a=2m-1$ on the slope set and
$$
 \sum_x f(x)^d
 =\sum_v D(v)^{d-1}D(v)^{-d}=2m-1 .
$$
This attains the stated coefficient.
