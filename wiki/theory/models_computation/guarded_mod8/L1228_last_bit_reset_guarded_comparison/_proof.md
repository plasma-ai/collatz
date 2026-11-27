---
name: theory/models_computation/guarded_mod8/L1228_last_bit_reset_guarded_comparison/_proof
desc: "Joint last-bit reset components admit a nonnegative guarded comparison under uniform fiber mixing and a two-bit bracket. Complete argument at author standing."
tags: []
sources: []
created: 2026-10-25T01:13:28Z
updated: 2026-10-25T01:13:28Z
---

# theory/models_computation/guarded_mod8/L1228_last_bit_reset_guarded_comparison/_proof

Use the actual finite positive guarded walls and Omega_H of [[theory/models_computation/guarded_mod8/L1222_joint_permutation_guarded_comparison/_index|L1222 for the matched-configuration comparison]].
Let the joint window cocycle take values in a finite group G', put
N=normal_closure(kappa), and suppose every irrep nontrivial on N has
uniform finite-block contraction against all ancillary letter twists.
[[theory/models_computation/guarded_mod8/L1227_last_bit_curvature_mixing/_index|L1227 proves this under FPF and also gives a non-FPF example]], and
every abelian joint cocycle satisfies FPF. Multiple components must be
combined BEFORE testing this hypothesis; separate mixing claims do not
imply joint mixing.

Diagonals are the given permutation actions or their tensor products with
permutation representations of the joint last-bit action

    (q,l) --b--> (q h(l,b),b).

Off-diagonal crossings and both markers are arbitrary nonnegative natural
matrices. The number of blocks is any fixed finite number. Retain the
positive free-degree relevance hypothesis and the guarded positive wall
of L1222. This is a conditional comparison theorem, not an unconditional
nonexistence claim for all interpretations.

### Quotient and the correct ordinary group

In G'/N, kappa=1. With z0=1 and z1=h10 h00^-1 in that quotient, put
c0=h00 and c1=h01 z1. Direct substitution gives

    h_bar(l,b)=z_l c_b z_b^-1.

Let G be the joint ordinary marked group of all permutation factors AND
these quotient letter readers. Its definition is part of the theorem.
Leaving out the quotient reader gives the wrong support and the wrong
alphabet size; for example h(l,b)=b in C2 has zero curvature but still
reads digit-sum parity.

If g_t is the ordinary prefix reader and H_t the full cocycle, their
compatible states, with previous bit l, obey

    H_t mod N = c(g_t) z_l^-1

for initial previous bit 0. Thus above each (g,l) are exactly |N| group
states. The Fourier argument gives uniformity on each such fiber,
independently of g and the arithmetic progression. The actual terminal
support is precisely these fibers over S, with the final bit prescribed.
Every atom has probability `1/(|S||N|)+o(1)`.

The AP modulus in the wall grows. Choose F=C R L with C large enough
for both L1221 and the finite-block contraction just assumed. Then the
factor `3^(kRj+1)` is overcome by the exponential contraction. The fixed
low tail acts bijectively on each compatible group fiber once its initial
last bit is fixed; its first digit merges the two possible last-bit
fibers into the same final coset. Hence it preserves conditional uniformity.
This explicitly supplies the rate that the general PF argument lacks.

### Nonnegative boundaries and crossing expansion

In row convention let E_b inject G' into G' x {0,1}, and let A_b send
(q,l) to q h(l,b). Then

    R_b=A_b E_b, E_a A_b=P_(h(a,b)).

Here P is a permutation matrix. Set Q_i(t) to the joint permutation
action of g_t,H_t in block i, omitting the cocycle factor in a plain
permutation block. The exact synchronization identity is

    Q_i(t-1) E_i(e_(t-1)) D_i(e_t)=Q_i(t) E_i(e_t).

This includes nonabelian groups: no commuting of group factors is used.
The first diagonal letter uses A_b, so arbitrary initial last-bit states
are included. Fix the first and last B bits, where B bounds the number
of blocks. Initial and terminal runs of crossings have length <B and
give finite nonnegative boundary factors, recovered from these bits and
the terminal joint configuration.

Pack an interior run of r crossings with its following diagonal letter.
Its reduced kernel is

    Z_t=Q_i(t-1) [E_i(e_(t-1)) C_1...C_r F_j(e_(t+r))]
                  Q_j(t+r)^-1,

where F_j=P_j(b) in a permutation block, or P_j(b) tensor A_b otherwise.
Every factor and every entry of this kernel is nonnegative. Telescoping
the synchronization identities proves the exact expansion, including all
boundary paths. A kernel is determined by (g,H,previous bit,window).

The compatible state chain has `2|G||N|` states. Uniform measure on them
is stationary: for each terminal bit there are exactly two incoming
states, one for each old bit, and right multiplication bijects the fibers.
The contraction plus the Cesaro law of the ordinary group walk shows
that this chain is irreducible. Periodicity is allowed. The Poisson
equation argument of L1222 gives maximal squared prefix error O(n),
uniformly over its finitely many starting states. A length-ell decoration
therefore has rate

    1/(2|G||N| 2^ell).

