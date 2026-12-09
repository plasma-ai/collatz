---
name: research/models_computation/exact_invariants_and_burst_ranks/source_elimination/binary_block_survivors
title: "The ordinary integer binary-block survivor question"
desc: "Two exact expanding seven-letter blocks define GE_bin; finite native lifts and exclusion of periodic codes leave the aperiodic integer survivor open."
tags: []
sources: []
created: 2026-10-28T14:30:00Z
updated: 2026-12-09T06:46:49Z
---

# The ordinary integer binary-block survivor question

***

Let T(n)=n/2 for even positive n and T(n)=(3n+1)/2 for odd positive n. Define
M0=1101110 and M1=1110110. GE_bin is the extra target that no ordinary
positive integer has an infinite native parity word in {M0,M1}^omega.
The current whole-source construction does not establish this exclusion.
It is a necessary restricted target for C, with no claim here of an
independently confirmed strict weakening or a K result.

## Local maps, divergence and exact scope

Direct affine composition, with all 128 initial residues checked for
each word, gives

    T^7(x)=(243x+287)/128,  x=91 (mod128), for M0;
    T^7(x)=(243x+251)/128,  x=39 (mod128), for M1.

For example, the literal positive witnesses219->418 and167->319 verify
one block each, not an infinite path. Every block has five odd letters,
two even letters, positive additive term and multiplier243/128>1.
Consequently an infinite such path of one positive integer would tend to
infinity: block-boundary values grow at least geometrically, and every
intermediate value is at least its preceding boundary value divided by128.

For d_t=v2(T^t(x)+1), the depths within M0 and M1 are respectively
(2,1,0,3,2,1,0) and(3,2,1,0,2,1,0). A native odd run beginning at an odd
integer has length exactly this valuation; every word ends in0, so no
concatenation enlarges a run across a boundary. Depth is at most3 at
all times. Each block has a depth3 point. At such a point,
3d_t=9>=3d_(t+h)-2h for every h>=0, so it is a pd time in that convention.
Thus this target includes the stipulated divergent bounded-depth/pd
possibility; the present supplier cannot silently exclude it by a depth
or recurrence assumption.

Eventually periodic block sequences cannot give a positive integer.
Indeed any two integers with the same infinite shortcut parity word
have difference divisible by2^ell for every ell, hence are equal.
For a periodic tail, its initial value and the value after one period
have the same infinite word, and hence form a fixed point of that whole
period. Every nonempty k-block period has affine numerator243^k*x+C,
denominator128^k and C>0. Its fixed point C/(128^k-243^k) is negative.
This excludes eventual periodicity, while leaving aperiodic positive
integer realizations entirely open.

## Exact native least-lift formulation and first test

Write c0=287,c1=251. For a block word b=(b0,...,b_(k-1)), put

    C_b=sum_(i=0)^(k-1) 243^(k-1-i)*128^i*c_(b_i).

The native k-block cylinder is the single residue

    r_b=-C_b*(243^k)^(-1) (mod128^k),  0<=r_b<128^k.

The inverse exists since243 is odd. Integrality of the final affine
numerator implies every intermediate word guard by reduction modulo
successive powers of2; equivalently the next-lift construction below
checks each native block explicitly. All these residues are positive,
since their first block has residue39 or91 modulo128. Distinct block
words give disjoint cylinders by their first differing native letter.

Let m_k=min_b r_b. Then GE_bin is equivalent to m_k->infinity. One
direction follows since any positive integer survivor n gives m_k<=n
for every k. Conversely, if these nested positive-integer survivor sets
have bounded minima, their minima are nondecreasing integers and
therefore stabilize. The eventual minimum lies in every finite survivor
set and has the required infinite native word. This argument uses one
fixed ordinary positive integer; nonempty 2-adic cylinders alone do not
supply it.

The exact lifting update is useful as a proposed tool. Retain a state
(r,h), where r is the least lift of the current length-k cylinder and
h its actual endpoint. Its entire cylinder has endpoints h+243^k*t
at starts r+128^k*t. For next symbol b with guard g0=91 or g1=39,

    t_b=(g_b-h)*(243^k)^(-1) (mod128),  0<=t_b<128;
    r'=r+128^k*t_b;
    h'=(243*(h+243^k*t_b)+c_b)/128.

This is a complete two-child native tree, not free selection of a
companion bit. The proposed positive-integer tool is a uniform
well-founded lower bound on the least retained lift after eliminating
all branches below a prescribed height. No such bound has been proved.

The exact first test retained every branch through18 blocks, checked
all selected minima by their literal shortcut trajectories and checked
prefix disjointness through10 blocks. The first four minima are39,
4699,244391,16339547. At18 blocks all262144 cylinders are present and

    m_18=195821601838235018379991043324583,

with block choices100100010010100101 and actual endpoint
20090653796184420538834146426882423901. These are finite facts only.
The computation uses the two-child lift recurrence; it does not scan
all128^k residues or enlarge a conjectural finite threshold into a theorem.

**[GAP 8 open: GE_bin positive integer survivor.]** The all-level lower
bound on m_k is not supplied by the finite tree, its density64^(-k),
or exclusion of every eventual period. The tree loses no finite native
word, so the failure point is the unbounded ordinary-height bound, not
a missing finite decoder. An equivalent 2-adic coding is

    n=-sum_(j>=0) 128^j*c_(b_j)/243^(j+1).

The same formal sum converges in the real field to a negative number,
but there is no justified identification of its real and 2-adic values
for an arbitrary aperiodic code. Treating that identification as a
positivity argument would be precisely the unresolved arithmetic step.

## Controls, standing and reproduction

The block-map and native-cylinder machinery also preserves the full
stipulated control cycles. Exact replay gives the 3x-1 words110 at5
and11110111000 at17, with affine triples(a,c,d)=(9,-5,8) and
(2187,-2363,2048). Their positive fixed points are allowed. For5x+1,
the words1110000 at13 and1100100 at17 have triples(125,39,128) and
(125,51,128), again allowing their positive fixed points. Twenty-five
literal repetitions of each were checked. Thus neither native decoding
nor the least-lift criterion is asserted as a universal convergence
argument. The sign and multiplier inequalities used to exclude periodic
GE_bin words are explicit and fail as required on these control cycles.

Reproduce the exact local maps, all18 levels of native lifts and the
four complete control cycles from the repository root with

```sh
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/native_exit/main.py --only ge_bin
```

The `ge_bin_first_test`, `ge_bin_least_lifts` and `ge_bin_controls`
components use exact integers and rational arithmetic, with all checks
active under Python optimization. The full tree through18 blocks is
recomputed, not inferred from a retained success flag. No all-level
integer-height bound or GE_bin exclusion is proved. The current
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/native_exit_transport|whole-source sketch]] retains this
as an additional open target and identifies its separate price supplier.
