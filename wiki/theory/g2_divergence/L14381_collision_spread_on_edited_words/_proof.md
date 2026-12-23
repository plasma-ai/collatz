---
name: theory/g2_divergence/L14381_collision_spread_on_edited_words/_proof
desc: |
  A short integer orbit determines an extra digit modulo nine.
  Shift correlations give the required product for every phase.
  A rounded cyclic inverse would turn small spread into an
  unedited collision, which the coefficient box excludes.
tags: []
sources: []
created: 2026-12-23T00:41:38Z
updated: 2026-12-23T00:41:38Z
---

# theory/g2_divergence/L14381_collision_spread_on_edited_words/_proof

***

Use the notation of [[theory/g2_divergence/L14381_collision_spread_on_edited_words/_index|L14381]].
The starting point is the collision box of
[[theory/g2_divergence/L13773_block_collision_reduction_of_the_two_block_problem/_index|L13773(a)]].
Indeed $9^k$ vectors in $\{0,\ldots,8\}^k$ give fewer than $9^k$
residues of $A(B)$ modulo $D$. Subtract two with the same residue.
For any nonzero difference $c$ with first nonzero index $h$,
$J(c)/9^h\equiv8^{k-1-h}c_h\not\equiv0\bmod9$.

## 1. The cyclic inverse

For any integer list $B$ of length $k$ the unique real cyclic
solution of $9z_h-8z_{h+1}=B_h$ is
$$
 z_h=\frac19\sum_{i\ge0}r^i B_{(h+i)\bmod k},\qquad r=8/9.
$$
In particular $Dz_0=A(B)$. Every $Dz_h$ is integral by rotation.
If $z_0$ is integral, the denominator of $z_h$ also divides $8^h$
by the recurrence, so $z_h$ is integral since $D$ is odd.
On leaving a maximum $M$ of a nonconstant integral solution the
corresponding $B_h$ is at least $M+8$. On leaving a minimum $m_0$
it is at most $m_0-8$. Thus the spread is at least $17$ unless
the solution and hence the list are constant.

For $w=110000101110010$, constant $B$ would require
$B_{h+1}-B_h=0$ for $0\le h<7$. The first four equations give
$$
 c_1=c_5-c_6+c_7,\quad c_0=c_4-c_5+c_6,\quad
 c_3=c_4-c_5,\quad c_2=c_7-c_5.
$$
The other three then give
$$
 c_4+c_5=2c_6,\quad c_4-4c_5+2c_6+c_7=0,\quad
 -2c_4+2c_5-c_6=0.
$$
Thus $c=(c_6/4)(2,10,4,-2,3,5,4,9)$. The vector in parentheses
is primitive and its largest entry is $10$, excluding every
nonzero integral multiple. On the other hand,
$$
 c=(3,-2,6,6,-8,3,6,1),\qquad B=(7,7,-1,16,7,-1,8,16)
$$
give $z=(7,7,7,8,7,7,8,8)$. This collision attains $17$ and
passes since $J(c)=50169705$ and $9H(c)=315$.

## 2. The two word evaluations

For the edited word take $k\ge3$. In arithmetic modulo $D$,
both $8$ and $9$ are units and $r^k=1$. The unedited block starting
at $j$ has $A$-value congruent to $9^{k-1}r^{-j}P_e(r)$. The
changes to $A(B)$ sum to $9^{k-1-d}B'$ where
$$
 B'=\sum_{0\le j\le i\le d}c_j\delta_i 8^{i-j}9^{d-i+j}.
$$
Hence $|B'|\le M_d$ and $B'\equiv8^d\delta_dc_0\bmod9$.
Multiply the collision congruence by $9^d r^{k-1} P_u(r^{-1})$.
Using $J(v)=8^{k-1}P_v(r^{-1})$ and the congruence defining $Q$
modulo $D$ gives, for some integer $n$,
$$
 nD-B'J(u)=9^d QJ(c).                                           \tag{3}
$$
This identity needs only that one congruence on $Q$.

## 3. Recovering one extra digit

Suppose $N,\ell$ satisfy the bounds in (a) and $8^N\mid Q$. Take
integers $n,b,T$ with $0<|b|<9^\ell$, $9\nmid b$ and
$$
 nD-bJ(u)=9^d QT,\qquad |9^d QT|<8^{k-1}.                      \tag{4}
$$
We show that some bit $\beta_d$ satisfies
$$
 QT\equiv b\,8^{k-1-d}(\beta_d-u_d)\pmod9.                     \tag{5}
$$
Simultaneously negating $n,b,T$ preserves (4) and (5), so take
$b>0$. Write $v_i=u_{(k-1-i)\bmod k}$. Let $p_i$ solve
$8p_{i+1}=9p_i-v_i$ cyclically. Section 1 gives $p_0=J(u)/D$,
$0\le p_i\le1$ and $Dp_i$ integral. Starting at $y_0=n$, set
$8y_{i+1}=9y_i-bv_i$. Then
$$
 y_i-bp_i=(9/8)^i\,9^d QT/D.
