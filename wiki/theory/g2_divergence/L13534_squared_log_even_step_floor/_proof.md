---
name: theory/g2_divergence/L13534_squared_log_even_step_floor/_proof
desc: |
  Proof of the claim: the identity of a segment of an orbit in the
  shifted coordinate; one coarse grid for few even positions; an
  abstract statement on a polynomial with small coefficients at
  (2/3)^d, proved with approximants at two orders; the local floor;
  the sum over the intervals [s, 4s); the programs; what the argument
  uses; and a remark on its reach, a sparse set of positions that no
  grid fits.
tags: []
sources: []
created: 2026-12-02T00:13:26Z
updated: 2026-12-09T08:21:53Z
---

# theory/g2_divergence/L13534_squared_log_even_step_floor/_proof

[[theory/g2_divergence/L13534_squared_log_even_step_floor/_index|..]]

This page holds the argument for
[[theory/g2_divergence/L13534_squared_log_even_step_floor/_index|L13534]].
It is author-recorded, elementary and effective: it uses no published
theorem and no other claim of the corpus. Section 2 proves clause (a),
section 3 clause (b), and section 4 clauses (c) and (d). Section 7 is
a remark on the reach of the argument. It is no part of the claim, and
its constants are not computed.

## Setting

$T(x)=x/2$ for even $x$ and $(3x+1)/2$ for odd $x$, on the positive
integers. $b(n)=1+\lfloor\log_2n\rfloor$ is the bit length, so
$n+1\le2^{b(n)}$. $E_t(n)$ is the number of even terms among
$n,T(n),\ldots,T^{t-1}(n)$. Put

$$
\alpha=\log_23,\qquad p=1-\frac1\alpha=0.36907\ldots,\qquad
q=\frac23,\qquad Q=2^{20},\qquad w=10^{-4}.
$$

$\mathbb Z_{(2)}$ is the ring of the rationals with odd denominator.
The norm $\|F\|$ of a polynomial is the largest absolute value of its
coefficients.

**The theorem.**

- **(a)** There are no data as follows: an integer $m\ge100$ divisible
  by 100; integers $d\ge2$, $Z\ge1$ and $\beta\ge0$; and a polynomial
  $S$ of degree at most $m$ with integer coefficients in
  $[0,2^\beta]$; such that, with $x=q^d$, $H=(\log_2Z)/d$ and
  $K=\lceil m(\beta+\log_2(2m+2))+1\rceil$,

  $$
  Z+S(x)\in2^{dm}\,\mathbb Z_{(2)},\qquad H\le0.2001\,m,\qquad
  K+\beta+\log_2(4(m+1))+2\le w\,m\,d . \tag{0.1}
  $$

- **(b)** For every $n\ge1$ and every integer $N\ge2^{1000}$ with
  $N\ge5(1+b(n))$, $E_N(n)>(\log_2N)/100$.
- **(c)** For every $n\ge1$ and $t\ge0$, with
  $U=\max(2^{1000},100(2+b(n)))$ and $L_t=\log_2\max(1,t)$,

  $$
  E_t(n)\ \ge\ \frac{\max(L_t-2,0)^2-(\log_2U)^2}{400}.
  $$

- **(d)** For every $n\ge1$,
  $\liminf_{t\to\infty}E_t(n)/(\log_2t)^2\ge1/400$; and for every
  $n\ge1$ and $t\ge0$,
  $E_t(n)\ge L_t^2/800-(1000+\log_2(2+b(n)))^2/400-1/100$.

Clause (a) is the part that can be used again: it says that a
polynomial with small nonnegative coefficients, taken at a power of
$2/3$, is not 2-adically close to minus a small positive integer.

## 1. The identity of a segment

Put $z_i=T^i(n)+1$. An odd term gives $z_{i+1}=\tfrac32z_i$ and an even
term gives $z_{i+1}=\tfrac12z_i+\tfrac12$. Let
$s_0<s_1<\cdots<s_{e-1}$ be the positions $i<N$ with $T^i(n)$ even,
$e=E_N(n)$.

