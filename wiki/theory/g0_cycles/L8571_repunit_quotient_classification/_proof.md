---
name: theory/g0_cycles/L8571_repunit_quotient_classification/_proof
desc: "Elementary classification of geometric repunit quotients that are powers of three."
tags: []
sources: []
created: "2026-10-28T02:12:39Z"
updated: 2026-10-28T02:12:39Z
---

# theory/g0_cycles/L8571_repunit_quotient_classification/_proof

***

The [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/conventions|source law, original members and recipe conventions]] apply throughout. Evidence filenames below are relative to [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/evidence/_index|the shared evidence owner]]. All arithmetic and probability arguments have author standing only.

For integers a|n, 1<=a<=n, put Q(n,a)=(2^n-1)/(2^a-1). The case a=n is Q=1.

**Proved, author, elementary with a bounded exact enumeration.** If
Q(n,a)/Q(m,b) is a power of three, its exponent has absolute value at most
two. The complete possibilities, apart from identical parameters, are:

* Both Q values are one.
* One is one and the other is Q(2,1)=3 or Q(6,3)=9.
* n=m, and the distinct divisors {a,b} are {1,2} or {3,6}.
* Unequal nontrivial lengths: Q(2,1),Q(6,3), or any two different-length
  entries in {Q(3,1)=7,Q(6,2)=21,Q(6,1)=63}.

Only the cases whose divisors divide the common n are admitted in the third
item. Overlap between items is harmless.

Here is the finite reduction, without a primitive-divisor theorem. Write
U_j=2^j-1, and suppose first n>m and a<n,b<m. Let d=gcd(n,m). The identity

    gcd(U_n,U_m)=U_d

implies U_n/U_d and U_m/U_d are coprime. Equality of the prime-to-three parts
of U_n U_b and U_m U_a therefore implies

    strip3(U_n/U_d) divides U_a.

The elementary valuation formula v3(U_n)=0 for odd n and
v3(U_n)=1+v3(n/2) for even n follows by factoring the initial even exponent
and applying the binomial expansion to powers of three. In particular
3^v3(U_n)<=3n. It follows that

    2^(n-d-a) < 3n.                                   (Q1)

Both d and a are proper divisors of n. Unless a=d=n/2, their sum is at most
5n/6, so Q1 gives 2^(n/6)<3n. This is false for every n>=64: it fails at 64,
and 2^(n/6)/n is increasing thereafter. Thus n<=63.

If a=d=n/2, U_n/U_d=2^(n/2)+1 is coprime to U_a. Its prime-to-three part
must be one, so it is a power of three. The only positive exponents j with
2^j+1 a power of three are j=1,3. Indeed even j gives no divisibility by
three; for odd j>=3 reduction modulo eight makes the exponent of three
even, and factoring 3^(2r)-1 gives two powers of two differing by two,
namely two and four. Thus n=2 or 6, also below 64.

It remains to check all 1<=m<n<=63 and all proper divisors. Grouping Q values
by their prime-to-three part gives exactly the unequal-length entries in the
list. The complete enumerator is repunit_check(63) in
evidence/util/repunits.py. It checks every admissible pair, not a sampled
coefficient range. There are 42 distinct same-group pairs in that finite
check. The only unequal-length pairs are (3,9), (7,63), (7,21). The separate
check through 512 is a regression and is not needed for the reduction.

For n=m and a!=b, the equation reduces to U_b/U_a being a positive power of
three, after choosing b>a. Then U_a divides U_b, hence a divides b. A
geometric repunit Q(b,a)>1 is a pure power of three only when (b,a)=(2,1)
or (6,3). For completeness: if a is even, its ternary valuation is v3(b/a),
so Q(b,a)<=b/a would be necessary, contradicting its size. If a is odd,
b/a must be even. Factor off 2^a+1; the remaining geometric sum in 2^(2a)
again cannot be a power of three unless it has one term. The preceding
2^a+1 calculation finishes. This also treats the Q=1 cases.

### Q applied to actual top cancellation

For a three-height canonical form with top height J, middle height J-m and
bottom height J-m-d, put g=2^gcd(m,d)-1. Orient its top coefficient positive.
Its vector in top/middle/bottom order is

    (2^m Q(d,gcd(m,d)), -(2^(m+d)-1)/g, (2^m-1)/g).   (Q2)

If two such forms have the same highest label and their actual normalized
top coefficients cancel, then

    m_1-s_1=m_2-s_2,
    Q(d_1,gcd(m_1,d_1))/Q(d_2,gcd(m_2,d_2))
        =3^(t_1-t_2),
    |t_1-t_2|<=2.                                    (Q3)

This follows from Q, not from global branch tails. The pure-power-of-two
family Q=1 allows d to be any divisor of m, and cannot be discarded.
For nontrivial Q on both sides, different d are confined to the displayed
small exceptions. These are restrictions on genuine same-top cancellation;
they do not classify leading zero groups on different actual labels.

Equal unnormalized top coefficients have a particularly simple classification:
either (m,d,g) coincide, or both top coefficients are 2^m and d ranges over
the divisors of m. For Q>1, the binary positions in
1+2^g+...+2^(d-g) recover g and d. When Q=1 they do not recover d.

The asserted uniqueness of lower heights in the lower-height uniqueness assertion is consequently
false. A literal counterexample on UOD seed 4 is

    T1=21x139-85x162+64x231,
    T2=9x148-73x169+64x231.

Their height triples are (31,33,39) and (30,33,39), their actual branches are
both (1,4), both signs are positive, and their only common label is 231.
The exact reproduction is evidence/util/height_witness.py. The forms are not close;
closeness was not a hypothesis of the claimed coefficient uniqueness.
