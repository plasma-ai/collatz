---
name: research/g0_cycles/recursive_denominator_targets/block_suppliers
desc: "The exact pulse obstruction, failure of distributed balanced cores and its complete-block repair."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/g0_cycles/recursive_denominator_targets/block_suppliers

***

[[theory/g0_cycles/L9048_rational_pulse_supplier/_index|The rational pulse counterexample]] separates a failed target language from the still open ordinary supplier.


Replacing every maximal two-run 2^n by any positive word of length n and
sum 2n, while preserving every one-run, still fails on the complete 21-letter source
112111121212222222222. evidence/util/distributed.py uses the exact (residue modulo
full G, nonbinary flag) recurrence; retained states are complete for
admission, since future counts and increments depend only on that state.
The entire allowed target language has no admitted nonbinary target.

That mechanism does succeed on the retained double-one residual with
runs (1,2,3,3,4,3,4), giving exact gcd five and rank (20,7) from (20,20).
This successful rational test does not rescue its uniform statement.

The repair lets each complete block 1^r 2^n choose an arbitrary positive
target with the same block K,A. On the 21-letter failure, the four source
blocks are

    112 | 11112 | 12 | 1 2^10.

An exact prefix-residue recurrence leaves thirty states after the first
three blocks. Match them against the last block using

    N_prefix = -2^A_prefix * 3^(-K_last) * N_last mod G.

The first exact-gcd repair found is

    t=(2,1,1,1,1,1,1,2,1,2,1,1,1,3,1,4,1,1,3,3,2),
    N_t=28100648917, gcd(N_t,D)=200063,
    rank(w)=(13,13), rank(t)=(13,8).

Its height profile, normalized to minimum zero, is

    (2,3,3,2,2,2,2,2,2,2,2,2,1,0,1,0,2,1,0,1,2),

with H_0=2 and C=4(N_t-N)=-8983628952. It lies outside both old pulse
families. evidence/util/block_repair.py verifies literal counts, the complete
original gcd, primitive ranks, and double/triple presentations. It found
the target after 14062 final-block candidates; no count is an existence
premise.

The complete ordinary supplier for this larger grouping is OPEN. A
partial residue may not be chosen independently of the rest of the word.
The recursive transport above is exact and keeps the full divisor, but
it does not show that zero lies among strict terminal states at G=D.
This is the remaining mathematical input for the complete-block supplier.


The failed balanced-core language loses the necessary boundary
reallocation. Letting the one-run participate supplies the displayed
target. An ordinary proof must explain that reallocation from the
original complete source, not from a probability of modular success.

## A failed contraction premise

Positive D does not make the accelerated integer map monotone on paths
of fixed counts. The exact open paths

    2037 --(5,1,1,1,1,1)--> 1457,
    2039 --(1,1,3,2,1,2)--> 1453

both have K=6,A=10,D=295 and affine slope 729/1024. Their numerators
are 6995 and 1441. Ordered starts have reversed outputs. Hence an
unrestricted monotonicity argument cannot supply a closed target by an
interval fixed-point argument. This counterexample concerns open paths,
not the complete ordinary-cycle supplier.