**Lemma 1.1.**
$\displaystyle n+1+\sum_{j<e}3^j\,q^{s_j}=2^N3^{-(N-e)}z_N .$

*Proof.* Unfold the $N$ steps. The start $z_0=n+1$ is multiplied by
$\tfrac32$ at the $N-e$ odd positions and by $\tfrac12$ at the $e$
even ones: the factor is $3^{N-e}2^{-N}$. The term $\tfrac12$ added at
the position $s_j$ is multiplied by the later factors; after $s_j$
there are $e-1-j$ even positions and $N-s_j-e+j$ odd ones, so it
contributes $\tfrac12\cdot3^{N-s_j-e+j}2^{-(N-1-s_j)}
=3^{N-e}2^{-N}\cdot3^jq^{s_j}$. $\blacksquare$

The right side lies in $2^N\mathbb Z_{(2)}$, and every term on the left
is positive.

## 2. A polynomial with small coefficients at a power of 2/3

This section proves clause (a). Suppose data as in (0.1) exist. For
an integer $M$, a *pair of order $M$* is a pair $(P,A)$ of polynomials
with rational coefficients and

$$
P-SA\equiv0\pmod{X^M}. \tag{2.2}
$$

Its *degree* is the larger of the degrees of $P$ and $A$. $M$ is
$M_1=99m/100$ or $M_2=m$.

**Lemma 2.2 (integral bases).** For every $k\le M$ the pairs of order
$M$ and degree at most $k$ form a rational vector space with a basis of
pairs that have integer coefficients of absolute value at most $2^K$.

*Proof.* The condition (2.2) is $M$ linear equations in the
$2(k+1)$ coefficients, with integer entries of absolute value at most
$2^\beta$: the entries are 1 and the coefficients of $S$. Choose a
nonsingular minor of the largest order $r\le M$. For each free unknown,
give it the value of that minor and give the other free unknowns 0; by
Cramer's rule the bound unknowns are then minors of order $r$, up to
sign. A minor of order $r$ is at most
$r!\,2^{r\beta}\le2^{M(\beta+\log_2M)}\le2^K$. $\blacksquare$

**Lemma 2.3 (the least pair and a second one).** Let $k_1$ be the least
degree of a nonzero pair of order $M$. Then $k_1\le M/2$, and there
are:

- a pair $(P,A)$ of degree $k_1$ with integer coefficients at most
  $2^K$ in absolute value, with $A\ne0$, whose greatest common divisor
  is $X^u$ for some $u\ge0$;
- the *reduced pair* $(P_0,A_0)=X^{-u}(P,A)$: coprime, integral, of
  degree $D_0=k_1-u$, with $A_0\ne0$ and
  $P_0-SA_0\equiv0\pmod{X^{M-u}}$;
- a pair $(P',A')$ of order $M$ and degree at most $M-k_1$, with
  integer coefficients at most $2^K$ in absolute value, such that
  $PA'-P'A=c\,X^M$ with a rational $c\ne0$.

*Proof.* With $k=\lfloor M/2\rfloor$ there are $2(k+1)>M$ unknowns, so
a nonzero pair exists and $k_1\le M/2$. Take $(P,A)$ in the basis of
Lemma 2.2 for $k=k_1$. If $A=0$, then $X^M$ divides $P\ne0$ and
$k_1\ge M$. Let $G$ be the greatest common divisor of $P$ and $A$, and
write $G=X^uG_1$ with $G_1(0)\ne0$. Since $G_1$ is invertible modulo
$X^M$, $(P/G_1,A/G_1)$ is a pair of order $M$; by the minimality of
$k_1$, $G_1$ is constant. If $u>0$ and $X^{M-u+1}$ divided
$P_0-SA_0$, then $(P,A)/X$ would be a pair of order $M$ of degree
$k_1-1$; so when $u>0$ the order of $P_0-SA_0$ is exactly $M-u$.

