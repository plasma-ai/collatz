---
name: theory/g0_cycles/L2723_full_u_expanded_cut_obstruction/_proof
desc: "Exact enlarged-family counterexample, its weighted repairs, and the scope of its interval consequence."
tags: []
sources: []
created: 2026-10-28T16:25:57Z
updated: 2026-10-28T16:25:57Z
---

# theory/g0_cycles/L2723_full_u_expanded_cut_obstruction/_proof

***

The proof is a finite exact computation on the complete
[exponent list](evidence/assets/word.json). Define

$$
\rho(w)=\sum_{j=0}^{n-1}3^{n-1-j}2^{w_0+\cdots+w_{j-1}}.
$$

The evidence evaluates this sum separately at every rotation and divides
by $2^{970}-3^{612}=DM$. It checks each literal recurrence
$2^{w_i}x_{i+1}=3x_i+1$, oddness of the reduced numerator and denominator,
distinctness of all phases, primitivity, and the positive slope band.
The minimum is attained at phase 520 and lies strictly between 4394 and
4395. The absolute half heights range from 0 to 9.

Compute $P,Q,S,U$ as in the statement and
$\alpha_i=w_i+\ell_i-\ell_{i+1}$. The evidence checks that $\alpha$
is positive and $t$-periodic with total $a$, that $S$ is $t$-periodic,
and that $U$ is $t$-antiperiodic and integral at every phase. Its maximum
absolute value is 1451. For
$c_i=3^{t-1-i}2^{\alpha_0+\cdots+\alpha_{i-1}}$ and
$N(q)=\sum_{i<t}c_i2^{q_i}$ the checks include

$$
N(\ell)+N(r)=D S_0,\qquad N(r)-N(\ell)=M U_0.
$$

All $x_i$ and $S_i$ have reduced denominator exactly $D>1$. Thus all
equations are from one rational unit cycle; one conductor is still missing
for ordinary admission.

For a nonzero rational $z$, $H_6(z)$ is the ratio of the numerator and
denominator after removing all factors of 2 and 3 from each. Every nonzero
element of $\mathbb Z[1/6]$ has $H_6\ge1$. The evidence examines every
pair in each of the following families; zero differences are omitted.

| Family | Certified minimum |
| --- | --- |
| $x_i-x_j$ | $1$, with $x_{53}-x_{359}=-2$ |
| $P_i-P_j$ | $1$, attained at $(4,310)$ |
| $S_i-S_j$ | greater than $7$, attained at $(50,136)$ |
| $x_i+x_j$, including $i=j$ | greater than $1$, attained at $(92,506)$ |

Periodicity of $S$ means checking its first 306 entries covers every
nonzero S difference. Full 612-entry arrays are used for the other families.
Any valid removal of only part of a difference's 2- and 3-divisibility
gives a quotient at least its complete $H_6$. Thus no strict certificate
from this union exists even at the exact closed source. An upper envelope
on an interval containing that source, its paired coefficient majorant,
or a subdivision using these same expressions cannot repair the failure.

The following two distinct repairs are exact:

$$
0<H_6(x_{372}-2x_{225})<\tfrac13,
\qquad
0<H_6(2x_{520}+x_{512}+x_{355})<\tfrac12.
$$

A weighted S repair is smooth-equivalent to the first:

$$
S_{61}-3S_{219}=\frac{128}{243}(x_{372}-2x_{225}).
$$

Hence it has the same norm and is not an independent selection mechanism
on this input. These strict inequalities exclude ordinary membership of
this particular word. They do not establish a uniform cut supplier, a bound
over every relaxed root interval, or a legal half target.

The ordinary cut lower bound also preserves the native integer $3x-1$
and $5x+1$ cycles; the evidence uses the primes $(2,5)$ for the latter.
Those cycles' absent primitive even-even antecedents do not establish
sign or multiplier separation. No leastness assumption is used here.
