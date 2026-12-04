---
name: theory/g0_cycles/L8596_separate_endpoint_payers/_proof
desc: "Different active gaps may pay the binary and ternary strictness tails."
tags: []
sources: []
created: "2026-10-28T07:09:56Z"
updated: 2026-10-28T07:11:11Z
---

# theory/g0_cycles/L8596_separate_endpoint_payers/_proof

***

Use [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/conventions|the literal mixed source and original-family conventions]].
Here D=2^E-3^K, n_i=D*x_i, h_i=floor(log2 x_i), alpha=log2(3), and
N(z)=|z|*|z|_2*|z|_3. A nonzero form is strict when N(T)<1.
Every primitive divisor is the actual integer gcd. Heights and coefficient
recipes are proposed before exposing free block permutations; realization
remains part of the event. These are rational-source statements, with no
assertion that a source is an integer cycle.

For a gap G=l->f between consecutive active labels, reduce the exact SGR
coefficient modulo the two primes. The last and first terms respectively
give

    A_G = c_l (mod 2),
    A_G = 2^F_W*c_f (mod 3).                              (E1)

All other terms have an extra positive exponent of the indicated prime.
No approximation by a neighboring cluster is involved.

Fix any sufficiently small constant eta>0. Suppose a proposed original
member at height J has BOTH of the following, possibly at different gaps:

* an odd c_l and at least eta*J nonclosing steps after l before the next
  active label or the closing step;
* a c_f not divisible by three and at least eta*J steps in the incoming
  active gap before f.

Then strictness is paid with a summable all-height bound. Exclude the
integer constant alternatives, and use |T|>=c*2^J from L8587. Strictness
forces a binary valuation of order J or a ternary valuation of order J.
For the first event use the first gap in the criterion; (E1) makes its
binary carrier zero. For the second event use the second gap; its ternary
carrier is zero. Each has a fixed physical window of c_eta*J complete
block positions, after bounded endpoint losses. The residue bounds are
uniform in outside words. Average the remaining types and ADD the two
tails. Overlap of these windows does not justify multiplying their tails
and is not needed. Sum over the polynomially many original recipes.

This criterion includes every original member whose cyclic gaps between
active labels are all at least eta*J. Its actual primitive vector has gcd
one and sum zero, so it has at least two odd entries and at least one
entry prime to three. At most one outgoing active gap contains the
closing step; one of the odd entries therefore starts a nonclosing gap.
Any incoming gap to a ternary-unit entry has the required ternary room.

## Evidence and scope

[[theory/g0_cycles/L8581_mixed_one_drop_sources/_index|L8581 supplies the literal source law and deterministic height geometry]]; [[theory/g0_cycles/L8587_one_drop_ordinary_size/_index|L8587 supplies ordinary size and the integer constant alternatives]]; [[theory/g0_cycles/L8591_single_gap_decoding/_index|L8591 supplies the fixed-recipe affine decoder and type average]].

[[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/one_drop/mixed_drop/single_gap/evidence/_index|The literal exact replay]] preserves the declared
finite domains and counterexamples. The probability estimates are the author
arguments above, not consequences of a finite pass. The q=3,c=1 source and
its ternary decoder do not exclude the native 3x-1 or 5x+1 control cycles.
