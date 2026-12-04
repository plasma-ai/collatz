---
name: research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_quotients/selection/joint_corrections/quotient_seeds
title: "Ordinary half-quotient seeds and faithful recovery"
desc: "Complete deterministic basins defeat two greedy policies and their unrestricted scheduling repair."
tags: []
sources: []
created: 2026-10-29T19:30:00Z
updated: 2026-10-29T19:30:00Z
---

# Ordinary half-quotient seeds and faithful recovery

***

One source-dependent seed choice uses each actual integer phase x_i and
both signs in

    y_i=(x_i +/- d*(x_i mod 2))/2.

No division by the offset occurs. From state (i,y), a retained edge
consumes the next source bit if it agrees with y's parity. An inserted
J or K edge consumes two output steps ending with a one, leaving i
unchanged. All positive labels must lie below the source maximum and
avoid the terminal cycle. Testing both retained-first and insertion-first
policies gives no accepted source-advancing cycle for the declared native
sources.

This failure is not left as a scheduler objection. Once y is fixed, its
literal orbit under the native map is deterministic. At d=13 the complete
seed set is

    135,148,180,193,209,222,240,253,283,320,333,373,493.

The source phases 283,373,493 reach the source cap 986. Every other
seed reaches {1,8,4,2}, with excess -2. At d=235 the seed set is

    329,564,611,846,893,1034,1269,1786.

The seed 846 reaches {188,94,47}, with excess -1; 1269 exits at 4841;
the other seeds reach source cap 3572. Every closed J/K insertion walk
advancing a source of positive excess E has excess nE+2a>0, so none can
end on those negative-excess cycles. This excludes arbitrary scheduling
for these complete seed sets, not only the two greedy choices.

The same literal checks include the high and least offset-233 sources,
the terminal unit cycle, and all four native comparison cycles. A generic
native seed rule is thereby refuted on the required fixtures. There is
no nonterminal ordinary unit source counterexample here. Faithful recovery
at unit offset, with all heights and terminal cases accounted for, remains
unproved. The separate [neutral-tail example](neutral_insertions.md) shows
why a successful native periodic tail would still owe unit transmission.
