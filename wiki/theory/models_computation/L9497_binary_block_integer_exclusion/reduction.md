---
name: theory/models_computation/L9497_binary_block_integer_exclusion/reduction
title: "Exact block arithmetic and the unresolved integer domain"
desc: "Finite positive cylinders and periodic exclusions do not settle an aperiodic infinite ordinary source."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T17:09:44Z
---

# Exact block arithmetic and the unresolved integer domain

This is a reduction and partial argument, not a proof of GE_bin. Here (P) means h(n)>=h(Tn)+[n odd] on every unit n>1.


The actual seven-step maps are

    F0(n)=(243n+287)/128, source n=91 mod128;
    F1(n)=(243n+251)/128, source n=39 mod128.

The congruence is equivalent to the complete seven-bit parity word, not
merely to a relaxed endpoint equation. Both carries are positive, so a
positive infinite path grows by at least (243/128)^k at block boundaries.
The boundary after any first block is 1 mod3; hence all subsequent
single-step inputs are units. The universal (P) would give

    h(n_k) >= h(n_(k+1))+5,  k>=1,

and thus h(n_1)>=5K for every K. This contradicts the finite natural
value of h at that one ordinary integer. This implication is proved;
its premise, a universal matrix payment with its cones, is not held.

For k prescribed blocks, let c_j be 287 or 251 in time order. Then

    128^k n_k = 243^k n_0 + C_k,
    C_k = sum_(j=0)^(k-1) c_j 243^(k-1-j)128^j > 0.

Each word has exactly one residue r in [0,128^k), namely
-C_k*(243^k)^(-1) mod128^k. Distinct block words have distinct residues.
Every such residue is nonzero and is itself a positive finite witness.
The finite witness may leave the grammar at its next block.

The formal 2-adic source is

    -sum_(j>=0) c_j 128^j/243^(j+1).

The same written series converges in the reals, where its negative
value lies between -287/115 and -251/115. There is NO identification
of these limits in different completions. That negative real interval
does not exclude a positive integer as the 2-adic value. The finite
ordinary examples are a direct control against such an inference.

Eventually periodic block tapes are excluded. After a finite prefix,
take a block period with A=243^p, Q=128^p and carry B>0. Repeating its
parities forces (A-Q)n+B to be divisible by Q^j for every j, so this
ordinary integer is zero. But A>Q, B>0 and n>0 make it positive.
This does not exclude an aperiodic tape. In particular the current gap
is not an unchecked periodic cycle.

The finite checker linked from L9498 replays all 8190 words of one through twelve blocks
on their least positive residues. The minimum twelve-block residue is
4303799675737232407719. These are finite controls only. The minimum's
growth through twelve is not a proof that it tends to infinity.

[[theory/models_computation/L9500_guarded_signed_radix_product/_index|L9500's signed coordinate and complete guarded products]]
give an exact ordinary-input reformulation and extend the retained finite
minimum census through twenty blocks. The
[[research/models_computation/base_six_costs/binary_block_interface|block-payment sketch]]
states the unresolved readout, cone and quantitative-survivor obligations.

[[theory/spine_potential/L1550_integer_filter_completion_descent/_index|L1550]] treats conditional filtering of the same paired arithmetic. Its infinite integer input domain is an additional obligation, not an exclusion imported here.
