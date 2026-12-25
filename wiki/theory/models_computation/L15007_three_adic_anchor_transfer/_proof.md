---
name: theory/models_computation/L15007_three_adic_anchor_transfer/_proof
desc: |
  Two chains of one affine word differ by a power of two over a
  power of three times the initial difference. A value outside the
  three-adic integers never returns, so the endpoint alone decides.
tags: []
sources: []
created: 2026-12-24T08:49:58Z
updated: 2026-12-24T08:49:58Z
---

# theory/models_computation/L15007_three_adic_anchor_transfer/_proof

***

This proves
[[theory/models_computation/L15007_three_adic_anchor_transfer/_index|L15007]],
whose notation is kept. The proof uses no other claim.

## 1. Differences along one word

Let $W$ consist of the letters $y\mapsto(2^{b_i}y+c_i)/3^{s_i}$ for
$1\le i\le m$, applied in this order. Put $B_i=b_1+\dots+b_i$ and
$K_i=s_1+\dots+s_i$, so $B_m=L'$ and $K_m=k'$. If $(y_i)$ and
$(z_i)$ are the values of $W$ from $y_0$ and $z_0$, the constants
cancel and
$$
 y_i-z_i=2^{B_i}3^{-K_i}(y_0-z_0). \tag{1}
$$
A forward letter is $x\mapsto(3^s x-c)/2^b$. Hence
$w(x)-w(a)=2^{-L}3^k(x-a)$. With (1) at $i=m$ this gives
$$
 H(x)-H(a)=\rho(x-a),\qquad v_3(\rho)=k-k'. \tag{2}
$$

## 2. The endpoint decides, and the domain is one coset

Suppose $y\in\mathbb Q_3$ has $v_3(y)<0$. As $2$ is a unit and
$c\in\mathbb Z$, the number $2^b y+c$ has the same valuation as $y$,
and $(2^b y+c)/3^s$ has valuation $v_3(y)-s<0$. So once a value lies
outside $\mathbb Z_3$, every later value does too. If
$H(x)\in\mathbb Z_3$, then all earlier values, $w(x)$ included, lie in
$\mathbb Z_3$, and $W$ is legal at $x$. The converse is part of the
definition of legal.

The affine map $H$ has nonzero slope $\rho$, so it is a bijection of
$\mathbb Q_3$. Let $x_0=H^{-1}(0)$. Then $H(x)=\rho(x-x_0)$ lies in
$\mathbb Z_3$ exactly when $v_3(x-x_0)\ge k'-k$. This proves (i).

## 3. The two sides of the budget

Let $x\ne a$ and $v=v_3(x-a)$. By (2) the difference $H(x)-H(a)$ has
valuation $k-k'+v$.

If $k'\le k+v$, this difference lies in $\mathbb Z_3$. So $H(x)$ and
$H(a)$ are both in $\mathbb Z_3$ or both outside it. If $k'>k+v$, the
difference is outside $\mathbb Z_3$, and at least one of the two
endpoints is outside. Clause (i) turns both facts into the statements
about legality, which proves (ii).

The same count gives the form in which many proofs use the step.
Within the budget the difference of the two values after $i$ letters
has valuation $k+v-K_i\ge k'-K_i\ge0$. Just before a letter with
exponent $s$ it is at least $s$, because $K_i+s\le k'$. So the two
values agree modulo $3^s$ there and pass or fail the test for that
division together.

## 4. Actual predecessors

Let $M$ be $T$, $U$ or $S$, let $j\ge0$ and let $w$ be the word of
the first $j$ steps of $n$. Then $y_0=w(n)$ is an iterate of $n$ and
lies in the domain of $M$. The inverse branches are

- for $T$: $y\mapsto2y$ and $y\mapsto(2y-1)/3$;
- for $U$: $y\mapsto(2^b y-1)/3$ with $b\ge1$;
- for $S$: $y\mapsto4y+2$, $y\mapsto4y/3$ and $y\mapsto(2y-1)/3$.

Let $W$ be legal at $n$ with values $y_0,\dots,y_m$. By induction
every $y_i$ lies in the domain of $M$, and one forward step takes
$y_i$ to $y_{i-1}$ by the branch undone. For the induction step let
$y$ be in the domain and let $z$ be the next value. A denominator of
$z$ could only be a power of three, and $z\in\mathbb Z_3$, so $z$ is
an integer.

- For $T$, $z=2y$ is positive and even with $z/2=y$. If
  $z=(2y-1)/3$, then $3z=2y-1$ is odd and at least $1$, so $z$ is a
  positive odd integer with $(3z+1)/2=y$.
- For $U$, $3z=2^b y-1$ is odd and at least $1$, so $z$ is positive
  and odd. As $y$ is odd, $3z+1=2^b y$ has binary valuation exactly
  $b$. So the step from $z$ is the one undone.
