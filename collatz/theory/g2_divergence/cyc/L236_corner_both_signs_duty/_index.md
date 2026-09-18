---
name: theory/g2_divergence/cyc/L236_corner_both_signs_duty
desc: |
  L236 (corner both-signs duty): every cyclic composition with
  m >= 2 blocks summing to the m = 92 wedge-corner exponent pair
  (K, A) = (q_43, p_43) has block forms of BOTH signs
  (eps43 < 1/(q_42 + q_43), margin 23.35x, via Theorem BA).
  Unconditional at the cell: certified CF arithmetic only -- no
  floor, no ceiling, no window. The m >= 2 fence is load-bearing
  and sharp (the 3n-1 twin realizes single-block all-lower words at
  the mirror corner cells). Proved; map: shortcut C.
tags: []
sources: []
id: L236
statement: |
  Map convention: shortcut map C(n) = (3n+1)/2 for odd n, n/2 for
  even n; delta = log2 3 with convergents p_n/q_n; the m = 92
  wedge-corner exponent pair is (K, A) = (q_43, p_43) with
  q_43 = 205632218873398596256 and p_43 = 325919355854421968365.
  Claim (both-signs block duty at the corner cell, unconditional):
  let m >= 2 and let (k_b, l_b)_{b=1..m} be any cyclic composition
  in integers k_b >= 1, l_b >= 0 with Sum_b k_b = q_43 and
  Sum_b (k_b + l_b) = p_43. Then the block forms
  Lambda_b := (k_b + l_b) ln 2 - k_b ln 3 take BOTH signs: some
  Lambda_b > 0 and some Lambda_b < 0, and none is zero. In
  particular every hypothetical 92-cycle word at the corner cell
  contains min-to-min blocks of both signs -- some block with
  2^{k_b + l_b} > 3^{k_b} and some with 2^{k_b + l_b} < 3^{k_b}.
  The claim is a statement about integer compositions of the fixed
  exponent pair: it consumes no verified floor, no band ceiling, no
  window, and no cycle estimates -- only certified continued-
  fraction arithmetic at the cell (eps43 = p_43 - q_43 delta in
  [1.28410754226e-22, 1.28410754227e-22], compared against
  1/(q_42 + q_43) with margin ratio ~ 23.35). [map: shortcut C]
status: proved
tier: 0
depends_on:
  - L235
created: 2026-07-23T22:40:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/cyc/L236_corner_both_signs_duty

[[theory/g2_divergence/cyc/_index|..]]

[[theory/g2_divergence/cyc/L236_corner_both_signs_duty/_proof|_proof]]: Three-step proof of the both-signs duty at the corner cell
(q_43, p_43): the positive total needs a positive term; no block
form is zero; and all-upper fails because Theorem BA and the
pair-sum bound force every all-upper block to k_b >= q_43, which
m >= 2 blocks summing to q_43 cannot afford. All numerics
certified by evidence/main.py.

[[theory/g2_divergence/cyc/L236_corner_both_signs_duty/evidence/_index|evidence/]]: Machine evidence for L236: corner constants and eps43 brackets
from a fresh certified CF, the exact comparison chain with its
23.35x margin, the semiconvergent naming, the exhaustive toy-cell
both-signs battery (191 compositions), and the twin mirror-cell
walk.

***

**Significance.** At the m = 92 corner cell of the wedge -- the exponent
pair (K, A) = (q_43, p_43) where the cycle equation's linear form is
deepest -- the all-upper exclusion needs NO conditionality at all: this
claim upgrades
[[theory/g2_divergence/cyc/L235_theorem_ba_repaired_pin/_index|L235]]'s
parametric, floor-and-ceiling-conditional mechanism to an unconditional
duty at the single cell where it matters most. Every way of writing the
corner exponent pair as m >= 2 min-to-min blocks is forced to carry
blocks of both signs. Downstream, the both-signs clause of the m = 92
residue obstruction statement (M92+, a g0_cycles-side synthesis) rests
on exactly this claim's inputs; the corner-cell window figures live with
the wedge-hybrid material, which routes its conditionality ledger here
rather than duplicating the duty.

**Why unconditional.** The proof is
[[theory/g2_divergence/cyc/L235_theorem_ba_repaired_pin/_index|L235]]'s chain
specialized to the fixed cell, with both conditional inputs replaced by
exact computations:
the floor-derived per-block budget m/(X ln 2) becomes the exactly
computed number eps43 = p_43 - q_43 delta (the total Lambda IS a number
at the cell, not a bound), and the C7-ceiling contradiction becomes the
exact equation Sum_b k_b = q_43. What remains is certified
continued-fraction arithmetic: eps43 > 0 (index 43 is odd, the upper
side), and eps43 < 1/(q_42 + q_43) with margin ratio ~ 23.35, which
through Theorem BA forces every all-upper block to carry k_b >= q_43 --
impossible for m >= 2 blocks summing to q_43.

