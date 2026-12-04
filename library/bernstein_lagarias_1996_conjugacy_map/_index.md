---
name: bernstein_lagarias_1996_conjugacy_map
title: "Bernstein–Lagarias (1996): The 3x+1 conjugacy map"
desc: |
  Bernstein-Lagarias (1996): the 3x+1 conjugacy map Phi with Phi o S o
  Phi^{-1} = T, studied through its induced permutations mod 2^n.
tags: []
sources: []
license: unstated
created: 2026-07-23T19:53:05Z
updated: 2026-10-28T21:56:20Z
---

# Bernstein–Lagarias (1996): The 3x+1 conjugacy map

[[_index|..]]

***

## Source

The copy's URL and retrieval date were not recorded. The copy read was
`bernstein_lagarias_1996_conjugacy_map.pdf`
(329,231 bytes). The file is the authors' preprint dated 15 February 1996, not
the journal edition, and prints no notice; no publisher page applies, and the
term is unstated.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Digest and reading status

Daniel J. Bernstein and Jeffrey C. Lagarias, *The 3x+1 conjugacy map*,
Canad. J. Math. 48 (1996) 1154-1169 (author-hosted retypeset copy,
cr.yp.to/papers/3x1conjmap-19960215-retypeset20220326.pdf; 16 pp.).
The conjugacy Phi on Z_2 with Phi o S o Phi^{-1} = T (S the 2-adic
shift, T the shortcut map), studied through its induced permutations
Phi_n on Z/2^n: cycle structure of order 2^{n-4} for n >= 6, 1-cycle
counts, and the generalization to ax+b maps. Consumed at attribution
grade by [[../wiki/theory/wall/adelic/L219_halo_law/_index|L219's halo law, which
attributes the underlying isometry -- parity agreement equals 2-adic
proximity, T conjugate to the shift -- to this paper's account (Phi
constructed several times, apparently first in Lagarias 1985, page 2;
the isometry from Corollary A.3) and packages it as the law itself]];
[[../wiki/theory/wall/adelic/L218_adelic_dichotomy_void/_index|L218's proof consumes
the isometry by name as its 2-adic pinning step]], and L220/L221
consume it mediated through L219's packaged form. The spine's
germ/channel frame (L27, L112) states the same 2-adic reading
unattributed. The defining conjugacy and isometry are also read in the
[[../wiki/research/spine_potential/g1_tower_kill_l527/leads/phi_conjugacy_dictionary/_index|conjugacy
dictionary]] and consumed by
[[../wiki/theory/g1_tower/L601_tape_infinitude_form/_index|L601]], with the scope
and reading grade recorded below. Distinguish this source from
[[bernstein_1994_noniterative_2adic/_index|Bernstein's 1994
non-iterative formulation]] when citing either result.

Read status: claims checked — the consumed statements are the conjugacy's
defining displays on page 2, (1.4) Phi(x) == x (mod 2), (1.5) Phi^{-1}(x) =
sum_i (T^i(x) mod 2) 2^i and (1.6) the Phi expansion Phi(x) = -sum_l 3^{-l}
2^{d_l} for x = sum_l 2^{d_l} with 0 <= d_1 < d_2 < ..., and Appendix A's
isometry, Corollary A.3 (page 13): a solenoidal bijection, a solenoidal
homeomorphism and a 2-adic isometry of Z_2 are the same maps, which with (1.5)
gives the reading that parity agreement equals 2-adic proximity (the uniqueness
of Phi is proved on page 2 from (1.3) with (1.4), not in Appendix A), read
against the retypeset PDF on L527's phi_conjugacy_dictionary lead -- which
also records the paper's k == +-1 (mod 6) no-divergence equivalence and its "not
related to the 3x+1 Conjecture" disclaimer, both on page 3 -- and at (1.6)/Cor.
A.3 by L563's published_rebase_imports route, author-recorded; consumed by L601
(TIF* as a slice of the Periodicity Conjecture's open half, via the lead's
machine-checked identification nu(w) = Phi(w)) and at attribution grade by
L219/L218, whose proofs re-derive the isometry self-contained rather than
checking the paper's. Proofs not verified; the Phi_n cycle-structure theorems
are not consumed.

[[../wiki/research/models_computation/nonlinear_divisibility_reserves/inverse_history/root_reserves|The guarded-reserve construction records the Periodicity Conjecture's conditional implication to three positive-integer block exclusions]].
It uses the page 3 conjecture statement and the parity convention (1.5),
and re-derives the required eventually-periodic-parity implication by
integer affine composition. It consumes none of the source's cycle-structure
theorems and obtains no quantitative stopping estimate from the conjecture.
