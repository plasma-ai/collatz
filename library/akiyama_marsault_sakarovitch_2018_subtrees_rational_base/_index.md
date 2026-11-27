---
name: akiyama_marsault_sakarovitch_2018_subtrees_rational_base
title: "Akiyama–Marsault–Sakarovitch (2018): rational-base representation subtrees"
desc: Bottom and span words in rational-base representation trees; a source for testing restricted-digit paths, with no Collatz application established.
tags: []
sources: []
license: reserved
created: 2026-10-26T10:52:40Z
updated: 2026-10-26T11:30:19Z
---

# Akiyama–Marsault–Sakarovitch (2018): rational-base representation subtrees

[[_index|..]]

***

Shigeki Akiyama, Victor Marsault and Jacques Sakarovitch,
*On subtrees of the representation tree in rational base numeration systems*,
*Discrete Mathematics & Theoretical Computer Science* 20 (2018), no. 1,
article 10, [DOI: 10.23638/DMTCS-20-1-10](https://doi.org/10.23638/DMTCS-20-1-10).
The identified edition is
[arXiv:1706.08266v3](https://arxiv.org/abs/1706.08266v3), revised 27 February
2018; the publisher's typesetting is not substituted for it.

**Terms.** The version's arXiv license record, inspected on 26 October 2026,
specifies the non-exclusive distribution license, with other rights reserved.
No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

**Read status.** Theorems I, II and 37, the span construction and Problem 71
were read for applicability; Theorem II was also checked
on the page 4 image. The full transducer and span proofs are not audited.
Local top/bottom identities were re-derived in the
[[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/rational_base_paths/sources|paired-path source comparison]].
Theorem I's successor transducer is infinite. Theorem II gives an interval
for the span closure when p<=2q-1, and a measure-zero Cantor set when
p>2q-1. Use the printed theorem; the arXiv abstract reverses these
inequalities. The application p=243, q=128 is in the interval regime.

**Prospective use.** The
[[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/paired_carry_relations/_index|paired-return recurrence]]
can be tested against this path language after its integer-state and digit
conventions are matched. Neither nonperiodicity nor a description of the set
of spans alone excludes a sparse path from one fixed positive integer.
No source theorem is adopted as a Collatz premise on this card.
