---
name: research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/exchange_families/compensated_words/word_transport/evidence
desc: "Exact source reconstruction, word identities, residue proofs, and bounded finite countertests for L2371--L2373."
tags: []
sources: []
created: 2026-10-27T23:25:00Z
updated: 2026-10-27T23:27:13Z
---

# research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/exchange_families/compensated_words/word_transport/evidence

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/exchange_families/compensated_words/word_transport/_index|..]]

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/exchange_families/compensated_words/word_transport/evidence/main.py|main.py]]: ...

***

Run
`uv run --no-sync python -O wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/exchange_families/compensated_words/word_transport/evidence/main.py`.

The default checks the mirrored-window and signed norm identities; 1200
complete CRT/decoder tests; the free-numerator nonrealization witness;
the exact primitive height-changing control; all physical states and original
ranks of the repeated and primitive-sum transport constructions; the complete
odd-flag residue proof, independent backward counts and uniform rational
bounds; the forcing-one failures; all declared high-letter generator tests;
and the sign, multiplier-five and local controls.

The exact inputs are the formulas and finite lists in the claim proofs and
the reference complete source in
`wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/exchange_families/compensated_words/evidence/assets/complete_sources.json`.
The entry point rederives the reference forcing and constructs each new word
from its base and ordered generators. All accepted words are recomposed.
No generated search output is a certificate of ordinariness: every physical
phase, exact valuation, closure and primitive period is checked.

Use `--extended` to repeat the 56009 whole-copy and 2880383 asymmetric
unsigned decoding failures, all 104 cuts for each of the first five bases,
and the complete finite low-digit observations at odd heights 5 through 21.
This mode needs a C compiler supporting __int128. The C scan exits nonzero
on overflow or table exhaustion; its full-table failure is also tested.
It uses capacity 2^(H+2), at most 128 MiB for its table.

Use `--calibration` to repeat the preliminary 1296-source small transport
test, which constructs 7891 ordinary targets and 2543 strict descents.
Its final padding has positive gain; the next one is explicitly rejected.
No conclusion about indefinite padding is made.

Helpers live in `util/`. Their generated JSON and compiled products go only
to ignored `output/`; these are disposable diagnostics. The default and
extended checks fail under optimized Python as well as ordinary Python.
They are author checks and confer no independent tier. The written infinite
transport and rigidity arguments are separate from finite sampling.

For the held H49 complete repair, six actual-height reset paths, finite
selector refutation and earlier full-source controls, run the parent
`wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/exchange_families/compensated_words/evidence/main.py`.
