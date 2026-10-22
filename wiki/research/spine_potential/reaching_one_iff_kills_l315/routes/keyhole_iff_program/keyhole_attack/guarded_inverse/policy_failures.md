---
name: research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/guarded_inverse/policy_failures
desc: |
  Exact failures of irreversible least-branch choice and a forward-height
  cap, plus complete absence certificates for the three initial controls.
  The failures are local policy failures, not counterexamples to H1.
tags: []
sources: []
created: 2026-10-20T18:50:24Z
updated: 2026-10-20T18:50:24Z
---

# research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/guarded_inverse/policy_failures

## Least-child choice loses a successful branch

The first policy in the
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/guarded_inverse/_index|inverse sketch]]
chooses the least admissible exponent at each positive odd ternary
unit. The justification under test was that the smaller immediate
height could stand in for comparison of the future inverse branches.

[[theory/g1_tower/L831_greedy_inverse_trap/_index|L831 supplies an exact failure, including the entire future of the greedy branch]].
At \(n=5871\), \(E=23485\), the greedy path begins
\[
23485\longmapsto31313\longmapsto20875.
\]
No positive integer below \(5871\) ever reaches \(20875\).
This is certified by checking every possible smaller seed through
its complete terminating trajectory. Hence no later inverse depth can
rescue this chosen branch.

The other admissible exponent at \(31313\) is \(3\), giving
\(83501\). Continuing with
\[
(2,3,1,1,2,1,1,2,1,1,1,1)
\]
from \(E\) gives the smaller positive ternary unit \(5791\).
Its full ordered carry is \(651089\), its total exponent is \(17\),
and its inverse odd depth is \(12>v_3(5871)=1\).

**Post-mortem.** Pointwise height order is not preserved by later
integrality guards. Committing to the smaller child can enter an entire
inverse subtree with no useful leaf, even when another child has one.
The replacement must retain alternatives or justify their elimination
using their actual future residue and height data. Enlarging lookahead
after an irreversible wrong turn does not recover the discarded subtree.
This example does not disprove that greedy failure on an H1 orbit would
force a low-pd exit; that separate implication remains unproved.

## The actual forward envelope is too small

A replacement keeps all branches but tries to fund their excursion by
the real heights already observed on the endpoint's forward trajectory.
The proposed pointwise certificate would find an available smaller
predecessor without exceeding that entire forward envelope.

The same control rejects it. The maximum over the entire future of
\(23485\) is \(75248\), whereas the least possible peak on any
path from any positive \(m<5871\) to \(23485\) is \(125252\).
L831 proves the lower bound by a complete six-state closure below
\(125252\), with all exponent representatives allowed and with terminal
multiples of three included. There is no inverse-depth cutoff.

**Post-mortem.** A useful incoming branch can make its largest excursion
before it joins the endpoint. The future after the join carries no record
of that excursion. Even the entire forward height envelope therefore
cannot serve as this universal bound. On a hypothetical H1 orbit the
forward heights are unbounded, so expanding the cap remains a possible
enumeration method. It supplies no theorem that a smaller predecessor
exists. An additional law relating persistent search failure to recurrent
bounded pd depth is still required.

## The original controls have no smaller predecessor of this endpoint

The
[[research/spine_potential/reaching_one_iff_kills_l315/routes/keyhole_iff_program/keyhole_attack/guarded_inverse/evidence/_index|complete finite evidence]]
checks the following stronger statements:

| \(n\) | \(E=4n+1\) | Positive predecessors \(m<n\) |
| --- | --- | --- |
| 7 | 29 | none |
| 25839 | 103357 | none |
| 492783 | 1971133 | none |

For each row, every one of the finitely many possible \(m\)'s is
checked to reach 1 without visiting \(E\); its later two-cycle also
avoids \(E\). This proves absence for inverse words of every length.
It is stronger than, and does not rely on, a finite inverse search miss.

The controls' full terminating words certify their pd comparisons.
In particular \(25839\) and \(492783\) have initial depth four
and the selected pd return at time five of depth seven.
The known smaller merger for \(492783\) through \(2n+1\) does
not give a smaller predecessor of \(4n+1\).

**Post-mortem.** These endpoint choices have no useful inverse leaf
at all on the three controls. Altering branch choice cannot change that
fact. Their terminating futures fail H1, so the obstruction rejects
local sufficiency from the displayed initial pd information, not
the commissioned whole-H1 implication. They should remain tests of any
claimed universal local bound, not be treated as objections to every
adaptive construction.

The mathematical claims and computations are author-recorded by Plasma AI.
The whole-H1 availability gap has not been closed.