$$
Through $i=N$ the denominator of $y_i$ divides $D$ by $8^N\mid Q$,
and divides $8^i$ by construction. Thus $y_i$ is integral. Since
$i\le k-1$, the right side has magnitude below $9^{k-1}/D<1$.
It follows that $0\le y_i\le b$.

For each $i\ge\ell$ through $N$, iteration shows that the last
$\ell$ bits fix $8^\ell y_i$ modulo $9^\ell$, so they determine
$y_i$ exactly in $[0,b]$. Among $y_\ell,\ldots,y_N$ two coincide,
since $N-\ell+1>2^\ell$. An integer state has at most one integral
predecessor with a binary digit. Indeed $8y_i+bv_{i-1}$ must be
divisible by nine and $9\nmid b$. Following the equal states
backward to date zero therefore gives $y_0=y_j$ for some $j>0$.
Repeat this loop backward and let $\beta_i$ be its digit on the
step from $y_{-i-1}$ to $y_{-i}$.

Iterating $9y_{-i-1}=8y_{-i}+b\beta_i$ through $i=d$ gives
$$
 8^{d+1}n+b\sum_{i=0}^d 8^{d-i}9^i\beta_i\equiv0\pmod{9^{d+1}}.
$$
Multiply by $8^{k-1-d}$ and use $D\equiv-8^k\bmod9^{d+1}$.
Subtracting $bJ(u)$ now yields
$$
 9^d QT\equiv b\sum_{i=0}^d8^{k-1-i}9^i(\beta_i-u_i)
       \pmod{9^{d+1}}.
$$
A first differing index $i<d$ would give the right side valuation
$2i+v_3(b)<2d$ at three. Thus all those digits agree. Dividing
by $9^d$ proves (5).

## 4. Collision size and the initial integer

Suppose first $c_0\ne0$. Then $9\nmid B'$. If (1) failed, (3)
would give (4) with $b=B'$ and $T=J(c)$. In (5) reduce $B'$ and
$J(c)$ modulo nine, obtaining
$$
 8^{k-1}c_0\bigl(Q-\delta_d(\beta_d-u_d)\bigr)\equiv0\pmod9.
$$
Even for $c_0=\pm3,\pm6$, the bracket vanishes modulo three.
But $\delta_d(\beta_d-u_d)$ is either zero or
$\delta_d(1-2u_d)$, and (a) requires the third residue. This proves
(1) when $c_0\ne0$.

It remains to handle a first nonzero index $h>0$.
If $h>d$, then $B'=0$ and
$D\mid QJ(c)$, with $QJ(c)\ne0$, proving (1). Otherwise shift
$c$ left by $h$ and pad it with zeros at the right. Shift $w$ left
by $h$ and fill the unused end periodically. This preserves the
collision since only the padded coefficients see new letters.
Rotate both $e,u$ to begin at $h$. Their polynomial values at
$r,r^{-1}$ gain factors $r^{-h},r^h$ modulo $D$, and their relevant
index is now $d-h$ with unchanged last flip. The same $\ell,N,Q$
work since $M_{d-h}\le M_d$. The shifted evaluation is $r^h J(c)$,
so the proved bound for it implies (1).

Now let $X\ge2$ follow $w$. All steps strictly increase the state.
At $d+1$ and $k+d+1$ the next $k-2-d$ digits agree. Subtracting
the iterated recurrences and using coprimality gives a positive integer
$$
 a=\frac{X_{k+d+1}-X_{d+1}}{8^{k-2-d}}.
$$
Subtracting at $k+d$ and $d$ gives $8^{k-1-d}a\equiv\delta_d\bmod9$.
Follow the first $d+1$ steps backward from $X_{d+1}$ with the
unedited digits to a rational $Z_0$. Then $9^{d+1}Z_0$ is integral.
The $d+1$ digits from $X_k$ are the same unedited digits, so
$$
 X_k-Z_0=r^{d+1}8^{k-2-d}a=\frac{8^{k-1}a}{9^{d+1}}.
$$
The full unedited word from $Z_0$ ends at $X_k$. Thus
$8^k(X_k-Z_0)=DZ_0-9^{k-1}P_e(r)$. Multiply by $9^{d+1}$ and
reduce modulo $D$ to get
$$
 9^{k+d}P_e(r)\equiv-8^{2k-1}a\pmod D .
$$
Multiply by $P_u(r^{-1})$ and divide by $8^k\equiv9^k$. This gives
$nD-aJ(u)=9^d Q$. Under the strict size hypothesis in (a), if
$a<9^\ell$ then (5) with $b=a,T=1$ and the residue of $a$ give
$Q\equiv\delta_d(\beta_d-u_d)\bmod9$, impossible modulo three.
Consequently $a\ge9^\ell$, and (2) follows from
$$
 8^{k-2-d}a<X_{k+d+1}\le(9/8)^{k+d+1}X.
