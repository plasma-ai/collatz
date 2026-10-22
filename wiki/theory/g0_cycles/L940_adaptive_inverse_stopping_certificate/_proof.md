---
name: theory/g0_cycles/L940_adaptive_inverse_stopping_certificate/_proof
desc: |
  A normalized positive vector on a hypothetical cycle prevents a
  strict stopping certificate. Geometric tails make finite-height
  approximation complete, and integer intervals certify the stated
  positive root without a convergence assumption.
tags: []
sources: []
created: 2026-10-21T15:52:51Z
updated: 2026-10-21T15:52:51Z
---

# theory/g0_cycles/L940_adaptive_inverse_stopping_certificate/_proof

***

Use the operators and boundary conventions of
[[theory/g0_cycles/L940_adaptive_inverse_stopping_certificate/_index|L940]].
All values $J_k,J^H_k$ lie in $[0,1]$. Each complete row converges
because $s>1$ and the admissible exponents have one fixed parity.
Both recurrences preserve order, and both sequences decrease with
$k$, since their initial values dominate their next values.

## The conditional cycle consumer

Write $U(z)=(3z+1)/2^{v_2(3z+1)}$ for the map between successive
positive odd values.

Suppose a nontrivial positive odd cycle of $U$ has length $K$
and exponent sum $A$. By L933(f) it is disjoint from $F$. The
literal forward equations $2^{a_i}x_{i+1}=3x_i+1$ give

\[
 0<A\log2-K\log3
   =\sum_i\log(1+1/(3x_i))<K/600000.                  \tag{1}
\]

Every $x_i$ is a positive odd integer above $199999$. In inverse
order let $g_i=c(3/2^{a_i})^s$ be the corresponding priced edge
weights. Their product is

\[
 G=c^K(3^K/2^A)^s>1.
\]

Put $\rho=G^{1/K}>1$ and choose $h_i>0$ with
$g_i h_{i+1}=\rho h_i$, cyclically. Such a choice exists because
the products on the two sides agree; normalize it by
$\max_i h_i=1$. Initially $J_0(x_i)=1\ge h_i$. If this lower
bound holds at depth $k$, retaining the one cycle edge in the
complete positive row gives

\[
 J_{k+1}(x_i)\ge\min(1,g_i h_{i+1})
              =\min(1,\rho h_i)\ge h_i.              \tag{2}
\]

At a vertex where $h_i=1$, equality $J_k(x_i)=1$ holds for every
$k$. This contradicts the hypothesis in (a). The argument covers
every period and retains every possible later return.

A positive shortcut cycle must contain an odd value, since a
sequence of even steps strictly decreases. Its successive odd
values form a $U$-cycle. The only remaining one is the fixed odd
point one, which gives exactly the shortcut cycle $1,2$. This
proves (a).

## Finite heights retain the entire boundary

For a unit root $n\le H$, let $a_0$ be the first admissible
exponent with $R_{a_0}(n)>H$. The complete outgoing boundary cost
before multiplication by $c$ is

\[
 \sum_{j\ge0}(3/2^{a_0+2j})^s
 =\frac{(3/2^{a_0})^s}{1-4^{-s}}.                    \tag{3}
\]

At roots divisible by three there is no inverse branch.
Monotonicity gives $J_k\le J^H_k$ by induction. For each fixed
$k,n$, dominated convergence in the geometric row gives
$J^H_k(n)\to J_k(n)$, inductively in $k$. The finitely located
root itself is eventually below $H$. Thus a strict inequality
$J_k(n)<1$ persists for some sufficiently large finite $H$;
the other direction follows from $J_k\le J^H_k$. This proves
(b), without bounding the required height or depth.

## The explicit finite certificate

Set $s=3/2$, $c=200001/200000$, $n=86093441$ and
$H=86093441000$. The elementary inequality
$\log(1+x)>x/(1+x)$ for $x>0$ gives

\[
 \log c>1/200001>1/400000=s/600000.                    \tag{4}
\]

The evidence enumerates every reachable actual inverse state at
most $H$ from $n$, stopping expansion at $F$ or a multiple of
three. At every other vertex it retains all children at most $H$
and pays (3) for all remaining exponents. The enumeration finds
105743 states, has no directed cycle, and has depth at most 106
with a multiple of three assigned depth one and an $F$-vertex
depth zero. These are checked outputs of the complete finite
enumeration, not assumptions about an unexamined tail.

Evaluate the recurrence from the leaves back to the root. With
$S=2^{80}$, a weight $w_a=(3/2^a)^{3/2}$ is enclosed by

\[
 \frac{\ell_a}{S}\le w_a\le\frac{\ell_a+1}{S},\qquad
 \ell_a=\left\lfloor\sqrt{27S^2/8^a}\right\rfloor.     \tag{5}
\]

Integer square roots compute $\ell_a$, and the checker verifies
both squared inequalities in (5). Rational intervals enclose
$c$ and $8/7=(1-4^{-s})^{-1}$. Addition uses exact integer
addition of interval endpoints. Multiplication floors the lower
integer product after division by $S$ and ceilings the upper
one. Taking the minimum with one preserves both bounds.
All endpoints remain nonnegative.

Induction over the finite dependency graph therefore encloses a
complete value of $J^H_{106}(n)$. The root interval is

\[
 \frac{834696693362060711943271}{1208925819614629174706176}
 \le J^H_{106}(n)\le
 \frac{834696693362060712062758}{1208925819614629174706176}
 <\frac{691}{1000}.                                  \tag{6}
\]

The final strict comparison is checked by integer cross
multiplication. The same entry point checks the killed, empty-row
and all-boundary cases before this computation. An encountered
cycle or an exhausted state cap raises an error, so a partial
exploration cannot produce (6). This proves (c) at author standing.

The proof supplies no policy at an unexamined positive root. In
particular it does not establish the antecedent of (a), a common
all-time inverse rate, or a bound on forward stopping times.
