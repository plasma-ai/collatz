---
name: theory/g1_tower/L3964_rectangular_single_component_certificates/_proof
desc: "A q-binomial contact polynomial with explicit denominator and valuation budgets."
tags: []
sources: []
created: 2026-10-28T02:45:11Z
updated: 2026-10-28T02:45:11Z
---

# theory/g1_tower/L3964_rectangular_single_component_certificates/_proof

***

All limits below specify their place. The real series is used only to
bound finite rational coefficients; it is never identified with the
2-adic source.

## Source and explicit contacts

Write $d_k=d_0+hk$ and $S_k=\sum_{i=1}^k d_i$.
For $y=x+1$, an odd run of depth $d$ sends $y$ to $(3/2)^d y$;
the following $g$ even steps send it to $(y+2^g-1)/2^g$.
Iterating backwards and taking the 2-adic limit therefore gives

$$
s=-1-cF,\qquad
c=(2^g-1)(2/3)^{d_0},\qquad
F=\sum_{k\ge0}2^{gk}(2/3)^{S_k}
 =\sum_{k\ge0}q^{\binom{k}{2}}z^k,
$$

where $q=(2/3)^h$ and $z=2^g(2/3)^{d_0+h}$.
The omitted endpoint term tends to zero 2-adically because the full
prefix length tends to infinity. Equivalently these inverse parity
cylinders specify one source; they do not specify one finite integer
realizing all the cylinders.

For integers $m\ge n\ge1$ define the Gaussian polynomial
$G_{n,j}(q)=[\begin{smallmatrix}n\\j\end{smallmatrix}]_q$ by
$G_{n,0}=G_{n,n}=1$ and

$$
G_{n,j}=G_{n-1,j}+q^{n-j}G_{n-1,j-1}.
$$

Induction gives nonnegative integer coefficients, constant coefficient
one, degree $j(n-j)$, and the finite product identity

$$
\prod_{r=0}^{n-1}(1+q^r X)
 =\sum_{j=0}^n q^{\binom j2}G_{n,j}(q)X^j.
$$

Set $b_j=(-1)^j q^{mj}G_{n,j}(q)z^j$ and
$B(X)=\sum_{j=0}^n b_jX^j$. For
$F(X)=\sum_{k\ge0}f_kX^k$, $f_k=q^{\binom k2}z^k$,
let $A(X)$ be the truncation of $B(X)F(X)$ through degree $m$.
For every $k\ge n$, the coefficient of $X^k$ in the product is

$$
r_k=q^{\binom k2}z^k
       \prod_{r=m+1}^{m+n}(1-q^{r-k}).                 \tag{1}
$$

This follows by substituting $X=-q^{m+1-k}$ into the finite product.
Thus $r_k=0$ for $m+1\le k\le m+n$.

Put $w=\nu_2(z)=g+d_0+h$. At $k_0=m+n+1$ equation (1) gives

$$
\nu_2(r_{k_0})
 =h\left(\binom{m+1}{2}+mn\right)+w(m+n+1)=P.
$$

Every later coefficient has strictly larger valuation: between $k$
and $k+1$, for $k\ge k_0$, its valuation increases by
$h(k-n)+w>0$. Therefore
$B(1)F-A(1)$ is nonzero and has exact valuation $P$.
This supplies nonvanishing even under a hypothetical rational source.

## Denominator and full coefficient charge

Write $B=B(1)$ and $A=A(1)$. Define

$$
E=\binom m2+\binom{n+1}{2},\qquad
D=3^{hE+(d_0+h)m}.
$$

The denominator of every $b_j$ divides $D$: its degree in $q$ is
at most $mj+j(n-j)\le mn\le E$, and its $z$ degree is at most $m$.
For a term $b_jf_{k-j}$ in $A$, where $k\le m$, the degree in $q$
is at most

$$
mj+j(n-j)+\binom{k-j}{2}
 \le \binom m2+(n+\tfrac12)j-\tfrac12j^2\le E.
$$

The first inequality uses $0\le k-j\le m-j$; the second is
maximized at $j=n$ among $0\le j\le n$.
Hence $D$ also clears every coefficient of $A$.
In particular $3^{d_0}D$ clears $(B,B+cA)$.

All denominators are odd. The nonconstant terms of $B$ are even
2-adic integers, so $B$ is a 2-adic unit. If $L$ is the least
common denominator of the pair, its first cleared coordinate is odd;
the complete gcd $G$ is therefore odd. At the source,

$$
B s+B+cA=-c(BF-A).
$$

After clearing and dividing by $G$ the exact valuation is $P+d_0$.
No dyadic precision was inferred from a determinant or retained after
an uncharged even gcd division.

The contribution of $b_j$ to the pair is
$b_j(1,1+c\sum_{k=0}^{m-j}f_k)$, so its full absolute coefficient
charge is exactly the quantity in the statement and dominates
$|U|+|V|$ by the triangle inequality.

