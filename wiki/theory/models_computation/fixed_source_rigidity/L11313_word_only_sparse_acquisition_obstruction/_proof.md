---
name: theory/models_computation/fixed_source_rigidity/L11313_word_only_sparse_acquisition_obstruction/_proof
title: "L11313: word-only sparse contact acquisition fails eventually — proof"
desc: "Complete author argument, with the original-source and finite-scope limitations retained."
tags: []
sources: []
created: "2026-10-29T22:04:17Z"
updated: 2026-10-29T22:09:38Z
---

# L11313: word-only sparse contact acquisition fails eventually — proof

***

Fix a nonzero v in F_2^(2k+1). Its k contact equations are independent
linear equations on the first 3k digits. Indeed their coefficient rows are
the k shifts of the nonzero polynomial of v, and have distinct last
pivots. For independent fair binary digits the probability of all contacts
is therefore2^(-k).

Put s=floor(k/8). A union bound over vectors of weight1,...,s gives

    Pr(some such contact) <= 2^(-k) sum_(j=1)^s binom(2k+1,j)
                         <= 2^(-k) 8^s(9/8)^(2k+1)
                         < 2^(-k/8+1/4).

The middle estimate follows from x=1/8 in the binomial theorem;
the last follows from 8^s<=2^(3k/8) and (9/8)^4<2. The bounds
are summable. The probability of any exception at k>=K is at most
their tail sum, which tends to zero. Independence between different
windows is not needed. Thus only finitely many exceptions occur almost
surely.

If a rational contact existed on at most s positions, clear denominators
and divide by its entire coefficient gcd. Its primitive integer row is
nonzero modulo2 and has no larger support. This contradicts the binary
conclusion, proving the rational statement.

## Complete finite fixture and dense repair

For k=32,R=64, concatenate the following lines to obtain a 96-bit word:

    010111101010011101110001000000001011000101011000
    101010100010110000001011011001011011001110111000

Its65 length-32 rows have no nonempty XOR of at most five rows.
The retained checker exhausts singles, pairs and triples: singles and
pairs are nonzero and distinct, and each triple misses zero and every
singleton and pair. These conditions exclude weights1 through5, including
all disjoint partitions needed at weights4 and5. The matrix has rank 32.
Primitivity then excludes every nonzero rational contact of support<=5.

Nevertheless a retained integer contact of support 24 and norm 26 passes
GE_1 at all three native ratios. Its exact row and word are inputs;
each positive native source, all endpoints, the entire original pair,
its gcd and the conductor are recomputed. Their full prices meet the
divisor floor. The fixture separates sparse acquisition from a useful
dense direction, and gives no infinite ordinary survivor.

## Scope of the obstruction

Every binary infinite word has its q-adic realizing source, and each
finite prefix has positive ordinary native CRT lifts. Neither observation
makes the sources of all prefixes one positive ordinary integer. The
almost-every-word statement has no exclusion consequence for the
exceptional countable ordinary-source set. It refutes an unrestricted
word-only sparse supplier, leaving actual-source restricted acquisition
open. The generic circuit support k+1 has log height O(k log k) and
does not repair the paid exponential useful-row target.
