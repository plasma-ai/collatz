---
name: research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/sat_rewriting_interface
desc: |
  Positive-integer rewriting interface for bounded-depth SAT. Depth two
  is the held source's open 7-mod-8 case. Finite prefix-residue labels
  preserve actual execution and propose a context-sensitive certificate
  search; no termination certificate or all-depth exclusion is supplied.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-10-21T05:17:07Z
updated: 2026-10-21T05:17:07Z
---

# research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/sat_rewriting_interface

***

## Target and exact residue interface

The target is every finite depth ceiling in the SAT branch of the
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/_index|global
CARRY sketch]], including zero and positive lower exponential growth.
The proposed instrument operates on finite representations of actual
positive integers. It supplies no SAT exclusion yet.

For an odd positive integer x and an integer B>=1,

\[
 v_2(x+1)\le B
 \quad\Longleftrightarrow\quad
 x\not\equiv-1\pmod {2^{B+1}}.                    \tag{1}
\]

Thus B=2 is exactly avoidance of odd residue 7 modulo 8. The
shortcut map T and the unshortcut map C have the same odd values.
[[../library/yolcu_aaronson_heule_2021_automated_collatz/_index|Yolcu,
Aaronson and Heule's held arXiv-v3 paper]], Section 4.5,
Conjecture 4.13, asks whether every nonconvergent C trajectory
encounters that residue. It is an open conjecture in that version,
not a premise. A proof of that conjecture would exclude a divergent
depth-two orbit; the converse implication is not justified, since the
conjecture also excludes nontrivial cycles avoiding that residue.
The all-B extension is a further obligation.

The depth-one calibration has an elementary positive-integer proof.
An odd x with depth at most one is 1 modulo 4. Its next odd value
is at most (3x+1)/4, which is strictly below x when x>1.
Iteration therefore reaches 1. A rewriting interpretation can be
tested against this known case before attacking depth two.

## A finite annotation that retains actual integers

Use the mixed binary--ternary alphabet in the source's Section 3.2.
Write its binary digits as f,t and its ternary digits as 0,1,2.
They act, reading from left to right, by

\[
 f(q)=2q,\quad t(q)=2q+1,\qquad i(q)=3q+i\ (i=0,1,2).
                                                               \tag{2}
\]

A left boundary starts at the exact integer 1; a right boundary
ends the representation. Every finite word between these boundaries
therefore represents a positive integer. The empty word represents 1
and has no dynamic rule. The source's six binary--ternary exchange
rules preserve the affine function (2). Its three left-boundary
rules are 0 to t, 1 to ff, and 2 to ft, each at that boundary.
The dynamic rules at the right boundary are f to the empty word
and t to 2; these perform the two branches of T.

Fix M=2^(B+1). Replace each digit a by a pair (q,a), where
q in Z/MZ is the residue of the prefix value immediately before
that digit. A valid labeled word starts at q=1 and its next label
is a(q) modulo M. The alphabet has 5M digit symbols and the two
boundaries; it has no absolute-position or growing-value label.

Each exchange rule is copied for every incoming residue q, with
the internal labels calculated from (2). Since its two sides are
the same affine function, the outgoing residue agrees and every
following label stays valid. The boundary rules are copied with
incoming residue 1. For a dynamic last digit, retain the even
rule at every q, and retain the odd rule only if

\[
 2q+1\not\equiv-1\pmod M.                         \tag{3}
\]

The last digit is deleted or changed to a ternary digit with the
same incoming label q. There is no following digit whose label
would need repair. Thus all these rules are local on the labeled
alphabet: two-digit exchange, one-digit boundary conversion,
or one-digit dynamic conversion. The right boundary is included
in each dynamic rule, and the left boundary in each left rule.

**Simulation argument.** Forgetting labels sends every labeled
rewrite to an original rewrite and preserves positivity. Conversely,
an original rewrite on a valid finite representation has a unique
labeled lift, except that the odd step at the forbidden residue is
disabled by (3). An infinite positive T orbit avoiding that residue
can be represented by an infinite labeled rewrite sequence. To see
that a next dynamic step is always available, move the rightmost binary digit
past all ternary digits to its right by exchange rules; if there is
no binary digit, convert the first ternary digit at the left boundary
and then move one of its resulting binary digits to the right.
This uses finitely many rules and leaves the represented integer
unchanged. A nontrivial orbit never reaches the empty word.

Consequently termination on the language of valid positive labeled
words would prove that every positive orbit avoiding the forbidden
residue reaches 1. This is a proved simulation implication at author
standing, not a termination proof. The finite residue labels do not
by themselves imply that a path in the residue graph has an integer
realizer. It is the finite word and fixed left boundary that retain
that realizer at every step.

## The proposed certificate and its first discrimination

The candidate is a matrix or other well-founded interpretation that
depends on the residue labels and is required only on valid positive
representations. Its inequalities must be sound under every allowed
context, or a separate theorem must justify any restriction of those
contexts. Termination on arbitrary syntactically labeled strings is
a stronger sufficient condition; a cycle in an invalid labeled
string need not refute the desired restricted termination statement.

Before a large search, the first tests are:

1. Reproduce a depth-one certificate or its exact interpretation
   inequalities, with the positive left boundary and the halt at 1.
2. For B=2, generate the finite labeled rules directly from (2)--(3)
   and check their projection and label preservation. Name the
   interpretation parameters and the exact rules made strict.
3. Preserve the sign controls: the shortcut 3x-1 map has the positive
   word-110 cycle 5,7,10, while the shortcut 3x+1 map has the negative
   cycle -5,-7,-10. Under sign conjugacy the former uses the depth
   v_2(x-1), which is at most two at its odd values. A purported
   certificate that also applies to that substituted dynamics and
   depth predicate must fail. The negative cycle is not a valid
   representation with the positive boundary (2). Using v_2(x+1)
   unchanged on the positive 3x-1 cycle would instead give depth
   three at 7 and would not be a depth-two counterexample.

A four-dimensional depth-one interpretation is a possible calibration
choice, not a statement that the source printed such a certificate
for this residue restriction. The construction is different from a
uniform interpretation assigning one matrix to each unlabeled digit.
Whether the extra labels actually permit a certificate is open. This
is a specified next search space, not a claim of literature-wide novelty.

## What the held searches establish

Section 4.5 proves visits to residues 2,3,4,6 modulo 8 and explicitly
leaves 0,1,5,7 open. Its displayed system for avoiding 7 removes the
dynamic rule for the binary suffix ttt. The labeled construction
above implements the same numerical guard by prefix state, with a
different finite alphabet on which an interpretation may depend.

The source reports searches through dimension seven and at most
eight coefficient values in Section 4.3 for eleven subsystems obtained
by deleting one rule from its original eleven-rule system. Those
parameters are not reported there as a complete failed search space
for the 7-mod-8 conjecture. Table 2's successful residue examples
likewise do not specify that conjecture's exhausted parameter range.
They cannot be cited as a no-go theorem for this labeled system.
Conversely, a repeat of the same unlabeled parameter space needs a
specific reason to expect a different mathematical result.

The source's Section 3.2 definitions, rule construction and Lemma 3.15,
Section 2.3 natural/arctic interpretation definitions, Section 4.3
parameter discussion and Table 1, Section 4.5 including Proposition
4.15's proof, and Section 4.6 were read in the held transcription.
The primary v3 page 34 was inspected for the residue rules and open
conjectures. No external solver certificate was reconstructed; the
published computational claims retain their source standing. The
source links its implementation and omitted proofs, but their contents
are not consumed here. A certificate search must inspect the precise
interpretation and certificate format it chooses before relying on it.

## Remaining implication

For each B, termination of the corresponding valid labeled language
would exclude a bounded-depth divergent positive orbit, hence the
SAT part of CARRY. B=1 is settled by descent; B=2 and the all-B
certificate family are open. A successful finite B is a milestone,
and no induction in B follows from adding more residue labels.
This termination demand is stronger than divergence exclusion;
failure to prove it would leave a Div-specific argument available.
Neither the source's residue graph nor the
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/bounded_depth_sat/actual_configuration|scalar
Kummer and future-floor interfaces]] supplies the missing ranking.
The moving-threshold, positional-recurrence and DRS obligations remain
open unless this different positive-integer mechanism bypasses them.
