---
name: research/g0_cycles/uniform_gcd_cycle_exclusion/certificates
desc: "S-integer cycle certificates: weighted-pair and bounded-positive-mass obstructions, exact repeat packing, and the missing arithmetic covering input."
tags: []
sources: []
created: 2026-10-24T11:59:31Z
updated: 2026-10-24T12:57:39Z
---

# research/g0_cycles/uniform_gcd_cycle_exclusion/certificates

***

The target is L526. Write $x_i=\rho_i/\Delta$ for the odd rational
cycle of a primitive word, with $\Delta>0$. Every value is a 2-adic and
3-adic unit. For $H(z)=|z||z|_2|z|_3$, full integrality implies
$H(z)\ge1$ for every nonzero $z\in\mathbb Z[1/6][x_0,\ldots,x_{K-1}]$.
This consumes integrality exactly: with reduced denominator $q>1$,
a degree-$d$ expression has only the lower bound $q^{-d}$.

Differences of distinct orbit values supply nonvanishing without a
separate zero estimate. Weighted differences do too, since valuations
force the only equality $x_i=2^a3^b x_j$ to have $a=b=0$ and $i=j$.
However, [[theory/g0_cycles/L1057_uniform_weighted_pair_certificate/_index|L1057 refutes coverage by all weighted differences]],
even at a primitive coprime first-positive-cell word, and even after adding
positive weighted sums. Its complete tail
reduction is essential: a finite exponent window alone cannot refute a
statement quantified over all integer exponents.

## Exact pair and repeat identities

For a cyclic cut $w=uv$, put $D(u)=2^{A(u)}-3^{K(u)}$. If $n,m$
are its endpoint values, the two affine arc equations give

$$
\rho(u)D(v)-\rho(v)D(u)=(m-n)\Delta=\rho_j-\rho_i. \tag{1}
$$

Thus [[theory/g0_cycles/L411_theorem_tp_christoffel_exclusion/_index|L411's splitting expression]]
is exactly a pair residual. Its family-specific exclusion remains at its
recorded scope; (1) alone does not supply universal coverage.

If the same length-$\ell$ factor ends at positions $i,j$, then
$v_3(x_i-x_j)\ge\ell$. Also $v_2(x_i-x_j)\ge1$, since both values
are odd local units. Hence

$$
0<|x_i-x_j|<2\cdot3^\ell
\quad\Longrightarrow\quad H(x_i-x_j)<1. \tag{2}
$$

For a split inside the common factor, an identical forward arc with $b$
letters and exponent sum $L$ gives
$x_i-x_j=2^L3^{-b}(x_{i+b}-x_{j+b})$. Its S-norm is unchanged.
Choosing a different split does not create a further norm gain.
The factor $2$ in (2) is justified by the odd endpoint values. Accidental
extra valuations can also create certificates, so repeated factors give
a sufficient condition, not a necessary characterization of all pairs.

Let $P_w(\ell)$ count distinct cyclic factors of length $\ell$, and
$W=x_{\max}-x_{\min}$. If no pair certifies, points whose preceding
length-$\ell$ factor agrees are separated by at least $2\cdot3^\ell$.
Sorting each class in its real interval yields the exact packing inequality

$$
K\le P_w(\ell)\left(1+\left\lfloor\frac{W}{2\cdot3^\ell}\right\rfloor\right).
\tag{3}
$$

In particular, if $P_w(\ell)\le P<K$, a sufficient condition for a
certificate is

$$
2\cdot3^\ell\bigl(\lceil K/P\rceil-1\bigr)>W. \tag{4}
$$

These statements also hold for integer cycles of the sign-control maps,
with the multiplier replacing 3 where appropriate. The known controls
satisfy the reverse size inequalities; no sign-blind exclusion follows.

## Small blocks

In a block $(1^{k-1},l+1)$, $x+1=2^k a$. For $k\ge2$,
the next odd value satisfies $x'-x=(x+1)/2$, so $a<1$ supplies a pair
certificate. For $k=1$, the free anchor $x+1$ does the same.
[[theory/g0_cycles/L1050_small_block_divisor_certificate/_index|L1050 supplies the complete one- and two-block exclusion]],
including its finite remainder and its Rhin qualification.

The claim that this proof uses only $\min a_i<1$ on every nontrivial
rational word is false. The word $(2,1,2)$ gives
$\Delta=5$, odd numerators $(29,23,37)$, and block quotients
$17/5,7/5$. Both exceed one. Its pair residual $37-29=8$ nevertheless
certifies, since $p_6(8)=1<5$. The size argument and L1050's retained
finite divisibility check must remain separate.

## Flat-word attempt and its exact gap

A restricted flat-cycle statement needs a prescribed bound, such as
$x_{\max}/x_{\min}\le R_0$ with fixed $R_0$. Saying merely that a
finite orbit has some bounded spread is vacuous; allowing every $R_0$
returns the whole cycle question. No strict weakening is asserted here.

Put $\Lambda=A\log2-K\log3$. Multiplying the odd recurrences gives
$\Lambda=\sum_i\log(1+1/(3x_i))$. Therefore the harmonic mean is less
than $K/(3\Lambda)$. If the spread ratio is at most $R_0$, then

$$
W<(R_0-1)\frac{K}{3\Lambda}. \tag{5}
$$

Combine (4) and (5). A rigorous sufficient threshold is

$$
\Lambda\ge
\frac{(R_0-1)K}{6\cdot3^\ell(\lceil K/P\rceil-1)}. \tag{6}
$$

For the binary decorations used in L1054, write
$\alpha=A/K\in(1,2)$, $\beta=\alpha-1$,
$a_i=\lfloor(i+1)\alpha\rfloor-\lfloor i\alpha\rfloor$ and
$e_i=a_i+b_{i+1}-b_i$, where $b_i\in\{0,1\}$ only at positions
$a_i=2$. An underlying factor of length $\ell+1$ has at most
$\ell+2$ mechanical patterns. In each, at most
$\lceil\beta(\ell+1)\rceil$ bits are eligible. Hence the explicit bound

$$
P_w(\ell)\le(\ell+2)2^{\lceil\beta(\ell+1)\rceil}. \tag{7}
$$

This count is an upper bound; it need not be attained. In first positive
cells, $\beta=\log_2 3-1+O(1/K)$. Choosing $\ell$ so the right side
of (7) is at most $K/2$ yields a sufficient scale of order
$\Lambda>C_{R_0}K^{1-\gamma}(\log K)^\gamma$, where

$$
\gamma=\frac{\log_2 3}{\log_2 3-1}.
$$

The limiting exponent satisfies $2<\gamma<3$.
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 supplies only the qualified lower bound of order $K^{-133/10}$ for $\Lambda$]],
which does not imply this sufficient threshold. No actual cell attaining
that weak lower bound is asserted, and no flat counterexample is supplied.
The conclusion is a missing estimate, not an impossibility theorem for
all unconditional flat-word arguments. A stronger factor count, a smaller
within-class real difference, or a stronger logarithm measure could repair
this restricted route; none is established here uniformly over its words.