A pair $(P^*,A^*)$ with $P^*A_0=P_0A^*$ is $C\cdot(P_0,A_0)$ for a
polynomial $C$, because $P_0$ and $A_0$ are coprime. It has order $M$
exactly when $X^u$ divides $C$, by the exact order when $u>0$; so it is
a polynomial multiple of $(P,A)$. Those of degree at most $M-k_1$ form
a space of dimension $M-2k_1+1$. All the pairs of order $M$ and degree
at most $M-k_1$ form a space of dimension at least
$2(M-k_1+1)-M=M-2k_1+2$. So an element $(P',A')$ of the basis of Lemma
2.2 for $k=M-k_1$ has $P'A_0\ne P_0A'$, that is, $PA'-P'A\ne0$. And
$PA'-P'A=(P-SA)A'-(P'-SA')A$ is divisible by $X^M$ and has degree at
most $M$. $\blacksquare$

**Lemma 2.4 (a nonzero value is large).** Let $(V_1,V_2)$ be a pair of
order $M$ and degree at most $D$ with integer coefficients at most
$2^K$ in absolute value. If $(V_1+ZV_2)(x)\ne0$, then
$M\le\alpha D+H+w\,m$.

*Proof.* $V_1+ZV_2=(V_1-SV_2)+(S+Z)V_2$. At $x=2^d/3^d$ the first
term is $x^M$ times an element of $\mathbb Z_{(2)}$, and the second
lies in $2^{dm}\mathbb Z_{(2)}$ by (0.1). So the value lies in
$2^{dM}\mathbb Z_{(2)}$. It is a rational number whose denominator
divides $3^{dD}$. If it is not 0, its numerator is a nonzero multiple
of $2^{dM}$, and its absolute value is at least $2^{dM}3^{-dD}$. It is
also at most $2^K(1+Z)/(1-x)\le2^{K+2}Z$, because $x\le4/9$. So
$dM-\alpha dD\le K+2+dH\le w\,m\,d+dH$. $\blacksquare$

**The degree of the least pair, from above.** If $(P+ZA)(x)\ne0$,
Lemma 2.4 with $D=k_1\le M/2$ gives
$(1-\alpha/2)M\le H+wm\le0.2002\,m$. But
$(1-\alpha/2)M\ge0.2075\cdot0.99\,m>0.2054\,m$. So

$$
(P+ZA)(x)=0 . \tag{2.3}
$$

If also $(P'+ZA')(x)=0$, then $(PA'-P'A)(x)=0$, against
$PA'-P'A=cX^M$ and $x\ne0$. So Lemma 2.4 applies to $(P',A')$ with
$D=M-k_1$:

$$
k_1\le pM+\frac{H+wm}\alpha . \tag{2.4}
$$

**The degree of the least pair, from below.** Here the sign enters. By
(2.3) and $x\ne0$, $P_0(x)=-ZA_0(x)$, so

$$
\bigl(Z+S(x)\bigr)A_0(x)=\bigl(SA_0-P_0\bigr)(x).
$$

Since $P_0$ and $A_0$ are coprime and $P_0(x)=-ZA_0(x)$, $A_0(x)\ne0$;
it is a rational number whose denominator divides $3^{d(k_1-u)}$, so
$|A_0(x)|\ge3^{-d(k_1-u)}$. In the real numbers $S(x)\ge0$, so
$Z+S(x)\ge Z=2^{dH}$. On the right, $SA_0-P_0$ is divisible by
$X^{M-u}$ and $\|SA_0-P_0\|\le2(m+1)2^{\beta+K}$, so by (0.1) its
value at $x$ is at most
$4(m+1)2^{\beta+K}x^{M-u}\le2^{wmd}x^{M-u}$. Taking logarithms,
$dH-\alpha d(k_1-u)\le wmd-(\alpha-1)d(M-u)$, that is,

$$
k_1\ge pM+(1-p)u+\frac{H-wm}\alpha . \tag{2.5}
$$

By (2.4) and (2.5), $(1-p)u\le2wm/\alpha$, so $u\le2wm$, and

$$
pM+\frac H\alpha-2wm\ \le\ D_0\ \le\ pM+\frac H\alpha+wm . \tag{2.6}
$$