**Honesty: the m >= 2 fence is load-bearing and sharp.** At m = 1 the duty is
FALSE: the single block (k, l) = (q_43, p_43 - q_43) is all-upper (its form
equals eps43 ln 2 > 0). And on the 3n-1 twin the mirror corner cells are
REALIZED by single-block all-lower words: the twin's 1-cycle sits exactly at (K,
A) = (1, 1) = (q_0, p_0) and its 5-cycle at (2, 3) = (q_2, p_2), both m = 1,
both all-lower -- a mirrored duty stated at m >= 1 would be false. The twin's
17-class cycle at (7, 11) (certified NOT a convergent pair) has m = 2 blocks of
MIXED signs (-, +): consistent -- both-signs is what mixed looks like; nothing
realized is excluded. Statement-sharpening, not count reduction: all-upper
corner words were self-contradictory, so no otherwise-realizable word is
removed. The audit angle probing the fence placement and the l_b >= 0 domain is
recorded
[[research/g2_divergence/cyc/corner_both_signs_duty_l236/doors/attack_fence_sharpness/_index|dormant]]
with both prongs closed on this page. The claim says nothing at cells other than
(q_43, p_43); the parametric machinery for other cells is L235 and the firing
map of [[theory/g2_divergence/cyc/L237_exact_firing_map/_index|L237]] (the per-m floor
prices of the all-upper exclusion).

**How to verify.** [_proof.md](_proof.md) gives the three-step argument
(not all lower; no zero blocks; not all upper via Theorem BA and the
pair-sum bound, both proved on
[[theory/g2_divergence/cyc/L235_theorem_ba_repaired_pin/_proof|L235's _proof.md]]).
`evidence/main.py` certifies the corner constants q_42, q_43,
p_43 from a fresh continued-fraction certification, brackets eps43 and
Lambda(q_43) = eps43 ln 2 to the stated enclosures, certifies the
comparison chain eps43 < 1/(q_42 + q_43) < |q_42 delta - p_42| with the
margin ratio bracket [23.3, 23.4], verifies the semiconvergent naming
(1/eps43 < q_43 + q_44 = 7941964418702608664581, a semiconvergent, not
a convergent), runs an EXHAUSTIVE both-signs battery at the toy corner
cell (q_3, p_3) = (5, 8) -- where the same inequality eps3 <
1/(q_2 + q_3) holds and all 191 compositions with m >= 2 can be
enumerated -- and walks the twin's three cycles exactly (mirror corner
cells hit at m = 1, the 17-cycle's mixed signs).

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L236 as the cycle face's unconditional corner duty: at the one wedge
cell where the linear form is deepest, both block signs are forced by
continued-fraction arithmetic alone]].

**Standing.** Proved by the argument in [_proof.md](_proof.md). The
unconditional-at-the-cell character is the
content: this is the one place where the Diophantine corner analysis
consumes nothing but continued-fraction arithmetic.

Author-recorded (tier 0). This card describes a fresh-context refutation
review -- the statement matched to the row of record (corner pair,
both-signs-no-zeros duty, the eps43 hypothesis with its 23.35x margin,
the m >= 2 fence sharpness via the twin mirror cells, and the
a-fortiori-safe l_b >= 0 composition domain the record blessed), the
depends_on = [L235] reading verified with the old L221 mention correctly
classified as context; the three-step proof re-derived hostilely
(positive-term forcing via CF1(i), no-zero forms by irrationality, and
the all-upper contradiction through Theorem BA at n = 42 with the
pair-sum bound) together with the ladder's internal consistency
(a_43 = 1, q_44, the semiconvergent sum, and eps43's bracket placed
between 1/(q_43 + q_44) and 1/q_44 exactly as CF1 requires); both
evidence modes green with corner-constant mutants convicting red and
fast; the corrigendum-corrected values and sharpness section verified
against the old kill-test record; and an original independent route
(own series, own CF engine, own enumeration) reproducing the corner
constants, brackets, chain, and margin, re-enumerating the toy battery
with the count pinned at exactly 191, scanning 1635 structured
all-upper candidates below q_43 (none within eps43, with the BA floor
covering all k < q_43), verifying the twin mirror cells by exact
integer powers, and supplying the negative controls the evidence
lacked -- explicit all-upper m = 2 witnesses at a generic cell and at
the doubled corner, showing the duty genuinely fails off-corner, so
the exact sum = q_43 is load-bearing -- that failed to refute the
claim. The review's one precision finding (the toy battery asserted
count > 100 where a dropped stratum -- e.g. the sharpest m = 2
stratum -- would stay green) is folded in [evidence/](evidence/) as it
stands: the count is pinned at exactly 191. The review's harness is
retained verbatim under
[[theory/g2_divergence/cyc/L236_corner_both_signs_duty/evidence/verify/_index|evidence/verify/]]
as a reviewer leg, without a report or grade (no subject revision,
verdict or grader is retained), so it confers no tier.
[[theory/g2_divergence/cyc/L235_theorem_ba_repaired_pin/_index|L235]],
its one dependency, reads tier 0 on the same ground.

## Roadmap

Nothing mathematical is open; unconditional at its single cell by
certified continued-fraction arithmetic, with the fence placement proved
sharp. Open:

- [ ] Tier 1 needs a retained report under `evidence/verify/` of an
  independent fresh-context refutation review (subject revision, paths,
  verdict) with a grade by a separate grader, reading L235 under part
  (e) of the contract; the retained reviewer harness under
  `evidence/verify/` is a leg, not a report.

## Research

Approaches and exploratory work concerning L236 are collected in
[[research/g2_divergence/cyc/corner_both_signs_duty_l236/_index|its research collection]].
