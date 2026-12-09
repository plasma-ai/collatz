---
name: research/g0_cycles/nonaffine_words/residue_transducer
desc: "Source-only literal residue search, finite canonical parameters, and the open lower-rank ordinary target theorem."
tags: []
sources: []
created: 2026-10-27T16:30:00Z
updated: 2026-12-09T06:46:49Z
---

# research/g0_cycles/nonaffine_words/residue_transducer

[[research/g0_cycles/nonaffine_words/_index|..]]

[[research/g0_cycles/nonaffine_words/residue_transducer/arithmetic_limits|arithmetic_limits]]: Qualified local image and polynomial denominator restrictions, with exact counterexamples to stronger impossibility readings.

[[research/g0_cycles/nonaffine_words/residue_transducer/dual_clock|dual_clock]]: A tested reversed-clock convolution and its refined integer guard, with the joint target supplier still open.

[[research/g0_cycles/nonaffine_words/residue_transducer/evidence/_index|evidence/]]: Exact replay of residue and dual certificates, canonical parameters, primitive-rank failures and full signed-drift cells.

[[research/g0_cycles/nonaffine_words/residue_transducer/graph_failures|graph_failures]]: Exact one-lap, primitive-rank, monotonicity, contraction and signed-drift counterexamples for the integer residue graph.

***

The target is
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526, exclusion of nontrivial positive shortcut cycles]].
The results here are author-recorded at tier 0. The ordinary coverage
theorem remains open; neither a whole-target proof nor a strictly weaker
keystone is claimed.

## End-to-end argument

Fix a globally least hypothetical nontrivial positive ordinary cycle
under the original lexicographic rank (primitive odd period K, odd
maximum M). Use its primitive word w, total A and prefixes S. Its
literal fixed-point equation is D X_0=C_w, where D=2^A-3^K>0 and
C_w=sum_j 3^(K-1-j)2^S_j. Ordinary closure is D dividing C_w.
Multiplying its unit edges gives A<2K. No even-even, coprime-count or
extra near-convergent assumption is made; in particular A-K log2(3)<1
has not been derived.

