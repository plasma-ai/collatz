---
name: theory/g0_cycles/shifted_gcd/L11924_repaired_lifetime_consumer/_proof
title: "Proof: A physical-source lifetime criterion"
desc: "A physical-source lifetime criterion."
tags: []
sources: []
created: "2026-10-29T18:15:00Z"
updated: 2026-10-29T18:20:58Z
---

# Proof: A physical-source lifetime criterion

***

Use a=3^266,b=2^422 and the actual K. The range calculation and its
finite census are specified on the escape-supplier research page and in
evidence/util/source_census.py. At radius seven, all 32768 least complete
sources fail the next allowed input. A cycle phase below its complete
modulus would be that least source and would continue, so
Z_min>=2(ab)^8>2^6749.

For theta=log2(3), if q_k<=R<q_(k+1) are consecutive continued-fraction
denominators, then ||R theta||>1/(q_k+q_(k+1)). On a cycle the upper
bound in L11923 is Lambda<(b/a)Km/Z_min. A 24000-bit interval enclosure
of theta supplies 6975 certified common continued-fraction terms. For
each mu=1,...,3254 the exact evidence checks

    2(ab)^8*(693147/10^6)*a
      >= b*K*2^mu*(q_k+q_(k+1)),

where q_k<=267*2^mu<q_(k+1). Since ln2>693147/10^6, this contradicts
m<=2^mu. Thus m>2^3254. The case m=1 is separately excluded by b-a>K.
The calculation at mu=3255 does not pass this same bound. The census
and continued fractions are exact finite evidence, not a uniform escape
argument or an independent verification tier.

Put x=log2(m)>3254 and c=4218/5. L11923 gives
h_min<353+15x. In L11920's proof choose
k=floor((h_max-1)/c), j=k-1. Its packing bound gives
j>=x/2-5/2-1/c>1624, hence the integer j is at least 1625.
The long proper low arc consists of more than 6000(j+1)+600000
distinct valid-input phases below 2^(c(j+1)+1). Every phase lies in I.
The stated hypothesis directly contradicts that arc. This uses the
actual arc height, not an upper bound on its variable context moduli.

For the auxiliary, a segment with T valid inputs starts at
Z_0>=Lambda_I(T). If T>6000(j+1)+600000, then

    (703/5000)*T-84359 > c*(j+1)+1,

contradicting its height cap. The last counted phase must be a valid input;
an unspecified terminal output cannot be counted without adjustment.
Repeating a cycle word also shows directly that any lifetime lower bound
tending to infinity excludes a cycle.

The quantitative hypothesis on all segments is stronger than the target
and is not asserted to follow from Collatz. Restricting it to the proper
arcs selected from hypothetical ordinary cycles gives a Collatz-implied
form equivalent to this cycle exclusion by the proved consumer. That
equivalence is neither a method barrier nor a keystone classification.
