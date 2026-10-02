---
name: library/bernstein_1994_noniterative_2adic
desc: |
  Bernstein (1994): the 3N+1 conjecture restated non-iteratively as Z^+
  contained in Phi((1/3)Z), via the 2-adic permutation Phi.
tags: []
sources: []
license: unstated
created: 2026-07-23T19:53:05Z
updated: 2026-09-05T00:54:50Z
---

# library/bernstein_1994_noniterative_2adic

[[library/_index|..]]

[[library/bernstein_1994_noniterative_2adic/bernstein_1994_noniterative_2adic.pdf|bernstein_1994_noniterative_2adic.pdf]]: ...

***

## Source

[[library/bernstein_1994_noniterative_2adic/bernstein_1994_noniterative_2adic.pdf|bernstein_1994_noniterative_2adic.pdf]] is the canonical source.

The copy's URL and retrieval date were not recorded. Held as
[bernstein_1994_noniterative_2adic.pdf](bernstein_1994_noniterative_2adic.pdf):
137,610 bytes, SHA-256
`c0b063872fc36411218831742adedecdec0b6e84a047dc083abf0ff68ae6c2f8`. The file is
the author's preprint, printing only a journal header line and no copyright or
license statement; the term is unstated.

## Digest and reading status

Daniel J. Bernstein, *A non-iterative 2-adic statement of the 3N+1
conjecture*, Proc. Amer. Math. Soc. 121 (1994) 405-408 (author-hosted
copy, cr.yp.to/papers/231.pdf; 4 pp.). Defines the permutation Phi of
the 2-adic integers by paired expansions Q = 2^{d_0} + 2^{d_1} + ...
and N = (-1/3)2^{d_0} + (-1/9)2^{d_1} + ..., and restates the 3N+1
conjecture non-iteratively as Z^+ contained in Phi((1/3)Z). The
integer-side statement of the 2-adic frame the spine states internally
and unattributed:
[[theory/spine_potential/L27_schema_v1_impossibility/_index|L27's killer
classes -1 mod 2^d are exactly its integer shadows of the 2-adic fixed
point -1]], and
[[theory/spine_potential/L112_germ_channel_lockin/_index|L112's germ channels
are v2-depth classes -- 2-adic balls in substance, stated in
ultrametric vocabulary]]. Frame-grade hooks: neither claim names
Bernstein. The defining expansion is consumed explicitly through
[[research/spine_potential/g1_tower_kill_l527/leads/phi_conjugacy_dictionary/_index|the
conjugacy dictionary]] and
[[theory/g1_tower/L601_tape_infinitude_form/_index|L601's published-periodicity
interface]], at the reading grade recorded below. See also the distinct
[[library/bernstein_lagarias_1996_conjugacy_map/_index|Bernstein–Lagarias
conjugacy paper]], which L219 credits.

Read status: claims checked — the consumed statement is the defining expansion of Phi (display (2): Phi(z) = -sum_i 2^{a_i} 3^{-(i+1)} over the ones-positions a_i of z), with Corollary 1 (Phi(Q cap Z_2) subset Q cap Z_2) and Theorem 3 (a positive integer's parity word is never finite or cofinite), read against the held PDF on L527's phi_conjugacy_dictionary lead and machine-checked against the corpus's 2-adic seed nu(w) (sparse_bank_stratification evidence, PROBE 1: four seeds, 120 letters, zero mismatches), author-recorded; consumed by L601 (nu(w) is Phi(w) verbatim, so TIF* is a slice of the Periodicity Conjecture's open half) and read again at display (2) by L563's published_rebase_imports route; L27/L112 state the frame unattributed. Proofs not verified.
