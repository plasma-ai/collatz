---
name: theory/models_computation/guarded_mod8/L1230_zero_run_reset_guarded_comparison/_proof
desc: "A nine-state C3 lift with a one-letter reset has uniform phase mixing and a nonnegative guarded comparison on K8. Complete argument at author standing."
tags: []
sources: []
created: 2026-10-25T01:13:28Z
updated: 2026-10-25T01:13:28Z
---

# theory/models_computation/guarded_mod8/L1230_zero_run_reset_guarded_comparison/_proof

Consider the nine-state C3 component on
`r=3q+l`, q,l in C3:

    A0(r)=r+1 modulo 9,
    A1(r)=3 floor(r/3).

Equivalently, 0 increments l and increments q only on the wrap 2->0;
1 resets l to zero. It is strongly connected because A0 is a 9-cycle.
Both generators commute with translation by 3, so no word has rank
below 3. A1 has rank 3, and A1 A0^3 A1 acts as the C3 generator on
its image. The exact monoid has 36 elements: 9 permutations and a
27-element minimum ideal, with 3 column types, 3 row types, and group C3.
The script constructs and checks every nonnegative canonical
factorization of this ideal.

The cocycle is the sum, modulo 3, of the numbers of complete triples
of zeros within the separate zero runs; its last state remembers the
incomplete triple. It is not a fixed last-bit reader. Powers of A0^9
already give simultaneous internal returns, so the test isolates the
arithmetic-mixing and delayed-reset issues instead of a missing loop.

Fourier transform its q coordinate. For a nontrivial
cube root zeta, the three-state transfer, with letter twists tau0,tau1, is

    [[tau1, tau0, 0],
     [tau1, 0,    tau0],
     [tau1+zeta*tau0, 0, 0]].

Ordinary Euclidean norm can exceed 2 because the reset is nonnormal.
The weighted norm gives a uniform contraction, and its delayed kernel
has a finite arithmetic test. Both are proved below; no full nonlocal theorem is claimed.

## Uniform contraction for this nonlocal reader

Use the Hilbert norm with weights pi=(4,2,1)/7 on the three states.
Write A=T/2 for a normalized twisted step, v=(v0,v1,v2), and
r=(v1,v2,zeta*v0). Stationarity and the parallelogram identity give

    ||v||_pi^2-||Av||_pi^2
      = (1/4) sum_l pi_l ||tau1*v0-tau0*r_l||^2.

Minimize the right side over an unrestricted common vector in place
of tau0^-1 tau1 v0. This is one quarter of the pi-weighted variance
of r. Its kernel is the subspace E={(w,zeta*w,zeta*w)}. Relative to
the input pi-norm, its two nonzero eigenvalues are 1/8 and 1/2.
One can check this without radicals: after removing the phases the
matrix is

    (diag(p)-p p^T)/4, p=(1,4,2)/7,

against metric diag(4,2,1)/7; its nonzero characteristic polynomial
is x^2-(5/8)x+1/16. Consequently

    A* A <= (7/8) I+(1/8) P_E.

Let F={(w,w,w)}. The output variance is exactly one quarter of the
same variance of r, and hence is at most the norm loss. Thus

    A A* <= (I+P_F)/2.

The latter follows by writing the preceding inequality as
A*(2I-P_F)A<=I and inverting the positive operator 2I-P_F.
These bounds are uniform in every ancillary Hilbert space and every
pair of unitary twists; no simultaneous diagonalization of the twists
is used.

The squared overlap of E and F is |4+3 zeta|^2/49=13/49.
For two successive, independently twisted steps, the squared norm is
bounded by the larger root of

    x^2-(1091/784)x+7/16=0.

Indeed use the two operator bounds above and restrict the two rank-one
state projections to their span; the other eigenvalues are smaller.
That larger root is less than 15/16: the polynomial at 15/16 is
37/3136>0 and this point lies above its vertex. Therefore

    ||T_1...T_n||_pi / 2^n
      <= (sqrt(15)/4)^floor(n/2).

This proves joint C3-phase mixing against every ordinary finite group
reader and every value-modulo-3^M twist, with the required uniform rate
and the 3^M conditioning factor. The fixed low suffix contains 1,
so the final l is 0 at the odd wall endpoints. Appending it preserves
uniform phase. For S3 the actual endpoint support is all S3 x C3,
with atom probability 1/18+o(1). The fair-bit positional chain has
stationary law uniform on S3 x C3 times pi_l. It is irreducible: a
suffix 1 0^l can arrange l after any ordinary group reading, and the
nontrivial phase contraction gives all phase fibers.

## Nonnegative delayed-reset kernels

This proves a comparison for any fixed finite number of diagonals
which are S3 permutation actions or their tensor products with this
same nine-state action, with arbitrary natural forward crossings and
markers. As always, actual positive free degree is required.
Use Omega_H and the actual synchronized walls of L1222. The conclusion
is that no finite-range upper, or natural upper in this same class,
makes the pair lexicographically weak on every guarded shortcut step
when the lower value has a positive free coefficient on the selected
actual boundary/support data. Such relevance is a hypothesis, not an
inference from a nonzero matrix entry elsewhere.

After a diagonal 1 a path's l agrees with the actual reader l. The
agreement then persists through every diagonal step. For arbitrary
entry states, wait to the first diagonal 1, rather than falsely
declaring synchronization at the first digit. Choose the common leading
word to contain B ones and the fixed low suffix to contain B ones,
where there are at most B blocks. Every block path has a diagonal 1
in each boundary word, since it has fewer than B crossings. Initial
and terminal unsynchronized paths are thus confined to fixed finite
boundary words. Their nonnegative factors are determined by the fixed
bits and the terminal (g,q); l at a diagonal 1 is exactly zero.

