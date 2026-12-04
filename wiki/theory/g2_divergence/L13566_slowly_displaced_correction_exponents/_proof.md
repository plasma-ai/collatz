---
name: theory/g2_divergence/L13566_slowly_displaced_correction_exponents/_proof
desc: |
  The proof of L13566. Modulo 2^(k+2) the powers of 3 are the residues
  1 and 3 modulo 8, each given once by 2^k consecutive exponents. So
  from any odd state, two exponents of a batch of 2^k can be chosen
  for the next two payments so that the state after them is divisible
  by 2^k, and k free steps follow. Batches whose lengths grow as
  slowly as the allowed displacement give the walks; with few such
  pairs in each batch almost every payment keeps its own exponent.
  Complete on the page.
tags: []
sources: []
created: 2026-12-03T20:16:44Z
updated: 2026-12-03T20:16:44Z
---

# theory/g2_divergence/L13566_slowly_displaced_correction_exponents/_proof

[[theory/g2_divergence/L13566_slowly_displaced_correction_exponents/_index|..]]

This page proves
[[theory/g2_divergence/L13566_slowly_displaced_correction_exponents/_index|L13566]].
It is author-recorded and uses no other claim.

A **walk** is a sequence of positive integers $x_0,x_1,\dots$. The
step from an even $x$ is **free**: $x\mapsto3x/2$. The step from an
odd $x$ is a **payment**, and the payments are numbered
$j=0,1,2,\dots$ in order. With $\lambda\in\{1,3\}$ fixed, the payment
with the exponent $c\ge0$ is

$$
x\ \mapsto\ \frac{\lambda\,(x+3^{c})}2 .
$$

$\lambda=3$ is the scaled rule and $\lambda=1$ the unscaled one. An
even state $x$ is followed by exactly $v_2(x)$ free steps and then by
a payment, so a walk has infinitely many payments, whatever the
exponents. $e_i$ is the number of payments among the first $i$ steps.

## 1. Powers of 3 modulo a power of 2

For $r\ge1$, $v_2(3^{2^r}-1)=r+2$: it is 3 for $r=1$, and
$3^{2^{r+1}}-1=(3^{2^r}-1)(3^{2^r}+1)$ with the second factor 2
modulo 4. So for $k\ge1$ the order of 3 modulo $2^{k+2}$ is $2^k$.
Every power of 3 is 1 or 3 modulo 8, and there are $2^k$ residues
modulo $2^{k+2}$ of that kind. Hence:

**(1.1)** If $B$ is a set of $2^k$ consecutive nonnegative integers,
$a\mapsto3^a$ is a bijection from $B$ onto the residues modulo
$2^{k+2}$ that are 1 or 3 modulo 8.

**(1.2)** For $k\ge2$, each residue of a power of 3 modulo $2^{k+1}$
is $3^a$ for exactly two $a$ in $B$, since the order there is
$2^{k-1}$.

## 2. Two payments

Fix $k\ge2$, $L=2^k$, a set $B$ of $L$ consecutive nonnegative
integers, and an odd $x\ge1$. A **pair for $x$** is $(a,b)\in B^2$
with

$$
\lambda\,(x+3^a)+2\cdot3^b\equiv0\pmod{4L}.   \tag{2.1}
$$

**Lemma 2.1.** If $(a,b)$ is a pair for $x$, the payment with the
exponent $a$ takes $x$ to an odd $x'$, and the payment with the
exponent $b$ takes $x'$ to an $x''$ divisible by $L$. So the two
payments are consecutive steps and at least $k$ free steps follow.

*Proof.* By (2.1), $\lambda(x+3^a)\equiv-2\cdot3^b\equiv2\pmod4$, so
$x'=\lambda(x+3^a)/2$ is odd. And
$4x''=\lambda\,(\lambda(x+3^a)+2\cdot3^b)\equiv0\pmod{4L}$. $\square$

**Lemma 2.2.** (i) Exactly $L/2$ of the $b\in B$ are in a pair for
$x$, each in exactly one. (ii) Each $a\in B$ is in at most two pairs.
(iii) At most one pair has $a=b$.

