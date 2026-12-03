---
name: theory/g1_tower/L13544_uniform_ramp_suffix_floor/_proof
desc: |
  The proof of L13544. The reset of one run and its telescope along a
  segment of 2n runs give a polynomial with a rational point of high
  2-adic order; the strict convexity of the exponents makes a Hankel
  determinant nonzero for every tape, so the rows of order 2n have
  degree at least n and two of them have independent values; a row
  with bounded coefficients then gives a nonzero integer divisible by
  a large power of 2; and a reduced basis of the lattice of a longer
  word carries the bound to every later order.
tags: []
sources: []
created: 2026-12-02T22:45:00Z
updated: 2026-12-02T22:45:00Z
---

# theory/g1_tower/L13544_uniform_ramp_suffix_floor/_proof

[[theory/g1_tower/L13544_uniform_ramp_suffix_floor/_index|..]]

This page proves
[[theory/g1_tower/L13544_uniform_ramp_suffix_floor/_index|L13544]].
It is author-recorded. It uses one claim,
[[theory/g2_divergence/L4787_polynomial_approximation_module/_index|L4787 (tier 0), for the basis of the module of rows]],
by its statement, in section 3. Everything else is on the page.

Throughout $q=2/3$, $\alpha=\log_23<8/5$ (because $3^5<2^8$), and
$\mathbb Z_{(2)}$ is the ring of rationals with odd denominator. A
rational $x\in\mathbb Z_{(2)}$ takes the odd step $x\to(3x+1)/2$ when
its numerator is odd and the even step $x\to x/2$ when it is even.

## 1. The segment and its identity

Fix $s\ge1$, bits $w_j\in\{0,1\}$ and $n\ge1$. The **segment** is the
word of the $2n$ runs $1^{d_j}0$ for $s\le j<s+2n$, with
$d_j=4j+5+w_j$: run $j$ is $d_j$ odd steps and one even step. Put

$$
B_j=\sum_{i<j}w_{s+i},\qquad u_j=2j^2+3j+B_j,\qquad U_j=4sj+u_j,\qquad
c_j=2^{j-1}q^{u_j},\qquad X_0=q^{4s}.
$$

$U_j$ is the number of odd steps in the first $j$ runs of the
segment.

Let $x_0\in\mathbb Z_{(2)}$ write the segment, let $x_i$ be the value
after $i$ runs, and $z_i=1+x_i$. In the coordinate $z$ an odd step is
$z\to3z/2$ and an even step is $z\to(z+1)/2$. So one run of length
$d$ gives $z_{i+1}=((3/2)^dz_i+1)/2$, that is

$$
z_i=2q^dz_{i+1}-q^d .
$$

Applying this $k$ times,

$$
z_0+\sum_{j=1}^k2^{j-1}q^{U_j}=2^kq^{U_k}z_k ,
$$

and with $q^{U_j}=q^{u_j}X_0^j$, at $k=2n$:

$$
z_0+\sum_{j=1}^{2n}c_jX_0^j=2^{U_{2n}+2n}3^{-U_{2n}}z_{2n}.          \tag{1.1}
$$

The right side and the last term on the left have valuation at least
$U_{2n}+2n-1\ge8sn$ at 2. Let $B=3^{u_{2n}}$ and

$$
F(X)=B\sum_{j=1}^{2n-1}c_jX^j ,
$$

a polynomial with integer coefficients, since $u_j\le u_{2n}$. For
$x_0=p/b$ in lowest terms with $b>0$ odd, $z_0=(p+b)/b$, and (1.1)
gives

$$
bF(X_0)+B(p+b)\in2^{8sn}\mathbb Z_{(2)}.                              \tag{1.2}
$$

## 2. A Hankel determinant that does not vanish

**Lemma 2.1.** For every tape and every $n\ge1$,
$\det[c_{1+i+j}]_{0\le i,j<n}\ne0$.

*Proof.* The valuation of $c_j$ at 2 is
$\varphi(j)=2j^2+4j-1+B_j$, and

$$
\varphi(j+1)-2\varphi(j)+\varphi(j-1)=4+w_{s+j}-w_{s+j-1}\ge3 ,
$$

