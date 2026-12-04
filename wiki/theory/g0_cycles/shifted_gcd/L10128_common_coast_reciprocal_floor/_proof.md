---
name: theory/g0_cycles/shifted_gcd/L10128_common_coast_reciprocal_floor/_proof
title: "An unconditional reciprocal packing period bound"
desc: "Ordinary two-sided packing bounds the reciprocal phase sum independently of period and forces m>2^3125 by certified continued fractions."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# An unconditional reciprocal packing period bound

***

Use K=1551848006402113504948370330097145984603738386486617026684794267558205,
a=3^266,b=2^422, alpha=a/b and Z_next=lambda Z+K, lambda in {alpha,3alpha/2}.
Write E=422m+n and T=266m+n for a word of length m with n ones.

Take the least period. Equal ordinary values would have equal deterministic
futures and hence contradict primitivity. L10124's unconditional context
packing therefore gives

    #{i: Z_i<Qmin(j)} <= 2^(2j+1),
    Qmin(j)=2*(ab)^(j+1),   Z_i>=Qmin(3).

The finite representative exclusions are supplied by L10124. Its qualified
analytic conclusions are not consumed.

Put C=ab. Every phase belongs to exactly one band
[Qmin(j-1),Qmin(j)), j>=4. Hence, with no dependence on m,

    sum_i 1/Z_i
      <= sum_(j>=4) 2^(2j+1)/Qmin(j-1)
       = sum_(j>=4) (4/C)^j
       = 256/(C^3*(C-4)).                         (1)

The sum can be extended to infinity because its terms are positive and its
ratio is below one; the original phase set is finite. Taking products of
the actual adjacent equations gives

    0<Lambda=E ln2-T ln3
      =sum_i ln(1+K/(lambda_i Z_i))
      <=(K/alpha) sum_i 1/Z_i.

The exact elementary lower bound ln2>2/3 now gives

    0<E-T log2(3)<B0,
    B0=(3Kb/(2a))*256/(C^3*(C-4))<2^-3135.        (2)

The final inequality is checked with integers and Fractions. No decimal logarithm estimate is used. Rational cycles do not inherit (1): their
common denominator q introduces the factor q in L10124's packing theorem.
Consequently the high rational controls do not contradict this argument.

The adjacent evidence recomputes the exact numerical certificate.

## Exact continued-fraction consumer

An uncertified floating-point value plus an arbitrary error margin would
not certify this consumer. The following enclosure uses no floating point.

For d=3,2 respectively use

    ln((d+1)/(d-1))=sum_(k>=0) 2/((2k+1)d^(2k+1)).

At scale 2^7000 round each retained term down. The number of terms bounds
the total rounding loss; an explicit geometric majorant makes the omitted
tail less than one scaled unit. Dividing the resulting positive intervals
encloses x=log2(3) in an interval of width below 2^-6980. Continued-fraction
steps are accepted only when both endpoints have the same integer part,
and reciprocation reverses the interval endpoints. There are 2041 common
terms, more than sufficient for the consumer.

With convergents indexed starting at zero, the exact output gives N=1829,

    q_N+q_(N+1)<=2^3135,
    q_(N+1)>267*2^3125,
    a_(N+1)=7, a_(N+2)=4.

The entire integers q_N and q_(N+1) are saved, not just their bit lengths.
The convergent error theorem gives

    |q_N*x-p_N|>1/(q_N+q_(N+1))>=2^-3135.

For every integer 0<q<q_(N+1), the best-approximation property gives
|q*x-p|>=|q_N*x-p_N| for every integer p. Applying this to q=T and p=E
contradicts (2) unless T>=q_(N+1). As n<m for positive closure,

    m>T/267>=q_(N+1)/267>2^3125.                  (3)

The checker also bounds the signed convergent error directly from the
rational interval as a separate check on the chosen index. No Rhin bound
or uncertified logarithm evaluation is used in (1)-(3). This is a lower
bound on a hypothetical period, not a proof of nonexistence.
