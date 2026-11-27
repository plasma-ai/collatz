---
name: theory/models_computation/non_well_founded_loop_exclusion/L5382_completely_reducible_binary_obstruction/_proof
desc: "Rate ordering, finite ergodic mixtures, and induction on ternary components eliminate every observable strict row."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5382_completely_reducible_binary_obstruction/_proof

Put S=F+T, V=A+B+C and D=VS-SV>=0. All vector and matrix
comparisons below are entrywise. Index the irreducible binary
blocks by c, with Perron roots rho_c and positive left and right
vectors l_c,v_c normalized by l_c v_c=1. Because S is block
diagonal, extending these vectors by zero gives genuine whole-S
eigenvectors. Positive row sums of F and T exclude a zero singleton.

## 1. Rate ordering and equal-rate ternary components

For any two binary blocks,

    l_c D_cc' v_c'=(rho_c'-rho_c) l_c V_cc' v_c' >=0.

Thus V_cc'=0 if rho_c>rho_c'. In an equal-rate group G, the
block D_GG is a nonnegative commutator pairing to zero against
positive Perron vectors of S_GG. Hence D_GG=0, and each of the
six carries is exact there. In particular, V_GG commutes with S_GG.

The common eigenspace at that rate has basis v_c. Define the
nonnegative matrix W on its binary blocks by

    V_cc' v_c'=W_cc' v_c.

A zero W_cc' implies a zero block V_cc', by positivity of v_c'.
Order the strongly connected components J of W so that J is
processed after every distinct J' with V_JJ' nonzero. Between
different rate groups, process larger rates first. The preceding
rate inequality and the acyclic component graph make this order
possible. A group J always consists of whole binary blocks, so
F and T have no binary coupling into or out of J.

## 2. The finite-component measure extension

Suppose W_JJ is nonzero. It is irreducible, and positive left and
right Perron vectors of W_JJ give positive common vectors l*,v*
for S_JJ and V_JJ, with eigenvalues rho and eta>0 and l*v*=1.
For the left assertion, the identity
l_c V_cc'=W_cc' l_c' follows from commutation with S and the
normalization l_c v_c=1. Thus the left and right block constructions
use the same W. Carries within J are exact: no path through a
different W-component can return to J, and the binary letters
already preserve every block.

Apply the diagonal normalization and row-of-measures construction
of [[theory/models_computation/non_well_founded_loop_exclusion/L5379_exact_carry_measure_rigidity/_index|L5379]].
The binary subdivision operator still contracts by 1/2; this only
needs positive component masses, not binary irreducibility. Its
unique fixed row is also ternary fixed. The scalar circle measure
nu is invariant under doubling and tripling.

The stationary binary chain is now a finite mixture of irreducible
chains, one per binary block. Every resulting label measure is
doubling-ergodic and has positive entropy: both binary row sums
within each block are positive. Merge identical label measures to
write nu as a finite mixture of distinct doubling-ergodic measures
with positive weights.

Tripling commutes with doubling, so the pushforward of each such
component is again doubling-ergodic. Uniqueness of ergodic
decomposition and tripling invariance imply that this pushforward
maps the finite component set to itself while preserving its
positive weights. A deterministic map on a finite set with a
full-support invariant probability is a permutation: every vertex
has a predecessor, and a surjection of a finite set is bijective.

On each cycle of that permutation, the normalized component mixture
is invariant under both maps and ergodic for their semigroup.
Indeed a set invariant under both has component masses zero or one
by doubling ergodicity, and tripling makes them equal around the
cycle. Its doubling entropy is the positive weighted average of
the component entropies. The fixed-pair Rudolph theorem invoked in
L5379 therefore makes this cycle mixture Lebesgue. Lebesgue measure
is itself doubling-ergodic, so every component in that mixture is
Lebesgue. Hence nu is Lebesgue, too.

The mixed-cylinder calculation from L5379 now gives

    l* M_w v*=(rho/2)^p(eta/3)^q

on J. Normalized binary products are bounded, have no zero rows,
and have fixed average state 1. The
[[theory/models_computation/non_well_founded_loop_exclusion/L5380_bounded_martingale_reset/_index|reset lemma]]
therefore applies to this whole group. Individual ternary letters
on J may have zero rows; only V_JJ and the binary letters enter
the relevant positivity assertions.

## 3. Observable-component induction

Use the order in Section 1. For every already processed J', the
inductive assertion is

    e_J'=o_J'=0, and r_c C_cJ'=0 for each c outside J'.       (1)

Let X(n) be the positive canonical state and put H_J(n)=r_J X_J(n).
The ordering and (1) imply r_J C_J,rest=0, because every nonzero
block C_JJ' outside J points to a previously processed group.
The binary letters preserve J. Full canonical normalization gives

    H_J(3m+2)<=r_J C_JJ X_J(m),
    e_J=r_J(F_JJ-I)>=0,
    o'_J=r_J(T_JJ-C_JJ)
        =o_J+sum_(c outside J) r_c C_cJ >=0.                (2)

Thus H_J is a weak Collatz potential with even drop e_J X_J and
odd drop at least o'_J X_J on actual positive integers.

If W_JJ=0, positivity of the block Perron vectors gives V_JJ=0.
The first inequality of (2) then gives H_J(3m+2)<=0, forcing r_J=0.
If r_J=0 in this or any other case, nonnegativity in (2) gives
o_J=0 and every outside term r_c C_cJ=0; also e_J=0.

Otherwise Section 2 supplies upper growth bounds and a suffix with
uniform lower bounds. The
[[theory/models_computation/non_well_founded_loop_exclusion/L5381_irreducible_binary_union_obstruction/_index|integer argument of L5381, Sections 2-3]],
uses only these bounds and (2). It forces rho/2=1 and then
e_J=o'_J=0. The nonnegative sum in (2) gives o_J=0 and every
outside term r_c C_cJ=0. This proves the induction assertion.

After processing all groups, e=o=0. No strict dynamic parity remains.

This argument relies on the absence of binary coupling between
blocks. For a merely triangular binary aggregate, isolated class
eigenvectors need not be whole-S eigenvectors, and a diagonal
binary block may have zero rows even when the full letters do not.
Neither the rate ordering nor the reset lemma can be imported into
that setting without additional hypotheses. The exact integer
segments and native-cycle control qualifications are those of L5381.
