---
name: theory/g0_cycles/L14471_binary_word_substitutions/_proof
desc: |
  Compose substitutions with the same affine map at their
  boundaries. Strip factors of two and three to decide when
  such a map exists. Test exact gcds separately.
tags: []
sources: []
created: 2026-12-23T04:47:12Z
updated: 2026-12-23T04:47:12Z
---

# theory/g0_cycles/L14471_binary_word_substitutions/_proof

***

Use the [statement's conventions](_index.md). The proof uses
affine composition, elementary divisibility and finite enumeration.

## 1. Composition and gcds

For a block $v$ of length $k$ and sum $a$ put $D_v=2^a-3^k$,
$M(v)=N(v)-D_v$ using the block's own length for $N$, and
$$
 F_v(x)=\frac{3^kx+N(v)}{2^a},\qquad
 H(x)=1+\lambda(x-1).
$$
Applying $x\mapsto(3x+1)/2^e$ in letter order gives $F_v$.
For $u,t$ with equal lengths and sums, substitution gives
$$
 F_t H=H F_u\quad\Longleftrightarrow\quad M(t)=\lambda M(u).
$$
Hence replacements with the same $\lambda$ concatenate.
The letter $2$ can stay unchanged at every slope since $M(2)=0$.

Moving the initial letter $e$ to the end gives
$2^eN(\operatorname{rot}w)=3N(w)+D$, so $g$ is unchanged since
$\gcd(6,D)=1$. With $\lambda=p/q\in\mathbb Z[1/6]$ reduced,
equation (1) gives $qN(t)\equiv pN(u)\pmod D$.
As $q$ is coprime to $D$, taking gcds yields
$g\gcd(p,D/g)$.

## 2. Blocks at one slope

For $r\ge1$ use the substitution
$$
 (12)^r2\ \longmapsto\ 11(21)^{r-1}3.
$$
This is the $h=0$ substitution of
[[theory/g0_cycles/L2926_isolated_one_block_descent/_index|L2926]].
Both blocks have length $2r+1$ and sum $3r+2$. To check it,
track a source value $y$ and target value $z$ in the relations
$$
 A_0:\ 9z=7y+2,\qquad A_1:\ 9z=7y+4,\qquad A_2:\ 9z=14y+7.
$$
Applying the indicated letters to $(y,z)$ gives
$$
 A_0\xrightarrow{(1,1)} A_1\xrightarrow{(2,1)} A_2,
 \qquad A_2\xrightarrow{(1,2)} A_1,\qquad
 A_2\xrightarrow{(2,3)} A_0.
$$
Thus the two boundaries have slope $7/9$ and fixed point one.

For the following additional substitutions each row has matching
length and sum. The entries follow by updating $N$ to $3N+2^a$
when appending a letter after sum $a$.

| $u$ | $t$ | $M(u)$ | $M(t)$ | $\lambda$ |
| --- | --- | --- | --- | --- |
| 112222 | 121114 | 810 | 630 | $7/9$ |
| 12112222 | 11221114 | 10854 | 8442 | $7/9$ |
| 11222122 | 12111313 | 11898 | 9254 | $7/9$ |
| 11221222 | 11121124 | 10746 | 5970 | $5/9$ |
| 11222 | 12131 | 270 | 370 | $37/27$ |
| 11212222 | 12113212 | 9882 | 13542 | $37/27$ |
| 11122222 | 11113114 | 9234 | 6498 | $19/27$ |

The first three rows can therefore be mixed freely with
$(12)^r2$ and the unchanged letter $2$. As $A<2K$, at least
one block supplies a target letter above two.

## 3. Covering the sparse cases

If no two ones are cyclically adjacent, pair each one with the
following two. There are more twos than ones because
$2^A>3^K$ implies $2A>3K$. Cut after each unpaired two.
This gives the stated blocks $(12)^r2$, allowing $r=0$.

Write $m=2K-A$ for the number of ones. The condition
$(4/3)^K>2^m$ gives first admissible lengths $3,5,8,10$
for $m=1,2,3,4$ respectively, by direct comparison.
For two adjacent ones with $m=2$ use $11222$ followed by twos.
For three consecutive ones with $m=3$ use $11122222$ followed
by twos.

The remaining case has the form $11\,2^a1\,2^b$, with
$a,b\ge1$ and $a+b\ge5$. Here powers denote repeated letters.
For $a=1,2,3$ take the corresponding initial block
$11212222$, $11221222$, $11222122$ and leave all further
twos unchanged. For $a\ge4$ and $b=1$ rotate to $1211\,2^a$
and take $12112222$ followed by twos. For $a\ge4$ and $b\ge2$
use $112222$, then $a-4$ twos, then $122$ and $b-2$ twos.
The two nontrivial replacements both have slope $7/9$.

## 4. Two limits of the fixed point method

For nonconstant binary $u$ in the domain, $M(u)>0$ since
$F_u(1)>1$ by the action of each letter on $[1,\infty)$.
Strip all powers of two and three from $M(u)$ to obtain $c$.
A target $t$ satisfies (1) for some $\lambda\in\mathbb Z[1/6]$
exactly when $c\mid M(t)$, by reducing $M(t)/M(u)$.

For $K=10,A=16$ enumerate the nine internal cuts among the
fifteen slots of a composition. Of $\binom{15}{9}=5005$ words,
$\binom{10}{4}=210$ are binary, giving $22$ classes up to rotation.
Compare the remaining $4795$ words with each source rotation by
the divisibility test. The [enumeration](evidence/_index.md)
leaves just $1122122122$ and $1122122212$, both with $g=1$.

Fixing $-1$ instead also fails. At $K=3,A=5$, the same
calculation uses $N+D$. Its values for rotations of $122$
are $28,42,34$, each divisible by seven or seventeen.
For the three nonbinary targets they are $24,36,54$, each
supported on two and three.

## 5. Exact target gcds through length 23

Every source contains a one and may be rotated to start there.
For each length $K$ from $3$ to $23$ enumerate the remaining
letters recursively. Discard a prefix only if completing it
with twos cannot reach the bit length of $3^K$, the least
admissible sum. At final sum $A$ there are $\binom{K-1}{A-K}$
such words, by choosing the positions of the twos. Compute
the triples $(K,A,g)$, keeping repeated presentations.

The [check](evidence/_index.md) finds $103$ distinct pairs
$(K,A)$ and $297$ triples. It reads one target word per line,
checks positivity and the presence of a letter at least three,
then computes its length, sum and gcd directly. Equality of the
two sets of triples proves the finite assertion without any
assumption about how the targets were found.
