---
name: research/g0_cycles/dyadic_hole_lifting/reset_height/paired_exponent_normalizer
desc: "A general literal fold, its normalizer residual, an unbounded carry obstruction and a surviving coupled subset selector."
tags: []
sources: []
created: 2026-10-27T09:11:36Z
updated: 2026-10-27T13:03:44Z
---

# research/g0_cycles/dyadic_hole_lifting/reset_height/paired_exponent_normalizer

L526 remains open. Fix primitive block count as the rank. A literal
nontrivial positive ordinary target with smaller block count contradicts
a globally least-block countercycle. The unrestricted supplier is
equivalent to L526 by well-founded descent and vacuity; the tool attempted
here is a complete literal word substitution followed by source-conditioned
normalizer cancellation. No strictly weaker keystone classification is held.

## A general paired-exponent fold

The [[theory/g0_cycles/L2927_paired_exponent_normalizer/_index|paired-exponent theorem]]
gives, for every k>=2, b=2k-1 and q=2^k+3,

    (1^s,k,b^r,k) -> (1^(s+1),b^(r+1)),
    H(x)=((q-1)x-1)/q,                 s,r>=0.

Each macro preserves its K,A and loses one exponent above one. The
full target closes, and an ordinary source gives a target denominator
dividing gcd(q,Delta). Scaling the target by q gives an actual ordinary
3x+q cycle. The normalizer condition is therefore the remaining unit
forcing step, not a missing literal-word construction.

For k=2 the source grammar is (1^s,2,3^r,2). Its normalizer-sharing
residual has K,A even. Moreover positive ordinary 3x+7 cycles with
exponents only one and three have an exact reverse shortcut construction
x=(N+1)/6: one target step is T(x), and a three step is T^3(x).
Runs (1^(s+1),3^(r+1)) reconstruct the displayed source macros.
The 5,11 target is the trivial source; other targets reconstruct
nontrivial sources. Changing the forcing constant has not independently
excluded the residual. For a source least in the lexicographic rank (A-K,m),
[[theory/g0_cycles/L2928_least_excess_paired_admission/_index|the normalizer-order and height argument admits this residual to the nonconstant-height ordinary S/U domain]].
An actual half target is still unproved.

The native 5x+1 fold, with q=2^k+5, sends its genuine word (1,3,3)
through 17 to (1,1,5) through 13 at k=3. This is a useful control:
the target leaves the source grammar, so a subclass descent cannot be
read as exclusion of every cycle in the grammar.

## The common-map and grouping repairs

Put B=(1,2,2), C=(1,1,2,2), E=(2), and D=EE.
The [[research/g0_cycles/dyadic_hole_lifting/reset_height/literal_block_descent|mixed-return attack]]
first tested common contractions. Block rank does not require a
contraction, so retain all positive slopes. The complete one-block
dictionary for B,C,D gives exactly these maps:

| Boundary map | B target | C target | D target |
| --- | --- | --- | --- |
| (6x-1)/7 | 113 | 1113 | 13 |
| (9x+2)/7 | 131 | 1131 | 31 |
| (16x-5)/7 | 311 | 3111 | 31 |
| (32x-17)/21 | 131 | 1311 | 13 |

Every map still requires x=6 modulo seven. Source boundaries are
one modulo nine, which handles the extra factor three in the last row.
There is no positive-slope common one-block map for B,C,E.
The complete first test on B^u,C^v,D for 1<=u,v<=8 finds only
u=v=1 and the same four maps. It is not an all-depth grouping theorem.

Longer literal images under (7x+2)/9 do exist, but they do not give
uniform cyclic coverage. The primitive macro word

    B B C E C B C B C

has K=29,A=46 and rational minimum with floor 247. At all nine
macro cuts, its exact transformed numerator fails to decode to a
literal target with fewer blocks and the same K,A. This is a rational
control against word-only coverage, not an ordinary countercycle.