*Proof.* Let $\mu$ be the inverse of $\lambda$ modulo $4L$; it is a
power of 3 modulo $4L$, so $\mu3^b$ is 1 or 3 modulo 8, and which
one alternates with $b$. (2.1) reads

$$
3^a\equiv-x-2\mu3^b\pmod{4L}.
$$

(i) $2\mu3^b$ is 2 or 6 modulo 8, alternately in $b$. The odd
numbers $-x-2$ and $-x-6$ differ by 4, so exactly one of them is 1
or 3 modulo 8. So for the $b$ of one parity the right side is 1 or 3
modulo 8, and by (1.1) exactly one $a\in B$ fits; for the other $b$
none fits. (ii) Given $a$, (2.1) fixes $2\mu3^b$ modulo $4L$, that
is $3^b$ modulo $2L$; by (1.2) two $b$ at most. (iii) If $a=b$,
$3^a(1+2\mu)\equiv-x$, and $1+2\mu$ is odd, so $3^a$ is fixed modulo
$4L$ and $a$ is fixed by (1.1). $\square$

**Corollary 2.3.** If $U\subset B$ and $3|U|+1<L/2$, there is a pair
$(a,b)$ for $x$ with $a\ne b$ and $a,b\notin U$.

*Proof.* Of the $L/2$ pairs, at most $|U|$ have $b\in U$, at most
$2|U|$ have $a\in U$, and at most one has $a=b$. $\square$

## 3. A batch

A **trial** at an odd state $x$, with a set $U\subset B$ of
exponents already used: take the pair $(a,b)$ of Corollary 2.3 with
the least $b$, make the payments with the exponents $a$ and then
$b$, put $a$ and $b$ into $U$, and make the free steps to the next
odd state. By Lemma 2.1 a trial is two payments followed by at least
$k$ free steps. If $12\tau\le L$, then $\tau$ trials in a row are
possible: before each of them $|U|\le2\tau-2$ and
$3|U|+1<6\tau\le L/2$.

A **batch** starts at an odd state and has $L$ payments, each
followed by the free steps to the next odd state. Three kinds are
used.

- **(P)** $\tau=L/16$ trials with $k\ge4$, then the $L-2\tau$
  exponents of $B$ not yet used, one for each payment, in increasing
  order. Each exponent of $B$ is used once.
- **(Q)** $L/2$ trials with $U$ empty each time. This uses
  Lemma 2.2 (i) only; an exponent may be used several times.
- **(S)** $\tau\le L/12$ trials, then the other payments with
  exponents fixed in section 5.

A batch with $\tau$ trials has at least $\tau k$ free steps.

## 4. Clauses (a) and (b)

Let $g$ be nondecreasing and unbounded on the nonnegative integers.
For $J\ge255$ with $g(J)\ge16$ let $L(J)$ be the largest power of 2
that is at most $\min(g(J),\sqrt{J+1})$; so $L(J)\ge16$, and $L(J)$
does not decrease with $J$ and is unbounded.

**The walk.** Start at $x_0=2$. Let $J_1$ be the least $J\ge255$
with $g(J)\ge16$. The payments $j<J_1$ are native: the exponent is
$j$ for $\lambda=3$ and 0 for $\lambda=1$. From the payment $J_1$ on
the walk is cut into batches: the batch $r$ starts at the payment
$J_r$, has $L_r=L(J_r)=2^{k_r}$ payments, and $J_{r+1}=J_r+L_r$.

- For (a), $\lambda=3$: the batch $r$ is of kind (P) with
  $B=\{J_r,\dots,J_r+L_r-1\}$. Let $\pi(j)$ be the exponent of the
  payment $j$. Then $\pi(j)=j$ for $j<J_1$, and $\pi$ maps the
  indices of each batch onto themselves. So $\pi$ is a permutation of
  the nonnegative integers, and for $j$ in the batch $r$,
  $|\pi(j)-j|\le L_r-1<g(J_r)\le g(j)$.
