---
name: theory/models_computation/L5053_guarded_descent_valuation_barrier/_proof
desc: Dyadic integrality of affine constants and a preserved coefficient inequality prove the guarded valuation and horizon barriers.
tags: []
sources: []
created: 2026-10-26T06:45:18Z
updated: 2026-10-26T06:45:18Z
---

# theory/models_computation/L5053_guarded_descent_valuation_barrier/_proof

***

## Exact return map and guarded paths

Let $T$ be the shortcut map and $\psi(n)=3n+2$. If $n$ is odd,
$T\psi(n)=\psi S(n)$. If $n$ is even, the first image of $\psi(n)$ is
$1\pmod3$, and its second image is $\psi S(n)$. This proves the
first-return assertion, including $n=0$, whose return is $2\to1\to2$.

Solving the three affine branches of $S$ gives exactly $P,U,V$ with the
guards stated on the card. In an undirected path, any inverse step followed
by a forward step retraces its edge, because the intermediate vertex has
a unique forward value. Cancelling these pairs leaves forward steps
followed by inverse steps. A path from $n$ to $m$ of length at most $H$
therefore gives $S^i(n)=S^j(m)$ with $i+j\leq H$.

## Valuation lemma

Fix $n>0$, $h=v_2(n+1)$, $k=v_3(n)$ and $0\leq i\leq h$. The first
$i$ forward steps are odd branches, with endpoint

$$a_0n+c_0,\qquad a_0=(3/2)^i,\qquad c_0=(3/2)^i-1.$$

Follow the valid inverse word, maintaining its affine expression $an+c$.
At a prefix with $d'$ occurrences of $U$ or $V$, the coefficient satisfies
$v_3(an)=k+i-d'\geq0$. Its denominator can therefore contain only powers
of $2$. The actual endpoint is an integer, so $c$ also has only a power
of $2$ in its denominator. This uses both the individual integer $n$ and
the exact guards of its path.

The three inverse updates on the constant are

$$P:c\mapsto4c+2,\qquad U:c\mapsto4c/3,\qquad
V:c\mapsto(2c-1)/3.$$

For $c\geq0$, each update is at least $(2c-1)/3$. Hence after $j\leq i$
inverse steps,

$$c\geq(3/2)^{i-j}-1\geq0.$$

Each update also removes at least one factor of $2$ from a nontrivial
dyadic denominator: multiplication by $4$ removes two for $P,U$, and by
$2$ removes one for $V$. Division by $3$ introduces no denominator $3$,
as just proved. Consequently after $i$ inverse steps the constant is an
integer. If the word is longer, a nonnegative integer constant remains
nonnegative: $P$ always preserves this property; a dyadic value of $U(c)$
requires $3\mid c$; a dyadic value of $V(c)$ requires $c\equiv2\pmod3$,
and hence $c\geq2$. This handles $i=0$ as well. Therefore $c\geq0$
at every prefix.

Set $D=a-c-1$, initially zero. Its updates are

$$P:D\mapsto4D+1,\qquad U:D\mapsto(4D+1)/3,\qquad
V:D\mapsto2D/3.$$

Thus $D\geq0$, and $a\geq c+1\geq1$. At the final prefix,
$m=an+c\geq n$, proving the lemma.

## All-horizon corollary

For a fixed $H\geq1$, choose $n>0$ with

$$n\equiv-1\pmod{2^H},\qquad n\equiv0\pmod{3^H}.$$

The Chinese remainder theorem guarantees such integers. Then $h,k\geq H$.
If $S^i(n)=S^j(m)$ with both $i,j\leq H$, reverse the latter $j$ steps.
That inverse word has $d\leq j\leq H\leq k+i$, so the lemma gives
$m\geq n$. The path normal form proves the graph-ball conclusion.

Every finite collection of literal guarded words has a maximum length.
Taking this length as $H$ gives a positive index on which none reaches a
smaller index. This is a limitation of bounded words only.

## Sharpness and sign control

The threshold can be crossed by useful inverse descent. For
$n\equiv6\pmod9$, the valid word $U$ then $V$ ends at
$(8n-3)/9<n$. At $n=15$ this is $15\to20\to13$, with $i=0,k=1,d=2$.

For $3x-1$, the first-return index map under $3n+1$ satisfies
$S_-(-1-x)=-1-S(x)$. Choose $n\geq0$ with
$n\equiv0\pmod{2^H}$ and $n\equiv-1\pmod{3^H}$ and reflect to
$x=-1-n\leq-1$. The same affine-constant proof applies. It gives
$a\geq c+1$, $c\geq0$, and hence

$$ax+c-x\leq-(a-1)+c\leq0.$$

Reflection yields no smaller nonnegative index for the minus map at the
same bounded depths. Thus this obstruction does not remove its actual
positive cycles. The four control basins and native return formulas are
retained in the linked repair analysis. This is a complete author proof;
the finite evidence only checks its exact interfaces and instances.