1. **Proved conditional construction.** Normalize source heights by
   h_j=K S_j-Aj, P_j=2^floor((h_j-min h)/K), Q_j=P_j X_j and
   a_j=2^e_j P_j/P_(j+1). Search cyclic integer defects r_j congruent
   to p Q_j modulo q=2^s. Emit
   P'_j=(p P_j+3r_j-a_j r_(j+1))/q and require it to be a positive
   integer power of two. The target clock a_j P'_(j+1)/P'_j must be
   2^f_j with f_j>=1. Positivity is imposed on
   Y_j=(p Q_j-r_j)/(q P'_j). The graph includes the closing state and
   closing clock edge; it takes no target word as input.
2. **Proved integrality consumer.**
   [[theory/g0_cycles/L2791_integer_residue_transport/_index|L2791 proves every literal edge, the admitted inverse and full denominator cancellation]].
   The whole ordinary source puts Y in the intersection of dyadic
   rationals and odd-conductor rationals, hence in the integers. The
   target is nontrivial because its counts are (K,A) with A<2K.
3. **Proved parameter completeness.**
   [[theory/g0_cycles/L2792_canonical_residue_parameters/_index|L2792 shows p=1,q=2 suffice for every available ordinary same-count target]].
   It bounds target heights by 2^(A-K) and gives a finite defect radius
   using a rank-complete target bound U. Proper primitive roots may have
   larger maxima and must be included. Larger p,q do not enlarge the
   unbounded ordinary output set of this construction.
4. **[GAP 1: uniform source coverage.]** Prove that every such least
   ordinary source has a positive accepted target of smaller original
   rank, or derive an ordinary-specific exclusion when no such target
   exists. This is unknown. Finite completeness tells how to decide a
   fixed finite input; it does not force a successful output for all
   hypothetical source words.
5. **Conditional conclusion.** A target with smaller actual primitive
   period, or equal period and smaller maximum, contradicts leastness.
   Uniform step 4 would prove L526. L526 in turn makes the proposed
   least-source domain empty; the complete supplier is equivalent in
   that vacuous sense, not an independently confirmed weaker statement.

**Changed-count coupling.** This same-clock constructor keeps presented
(K,A), but the [[theory/g0_cycles/L2798_changed_count_quotient_images/_index|cyclic-subsequence quotient constructor]]
changes actual counts with full literal forcing, conductor cancellation and
an admitted inverse. Its [[research/g0_cycles/nonaffine_words/quotient_images/_index|uniform ordinary nontrivial-output supplier]]
is open. Thus the missing input is coverage, not the absence of a conditional
changed-count coupling. The
[[theory/g0_cycles/L2797_polynomial_denominator_bound/_index|cross-count denominator bounds]]
do not prohibit either construction.

## Exact constructions

The [[research/g0_cycles/nonaffine_words/residue_transducer/evidence/_index|evidence retains all words, phase values, defects and clock powers]].
The table describes the source-only search inputs, using unit rational
normalizations for the long multiplier-three controls.

| Source | p,q,B | Target consequence |
| --- | --- | --- |
| 5x+1 word (1,1,5) | 1,2,3 | (3,1,3), same primitive period 3, maximum 83 to 43 |
| Binary (1,1,2,2,1,2,2,2) | 7,8,63 | denominator 1631 to 233; maximum 29887/1631 to 4201/233 |
| (1^12,2,3,7) | 1,2,127 | same primitive period 15 and denominator 2428309; maximum falls |
| Forcing-five high normalization | 1,2,483 | primitive period 17 mate, maximum 3397/5 to 2773/5 |
| (1^12,2,3,7) | 186793,131072,67108864 | denominator 2428309=13*186793 to 13, maximum 1853/13 |
| Previous output | 1,2,31 | actual primitive period 15 to 5, maximum 557/13 |

The last two rows form a literal rank-decreasing chain, not just a
word-count projection. The first cancels 186793 fully; the second
keeps denominator thirteen. With p=1 no residue radius can cancel a
nontrivial denominator. The forcing-five row at p=1,q=2 has no accepted
strict-maximum walk at B=482 and has one at B=483. That radius was
located using the known mate and then tested by the source-only graph;
no uniform small-radius principle follows. Scaling source, target and
defects by five rechecks the actual integer 3x+5 control.

The large cancellation box is finite and relatively sparse because
each r is fixed modulo q; there are at most 1025 choices per phase.
Canonical normalization is not necessarily cheaper: the same long
target has canonical p=3549067,q=2 and maximum defect 3344534456.
For an ordinary source there is no rational denominator to cancel;
this success alone supplies no ordinary existence theorem.

## Failed nearest rounding and the repair it requires

The proposal V_j in {floor(Q_j/2),ceil(Q_j/2)} fails on every
nontrivial ordinary unit source in this gauge. If P is nonconstant,
choose a cyclic edge P_j>1 to P_(j+1)=1. Then r_j=0 and
r_(j+1)=+1 or -1, giving

\[
 P'_j=P_j(1-2^{e_j}r_{j+1})/2.
\]

One sign makes this negative; the other introduces an odd factor
1+2^e_j>1. If all P_j=1, then the clock entries are two and four,
both present since K<A<2K. The residues are +/-1. A transition -1
to +1 is negative, so cyclic positivity forces one constant sign.
The +1 choice is zero at clock four; the -1 choice is zero at clock
two. Larger signed defects are therefore essential to this repair.
The accepted witnesses above test that repair, rather than assuming
nearest rounding was harmless.

## Where the next argument must add information

[[theory/g0_cycles/L2793_lowbit_mechanical_clock/_index|L2793 reduces integral closed walks to deterministic low-bit transitions on a mechanical clock]].
The apparent emitted-power branching vanishes on an integer target.
The clock depends only on (K,A), and the known source is one of its
periodic orbits. An arbitrary graph cycle, a monotone-return argument,
and shortening the displayed clock all fail at the exact points in
[[research/g0_cycles/nonaffine_words/residue_transducer/graph_failures|the graph and order counterexamples]].

[[theory/g0_cycles/L2794_exact_branch_drift/_index|L2794 leaves the exact signed branch condition J=D t, t>=0]].
This is the most concrete remaining arithmetic input. Its first tests
tolerate positive and negative drifts, order reversal and nonzero
conductor multiples. A continuation must use full ordinary divisibility
or derive a new literal target from it. Repeating a finite census or
searching larger p,q,B leaves the existence gap unchanged.

The [[research/g0_cycles/nonaffine_words/residue_transducer/dual_clock|reversed-clock convolution is a second tested certificate language]].
It supplies another conditional integer guard but no uniform supplier.
Both routes remain available; neither is ended by the other's failures.