**Two orders.** Let $(P_i,A_i)$, $u_i$, $D_i$ be the reduced pair, its
shift and its degree at the order $M_i$. The polynomial
$P_1A_2-P_2A_1=(P_1-SA_1)A_2-(P_2-SA_2)A_1$ is divisible by $X^\mu$
with $\mu=\min(M_1-u_1,M_2-u_2)\ge(0.99-2w)m$. Its degree is at most

$$
D_1+D_2\le1.99\,pm+\frac{2H}\alpha+2wm
\le(0.73446+0.25251+0.0002)\,m<0.9872\,m<\mu .
$$

So $P_1A_2=P_2A_1$. Two coprime pairs with nonzero second entries on
one line differ by a constant factor, so $D_1=D_2$. But by (2.6),
$D_2-D_1\ge p(M_2-M_1)-3wm=(p/100-3w)m>0$. This contradiction proves
clause (a). $\blacksquare$

## 3. The local floor

**Proof of (b).** Let $N\ge2^{1000}$, $L=\log_2N$, and
$N\ge5(1+b(n))$. Suppose $e=E_N(n)\le L/100$.

*The grid.* Divide the cube $[0,1)^e$ into $Q^e$ boxes of side $1/Q$
and take the fractional parts of the points
$(i\cdot100s_j/N)_{j<e}$ for $0\le i\le Q^e$: two of them lie in one
box. So there are integers $1\le k\le Q^e$ and $l_j$ with
$|100k\,s_j/N-l_j|\le1/Q$; for $e=0$ take $k=1$. Put $m=100k$. Then
$100\le m\le100\cdot2^{20e}\le100\,N^{1/5}$ and $0\le l_j\le m$. Put
$d=\lfloor N/m\rfloor$, so that $d\ge2^{4L/5}/200$. Then

$$
\frac md\le20000\cdot2^{-3L/5}<2^{-40},\qquad
\frac{L+10}d\le200\cdot2^{-7L/10}<2^{-40}, \tag{3.1}
$$

the second because $L+10\le2^{L/10}$ for $L\ge1000$. Write
$s_j=dl_j+r_j$. Then $|r_j|\le(N/m)/Q+l_j(N/m-d)\le(d+1)/Q+m\le2d/Q$,
by (3.1). Let $R$ be the largest $|r_j|$, and 0 if $e=0$.

*The data.* Put $B=6^R$, $Z=B(n+1)$ and
$S(X)=\sum_{j<e}B\,3^jq^{r_j}X^{l_j}$. The coefficient
$B3^jq^{r_j}=2^{R+r_j}3^{R+j-r_j}$ is a positive integer, at most
$9^R3^e$. So $S$ has integer coefficients in $[0,2^\beta]$ with
$\beta=\lceil4R+2e+\log_2(e+1)+1\rceil$, and degree at most $m$. With
$x=q^d$, $S(x)=B\sum_j3^jq^{s_j}$, and by Lemma 1.1

$$
Z+S(x)=B\,2^N3^{-(N-e)}z_N\in2^N\mathbb Z_{(2)}\subset2^{dm}\mathbb Z_{(2)} .
$$

*The sizes.* By (3.1) and $2e+\log_2(e+1)+2\le L+10$,
$\beta/d\le8/Q+2^{-40}$. With $\log_2(2m+2)\le L+10$ and
$m\ge100$,

$$
\frac{K+\beta+\log_2(4(m+1))+2}{md}\le\frac{8.08}Q+4\cdot2^{-40}<w .
$$

And $\log_2Z\le(1+\alpha)R+b(n)$, with $b(n)<N/5<m(d+1)/5$, so
$H\le m(0.2+0.2/d)+2(1+\alpha)/Q\le0.2001\,m$.

These are data as in (0.1), which clause (a) excludes. So
$e>L/100$. $\blacksquare$

## 4. The sum over one orbit

**Lemma 4.1.** For $n\ge1$ and $s\ge0$,
$b(T^s(n))\le1+b(n)+(\alpha-1)s$.

