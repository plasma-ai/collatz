---
name: research/models_computation/guarded_mod8_termination/chain_pumping
desc: "Periodic heavy preimages control all earlier chain values; general accepted support remains open."
tags: []
sources: []
created: 2026-10-24T19:40:00Z
updated: 2026-10-24T22:18:57Z
---

# research/models_computation/guarded_mod8_termination/chain_pumping

The aim is to exclude a bounded upper reset for a general natural
lower automaton with bounded internal products in every support SCC
without a killing word. The construction has two proved inputs and one
open support condition. It gives no classification of unbounded survivors
or unbounded upper ranks.

[[theory/models_computation/guarded_mod8/L1213_rich_periodic_preimages/_index|Rich rational periods]]
provide a fixed block containing a killing word at every earlier endpoint.
[[theory/models_computation/guarded_mod8/L1212_zero_count_mask_chain_obstruction/_index|The simultaneous carry construction]]
joins the blocks inside one finite positive integer. Both inputs are
author-recorded. No L1205 premise is used in this bounded-upper route.

Let Y(w)=alpha^T M_w beta have nonnegative integer weights. A support SCC
is killed if some restricted product is zero. Concatenate one killing
word for each killed SCC to obtain a single nonempty E killing them all.
Assume the other SCCs have uniformly bounded restricted products. Choose
a state h and word omega of length r with M_omega(h,h)>=2. Under the
bounded-survivor hypothesis such a state belongs to a killed SCC.

For theta=value(omega)/(2^r-1), choose c and even a from L1213 and put
A=3^a. Every earlier fractional preimage (c+theta)/A^k has E in its
binary period. Fix the number L of desired chain segments and put
f_i=(c+theta)/A^i for 1<=i<=L.

## Realizing the periods in one finite integer

Fix L, let Q=A^L and choose K_i divisible by r and by the binary
period length of f_i. Then

    V_i=f_i(2^K_i-1)

is an integer. At common carry C_i=floor(Q f_i), the K_i-bit input
word of value V_i returns to C_i. In fact, writing Q f_i=C_i+eta,
the new carry is

    floor(Q f_i + (C_i-Q f_i)/2^K_i)=C_i.

For theta=1 choose instead C_i=Q f_i-1, which is integral because
f_i=(c+1)/A^i. The same formula returns that carry and selects the
all-one expansion at endpoint i. More generally the upper/lower
choice only changes an endpoint whose corresponding fraction is
integral. It does not change the nonintegral earlier periods.

At endpoint j the output word is precisely a period of the fractional
part of A^j f_i, with the selected expansion at an integer. At i it
is omega^(K_i/r); at j<i it contains E cyclically. The same finite
carry-reset lemma in L1212 joins these loops with fixed paddings.
Start with input bit 1 and finish with the common high-1 padding,
as in that lemma. With A=9^(a/2) and s=9, the actual endpoints are

    n_j=A^j 2^(s+3(a/2)(L-j))t-5,

and each segment is (110)^(a/2). Thus this is compatible with the
same finite-integer and E4 construction.

Here omega, E and the output blocks are written in the usual
most-significant-first order of the canonical numeral. The carry
machine reads the input and emits these blocks in reverse order;
reversing the complete finite output restores the stated blocks.
Support entrance and exit refer to their canonical numeral order,
not to the order in which the carry machine constructed the blocks.

The construction does NOT assert that a Y path through the heavy
block is accepted. It controls the displayed binary blocks and the
size of other contributions, conditional on such a path.

## The deterministic bound and exact acceptance premise

Let Y have bounded internal products in every unkillable support SCC,
and let E kill every other SCC. Fix L, the carry pads and the loops
above. Let R_i=K_i k_i be the length of loop block i. For endpoint j,
all blocks i>j have bounded E-free gaps, while blocks i<=j may be
arbitrary. A path visits each SCC at most once. Its total sojourn in
killed components outside the arbitrary blocks is bounded by a
constant depending on the fixed periods and the dimension; its
sojourn inside those blocks is at most their combined length.
Bounded survivor products and the finitely many component itineraries
therefore give constants C,d and B>=2 with

    Y(n_j) <= C(ell+1)^d B^(R_1+...+R_j).              (DB)

