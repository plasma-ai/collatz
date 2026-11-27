---
name: theory/g2_divergence/L12996_recovery_lattice_closure/_proof
title: "Recovery divisibility and closure proof"
desc: "Both native colorings give an exact recovery lattice; native valuations and nonnative denominators give a finite bounded closure."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# Recovery divisibility and closure proof

This proves [[theory/g2_divergence/L12996_recovery_lattice_closure/_index|L12996's
stated algebraic and closure assertions]] at author standing. Write
non6(z)=|z|/(2^v2(z)3^v3(z)) for a nonzero integer z. For a positive
rational, its numerator core means non6 of its reduced numerator.

## Why these triples describe small-carrier recovery

At a fixed cut let a small positive value z<X/4 be compared to a recovered
Y>=X/2, with complete price J<X/4. Write Y/z=m/d in lowest terms.
Then m-d>m/2. The primitive comparison has absolute coordinates
m,m-d,d, and J/Y is their non6 product divided by m.

If either large coordinate m or m-d had no factor 2 or 3, its core alone
would give J/Y>=1/2, contradicting J<X/4<=Y/2. Coprimality therefore
puts a positive power of 2 on one large coordinate and a positive power
of 3 on the other, leaving d prime to6. This gives m=u'P',
m-d=v'Q', with gcd(u'v'd,6)=1. The no-new-nonnative-denominator
condition of L12988 says d divides the incoming numerator core. Its
complete price is exactly z u'v'. The statement of this claim retains
only the algebraic conditions; the price thresholds motivate their use.

## Common native powers

Use the notation in the statement and put g=gcd(d,D). Since d,D are
prime to6, so is g. If M and m carry the same native prime, then

    Dm-dM=M(m-d)-Nm.

Both terms on the right are divisible by
L=gcd(P2,P2')gcd(P3,P3'). Dividing by g preserves this divisibility.
Consequently D1m-d1M=kL and w=1+kL/(d1M). Here k=0 is exactly
w=1. Because m/d and M/D are reduced, w=1 means m=M,d=D: the
old inverse recovery.

If the larger terms carry different native primes, use instead

    Dm+dN=Mm-N(m-d).

Again each right-hand term is divisible by L, giving
D1m+d1N=kL and w=kL/(d1M)-N/M. In this case k>0.

For w!=1 in the first case, |k|>=1, so
L<=d1M|w-1|<=(B+1)d1M. In the second case,
L<=kL=d1M(w+N/M)<(B+1)d1M. Since M=uP, multiplication by
PQ/L gives

    (PQ/L)d1 >= Q/((B+1)u).

Thus a different bounded recovery needs either sufficient loss of the
old common native powers or a sufficient divisor part d1 beyond D.
If d divides D, d1=1. Increasing both native powers then fails whenever
Q/u>B+1. No assertion excludes crossed exponent choices or d1>1.

## Two recoveries and contraction

For a more local restriction suppose two recoveries from the same z have
opposite larger-term colors:

    r1=u 2^i/d, r1-1=a 3^h/d,
    r2=v 3^j/e, r2-1=b 2^k/e.

All coefficients and d,e are positive and prime to6, and both triples
are primitive. Set g=gcd(d,e), l=lcm(d,e), and E=l(r1-r2), an
integer. Substituting each equation with r_i-1 gives

    2^min(i,k) divides E+l,
    3^min(h,j) divides E-l.

If 0<|r1-r2|<1, then 0<|E+l|,|E-l|<2l. Put
beta_i=(Y_i-z)/J_i, where Y_i=z r_i. Since J1=z u a,
beta1=3^h/(du), and 2^i=d a Y1/J1>d beta1. Both native powers
of the first recovery are therefore at least d beta1. The corresponding
bound for the second is e beta2. The two divisibilities force

    min(d beta1,e beta2)<2l,
    beta1<2e/g or beta2<2d/g.

In particular equal divisors cannot contract the residual if both
beta_i>=2. Different divisors can: z=35/11, r1=16/7 and r2=9/5
give outputs80/11 and63/11 and residual17/11. Here l=35,E=17,
4 divides52, 9 divides-18, and beta1=9/7,beta2=4/5.

## Strict numerator-core descent

Write the incoming original as q=2^e3^f U/V, in lowest terms in its
nonnative parts. For two reduced multipliers with denominators d,e
dividing U, their difference is E/l, with l=lcm(d,e) dividing U.
If 0<|E|<l, reduction of q|E|/l gives numerator core

    U'=U non6(E)/(l gcd(V,non6(E))).

The formula uses gcd(U/l,V)=1; native powers of E do not contribute
to its core. Since non6(E)<=|E|<l, U'<U. Any sequence of these
strict contractions is finite by descent in the positive integers.

## Positive-difference closure without contraction

Let gamma=2^e0 3^f0/V0. Initially q*/gamma=U0 is an integer.
More generally each obtained q has native valuations at least e0,f0
and nonnative denominator dividing V0. A recovery with d prime to6
and d dividing the incoming numerator core cannot decrease either
native valuation or enlarge that nonnative denominator. Positive
differences preserve both properties, as is also seen by putting them
over a common denominator. Thus every positive result is an integer
multiple of gamma. This proves the closure assertion by induction.

Now assume a positive shortcut-three source with X_t/P_t<=K. The
upper value body P_t q<=C_v X_t implies q<=C_v K. A fixed positive
rational lattice has only finitely many members in this interval.
For any one q=2^e3^f U/V and t>e,

    den(P_t q)>=V 2^(t-e),
    X_t<=K(3/2)^t,
    den(P_t q)^2/X_t^3 >= (V^2 2^(-2e)/K^3)(32/27)^t.

The last expression tends to infinity. Thus each of the finitely many
eligible q fails the leading body after a finite time, and so does their
union. This is the fixed-row expiry mechanism of
[[theory/g2_divergence/L12988_paid_source_schedule_compactness/_index|L12988]],
applied to an entire bounded lattice closure.

## Scope, controls and verification record

The integer identities and core descent are map-independent. The last
application uses a single source with bounded X_t/P_t and the three-map
growth factor32/27. Replacing three by five changes it to32/125, so that
argument no longer proves expiry. No whole-H2 or leastness forcing is
contained in this lemma. Its hypotheses do not hold merely because a
formal word has a bounded run envelope.

Introducing a native denominator is outside the closure. The complete
ratios of [[theory/g2_divergence/L12993_paid_affine_return_blocks/_index|L12993's
two supported finite schedules]] lower native valuations, and therefore
provide tested escapes from this obstruction. The closure theorem is not
an obstruction to the full affine supplier.

The proof is author-recorded, without independent review. The exact
off-fixture checks exercise both recovery orientations and nonzero
contractions; the finite bank replay separately checks five fixed paid
prefixes, full prices, terminal bodies and both support obligations.
Those finite tests do not replace the proof or enlarge its hypotheses.