*Proof.* $T(x)+1\le\tfrac32(x+1)$ for every $x\ge1$, so
$T^s(n)+1\le(3/2)^s2^{b(n)}$. $\blacksquare$

**Proof of (c).** Let $s\ge U$, and put $y=T^s(n)$. By Lemma 4.1 and
$2+b(n)\le s/100$,

$$
5(1+b(y))\le5\bigl(\tfrac1{100}+\alpha-1\bigr)s<3s ,
$$

and $3s\ge2^{1000}$. By (b) for the start $y$ and $N=3s$, the orbit of
$n$ has more than $(\log_2(3s))/100$ even terms at the positions of
$[s,4s)$.

Put $a=\log_2U$. If $t<U$ the right side of (c) is at most 0. Let
$t\ge U$ and $J=\lfloor(L_t-a)/2\rfloor$, so that $4^JU\le t$ and
$a+2J>L_t-2>0$. The intervals $[4^jU,4^{j+1}U)$, $j<J$, are disjoint
and lie below $t$, so

$$
E_t(n)\ge\frac1{100}\sum_{j<J}\bigl(a+2j+\log_23\bigr)
=\frac{(a+2J)^2-a^2}{400}+\frac{(\log_23-1)J}{100}
\ge\frac{(L_t-2)^2-a^2}{400}.
$$

$\blacksquare$

**Proof of (d).** For fixed $n$, $U$ is fixed and $L_t=\log_2t$ tends
to infinity. For the second form, $(L-2)^2\ge L^2/2-4$ for every real
$L$, and $\log_2U\le1000+\log_2(2+b(n))$ because
$\log_2100<1000$. $\blacksquare$

## 5. What was checked by program

The [[theory/g2_divergence/L13534_squared_log_even_step_floor/evidence/_index|evidence]]
checks Lemma 1.1 on real orbits in exact rationals; the grid of section
3 on pseudo-random positions; Lemmas 2.2 and 2.3 on pseudo-random
polynomials, by exact linear algebra; the 2-adic and real sizes of
Lemma 2.4 on the same; every numerical inequality of sections 2 to 4,
those at $N=2^{1000}$ included, in exact or ball arithmetic; the
identity of the sum in section 4; and two controls. It also counts
even steps at computable sizes, where the claim says nothing. For the
remark of section 7 it checks the deterministic steps of Proposition
7.1 and of Lemma 7.2 in exact rationals, and it shows a pseudo-random
set with a smaller constant as data; the set of the proposition is not
computed.

## 6. What the argument uses, and what it does not give

**Uses.** Nothing from outside this page. Positivity enters once,
through $Z+S(x)\ge Z$ in the real numbers, for (2.5). Integrality
enters once, in Lemma 2.4: the value of a pair has a power of 3 as
denominator because $Z$ is an integer. The small number of even terms
enters once, for the grid: $Q^e\le N^{1/5}$.

**Does not give.**

- **Nothing below $2^{1000}$ steps.** Clause (b) starts there, and the
  floor of (c) is positive only for $t>4U\ge2^{1002}$.
- **No linear floor, and no power of $t$.** By its construction the
  argument sees at most $(\log_2N)/100$ even terms in a segment of $N$
  steps. Section 7 shows that no other choice of windows and grids
  takes it past the order $(\log t)^2$.
- **Nothing for a start that is long against the segment.** Clause (b)
  needs $N\ge5(1+b(n))$; the method needs $N$ above
  $2(1+b(n))/(2-\alpha)=4.82\ldots(1+b(n))$, and a start $2^N-1$ has
  no even term among its first $N$.
- **Nothing for negative starts or for walks that are not orbits.**
  The start $-3$ has two even terms for ever; there the sum of Lemma
  1.1 is 0.
  [[theory/g2_divergence/L13555_squared_log_floor_two_sided_walks_and_rationals/_index|L13555 (tier 0) proves the floor for positive rationals with odd denominator and for walks of positive integers that may subtract one before halving]],
  by this argument with a loss and a denominator.