so $\varphi$ is strictly convex. The term of the determinant for a
permutation $\sigma$ has valuation $\sum_i\varphi(1+i+\sigma(i))$.
The arguments $1+i+\sigma(i)$ have the sum $n^2$. If they are not all
equal, two of them, $a<a'$, have $a+1\le a'-1$, and replacing them by
$a+1$ and $a'-1$ lowers the sum of the values of $\varphi$. So the sum
is least exactly when every argument is $n$, that is for
$\sigma(i)=n-1-i$ alone. One term has the least valuation, so the
determinant is not zero. $\square$

A **row** of order $2n$ is a pair $(P,Q)$ of rational polynomials with
$QF-P$ divisible by $X^{2n}$; its degree is the larger of the two
degrees.

**Lemma 2.2.** There is no nonzero row of order $2n$ and degree at
most $n-1$.

*Proof.* For such a row the coefficients of $X^t$ in $QF$ vanish for
$n\le t<2n$. With the coefficients of $Q$ in the opposite order these
$n$ equations have the matrix $B[c_{1+i+j}]_{0\le i,j<n}$, so $Q=0$
by Lemma 2.1, and then $P=0$. $\square$

## 3. Two rows with independent values

By L4787, with $m=2n$: the rows of order $2n$ form a module over
$\mathbb Q[X]$ with a basis $V_1,V_2$ whose determinant is $X^{2n}$
and whose degrees $\delta_1,\delta_2$ add to $2n$; and the rows of
degree at most $n$ are the combinations $P_1V_1+P_2V_2$ with
$\deg P_i\le n-\delta_i$. By Lemma 2.2 both degrees are at least $n$,
so $\delta_1=\delta_2=n$, and the rows of degree at most $n$ are the
rational span of $V_1$ and $V_2$. Their values $V_1(X_0)$ and
$V_2(X_0)$ are independent in $\mathbb Q^2$, because the determinant
is $X_0^{2n}\ne0$. So evaluation at $X_0$ maps the rows of degree at
most $n$ onto $\mathbb Q^2$, and the linear form

$$
\lambda(P,Q)=bP(X_0)+B(p+b)Q(X_0),
$$

which is not zero because $b>0$, is not zero on some member of any
basis of these rows.

## 4. A bounded basis and the integer

The rows of order $2n$ and degree at most $n$ are the solutions of
$2n$ linear equations in $2n+2$ unknowns with integer coefficients.
Since $u_{2n}\le8n^2+8n$, each coefficient of $F$ is at most
$2^{2n-1}3^{u_{2n}}\le2^{16n^2+18n}$ in absolute value. Cramer's rule
on a nonzero minor of maximal size gives a basis of rows with integer
coefficients of absolute value at most

$$
2^J,\qquad J=2n\bigl(16n^2+18n+\log_2(2n)\bigr).
$$

Take a member $(P,Q)$ of this basis with $\lambda(P,Q)\ne0$, and put

$$
I=3^{4sn}\lambda(P,Q).
$$

It is a nonzero integer, because $P$ and $Q$ have degree at most $n$
and $X_0=2^{4s}/3^{4s}$. Writing

$$
\lambda(P,Q)=b\,(P-QF)(X_0)+Q(X_0)\bigl(bF(X_0)+B(p+b)\bigr),
$$

the first term is divisible by $X_0^{2n}$ and the second lies in
$2^{8sn}\mathbb Z_{(2)}$ by (1.2). So $2^{8sn}$ divides $I$, and
$|I|\ge2^{8sn}$. On the other hand $0<X_0<1$, so
$|I|\le3^{4sn}(n+1)2^JB\,(|p+b|+b)$. Hence

$$
\log_2(|p+b|+b)\ \ge\ 4(2-\alpha)sn-J-\log_2B-\log_2(n+1).           \tag{4.1}
$$

## 5. Clauses (a) and (b)

Let $s\ge1600$ and $n=\lfloor\sqrt s/20\rfloor$. Then $n\ge2$,
$s\ge400n^2$, $n\ge\sqrt s/40$ and $2n\le s$. With
$\log_2(2n)\le n^2$, $\log_2(n+1)\le n$ and
$\log_2B\le\tfrac85(8n^2+8n)$,

$$
J+\log_2B+\log_2(n+1)\le34n^3+49n^2+14n<97n^3\le\tfrac{97}{400}\,sn ,
$$

