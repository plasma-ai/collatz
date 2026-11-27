---
name: research/models_computation/odd_coset_residuals
desc: "Exact concentration-theorem interfaces for odd cycle residuals, a bounded unit-shift repair, and an infinite failure of the uniform concentration premise."
tags: []
sources: []
created: 2026-10-26T14:42:23Z
updated: 2026-10-26T14:42:23Z
---

# research/models_computation/odd_coset_residuals

[[research/models_computation/_index|..]]

[[research/models_computation/odd_coset_residuals/evidence/_index|evidence/]]: Exact reconstruction, parity-gap searches, complete cousin repetitions, and finite checks of the one-block concentration bounds.

***

The direct concentration import does not supply a uniform cycle
exclusion. Its proposed inverse-polynomial concentration premise fails
on an infinite primitive positive rational Collatz family, even with
block quotients. Granting concentration and rank-one progression
containment still does not force a small odd residual: complete integer
cycles of the cousin maps satisfy both and retain the parity gap.
These are scoped failures of the proposed implications, not a failure
of additive combinatorics or a resolution of L526.

There is a useful repair to the parity interface. A literal unit relation
turns a **nonzero** residual with **even coefficient sum** and magnitude
below two into one with odd coefficient sum and magnitude below one.
Exact subset collisions supply zero and do not meet this input.

## Coordinates, first test, and the unit conversion

For an odd-step word $w=(e_0,\ldots,e_{K-1})$, use the full
conductor $\Delta=2^{\sum e_i}-3^K>0$, without reducing it, and
write $x_j=\rho_j/\Delta$. The recurrence is
$2^{e_j}\rho_{j+1}=3\rho_j+\Delta$. All numerators are odd.
For a block $(1^{k_i-1},\ell_i+1)$ beginning at $s_i$, include
$a_i=(x_{s_i}+1)/2^{k_i}$; its full numerator is odd because
$3^{k_i}a_i=1+2^{\ell_i}x_{s_{i+1}}$.

For $w=(1,2,2)$, direct closure gives

$$
\Delta=5,\qquad (x_0,x_1,x_2)=(23,37,29)/5,
\qquad (a_0,a_1)=(7,17)/5.
$$

Among rotation-only vectors in $\{-1,0,1\}^3$ with odd
coefficient sum, the least absolute residual is $3$, attained by
$x_0-x_1+x_2$. The extended list instead gives
$a_0+a_1-x_0=1/5$. No zero coefficient relation is being called a
certificate.

[[theory/models_computation/L5460_unit_shift_odd_residual/_index|L5460 supplies a second repair with controlled integer coefficients]].
Here $u\cdot x=-3x_0+2x_1=1$ and
$E=x_2-x_0=6/5$. Subtracting $E$ gives

$$
-2x_0+2x_1-x_2=-1/5.
$$

In general, an exponent-one edge exists whenever all rotations exceed
one. If $v$ has even coefficient sum and $0<|v\cdot x|<2$,
the vector $\operatorname{sign}(v\cdot x)u-v$ works. Its
maximum coefficient grows by at most three, its coefficient mass by
at most five, and its support by at most two. This does not preserve
the restriction to distinct indices with signs only.

The converse in L5460 uses unrestricted integer coefficients. It does
not assert that a small odd residual implies a close pair of ordinary
same-parity subset sums. For example $(1,1,3)$ has rotations
$(19,31,49)/5$, odd residual $1/5$, but its smallest nonzero
same-parity subset difference is $12/5$. The converse gives the
even-sum vector $(-4,1,1)$ and residual $4/5$, outside the
ternary coefficient box. The extended list, with quotient $3/5$,
does have a same-parity subset difference below two.

## What the published results supply

