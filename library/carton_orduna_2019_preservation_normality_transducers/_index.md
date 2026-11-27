---
name: carton_orduna_2019_preservation_normality_transducers
title: "Carton–Orduna (2019): Preservation of normality by transducers"
desc: |
  Carton and Orduna (2019), unrefereed arXiv preprint read as v1: output
  frequencies of a strongly connected sequential transducer on normal input
  are given by a weighted automaton. Lemma 5, called Lemma 4.5 of Schnorr and
  Stimm (1972), states that a deterministic complete strongly connected
  automaton visits each state with its stationary frequency on a normal
  word; Lemma 6 gives each run of length k conditional frequency (#A)^(-k).
  Claims checked; proofs not verified.
tags: []
sources: []
license: reserved
created: 2026-11-25T21:34:55Z
updated: 2026-11-25T21:34:55Z
---

# Carton–Orduna (2019): Preservation of normality by transducers

[[_index|..]]

***

## Source

Olivier Carton and Elisa Orduna, *Preservation of normality by transducers*,
arXiv:1904.09133v1 (12 pp.). The first page's arXiv stamp reads
`arXiv:1904.09133v1 [cs.FL] 19 Apr 2019`, and the title page is dated October
31, 2018, so the copy read is arXiv's PDF of v1
(`https://arxiv.org/pdf/1904.09133v1`, 166,818 bytes). The arXiv record
(<https://arxiv.org/abs/1904.09133>, read 2026-11-25) shows v1 as the only
version, names arXiv's non-exclusive distribution license, every other right
reserved, and lists no journal reference. The paper is read here as an
unrefereed preprint.

No file of this source is held: no license on record permits its
redistribution, and the card cites the edition it names above.

## Digest

The paper's results are Theorem 1 (p. 4): for a strongly connected,
deterministic and complete transducer there is a weighted automaton, computable
in cubic time, that gives the frequency of every word in the output of a run on
any normal input; and Theorem 2 (p. 5): whether a deterministic complete
transducer preserves normality is decidable in cubic time. The corpus reads it
for Lemmas 5 and 6 (p. 6), which describe runs of an automaton on a normal
word.

A word over $A$ is normal when every word $w$ has frequency $(\#A)^{-|w|}$
(p. 2). For a deterministic, complete and strongly connected automaton the
paper forms the irreducible stochastic matrix with entries
$\#\{a: i\xrightarrow{a}j\}/\#A$ and its unique stationary law $\pi$ (p. 6).
The frequency $\mathrm{freq}(\rho,\gamma)$ of a finite run $\gamma$ in an
infinite run $\rho$ is defined as for words, with states read as runs of length
0. The conditional frequency of a run $\gamma$ whose first state is $p$ is
$\mathrm{freq}(\rho,\gamma)/\mathrm{freq}(\rho,p)$.

**Lemma 5** (p. 6), introduced as the lemma "which is Lemma 4.5 in [14]", its
reference to C. P. Schnorr and H. Stimm, *Endliche Automaten und
Zufallsfolgen*, Acta Informatica 1 (1972), 345--359; quoted: "Let
$\mathcal A$ be a deterministic and complete automaton which is strongly
connected and let $\rho$ be a run in $\mathcal A$ labeled by a normal word.
Then the frequency $\mathrm{freq}(\rho,q)$ is equal to $\pi_q$ for each state
$q$ where $\pi$ is the stationary distribution of the Markov chain associated
to $\mathcal A$." The paper gives no proof of its own. No aperiodicity is
assumed.

**Lemma 6** (p. 6), quoted: "Let $\mathcal A$ be a deterministic and complete
automaton which is strongly connected and let $\rho$ be a run in $\mathcal A$
labeled by a normal word. The conditional frequency of each run of length $k$
is $1/(\#A)^k$." Its proof (pp. 6--7) builds the snake automaton
$\mathcal A^n$, whose states are the runs $p*w$ of length $n$, with the
transitions $(p*bw)\xrightarrow{a}(q*wa)$ for $p\xrightarrow{b}q$; it calls the
stationary law $\xi_{p*w}=\pi_p/(\#A)^n$ "pure routine to check", and applies
Lemma 5 to $\mathcal A^n$. With Lemma 5, Lemma 6 gives the run that starts at
$p$ and reads a word $w$ of length $k$ the frequency $\pi_p(\#A)^{-k}$, the
frequency of the state $p$ followed by the next $k$ letters $w$ (the corpus's
reading, not independently reviewed). Lemma 4 (p. 5), which the paper calls
"Satz 2.5 in [14]", states that a run labeled by a normal word reaches a
recurrent strongly connected component.

## Reading status and use

**Read status: claims checked; proofs not verified.** Lemmas 5 and 6 were read
clause by clause on the page image of p. 6, with the definitions of pp. 2 and
6 and Lemma 4 on p. 5. Lemma 5 has no proof in the paper; the proof of Lemma 6
was read for its construction and not verified. Pages 1--7 and the reference
list (p. 12) were read; the algorithms and the proofs of Theorems 1 and 2
(pp. 7--11) were not. Schnorr and Stimm (1972), to which the paper attributes
Lemma 5 as their Lemma 4.5, was not read.

[[../wiki/theory/models_computation/guarded_mod8/L1235_large_order_finite_reader_normality/_index|L1235's
card]] credits Lemma 5 as the qualitative form of the state-frequency transfer
in Section 2 of its proof, and Lemma 6 for the resulting frequencies of a state
together with its forward window. The card consumes neither.
