---
name: research/g0_cycles/uniform_gcd_cycle_exclusion/source_audit
desc: "The exact fixed-polynomial hypotheses, exceptional loci and effectivity gaps for a uniform cycle-denominator specialization, with scoped counting and repair limitations."
tags: []
sources: []
created: 2026-10-24T10:53:50Z
updated: 2026-10-24T10:53:50Z
---

# research/g0_cycles/uniform_gcd_cycle_exclusion/source_audit

***

This audit supports [the editable uniform sketch](_index.md).
It distinguishes applications of published statements from new local
arguments and from still-open uniform bridges.

## Fixed-polynomial data

[[../library/levin_2019_gcd_vojta_blowups/_index|Levin 2019]] fixes the
number of variables, the polynomial pair and the multiplicative group before
points vary. Theorem 1.1 requires coprime nonconstant polynomials not both
zero at the origin. Theorem 3.2 bounds the outside-S logarithmic gcd and
removes the origin condition. Neither theorem as used here supplies an
effective uniform family of exceptions or cutoffs as the block count grows.
The source statement is imported; its whole proof is not reconstructed here.

For one block, with $X=2^k,Y=3^k,Z=2^\ell$, the pair
$f=XZ-Y$, $g=Z-1$ is coprime and satisfies the origin hypothesis.
Its common-zero locus $Z=1,X=Y$ is not a description of the theorem's
entire exceptional union. The elementary bound
$\gcd(\Delta,2^\ell-1)\le2^\ell-1$ is already sufficient for the
small-block reduction.

For two blocks use

$$
f=X_0Z_0X_1Z_1-Y_0Y_1,\qquad
g=Y_1(Z_0-1)+Z_0X_1(Z_1-1).
$$

Both vanish at the origin, so Theorem 1.1 is unavailable in this form.
Theorem 3.2 applies: $f$ is irreducible by viewing it as primitive and
linear in $X_0$, and it cannot divide $g$, which is independent of $X_0$.
Since $\Delta$ is prime to 6, removing $S=\{\infty,2,3\}$ loses
none of the ordinary integer gcd.

For $m$ blocks the natural subgroup has rank $2m$: each $k_i$ generates
the simultaneous coordinates $2^{k_i},3^{k_i}$, while $\ell_i$
generates $2^{\ell_i}$. Rank $3m$ is a permissible larger ambient
group, not an intrinsic lower bound. The usual $3m$-coordinate conductor
polynomial has degree $2m$, with coefficient height zero. Degree growth
itself is not unavoidable: with

$$
U=2^A,\quad V=3^K,\quad
P_i=2^{A_i-\ell_i-k_1}3^{K-K_i},\quad Z_i=2^{\ell_i},
$$

the pair $f=U-V$, $g=\sum_iP_i(Z_i-1)$ has degrees 1 and 2,
coefficient height zero, and dimension $2m+2$. Its dimension and term
count still grow. The bounds depend on fixed polynomials; none of these
encodings supplies the missing uniformity.

## Exceptional translates

On the square locus $k_0=k_1=k$, $\ell_0=\ell_1=\ell$,
both two-block evaluations acquire the factor $2^{k+\ell}+3^k$.
Its logarithm exceeds the largest coordinate height, giving a real
exceptional repetition family when the bound's coefficient is below one.
A finite census does not establish that other large-gcd points are
nonexceptional or merely finite-range effects.

A finite-index subgroup can be Zariski dense and still contain many
proper translates. Density does not remove their intersection with the
large-gcd points. Likewise, more words than residue classes implies a
collision of two numerators, not a word in residue zero. Neither argument
classifies the exceptional set.

The Adleman--Pomerance--Rumely limitation recalled by Levin excludes
certain polynomial-size bounds on integer gcds. It does not refute the
weaker inequality $\log\gcd<\eta\cdot\text{height}$.
For the word embedding $(k,\ell)=(t,t)$,
$\gcd(2^{2t}-3^t,2^t-1)=\gcd(3^t-1,2^t-1)$; this observation
does not strengthen that limitation to a logarithmic impossibility.