## 7. The reach of the argument

The floor of clause (c) has the order $(\log t)^2$. This section shows
that the argument of section 3 gives no larger order, whatever the
windows, the grids and the labels. It is a statement about the
hypotheses that section 3 feeds to clause (a). It is not a statement
about orbits.

**Proposition 7.1 (a sparse set that no grid fits).** There are a set
$P$ of nonnegative integers and constants $C$ and $N_0$ such that:

- **(i)** $|P\cap[0,t)|\le C\ln^2(t+2)$ for every $t\ge0$;
- **(ii)** for every integer $N\ge N_0$, every integer $0\le s\le4N$,
  every real $d$ with $32\le d\le N$ and every real $a$, at least 16
  members of $P\cap[s,s+N)$ are at distance at least $d/4$ from the
  grid $s+a+d\mathbb Z$;
- **(iii)** for the same $N$ and $s$, each of the eight intervals
  $[s+iN/8,\,s+(i+1)N/8)$, $0\le i<8$, holds a member of $P$.

*Proof.* Select each integer $i\ge0$ independently with probability
$p_i=\min(1,\,1200\ln(i+2)/(i+2))$. Since $\ln x/x$ decreases for
$x\ge e$, for large $N$ every $i<5N$ has $p_i\ge200\ln N/N$.

*One grid.* Fix an integer $0\le s\le4N$ and reals $31\le d'\le N$ and
$a'$. In the first $\lfloor N/d'\rfloor d'\ge N/2$ of the window
$[s,s+N)$, the real numbers at distance at least $d'/3$ from
$s+a'+d'\mathbb Z$ have total length a third, so at least $N/6$, in at
most $N/d'+1$ intervals. So at least $N/6-N/31-1\ge N/10$ integers of
the window are that far from the grid, for $N\ge31$. Let $X$ be the
number of them that are selected; its mean $\mu$ is at least $20\ln N$.
By independence $\mathbb E\,2^{-X}=\prod(1-p_i/2)\le e^{-\mu/2}$, so

$$
\Pr(X\le15)\le2^{15}\,\mathbb E\,2^{-X}\le2^{15}N^{-10}.
$$

*A mesh of grids.* Take $d'$ among the multiples of $1/(100N)$ in
$[31,N]$, $a'$ among the multiples of $1/4$ in $[0,N+1]$, and every
$s$: at most $2500N^4$ triples for large $N$. The sum over $N$ of
$2500N^4\cdot2^{15}N^{-10}$ converges, so with probability one, for
every large $N$ every triple of the mesh has $X\ge16$.

*Every grid.* Let $32\le d\le N$ and $a$ be real; reduce $a$ to
$[0,d)$. Let $d'$ be the largest value of the mesh with $d'\le d$, and
$a'$ the nearest multiple of $1/4$ to $a$. For an integer $x$ of the
window let $g=s+a+kd$ be a nearest point of the grid; then
$|k|\le N/d+2$, and $g'=s+a'+kd'$ has
$|g-g'|\le\tfrac18+(N/d+2)/(100N)<\tfrac14$. So if $x$ is at distance
at least $d'/3$ from the grid of the mesh, its distance from
$s+a+d\mathbb Z$ is at least $d'/3-\tfrac14\ge d/4$, because
$d\ge32$. This gives (ii).

*The eighths.* An eighth of a window holds at least $N/9$ integers,
and none is selected with probability at most
$\exp(-(N/9)\cdot200\ln N/N)\le N^{-22}$. There are $8(4N+1)$ eighths
for each $N$, so (iii) holds for every large $N$ with probability one.

*The count.* The mean $\mu_j$ of $Y_j=|P\cap[0,2^j)|$ is at most
$c_1(j+1)^2$, for an absolute $c_1$, and
$\mathbb E\,2^{Y_j}=\prod(1+p_i)\le e^{\mu_j}$. So
$\Pr(Y_j>C(j+1)^2)\le e^{(c_1-C\ln2)(j+1)^2}$, which is summable in
$j$ when $C>c_1/\ln2$. With probability one $Y_j\le C(j+1)^2$ for every
large $j$, and (i) follows with a larger constant. Fix one set $P$ in
the intersection of the three events. $\blacksquare$

