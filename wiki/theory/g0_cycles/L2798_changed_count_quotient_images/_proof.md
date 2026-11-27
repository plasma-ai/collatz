---
name: theory/g0_cycles/L2798_changed_count_quotient_images/_proof
desc: "Exact residue construction, whole-conductor proof, cyclic clock and decorated inverse."
tags: []
sources: []
created: 2026-10-27T18:23:55Z
updated: 2026-10-27T18:23:55Z
---

# theory/g0_cycles/L2798_changed_count_quotient_images/_proof

## Finite source-only construction

Let S_i be the source prefix sums, A=sum e_i, and

    h_i=K S_i-Ai,
    P_i=2^floor((h_i-min h)/K),
    Q_i=P_i X_i.

This is one canonical choice of positive integer powers P_i. The theorem
works for any such powers. Put b0=b/gcd(b,p). Since gcd(q,b0)=1, pQ_i has
an integer residue modulo q. Choose its centered representative r_i^0 with
-q/2<=r_i^0<q/2. For each integer z with |z|<=R form

    r_i=r_i^0+qz,
    V_i=(pQ_i-r_i)/q,
    Y_i=V_i/2^v2(V_i), if V_i is nonzero.

Label each candidate by every source phase that produces it. There are at
most (2R+1)K labeled candidates. Join y to its actual accelerated successor
(m y+d)/2^v2(m y+d) if that successor occurs in the candidate set, the
numerator is nonzero and its valuation is at least one. Thus the graph is
functional, not a freely chosen symbolic transition graph.

Extract directed cycles. Accept only cycles with the required sign, an
embedding as a cyclic subsequence of the K source phases, the original
rank decrease, and the specified nontriviality test. Distinct source
indices occur at most once in the embedding. A target may emit fewer
phases, and its exponent total is not constrained to A. No target word
or target value is an input to this procedure.

## Full denominator, not only prime support

Write pQ_i=u_i/b0 in lowest terms. The residue condition gives
u_i-b0 r_i=q v_i with v_i an integer, so V_i=v_i/b0. At every prime
ell dividing b0, both u_i and q are units, hence v_i is a unit. Thus V_i
has reduced denominator exactly b0, including its full prime powers.
Removing a power of two cannot change this odd denominator.

For b=1, each V_i is an integer and each Y_i is an odd integer. A graph
cycle tests every literal edge and the final seam, with the original m,d.
It therefore represents the orbit of one integer, not merely a rational
fixed point or a word satisfying local congruences. The same argument
applies to odd q as well as dyadic q, precisely on the stated domain.

## Closure, original period and inverse

The actual edge test gives

    2^f_j Y_(j+1)=m Y_j+d,  f_j=v2(mY_j+d)>=1.

All phases close in a graph cycle. Its vertices are distinct; since the
accelerated map is deterministic, their count is its actual primitive
period. Repetition of a displayed target word cannot create a smaller
rank. The embedding retains only one traversal of the original source.

On the retained selected rows P'_j=2^v2(V_(i_j)), hence

    X_(i_j)=(q P'_j Y_j+r_(i_j))/(p P_(i_j)).

One recovered phase and the retained source word reconstruct every
omitted source phase using its literal rows. Source closure belongs to
admissibility; arbitrary decorations need not invert to a closed source.

For a positive ordinary source, the acceptance tests give a positive
integer target different from 1 and of smaller original rank. Such an
output contradicts a source chosen least among nontrivial cycles.
The argument does not assert that the finite graph has an accepted cycle.

## Unrestricted-window limit

For an integer source and any already existing lower-rank integer target
of period k<=K, choose any cyclic subsequence i_0,...,i_(k-1), p=1,q=2,
and r_j=Q_(i_j)-2Y_j. These integer residues have finite centered lifts.
At a sufficiently large radius the candidate graph contains every Y_j
and its actual target cycle. Thus unrestricted-radius reachability is
exactly the existence of an eligible target. This is a representation
statement, not a target supplier.
