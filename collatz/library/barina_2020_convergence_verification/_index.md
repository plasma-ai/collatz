---
name: library/barina_2020_convergence_verification
desc: |
  Barina (2020): the record computational convergence verification -- the
  printed source behind the corpus's verified-floor input.
tags: []
sources: []
created: 2026-07-25T02:24:57Z
updated: 2026-09-05T00:54:50Z
---

# library/barina_2020_convergence_verification

[[library/_index|..]]

[[library/barina_2020_convergence_verification/barina_2020_convergence_verification.pdf|barina_2020_convergence_verification.pdf]]: ...

***

## Source

[[library/barina_2020_convergence_verification/barina_2020_convergence_verification.pdf|barina_2020_convergence_verification.pdf]] is the canonical source.

## Digest and reading status

David Barina, *Convergence verification of the Collatz problem*,
J. Supercomput. 77 (2021) 2681-2688 (author postprint from the Brno
University of Technology FIT publication repository; 8 pp.; online
2020). Presents the verification algorithm — small O(N) lookup tables
in place of O(2^N) precomputed tables — behind the record
computational check that every starting value below 2^68 converges
(the distributed project it reports has since pushed the checked
floor onward). The printed source for the verified-floor conditional
input X0 = 2^71 - 1 consumed by the entire W92* chain from
[[theory/g0_cycles/L227_w92_cor5_population/_index|L227's candidate
population]] through
[[theory/g0_cycles/L230_w92_closing_price/_index|L230's closing price]], by
[[theory/g0_cycles/L4_conditional_cycle_length_floor/_index|L4's
conditional length floor]], and by
[[theory/g0_cycles/L46_records_are_rungs/_index|L46's rung-certified
thresholds]].

Read status: unread — the consumed statement is the verified floor (every starting value below 2^68 converges), taken by L4, L46, L9, L83 and the W92* chain L227–L230 as a named conditional hypothesis, cited and not re-run; no page records reading that statement against the held text (the cards and consumers restate the headline), and the floor the chain actually prices, X0 = 2^71 − 1, is read on L4's proof page from Barina 2025 (Section 6), a distinct paper held separately with the read record on the [[library/barina_2025_improved_verification_limit/_index|2025 source card]]. That card records claims checked for Section 6's finite convergence statement and Table 10's dated bound; the underlying computations have not been independently verified or rerun here.
