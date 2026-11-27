---
name: theory/models_computation/source_elimination/L5253_packet_exit_inverse_reserve/_proof
desc: "A control-cycle correction excludes smaller ancestors through the original ternary reserve at every inverse clock."
tags: []
sources: []
created: 2026-10-26T17:30:00Z
updated: 2026-10-26T17:48:53Z
---

# theory/models_computation/source_elimination/L5253_packet_exit_inverse_reserve/_proof

***

Author-recorded proof of [[theory/models_computation/source_elimination/L5253_packet_exit_inverse_reserve/_index|L5253 at tier 0]]. No independent verification or conjecture-level conclusion is asserted.

For the shortcut map T(n)=n/2 on even n and T(n)=(3n+1)/2 on odd n,
write n+1=2^k 3^s v for each positive odd integer n, with gcd(v,6)=1,
and set pi(n)=(k+s,v). Put o=(1,1),
X={(j,v):j>=1,v>=1,gcd(v,6)=1} minus o, and

    Q(j,v)=pi(oddpart(3^j v-1)),   rho(j,v)=2^j v.

The fiber of (j,v) is {2^i 3^(j-i)v-1:1<=i<=j}; rho is its smallest
member plus one. Let L be Q pushforward killed at o, with delta_o=0,
and fix a(j,v)=2^(-j)v^(-2). Write A={j=1},
B={j>=2,3^j v=1 mod4}, D={j>=2,3^j v=3 mod4}.
For the displayed fiber member, i successive odd steps give 3^j v-1;
removing its powers of two gives the same burst endpoint for every i.
These are positive integer fibers, not arbitrary symbolic words.

For an integer l>=3, put s=3l+1. Let n be a positive multiple of
three such that n+5=2^s C, where C is a positive odd integer and
9^l C=31 mod32. Put d=v3(n). In particular, there are infinitely many
sources n=3^d for each l by [[theory/models_computation/source_elimination/L5252_expanding_packet_families/_index|L5252 the exact binary lift]].
Only these explicit guards and the value d=v3(n) are used below.

For the guarded n above, put

    t=3l+2, q=2l+1, A=3^q, D=2^t,
    Y=(A*n+B)/D, B=5*A-7*D/2.

Set U=9^l C. At time 3i the packet value is 9^i(n+5)/8^i-5.
For i<l its sum with 5 is divisible by at least 16, forcing the next
literal OOE block. At i=l the value is 2U-5; U=31 mod32 forces
one odd step and one even step, with endpoint Y=(3U-7)/2.
Moreover v2(Y+1)=2 and v3(Y+1)=0, so
pi(Y)=(2,(3U-5)/8). The same guards give rho(pi(n))=n+1.
Thus the actual prefix from n to Y is w=(OOE)^l OE. Its quotient address is
the expanding exit y of L5252, and the other odd member of that fiber is

    Y'=(3Y+1)/2.

There is NO positive integer m<n whose literal shortcut trajectory reaches
Y using at most d+q odd letters, irrespective of its total length. There is
NO such m reaching Y' using at most d+q+1 odd letters. Consequently every Q ancestor p of y with
rho(p)<rho(pi(n))=n+1 must spend more than d+2l+1 literal odd letters
before reaching the fiber. In the special ternary-power family, d is its exponent; the proof uses
only the valuation d=v3(n), so covers the full guarded domain above.

This is not a no-ancestor theorem: words exhausting the stated ternary
reserve, and forks meeting a later forward point, remain outside it.

### A finite correction on the negative control cycle

Write U(R)=R/2 for even R and (3R-1)/2 for odd R, and let lambda=9^(1/3).
Define a positive function on integers R>=5 by

    V(5)=5, V(7)=15/lambda, V(10)=5*lambda,
    V(R)=R otherwise.

Then V(R)>=R and, whenever R>=5 and U(R)>=5,

    3^(R mod2) V(R) <= lambda V(U(R)).                 (11)

There is equality on the actual cycle 5,7,10. Elsewhere an even step uses
2<=lambda, and an odd R>=9 uses

    3R/U(R)=6R/(3R-1) <=54/26 <lambda.

The last inequality follows by cubing: (27/13)^3<9. Increasing V at a
destination only helps. Thus (11) is proved on its full range by these
finite exceptions and a monotone rational function, not by a census.
Every positive predecessor of 7 or 19 under U stays >=5: the integers
1,2,3,4 have forward orbits in {1,2,3,4} and cannot reach either target.
Also 19->28->14->7 has three letters and one odd letter.

This uses a control map to prove an obstruction for the proposed supplier.
It is not a convergence argument and does not assert that every U orbit
reaches one of its known cycles.

### Uniform cut after t backward letters