and $4(2-\alpha)>8/5$. So (4.1) gives
$\log_2(|p+b|+b)>sn\ge s^{3/2}/40$. This is clause (a). For a positive
integer $x$, $p=x$ and $b=1$, and $|p+b|+b=x+2$: clause (b). The
proof never used the sign of $p$, nor what follows the last even step.

## 6. Clause (c): every later order

Let a word of $E+1$ letters begin with the segment, with
$E\ge T+sn$, $T=U_{2n}+2n$ the length of the segment. Let $x$ be a
rational in $\mathbb Z_{(2)}$ that writes the word, $z=1+x$, and

$$
\Lambda_E=\{(a,c)\in\mathbb Z^2:\ a+cz\equiv0\pmod{2^E}\}.
$$

It is a lattice of determinant $2^E$.

*Every nonzero vector is long.* Let $(a,c)\in\Lambda_E$ with $c\ne0$,
$g=\gcd(a,c)$ and $2^e$ the power of 2 in $g$. If $e>E-T$ then
$|a|+|c|\ge2^e>2^{sn}$. Otherwise $(a,c)/g$ satisfies the congruence
modulo $2^T$ and is primitive, so $c/g$ is odd, and the rational
$x'=-a/c-1$ has $x'\equiv x\pmod{2^T}$. The first $T$ parities of a
rational in $\mathbb Z_{(2)}$ depend only on its class modulo $2^T$,
so $x'$ writes the segment, and clause (a) gives
$(|a|+|c|)/g>2^{sn}$. A vector with $c=0$ has $|a|\ge2^E$. So every
nonzero vector has Euclidean length above $2^{sn}/\sqrt2$.

*A short vector of exact order.* Take a reduced basis $u,t$ of
$\Lambda_E$, with $\|u\|\le\|t\|$ and $\|u\|\,\|t\|\le(2/\sqrt3)2^E$.
Then $\|t\|<2\sqrt{2/3}\,2^{E-sn}$. The map
$(a,c)\mapsto(a+cz)/2^E\bmod2$ is a homomorphism from $\Lambda_E$ to
$\mathbb Z/2$ that is 1 at $(2^E,0)$, so it is 1 at $u$ or at $t$.
That vector has $v_2(a+cz)=E$ and

$$
E-\log_2\max(|a|,|c|)>sn-\log_2\bigl(2\sqrt{2/3}\bigr).
$$

This is clause (c). $\square$

## 7. What the bound is about

**The start is at the cut.** $x_0$ is the value at the first odd
letter of run $s$. Let a positive integer $x$ write the runs
$0,\dots,s-1$ of a ramp first, $S_s$ odd steps and $s$ even ones, and
let $Y_s$ be its value at the cut. Since an odd step multiplies $z$ by
$3/2$ and an even step at least halves it,

$$
\log_2(Y_s+1)\ge(\alpha-1)S_s-s+\log_2(x+1),\qquad S_s\ge2s^2+3s .
$$

The right side grows like $1.17\,s^2$. So for an orbit that has
written the earlier runs, the value at the cut is far above
$2^{s^{3/2}/40}$ whatever comes next, and clause (b) says nothing
about its start $x$.

**The exponent for these letters.** The segment has
$T=U_{2n}+2n\le8sn+8n^2+10n$ letters, and some positive integer below
$2^T$ writes it. So for $2n$ runs the least start has between $sn$
and about $8sn$ bits: the exponent $3/2$ cannot be raised using these
letters alone.

**Three controls.**

- *The numerator alone does not pay.* The segment has an odd residue
  $v$ modulo $2^T$. For $p=\pm1$ and $b\equiv pv^{-1}\pmod{2^T}$,
  $b>0$, the rational $p/b$ writes the segment. Its numerator is 1 in
  absolute value; the bound is paid by its denominator.
- *Constant run lengths.* With one even step after each run of a fixed
  length, a rational of small height writes every such word. The odd
  count is then linear in the index, and the strict convexity of
  Lemma 2.1 and the growing point $X_0$ are both missing.
- *The zero tape.* The proof applies with every bit zero. There
  [[theory/g1_tower/L10444_arithmetic_ramp_source_height/_index|L10444 (tier 0) bounds a start of an arithmetic ramp at any depth by a quadratic function of the number of runs]],
  which is stronger once all the runs up to $2s$ are used.
