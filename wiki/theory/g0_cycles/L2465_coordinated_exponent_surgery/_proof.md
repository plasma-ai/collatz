---
name: theory/g0_cycles/L2465_coordinated_exponent_surgery/_proof
desc: "Complete author argument with its exact hypotheses, dependencies and controls."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T06:36:52Z
---

# theory/g0_cycles/L2465_coordinated_exponent_surgery/_proof

***

**Proved conditional operation; uniform ordinary coverage open.**
This is a concrete construction beyond a finite universal fold table.

Write one odd cycle as

    3x_i+1=2^(e_i)x_(i+1), e_i>=1,
    a_j=sum_(i<j)e_i, K=number of odd vertices, A=a_K,
    T_j=3^(K-1-j)2^(a_j), N=sum_j T_j,
    Delta=2^A-3^K>0.

Choose indices 0<=i<t<K. Increase e_i by d and decrease e_t by d,
where d is a nonzero integer and both new exponents remain positive.
Only the cumulative exponents a_(i+1),...,a_t change. Hence the
target numerator has the exact difference

    C(i,t,d)=(2^d-1) B(i,t),
    B(i,t)=sum_(j=i+1)^t T_j.                    (P6)

For d<0 the expression is still an integer: validity of the donor
exponent makes every indicated term divisible by 2^(-d).
Counts K,A and the full conductor are unchanged.

For disjoint index intervals [i,t] and [u,v], t<u, the cumulative
changes do not overlap. Their numerator corrections add exactly:

    N_target=N+C(i,t,d)+C(u,v,h).               (P7)

Thus a complete finite constructor lists all
(K-1)(A-K) single transfers, stores their correction residues,
and matches opposite residues with disjoint intervals and valid
exponents. It produces the entire target word, not just an integer
candidate at one phase. In the full-gcd formal setting use
g=gcd(N,Delta); in an ordinary source use g=Delta.

The guard is

    C(i,t,d)+C(u,v,h)=0 mod g.                  (P8)

For an ordinary source, (P8) makes the entire positive rational
target cycle ordinary: Delta divides its numerator, and the rotated
odd numerators differ by units made from two and three modulo Delta.
The fixed-point word has its prescribed literal valuations. Every
original and target incident row is retained.

The target's presented exit count is the number of f_i>=2. At four
distinct changed rows its difference from the source count is the
sum of the two single-transfer exit differences. For the rank conclusion,
assume that the source presentation is one primitive period. Its
presented exit count then equals its primitive count. The target's
primitive count is at most its presented count, so a strict presented
saving gives a strict primitive saving. If presented exits are equal,
an independently checked lower cycle minimum also gives descent in
(primitive exit count, minimum), even if the target is a power.
A<2K excludes a target built from the trivial cycle.

The algebra above also applies to repeated source presentations, but
their presented savings alone do not compare primitive ranks. For a
primitive source, a strict exit saving at the same K,A also improves
the alternative primitive rank (A-K,E): a primitive target has equal
first coordinate and smaller second coordinate, while a target power
has smaller primitive A-K. An equal-exit, smaller-minimum target
establishes the (E,m) descent; it does not by itself establish strict
descent in (A-K,E). Existence of a guarded saving pair for every
hypothetical minimal ordinary source remains unproved.

### The first repair genuinely changes the first-test outcome

The exact driver tests the full source gcd, every allowed division
amount, and every pair of disjoint intervals. It does not select a
convenient small prime or assume the offsets will close.

| Formal source in A,B | K,A; g | Single transfers; admitted | Admitted disjoint pairs | Pairs with strict presented-exit saving |
| --- | --- | --- | --- | --- |
| BBBABBBABABBBABB | 44,72; 4832201 | 1204; 8 | 14 | 2 |
| BAABBBBBBAABAABBBABBBBBAAB | 69,112; 34991 | 2924; 0 | 44 | 9 |
| BABBAAAABAABBABABBAAABBBBAAAABAABBAB | 89,142; 19151 | 4664; 0 | 153 | 59 |

The latter two sources refute a universal formal supplier using one
transfer, even without imposing a descent condition. Two simultaneous
transfers repair both witnesses, so the single-transfer failure is
not treated as the end of the attempt.

For the K69 source, use zero-based odd-row indices and the transfers

    (i,t,d)=(6,8,-1), (u,v,h)=(49,65,-2).

The source numerator and conductor are

    N=38980169532970818494254912363070795,
    Delta=4357911690203747094758639000524813.

The constructed target has

    N_target=26605835004547961713245068239483211,
    gcd(N_target,Delta)=34991,
    E_source=26, E_target=25.

Both source and target are rational here, with the proper denominator
124543788122767199987386442243. This is an exact full-gcd transfer
and exit saving, not an ordinary countercycle or an exclusion of the
formal source. The K89 repair and equal-exit minimum improvements
are also retained in the generated JSON.