[[../library/erdos_1945_lemma_littlewood_offord/theorem_1|Erdős's real Littlewood–Offord bound]]
(1945, Theorem 1, p. 898) counts sign assignments with multiplicity.
For real coefficients of absolute value at least one, an open interval
of length two contains at most $\binom N{\lfloor N/2\rfloor}$
of the $2^N$ signed sums. This is an upper bound, not a concentration
lower bound or a near-zero existence assertion. Its proof reduces to
an antichain: after making coefficients positive, comparable subsets
give signed sums at distance at least two. The usual permutation-chain
count gives $\sum_{A\in\mathcal F}\binom N{|A|}^{-1}\le1$,
which proves the required bound. This deduction was checked directly.

[[../library/kleitman_1965_lemma_littlewood_offord_distribution_certain_sums/theorem_i|Kleitman's complex extension]]
(1965, Theorem I, p. 251) assumes coefficient magnitudes strictly
greater than one and gives the same binomial upper bound in a unit
circle. Its
[[../library/kleitman_1965_lemma_littlewood_offord_distribution_certain_sums/theorem_ii|Theorem II]]
(pp. 251–252) concerns a fixed partition $T,S\setminus T$ of the
**indices**. It forbids a comparable pair whose difference is contained
in one part. This partition is not subset-cardinality parity. Its
contrapositive need not return an odd rank difference: the four even
subsets of a three-element set exceed the middle-level size three,
but every comparable difference has even size. Taking $T=\{0,1\}$
gives the allowed conclusion $\{0,1\}\supset\varnothing$.
The statements and this interface were checked against the print;
no whole-proof verification of Kleitman's paper is claimed here.

For a published inverse theorem, use Tao–Vu,
[*Inverse Littlewood–Offord theorems and the condition number of random discrete matrices*](https://annals.math.princeton.edu/2009/169-2/p06),
Annals of Mathematics 169 (2009), Corollary 2.7, p. 600.
For fixed positive $B,\alpha$ and $0<\mu\le1$, at sufficiently
large $N$, its hypothesis is
$P_\mu(v)\ge N^{-B}$ for an integer multiset, where $P_\mu$
is the largest atom of the independent lazy signed sum. Its conclusion
is a generalized arithmetic progression of bounded rank and polynomial
volume containing all but $N^\alpha$ entries, with a polynomially
bounded common multiplier carrying each generator to an input entry.
The [published statement](https://annals.math.princeton.edu/wp-content/uploads/annals-v169-n2-p06.pdf)
was inspected; its proof was not audited. Neither coefficient-sum
parity nor a nonzero residual below a specified physical scale is a
conclusion.

The stronger progression conclusion in Nguyen–Vu,
[*Optimal inverse Littlewood–Offord theorems*, arXiv:1004.3967v2](https://arxiv.org/abs/1004.3967v2),
Theorem 2.1, retains the point-concentration premise
$\rho(V)\ge N^{-B}$. For fixed $0<\varepsilon<1$, it gives a
proper symmetric progression of rank $r=O_{B,\varepsilon}(1)$,
size $O_{B,\varepsilon}(\rho(V)^{-1}N^{-r/2})$, and at most
$\varepsilon N$ exceptional coefficients. This is an inspected
statement only: no proof is imported, and no clause-by-clause identity
of that edition with the journal text is assumed.

## The premise fails on an infinite actual word family

[[theory/models_computation/L5461_one_block_concentration_failure/_index|L5461 gives an explicit counterfamily to uniform concentration]].
For $w=(1^{K-1},e)$ and positive conductor, the actual coordinates are
$x_j=C(3/2)^j-1$. Equal-cardinality subset sums are distinct, by
the uniquely least power of two in a putative relation. Thus

$$
P_1(\rho_0,\ldots,\rho_{K-1})\le\frac{K+1}{2^K}.
$$

Adding the block quotient cannot increase maximal point mass. A
fixed-coefficient-sum argument modulo three gives an exponential bound
for every fixed lazy parameter $0<\mu\le1$ as well. Infinitely
many of these words are primitive with all rotations greater than one.

Passing to continuous concentration at the required scale does not
repair this premise. The even-indexed coordinates have ratio $9/4$
after the common affine translation. Their subset sums are more than
one apart. Conditioning on the other signs gives, on both lists,

$$
\sup_t\Pr\!\left(\left|\sum_j\epsilon_jx_j-t\right|<1\right)
\le2^{-\lceil K/2\rceil}.
$$

This refutes a uniform inverse-polynomial lower bound from literal
recurrence and positivity alone. It does not refute an integer-only
premise, nor a dichotomy that constructs a residual on its
low-concentration branch. These one-block words already lie in
[[theory/g0_cycles/L1060_signed_block_and_motif_calibration/_index|the existing one-block residual calibration]].
Their role here is to decide the proposed import's hypothesis.

## Concentration does not supply the missing nonzero gap

Let $S_A=\sum_{j\in A}x_j$. Since each $\rho_j$ is odd,
$S_A=S_B$ always implies $|A|\equiv|B|\pmod2$, even on a
nonintegral rational cycle. Thus every exact collision is in the
even-sum class and is zero. L5460 consumes a different event:

$$
\Pr\bigl(0<|S_A-S_B|<2,\ |A|\equiv|B|\pmod2\bigr)>0,
$$

for independent uniform subsets $A,B$. This is a sufficient finite
selector interface; enumeration recovers its witness. It is stronger
than mere positive collision mass and remains unproved uniformly.
For $(1,2,2)$ its value is $1/8$ on rotations and $17/256$ on
the extended list, whereas the respective exact collision probabilities
are $1/8$ and $1/32$. Equality of the first pair of numbers has no
logical significance: they count disjoint events.

For any list of odd integers in $[1,M]$, every odd coefficient sum
has residual magnitude at least one, and every nonzero even coefficient
sum has magnitude at least two. Nevertheless its subset sums occupy
at most $NM+1$ integers, so its largest atom and collision probability
are both at least $1/(NM+1)$. On repeating a fixed list, this meets
a polynomial concentration premise for arbitrarily large $N$.
The full numerators lie in the rank-one progression
$\{k\Delta:|k|\le M\}$. Hence even an exact rank-one structure
does not supply the missing gap.

Complete controls are the $3x-1$ cycle $(5,7)$ with word $(1,2)$,
and the $5x+1$ cycle $(13,33,83)$ with word $(1,1,5)$.
Their natural block coordinates are respectively $1$ and $5$:
for an odd multiplier $m$ and offset $c$, use
$((m-2)x+c)/2^k$, which obeys
$m^k a=c+(m-2)2^\ell x_{\mathrm{next}}$.
The exact tests repeat each **complete** word 1, 2, 3, 5, 8 and 20
times, retaining its full conductor. Every tested odd gap is at least
one and every nonzero even-sum gap at least two. The parity argument
proves these lower bounds for all repetition counts. A repeated unit
list gives the same obstruction at the sharp real Littlewood–Offord
concentration scale.

## Whole-target sketch and reopening condition

Encode a hypothetical nonterminal positive integer cycle using its
full conductor and extended odd coordinates. **[Held]** Any odd-sum
integer coefficient vector with residual below one contradicts the
odd integrality of that one orbit. **[Held]** L5460 constructs it
from a nonzero even-sum residual below two. **[Gap]** Construct that
input from the literal recurrence with a controlled coefficient bound,
or supply a different odd residual directly.

A uniform concentration lower bound on all positive rational words is
false by L5461. The conditional progression conclusion, even when its
premise holds, leaves the gap open by the integer controls. Reopening
requires a recurrence-derived **nonzero** same-parity near-difference
estimate after subtracting exact-collision mass, or a high/low
concentration dichotomy whose two branches each construct the residual
or an admissible descent. An integer-only structural input is another
possibility, but none is supplied here. A bound on unrestricted Bezout
coefficients without a new selection estimate would retain the existing
gcd equivalence.

The unit conversion itself also holds for both cousin maps. A successful
supplier must therefore use additional multiplier-three, positive-unit
structure and fail on their complete cycles. The existing
[[research/g0_cycles/uniform_gcd_cycle_exclusion/signed_carry_residuals|signed-carry constructions]]
give that structure on their specified families: L1060 calibrates small
blocks, L1062 supplies a separated grid, and L1061/L1063 use a
contracting repeated-base recurrence with bounded forcing. Their
statements were inspected as comparisons; no new arbitrary-word
decomposition follows from the source theorems above.

The [evidence](evidence/_index.md) retains the exact first tests. The
new results are author-recorded, and no keystone or whole-cycle
exclusion is asserted.
