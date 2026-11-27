---
name: theory/g0_cycles/unit_support/L7863_endpoint_contraction/_proof
desc: |
  Author proof with exact hypotheses, witnesses and limitations.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/unit_support/L7863_endpoint_contraction/_proof

***

Division of $2^e t-mn=cg$ by $g$ gives the asserted equation. The two
quotients are positive odd integers and their primes divide those of
the endpoints. Since $y$ is odd, $e$ is the exact dyadic valuation.
For a cycle, all states are coprime to $m$: reducing each predecessor
equation modulo a prime of $m$ proves this. For a path, eligibility
prime to $m$ is inherited whenever the original states have it.

For endpoints in forward order, multiplying the original equations
along the intervening arc of length $\ell$ and exponent total $B$ gives
the oriented ratio product $2^B t/(m^\ell n)$. Multiplication by
$2^{e-B}m^{\ell-1}$ therefore produces the new ratio
$2^e t/(mn)$. For reverse order take the inverse arc product with the
corresponding powers of $2,m$. Thus the row lies in the source ratio
group enlarged by $2,m$. For negative offset the positive-neighbor
ratio is its inverse. This is an acceptance test; it does not assert
that any pair of endpoints passes.

For natural matching, put $x_i=n_i/g_i$ and
$y_i=n_{\sigma(i)}/g_i$. Since $n_{\sigma(i)}>0$,

\[
 y_i=x_{\sigma(i)}
 \quad\Longleftrightarrow\quad g_i=g_{\sigma(i)}.
\]

A transitive permutation makes this one common divisor of all source
states. Consecutive source states are coprime, because their common
divisor would divide $c=\pm1$. The common divisor is therefore $1$.
An accepted row from $n_i$ then has the unique original successor,
proving the transitive assertion. Nontransitive components could have
different common divisors on proper subsets; they are not excluded.

Any other periodic orbit containing an original state must coincide
with the original orbit, by determinism. Hence a distinct cycle made
from quotient rows must use only rows with $g>1$, be disjoint from the
source, and have smaller maximum. Existence and nontriviality of such
a cycle are separate, unproved inputs.

## A successful contraction and a failed matching

The actual path
$143\to215\to323\to485\to91\to137$ has exponents $(1,1,1,4,1)$.
The reverse endpoint pair $(91,143)$ has gcd $13$ and gives
$3\cdot7+1=2\cdot11$. Its ratio is

\[
 \frac{22}{21}
 =\frac{2^8/3^5}{\rho_0\rho_1\rho_2\rho_3}.
\]

The raw loop $(143,215,323,485,91)$ has exponents $(1,1,1,4,1)$
and normalizers $(1,1,1,1,13)$. Its five normalized unit rows are

\[
 143\to215,\quad215\to323,\quad323\to485,\quad485\to91,\quad7\to11.
\]

They have distinct inputs, yet do not join. The products of inputs and
outputs are both $33714505825$, since $143\cdot7=91\cdot11$.
Thus even distinct-input product balance of an accepted raw gcd loop
does not imply actual cyclic incidence.

## An obstruction at every product length

The five source ratios are

\[
 \frac{430}{429},\quad\frac{646}{645},\quad\frac{970}{969},
 \quad\frac{1456}{1455},\quad\frac{274}{273}.
\]

Each, and the seeds $2,3$, has $v_{17}=v_{19}$. Every element of their
generated group therefore has this equality. The successor ratio
$34/33$ for $11\to17$ does not. No signed product length in this
seeded group supplies the missing successor.

Adjoining every individual prime already in the original support
escapes that character obstruction, but the continuation is
$7\to11\to17\to13\to5\to1\to1$. It gives no smaller nontrivial cycle.
Moreover, on the forward-closed ordinary orbit of $7$, the fixed support
is $\{2,3,5,7,11,13,17\}$. The supported row
$3\cdot121+1=4\cdot91$ has successor $3\cdot91+1=2\cdot137$,
which leaves that support. These two equations do not depend on any
complete S-unit enumeration.

All these failures concern actual ordinary paths and their generated
rows. They do not refute an additional forcing theorem restricted to
a hypothetical nontrivial positive periodic source. The sign and
multiplier controls retain their original cycles.
