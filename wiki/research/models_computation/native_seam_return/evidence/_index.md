---
name: research/models_computation/native_seam_return/evidence
title: "Exact evidence for native seam return"
desc: "Rerunnable domain, height, decoder and control checks with exact integer and rational arithmetic."
tags: []
sources: []
created: 2026-10-27T13:00:00Z
updated: 2026-10-27T13:56:05Z
---

# Exact evidence for native seam return

[[research/models_computation/native_seam_return/_index|..]]

[[research/models_computation/native_seam_return/evidence/main.py|main.py]]: ...

***

Run from the repository root in the prepared repository environment:

    uv run --no-sync python wiki/research/models_computation/native_seam_return/evidence/main.py

The default is the complete finite check. Dependencies are Python's standard
library and the repository `tools.Checker` and `evidence_parser`; all inputs
are literal exact fixtures in `util/fixtures.py` and the named witness words
in the local modules. There are no private paths, cached successes, external
data, hashes or network dependencies. Integer arithmetic and `Fraction` are
exact. Checks remain active under `python -O`; failure returns a nonzero exit.
Runtime is ordinarily a few seconds. The driver writes no output files.

The fixtures are the rational cycles (19,31,49)/5, (23,37,29)/5 and
(5,11)/7; production-five cycles (13,33,83) and (17,43,27); signed cycles
(5,7) and (17,25,37,55,41,61,91); and the terminal word repeated
2,...,7 times. Every native edge is reconstructed from its numerator's exact
valuation. All rotations give 50 seams, of which 47 meet v<q.

| Module | Checked clauses and exact range |
|---|---|
| domains | All 50 canonical shadow intervals, endpoint parity disagreement, full heights, integer family domains and diagnostic shadow cycles. |
| repairs | 1600 first-deviation cases, s=1,...,32 at each seam; 320 adjacent unit moves from integral source words; 150 prescribed source repetitions; exact leakage and constructed terminal preimages; seven fixed complete orbit witnesses. |
| neighbor | All 47 eligible native neighbor branches, including endpoint/parameter identities, full intermediate charge, changed-word rational fixed points and lost closure. Three ineligible seams remain explicit. |
| decoder | Source reconstruction and target peeling; all 4247 positive compositions with 2<=n<=7, n<=E<=2n, 2^E>3^n; coefficient-three carry identities and exact height witnesses. |
| completions | 52 fixed-count return/decoder equivalences; 250 closed words formed by appending r=0,...,4 exponent-two steps to all fixture seams; 37 complete all-r integer-recovery exclusions using the proved fixed numerator bound; actual native prefix congruences and full heights. |
| renewal | Three matched-width two-block witnesses, failed rephasing/repetition parameters, 103 changed-type candidates and 45 conditional precision resets, five maximum-neighbor obstructions, and 234/983 finite tuned-order type tests. |

The aggregate checks pin exact witness values as well as coverage counts.
The fixed trajectory witnesses have a 512-odd-label guard which must not be
exhausted; all seven close. Diagnostic rational shadows alone have a limit of
10000 odd labels or an 8192-bit numerator. Hitting that limit is recorded as
unknown and is never read as nonreturn. No theorem relies on those diagnostic
shadows being periodic. This driver repeats the specified finite tests; it
does not enlarge them or infer general convergence from them.

The results support the scoped author arguments in
[[theory/models_computation/L8000_native_binary_neighbor_branch/_index|L8000]],
[[theory/models_computation/L8001_matched_family_renewal_obstruction/_index|L8001]]
and [[theory/models_computation/L8002_terminal_block_completion/_index|L8002]].
The written algebra proves their general statements. Successful execution is
not independent review and does not solve the missing integer decoder or L526.