### An exact boundary for uniform formal coverage

The repaired algorithm is not a universal formal descent theorem.
For counts K=3 mod11, A=2 mod11 with positive conductor,
gcd(K,A)=1 and A-K>=2,
consider the two-exit word

    1^(K-1) 0 1 0^(A-K-1).

Its numerator is N=3^K-2^(K-1), divisible by 23. Its conductor is
also divisible by 23. Every one-exit numerator is, up to a cyclic
unit, 3^K-2^K=19 mod23, so no one-exit target is admissible.

The complete two-exit numerator at a valley is

    N(r,s)=3^K-2^K+(2^s-1)(2^r3^(K-r)-2^K),
    1<=r<K, 1<=s<A-K.

This increases with s and decreases with r. Its minimum is therefore
at r=K-1,s=1, exactly the displayed source. A positive cycle minimum
occurs at a valley, so no two-exit target has a lower minimum. Since
gcd(K,A)=1, every same-count target is primitive; a higher presented
exit count cannot hide a lower primitive count through repetition.

Consequently **no same-count target whatsoever** can preserve the
source gcd and improve (E,m) for this source. This includes arbitrary
numbers of row transfers, not just two disjoint intervals. It is a
specialization of the retained formal-rank obstruction, not a new
obstruction to ordinary-only coverage.

The checker exhausts all 480 two-exit presentations at K25,A46 and
finds the source with N847271832227, Delta69521455568221, g23.
It also checks the analytic example K6185,A9803: coprime counts,
proper gcd divisible by 23, and minimum greater than 207. This larger
example satisfies the coarse minimum upper bound and the positive
count sector. It does not satisfy the long-run integer pin and is not
offered as an obstruction to using that additional ordinary input.

**Exact remaining input.** For a hypothetical minimal ordinary source
outside the excluded languages, one must force a nonconstant valid
exponent change whose correction is zero modulo the *whole* Delta
and whose target rank decreases. The identity sum T_j=N=m Delta
does not imply that two (or several) proper interval corrections
cancel modulo Delta. Full source integrality and the actual run pins
would have to supply an additional arithmetic restriction. The
formal examples neither prove nor refute that missing ordinary
implication. Its complete all-source version is still equivalent to
the target, not a separately established weaker keystone.

## The pointwise interface closes exactly where the conductor does

Let y_i=x_i-2h_i and give the target exponents f_i. Subtracting the
two incident equations yields, without a coefficientwise identity,

    2^(f_i+1)h_(i+1)
      =(2^f_i-2^e_i)x_(i+1)+6h_i.             (P9)

For positive odd integer y_i the value of f_i is forced by its exact
2-adic valuation. It cannot be chosen independently to make h close.
For chosen full words, periodic h is simply half the difference of
their unique rational periodic points. When counts agree, h_0 is
(N-N_target)/(2 Delta), so ordinary closure is exactly (P8) for the
constructed edits. If counts change, the denominator is the new
conductor and the earlier full-gcd admission test no longer suffices.

Thus the pointwise interface is correct and can accommodate
simultaneous changes, but it does not add integer closure to an
otherwise unproved target. The row-surgery construction supplies
one concrete way of meeting its simultaneous conditions; it does not
turn the endpoint condition into a local choice.

The controls locate the sign and multiplier dependence precisely:

* In the positive 3x-1 control, two turns of the odd cycle through 17
  have exponents (1,1,1,2,1,1,4)^2. Seven turns through 5 have
  (1,2)^7. All fourteen h_i are positive integers, and division
  count changes from 22 to 21. Equation (P9) still holds: the forcing
  cancels on subtraction. An argument excluding this interface on
  integrality alone would be wrong.
* For 5x+1, the cycles through 17 and 13 have odd exponent words
  (1,3,3) and (1,1,5). They are an actual two-row division transfer
  with counts K3,A7, conductor 3, numerators 51 and 39, and offsets
  (2,5,-28). The offset equation has 10h_i in place of 6h_i and is
  checked exactly. The simultaneous rows preserve both native cycles.
* For that same source through 17, starting a trial target at 15
  gives the positive integer odd path 15,19,3,1 in three phases.
  Every target row is valid, but the target does not close at 15.
  This refutes a sign/multiplier-independent inference from local
  integer offsets and source closure to target closure; it is not
  an ordinary 3x+1 countercycle.

For comparison, in L2461's two-interior exclusion, the coordinate U, positive forcing
11, the inequalities U>11/5 and the L2921 plus-map sector are the
specific 3x+1 inputs. Under 3x-1 the analogous A-fixed point through
5 has U=(x-5)/4=0, so the positive pin/height argument fails there.
Multiplier five changes both rows and the centering constants.

The H19 nested return, normalized alias, and L2918 arbitrary ordinary
finite continuations remain untouched. No part of this argument identifies
an open path with a closed source or deletes a carry decoration.