**Lemma 7.2 (no grid).** Let $N\ge N_0$ and $0\le s\le4N$. Give each
member of $P\cap[s,s+N)$ a point of a grid $s+a+d\mathbb Z$, with any
real $d\ge1$ and $a$. Let $e$ be the number of members and $R$ the
largest distance from a member to its point. Then
$4R+2e\ge\min(d,N)$.

*Proof.* If $32\le d\le N$, by (ii) a member is at distance at least
$d/4$ from every point of the grid, so $4R\ge d$. If $d<32$, by (ii)
$e\ge16$, so $2e>d$. Let $d>N$ and suppose $R<N/4$. Take one member in
each eighth, by (iii). Two members with different points are more than
$d-2R>N/2$ apart, and neighbours among the eight are less than $N/4$
apart, so the eight have one point. Then they lie within $2R<N/2$ of
each other, while the first and the last are at least $3N/4$ apart.
So $4R\ge N$. $\blacksquare$

**Corollary 7.3.** There is $s_1\ge4N_0$ with the following property.
Let $n\ge1$, $s\ge0$ and $N\ge1$ be integers such that the even terms
of $n$ at positions below $s+N$ are exactly at the members of $P$ below
$s+N$. Suppose that $s\ge s_1$, or that $s\le4N$ and $N\ge N_0$; this
leaves out finitely many pairs $(s,N)$. Then no choice of integers
$m\ge1$ and $d\ge1$ with $dm\le N$ and of labels $l_j$ makes the data
of section 3 for the window $[s,s+N)$ satisfy the hypotheses of clause
(a).

*Proof.* Let $y=T^s(n)$; section 3 takes $Z=6^R(y+1)$ and
$\beta\ge4R+2e$. In the coordinate $x+1$ an odd term multiplies by
$\tfrac32$ and an even term by more than $\tfrac12$, so by (i)

$$
\log_2(y+1)\ge1+(\alpha-1)s-\alpha\,|P\cap[0,s)|\ge s/4
$$

for $s\ge s_1$, with $s_1$ large; take $s_1\ge4N_0$. If $s\le4N$, then
$N\ge N_0$ in both cases of the hypothesis, and Lemma 7.2 for the grid
$s+d\mathbb Z$ gives $4R+2e\ge\min(d,N)=d$. So $K\ge m\beta\ge md$,
and the hypothesis $K+\beta+\log_2(4(m+1))+2\le md/10^4$ fails. If
$s>4N$, then $s\ge s_1$ and $\log_2Z\ge s/4>N\ge dm$, so the
hypothesis $\log_2Z\le0.2001\,md$ fails. The pairs left out have
$s<s_1$ and $N<\max(N_0,s_1/4)$. $\blacksquare$

So for all but finitely many windows, the argument of section 3 cannot
show that a start leaves the word that is even exactly on $P$,
whatever is added over windows; and that word has at most
$C\ln^2(t+2)$ even positions below $t$. For each $t$ some positive
integer follows it up to $t$, by the correspondence between residues
modulo $2^t$ and words of $t$ parities, which is clause (A) of
[[theory/g0_cycles/L118_joint_local_blindness/_index|L118]];
nothing says that this integer is small. (This is the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.) Only this sentence of the
remark uses another claim.

**What this does not say.**

- **Nothing about orbits.** It does not say that a start follows $P$
  for a time that is long against its bit length. A uniform linear
  floor for the even steps would forbid it.
- **Nothing about a finer use of the pairs.** The reduced pairs of
  section 2 may have smaller heights or larger valuations than the
  allowances $K$ and $\beta$ bound. The corollary concerns the
  hypotheses of clause (a) as section 3 supplies them: the allowance
  $4R+2e$ against the spacing, and the height of the start.
- **No explicit set.** $P$ comes from a count of probabilities, and
  $C$, $N_0$ and $s_1$ are not computed.
