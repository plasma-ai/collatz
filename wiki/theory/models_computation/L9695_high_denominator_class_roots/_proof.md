---
name: theory/models_computation/L9695_high_denominator_class_roots/_proof
title: "Proof of L9695"
desc: "A denominator lattice supplies roots, and four independent adjacent switches populate a high nonmechanical divisor class."
tags: []
sources: []
created: 2026-10-28T13:45:00Z
updated: 2026-10-28T13:45:00Z
---

# Proof of L9695

For a positive word of type $(n,E)$ let
$D=2^E-3^n>0$ and
$N=\sum_{j<n}3^{n-1-j}2^{A_j}$. Every phase of its rational native
cycle has the same reduced denominator
$\delta=D/\gcd(N,D)$, coprime to six. The equation
$2^aN_{\rm next}=3N+D$ proves preservation, including prime powers.

If $x'=(\alpha x+\beta)/C$, its reduced denominator $\delta'$ divides
$C\delta$. It also divides $D'$, so $\gcd(C,D')=1$ implies
$\delta'\mid\delta$. This proof allows different source and target types.

In an edge-closed rational domain, the class $\delta\mid q$ is
preserved by every such edge. Its complete heights belong to
$q^{-1}\mathbb Z_{>0}$, so a nonempty class has a least height.
It cannot have a strictly decreasing edge within the domain.
At one fixed type, for $g\mid D$,

$$
g\mid N\quad\Longleftrightarrow\quad\delta\mid D/g.
$$

This is checked prime by prime and includes repeated factors.

## Nonmechanical roots above every fixed floor

Let $\lambda=\log_2 3$. Choose arbitrarily large $n=10j+1$ and
integers E such that

$$
E\equiv31n\pmod{36},\qquad
\epsilon=E-n\lambda>0,\qquad \epsilon\longrightarrow0.
$$

Such pairs exist because the irrational rotation
$(10j+1)(31-\lambda)/36$ is dense modulo one: choose its fractional
parts positive and tending to zero, and set
$E=31n-36\lfloor n(31-\lambda)/36\rfloor$.
For small enough epsilon, $n<E<2n$. Both n and E are odd.
Modulo five, $3=2^3$ and $31\equiv3\pmod4$.
Modulo nineteen, $3=2^{13}$ and $31\equiv13\pmod{18}$.
Consequently $95\mid D$, so $D>1$.

Every positive exponent word has $A_j\geq j$, whence

$$
N\geq3^n-2^n,\qquad
\frac{3^n-2^n}{D}
=\frac{1-(2/3)^n}{2^\epsilon-1}\longrightarrow\infty.
$$

The same bound holds at every cyclic phase of every word of the type.
Choose the pair far enough along this sequence to exceed the given L.

Put $d=\gcd(n,E)$, $m=n/d$, $e=E/d$. Since n is odd and
$n\equiv1\pmod5$, d is odd and not divisible by five.
From $(2^e3^{-m})^d=1$ modulo five and $\gcd(d,4)=1$,
we get $5\mid D_0=2^e-3^m$. By
[[theory/models_computation/L9696_word_level_relations/_index|L9696's primitive mechanical identity]],
the primitive mechanical numerator $N_0$ is coprime to $D_0$.
Its d-fold repetition has numerator $N_0D/D_0$, and

$$
\frac{D}{D_0}\equiv d(3^m)^{d-1}\not\equiv0\pmod5.
$$

Thus no rotation of the mechanical word has numerator divisible by five.

For sufficiently large n, the mechanical word at slope E/n has
letters 1 and 2, no adjacent 1s, and at least five letters 1.
The first assertion follows from $1<E/n<2$, the second from
$E/n>3/2$, and the count is $2n-E\to\infty$.
There are at least four disjoint nonwrapping pairs $(1,2)$.
Swap any selected pair at zero-based position i to $(2,1)$.
Exactly one prefix power in N changes, adding the nonzero residue

$$
u_i=3^{n-2-i}2^{A_{i+1}}\pmod5.
$$

Disjoint swaps affect distinct prefix sums; their increments add
independently. The subset sums of any four nonzero elements of
$\mathbb F_5$ fill $\mathbb F_5$: adjoining $\{0,u\}$ increases every
proper nonempty subset by at least one, since such a subset cannot be
invariant under nonzero translation. Some subset of the four swaps
therefore makes $N\equiv0\pmod5$.

The class $5\mid N$ is nonempty and contains no mechanical word.
It is finite at this fixed type, so choose its whole-height minimum.
The denominator argument above shows that no same-type coprime
strict descent can leave it. This proves the proposition.

An explicit witness for the construction is $n=7621,E=12079$.
Here $\gcd(n,E)=1$, $95\mid D$ and $3^n-2^n>100D$.
For the mechanical prefixes $A_j=\lceil jE/n\rceil$, the pairs at
positions $2,4,7,9$ have increments $1,2,2,4$ modulo five.
The original numerator is 1 modulo five; swapping at 4 and 7 gives
zero. This supplies a word in the class, not a computed minimizer.

## Scope

If the underlying domain already consists only of ordinary cycles,
then every reduced denominator is one, and the classes above all
coincide. This does not manufacture an ordinary cycle.
Nor does it rule out a predicate using prime-power data: the exact
ordinary condition $D\mid N$ is itself such a predicate.
The fixed-type high-root conclusion leaves cross-type targets,
resonant edges that gain denominator factors, and source-dependent
floors outside its hypotheses.
