---
name: theory/spine_potential/paid_excursion/L9025_complete_payment_avoidance/_proof
desc: "Overlapping-factor avoidance pays both complete certificates and yields an all-constant obstruction."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/spine_potential/paid_excursion/L9025_complete_payment_avoidance/_proof

***

Choose blocks 1101 and 1110 independently and fairly, starting at bit
zero. For each i<j with j>=768, forbid equality of the factors beginning
at i and j of length k_j=ceil(j/6). Conditional on all bits before j,
the earlier factor fixes each new matching bit successively. This is
also true when the factors overlap: the bit copied at offset r is at
i+r<j+r and has already been fixed. The new interval contains at least
floor(k_j/4)-1 complete, previously unexposed choice blocks. Therefore

    Pr(E_(i,j)) <= 2^(1-floor(k_j/4)).

The estimate is uniform over the conditioning, including a partial
block at j. There are j choices of i. Group j=24h,...,24h+23 to obtain

    sum_(j>=768) sum_(i<j) Pr(E_(i,j))
      <= sum_(h>=32) (576h+276) 2^(1-h)
       = 4821/268435456 < 1/4.

This also gives a computable avoiding sequence. Let Z count the
forbidden events. After n block choices, each conditional event
probability is a rational finite cylinder count. An unconditional tail
bound multiplied by 2^n bounds the corresponding conditional tail.
Thus the full conditional expectation can be approximated to any
specified rational error by a finite calculation. Choose successively
the child with smaller approximating expectation, with summable errors
of total less than 1/4. Child expectations average their parent's, so
all chosen conditional expectations stay below 1/2. A forbidden event
cannot become fully fixed as true, since it would contribute at least
one. This is an algorithm for every finite prefix; no efficiency bound
is asserted. Event probabilities can alternatively be evaluated by
linear equations over the two-element field: block positions 0,1 are
constant one and positions 2,3 are a choice bit and its complement.

For any equal factors at i<j with j>=768, their matching length k
therefore satisfies 6k<j. The code is not eventually periodic: a period
would supply forbidden matches at arbitrarily late j. For the finitely
many pairs i<j<768, each match has finite length; otherwise the two
equal infinite tails give eventual periodicity. These finite lengths
are computable by waiting for their first mismatches.

Write alpha=27/16. Each full block has three odd letters and multiplier
alpha. At every bit position j,

    o_j >= 3j/4-1/4,       lambda_j >= 3^(-1/4) alpha^(j/4).

The primitive words are A=1 and B=110, and each block is AB or BA.
Their concatenation is the unique primitive factorization supplied by
[[theory/spine_potential/paid_excursion/L9017_unique_primitive_ancestry/_index|L9017]].
Every prefix is live. At successive primitive boundaries the multiplier
increases by at least 9/8. Thus, for primitive boundaries i<j,

    lambda_j-lambda_i >= lambda_j/9,       eta_j-eta_i > 0.

The original-source lower bound attached to a length-k match in
[[theory/spine_potential/paid_excursion/L9019_complete_repetition_and_source_payments/_index|L9019]]
is at most 1+9*2^k/lambda_j. When j>=768 it is bounded by

    1+9*3^(1/4) (2^(7/6)/3^(3/4))^j.

The base has twelfth power 2^14/3^9<1. The finitely many early pairs
also have bounded prices. This proves a uniform bound on M_W across
all prefixes, retaining the signed carry difference in the actual
definition of M_W.

Now consider any repeated parity interval V^s, s>=2, beginning at a.
Put b=|V|, j=a+b, k=(s-1)b and e=j+k. Repetition gives the matching
pair at a and j of length k. Zeros in the complete block code have
spacings 3,4,5. Every circular zero gap of V is visible in V V and is
at least three. If b>=3, V has at least 2b/3 odd letters and multiplier
at least 9/8; if b=1 or 2, a repeat must be all odd. Hence, writing
F_V(x)=(Px+B)/Q, one always has P>Q and P/(P-Q)<=9.

Its complete terminal lower bound is

    L=max(1,ceil((P^s-B)/(P-Q))).

Since B>=0 and lambda_e=3^(o_a) P^s/2^e,

    L/lambda_e <= 9*2^(j+k)/3^(o_j)+1/lambda_e.

For j>=768 this is uniformly bounded by the same decaying exponential;
for j<768 there are finitely many pairs and bounded matching lengths.
The real normalized carry h_t=eta_t/lambda_t is nondecreasing. The two
block offsets are 19/16 and 23/16, so, even at partial blocks,

    0 <= h_t <= (23/27) sum_(r>=0) alpha^(-r) = 23/11.

Applying the entire suffix after e, not just its coefficient, gives

    R(V,s,S)/lambda_u
      = L/lambda_e + h_u-h_e + 1/lambda_u.

Thus R_W/lambda_W is uniformly bounded, also with the default R_W=1.
Similarly O_W/lambda_W=M_W+h_u+1/lambda_u is bounded. Increasing one
finite constant K covers M_W and both normalized complete payments.
In particular R_W itself is not claimed bounded.

At u=4n the factor count is 2n, so

    (8/5)^(2n)/max(R_W,O_W) >= K^(-1) (1024/675)^n -> infinity.

Every finite parity word has a unique source class modulo 2^u: solve
its affine congruence, or successively use the invertibility of three
modulo powers of two. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) Its least positive representative is a genuine
positive integer realizer. The complete payments are word-only and
valid at each such original. This proves failure of every uniform
constant over finite positive paths without asserting that these
changing originals converge to a positive ordinary integer.

The native sign matters for the validity of the payment as a positive
lower bound. On the negative cycle of 110 at -5, (P-Q)y+B=0, so native
divisibility supplies no positive terminal toll. The matching code and
its probability estimate alone are sign independent and prove no orbit
theorem. Native five changes P, carries and the primitive words; the
three-specific certificate and its consumer are not transported to it.
