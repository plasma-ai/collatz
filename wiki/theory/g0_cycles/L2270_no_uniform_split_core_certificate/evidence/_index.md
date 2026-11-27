---
name: theory/g0_cycles/L2270_no_uniform_split_core_certificate/evidence
desc: "Complete word inputs, exact cyclic contexts and dyadic phase enclosures, full-core repair pairs, and sign and multiplier controls."
tags: []
sources: []
created: 2026-10-26T12:38:12Z
updated: 2026-10-26T12:38:12Z
---

# theory/g0_cycles/L2270_no_uniform_split_core_certificate/evidence

[[theory/g0_cycles/L2270_no_uniform_split_core_certificate/_index|..]]

[[theory/g0_cycles/L2270_no_uniform_split_core_certificate/evidence/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python -O wiki/theory/g0_cycles/L2270_no_uniform_split_core_certificate/evidence/main.py`.
The deterministic full check uses the repository's GMP dependency, exact
integers and the shared Checker. It takes about ten seconds and less than
1 GiB of memory, has no quick mode, and writes no files.

The exact inputs are the full F/G words in `assets/far_word.txt` and
`assets/near_word.txt`. Whitespace only wraps the words for reading.
`assets/words.json` specifies their claimed bounds and chosen repair cuts,
and three small positive calibration words. The checker reconstructs the
mathematical constructions, checks their properties and recomputes every
bound; these inputs are not cached success output or hash pins.

The theorem-critical check visits all 237568 and 472846 macro phases,
respectively. Every cyclic token context of the stated length is checked.
Sorting certified phase intervals proves a minimum gap for every pair;
the proof's common-context lemma then bounds both full valuations for every
split. It does not enumerate or claim to store all pairwise cores.

For the three biased near words of 32, 64 and 128 tokens, the checker
recomputes the complete minimum core by considering pairs with different
next letters. This covers all cores: applying the same next macro to both
phases multiplies their difference by a power of three divided by a power
of two, preserving its full core, and a primitive word eventually reaches
a mismatch. Their minimum core lengths are 5601, 12071 and 26534 bits;
all pass the original certificate. This finite calibration supports no
universal inference.

A small whole word checks every valuation formula against full numerators
and every dyadic interval against its exact rational phase. The repair leg
reconstructs both complete seed maps by balanced composition, removes all
factors of two and three, verifies initial-cell nonintegrality, and checks
the sufficient delayed-tail integer inequality. The analytic implication
retains L328's source qualification and is not verified by finite arithmetic.
It also checks actual split pairs satisfying the sharper initial certificate
3^(2v)>720^2*K^2*v^30, which retains the exact power of three. Its uniform
conditional implication is proved in the linked research page; universal
selection of such a pair is not checked or claimed.
The general identity also accepts the stated signed and multiplier cycles.

The required finite facts are covered at author standing only. The separate
proof supplies the common-context reduction; this program confers no
independent verification tier.
