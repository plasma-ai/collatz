---
name: research/models_computation/survival_sturmian_cocycle_l47/doors/hikawa_conventions/source_read
desc: |
  Exact Hikawa v2.1 landing-page identity and inspected result labels,
  with the PDF-level page check still open on the library card.
tags: []
sources: []
created: 2026-09-15T07:11:15Z
updated: 2026-09-15T07:11:15Z
---

# research/models_computation/survival_sturmian_cocycle_l47/doors/hikawa_conventions/source_read

***

## Identity and read depth

Kazunobu Hikawa, *Finite-Dimensional Combinatorial and Arithmetic Structures
of Parity Vectors for the Accelerated Collatz Map*, DOI
[10.13140/RG.2.2.29894.84804/1](https://doi.org/10.13140/RG.2.2.29894.84804/1).
The [primary author landing page](https://www.researchgate.net/publication/408442963_Finite-Dimensional_Combinatorial_and_Arithmetic_Structures_of_Parity_Vectors_for_the_Accelerated_Collatz_Map)
identifies v2.1 and the August 2, 2026 upload `Hikawa.pdf`; it separately lists
the July 22 upload. The [author bibliography](https://kanazawa-j.sakura.ne.jp/labo/laboratory/research-en.html)
lists the target separately from the September paper at DOI
10.13140/RG.2.2.24486.28480. The latter was not substituted.

**Incomplete source verification.** The landing page and its extracted text
were inspected; the bibliography says 34 pages, but extracted page markers
continue beyond 34. The PDF-level check is open, and the
[[../library/hikawa_2026_parity_vector_structures/_index|source card records why the exact pages could not be obtained here]].
The table records text locators, not image-checked citations.

| Text inspected | Content used for comparison |
| --- | --- |
| §2.1, (1)–(4); §3.1, (17)–(22) | Map, weight, strict prefixes, crossing sets |
| Lemmas 3.1–3.2; Theorem 3.3; Remark 3.4 | Crossing length, bijection, empty-word exception |
| §6, (40); Lemma 6.1 | Heights and distinct partial sums |
| Proposition 6.2 and proof | $\binom{k}{d}/k\le C(k,d)\le\binom{k-1}{d-1}$ for $d\le k<\lambda d$ |
| Theorem 6.3 and proof | $\log_2 B(d)=\gamma d+O(\log d)$ |
| Remark 6.5 | $\log_2 N(k)=kH(\beta)+O(\log k)$ |
| §§7.1–7.4, (42)–(43); Conjecture 7.1 | Normalizations; $B(d)=\Theta(d^{-3/2}2^{\gamma d})$ conjectured only |
| Appendix A.2, Listing 1 | Initial state and recurrence |

Other proofs, cited literature, numerical datasets, and implementation claims
were not verified. The [dictionary](./_index.md) and
[transfer derivations](weight_length_transfer.md) carry their own arguments.
