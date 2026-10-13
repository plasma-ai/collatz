---
name: barina_2025_improved_verification_limit
title: "Barina (2025): improved verification limit"
desc: |
  Published computational coverage below 2^71, with algorithms and distributed task accounting.
tags: []
sources: []
license: CC-BY-4.0
created: 2026-09-05T00:00:00Z
updated: 2026-10-05T06:03:24Z
---

# Barina (2025): improved verification limit

[[_index|..]]

[[barina_2025_improved_verification_limit/barina_2025_improved_verification_limit.pdf|barina_2025_improved_verification_limit.pdf]]: ...

[[barina_2025_improved_verification_limit/section_6|section_6]]: The 2025 article reports convergence for every positive start below 2^71; no computation rerun.

***

David Barina, *Improved verification limit for the convergence of the Collatz conjecture*, The Journal of Supercomputing **81**, article 810 (2025), 14 pages. DOI: [10.1007/s11227-025-07337-0](https://doi.org/10.1007/s11227-025-07337-0). Accepted April 21, 2025; published May 2, 2025. The inspected edition is the publisher article, not a changing project dashboard.

**Read status: claims checked** for the finite convergence statement in Section 6 and the dated bound in Table 10. Algorithms, task accounting, hardware reliability, and the underlying computations have not been independently verified or rerun here.

The paper documents a distributed exhaustive search, accelerating elementary descent tests with congruence sieves and CPU/GPU implementations. Its durable numerical import is [[barina_2025_improved_verification_limit/section_6|Section 6's coverage below 2^71]], reached on January 15, 2025. That finite result supplies a published baseline for searches and arguments that explicitly consume a verified starting interval. Performance comparisons describe particular implementations and hardware; they are not complexity theorems. Path-record observations and stochastic predictions remain separate from the coverage statement.

The mathematical limitation is decisive: a finite initial interval leaves all larger starts unresolved. This source also does not supply a new corpus audit of the search or justify a cycle bound without the separate argument connecting coverage to that bound. Its date must remain attached when compared with later computations. The project's own page (https://pcbarina.fit.vutbr.cz/), read 2026-10-13, reported convergence verified for all numbers below 2075 · 2^60, slightly above 2^71, which is 2048 · 2^60. That is a live dashboard reading, not a publication, and the card's import stays the published bound of Section 6.

The unchanged [publisher PDF](barina_2025_improved_verification_limit.pdf) is redistributed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), expressly stated in the article's Open Access notice. Original author and publisher attribution are retained.

The copy's URL and retrieval date were not recorded. Held as [barina_2025_improved_verification_limit.pdf](barina_2025_improved_verification_limit.pdf): 862,781 bytes.
