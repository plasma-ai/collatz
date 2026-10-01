---
name: theory/g2_divergence/z/L583_canonical_word_values_form_all_scale/evidence/verify/README
title: Sealed six-claim cycle, subject (a) — verdict record and adopted legs
desc: |
  L583's subject in the sealed six-claim verification cycle (frozen pin
  a2bc488a): the refuted-as-stated verdict and its two independently
  sufficient defects, the per-asserted-result disposition, and the
  rerun recipes for the two adopted legs — independent_exact.py (the
  disjoint Stern-Brocot recomputation of 67/490/24737) and
  mutation_gate.py (the executed attack showing that gate is not
  exit-determining).
tags: []
sources: []
created: 2026-08-05T05:52:10Z
updated: 2026-09-05T00:54:50Z
---

# Sealed six-claim cycle, subject (a) — verdict record and adopted legs

***

Source: an isolated fresh-context verifier's sealed six-claim report,
frozen pin `a2bc488a065c1fc1c36a55e65b32f66ee06ea9fc` (the durable reference;
an ancestor of the corpus history). L583's whole page was that assignment's subject
(a). The report is adopted whole at
[[theory/g2_divergence/L565_ks_mass_closing_composite/evidence/st_free_charge_financing/verify/report|the six-claim report of record]],
which holds the subjects' full restatements, checklists, dependency audits and
independence record. **The report makes no ledger or tier change**, and this
adoption asserts none: L583's tier stands where the card carries it.

**Subject verdict: refuted-as-stated**, on two independently sufficient defects —
the post-repair exact entering-point evidence is non-exit-determining, and the
proof consumes load-bearing tier-0 L346 (with a second tier-0 dependency at
the L320(c) band-narrow consequence). Per asserted result, as adjudicated:
Lemma P's fixed phase and its seven-rung all-phase clause survived; Lemma D+
survived exact inequality and endpoint attacks; Theorem C and the values-form
(R-a) conclusion survived the independent exact boundary attack; Theorem U and
(R-b) drew no mathematical counterexample but fail the dependency audit
through tier-0 L346; the entering-value constants 67/490/24737 were
independently recomputed correctly while their claimed evidence gate fell
under mutation; Corollary U''s pigeonhole survived; the band-narrow door
consequence is dependency-failed through tier-0 L320(c); no scope or sign-site
contradiction was found; and the four-leg reproducibility surface fell because
the third leg passes a concrete falsification of its exact-point content. The
card carries this verdict; nothing here restates it differently.

## The two adopted legs

`independent_exact.py` is the structurally disjoint reproduction leg. The
author starts from a typed convergent ladder, certifies it by recurrence,
builds the characteristic word forwards, and uses bit-mask phase comparisons.
This leg discovers the ladder by exact Stern–Brocot direction changes and
builds the word backwards from its final power bracket, so a mistyped ladder
or a forward-state/update bug is not shared. All load-bearing comparisons use
Python integers only; there is no floating-point or decimal arithmetic. It
would fail if any discovered convergent differed, if a plateau boundary moved
by one, if a claimed `B_safe` inequality failed, or if any entering point
differed from 67/490/24737; its explicit negative controls check that the next
bit fails each boundary.

`mutation_gate.py` attacks the author's evidence rather than reproducing it.
It changes each computed entering ceiling to one less immediately before the
author's gate. The mutant still exits zero and prints `ALL PASS`,
demonstrating that the page's three exact entering-point constants are printed
but not exit-determining. It would fail as an attack if the pinned source
shape changed, the mutant returned nonzero, or all three mutated outputs were
not observed.

## Rerun

From the repository root, with a standard-library Python 3:

```sh
python3 collatz/theory/g2_divergence/z/L583_canonical_word_values_form_all_scale/evidence/verify/independent_exact.py --max-h 2000000
```

Expected: three `PASS` lines (Stern–Brocot discovery of 14 convergents with
the pinned prefix agreeing; reverse-generated `W` with fixed-phase defects
exactly `0, N+1` on seven swept rungs; exact independent boundaries with the
entering points 67/490/24737), then the non-tautology line
`NEGATIVE CONTROL: each asserted next-bit boundary fails`; exit 0.

`mutation_gate.py` attacks pinned bytes, so it takes a frozen extraction root.
Rebuild one from the pin and run against it:

```sh
mkdir -p <scratch>/frozen
git archive --format=tar a2bc488a065c1fc1c36a55e65b32f66ee06ea9fc \
  math/g2_divergence/z/L583_canonical_word_values_form_all_scale \
  | tar -x -C <scratch>/frozen
python3 collatz/theory/g2_divergence/z/L583_canonical_word_values_form_all_scale/evidence/verify/mutation_gate.py \
  <scratch>/frozen
```

Expected: the mutant's own `ALL PASS` with `ceiling b=66`, `ceiling b=489`
and `ceiling b=24736` observed, then
`FINDING: falsifying 67/490/24737 by one still yields ALL PASS`; exit 0.
`<scratch>` is any directory outside the corpus.

## Provenance

Both legs are adopted byte-identical to the verifier's filing. This page is the
verifier's subject-(a) harness note with its verdict record folded in; the only
change to its rerun recipes is that they name the committed copies and rebuild
the frozen extraction from the pin rather than reaching into a runtime
directory.
Committed output carries zero evidentiary weight — re-run before trusting a
line above.
