---
name: research/g0_cycles/nonaffine_words/rotation_eliminants/evidence
desc: "Exact arithmetic replay of block transfers, controls and balanced Euclidean admission certificates."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T21:34:55Z
---

# research/g0_cycles/nonaffine_words/rotation_eliminants/evidence

[[research/g0_cycles/nonaffine_words/rotation_eliminants/_index|..]]

[[research/g0_cycles/nonaffine_words/rotation_eliminants/evidence/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/rotation_eliminants/evidence/main.py`.
The run uses the repository Python environment and standard-library exact
integer arithmetic. It takes about half a minute and writes disposable
JSON only under ignored `output/`. No assertion can disappear under -O;
the shared Checker reports each leg and propagates a failed obligation.

The default command checks all nine legs: 5480 arbitrary block identities
and Christoffel transfers (3843 coprime total counts, 1637 noncoprime),
134548 mechanical words plus 4000 sampled theta trials with their stated
filter, 1766 eligible height-moment identities, 2001 positive-H lists in
each of two deterministic orders, 5000 commutator tests and literal
native controls, 5432 interval transfers and 2716 complementary pairs,
four weighted source constructions, two unbalanced counterexamples with
their repairs, and 1698 balanced clock certificates. The literal control
set includes 3x-1 through 5 and 17, 5x+1 through 13 and 17, negative
unit cycles, the p=186793 source and the forcing-6005 word.

The exact source words and bounded parameter domains are defined in the
local helper modules. No private file, network source or cached output
is an input. The long-period balanced case is (s,p)=(35,197), giving
half counts (3578,5671). The three-interval refutation is (s,p,c)=(3,7,2).
The exact inequality bases and induction ratios are checked as integers.

The executable does not certify the external logarithmic theorem,
replay the separately retained ordinary source floor, or prove the
universal estimates by enumeration. Those logical bridges are written
in the claim proofs. The [[research/g0_cycles/nonaffine_words/rotation_eliminants/_index|owner]]
keeps unrestricted source coverage open.