This also pays a completely integral coefficient lift. If $T$ clears
every $b_j$ and the image pair, it is a multiple of $L$, and the image
content after that clearing is $(T/L)G$. Its normalized charge is
$T/((T/L)G)$ times the rational coefficient sum, exactly $h_n$.
Dividing a further common gcd of the coefficient vector cancels from
both numerator and image content. Thus using the least image clearing
in the formula does not omit a coefficient-denominator price.

For the real estimate, $0<q<1$, and

$$
0<G_{n,j}(q)
 =\prod_{r=1}^j\frac{1-q^{n-j+r}}{1-q^r}
 \le C_q:=\prod_{r\ge1}(1-q^r)^{-1}<\infty.
$$

The quotient formula follows from the same recurrence. The infinite
product is positive because $\sum q^r<\infty$; for instance its
tail is bounded below by $1-\sum q^r$ after a sufficiently late cut.
The real sum $F_{\mathbb R}=\sum f_k$ is finite. Since $z$ is fixed
and $q^m z\to0$,

$$
\sum_{j=0}^n|b_j|\le
 1+C_q\frac{q^m z}{1-q^m z}=1+o(1).
$$

Consequently, with a constant depending only on $d_0,h,g$,

$$
h_n\le C\,3^{d_0}D.
$$

This upper bound discards the benefit of every odd content factor;
none is required. Also $B\to1$ and
$A-\sum_{k=0}^m f_k\to0$ in the real absolute value, so
$A\to F_{\mathbb R}>0$. Thus both primitive coordinates are
positive for all sufficiently large $n$.

Now take $m=2n$. Then $E=(5n^2-n)/2$ and

$$
H_n=h(4n^2+n)+w(3n+1)+d_0,
$$

which proves
$H_n-\log_2h_n\ge h(4-\tfrac52\log_2 3)n^2-O(n)$.
The leading coefficient is positive by $3^5=243<256=2^8$.

For $g=1$ the real estimate can be uniform in $d_0,h\ge1$.
Here $q\le2/3$, $z\le8/9$, $c\le2/3$, and
$F_{\mathbb R}\le(1-z)^{-1}\le9$.
The first three factors of $\prod_{r\ge1}(1-q^r)$ are at least
$95/729$, and the remaining product is at least
$1-\sum_{r\ge4}(2/3)^r=11/27$. Thus $C_q<19$.
For $n\ge4$, $r=q^{2n}z\le(4/9)^4(8/9)$ satisfies
$19r/(1-r)<1$. Hence $\sum|b_j|<2$ and
$h_n\le16\cdot3^{d_0+hE+2n(d_0+h)}$.

The first $3n+2$ complete run-gap blocks have total length

$$
J=(3n+2)(d_0+g)+h(3n+1)(3n+2)/2
  =H_n+h n(n+1)/2+g>H_n.
$$

Any integer realizing this finite parity word is congruent to $s$
modulo $2^J$: reversing each shortcut step gives one inverse branch
with odd multiplier, and each prescribed parity adds one binary bit.
Since $U$ is odd, evaluation at any such integer still has exact
valuation $H_n$. This proves the finite-cylinder assertion without
any hypothesis on the subsequent word. For a varying prefix the exact
pulled-back valuation is $H_n+t$ and a valid cost upper bound is
$(3^o+b_0+2^t)h_n$; a selection theorem must pay this factor anew.

## One original integer, prefixes, and controls

If $s=a/b$ were rational, the nonzero integer $Ua+bV$ would have
valuation $H_n+\nu_2(b)$ and size at most
$\max(|a|,|b|)(|U|+|V|)$. This contradicts the unbounded gain.
Thus the formal source is irrational. In particular it is not a
positive integer realizing the whole infinite word.

After a fixed actual prefix write
$x_t=(3^oM+b_0)/2^t$, with $b_0\ge0$.
The pulled-back pair is $(3^oU,b_0U+2^tV)$. Its first coordinate
is odd, so its complete gcd is odd. Before division its exact value
has valuation $H_n+t$, and division does not change that valuation.
Its full coefficient charge is at most a prefix-dependent constant
times $h_n$, and division can only lower this charge. Its root is
negative once $U,V>0$. This proves the eventual-tail assertion at
the same original integer, with all prefix costs retained.

For the signed reset identity
$2^{g+d'}m'=a^dm+\eta(2^g-1)$ the cyclic controls have constant
depth, so $h=0$ and the strict quadratic-growth hypothesis fails.
Changing the offset sign preserves the absolute-value estimates and
does not exclude those cycles. With multiplier five, replacing $q$
by $(2/5)^h$ changes the leading margin to
$h(4-\tfrac52\log_2 5)<0$; the decisive inequality fails.
The seed-seven zero $9(s-7)/4096$ remains an admissible zero of its
own certificate. It is not one of the nonzero forms constructed here:
the seed-seven orbit does not have the specified affine-depth tail.
