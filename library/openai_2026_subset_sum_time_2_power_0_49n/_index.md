---
name: openai_2026_subset_sum_time_2_power_0_49n
title: "OpenAI (2026): Subset Sum in Time $O(2^{0.49n})$"
desc: |
  A uniform randomized classical algorithm deciding worst-case Subset Sum
  with error at most 1/3 in at most C_c 2^(0.49 n) word operations on every
  execution, for n integers and a target of bit length at most n^c on a word
  RAM with word length about 4(n + b + log n): a fixed reduction of the
  exponential rate below the 2^(n/2) meet-in-the-middle scale, decision only.
  Unrefereed release preprint; claims checked in the PDF, proofs not verified.
tags: []
sources: []
license: Apache-2.0
created: 2026-10-06T23:54:31Z
updated: 2026-10-07T09:05:30Z
---

# OpenAI (2026): Subset Sum in Time $O(2^{0.49n})$

[[_index|..]]

[[openai_2026_subset_sum_time_2_power_0_49n/openai_2026_subset_sum_time_2_power_0_49n.pdf|openai_2026_subset_sum_time_2_power_0_49n.pdf]]: ...

***

OpenAI, *Subset Sum in Time $O(2^{0.49n})$*, OpenAI Math Release preprint,
October 4, 2026. Released under the Apache License 2.0 at
<https://github.com/openai/math> (revision adc7f1241), folder
`preprints/Subset-Sum-in-Time-2-power-0-49n-October-4-2026`; the held PDF,
`subset-sum.pdf` in the release, is retained as
[openai_2026_subset_sum_time_2_power_0_49n.pdf](openai_2026_subset_sum_time_2_power_0_49n.pdf),
and the release's TeX bundle sits beside it as the
`.tex/openai_2026_subset_sum_time_2_power_0_49n/` sidecar. The term was read in
the release's root LICENSE file (Apache License 2.0) on 2026-10-06; the PDF
prints no license notice; the PDF and the TeX bundle were copied on 2026-10-06
from the release at that revision.

```bibtex
@misc{OAI:Subset-Sum-in-Time-2-power-0-49n-October-4-2026,
  author = {{OpenAI}},
  title = {{Subset Sum in Time $O(2^{0.49n})$}},
  howpublished = {OpenAI Math Release preprint
                  \href{https://github.com/openai/math/blob/main/preprints/Subset-Sum-in-Time-2-power-0-49n-October-4-2026/subset-sum.pdf}{OAI:Subset-Sum-in-Time-2-power-0-49n-October-4-2026}},
  year = {2026}
}
```

## Digest and reading status

The held copy has 33 letter-size pages, 530,957 bytes. The statements
recorded here were read in the PDF's text layer, Theorem 1.1 was confirmed on
the page image of page 2, and the converter's reading copy of that day, a
rendering of the page images, was checked against them on 2026-10-07
(Theorem 1.1, the word-RAM model, Proposition 2.4 and the success bound); the
copy beside the PDF was then reseeded from the TeX source (its record notes
two preamble includes the renderer could not load) and is not re-checked, the
PDF being canonical.

Problem and model (Sections 1 and 1.1, pages 1-2). An instance is n >= 2
positive integers a_1, ..., a_n and a nonnegative target t, repeated integers
and the empty subset allowed; the question is whether some subset sums to t.
With b the largest bit length among t and the a_i, the machine is a word RAM
with word length w = ceiling(4(n + b + log_2(n+2))), unit-cost word operations
including multiplication, division with remainder and shifts, a fresh uniform
w-bit random word costing one operation, one-way randomness, and no advice,
external tables or separate workspace bound; the program is one finite program
for all n and b.

Theorem 1.1 (page 2). There is a uniform randomized classical algorithm that,
on every input with n >= 2, halts on every execution and outputs the correct
answer with probability at least 2/3; for every fixed positive integer c there
are constants C_c > 0 and N_c >= 2 such that every input with n >= N_c and
b <= n^c is processed in at most C_c 2^(0.49 n) word operations on every
outcome of the random choices, the program not depending on c. The
intermediate bound is 2^(0.489995 n) poly(n + b + 2), and the exponent slack
absorbs the polynomial factor separately for each c; the success probability
proved is 5/6 (page 26). The algorithm decides; it returns no witness subset.

Method (Sections 2-6). Random tie-breaking weights and the isolation lemma
reduce the question to whether some transformed exact bin holds exactly one
subset (Section 2.1, page 4). Proposition 2.4 (page 6) is an exact capped
meet-in-the-middle search over the distinct subset sums of a random half
split, each sorted list capped at 2^(ceiling(0.489985 n)) entries: it returns
a correct decision or Continue, in at most 2^(0.489985 n) poly(n + b + 2)
operations on every execution, and it decides with probability 1 - O(1/n)
when the expected deficiency of a uniform half exceeds 0.01004 n. In the
complementary regime a random large prime P and random phases turn each bin
into a complex checksum: Theorem 4.1 (Section 4) estimates the modular
checksum to small absolute error by sampling filtered digit pairs of the
Fourier frequencies, Theorem 5.1 (Section 5) lists every modular alias (a
subset whose sum matches the target modulo P but not over the integers)
through two-record representations, and Section 6 subtracts the alias phases
from the estimate, compares the modulus with 1/2, and supplies finite dyadic
arithmetic and capped samplers so that the bound holds on every execution.
Below a fixed cutoff in n, or when the bit-length guard fails, the algorithm
runs exact meet-in-the-middle on the original instance (Section 6.1, page 23).

What the paper does not claim. The exponent 0.49 is a worst-case decision
bound in n: the algorithm is not an optimization or successor procedure, it
certifies nothing on a single run, and it says nothing about ternary or other
subset-balancing problems, which it names only as related work in which
Randolph and Węgrzycki obtain savings for several coefficient sets "though not
for ordinary Subset Sum" (page 2). The paper mentions no Lean formalization,
and the release's Lean catalog lists none for it. The release README warns
that unformalized results "could have issues".

**Read status: claims checked** for the model of Section 1.1 and Theorem 1.1
(page 2, on the page image) and for Proposition 2.4 (page 6), read clause by
clause in the text layer. The proof of Theorem 1.1 in Section 6.3 (pages
26-27) and the assembly of Section 6.1 (page 23) were read in the text layer,
not verified. Theorems 4.1 and 5.1 are cited from their headings and were not
read clause by clause; pages 7-22 and 28-33 were not read. No proof is
verified here.

A correction dated 2026-10-07 conditioned the Bears-on note below on the
preprint's claim, which an earlier wording had stated as a fact.

**Bears on.** A qualifying note, not a consumption, for the cycle front's
exact meet-in-the-middle searches:
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/leads/carry_spectrum_gap_instrument/_index|the carry-spectrum instrument's half-spectrum rung, which prices exact oriented successor queries at rate A/2]],
[[../wiki/research/g0_cycles/achievable_set_parametrization_l120/doors/mitm_many_move_hunt/_index|the many-move hunt door, which calls 3^(|T|/2) the honest cost of its ternary window optimization]],
and
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/_index|the order-carrier route's exhaustive zero-hit censuses and defect spectra]].
The note is that, if the preprint's claim holds, the 2^(n/2) rate is not a
lower bound for randomized bounded-error subset-sum decision on polynomial-bit
inputs. Those searches need certified exhaustion, exact successor or optimum
queries and ternary balancing forms, none of which a bounded-error decision
procedure supplies, so their recorded costs and walls stand. The
[[collatz_computation|computation shelf]] lists this card.