Track a hypothetical inverse literal path from Y. After r backward letters,
of which k are odd, write its actual value as

    m_r=delta_r*(n+5)+gamma_r=delta_r*n+beta_r,
    delta_r=2^(r-t)3^(q-k), beta_r=5*delta_r+gamma_r.

Initially gamma_0=-7/2. As long as k<q, the coefficient delta_r has a
positive power of three in its numerator. Since n+5 is an integer, the
legality modulo 3 of an inverse odd letter is exactly the legality for
gamma_r. Its first inverse letter must therefore be E, taking gamma to -7.
Thereafter, until the q-th odd letter is consumed, gamma=-R is an actual
integer predecessor of -7 for the positive-sign map; equivalently R is a
positive U-predecessor of 7. Inequality (11) gives, for r>=1,

    3^k V(R) <=15*lambda^(r-2),
    k <=(2r-1)/3.                                    (12)

In particular the q-th inverse odd letter cannot occur before r=t, since
q=(2t-1)/3. This justifies the legality argument up to and including the
cut; it is not an assumption that the inverse word uses few odd letters.
For r<=t, (12), V(R)>=R, and V(R)>=5 imply

    delta_r >=(lambda/2)^(t-r) >=1,
    R/(5*delta_r) <=(2/lambda)^(t-r) <=1.

Hence beta_r>=0 and delta_r>=1. The r=0 inequalities follow directly from
A/D=(3/4)(9/8)^l>1. Every inverse word ending before this cut has m_r>=n.

For Y', use t'=t+1, q'=q+1 and initial shadow gamma_0=-19/4. The first two
inverse letters can only be OE, arriving at -7 with one odd letter, or EE,
arriving at -19 with none. Append 19->28->14->7 in the second case.
The same argument now gives, for r>=2,

    3^k V(R) <=5*lambda^r, k<=2r/3.

Since q'=2t'/3, the q'-th odd letter cannot precede r=t', and the same
delta and beta inequalities follow. For r=0,1 put alpha=A/D>1. The possible coefficients are
3alpha/2, alpha and 3alpha, and the corresponding offsets are
15alpha/2-19/4, 5alpha-7/2 and 15alpha-19/2, all positive. Thus both fiber endpoints have a uniform
finite cut with beta>=0 and delta=3^(q-k)>=1 at the cut.

### The small positive shadows at the cut

Let S={1,2,3,4,5,8}, the full forward set of the positive integers 1 to 4
under the original plus-three T. At either integer cut,

    beta in S implies delta>=beta; beta=0 implies delta>=1.       (13)

Here is the finite phase argument for (13). The cut coefficient is a
nonnegative power of three. If delta=1, beta=5-R and R>=5 force beta=0.
If delta>=9, it exceeds every member of S. If delta=3, then R=15-beta.
For beta=3 or 4, R=12 or 11 has U orbit ending at 1, so cannot reach 7.
For beta=5 or 8, R=10 or 7 reaches 7 only at clocks 2 or 0 modulo 3.
But the cut's path to 7 has clock 1 modulo 3: respectively t-1, t'-2,
or t'+1 for the canonical cut, the OE branch, and the EE branch followed
by the three-letter path from 19. These cases are excluded. The remaining
beta=1,2 satisfy beta<=3. This proves (13) without enumerating the cuts.

### All later inverse clocks, up to the ternary reserve

Now use the decomposition m_r=delta_r*n+beta_r. At the integer cut beta is
a nonnegative integer. As long as the TOTAL inverse odd count is at most
d+q (or d+q' for Y'), every next odd inverse before exhausting that count
sees delta_r*n divisible by 3. Thus each subsequent beta is a legal integer
T-predecessor of the cut beta. It stays nonnegative. This is exactly where
the valuation of the one original integer n is used.

Under inverse E, beta/delta is unchanged; under inverse O it strictly
decreases, because

    delta_new=2*delta/3, beta_new=(2*beta-1)/3.

Initially beta/delta=B/A<5 for Y and (3B+D)/(3A)<5 for Y'. If an eventual
ancestor m=delta*n+beta were smaller than n, beta>=0 would force delta<1,
so the integral beta would lie in {0,1,2,3,4}. If beta=0, its forward orbit
can only reach a zero cut shadow; inverse zero uses only E and cannot
decrease a cut coefficient >=1. If beta is positive, its forward orbit
reaches a cut shadow in S. Equation (13) gives delta_cut>=beta_cut, and
delta/beta is nondecreasing along positive integer inverse steps. It follows
that delta>=beta>=1, again a contradiction.

At the NEXT odd letter after the allowed budget, delta*n need no longer
be divisible by 3. An actual inverse may then be integral even though the
corresponding beta inverse is not an integer. Its sign, finite orbit and
the comparison (13) no longer apply. This is the exact failure point of
extending the theorem; no claim about that extra odd letter is made.