A separate fixed-run fold sends (1^s,2^t) to
(1^(s+t-1),t+1), with

    lambda=(4^t-2^t)/(2(4^t-3^t)),   H=lambda*x+lambda-1.

Its odd normalizer cannot generally be removed from coprime run counts:
at t=5,S=7 one has gcd(t,S)=1 but
gcd(4^t-3^t,3^S-2^S)=71. The special even-even conclusion for
the seven-normalizer does not extend by that shortcut to all folds.

## Why a bounded residue-only offset cannot repair seven

Try a boundary map z=(6x+c)/7 with c an odd integer chosen so that
z is an ordinary odd integer. For an ordinary source boundary x=0
modulo seven, c must be an odd multiple of seven. A D=(2,2) source
step preserves that residue. Its possible literal target words with
the same K=2,A=4 are 13,22,31, with numerators 5,7,11. Thus

    16c_next=9c+d,              d in {-7,7,35}.          (1)

As long as the target remains ordinary and odd, c_next is another odd
multiple of seven. Its sign cannot change: positive c is at least
seven, and negative c is at most minus seven. After l such steps,
the bounds from (1) give

    c_0 >= 5+2(16/9)^l,             if c_0>0;
    c_0 <= -1-6(16/9)^l,            if c_0<0.           (2)

Indeed the upper forcing has fixed point five and the lower forcing
has fixed point minus one, while the final absolute value is at least
seven. Hence a bounded offset set cannot handle arbitrarily long
ordinary D runs in residue zero, even when the target is allowed the
unchanged two-block word 22. The source paths are actual ordinary
paths: choose x_0=1+2*16^l*u with positive u making x_0=0 modulo
seven. Its next 2l exponents are exactly two.

This refutes a selector promised for every such finite ordinary path.
A selector using a complete ordinary closed source is not refuted.
It must use additional global structure or offsets depending on height.

## The height-dependent repair and its closing seam

For the same source path, choose the least positive even t satisfying
16^l*t=1 modulo seven and set

    c_i=16^(l-i)9^i*t-1,       0<=i<=l.

Every c_i is an odd multiple of seven. The ordinary target
z_i=(6x_i+c_i)/7 follows the literal word (1,3)^l, and each source
D loses one block. This is a working local repair of (2), not a
rounding prescription. It can increase boundary height: at l=3,
x_0=24577 and c_0=32767 give z_0=25747. Block rank must not be
silently replaced by a minimum or maximum comparison.

Keeping all B,C,D targets minimal does not close these adaptive
offsets. On every such macro, d_i=c_i+1 obeys

    2^(A_i)d_(i+1)=3^(K_i)d_i.

The full positive source has 3^K/2^A<1, so periodicity forces d_i=0,
or c_i=-1. A nonzero adaptive offset therefore requires nonminimal
literal rotations, or a changed target dictionary. Local integer
transport alone has not supplied a global closed target.

## Joint prime closure: one move fails, two can work, and three can be necessary

Start from the minimal one-block targets 113,1113,13. Their nonzero
numerator changes under one-block rotation are respectively

    B: 12,30;       C: 24,60,114;       D: 6.           (3)

At macro position i, a change is multiplied by
2^(A_before_i)3^(K_after_i). Thus every one-position change is a
nonzero quadratic residue modulo 71: the numbers 2,3,5,19 have roots
12,28,17,27 respectively, while minus one is a nonsquare because the
prime 71 is three modulo four. The sum of two such
changes cannot vanish modulo 71. Consequently if 71 divides Delta and
a source is ordinary at 71, every one- or two-position rotation of the minimal target loses
that integrality. This is a uniform statement about this particular
rotation dictionary, not about arbitrary edits or three changes.

The explicit primitive guards are retained in L2927's evidence assets:

| Source totals and guard | First repair | Exact result |
| --- | --- | --- |
| K=174,A=276, minimum floor 124, full gcd 91 | Change target block 0 to 311 | Seven is repaired but thirteen is lost. Every one-position rotation loses thirteen. |
| The same source | Change blocks 0,2 to 131,311 | Both primes close; the target denominator equals the source's. There are 86 closing two-position changes in the complete dictionary. |
| K=102,A=162, minimum floor 62, full gcd 497 | All 72 one-position and 2498 two-position choices | None preserves 71; the unmodified target introduces seven. |
| The latter source | Change blocks 4,21,0 to 3111,1311,1311 | All source cancellation is preserved; the target denominator equals the source's. |

All positions are zero based. The source reduced denominators are
coprime to the named two primes, but neither source is an ordinary
unit-forcing cycle. The three-change result keeps this repair alive;
the two-change obstruction does not justify abandoning higher-order
source-conditioned selection.

## A complete two-choice subset formulation

There is a smaller target dictionary. At each B,C,D block choose
respectively between (113,131), (1113,1131), and (13,31).
Let rho_0 be the numerator of the all-minimal target and define

    w_i=(rho_source_i-rho_minimal_i)
          *2^(A_before_i)*3^(K_after_i),
    g=gcd(rho_source,Delta).

These are positive integer weights. The full source identity gives

    sum_i w_i = rho_source-rho_0 = (rho_source+Delta)/7.

The second target choice changes the corresponding numerator by 3w_i.
Thus a subset J preserves the full source denominator exactly when

    3 sum_(i in J) w_i = sum_i w_i modulo g.            (4)

Here every prime power of g is retained. For an ordinary source,
g=Delta, so (4) would give an ordinary target, with half the presented
block count in this B,C,D dictionary. A nonzero count for every
nontrivial ordinary source is not proved; it is stronger than merely
having one ordinary periodic source word or generating the residue
group by the weights.

The complete first tests use the recurrence
C_(i+1)(r)=C_i(r)+C_i(r-3w_i), with C_0(0)=1 and other entries zero.
At g=91 there are 24745052897270 closing choices among 2^51;
a two-change witness uses blocks 4,19. At g=497 there are 2160271
closing choices among 2^30; the minimum is four changes, and blocks
1,2,10,11 give a target with full gcd 2485. These are exact finite
counts, without sampling or a probabilistic nonvanishing inference.

[[theory/g0_cycles/L2929_rational_binary_rotation_supplier/_index|A primitive K58,A92 source above 153 defeats (4) at its full rational cancellation]].
All 131072 binary choices fail, while adding one further rotation
repairs its denominator. The ordinary-source specialization of (4)
remains open. The
[[research/g0_cycles/dyadic_hole_lifting/reset_height/paired_integer_selection|integer interval continuation]]
retains exact source heights and prefix carries in the enlarged
dictionary; its uniform ordinary nonvanishing is unproved. A general bound on the
number of changes is neither proved nor needed by the formulation.
Words outside the paired-exponent grammar, and the full even-even
assembly, remain separate open coverage obligations.

The post-mortem is to retain the general literal fold, reject bounded
residue-only offsets, and pursue coupled selections that preserve all
source prime powers. The local adaptive repair and the successful
three-rotation and binary-count tests are concrete continuations.
The unrestricted block supplier remains equivalent to L526; no K
claim or whole-pillar conclusion is inferred from these scoped results.

Every result here has author standing. The
[[theory/g0_cycles/L2927_paired_exponent_normalizer/evidence/_index|exact replay]]
reconstructs the words, controls, local repairs and complete finite
counts. The universal fold and the unbounded carry and prime-71
arguments are algebraic proofs, not finite censuses.


[[research/g0_cycles/dyadic_hole_lifting/reset_height/paired_phase_states|Compatible affine phase changes]] give an ordinary
block descent on the stated R_0,R_1,R_2 language even when seven survives
this normalizer. They include every mixture of R_1,R_2 and the closed
mixed generators 102111 and 202111. Arbitrary paired-source coverage
and the actual half-target implication remain open.