## Positive combinations and the remaining arithmetic input

Allow arbitrary nonnegative integer coefficients. Then nonvanishing is
automatic, but mere existence of a certificate is equivalent to the original
integrality test. To see this, set
$g=\gcd_i\rho_i=\gcd(\rho_0,\Delta)$, the equality following from the
rotation recurrence, and put $q=\Delta/g$, $n_i=\rho_i/g$.
The positive integers $n_i$ have gcd one.

Their additive semigroup contains every sufficiently large integer. An
elementary proof takes residues modulo $n_0$: the $n_i$ generate the whole
finite additive group, and a shortest nonnegative path to a residue has
at most $n_0-1$ edges. Every residue has a representative no larger than
$(n_0-1)\max_i n_i$. Adding multiples of $n_0$ proves the assertion.
Choose a sufficiently large power $2^v$ in this semigroup, say
$\sum c_i n_i=2^v$. Then

$$
H\left(\sum_i c_i x_i\right)=H(2^v/q)=1/q.
$$

Conversely every positive combination has norm at least $1/q$, so the
minimum is exactly $1/q$. It is below one exactly when $q>1$.
This construction is effective word by word but supplies no new exclusion
of $q=1$. Its existence should not be described as an unproved mixing
theorem; a useful new supplier would need additional coefficient or height
control that actually forces $q>1$.

The complete weighted-pair failure closes that proposed universal supplier.
A concrete larger family survives its counterexample. On L1057's word,
$2x_{170}+x_{167}+x_{189}$ is certified by divisibility of its numerator
by $34992=2^4 3^7$ and a quotient strictly below $\Delta$.
The unrestricted four-sum statement is false even for one block:
$(1,1,3)$ has $\Delta=5$ and numerators $(19,31,49)$. Its fifteen
four-sums, with repetition, have 6-free parts

```text
19, 11, 53, 25, 59, 17, 7, 65, 37, 83, 31, 71, 5, 89, 49.
```

None is below 5. The corrected supplier restricted to primitive
positive words with at least three odd/even blocks asserted that there exist indices
$i,j,k,l$, with repetition allowed, such that
$H(x_i+x_j+x_k+x_l)<1$. Together with L1050's separate one- and
two-block exclusion, this would imply L526. It is false:
[[theory/g0_cycles/L1058_bounded_positive_certificate_obstruction/_index|L1058 supplies an exact three-block counterword and an unbounded-block counterfamily]].
The small word has blocks $(9,2),(18,18),(27,12)$, hence
$(K,A,m)=(54,86,3)$. Its complete four-sum enumeration has minimum
6-free numerator $34602749839507135849211105$, strictly above
$\Delta=19221515452296207490805095$.

