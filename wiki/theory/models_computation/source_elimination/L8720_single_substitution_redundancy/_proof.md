---
name: theory/models_computation/source_elimination/L8720_single_substitution_redundancy/_proof
title: Proof of single-substitution redundancy
desc: Negative integer anchors and exact original-rank comparisons classify both substitution directions and their valuation cases.
tags: []
sources: []
created: '2026-10-27T00:00:00Z'
updated: '2026-10-27T00:00:00Z'
---

# Proof of single-substitution redundancy

***

## Verification record

This is a complete author-recorded proof of
[[theory/models_computation/source_elimination/L8720_single_substitution_redundancy/_index|L8720]], at tier 0.
It uses elementary integer arithmetic and the two displayed branches only;
there are no external mathematical premises. The [evidence](evidence/_index.md)
checks finite instances and controls. It is not independent review or formal
verification, and it does not extend the claim to other edit classes.

## Definitions and canonical heads

Write $E(n)=n/2$ and $O(n)=(3n+1)/2$. A word is native from an integer
when each letter has the required even or odd input. Words act from left to
right. We also use these affine expressions formally on rational numbers,
without claiming that a formal evaluation is native.

For $m>0$, set $t=v_3(m)$ and

$$\kappa(m)=2^t\frac m{3^t}.$$

If $\kappa(m)$ is even, it is a canonical rank: it is positive, even and
not divisible by $3$. The identity

$$O^t(\kappa(m)-1)=m-1$$

is native. Indeed, after $h<t$ steps the shifted state is
$3^h2^{t-h}(m/3^t)$, which is even, so its physical state is odd.
Also $\kappa(m)\le m$.

Fix $R=2^i w$, $i\ge2$, $\gcd(w,6)=1$, and $U=3^i w$.
The head $R-1$ follows $O^i$ to the first even state $U-1$.
For a positive odd $U'$ divisible by $3$, the incoming canonical head
$Q-1$, where $Q=\kappa(U')$, similarly reaches its first even state $U'-1$.
We measure every subsequent clock from these respective first even states.

## Cancellation and the anchor

Suppose the native endpoint words are $A c S$ and $A c' S$, with distinct
$c,c'$, common $A$ of length $j\ge1$ beginning with $E$, and equal final
states. Every affine branch has nonzero slope, so the common suffix $S$
cancels. Let $r$ count the odd letters of $A$, and define its physical
offset $D$ by

$$A(U-1)=\frac{3^rU+D}{2^j}.$$

Put

$$H=D+2^{j-1},\qquad a=\frac H{3^r}.$$

The two possible meetings give respectively

$$
\begin{array}{ll}
c=E,\ c'=O:&U'=(U-2a)/3,\\
c=O,\ c'=E:&U'=3U+2a.
\end{array}
$$

In either case integrality makes $2a$ an integer. Since the denominator
of $a$ divides a power of $3$, $a$ itself is an integer.

Formally, $A(-1)=D/2^j$. The first $E$ sends $-1$ to $-1/2$;
either additional branch sends any value at least $-1/2$ to a value
strictly greater than $-1/2$. Thus $H\ge0$, with equality only for $A=E$.
When $H=0$, an $E\to O$ substitution has $U'=U/3$ and $Q=R/2$;
the reverse substitution has $Q=2R$ and cannot pay. This is exactly the
exception in the statement.

Now suppose $a>0$. Substitution into the affine expression gives

$$A(-a-1)=-\frac12.$$

If a prescribed letter first violates parity on an integer input, its
output has reduced denominator $2$. On any later reduced rational
$N/2^d$ with $N$ odd and $d\ge1$, either letter produces reduced
denominator $2^{d+1}$. Hence the first non-native step in this evaluation
must be the final letter. Its input is an integer; an $O$ output of
$-1/2$ would require input $-2/3$, so the final letter is $E$ from $-1$.
Consequently

$$A=B E,\qquad B(-a-1)=-1$$

is a native negative integer path. Set $s=j-1$ and $e=s-r$.
Reversing a native negative path in absolute value, an $E$ inverse
doubles the magnitude and an $O$ inverse sends $z\ge1$ to
$(2z+1)/3\le z$. Starting at magnitude $1$ therefore gives

$$a+1\le2^e.\tag{1}$$

In particular $e\ge1$. On the actual positive path put $y=B(U-1)$.
Since $A$ is native and ends in $E$, $y$ is positive and even. Comparing
the affine values of $B$ at $U-1$ and $-a-1$ gives

$$y+1=3^r\frac{U+a}{2^s}.\tag{2}$$

The left side is integral, so $2^s\mid U+a$.

## The original-rank comparisons

Write $k=v_3(a)$. For an $E\to O$ substitution,
$3U'=U-2a$ and $9\mid U$ imply $9\mid a$, hence $k\ge2$.
For an $O\to E$ substitution, $U'=3U+2a$ implies $k\ge1$.

First suppose $k\ge i$. There is a positive integer $v$ such that

$$\frac{U+a}{2^s}=3^i v,\qquad
w=2^s v-\frac a{3^i}.$$

Equation (2) makes $Q_*:=\kappa(y+1)$ canonical, and
$Q_*\le2^{i+r}v$. By (1),

$$
\frac a{3^i}\le\frac{2^e-1}{3^i}
<2^r(2^e-1)v.
$$

Using $s=e+r$, this says $2^{i+r}v<2^i w=R$. Thus $Q_*<R$.
This includes the possibility that $v$ has further factors of $3$.

For $E\to O$ with $k<i$, write

$$a=3^k h,\qquad \frac{U+a}{2^s}=3^k v,$$

where $h,v$ are positive and not divisible by $3$. Direct substitution
and exact valuations give

$$Q=2^{k-1}(2^s v-3h),\qquad Q_*=2^{k+r}v.$$

Here $k\ge2$, so $a\ge9$ and (1) forces $e\ge4$. Also

$$3h\le\frac{2^e-1}{3}<2^e-2\le2^r(2^e-2)v.$$

It follows that

$$Q-Q_*=2^{k-1}\bigl(2^r(2^e-2)v-3h\bigr)>0.$$

Thus $Q_*<Q<R$ in this case.

Finally, an $O\to E$ substitution with $k\le i$ has

$$U'=3^k(3^{i+1-k}w+2h),\qquad
Q=2^k(3^{i+1-k}w+2h)>2^i w.$$

The parenthesized factor is not divisible by $3$, so the displayed
valuation and price are exact. Such a substitution does not pay.
Every paying $O\to E$ case therefore has $k\ge i+1$ and was covered
by the first comparison.

In every nonexceptional paying case, $Q_*$ is canonical and less than
the unchanged original $R$. The canonical-head identity proves that
$Q_*-1$ reaches $y$ by $v_3(y+1)$ odd steps. The actual clock of $y$
is $j-1$, before the changed letter at position $j$ when positions
start at zero. This proves the stated conclusion with any common suffix.

## Scope and controls

The proof concerns one substitution between canonical first-even words
with $i\ge2$ and retained first $E$. It neither replaces the original
rank by an intermediate rank nor asserts ordinary forward-normalization
payment. It gives no restriction on all multiple-letter or unequal-clock
sources.

For a literal changed-map control, $U=513$, $U'=129$ and words
$E^8$, $E^7O$ meet at $2$ for $3x+1$. Replacing the odd branch by
$(3x-1)/2$ gives endpoints $2,1$, and replacing it by $(5x+1)/2$
gives endpoints $2,3$, with both words still native. These controls
test these fixed words and inputs only; they are not a universal
exclusion of analogous identities for the changed maps.