- For (b), $\lambda=1$: the batch $r$ is of kind (Q) with
  $B=\{0,\dots,L_r-1\}$. The exponent $d_j$ of the payment $j$ is 0
  for $j<J_1$ and at most $L_r-1<g(j)$ in the batch $r$.

**The density.** The batch $r$ has $L_r$ payments and at least
$\phi_r$ free steps, with $\phi_r=L_rk_r/16$ for (P) and
$\phi_r=L_rk_r/2$ for (Q). Let $i$ be a time after the end of the
batch $R$ and not after the end of the batch $R+1$. Then
$e_i\le J_{R+1}+L_{R+1}$, with $J_{R+1}=J_1+\sum_{r\le R}L_r$ and
$L_{R+1}\le\sqrt{J_{R+1}+1}\le J_{R+1}+1$, and the first $i$ steps
hold at least $\sum_{r\le R}\phi_r$ free steps. So

$$
\frac{i-e_i}{e_i}\ \ge\ \frac{\sum_{r\le R}\phi_r}{2J_1+1+2\sum_{r\le R}L_r}.
$$

As $\phi_r/L_r\to\infty$ and $\sum_rL_r=\infty$, the right side
tends to infinity with $R$. Hence $e_i/i\to0$. $\square$

## 5. Clause (c)

Use the same batches $J_r,L_r,k_r$, and in the batch $r$ let
$\tau_r$ be the largest integer with $32\,\tau_r\sqrt{k_r}\le L_r$.
Then $\tau_r\le L_r/64$, and

$$
\frac{\tau_rk_r}{L_r}\ge\frac{\sqrt{k_r}}{32}-\frac{k_r}{L_r}\to\infty,
\qquad\frac{4\tau_r}{L_r}\le\frac1{8\sqrt{k_r}}\to0 .   \tag{5.1}
$$

**For $\lambda=3$.** The batch $r$ is of kind (S) with
$B=\{J_r,\dots,J_r+L_r-1\}$. Its first $2\tau_r$ payments are the
trials; let $P$ be the set of their indices and $V$ the set of the
exponents they use, so $|P|=|V|=2\tau_r$. At a later payment $j$ of
the batch: if $j\notin V$ the exponent is $j$; if $j\in V$ the
exponent is the least member of $P\setminus V$ not yet used. The
sets $V\setminus P$ and $P\setminus V$ have the same size, the
indices of $V\setminus P$ come after the trials, and the trials use
$V$. So each exponent of $B$ is used once, $\pi$ is a permutation
with the bound of clause (a), and $\pi(j)=j$ for the $j$ of the batch
outside $P\cup V$, which has at most $4\tau_r$ members.

**For $\lambda=1$.** The batch $r$ is of kind (S) with
$B=\{0,\dots,L_r-1\}$: $\tau_r$ trials, and the exponent 0 at every
other payment. So $0\le d_j<g(j)$, and $d_j=0$ except at $2\tau_r$
payments of the batch at most.

**The two densities.** The batch $r$ has at least $\tau_rk_r$ free
steps, so by (5.1) the argument of section 4 gives $e_i/i\to0$.
Among the payments $j<J$, with $J$ in the batch $R+1$ or at its
start, those with $\pi(j)\ne j$, or with $d_j\ne0$, number at most
$\sum_{r\le R}4\tau_r+L_{R+1}$, and $J\ge\sum_{r\le R}L_r$,
$L_{R+1}\le\sqrt{J+1}$. By (5.1) their share tends to 0. $\square$

## 6. The two rules as one

Let a walk by the unscaled rule have the exponents $d_j$. Put
$W=3^jx$ when $j$ payments have been made. A free step takes $W$ to
$3W/2$, and the payment $j$ takes $W=3^jx$ to
$3^{j+1}(x+3^{d_j})/2=3\,(W+3^{\,j+d_j})/2$. So $W$ is a walk by the
scaled rule with the exponents $j+d_j$, and the native case $d_j=0$
of one rule is the native case $c_j=j$ of the other: from $x_0=n+1$
these are $T^i(n)+1$ and $3^{E_i(n)}(T^i(n)+1)$ for the shortcut map
$T$.
