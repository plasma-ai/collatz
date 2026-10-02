---
name: library/bernstein_lagarias_1996_conjugacy_map
desc: |
  Bernstein-Lagarias (1996): the 3x+1 conjugacy map Phi with Phi o S o
  Phi^{-1} = T, studied through its induced permutations mod 2^n.
tags: []
sources: []
license: unstated
created: 2026-07-23T19:53:05Z
updated: 2026-09-05T00:54:50Z
---

# library/bernstein_lagarias_1996_conjugacy_map

[[library/_index|..]]

[[library/bernstein_lagarias_1996_conjugacy_map/bernstein_lagarias_1996_conjugacy_map.pdf|bernstein_lagarias_1996_conjugacy_map.pdf]]: ...

***

## Source

[[library/bernstein_lagarias_1996_conjugacy_map/bernstein_lagarias_1996_conjugacy_map.pdf|bernstein_lagarias_1996_conjugacy_map.pdf]] is the canonical source.

The copy's URL and retrieval date were not recorded. Held as
[bernstein_lagarias_1996_conjugacy_map.pdf](bernstein_lagarias_1996_conjugacy_map.pdf):
329,231 bytes, SHA-256
`13b45ce8f71e107a60a5c2193ba6b781c753ffc701953d19f0dc440da934a525`. The file
is the authors' preprint dated 15 February 1996, not the journal edition,
and prints no notice; no publisher page applies, and the term is unstated.

## Digest and reading status

Daniel J. Bernstein and Jeffrey C. Lagarias, *The 3x+1 conjugacy map*,
Canad. J. Math. 48 (1996) 1154-1169 (author-hosted retypeset copy,
cr.yp.to/papers/3x1conjmap-19960215-retypeset20220326.pdf; 16 pp.).
The conjugacy Phi on Z_2 with Phi o S o Phi^{-1} = T (S the 2-adic
shift, T the shortcut map), studied through its induced permutations
Phi_n on Z/2^n: cycle structure of order 2^{n-4} for n >= 6, 1-cycle
counts, and the generalization to ax+b maps. Consumed at attribution
grade by [[theory/wall/adelic/L219_halo_law/_index|L219's halo law, which
credits the underlying isometry -- parity agreement equals 2-adic
proximity, T conjugate to the shift -- to Bernstein and Lagarias as
folklore and packages it as the law itself]];
[[theory/wall/adelic/L218_adelic_dichotomy_void/_index|L218's proof consumes
the isometry by name as its 2-adic pinning step]], and L220/L221
consume it mediated through L219's packaged form. The spine's
germ/channel frame (L27, L112) states the same 2-adic reading
unattributed. The defining conjugacy and isometry are also read in the
[[research/spine_potential/g1_tower_kill_l527/leads/phi_conjugacy_dictionary/_index|conjugacy
dictionary]] and consumed by
[[theory/g1_tower/L601_tape_infinitude_form/_index|L601]], with the scope
and reading grade recorded below. Distinguish this source from
[[library/bernstein_1994_noniterative_2adic/_index|Bernstein's 1994
non-iterative formulation]] when citing either result.

Read status: claims checked — the consumed statements are the conjugacy's defining displays (1.4) Phi(x) == x (mod 2), (1.5) Phi^{-1}(x) = sum_i (T^i(x) mod 2) 2^i, (1.6) the Phi expansion, and Appendix A's isometry (parity agreement equals 2-adic proximity; Cor. A.3 for uniqueness), read against the held retypeset PDF on L527's phi_conjugacy_dictionary lead -- which also records the paper's k == +-1 (mod 6) no-divergence equivalence and its "not related to the 3x+1 Conjecture" disclaimer -- and at (1.6)/Cor. A.3 by L563's published_rebase_imports route, author-recorded; consumed by L601 (TIF* as a slice of the Periodicity Conjecture's open half, via the lead's machine-checked identification nu(w) = Phi(w)) and at attribution grade by L219/L218, whose proofs re-derive the isometry self-contained rather than checking the paper's. Proofs not verified; the Phi_n cycle-structure theorems are not consumed.