$$

## 5. Evaluations in every phase

Each shift gives the nonzero linear form $x\mapsto L(g^j x)$.
Any two distinct shifts modulo $k$ are linearly independent over
$\mathbb F_2$, since their difference is $L$ composed with
multiplication by a nonzero field element.
Thus each shift has weight $2q$ on the nonzero field
elements and its dot product with any other shift is $q$. In
particular
$$
 P_e(r)P_e(r^{-1})\equiv q\left(1+\sum_{i<k}r^i\right)
 \equiv q\pmod D ,
$$
since $1-r=1/9$ is a unit. Take $u=e,Q=q$ in (3).

For $d=0$ and $c_0\ne0$ orient $c$ so that $B'=|c_0|$. As
$8\mid q$, reducing (3) modulo eight gives
$n\equiv B'e_{k-1}\bmod8$. No $0<n<B'\le8$ is possible.
Both symbols occur, so $J(e)$ and $D-J(e)$ are each at least
$8^{k-1}$. Hence $q|J(c)|\ge8^{k-1}$. If $c_0=0$, then
$D\mid J(c)$ since $q$ is a power of two. This suffices too.
The inequality $8^{k-1}>72kq=18k(k+1)$ holds at $k=7$ and then
persists by the ratios of successive terms.

For odd $m$, $q\equiv-1\bmod3$ and $(1-2u_d)\delta_d=1$.
The specified $N$ gives $8^N\mid q$ and $\ell+2^\ell\le N$ for
large $m$. Also $M_d\le72(d+1)9^d$ by geometric summation. For
$d\le(1-\eta)\log_2 m$ this is $o(9^\ell)$ since
$\ell-d\ge\eta\log_2 m-O(1)$. As $k=2^m-1$, we have
$72k\,9^dq<8^{k-1}$ eventually, uniformly in this range.
Finally $9^\ell$ has order $m^{\log_2 9}$. This proves (b).

## 6. Spread in every phase

Write $B_h^*=\sum_j c_j e_{(h+j)\bmod k}$, and let $R$ be its
spread. The matrix taking $c$ to $B^*$ has constant row and column
sums $2q$ and Gram matrix $q(I+\mathbf1\mathbf1^t)$ by Section 5.
Applying it to $c-\bar c\mathbf1$ gives
$$
 q\sum_j(c_j-\bar c)^2
 =\sum_h(B_h^*-\overline{B^*})^2\le kR^2 .
$$
Round $\bar c$ to $t$ using a fixed tie rule. The number $s$ of
exceptions $c_j\ne t$ is at most $4kR^2/q\le16R^2$.

Suppose $R\le\sqrt{m/\ln m}/20$. Define on the field
$$
 f(x)=2qt+\sum_j(c_j-t)L(g^jx),\qquad b=\lceil20\ln m\rceil.
$$
Then $f(g^h)=B_h^*$. Let $Z(x)$ be the nearest integer, with the
same tie rule, to
$$
 2qt+\frac19\sum_{i=0}^{b-1}r^i(f(g^ix)-2qt).
$$
Only $B_0,\ldots,B_d$ can differ from $B^*$, by at most $8(d+1)$
each. Thus $|B_h-2qt|\le16s+8(d+1)$. In the cyclic inverse of
Section 1 the omitted centered tail is bounded by
$(16s+8(d+1))r^b=o(1)$, since $\ln(9/8)>1/9$. Wherever the
$b$ consecutive indices starting at $h$ avoid $[0,d]$ cyclically,
rounding therefore recovers the integer $Z(g^h)=z_h$ of the edited
collision.

The identity $9Z(x)-8Z(gx)=f(x)$ can consequently fail at only
$O(b+d+1)$ field points. But its truth depends on at most $s(b+1)$
binary linear forms, those at the exceptional indices and their next
$b$ shifts. For large $m$ this is at most $9m/10$, since
$s\le m/(25\ln m)$. Each realized pattern has at least $2^{m/10}$
preimages by linear algebra. A single failure would exceed the bound
on the number of failures. Thus the identity holds everywhere.

This gives an integral cyclic solution for $B^*$, hence also an
unedited collision. Section 5 gives $D\mid qJ(c)$ and therefore
$D\mid J(c)$. Apply Section 1 to the reversed list of coefficients,
whose $A$-value is $J(c)$. Its spread is at most $16$, so it must
be constant. In particular $c_0\ne0$. Subtraction of the two
collisions gives $D\mid9^{k-1-d}B'$, impossible since
$0<|B'|\le M_d<D$ for all large $m$ in this range.

Thus $R>\sqrt{m/\ln m}/20$. The edited spread decreases by at most
$16(d+1)$, or by at most $8$ when only $B_0$ changes. This proves (c).
