---
name: theory/g2_divergence/cyc/L240_one_bit_window_form
desc: |
  L240 (one-bit window form): Corollary C1* -- the wedge-hybrid
  window W* = (X_0*, X*] added to L239's Theorem E* drops the m = 92
  corner slack to ONE bit (certified Lambda(q') * X* = 1.53392 in
  (1, 2), 164 digits; threshold p' + 1); near-return trichotomy:
  in-window agreement >= p' forces C^{p'}(n) = n - j, j in
  {-1, 0, +1}, j = 0 iff exact cycle, j = -+1 only at agreement
  exactly p'. Conditional on C2 + C7 + C8 + Thm 21'; NOT
  transcendence-free. Proved; map: shortcut C.
tags: []
sources: []
id: L240
statement: |
  Map convention: shortcut map C(n) = (3n+1)/2 for odd n, n/2 for even
  n; all base objects (words W(x), agreement ell, c(V), Delta(V) =
  2^A - 3^k, x_+(V) = c(V)/Delta(V), the corner cell (q', p') =
  (q_43, p_43) with Lambda = p' ln 2 - q' ln 3 > 0 and Delta =
  2^{p'} - 3^{q'} > 0, Theorem E* forms (a)-(d) and Part II) as in
  L239 (corner reduction theorem). External window input, quoted
  (Theorem W92*, conditional): at the floor X_0 = 2^71 - 1, under the
  stack C2 (verified floor x_min > 2^71 - 1) + C7 (Simons-de Weger
  v1.44 (2010) Thm 3(d) printed band ceiling; Rhin-based) + C8 (Theorem-21'
  ladder K >= q') + Theorem 21' (repaired Hercher width theorem, old
  registry row L183), every m = 92 cycle of C has (K, K+L) =
  (q', p') and minimum in the half-open window W* = (X_0*, X*], with
  X_0* = 1/(3 Lambda) - 1 (certified integer part
  3745000563697673752432) and X* = ceil(1/(Lambda - wsum(q'))) =
  17233559145553948757361, wsum(q') = Sum_{l=1}^{91} 1/(2^{v_l} - 1)
  the Theorem-21' width row of the cell. Admissible class V* = words
  V in {0,1}^{p'} with q' ones, 92 cyclic one-runs, and x_+(V) in W*.
  Certified base (independent Machin-like path, 164 digits):
  Lambda * X* = 1.533916... in (1, 2) with 0.6172 <= log2(Lambda *
  X*) < 0.6173, so ceil(log2(Lambda * X*)) = 1 (one bit of analytic
  slack), and the width form Lambda(X* - X_0*) = Lambda(X* + 1) - 1/3
  = 1.200583... in (1, 2). Corollary C1*, under the stated stack:
  (1) (localization) m = 92 cycles exist iff the corner cell carries
  one with minimum in W*. (2) (one-bit reduction) an m = 92 cycle
  exists iff there are an integer n in W* and V in V* with
  ell(W(n), V^inf) >= p' + 1 ("one letter past one full period"), and
  then n = x_+(V) is exactly a cycle element realizing V; equivalent
  forms (a)/(c)/(d) as in Theorem E* with (0, x_c) replaced by W* and
  p' + 7 by p' + 1. (3) (near-return trichotomy) integer n in W*,
  V in V*, agreement >= p' force C^{p'}(n) = n - j with j =
  (Delta n - c(V))/2^{p'} in Z and |j| <= 1; j = 0 iff n = x_+(V) is
  an exact cycle element; j = -+1 forces v2(Delta n - c(V)) = p'
  exactly, so the agreement is exactly p' and one further letter
  (t = 1: 2 | j) forces j = 0. Collapse behavior: if any of C2 / C7 /
  C8 / Theorem 21' falls, all statements revert to Theorem E* (window
  (0, x_c), threshold p' + 7). REDUCTION ONLY: no wedge point is
  removed; NOT transcendence-free (C7 is Rhin-based -- the
  transcendence-free claim is L239 only). [map: shortcut C]
status: proved
tier: 0
depends_on:
  - L239
created: 2026-07-23T23:40:00Z
updated: 2026-10-07T22:41:42Z
---

# theory/g2_divergence/cyc/L240_one_bit_window_form

[[theory/g2_divergence/cyc/_index|..]]

[[theory/g2_divergence/cyc/L240_one_bit_window_form/_proof|_proof]]: Complete argument for Corollary C1*: the wedge-hybrid window input
quoted as a named external theorem with its conditionality ledger
stated exactly, the independent certification of Lambda(q') * X* in
(1, 2) (164 certified digits, Machin-like series path), the one-bit
reduction (threshold p' + 1) derived from L239's word engine, the
near-return trichotomy j in {-1, 0, +1} with the parity kill at one
further letter, the explicit window bookkeeping, and the twin-gate
record.

[[theory/g2_divergence/cyc/L240_one_bit_window_form/evidence/_index|evidence/]]: Machine evidence for L240: Machin-like enclosures (164 agreed
digits full mode), the certified product Lambda * X* in (1, 2)
with its log2 bracket, the X_0* integer part and errata
comparison, the width enclosure 1.200583... in (1, 2), the
trichotomy arithmetic, a toy near-return battery, and the
twin-gate walk. 27 checks, ~0.2 s both modes, exit 0 = green.

***

**Significance.** This is the conditional sharp end of the m = 92
corner: on top of the unconditional reduction of
[[theory/g2_divergence/cyc/L239_corner_reduction_theorem/_index|L239]] (the
base claim, whose word engine and Theorem E* supply every derivation
here), the wedge-hybrid window squeezes the corner's analytic slack
from 6.52 bits (log2 92) to ONE bit -- threshold "one letter past one full
period" -- and classifies everything the window admits short of an
exact cycle: the only surviving near-returns are C^{p'}(n) = n -+ 1 at
agreement exactly one period, and a single further letter kills them
by parity. The Diophantine content of the corner is exhausted to
within one bit; what remains open is the word-realization statement --
the residue obstruction (M92+, a g0_cycles-side synthesis) whose
sign-duty side is fed by
[[theory/g2_divergence/cyc/L236_corner_both_signs_duty/_index|L236]].

**Conditionality, honestly.** Everything here is conditional on the
named stack C2 + C7 + C8 + Theorem 21' (_proof.md section 2): the
verified floor, the Simons-de Weger printed band ceiling (Rhin-based
-- transcendence enters here and only here; this claim is deliberately
NOT transcendence-free, unlike L239), the Theorem-21' ladder, and
Theorem 21' itself (the repaired Hercher width theorem, old registry
row L183, filed as [[theory/g0_cycles/L183_hercher_thm21_repair/_index|L183]],
consumed with its input inventory). The sign anchor C1 is
entailed, not assumed. Collapse is graceful and exact: if any input
falls, every statement reverts to Theorem E* verbatim.

**The certification.** The load-bearing number is the product
Lambda(q') * X* with the exact 23-digit price integer X* =
17233559145553948757361: certified in (1, 2) -- hence exactly one bit
of slack -- by an independent Machin-like series path (ln 2 =
4 atanh(1/7) + 2 atanh(1/17), ln 3 = 2 atanh(1/7) + 4 atanh(1/5),
identities verified exactly in rational arithmetic), 164 certified
digits. The sharper width form Lambda(X* - X_0*) = Lambda(X* + 1) -
1/3 = 1.200583... in (1, 2) drives the trichotomy; the coarser
headline product is already decisive for |j| <= 1. Statement fidelity
note: the window theorem's printed lower end 3.745001e21 rounds a
strict lower bound UP (certified integer part 3745000563697673752432;
safe display x_min > 3.745000563e21) -- a display-level errata of the
source, named in _proof.md section 1, substance unaffected.

**Honesty: reduction only, find-never-exclude.** No wedge point is
removed and no cycle bound is improved -- the claim converts the
corner question into a sharper finite statement and proves nothing
about its answer. The twin gate makes the discipline concrete and is
re-verified in this claim's evidence: all three realized 3n-1 cycles
are found exactly (j = 0, exact closure) by the mirrored reduction
inside their mirrored windows -- the engine forces and finds; it has
no exclusion mechanism.

**How to verify.** [_proof.md](_proof.md) is the complete argument; its
own derivations (the one-bit reduction and the trichotomy) consume
only L239's word engine plus the section-3 certification.
`evidence/main.py` re-certifies every constant fresh -- see the
evidence index above; the price integer X* is a named constant at the
top of the script, so re-certification on an X* move is a rerun with the
new constant, restating the script's pinned record brackets (product,
log2, width) wherever the move shifts them.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L240 as the conditional sharp end of its cycle corner: the wedge-hybrid
window squeezing the m = 92 slack to one bit, with graceful collapse to
the unconditional base]].

**Standing.** Proved given the stated chain (conditional reduction).
The statement is exactly at the
strength proved: localization quoted from the named external window
theorem, reduction and trichotomy derived self-contained on top of
L239, conditionality and collapse behavior stated in full.

Author-recorded (tier 0). This card describes a fresh-context refutation
review -- fidelity verified against the row of record with the
conditionality ledger, collapse clause, errata note, wsum-obligation
fence, the NOT-transcendence-free distinction, and the twin-gate
discipline all matched; the proof re-derived; both evidence modes green
with six mutation probes convicting red and fast and the one stay-green
(a trailing-digit X* corruption) verified to be exactly the DECLARED
exposure -- X*'s exactness rests on the quoted two-codebase agreement,
as _proof.md and the recertify door both state, with the empirical
detection threshold matching the record-bracket width; and four
self-designed attacks -- every load-bearing constant re-certified via
the classic atanh route the evidence deliberately avoids, the displayed
106-digit product and 111-digit Lambda prefixes verified digit-for-digit
against an independent enclosure, an ORIGINAL window-framed trichotomy
schema test at a toy cell with real +1/-1 drift witnesses each killed by
the next letter (the middle branch proved non-vacuous as a quantified
statement), and the twin gate re-walked independently -- that failed to
refute the claim, with zero precision findings. The review's harness is
retained verbatim under
[[theory/g2_divergence/cyc/L240_one_bit_window_form/evidence/verify/_index|evidence/verify/]]
as a reviewer leg, without a report or grade (no examined paths, date,
verdict or grader are retained), so it confers no tier.
[[theory/g2_divergence/cyc/L239_corner_reduction_theorem/_index|L239]],
its one dependency, reads tier 0 on the same ground. On 2026-10-07
the statement's C7 gloss was corrected from the 2005 printing to
Simons-de Weger v1.44 (2010), whose Theorem 3(d) prints the consumed
band 91 <= m <= 515619 and constant 1.4784, and _proof.md section 2
gained the 2025 Barina paper that publishes the 2^71 floor; the
statement's mathematics is unchanged.

## Roadmap

- [ ]
  [[research/g2_divergence/cyc/one_bit_window_form_l240/doors/recertify_on_x_star_move/_index|recertify_on_x_star_move]]
  (dormant): if the window theorem's price integer X* ever moves by a digit, the
  Lambda * X* product certification must be rerun (one named constant in
  `evidence/main.py`, plus its pinned product, log2 and width brackets
  wherever the move shifts them).
- [ ] The wedge-hybrid window theorem (Theorem W92*) is consumed by
  name and not filed in this corpus tree; Theorem 21' (the repaired
  Hercher width theorem) is filed as
  [[theory/g0_cycles/L183_hercher_thm21_repair/_index|L183]] but not yet
  wired as a dependency of this card. The conditionality stack rests
  on both.
- [ ] Tier 1 needs a retained report under `evidence/verify/` of an
  independent fresh-context refutation review (paths examined, UTC date,
  verdict) with a grade by a separate grader, reading L239 and the
  conditionality stack of the item above under part (e) of the contract;
  the retained reviewer harness under `evidence/verify/` is a leg, not a
  report.

**Next:**
1. Feed the one-bit form into the corner's remaining open question
   -- the word-realization statement and its residue obstruction
   (M92+, a g0_cycles-side synthesis) whose sign-duty side is fed by
   [[theory/g2_divergence/cyc/L236_corner_both_signs_duty/_index|L236]].
2. File the wedge-hybrid window theorem (Theorem W92*) as a claim in
   this tree and wire the filed
   [[theory/g0_cycles/L183_hercher_thm21_repair/_index|L183]] dependency,
   converting the quoted external inputs of the conditionality stack
   into in-corpus dependencies.

## Research

Approaches and exploratory work concerning L240 are collected in
[[research/g2_divergence/cyc/one_bit_window_form_l240/_index|its research collection]].