Here ell is total bit length. Constants are independent of all k_i.
Crossing positions contribute the polynomial factor. For j=0 the
exponential factor is absent. This is a simultaneous deterministic
bound at EVERY chain point; it requires no conditioning or transfer
of a one-window probability estimate.

If endpoint j has an accepted path entering h at its loop block and
leaving h afterwards, with (M_omega)_(hh)>=2, then

    Y(n_j) >= 2^(R_j/r).

Choose R_j=d_j N+O(1), with
d_j/r > log_2(B)*(d_1+...+d_(j-1)). Such positive d_j exist
recursively. Then the lower bound at j exceeds (DB) at j-1 for
large N. The hierarchical sizes replace the invalid attempt to make
all intermediate sources simultaneously small to the same exponent.

The exact missing support premise is now:

    For every required finite L, choose the pads and eventual
    repetition classes so that each target j has an accepted
    entrance to h and exit from h at its own heavy loop, and the
    finite input t is a unit-compatible source.

For FIXED A,L, chosen loop words and pads, this is a finite question:
all Boolean output-matrix powers are eventually periodic. One can
enumerate common eventual classes of the k_i, compute each target's
prefix-to-h and h-to-suffix supports, and impose the finite mod-3
input condition. Counts in a feasible class can be made arbitrarily
large in the proportions required above. Merely finding a transient
accepted count does not suffice; it must be an eventual class. Allowing
padding words gives a finite reachability problem in the product of
the carry automaton, the output support automata and the residue
automaton. No bounded universal search in A or L is asserted.

This finite premise is solved for every zero-count mask in L1212.
For arbitrary nontrivial support groups it is OPEN; the specified S3
instance is proved below. The
arithmetic period lemma and (DB) do not guarantee a feasible accepted
class; this is exactly where a full extension could fail. This
replaces a general joint asymptotic distribution demand by a concrete
deterministic pumping and reachability route, without claiming the
new reachability theorem for all Y.

## Conditional support and the noncommuting test

[[theory/models_computation/guarded_mod8/L1217_s3_heavy_chain_obstruction/_index|The specified S3 heavy automaton has a complete bounded-upper obstruction]].
The proof uses independent input choices in buffers with fixed incoming
and outgoing common carries. Those boundary conditions fix every output
bit outside the buffer, and [[theory/models_computation/guarded_mod8/L1216_s3_arithmetic_progression_mixing/_index|the actual S3 progression law]]
gives a uniform conditional entrance probability. Partial acceptance
suffices: each lower increase consumes an upper drop.

This does not solve the general accepted-class premise. The
[[theory/models_computation/guarded_mod8/L1214_deep_heavy_support_obstruction/_index|residue-mask counterexample]] shows why syntactic relevance
and marginal bit uniformity cannot replace an actual arithmetic/support
compatibility condition. The
[[research/models_computation/guarded_mod8_termination/support_fibers|carry interval correction]]
also requires the fractional carry, with a two-sided adjacent-carry
choice at integral boundaries. The
[[research/models_computation/guarded_mod8_termination/configuration_frontier|current configuration tests]]
target finite arithmetic quotients and different diagonal actions.

The upper-minimum route and its
[[research/models_computation/guarded_mod8_termination/accepted_support|joint-law obstruction]]
remain alternatives. A further one-point source estimate cannot bound
an intermediate source already forced to contain a heavy output block.
The hierarchical lengths above address that failure directly. The
unbounded-upper route still needs compatible leading configurations at
every endpoint, or a valid finite minimum below a cap. The
[[research/models_computation/guarded_mod8_termination/heavy_windows|conditional cap construction]]
retains its explicit L1205 source premises.

All claims here are author-recorded. The finite checks in the shared
`evidence/main.py` replay five rational periods and six-state and
nine-state positive chains; they do not decide the general support
condition. No certificate of termination or proof of Conjecture 4.13
is obtained.
