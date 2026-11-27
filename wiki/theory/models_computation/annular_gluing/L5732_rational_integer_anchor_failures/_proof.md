---
name: theory/models_computation/annular_gluing/L5732_rational_integer_anchor_failures/_proof
title: "Rational P16 failures with a fixed integer anchor \u2014 proof"
desc: "Exact rational P16 failures retain the specified integer anchor and future, short integral suffixes and one-runs at most four."
tags: []
sources: []
created: 2026-10-27T16:00:00Z
updated: 2026-10-27T16:00:00Z
---

# Rational P16 failures with a fixed integer anchor — proof

For a reduced positive rational \(p/q\) with odd numerator and
denominator, define its valuation as \(v_2(3p+q)\). This makes its
shortcut an exact odd rational map. Extend
\(H(x)=\lfloor\log_2(x^{16})\rfloor\), all original horizons and
the rank definitions literally.

The exact source fractions and incoming words in the retained
rational_bridge.json asset give:

| Integer support \(z\) | Source floor | Reduced denominator | \(s\) | \(T\) | \(A_s\) | \(H(m)\) | \(g\) | \(\lambda(m)\) |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 32428961494589 | 3316597 | \(3^{230}\) | 238 | 238 | 354 | 346 | 15 | 967 |
| 102328708446629 | 3488477 | \(3^{232}\) | 239 | 240 | 354 | 347 | 4 | 997 |

The reverse integral suffixes are respectively
\([1,2,1,2,2,1,1,3]\) and \([1,1,1,3,1,1,3]\).
Every one-run in the complete incoming word has length at most four.

The checker starts from each reduced source, computes every actual
rational valuation independently of the stored word, and compares
the two. It recomputes the first maximizing support, every shifted
horizon and every rank at \(1,\ldots,T\). All those ranks are at least
the source rank. After the support, the same actual integer orbit
reaches 1. Any horizon extending past 1 is completed by decreasing
weight twos, using
[[theory/models_computation/annular_gluing/L5728_terminal_padding/_index|terminal padding]].

The witnesses were constructed by reverse credit scheduling:
accumulate positive ballot credit, place valuation-two letters early,
and use later ones without a run longer than four.
The actual integral suffix is fixed before relaxing the remaining
reverse divisibility. The separate rational_buffer.json asset retains
two longer-one-run witnesses as a simpler calibration.
Periodic balanced words alone did not supply these failures in the
tested family.

The binary cell of
[[theory/models_computation/annular_gluing/L5720_exact_source_cells/_index|L5720]]
becomes empty in original annulus 21 after twenty incoming letters
of cumulative valuation 24 for each bounded-run witness.
The longer-run calibrations become empty after twenty-two letters
of valuation 22. The neighboring odd integers 3316597, 3316599,
3488477 and 3488479 all have immediate actual rank drops.

Lost integrality cannot return under further reverse extension:
after reduced denominator \(3^k\), \(k>0\), has appeared, the next
numerator is \(2^ap-3^k\), which is not divisible by 3.
The next reduced denominator is \(3^{k+1}\).
Thus exact fixed-source arithmetic excludes these words despite their
real windows, bounded runs and eventual integer futures.

**Verification.** The source fractions and words are required exact
inputs, not cached conclusions. The author checker reconstructs all
valuations and complete rank comparisons using Fractions and integer
powers. This proves the displayed finite existence claim, not an
integer counterexample.