Pack each crossing and all subsequent steps up to its next DIAGONAL 1
as one macro. A macro can contain several crossings, but no internal
diagonal 1. It has at most B-1 crossing positions. Bounded diagonal
products and the probability of a long word with at most B-1 ones
give the same polynomial-times-geometric summability used in L1226.
The rational tail has bounded zero runs, so all its macro lengths are
bounded by a constant depending on B and that tail. Fixed-cutoff
nonnegative expansions and the weighted-tail estimate justify the
leading count polynomials; no unbounded window is discarded without
this estimate.

Higher crossing clusters cannot survive in the maximal free degree.
For a selected intermediate state (q,l), the word

    V_l=0^(3-l) 1 0^l

returns l and adds 1 to q. A power with exponent divisible by 3 and
the order of its ordinary group reading returns the selected state,
reads the group identity, and CONTAINS a diagonal 1. Insert that word
between crossings. It splits their macro and preserves positive path
weight. The fixed low suffix resets the actual l to 0, the actual q
may change within its full C3 support, and g is unchanged. Let d be
the greatest active free-macro degree over all 18 compatible endpoints.
A positive degree-d template has a positive realization, since its
finite windows have positive positional rates and its endpoint has a
positive atom. Splitting a cluster with these return words would give
a positive coefficient of higher degree at another allowed endpoint,
contradicting maximality. Only one-crossing macros remain at the highest
degree. For a plain permutation intermediate
block use a power of 01 with identity ordinary reading; it also contains
a diagonal 1.

Such a macro is `b 0^r 1`. Let l be the actual pre-crossing reset
state and (g,q) the actual pre-crossing group state. Its reduced
nonnegative kernel depends on r ONLY modulo 3. Here is the cancellation:
if t=r modulo 3, its target reset map sends an entrance (q',l') to
`q'+floor((l'+r)/3)` before the final injection at l=0. The actual
global q at the macro end is

    q+delta_b(l)+floor((l_b(l)+r)/3),

where delta_0(l)=1_[l=2], l_0(l)=l+1 modulo 3, delta_1(l)=0,
and l_1(l)=0. Conjugating by that endpoint group cancels the common
floor(r/3). The ordinary permutation product u^r v cancels exactly
with the inverse endpoint permutation, irrespective of its order.
Thus there are only 324 relevant macro decorations (g,q,l,b,t).

Their top rates are

    a_(g,q,l,b,t) = (pi_l/18) * rho_t,
    (rho_0,rho_1,rho_2)=(2/7,1/7,1/14).

The second factor sums the exact iid probabilities of b 0^r 1
over r=t modulo 3. These rates sum to one over all 324 decorations.
Applying the fixed-cutoff prefix estimate, then the geometrically
small discarded macro mass, supplies the ordered-count comparison
with these rates. In detail, first make the discarded mass at most
epsilon*N/L with bad probability below the fixed endpoint atom; then
let R grow at fixed cutoff. A degree-d product involving this mass is
O(epsilon R N^(d-1)) on a bounded-total-mass event. Tail macros are
already finite. Lower-degree clusters have O(N^(d-1)) contribution on
that same event. This is the order of limits required by L1226.

It follows that positive brackets for these 324 decorations imply
the full natural-upper comparison for this class. At zero free degree,
every free template vanishes exactly on the support: any positive
finite interior macro would itself supply a positive free coefficient.
Only the fixed finite boundary sum remains. A natural upper in the same
class cannot have positive free degree while guarded-weak, since that
would force an increase by the same comparison. It is therefore bounded
exactly. Positive-degree relevance of the lower value is not dropped. The derivative and
maximum-configuration argument uses the endpoint probability 1/18.

## K6 fails the macro test; K8 satisfies it

The actual K6 one-bit test passes, with least bracket lower bound
1692941/2865166500. That success is insufficient. The macro with
decoration (g,q,l,b,t)=((0,2,1),1,1,1,1), encoded as 244, has
count 2625 in joint period 1091492 and top rate 1/441. Even using
the UPPER logarithm bound gives

    (5152/250)/441 - 20*(2625/1091492)
      = -2942111/2148874875 < 0.

This is an exact failure of the sufficient K6 macro bracket, not a
counterexample to the comparison itself or to mixing.

For K8 the binary period is 13485010, the joint period 40455030,
and every one of the 324 macro
brackets is positive. The least lower bound is attained at
(g,q,l,b,t)=(identity,0,2,1,2), of count 23096 and top rate 1/1764:

    (26944/1000)/1764 - 26*(23096/40455030)
      = 4575206/10619445375 > 0.

Both logarithm bounds are checked by exact integer powers. The evidence entry point reconstructs both K6 and K8 by default and compares every count with the retained exact assets. The evidence checks 972 exact reduced-kernel
period identities from the actual digit matrices, the rational loss
characteristic polynomial, and 100 numerical ancillary-twist trials
(diagnostics, not proofs). Thus this genuine
nonlocal C3 minimum-ideal family has its arithmetic support, nonnegative
delayed-reset comparison, and sufficient actual K8 bracket. It is a
complete author argument for THIS family, not for arbitrary Rees blocks.

## Integrality and controls

The comparison uses L1222's actual finite positive guarded CRT numerals,
prime to 3 and outside E4. A rational center prescribes finite low
residues only. Inserted return words establish positive coefficients;
they are not asserted to create new Collatz trajectories. The algebraic
reader lemmas also apply to words for the cyclic controls, but the
comparison requires its specified positive wall and strict tail bracket.
The positive cycles 5,7,10 for 3x-1 and
17,43,108,54,27,68,34 for 5x+1 remain uncertified.