The family has a complete finite word-by-word test. If any $x_i<1$,
four copies of it work, since $H(4x_i)=x_i$. Otherwise, for a candidate
sum numerator $N$, a certificate's smooth part exceeds $N/\Delta$.
Multiplying its prime factors one at a time until this threshold is first
crossed produces a divisor $M=2^u3^v$ with
$N/\Delta<M\le3N/\Delta\le12x_{\max}$.
For each such modulus, collect the least pair numerator in every residue
class and match complementary residues. A matched four-sum below
$M\Delta$ certifies; the minimum representatives cannot lose an existing
certificate. Repeated indices require no disjointness restriction.

The test is complete word by word; it does not guarantee a positive answer.
L1058 also rules out replacing four by any other fixed positive coefficient
mass bound, even after excluding finitely many block counts. Its proof
uses the compact set $\{0\}\cup\{(2/3)^d:d\ge1\}$ in $\mathbb Z_2$.
A sum of $t$ members can never equal $t$: in the real ordering it is at
most $2t/3$. A finite 2-adic modulus therefore separates them. Long blocks
realize these residues; congruences of their even-run lengths control the
3-adic valuation; near-critical contractions give arbitrarily large real
minima. This is a structural obstruction to that whole proposed repair,
not merely a failed finite search.

For four terms, modulus $8192$ already suffices. Taking blocks
$U=(2301,1346)$ and $V=(3631,2124)$ gives the primitive family
$U^{m-1}V$, $m\ge2$. Every value exceeds 1024, every four-sum has
$v_2\le12$ and $v_3=0$, and hence every such norm exceeds one.
Its $m=3$ member is a coprime first-positive-cell word.

## Pair-or-positive-sum hypothesis and the density test

The union of the two failed suppliers is a separate hypothesis: every
primitive positive word with $m\ge3$ has either a nonzero signed S-unit
weighted-pair certificate or a positive four-sum certificate. This union
has not been refuted. L1057's counterword has a four-sum certificate,
while every member of L1058's constructed family has an ordinary pair
certificate. Neither result supports exchanging those two quantifiers.
An integer cycle permits neither kind, so a proof of this union would still
combine with L1050 to imply L526.

A potential mechanism is a carry-dependent dichotomy: long common factors
give pair certificates, while sufficiently rich pair-sum residues might
give a positive four-sum. The second half must include the real size bound.
Here is a precise sufficient density test and its limitation.

For a 6-smooth modulus $M$, form

$$
\mathcal P_M=\{\rho_i+\rho_j\bmod M:
 i\le j,\quad 2(\rho_i+\rho_j)<M\Delta\}.
\tag{8}
$$

Every residue in this set has a representative pair sum below $M\Delta/2$.
For even $M$, it lies in the subgroup of even residues, of size $M/2$;
for odd $M$, use the whole group of size $M$. Write that size as $h_M$.
If $2|\mathcal P_M|>h_M$, the sets $\mathcal P_M$ and
$-\mathcal P_M$ meet. Their two small representatives give a positive
four-sum divisible by $M$ and smaller than $M\Delta$. Thus the density
condition is sufficient, with no heuristic equidistribution premise.

It is not a uniform supplier. Let $q_M$ be the number of unordered pairs,
with repetition, satisfying the inequality in (8), counted before reducing
modulo $M$. On L1057's exact word,

$$
\max_{\substack{M=2^a3^b\\M\le2K(K+1)}}\frac{2q_M}{h_M}
=\frac{391}{20736}<1.
\tag{9}
$$

The maximum is at $M=165888$, with $q_M=782$ and $h_M=82944$.
There are only 112 moduli to check up to
$2K(K+1)=187884$. Above that cutoff the total pair count alone gives
$2q_M\le K(K+1)<h_M$, so the density condition is impossible there.
[The exact density check](evidence/_index.md) recomputes these bounds.
The four-term certificate on this word therefore arises from a specific
complementary-residue coincidence, not from the sufficient density test.
This failure concerns (8); it does not refute weighted residue-counting
methods or every possible additive-combinatorial argument.

The union remains open at a structural statement forcing such a small
complementary pair of residues when all weighted-pair certificates fail.
No such statement is established here, and the density test cannot supply
it. Appending the two failed suppliers is therefore a precisely stated
question, not an implemented repair. A further attempt needs a new rule
for carry-induced coincidences, a coefficient bound that grows with the
word accompanied by a forcing theorem, or an operation that uses full
integer solutionhood before compression. The existing norm and
fixed-polynomial inputs supply none of these rules.
