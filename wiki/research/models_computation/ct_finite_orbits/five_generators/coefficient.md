---
name: research/models_computation/ct_finite_orbits/five_generators/coefficient
title: A fixed arithmetic program with one varying coefficient
desc: |
  A bounded simulation and a single programmable valuation reduce
  uniform halting to a search with one varying coefficient.
tags: []
sources: []
created: 2026-12-16T17:05:37Z
updated: 2026-12-16T17:05:37Z
---

# A fixed arithmetic program with one varying coefficient

***

Part of the [[research/models_computation/ct_finite_orbits/five_generators/_index|five-generator proof]].

Use the [[research/models_computation/ct_finite_orbits/six_generators|six-generator proof]], whose symbols we retain.
We first arrange that $T,d,J$ are fixed and the only input is
a positive coefficient $k$ in the replacement
$$
          x'=T^j x+k r_j x/d,\qquad
          r_j=1+T+\cdots+T^{j-1}.
$$
The rule still takes the first $1\le j\le J$ for which
$d\mid r_j x$, halting if none exists.

Start with a fixed finite-state counter program having **one**
nonhalting case $v_0$ whose increment depends on the input.
A case specifies a state and the entire set of positive counters.
The exceptional case adds $n+3$ to a zero register $N$.
Every other update is an ordinary change in $\{-1,0,1\}$ per
register. Uniform halting of this family is $\Pi^0_2$-hard.

Here is a construction. Use deterministic counter programs from Section 1 of the
[[research/models_computation/ct_finite_orbits/six_generators|six-generator proof]]. Code a program
by $n$ and a configuration by $z$, taking invalid codes to
halt. At a checkpoint the only positive registers must be
$Z=z+1$ and $K=h+1$, with all others zero. All other cases
at this state halt. Load $n+3$ into $N$ by the special
transition, then compute whether program $N-3$ halts from
configuration $Z-1$ within $K-1$ steps. If so halt.
Otherwise clear $N$ and the work registers, preserve $Z,K$,
increment $K$ and return to the checkpoint. The predicate is
primitive recursive by bounded simulation. For instance, use
delimited binary lists. Reading the current state, selecting a case
and updating the list of counters all use bounded loops. Iterate this
operation by primitive recursion on the time bound. Its fixed implementation
by nested countdown loops terminates even from arbitrary internal
starts, since no loop body can increase its own countdown. For each
primitive recursion copy its bound into a fresh register and decrement
it before each iteration. The body may use fresh registers for nested
loops. Induction on nesting shows that an arbitrary entry finishes
the current body and exhausts the enclosing finite countdowns.
Ill-formed register values can be interpreted by truncated subtraction.
Consequently an infinite execution exists exactly when some configuration
of program $n$ fails to halt.

## Programming the coefficient

Carry out the order and prime choices of Sections 1–3 of
[[research/models_computation/ct_finite_orbits/six_generators|the six-generator proof]] for this fixed control graph.
Let $p$ be the data prime for $N$, and let $c_0$ be the
order belonging to case $v_0$. Replace just the congruence for
that order at that data prime by
$$
                         c_0\equiv-1\pmod{p^3}.
$$
It is a reduced residue class, so one can still impose coprimality
to all earlier order factors as in Section 2 of the geometric reduction. Use the same lifting construction,
including $z_p=-1$, to fix $T>d+1$, with $d,J,L$ as there.
All choices are independent of $n$.

Set $j_0=L/c_0$. At $p$, the assigned order divides $j_0$
and $v_p(T^{j_0}-1)=1$. Moreover
$$
   F_{j_0}(T)=d(T-1)T^{j_0}+T^{j_0}-1\equiv0\pmod{p^4}.
$$
Indeed, the lifting exponent $u$ of Section 1 satisfies
$-u\equiv L\bmod p^3$, so $j_0\equiv u\bmod p^3$.
Both exponents are divisible by the assigned order. Raising its
power of $T$ to a multiple of $p^3$ gives 1 modulo $p^4$.
Thus $F_{j_0}(T)\equiv F_u(T)\equiv0\bmod p^4$.

It follows that the rational number
$$
                    k_0=-\frac{d(T-1)T^{j_0}}{T^{j_0}-1}
$$
is a unit at $p$ and is 1 modulo $p^3$. Cancel the common
factor $p$ in the fraction to compute its residues. By CRT
take a positive integer $k$ with
$$
    k\equiv k_0+p^{n+3}\pmod{p^{n+4}},\qquad
    k\equiv1\pmod{q^3}\quad(q\mid d,\ q\ne p\text{ prime}).
$$
In particular $k\equiv1\bmod q^3$ at every prime of $d$.
For the new multiplier the numerator over $d(T-1)$ is
$$
             F_j(T)+(k-1)(T^j-1).
$$
At $j_0$ this equals $(k-k_0)(T^{j_0}-1)$, giving valuation
gain exactly $n+3$ at $p$ after division by $d(T-1)$.

To verify the remaining cases, fix any prime $q\mid d$.
When its order does not divide $j$ the numerator is a unit
at $q$ and the exponent drops by one. Otherwise the added term
vanishes modulo $q^4$. Thus all valuation gains prescribed by
equation (2) of Section 1, which range from 0 to 2, are unchanged.
In particular the marker and auxiliary rules and every ordinary
data update in the simulation are preserved. The one exceptional
case loads the required amount into the zero register. The first arithmetic step
for this case starts with the data prime for $N$ absent and leaves
it absent. Its second step has $D=c_0$, hence $j=j_0$, and
performs the load.

The argument for arbitrary positive inputs uses the marker
multiplicity and auxiliary valuation, without prescribing arbitrary
data updates before reaching the alternating tail. These rules are
unchanged, so every infinite run eventually simulates the fixed
program. Conversely the encoded runs still lift. This proves
hardness for the arithmetic family. Membership follows because halting
from each specified positive input has a finite certificate.
