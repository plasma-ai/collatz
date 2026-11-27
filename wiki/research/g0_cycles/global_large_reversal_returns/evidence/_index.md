---
name: research/g0_cycles/global_large_reversal_returns/evidence
desc: "Exact executable author evidence for L2056--L2062 and the arithmetic obstruction witnesses."
tags: []
sources: []
created: 2026-10-26T13:00:00Z
updated: 2026-10-26T13:12:16Z
---

# research/g0_cycles/global_large_reversal_returns/evidence

[[research/g0_cycles/global_large_reversal_returns/_index|..]]

[[research/g0_cycles/global_large_reversal_returns/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/global_large_reversal_returns/evidence/main.py
```

The full declared suite normally takes less than one minute and less than
2 GiB. It uses Python arbitrary-precision integers, `fractions.Fraction`,
and the repository's `Checker` and `evidence_parser`. There is no reduced
mode, external input, floating-point tolerance or cached certificate.
Every mathematical guard raises explicitly on failure, including under
`python -O`. The entry point returns the shared checker's failure status.
All exact witnesses and deterministic sample seeds are in `util/`.

The evidence supports the
[[research/g0_cycles/global_large_reversal_returns/_index|ordinary-return sketch]]
and checks the following finite domains against the recorded proofs:

| Helper | Checked scope |
|---|---|
| `shadows.py` | Seven literal control cycles; 192 mixed-motif words; 252 one-run words; eighteen rational-shadow words; least integer-shadow residues for repetitions 1 through 12; the negative-offset rational word |
| `rotation.py` | Three fixed defect cores padded by 1 through 20 zeros; actual-root identities and gcds; 1080 contracting common-prefix cases; the expanding size-bound counterexample |
| `lattice.py` | 82 small integral signed returns, 25 satisfying the trap; 105 actual-prefix words including scaled forcing controls; 1888 actual-prefix sufficient-bound cases |
| `two_runs.py` | Both anchor bounds and clocks on 84 words, up to length 409; the long two-run complement where the coarse size bound fails |
| `weighted.py` | 60 weighted cancellation identities and five parameter values testing the denominator cost |
| `digits.py` | 35 arbitrary-order adjacent-defect words at counts through 101; five four-position alphabets; the unequal-denominator nondivisibility witness |
| `unequal.py` | Three-type alphabets at heights 5, 11, 21 and 37; twenty cyclic orders at counts 3, 5, 19, 41 and 101; the short-common-prefix failed inequality |
| `rational_family.py` | The complete paired ordinary trajectories at heights 5, 11, 21 and 37 with count 41; exact exponents, closure, minima, all clock magnitudes, and cyclic anchor choices |
| `terminal.py` | Terminal clocks and residues for the six-type alphabets at those four heights and counts 19, 41, 101; absence of positive integer entries; admissible local all-one-prefix seeds at heights 3, 5, 11, 21 and 37 |

`words.py` implements word numerators, reconstruction and exact valuations.
The complete paired large-word checks use one common odd denominator and
visit each ordinary phase; they do not expand a list of growing rational
trajectories. The finite three-state recurrence tests every cyclic choice
of one of three anchors per block without enumerating $3^k$ choices.

The small seeded samples test identities and hypotheses, not an exhaustive
exclusion theorem. Unbounded conclusions come from the displayed proofs
of L2056--L2062, with their exact hypotheses. The finite terminal tests
exclude arbitrary orders over the tested alphabets only by the least-residue
criterion of L2062; they do not cover arbitrary prefixes or all heights.

The height-31 large integral difference loop is not duplicated here. Its
full replay and sum failure remain in
[[theory/g0_cycles/L2051_constant_height_integer_difference_return/evidence/_index|L2051's existing evidence]],
using the witness retained with L1083. The twelve geometric boundary tests
remain in L2055's evidence; L2056 supplies the uniform one-run argument for
both placements. These external suites are not silently included in this
entry point's nine reported checks.

**Standing.** All programs and displayed arguments are author-recorded.
This is neither independent adversarial review nor a whole-pillar certificate.
