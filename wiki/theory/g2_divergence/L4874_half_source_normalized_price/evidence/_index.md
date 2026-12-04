---
name: theory/g2_divergence/L4874_half_source_normalized_price/evidence
title: "Normalized-price evidence scope"
desc: "Exact local controls, five completed ordinary histories and a deterministic pruned binary-lift search through depth 512."
tags: []
sources: []
created: 2026-10-27T21:15:00Z
updated: 2026-12-04T04:00:12Z
---

# Normalized-price evidence scope

[[theory/g2_divergence/L4874_half_source_normalized_price/_index|..]]

[[theory/g2_divergence/L4874_half_source_normalized_price/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python -O wiki/theory/g2_divergence/L4874_half_source_normalized_price/evidence/main.py`
from the repository root. The local controls, guarded sources and beam
use the same domain in full and quick modes. The complete-source additions
have the explicitly reduced quick domains below.
The entry point uses `tools.Checker`; all inner checks raise explicit
errors and remain active under optimization. No cached output, private
path, external source or externally supplied random seed is read.

The retained utilities check 3434 local transitions, exact native and
rational counterexamples, n=111's nonmonotone carry, and the n=167
valuation failure with its complete displayed floor. The five guarded
sources are reconstructed from their explicit finite output words,
replayed from the same originals and followed to a repeated (X,Y,a)
triple. Their complete cycles, price tests and displayed valuation table
are finite arithmetic certificates, not a general termination test.

The deterministic beam tests the exact two-lift original recurrence
through pair depth 512 with width 2048. Its 2041518 candidates and
all exclusions are counted, as specified in the analysis. Floating point
is used only to select the beam; every price comparison is exact. A
maximizing original and sixteen final histories are replayed. Discarded
candidates mean this is a counterexample search, not an exhaustive
certificate. Neither the finite tests nor the table prove the open price
or uniform valuations for one hypothetical divergent source.

The complete-source tests add exact one-lift checks over all 4095 odd
cylinders at depths 1 through 12, and the rational endpoint inequalities
through depth 23. They also test the stronger, still open \(R\leq2n/9\).
The full fixed-source suite consists of every odd original 3 through 99999,
\(2h+1+2j\) for \(h\) in 27,703,6171,77031,837799,8400511,63728127
and \(-16\leq j\leq16\) when positive and at least 3, 400 samples
at each bit length 20,24,32,48,64,96,128 from the generator seeded 4890
(top and bottom bits set), and the six literal originals in
[assets/complete_originals.json](assets/complete_originals.json).
Duplicates are removed before replay. This gives 52937 sources,
4918197 paired clocks and 4015821 post-bit clocks. Each future is checked
until both states enter their known 1,2 cycles, with three consecutive
cycle clocks retained to cover the complete repeating pair.

The second full suite covers the 950000 odd originals from 100001 through
1999999, checking 96346446 clocks. Once both endpoints enter \(\{1,2\}\),
the remaining price is at most 2, below \(2n/9\) on that range.
All comparisons use integers or exact fractions. There is no floor filter.
Exceeding the declared orbit or lag cap fails a check rather than
discarding an input. The maximum ratio in the first suite is exactly 2/9
at n=3; no stronger-price failure occurs in either full suite.

Quick mode changes the first suite's small range to odd 3 through 999
while retaining its structured, seeded and literal large sources, and
changes the second range to odd 100001 through 101999. It is not evidence
for the full two-million coverage. Full coverage is a finite statement
only; it supplies no infinite original-source price theorem.

`assets/README.md` describes the files in `assets/`.
