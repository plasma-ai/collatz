---
name: research/g0_cycles/outside_cycle_mechanisms/nonlinear_sets
title: Sum-product expansion and the missing orbit bound
desc: |
  A finite-set sum-product instrument and its conditional cycle-exclusion
  interface. Exact cycles in the diagnostic domains have minimal
  multiplicative energy; denominator clearing preserves the set statistics.
tags: []
sources: []
created: 2026-10-26T04:47:49Z
updated: 2026-10-26T04:47:49Z
---

# Sum-product expansion and the missing orbit bound

The [[research/g0_cycles/outside_cycle_mechanisms/_index|finite-orbit setup]]
supplies a positive set $A$ of size $k$, exact rows
$3n_i+1=2^{a_i}n_{i+1}$, and the $k=1$ calibration. This candidate uses
pair sums and products, without a norm, modular auxiliary or word selector.

## Instrument

Solymosi, *Bounding multiplicative energy by the sumset*,
[arXiv:0806.1040v3](https://arxiv.org/pdf/0806.1040v3), Theorem 2.1 and
Lemma 2.3 (pages 2–5), relates sums, products and multiplicative energy for
finite positive real sets. The theorem and geometric argument were read in
PDF text; the exact printed logarithmic constant and whole paper were not
audited. The following weaker variant fixes all conventions explicitly.

Let $L=1+\lfloor\log_2 k\rfloor$, $s=|A+A|$, $p=|AA|$, and

\[
 \mathcal E=\#\{(a,b,c,d)\in A^4:ab=cd\}.
\]

Then

\[
 k^4\le p\mathcal E\le8Lps^2. \tag{6}
\]

Here is an author derivation of the coarse constant. Partition rays through
$A\times A$ by multiplicities in $[2^j,2^{j+1})$. For a class with
$M\ge2$ rays, sums of points on adjacent rays are injective and occupy
disjoint angular sectors. They give at least $(M-1)2^{2j}$ distinct
points in $(A+A)^2$. The class energy is below $4M2^{2j}\le8s^2$.
A single-ray class contributes at most $k^2\le s^2$. Summing the $L$
classes gives the upper bound, since ray multiplicities count the same energy
after reordering variables; Cauchy–Schwarz on product multiplicities gives
the lower bound. Positivity supplies the angular ordering. No integrality is
used in this derivation.

## End-to-end candidate and broken link

Suppose a nontrivial positive integer cycle exists. Extract its odd set $A$,
so $k\ge2$. Apply (6). If **[GAP S]** exact integer closure forced an
upper bound

\[
 |AA|\,|A+A|^2 < \frac{k^4}{8L}, \tag{7}
\]

the bounds would contradict each other. Together with the one-state
calculation, this would prove L526. In doubling notation
$K_+=s/k,K_\times=p/k$, the needed bound is
$K_+^2K_\times<k/(8L)$. It must cover all hypothetical nontrivial cycles,
or be accompanied by a separate exclusion of its complement.

The input actually obtained from the row equations is only

\[
 3A+1\subset D A,\qquad D=\{2^{a_i}:0\le i<k\}.
 \tag{8}
\]

More precisely, it is a matching of $k$ source-target pairs with attached
dilations, among the $k^2$ pairs of orbit entries. It gives no formula for
the off-matching sums or products. Even the estimate $|DA|\le|D|k$ is
in the wrong place: neither $|A+A|$ nor $|AA|$ appears in it. Treating
the single product identity as multiplicative small doubling is invalid.

## Deciding instances

For any $k$-element set of nonzero rationals, commutativity alone gives
$\mathcal E\ge2k^2-k$. Equality holds when all unordered products are
distinct. Exact enumeration gives:

| Odd cycle set | $k$ | $\lvert A+A\rvert$ | $\lvert AA\rvert$ | $\mathcal E$ |
| --- | --- | --- | --- | --- |
| $3x-1$ through $5$ | $2$ | $3$ | $3$ | $6$ |
| $3x-1$ through $17$ | $7$ | $26$ | $28$ | $91$ |
| $5x+1$ through $13$ | $3$ | $6$ | $6$ | $15$ |
| $5x+1$ through $17$ | $3$ | $6$ | $6$ | $15$ |
| $3x+1$, word $(1,3)$ | $2$ | $3$ | $3$ | $6$ |
| $3x+1$, word $(1,1,3)$ | $3$ | $6$ | $6$ | $15$ |
| $3x+1$, word $(1,1,1,4)$ | $4$ | $10$ | $10$ | $28$ |

Every row has the minimum possible energy. In particular the last row has
both the maximum possible number of unordered sums and the maximum possible
number of unordered products. For it, $ps^2=1000$, while the right side
of (7) is $32/3$. This does not disprove an integer-specific bound; it
disproves obtaining (7), or even a forced nontrivial product collision, from
the same equations over positive rationals. The evidence also tests the
negative controls after reflection and the trivial set separately.

## The attempted lattice repair

Clear the denominator of the last row:

\[
 B=\{65,121,205,331\},\qquad 3b_i+47=2^{a_i}b_{i+1}.
\]

This is a primitive positive integer cycle for offset \(47\), with gcd \(1\)
and consecutive coprimality. Scaling by a nonzero rational $q$ gives

\[
 |qA+qA|=|A+A|,\quad |(qA)(qA)|=|AA|,\quad
 \mathcal E(qA)=\mathcal E(A).
 \tag{9}
\]

The maps on sums and products are multiplication by $q$ and $q^2$,
respectively, both injective. Thus changing only the domain from rational
sets to integer sets cannot strengthen a cardinality-only inequality of this
form: every finite rational set can be scaled into the integers. The exact
test verifies (9), all cleared rows, primitivity, gcd and consecutive
coprimality. The repair fails at preservation of the unit offset, not at
integrality of the cleared set.

For general $(m,c)$, the corresponding relation is $mA+c\subset DA$.
The instrument (6) does not see $m$ or $c$. Taking absolute values on a
negative $3x+1$ cycle gives the positive $3x-1$ control with the same
statistics. The two $5x+1$ controls are already positive integer sets with
unit offset and minimal energy. Therefore a valid supplier for (7) would
have to use the simultaneous facts of positivity, ordinary integrality,
multiplier \(3\), and literal offset \(1\). Those facts remain available;
no estimate that consumes them in the required direction has been derived.

The missing input is not another general expansion theorem. It is an
orbit-specific upper bound or a different operation linking the matching
in (8) to many of the other pairs. The first tests of the straightforward
collision inference and denominator-clearing repair both fail. No mechanism
for that missing operation is supplied here. This conclusion leaves stronger
integer arithmetic outside the stated obstruction's scope.
