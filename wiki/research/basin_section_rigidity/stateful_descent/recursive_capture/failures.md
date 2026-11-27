---
name: research/basin_section_rigidity/stateful_descent/recursive_capture/failures
desc: "Precise failures of packet closure, coarse avoided-set invariants and false outer ranks."
tags: []
sources: []
created: 2026-10-28T01:47:14Z
updated: 2026-10-28T01:47:14Z
---

# research/basin_section_rigidity/stateful_descent/recursive_capture/failures

***

[[theory/models_computation/recursive_capture/L5847_isometric_packet_closure/_index|Unbounded isometric p suffixes]] invalidate rational-limit
closure for general guarded packet productions. Restricting every
unbounded suffix to genuine 3-adic contractions removes that example
only when the outside suffix is fixed; it excludes a natural part of
the complete grammar. Omitted points for one supplier are not claimed
to avoid all suppliers.

[[theory/models_computation/recursive_capture/L5851_relative_guard_mass/_index|The retracing family]] keeps guard mass1/9 despite growing
forward slope. A reduced-language bound must retain compatibility with
the actual affine offset; an all-word pressure sum loses a factor3^a_f.

Three sufficient conditions proposed for mixed avoidance are false.
All words below are chronological, have no p, and are literal on the
given binary cylinder. Their inverse words have all ternary guards.

| Forward word f | Inverse G | Endpoint G f(n) | Literal n cylinder |
| --- | --- | --- | --- |
| oouuouuoououououuuuoooouuuuu | PVPUVVPVVPVUUVVVVVVVVVVV | (6561n+11517)/8192 | 9422747398691 mod 2^44 |
| ouooouououououuuuououou | PVVPUPVUUVVVVVVVVVVVV | (243n+233)/256 | 9824548685 mod 2^35 |
| o^3(ou)^5 u^3(ou)^3 | P V^2 P U P V U^2 V^13 | (27n+11)/32 | 4505099983 mod 2^33 |

The first has every prefix slope at least one. The second also has
every prefix's companion at -3 at most -3. The third also has #o>=#u
at every prefix. [[theory/models_computation/recursive_capture/L5849_dyck_packet_capture/_index|The all-a family]] extends the strongest
counterexample to an arbitrary packet count. None of these failures
rules out the narrower syntax with no adjacent u's.

For the first two words, the complete fixed-count decoder finds no
paying reduced head returning their final negative companion to -3.
For the first word the centered offset is 8205/4096, with v3=1,
so it supplies no extra UV pair after arbitrarily long preceding
packets. Its fixed head pays after one preceding packet but has slope
greater than one after two. The self-repetition binary guards disagree.
These failures call for variable words or different center changes.

[[theory/models_computation/recursive_capture/L5850_single_run_query_limits/_index|The exact head-query limit]] cannot be used as a global
capture-height bound: the component of 13 through height196 contains no
smaller integer. Greedy normalization retraces3->5->3, just as inverse
U followed by u retraces3->4->3. Keeping the original and advancing
its actual spine repairs the examples without supplying an outer rank.

The Dyck capture with a=5 also fails after the literal oouu stem from
173237305507 to 219253464783: its endpoint184995110911 is larger than
the earlier original. The a>=6 extension in L5849 repairs this exact
comparison. A decrease from a larger checkpoint is never substituted
for a decrease from the registered original.
