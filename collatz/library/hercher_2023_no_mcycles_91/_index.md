---
name: library/hercher_2023_no_mcycles_91
desc: |
  Hercher (2023): there are no Collatz m-cycles with m <= 91 -- the current
  frontier of the Diophantine exclusion ladder.
tags: []
sources: []
license: CC-BY-4.0
created: 2026-07-25T02:24:57Z
updated: 2026-09-05T00:54:50Z
---

# library/hercher_2023_no_mcycles_91

[[library/_index|..]]

[[library/hercher_2023_no_mcycles_91/hercher_2023_no_mcycles_91.pdf|hercher_2023_no_mcycles_91.pdf]]: ...

***

## Source

[[library/hercher_2023_no_mcycles_91/hercher_2023_no_mcycles_91.pdf|hercher_2023_no_mcycles_91.pdf]] is the canonical source.

The first page's arXiv stamp reads `arXiv:2201.00406v3 [math.NT] 4 Apr 2023`, so
the file is arXiv's PDF of v3 (`https://arxiv.org/pdf/2201.00406v3`); the copy's
retrieval date was not recorded. Held as
[hercher_2023_no_mcycles_91.pdf](hercher_2023_no_mcycles_91.pdf):
236,361 bytes, SHA-256
`fe86c84a776dc7b9362e94c55c0f99914507b0909aa5f0a91fe07cf33da628f4`. The
arXiv record for v3 states the Creative Commons Attribution 4.0 license
(https://creativecommons.org/licenses/by/4.0/).

## Digest and reading status

Christian Hercher, *There are no Collatz m-cycles with m <= 91*,
arXiv:2201.00406v3 (2023; published J. Integer Seq. 26 (2023),
Article 23.3.5; 22 pp.). Works with the shortcut map T -- the map
convention is pinned from this primary text. Extends the
Simons-de Weger ladder from m <= 75 to m <= 91: sharpened
continued-fraction and linear-form estimates for the cycle equation's
2^K - 3^L quantities plus large-scale computation exclude every
m-cycle with at most 91 local minima. The most-consumed source of the
g0 area -- [[theory/g0_cycles/L183_hercher_thm21_repair/_index|L183's
in-tree Theorem 21 repair]],
[[theory/g0_cycles/L119_hercher_ladder_stall/_index|L119's stall
certificate]],
[[theory/g0_cycles/L136_q7_ladder_anatomy/_index|L136's ladder anatomy]],
the Corollary-5/Lemma-22 chain from
[[theory/g0_cycles/L227_w92_cor5_population/_index|L227's candidate
population]] through
[[theory/g0_cycles/L230_w92_closing_price/_index|L230's exact closing
price]], and
[[theory/g0_cycles/L4_conditional_cycle_length_floor/_index|L4's hardened
Corollary-29 rerun]], which needs the exact printed form. On the spine it
feeds [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526's
corner-window door on band-scale gaps above m = 92]].
Theorem 23 itself, with Definition 5's local-minimum count, is consumed as
published at this card's claims-checked standing by
[[theory/g0_cycles/L717_one_defect_uck_exclusion/_index|L717's one-defect
family exclusion]], for its actual-hit branch at m <= 91 only; the m >= 92
branch there uses none of this source.

Read status: claims checked — Theorem 21 read at proof level against both the arXiv v3 and the JIS version of record (its printed proof found broken at the window-minima step and repaired as Theorem 21' on L183, whose evidence re-runs the seven printed calibration rounds exactly), its inventory [H] Lemma 8, Lemma 20, Remark 7, Theorem 14, Theorem 16 and Lemma 22 each re-read at proof level there (Lemma 22 re-implemented in L183's evidence), and Definition 4, Corollary 19, Theorem 23, Corollary 24 Table 1, Corollary 29 and Remark 31 read against both texts on L4's proof page with the load-bearing constants cross-checked by two independent extractions; the computational corollaries (19, 24, 29) are consumed as printed statements with their C++ proofs unverified (the Corollary 29 program is recorded defective as a certifier), so the card stops short of proof verified.
