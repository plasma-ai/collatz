---
name: research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_quotients/selection/counting_limits
title: "Counting limits and contiguous retention"
desc: "The exact six counting-room types do not imply a selector-size barrier; contiguous retention has a separate integer obstruction."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Counting limits and contiguous retention

***

For integers p>=1,k>=1 and D=2^p-3^k>0, the inequality binomial(p,k)>=D holds
exactly at

    (2,1), (5,3), (8,5), (16,10), (27,17), (46,29),

conditional on the effective-measure interface stated below. None of
these types contains a nonterminal ordinary unit cycle. These are
author-recorded conclusions about counts and exceptional types; they
do not classify possible proof methods.

## Exact finite and tail argument

Let k_t be the largest integer with 3^k_t<2^p. If k<k_t then
D>2*2^p/3, whereas binomial(p,k)<=2^(p-1) for p>=2. At k=k_t,
integer comparisons and exact binomial coefficients through p=5000 give
precisely the six pairs displayed above. The
[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_quotients/selection/evidence/_index|complete finite check]] selects k_t without
rounded logarithms.

For p>=5000, 3^63<2^100 gives k_t/p>63/100-1/p>5/8.
Binary entropy H decreases above 1/2, and

    2^408 < (5^5*3^3)^25

is exactly H(5/8)<24/25. The binomial bound
binomial(p,k_t)<=2^(p H(k_t/p)) gives a strict upper bound 2^(24p/25).
For example that standard bound follows by retaining one term in
(t+(1-t))^p=1 with t=k_t/p.

The exact consumed interface of
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] is
abs(log_2(3)-a/b)>1/(360*b^(143/10)) for every integer a and b>=1,
with the published-source and provenance qualifications recorded there.
It is consumed as that existing interface; no re-derivation of the
external effective measure is claimed here. At a=p,b=k it gives
Lambda=log(2^p/3^k)>1/(540*k^14), using log(2)>2/3. Then
1-exp(-Lambda)>min(Lambda/2,1/2) yields

    D > 2^p/(1080*k^14) >= 2^p/(1080*p^14).

The integer inequalities

    2^200 > 1080*5000^14,
    5001^350 < 2*5000^350

show 2^(p/25)>1080*p^14 for all p>=5000: the second makes this
ratio strictly increase at every subsequent integer. Thus binomial<D
throughout the tail. There is no floating-point threshold in this proof.

At a cycle minimum X the product formula gives
log(2^p/3^k)<k/(3X), while log(1+D/3^k)>D/2^p. Hence
X<k*2^p/(3D). At the six types, the respective integer minimum caps
are 1,6,32,33,149,391. Exact native iteration from every positive
integer through 391 reaches 1; its maximum visited shortcut value is
6560. This excludes nonterminal cycles at those types without a large
external convergence-verification premise.

## Why cardinality does not select zero

At (4,2), binomial=6<D=7 but S(1010)=7 and S(0101)=14. More
generally S((10)^n)=4^n-3^n, although binomial(2n,n)<4^n-3^n for
n>=2. At (5,3), binomial=10>D=5, but none of the ten numerators
vanishes modulo 5. A pigeonhole collision is not a prescribed zero.
The terminal-power examples test that logical inference; they do not
provide a nonterminal unit source.

A source-specific argument can in principle certify one output word.
Neither a family larger than the modulus nor a common divisor forced
on the entire family is a necessary condition for that certificate.
The counting deficit therefore proves no exponential-family necessity
and no exhaustive obstruction to polynomial-size or single-word rules.

For any nonempty family of N words modulo D, the ratio of the largest
fiber to the mean N/D is at least D/N. An exponentially large ratio
can result solely from the small mean. At p=24 in the top type, fixing
eight leading zeros leaves 16 words with largest fiber one, giving
ratio 2428309/16. This is not evidence of occupancy at zero.

Prime factors also remain coupled. At (10,6), D=295=5*59. There
are 60 words with S=0 modulo 5 and ten with S=0 modulo 59, but none
with S=0 modulo 295. Separate rotation-sized fibers need not intersect.

## Contiguous insertion uses integer congruence

Let an actual ordinary source traverse the full word w from an integer
X with 0<X<Q=2^p. If another positive integer Y traverses the same
contiguous word, both endpoints are integers and

    Q divides 3^k(Y-X), hence Q divides Y-X.

Thus Y>=X. Each retained affine prefix is increasing, so the phase
at the old maximum cannot decrease. This proof applies to any odd
multiplier and odd offset subject to the same integer and size hypotheses.

For the unit plus-three insertion w u, put a=|u|, b=#1(u),
D'=2^a Q-3^b A and N=S_u-(2^a-3^b)X. Then

    Y=X+Q*N/D'.

With D'>0 and ordinary X, integrality is exactly D'|N. If N<0,
then 2^a>3^b and
0<-N<(2^a-3^b)Q<D', so no integer output exists. N>0 raises the
retained maximum. At N=0 the orbit is unchanged and u is a power of
the least-period word at that cut. It need not be a power of a
repeated display: w=1010,u=10,X=1 is a counterexample to that wording.

[[theory/models_computation/L9583_positive_unit_word_size_bounds/_index|L9583]] supplies M<Q, with its stated L328 dependence, also for
rational positive unit cycles. The essential integer-only step above
is Y-X in Q*Z, not the size inequality. Rational unit 19/5 and 5/7
have M<Q but do not supply it. At offset 235 the source minimum 893
exceeds Q=32; N=235-893=-658=-14*47 and D'=47 give the native
output minimum 445. Its complete admissible r range is 1,2,3 with
only r=1 accepted. Odd native scaling preserves the certificate, not
unit integrality.

One contiguous whole-word cylinder is the premise. It does not prohibit
distributed insertions or require removing every source arc incident
to the maximum. The [paid distributed witness](carry_placements.md)
keeps the actual outgoing 0 arc at the maximum.
