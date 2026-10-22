---
name: theory/g0_cycles/L869_finite_radix_path_reduction/_proof
desc: Exact word evaluation and a denominator-length rank prove the fractional path bound and automatic parity on cycles.
tags: []
sources: []
created: 2026-10-21T12:47:08Z
updated: 2026-10-21T12:47:08Z
---

# theory/g0_cycles/L869_finite_radix_path_reduction/_proof

***

Put $\beta=3/2$. Words are most significant digit first, while digit
indices in sums start at the least significant end. The value of a
length-$L$ word is

$$
[w]=\sum_{i=0}^{L-1}\frac{d_i}{2}\beta^i.
\tag{1}
$$

## Uniqueness and integer encodings

The value in (1) is positive and has denominator dividing $2^L$.
Distinct trimmed finite words have distinct values. To prove this,
pad two words with leading zeros to a common length $L$. Equality of
their values, multiplied by $2^L$, gives

$$
\sum_{i=0}^{L-1}(d_i-e_i)3^i2^{L-i-1}=0.
$$

Reduction modulo three gives $d_0=e_0$: their difference is between
$-2$ and $2$, and $2^{L-1}$ is invertible modulo three. Remove that
term, divide by three and continue. All digits agree; trimming the
padding proves uniqueness.

For an integer $n\geq0$, repeatedly write $2n=3q+d$ with
$d\in\{0,1,2\}$, record $d$ as the next least significant digit, and
replace $n$ by $q$. For $n>0$, $0\leq q<n$, so the procedure ends.
The identity $n=\beta q+d/2$ proves that the resulting word has value
$n$. Its leading digit is two: the last positive quotient is one.
Write this canonical word as $\operatorname{rep}(n)$ and let
$\operatorname{rep}(0)$ be empty. The quotient map
$n\mapsto\lfloor2n/3\rfloor$ is nondecreasing, so the length of
$\operatorname{rep}(n)$ is nondecreasing in $n$.

Appending the digit one gives the exact identity

$$
[w1]=\frac{3[w]+1}{2}.
\tag{2}
$$

If $[w]=n$ is odd, uniqueness makes $w1$ the canonical word of $T(n)$.

## The partial halving rule

Read input digits from least to most significant, starting with carry
$c_0=0$. For input digit $a_i$, choose

$$
b_i\equiv2a_i-c_i\pmod3,\qquad 0\leq b_i\leq2,
\qquad
c_{i+1}=\frac{2c_i+2b_i-a_i}{3}.
\tag{3}
$$

The carry stays in $\{0,1,2\}$. The complete table lists
$(b_i,c_{i+1})$:

| $c_i\backslash a_i$ | 0 | 1 | 2 |
| --- | --- | --- | --- |
| 0 | $(0,0)$ | $(2,1)$ | $(1,0)$ |
| 1 | $(2,2)$ | $(1,1)$ | $(0,0)$ |
| 2 | $(1,2)$ | $(0,1)$ | $(2,2)$ |

After $L$ digits accept exactly when $c_L=0$, and remove leading zeros
from the output. The local equality
$a_i+3c_{i+1}=2b_i+2c_i$ telescopes to

$$
[w]=2[b_{L-1}\cdots b_0]-c_L\beta^L.
\tag{4}
$$

Thus an accepted output has value $[w]/2$, is nonempty, and has length
at most $L$. A nonzero terminal carry must not be discarded.

Conversely, suppose a word $v$ of length at most $L$ has value $[w]/2$.
Pad it on the left with zeros to length $L$. Reading the equality
$[w]=2[v]$ modulo three as in the uniqueness proof forces (3), one
digit at a time. At each stage the forced carry is a nonnegative integer
at most two: the numerator $2c_i+2b_i-a_i$ is between $-2$ and $8$
and is divisible by three. The full equality forces $c_L=0$ in (4).
Consequently the table computes exactly the specified partial H edge.

For positive even $n$, the word $\operatorname{rep}(n/2)$ has length
at most that of $\operatorname{rep}(n)$, so it is accepted. This proves
that every actual even Collatz step has an H edge. Together with (2),
every actual positive integer trajectory is represented.

## The fractional rank

Let $x=[w]$ be noninteger, and put $s=-\nu_2(x)$. Because $x$ is
dyadic and its denominator divides $2^L$, $1\leq s\leq L$ and
$R=L-s$ is a nonnegative integer.

For either formal branch, the next value has valuation $-s-1$.
This is immediate for $x/2$. For $(3x+1)/2$, the valuations of $3x$
and $1$ are unequal, namely $-s<0$ and zero; their sum has valuation
$-s$, before division by two. The value remains noninteger forever.

An A edge adds exactly one digit and increases $s$ by one. Hence it
leaves $R$ unchanged. An H edge increases $s$ by one while deleting
$d\geq0$ leading output zeros. It changes $R$ to

$$
R'=R-d-1\leq R-1.
\tag{5}
$$

Now impose at most $M$ consecutive A edges. If $a\in\{0,\ldots,M\}$
is the number of consecutive A edges already used, then

$$
\rho=(M+1)R+M-a
\tag{6}
$$

is a nonnegative integer rank. An allowed A edge lowers it by one.
An H edge resets $a$ to zero and, by (5), lowers it by at least
$M+1-a\geq1$. Starting with $a=0$ gives the bound
$(M+1)R+M$ on the number of edges. An inherited nonzero value of $a$
only lowers this bound. This proves the uniform fractional-path clause,
including $M=0$.

## Integer legality on infinite paths and cycles

An infinite path with bounded consecutive A edges cannot start at, or
ever reach, a noninteger value, by (6). At an integer $n$, the wrong
branch is fractional: A on even $n$ gives an odd numerator divided by
two, and H on odd $n$ gives $n/2$. Therefore such an infinite path
stays at integers and always chooses the actual shortcut branch.

A directed cycle cannot have a noninteger value: its negative 2-adic
valuation would decrease by one at every edge and could not return.
The same argument excludes a wrong-parity departure from an integer.
Every word has positive value, so every cycle is a positive integer
Collatz cycle. Conversely each positive Collatz cycle is represented by
its canonical words using (2) and the even-step existence proved above.
This proves both directions, without a bound on the cycle length.

The trivial cycle is $\operatorname{rep}(1)=2$ and
$\operatorname{rep}(2)=21$. This proof supplies no exclusion for a
cycle whose values are all at least three.
