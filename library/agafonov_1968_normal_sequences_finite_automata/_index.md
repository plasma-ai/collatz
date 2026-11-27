---
name: agafonov_1968_normal_sequences_finite_automata
title: "Agafonov (1968): Normal sequences and finite automata"
desc: |
  Agafonov's two-page note in Dokl. Akad. Nauk SSSR 179 (1968), read in the
  Russian original: a normal binary sequence, in the note's sense of aligned
  blocks with Bernoulli-p frequencies, is a collective for the selection
  strategies computable by finite automata. The proof is only sketched, and
  the note states nothing on state frequencies. Claims checked; no proof to
  check.
tags: []
sources: []
license: reserved
created: 2026-11-25T21:34:55Z
updated: 2026-11-25T22:22:30Z
---

# Agafonov (1968): Normal sequences and finite automata

[[_index|..]]

***

## Source

В. Н. Агафонов (V. N. Agafonov), «Нормальные последовательности и конечные
автоматы» ("Normal sequences and finite automata"), *Doklady Akademii Nauk
SSSR* **179**:2 (1968), 255--256. The edition read is the Russian original,
on the page images of the scan that Math-Net.Ru distributes (record
<https://www.mathnet.ru/eng/dan33717>, file
`https://www.mathnet.ru/php/getFT.phtml?jrnid=dan&paperid=33717&what=fullt&option_lang=eng`,
271,226 bytes, two pages). The scan prints the journal head "Доклады Академии
наук СССР 1968. Том 179, № 2", the line "Представлено академиком П. С.
Новиковым 15 V 1967" (presented by Academician P. S. Novikov) and, at the end,
"Поступило 14 V 1967" (received). The English translation, *Soviet
Mathematics Doklady* 9 (1968), 324--325, as the reference lists of the carded
[[carton_2020_direct_proof_agafonov_theorem/_index|Carton (2020)]] and
[[carton_vandehey_2019_preservation_normality_non_oblivious_group_selection/_index|Carton–Vandehey (2019)]]
give it, was not read.

The scan prints no copyright or license line on either page, and the
Math-Net.Ru record (read 2026-11-25) shows no license term; the Math-Net.Ru
Terms of Use (https://www.mathnet.ru/php/agreement.phtml?option_lang=eng, read
2026-11-25) state that "All materials published on this website including
full-text articles, abstracts and author indexes are fully copyrighted by
Steklov Mathematical Institute, Russian Academy of Sciences, and/or by other
copyright holder" and that "Reproduction or republication of the materials
contained on Math-Net.Ru in any form requires written permission of the
copyright holder", naming no open license, every other right reserved. So the
term recorded is `reserved`. No file of this source is held: no license on
record permits its redistribution, and the card cites the edition it names
above.

## Digest

The note relates von Mises collectives to normal sequences through finite
automata. Its § 1 (p. 255) calls a predicate on finite binary words a
strategy; a strategy selects from $x_1x_2x_3\dots$ the terms $x_i$ at which it
takes the value 1 on the preceding prefix. A sequence is a collective with
respect to a set $F$ of strategies containing the constant strategy 1 when
every infinite subsequence that a strategy of $F$ selects has the same limiting
frequency of ones $p$, $0<p<1$. Its § 2 (p. 255) calls a binary sequence
normal when there is $p$, $0<p<1$, such that for every $n$ and every word
$a_1\dots a_n$ the relative frequency of that word among the aligned blocks
$x_1\dots x_n,\ x_{n+1}\dots x_{2n},\dots$ tends to $p^k(1-p)^{n-k}$, where
$k$ is the number of ones in the word. So the note's normality is aligned and
Bernoulli with parameter $p$; the fair case is $p=1/2$. Its § 3 (pp. 255--256)
recalls Postnikova's result (its reference 7) that normality is equivalent to
being a collective for the strategies that look at a fixed number $l$ of
preceding symbols, notes that such strategies are computed by finite automata
$\langle\{0,1\},Q,Q^*,\varphi,q\rangle$, and so that a collective for the
automaton-computable strategies is normal.

**Theorem** (p. 256), as printed: «Нормальная последовательность является
коллективом относительно множества стратегий, вычислимых на конечных
автоматах.» In the corpus's translation: a normal sequence is a collective
with respect to the set of strategies computable by finite automata. The note
states this as the converse of § 3, so that, with § 3, normality and being a
collective for these strategies coincide.

The proof is one paragraph (p. 256), which begins, as printed:
«Доказательство теоремы использует эргодическое свойство конечного автомата,
на вход которого поступает последовательность независимых случайных величин»,
in the corpus's translation "the proof of the theorem uses the ergodic
property of a finite automaton whose input is a sequence of independent random
variables". It then names a "non-decreasing measure" property (in the note's
quotation marks) of the map that a strategy defines on words: the set of words
of length $n\ge k$ from which a strategy selects words beginning with
$a_1\dots a_k$ has $p$-weight at most the $p$-weight $p^l(1-p)^{k-l}$ of
$a_1\dots a_k$, $l$ its number of ones. Nothing more of the proof is given,
and the note has no statement on how often an automaton visits its states.

## Reading status and use

**Read status: claims checked; the proof is only sketched in the note.** Both
pages were read on the page images, in Russian, and the theorem and the
definitions of §§ 1--2 were read clause by clause. The translations are the
corpus's own. The note is published, presented by P. S. Novikov, and its
author states the theorem there; the proof was not read in full in any source.
[[carton_2020_direct_proof_agafonov_theorem/_index|Carton (2020)]] says on its
p. 1 that the note "does not really include the proof" and gives a proof of
the theorem for regular oblivious prefix selection.

[[../wiki/theory/models_computation/guarded_mod8/L1235_large_order_finite_reader_normality/_index|L1235's
card]] names the note as the theorem of which Carton gives a proof, and records that it
states nothing on state frequencies; the card credits nothing to it and
consumes nothing from it.