[[theory/g0_cycles/L1055_proper_prefix_conductor_gcd/_index|L1055 is a valid two-variable specialization with all translates handled]]:
its polynomial data are fixed, the identity translates are excluded by a
nonzero determinant, and each nonidentity translate bounds the gcd by a
fixed nonzero numerator. It controls prefix conductors only. Transferring
this success to the full numerator still requires a separate bridge.

## What a fixed-rank counting argument proves

For a fixed number field $F$ and a fixed finitely generated subgroup
$\Gamma\subset(F^*)^n$ of rank $r$, the number of points of
maximum coordinate height at most $H$ is $O((1+H)^r)$.
Include all places supporting the generators. The logarithmic embedding
has finite torsion kernel and discrete image in the S-unit lattice;
the height is comparable to a norm there. Lattice-point counting gives
the asserted bound.

An encoding of words of total exponent at most $A$ by such points of height
at most $cA$, with at most $B(A)$ words per point, therefore covers
$O(B(A)(1+cA)^r)$ words. For each fixed $m$, there are
$\Omega(A^{2m})$ primitive positive-conductor $m$-block words in that
range: choose $k_i$ independently between 1 and $\lfloor A/(4m)\rfloor$,
and $\ell_i$ in an interval between $A/(4m)$ and $A/(2m)$.
Then $L\ge K$ and total size is at most $A$; proper repetitions form
a lower-order subfamily. Dividing by rotations changes only a fixed factor.

If a point determines the exact pair $(\Delta,\rho)$, its multiplicity
is at most $A$. For each fixed $K$, $\Delta$ fixes the total exponent;
successive odd-numerator peeling recovers the word. There is at most one
word for each $K$. In this exact-output model, necessarily $2m\le r+1$.

This does not prove that a necessary divisibility certificate has bounded
multiplicity or recovers $\rho$. It does not cover variable fields,
variable groups, or a structure theorem only on integral solutions.
[[theory/g0_cycles/L1054_additive_congruence_compression_obstruction/_index|L1054 separately handles a class of additive congruence compression]]
with an explicit multiplier/residual choice count and gcd loss.

## Other repair limits and source qualifications

Positive combinations of normalized rotation certificates are convex
combinations, so they cannot improve the best single-rotation bound in
that class. Signed combinations require separate nonvanishing and size
control. The displayed block chain, reduced modulo $\Delta$, gives no
second independent multiplicative relation by itself. A new use of its
integer quotients is not excluded by that observation.

For the proposed cyclotomic norm-size lift, if a common order $o$ forces
a prime $p$ to divide both $2^o-1$ and $3^o-1$, then $p<2^o$.
The crude sufficient lift condition $p>K^{\varphi(o)}$ is impossible
when $K\ge2^{o/\varphi(o)}$. This defeats that size argument, not
every lifting or vanishing-sum method.

The fixed-$m$ Simons--de Weger/Hercher ladder supplies no bound on $m$.
The 2010 Simons--de Weger revision is unrefereed and is not used as a premise.
The Hercher paper must be read with its corrigendum; it supplies no uniform
closure here. The Mignotte--Voutier three-logarithm statement has independence
hypotheses and a disjunctive conclusion; no unconditional lower bound or
tower-confinement claim is imported from it. [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's effective two-logarithm measure]] is the explicit
effective input in the small-block and motif reductions. Eliahou's product
identity is consistent with the positivity bounds but is not a uniform
divisibility supplier.

L974 supplies an exact kernel identity, not a finite-kernel theorem.
L975 leaves its eventual-periodicity supplier open; its basin conclusion
can be stronger than cycle exclusion. Importing either missing supplier
would leave an additional gap. The uniform sketch uses neither as a premise.
