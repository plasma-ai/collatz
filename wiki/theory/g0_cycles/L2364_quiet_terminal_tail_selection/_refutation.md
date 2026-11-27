---
name: theory/g0_cycles/L2364_quiet_terminal_tail_selection/_refutation
desc: "Complete changed-forcing sources at heights 21 and 37 refute the two sign-only selection repairs."
tags: []
sources: []
created: 2026-10-27T18:00:00Z
updated: 2026-10-27T18:00:00Z
---

# theory/g0_cycles/L2364_quiet_terminal_tail_selection/_refutation

***

**Verification record.** Author-recorded exact counterexample with every ordinary phase and the original rank retained.

Of the 802 checked complete sources, 382 have no high pair-order crossing. Among
them 104 have no normal exchange, and 16 have no seed-generated terminal
tail at all. Fourteen of the latter also have every individual reversal
flip its W sign. Thus high-step order preservation, even together with
individual sign flipping, does not imply either stronger selection.

A compact countercontrol for normal-group selection with both sign
conditions has H8,k2,gamma=(10,10,4,7,7,11), reversals {1,7,11},
forcing 35681192317602791162078890109490062735342731 and rank24.
The retained source specification reconstructs both complete rows and every
cut; the checker writes them to its disposable exchange_parity.json output.

The terminal-tail failure has a simple target-height template, checked by
common_exit.py at (H,J)=(5,6),(21,34),(37,61):

    k=7, gamma=(1^J,H+1,H+4), n=J+2,
    reversals {rn+J:0<=r<7} union {n-1,6n-1}.

Each reconstructed source is primitive, with 21 row pairs, 70 groups and
42 exchanges, all containing common reversals. None has a high pair-order
crossing, a non-sign-flipping individual reversal, or a seed-generated
terminal tail. Each of the 42 exchanges instead takes alternative (E).
H21 has original rank504 and explicit 192-digit odd forcing. Its retained
specification reconstructs every phase in common_exit.json. The H37 template is a separate
changed-forcing control, not the guarded denominator 616318177 source.

These first exits even have all-one normal prefixes. There is no conflict
with L2334: their actual mean denominator does NOT divide 2^H-1; it only
divides f(2^H-1). This verifies the precise missing hypothesis of the
enlarged-domain repairs. Neither the guarded ordinary target nor its
forcing-one selection statement is refuted by these controls.


The exact forcing and initial pair are retained as inputs in the shared evidence asset `common_exit_templates.json`. The checker reconstructs every phase and compares those inputs. Actual output files are disposable.
