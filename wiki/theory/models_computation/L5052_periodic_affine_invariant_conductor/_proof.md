---
name: theory/models_computation/L5052_periodic_affine_invariant_conductor/_proof
desc: Minimal-period reduction and an affine commutator prove the period divisibility, with the rational finite-alphabet corollary.
tags: []
sources: []
created: 2026-10-26T06:45:18Z
updated: 2026-10-26T06:45:18Z
---

# theory/models_computation/L5052_periodic_affine_invariant_conductor/_proof

***

Let $q$ be the least eventual period. If $q$ were even, then for all large
$n$,

$$f(n+q/2)=f(2n+q)=f(2n)=f(n),$$

contradicting minimality. Thus $q$ is odd. Let $H$ be the well-defined tail
function on $\mathbb Z/q\mathbb Z$. Write division by $2$ for multiplication
by its inverse in this ring. The two invariant equations imply

$$H(2x)=H(x),\qquad H((ax+c)/2)=H(x).$$

The second follows by choosing an arbitrarily large odd integer in each
residue class; this is possible because $q$ is odd.

Suppose a prime $p$ divides both $a$ and $q$. The affine map
$A(x)=(ax+c)/2$ takes the same value at $x$ and $x+q/p$. Invariance under
$A$ gives $H(x+q/p)=H(x)$, a smaller eventual period. Hence
$\gcd(a,q)=1$.

Now $D(x)=2x$ and $A(x)=(ax+c)/2$ are permutations preserving $H$.
For every $x$,

$$H(ax+c)=H(D A x)=H(x)=H(A D x)=H(ax+c/2).$$

Since $a$ is a unit, this says that translation by $c/2$ preserves $H$.
Minimality of $q$ forces this translation to be zero: otherwise the
greatest common divisor of its integer representative and $q$ would be a
smaller positive period. Therefore $q\mid c$.

To extend the period to all positive indices, fix $n\geq1$ and choose $t$
large enough that $2^t n$ and $2^t(n+q)$ are both in the periodic tail.
They are congruent modulo $q$. Repeated doubling invariance yields

$$f(n)=f(2^t n)=f(2^t(n+q))=f(n+q).$$

For $c=\pm1$ the only possible period is $q=1$, so $f$ is constant.

## Rational finite-alphabet corollary

Let the values of $f$ lie in a finite subset of $\mathbb C$, and suppose
its generating series is rational. Normalize its denominator to have
nonzero constant coefficient. Comparison of coefficients gives, from
some point onward, a linear recurrence determining the next coefficient
from a fixed finite block of previous coefficients. There are only
finitely many such blocks. Once a block repeats, deterministic forward
recurrence makes the subsequent sequence repeat. Thus $f$ is eventually
periodic, and the theorem applies.

For $a=3,c=5$, the sequence $f(n)=1_{5\mid n}$ shows why $c=\pm1$ cannot
be replaced by a sign condition alone. Doubling preserves divisibility
by $5$, and for odd $x$, divisibility of $(3x+5)/2$ by $5$ is equivalent
to divisibility of $x$ by $5$. Its least period is exactly $5$.

This is a complete author-recorded argument. It imports no arithmetic
classification of periodic Collatz orbits.
