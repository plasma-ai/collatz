---
name: research/g0_cycles/coupled_height_excursions/joint_word_kernel
desc: "Joint conductor congruences give a legal-word kernel, but the proposed positive-semidefinite supplier remains unproved and its relaxed versions fail."
tags: []
sources: []
created: 2026-10-26T20:18:01Z
updated: 2026-10-26T20:22:06Z
---

# research/g0_cycles/coupled_height_excursions/joint_word_kernel

[[research/g0_cycles/coupled_height_excursions/_index|..]]

[[research/g0_cycles/coupled_height_excursions/joint_word_kernel/evidence/_index|evidence/]]: Complete legal-word cells and exact negative joint-kernel minors at three changed forcings.

***

The target is [ordinary half-cell occupancy](../half_cell_occupancy.md).
At an actual zero-height cut of one source, the two positive half words
P,Q each have length t and total a. Put p=rho(P), q=rho(Q),
D=2^a-3^t>0 and M=2^a+3^t. The ordinary source conditions are

    D divides p+q,  M divides p-q.

These are joint conditions on legal words. They are not replaced by a
free additive residue subgroup or by one normalized coordinate.
This discussion assumes the actual zero-height cut; a theorem providing
one for every ordinary source is not proved here.

## The proposed positive kernel

On all positive words of length t and total a define

    K(P,Q) = 1[D divides rho(P)+rho(Q)] * 1[M divides rho(P)-rho(Q)].

Because D is odd, K(P,P)=1 exactly when D divides rho(P). This is
precisely integral half-cell occupancy at P. If K were positive
semidefinite, a source pair with K(P,Q)=1 would force K(P,P)=K(Q,Q)=1:
its two-by-two principal determinant gives 1<=K(P,P)*K(Q,Q).
Thus positive semidefiniteness would supply even the actual half words
as targets. It is stronger than merely finding some occupied half word.
No such positivity theorem is proved for the full ordinary unit kernel.

The M factor is a Gram kernel, since it tests equality of residues
modulo M. The D factor tests reflection r to -r, not equality, and need
not be positive. Already at (t,a)=(3,5), the words (1,1,3) and (1,3,1)
have numerators 19 and 31. D=5, and the D-only principal matrix is

    [0 1]
    [1 0].

Its determinant is -1. Those two numerators are unequal modulo M=59,
so this is not a counterexample to the full unit kernel.

More generally, within a fixed M-residue class, group words by their
D-residue. The nonzero residues r,-r form off-diagonal bipartite blocks
with zero diagonal. Whenever both sides are present, that block has a
negative two-by-two principal determinant. Positive diagonal weighting
cannot remove that determinant. A repair must use the joint legal-word
structure or a different kernel; positivity of the equality factor alone
is insufficient.

## Exact tests and their limits

The [evidence](evidence/_index.md) enumerates complete positive-word cells:

| (t,a) | Words | Distinct-word M collisions | Full unit off-diagonal pairs | Integral half words |
|---|---:|---:|---:|---:|
| (3,5) | 6 | 0 | 0 | 0 |
| (5,8) | 35 | 0 | 0 | 0 |
| (8,13) | 792 | 8 | 0 | 0 |
| (10,16) | 5005 | 77 | 0 | 0 |

Thus the full kernel is zero on these cells. This verifies neither its
positivity in all cells nor a source-sensitive supplier: there is no
ordinary full source pair in these tests.

At forcing d, the correct kernel uses D/gcd(D,d) and M/gcd(M,d).
Three positive primitive integer controls give an actual negative joint
minor. Their p,q below are computed at genuine zero-height cuts:

| d | (t,a) | p | q | Ordinary unit U | Ordinary unit S |
|---:|---|---:|---:|---|---|
| 59 | (3,5) | 23 | 37 | no | yes |
| 125 | (37,59) | 10029856039418075683 | 42885685101639542915 | yes | no |
| 251 | (25,40) | 22832633571665 | 34513434994979 | yes | no |

In every row the reduced joint kernel has off-diagonal one and diagonal
zero. The d=125 and d=251 inputs are the fully retained controls of
[[theory/g0_cycles/L2113_forcing_covariant_half_cell_descent/_index|L2113]].
The [forcing-59 control](../../../../theory/g0_cycles/L1075_forcing_59_short_cycle_control/_index.md)
loses the other coordinate. All three remain outside the full ordinary
unit-source premise. Their failure does not refute positive
semidefiniteness on that premise or the original selector.

## Exact remaining link

A proof needs a legal half word whose D-residue is zero from the full
joint source, including its actual height and both ordinary coordinates.
The unchanged equality/reflection kernel does not give this for free.
Full unit-kernel positivity remains unknown, as does zero-cut coverage.
An argument using unequal-total actual halves may bypass that coverage
assumption, but still needs a target-word construction. The original
selector and its primitive-period conclusions are unchanged.

**Standing.** Author-recorded exact tests and a failed relaxed ansatz.
No independent tier or global negative conclusion is asserted.