The two-piece estimate for arithmetic TOPS transfers this positional
estimate. It is distinct from, and does not replace, the terminal AP law.
For a fixed number of packed windows, removing overlaps and boundaries
has one lower power of length. This gives the same nonnegative leading
polynomials as in L1224 at fixed compatible terminal configuration.

### Correct return words and the maximal-degree step

The two-repetition word is not valid in C3:
`0011100111` reads the ordinary S3 identity but adds phase 1, including
when started on last-bit slice 1. The word `001110011100111` adds phase
0 and fixes that slice. Thus that loop does not transfer to C3; the following repair works for every finite G'.

For l=0 choose V_l=0; for l=1 choose V_l=01. Each begins with 0 and ends
with l. Starting at last bit l, its cocycle increment is some fixed
g_l. Choose an exponent e divisible by the orders of g_l and the
ordinary joint reading of V_l. Then

    W_l=V_l^e

fixes EVERY internal state (q,l), and its ordinary joint reading is the
identity. An intermediate permutation state can use any nonempty ordinary
identity word, for example a suitable power of 0.

Insert W_l between two consecutive crossings, following only the selected
positive intermediate diagonal path. The selected state returns to itself,
so its positive path weight survives. The actual full cocycle need not
return to itself, because its previous bit may differ from l. But its
quotient DOES: the quotient cocycle formula telescopes, the ordinary
reading of W_l is identity, and the unchanged next letter cancels the
changed boundary z_l. Hence the terminal configuration remains in the
full compatible support over the unchanged g. Its N-fiber may change,
which is permitted by the proved endpoint law. Fixed boundary bits remain
fixed. These inserted words expose coefficients; they are not new orbits.

Let d be the maximum active free-window degree over that entire support.
Every positive degree-d coefficient is realized in a long positive-weight
path because each decoration has positive positional rate and the terminal
atom has positive probability. If it contained a cluster of r>1 crossings,
insert the returning words to separate its individual crossings. The new
positive path has the same fixed boundaries and an allowed terminal
configuration, but now has more than d isolated crossing windows. Its
exact nonnegative expansion has a positive coefficient of that higher
degree, a contradiction. Thus every maximal-degree window has length two.
If no positive free degree exists, all free templates vanish exactly;
the remaining boundary-only sum is bounded on the finite support.

### Comparison and its scope

The required bracket is therefore exactly

    log_2(a)/(8|G||N|)-m b_(eta,c) > 0

for every compatible TWO-bit tail decoration. This establishes the proposed
constant after defining G correctly. Differentiate the ordered-count
polynomial as in L1222: replacing one top rate by its bracket makes the
derivative positive, with an all-top lower bound of order A^(d-1).
Maximize over the same finite actual terminal support at both endpoints.
A later maximizer has probability bounded below independently of R,L;
on the discrepancy event it exceeds every earlier configuration. Expected
counts of these increases contradict a finite upper range on a long enough
finite guarded chain.

For a natural upper coordinate in this same joint class, any positive
free degree would itself give an increase, contradicting weakness. Hence
its free templates vanish on the support, and it is exactly bounded by
the boundary-only sum. The lower-coordinate argument then applies when
its actual free degree is positive. Constant zero lower values and
irrelevant coefficients are still excluded from this conclusion.

This proves the comparison for the stated class. With G=S3 and the adjacent-pair
C3 reader, N=C3 and the exact calculation below supplies the bracket 1/144. No bound on the
fixed finite component count is needed. Arbitrary nonlocal Rees readers,
killed components, and missing wall brackets are not covered.

## Actual C3 two-bit bracket

For h(l,b)=l*b modulo 3, d=1 and c_*=sqrt(3)/2. The actual K6 rational
tail, generated from the center of `(110)^6 10`, gives:

| Quantity | Exact result |
|---|---:|
| Binary period | 545746 |
| Tail preperiod | 20 |
| S3 product order in one binary period | 2 |
| Adjacent-11 increment in one binary period, mod 3 | 2 |
| Joint period | 3274476 |
| Two-bit decoration alphabet | 144 |
| Smallest / largest count | 22478 / 22931 |
| Uniform top rate | 1/144 |

Integer exponentiation verifies `log_2(3^13)>5151/250`. Therefore every
two-bit bracket, for every initial group/phase translation, is at least

    (5151/250)/144 - 20*(22931/3274476)
      = 9902941/3274476000 > 0.

This is the actual arithmetic tail, not a random or substituted binary
word. All 144 counts are retained as exact inputs in the evidence assets and independently regenerated by its entry point. Cyclic shifts and
initial translations do not change their maximum. The fixed preperiod
has only bounded cost. This supplies the finite bracket consumed in
the comparison above for arbitrary fixed finite numbers of S3/C3 reset components.

## Integrality and controls

The comparison uses L1222's actual finite positive guarded CRT numerals,
prime to 3 and outside E4. A rational center prescribes finite low
residues only. Inserted return words establish positive coefficients;
they are not asserted to create new Collatz trajectories. The algebraic
reader lemmas also apply to words for the cyclic controls, but the
comparison requires its specified positive wall and strict tail bracket.
The positive cycles 5,7,10 for 3x-1 and
17,43,108,54,27,68,34 for 5x+1 remain uncertified.
