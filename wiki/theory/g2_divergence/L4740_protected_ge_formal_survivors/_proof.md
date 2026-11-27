---
name: theory/g2_divergence/L4740_protected_ge_formal_survivors/_proof
title: "Protected entries and all-depth formal survivors"
desc: "A first negative-scale crossing contradicts explicit suffix bounds; a paid formal supplier would start at one of three small positive integers."
tags: []
sources: []
created: 2026-10-29T05:00:00Z
updated: 2026-10-29T05:00:00Z
---

# Protected entries and all-depth formal survivors

***

**Verification.** Author-recorded proof; the finite checks do not replace its
all-depth argument. Here S(tau,K) is the complement of the ternary classes
admitting a strict supplier of at most o+K odd steps. Its exact affine
congruence is stated on the claim card and in the research note.

The GE blocks have deposits 251 and 287. With H=287/115,

    251/243+(128/243)H < H,
    287/243+(128/243)H = H.

Thus their finite complete concatenations have forcing below H. The partial
block suffixes immediately after an exponent two are (1,2), empty, (1,1,2),
empty; their forcing bounds after an arbitrary finite GE continuation are
319/115,287/115,251/115,287/115, respectively. These finite-word estimates
do not require a normalized ternary head congruence.

The statement concerns only the specified finite words. It does not classify
arbitrary positive-prefix words.

Let tau be pure complete GE blocks, or one of the entries in the table
followed by any finite string of complete GE blocks. Interpret the endpoint
as an odd head. For testing congruences one can always impose the next odd
bit on the positive CRT representative; that imposes no ternary restriction.

| Entry E | Original entry price | Bound B for c_tau/3^o |
| --- | --- | --- |
| empty; at least one GE block | 1 | 287/115 |
| 111110 | 243/64 | 1579/1035 |
| 1111011011011110 | 531441/65536 | 4018441/2263545 |
| 1110 | 27/16 | 251/115 |

The three nonempty entries are literal finite words; the computation also
retains positive comparison originals realizing them.
Every displayed B is less than 3. Every prefix price exceeds one.

### Nonnegative entries

Re-derive the L4730 comparison for these longer words. All original odd
exponents a are 1 or 2. Align the final same number of odd steps of a
competing word with the original. In reverse write y=2^s x+d. A reverse
pair of exponents a,b has

    s' = s+b-a,
    d' = (2^s' + 2^b d-1)/3,
    q' = (1+2^a q-2^(-s'))/3,       q=d/2^s.

Before a first negative s, d is a nonnegative integer and q is bounded by
the forcing of the original suffix already reversed. A first negative s
can only have s=0,a=2,b=1. The prior aligned states are odd, so d is even;
the two ordinary predecessor congruences require d=1 modulo 3. Hence d>=4.

But every suffix immediately after an exponent 2 has forcing below 4.
Inside GE its bound is at most 319/115. For the preceding entries the
additional bounds are:

    111110:             287/115;
    1111011011011110:   68813/27945, 6661/3105, 617/345, 287/115;
    1110:               287/115.

They follow directly by pulling back H=287/115 through the remaining
finite entry suffix: (c_suffix+2^length H)/3^odd. Every bound is below 4,
contradicting a first negative crossing. Thus every equal-count inverse
entry has

    y=2^s n+d,  s>=0, d>=0, d/2^s<B,
    Q_suffix=P_tau/2^s.                         (1)

For s=0, d is even. The competitor forcing is at least 1-(2/3)^o, so

    d < B-1+(2/3)^o <2.

The final inequality is checked at the shortest prefix and becomes stronger
as blocks are appended. Consequently s=0 implies d=0. For s>=1, d is odd.

For a competitor with fewer odd steps, apply the same comparison to the
corresponding final original suffix. Its price is at most that suffix's
price, which is strictly below the complete price because the preceding
original prefix has price above one. Thus no strict tape-only supplier
exists at any of these finite prefixes, not just at the tested lengths.

### Formal sources 0, 1 and 3 survive every excess

Fix one integer N in {0,1,3}, considered ONLY as the formal ternary source
value. Suppose an inverse word of excess j>0 passes its congruence and pays.
Choose a positive n realizing tau with n=N modulo 3^j. Factor its last o
odd steps using (1). The earlier word then pays G>2^s into y=2^s n+d.
Evaluating its affine source at n=N gives an INTEGER source b reaching

    y_N=2^s N+d.

This is an integer because the tested congruence is precisely modulo 3^j.
When y_N>0, the word is an actual ordinary path, b is positive, and it can
be taken odd by deleting leading even steps. Its positive forcing gives

    b < y_N/G < N+B < N+3.                     (2)

If s>=1, y_N is odd. For N=0 the only possible odd b is 1; for N=1 it is
1 or 3; for N=3 it is 1,3 or 5. Their complete actual odd-state paths are

    1: 1, then the 1,2 cycle;
    3: 3,5,1, then that cycle;
    5: 5,1, then that cycle.

Every multiplier to an odd state in these paths is at most 3/2. Repeating
the positive 1,2 cycle reduces price by 3/4. This contradicts G>2^s>=2.

If s=0 then d=0. No word containing an odd step reaches 0 from an integer.
The maximum ancestor price of 1 and of 3 is 1: for a hypothetical price
above one, positivity restricts the source to a smaller positive odd integer,
and 1 never reaches 3. Thus G>1 is impossible here too.

This proves, for every allowed tau and every K,

    N modulo 3^K is in S(tau,K),  for N=0,1,3.    (3)

All 24 finite first tests (three formal sources on all eight three-block
GE words, K=8) agree with (3). The proof, not those tests, supplies all depths.

**Consequence and limitation.** The unrestricted zero-residue conjecture is false by L4739,
but its zero clause holds uniformly in both T and K on this explicit class
of entries. Positive formal integer values 1 and 3 survive as well; therefore
the stronger repair 'only zero survives' is also false on these formal words.
None of 0,1,3 has the claimed ordinary infinite GE tape. Equation (3) neither
produces such an integer nor proves that the actual original is killed.


For the sign control, the positive-forcing inequalities reverse their
relevant sign for 3x-1, and its positive cycles are not excluded. For 5x+1,
the crossing congruence and forcing denominators use five, with native prices.
Neither that comparison nor the small-path check is supplied for that map.
The formal values 0,1,3 are used to evaluate a ternary congruence. The actual
positivity argument is applied only to the integral positive endpoint y_N.