- For $S$, $z=4y+2$ is nonnegative and $2$ modulo $4$ with
  $(z-2)/4=y$. If $z=4y/3$, then $3$ divides $y$, so $z=4(y/3)$ is a
  nonnegative multiple of $4$ with $3z/4=y$. If $z=(2y-1)/3$, then
  $y\ne0$, since $-1/3$ is not integral. So $3z=2y-1\ge1$ is odd, and
  $z$ is positive and odd with $(3z+1)/2=y$.

Therefore $h=y_m=H(n)$ is in the domain, its first steps form the
word $w'$, and $w'(h)=w(n)$.

Conversely let $h$ in the domain have first steps $w'$ with
$w'(h)=w(n)$. The iterates of $h$ along $w'$, read backwards from
$w(n)$, are the values of $W$ from $w(n)$, because each inverse
letter undoes its forward letter. They are integers, so $W$ is legal
at $n$, and $H(n)=h$.

Thus such an $h$ exists exactly when $W$ is legal at $n$, and then
$h=H(n)$. Clause (ii) with $x=n$ replaces legality at $n$ by legality
at $a$ when $k'\le k+v_3(n-a)$, and (2) gives the formula for $h$.
When $k'>k+v_3(n-a)$ and $W$ is legal at $a$, clause (ii) says that
$W$ is not legal at $n$, so no $h$ exists. This proves (iii).

## 5. One division past the budget

Put $u=k+v$. By Section 1, $w(x)-w(a)$ has valuation $u$, and by
hypothesis at least one of $w(x),w(a)$ is in $\mathbb Z_3$.

If $u<0$, then $w(x)$ and $w(a)$ are not both in $\mathbb Z_3$, so
exactly one is. The empty word, with $k'=0=\max(0,u+1)$, is legal at
exactly one of the points.

Let $u\ge0$. Then both values are in $\mathbb Z_3$. It is enough to
construct a word $W$ with $u+1$ divisions by three that is legal at
one point. By (ii) it is not legal at the other, since $k'=u+1>k+v$.

**The maps $T$ and $U$.** Here at least one of the values is a unit;
call it $y$. Some block of inverse letters with exactly one division
takes a unit $y$ to a unit, as follows. Choose $b_0\in\{1,2\}$ with
$2^{b_0}y\equiv1\pmod3$ and put
$z_j=(2^{b_0+2j}y-1)/3\in\mathbb Z_3$ for $j=0,1$. Then
$$
 z_1-z_0=2^{b_0}y\not\equiv0\pmod3,
$$
so $z_0$ and $z_1$ are not both divisible by $3$. Take the one that
is a unit. For $U$ it is one inverse letter. For $T$ it is reached
from $y$ by $b-1$ letters $y\mapsto2y$ and then one letter
$y\mapsto(2y-1)/3$, where $b=b_0+2j$, and all values on the way are
in $\mathbb Z_3$. Using $u+1$ such blocks gives $W$.

**The map $S$.** From any $y\in\mathbb Z_3$ a legal block with
exactly one division exists. If $y\equiv0\pmod3$, take $4y/3$. If
$y\equiv2\pmod3$, take $(2y-1)/3$. If $y\equiv1\pmod3$, then
$4y+2\equiv0\pmod3$, so take $4y+2$ and then a third of four times
it. Using $u+1$ blocks from $w(x)$ gives $W$. This needs no unit.

**The exception for $T$ and $U$.** Let $y\in3\mathbb Z_3$. For $T$
the letter $y\mapsto2y$ stays in $3\mathbb Z_3$. A letter
$y\mapsto(2^b y-1)/3$ leaves $\mathbb Z_3$, as $2^b y-1\equiv-1$
modulo $3$. So a word legal at a point whose value under $w$ is in
$3\mathbb Z_3$ has no division, that is $k'=0$. This proves (iv).

## 6. The printed example and the use in an obstruction

Let $n=1$, let $w$ be empty and let $a=19$. Then $v_3(1-19)=2$. The
word $OOEEEOE$ of $T$ takes $3$ through $5,8,4,2,1,2$ to $1$ and has
three odd letters. Undone from $19$ it gives
$$
 38,\ 25,\ 50,\ 100,\ 200,\ 133,\ 265/3 .
$$
Here $\rho=2^7/3^3$, and $3+\rho\cdot18=265/3$ as (2) requires.

For the contrapositive used on the card, let no word legal at $a$
satisfy $H(n)<n$, and let $h<n$ have first steps $w'$ and
$w'(h)=w(n)$. By (iii) $W$ is legal at $n$ and $H(n)=h<n$. If
$k'\le k+v_3(n-a)$, then $W$ would be legal at $a$, which contradicts
the hypothesis. So $k'>k+v_3(n-a)$.

Finally let $a=p/q$ in lowest terms and $n\ne a$. Then $qn-p$ is a
nonzero integer and $v_3(q)\ge0$, so
$v_3(n-a)\le v_3(qn-p)\le\log_3|qn-p|$. This is the bound on the
budget stated on the card.
