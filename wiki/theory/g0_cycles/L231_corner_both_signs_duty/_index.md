---
name: theory/g0_cycles/L231_corner_both_signs_duty
desc: |
  L231 (composite C2, both-signs block duty): at the corner cell
  (q', p'), any hypothetical cycle word with m >= 2 blocks has block
  forms of BOTH signs -- all-upper squeezes every block's odd count to
  l_b >= q_43 (best approximation), overflowing the odd budget;
  all-lower contradicts Lambda(q') > 0. Unconditional given pinned CF
  facts only: no floor, ceiling, ladder, or width input. Proved; map:
  shortcut C.
tags: []
sources: []
id: L231
statement: |
  Composite C2 (both-signs block duty at the corner). Map convention:
  the shortcut map C(n) = n/2 (n even), (3n+1)/2 (n odd). Let a
  hypothetical cycle at the corner cell (K, A) = (q', p') =
  (205632218873398596256, 325919355854421968365) have m >= 2 local
  minima, with min-to-min block forms Lambda_b = c_b ln2 - l_b ln3
  (block b: l_b odd steps, c_b total steps; Sum l_b = K, Sum c_b = A,
  Sum Lambda_b = Lambda(q')). Then the blocks carry BOTH signs: some
  block has 2^{c_b} > 3^{l_b} and some has 2^{c_b} < 3^{l_b}.
  All-upper forces every l_b >= q_43 by the best-approximation
  squeeze (0 < c_b - l_b delta <= eps_43 = 1.28410754e-22 while every
  l with 1 <= l < q_43 has ||l delta|| >= eps_42 = 4.78315665e-21 >
  1/(q_42 + q_43) > eps_43), contradicting Sum l_b = K at m >= 2;
  all-lower contradicts Lambda(q') > 0. Unconditional given pinned CF
  facts ONLY (the certified convergent chain q_42, q_43, q_44 and the
  eps chain): no floor, ceiling, ladder, or width input.
  [map: shortcut C]
status: proved
tier: 0
depends_on: []
created: 2026-07-23T17:30:00Z
updated: 2026-10-07T20:46:08Z
---

# theory/g0_cycles/L231_corner_both_signs_duty

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L231_corner_both_signs_duty/_proof|_proof]]: Proof of L231 (composite C2): at the corner cell any hypothetical
cycle word with m >= 2 blocks carries both signs -- all-upper
squeezes every block's odd count to l_b >= q_43 by the
best-approximation theorem (overflowing the odd budget at m >= 2),
all-lower contradicts Lambda(q') > 0. Pinned CF facts only.

[[theory/g0_cycles/L231_corner_both_signs_duty/evidence/_index|evidence/]]: Machine evidence for L231: the pinned CF facts the proof consumes,
certified -- the convergent chain against the pinned constants
(q_42, q_43, q_44), the squeeze chain eps_42 = 4.78315665e-21 >
1/(q_42 + q_43) = 2.99785e-21 > eps_43 = 1.28410754e-22, the
consistency window 1/eps_43 = 7.7875e21 in (q_42 + q_43,
q_43 + q_44), and Lambda(q') > 0.

***

**Significance.** L231 is the corpus's first sign-plus-word-consuming
exclusion made unconditional at the corner: it constrains the WORD of
any hypothetical corner cycle (its block composition must mix signs)
using nothing but pinned continued-fraction facts. Where the rest of
the m = 92 package consumes the verified floor, the printed ceiling,
the ladder stall, and the width test
([[theory/g0_cycles/L229_w92_window/_index|L229]] and its inputs), this
composite consumes none of them -- at the fixed cell (q', p') the
margin Lambda(q') is an exactly computed number, and the duty follows
from the CF chain alone. It is the first pin of the sharpened residue
target (M92+) recorded on L229's
[[research/g0_cycles/w92_window_l229/doors/m92_residue/_index|m92_residue]]
door, and the block-level constraint the
[[research/g0_cycles/w92_window_l229/doors/zero_bin_automaton/_index|zero_bin_automaton]]
door composes with.

**What it does and does not do.** The duty is a statement-sharpening,
not a count reduction: all-upper words at the corner were
self-contradictory to begin with, so no otherwise-realizable word is
removed. Its value is in what any closing argument must now respect --
and in its sign consumption: the sign anchor Delta = 2^A - 3^K > 0
enters only as the certified fact Lambda(q') > 0 at the fixed cell,
not as an assumption about the cycle, and the mirrored duty
on the 3n-1 twin is realized by the twin's existing cycles rather than
contradicted. An argument that ignored the sign of Delta could not
prove this statement.

**How to verify.** Re-derive the proof from [_proof.md](_proof.md): the
block decomposition, the best-approximation squeeze (all-upper forces
every l_b >= q_43, overflowing Sum l_b = K = q_43 at m >= 2), and the
all-lower contradiction with Lambda(q') > 0. Then run the machine leg:
`python3 evidence/main.py` (~0.2 s, BITS = 500; `--bits 700` for the
stability rerun). The evidence certifies exactly the pinned CF facts
the proof consumes: the convergent chain against the pinned constants,
the squeeze chain eps_42 > 1/(q_42 + q_43) > eps_43 with all three
prints, the consistency window 1/eps_43 = 7.7875e21 in
(q_42 + q_43, q_43 + q_44), and Lambda(q') > 0.

**Standing.** Proved; the proof is [_proof.md](_proof.md) and the
machine leg is green at both precisions. `depends_on` is empty by
design: the claim consumes no other claim -- the pinned CF facts are
restated and certified locally, deliberately narrower than the window
machinery's dependency set. C2 the corpus pin (the verified floor) is
NOT consumed here; the label "composite C2" is the historical name of
this corollary, distinct from that pin. Author-recorded (tier 0): no
independent verification record (paths, date, scope, verdict) is retained
under `evidence/verify/`; the standing rests on the proof and evidence
named here. On 2026-10-07 the proof's parenthetical sketch of the classical
best-approximation theorem (section "Best approximation") was corrected from
"coordinates ... of opposite-sign contributions unless l is q_k itself" to the
standard argument: the coordinates have opposite signs, so their contributions
have the same sign, and b = 0 covers every multiple of q_k; the theorem as cited
and the step it supports are unchanged.

**Area frame.** [[theory/g0_cycles/_index|The g0_cycles chapter frames this
claim as the first of the two corner corollaries sharpening the W92*
crown unconditionally at the cell: any corner cycle's min-to-min
blocks must carry both signs]].

## Roadmap

The mathematics is closed; an unconditional duty at the fixed corner
cell, consumed by the (M92+) target rather than extended here. The open
item is the independent verification record.

- [x] Proved from pinned CF facts only (no floor, ceiling, ladder, or
  width input; `depends_on` empty by design).
- [ ] Tier 1: an independent fresh-context refutation review under the
  verification contract, with its report (subject paths, date,
  verdict) and a distinct grader's grade retained under
  `evidence/verify/`.
- [x] Evidence green at both precisions: exactly the pinned CF facts
  the proof consumes, certified.
