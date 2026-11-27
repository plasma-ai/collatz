---
name: theory/g0_cycles/L9070_complete_type_chart_classification
desc: "Two complete current-type graph models admit only source cuts without an extra modulo-five condition."
tags: []
sources: []
id: L9070
statement: |
  In the complete directed current-type graph with source types
        (12,112,122), edge i->j consuming type i, allow positive affine
        charts in Z[1/6], literal positive-exponent target words including
        empty words, and preservation of K,A separately on every closed
        walk. Exactly108 dictionaries occur; all are changes of source cut.
        For source types (112,112222,1122), allowing arbitrary rational
        positive-slope charts gives1308 dictionaries:412 smooth dictionaries
        are changes of source cut; the other896 have only an additional
        denominator prime5, and phi_i(x) lies in Z[1/6] for integral x
        exactly when x=1 mod5 at every state. Of these896,552 have a
        nonbinary edge. Neither classification concerns other graph topologies
        or source-conditioned charts.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T03:02:47Z
---

# theory/g0_cycles/L9070_complete_type_chart_classification

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L9070_complete_type_chart_classification/_proof|_proof]]: Two complete current-type graph models admit only source cuts without an extra modulo-five condition.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md)
contains the argument at this standing. Exact computations are author evidence,
not independent verification or a proof of the arbitrary ordinary-source supplier.

**Conventions and scope.** An exponent word has positive integer entries. Its affine map is F_w(x)=(3^K x+N)/2^A and D=2^A-3^K. Positive ordinary closure means D>0 and D divides N. Powers repeat whole words.

**Significance.** [[research/g0_cycles/recursive_denominator_targets/complete_source_carries/_index|The complete-source sketch]] explains
how this restricted result or obstruction bears on least-source descent and
which ordinary hypotheses remain unproved.

**How to verify.** Read the argument and run the full command in the
[[research/g0_cycles/recursive_denominator_targets/complete_source_carries/evidence/_index|shared exact evidence account]]. It states the
finite domains, required inputs and limits of the computation.

## Roadmap

The stated result is complete at author standing.
The [[research/g0_cycles/recursive_denominator_targets/complete_source_carries/_index|remaining binary and nonbinary ordinary selection gaps]]
are separate open questions.
