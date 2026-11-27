---
name: carton_2020_direct_proof_agafonov_theorem
title: "Carton (2020): A direct proof of Agafonov's theorem and an extension to shifts of finite type"
desc: |
  Carton (2020), unrefereed arXiv preprint read as v3: a direct proof that
  finite-state selection preserves normality. Lemma 6, whose idea it says is
  borrowed from Schnorr and Stimm (1972), and Corollary 7, which it says is
  borrowed from them, state that a deterministic strongly connected automaton
  visits each state with its stationary frequency on a normal sequence, the
  bad words counted over every start state; p. 10 gives the snake automaton
  and its stationary law. Claims checked; proofs not verified.
tags: []
sources: []
license: reserved
created: 2026-11-25T21:34:55Z
updated: 2026-11-25T22:22:30Z
---

# Carton (2020): A direct proof of Agafonov's theorem and an extension to shifts of finite type

[[_index|..]]

***

## Source

Olivier Carton, *A direct proof of Agafonov's theorem and an extension to
shifts of finite type*, arXiv:2005.00255v3 (19 pp.). The first page's arXiv
stamp reads `arXiv:2005.00255v3 [cs.FL] 13 May 2020`, and the title page is
dated May 14, 2020, so the copy read is arXiv's PDF of v3
(`https://arxiv.org/pdf/2005.00255v3`, 193,489 bytes). The arXiv record
(<https://arxiv.org/abs/2005.00255>, read 2026-11-25) names arXiv's
non-exclusive distribution license, every other right reserved; it titles the
paper "A direct proof of Agafonov's theorem and an extension to shift of
finite type", where the title page prints "shifts", and it lists no journal
reference. The paper is read here as an unrefereed preprint.

No file of this source is held: no license on record permits its
redistribution, and the card cites the edition it names above.

## Digest

The paper gives a proof of Agafonov's theorem (its Theorem 4, p. 7): if $x$ is normal
and $L$ is regular, the oblivious prefix selection $x\upharpoonright L$ is
normal. Section 5 extends the theorem to Markov measures. On p. 1 the paper
says that "Agafonov's publication [1] does not really include the proof"
([[agafonov_1968_normal_sequences_finite_automata/_index|Agafonov's note]])
and credits a proof to O'Connor (1988). The corpus reads it for three facts of
Section 4 about runs of an automaton on a normal sequence.

The setting is that of pp. 4--8. A sequence over a finite alphabet $A$ is
normal when every word $w$ has limiting frequency $(\#A)^{-|w|}$ (p. 4). An
automaton is a deterministic transducer with its outputs removed, a map
$\delta\colon Q\times A\to Q$ (p. 7). For a deterministic, complete and
strongly connected automaton, the matrix with entries
$\#\{a: i\xrightarrow{a}j\}/\#A$ is stochastic and irreducible, and its unique
stationary law $\pi$ is called the automaton's distribution (p. 8). No
aperiodicity is assumed anywhere in Section 4. The count $|p*w|_q$ is the
number of occurrences of the state $q$ in the run that starts at $p$ and reads
$w$.

**Lemma 6** (p. 8). The paper says that "the idea of the following lemma is
borrowed from [16]", its reference to C. P. Schnorr and H. Stimm, *Endliche
Automaten und Zufallsfolgen*, Acta Informatica 1 (1972), 345--359. For a
strongly connected, deterministic and complete automaton with distribution
$\pi$, and for all $\varepsilon,\delta>0$, there is an integer $N$ such that
for every $n>N$ the lemma states (quoted)
"$\#\{w\in A^n : \exists p,q\in Q\ \ \bigl||p*w|_q/n-\pi_q\bigr|>\delta\}
<\varepsilon(\#A)^n$". A word counts as bad when some start state gives some
state a frequency more than $\delta$ from $\pi_q$, so the bound holds for every
start state at once. Its proof is one sentence, "a mere application of the
ergodic theorem for Markov chains [6, Thm 4.1]", [6] being Brémaud's textbook
*Markov Chains* (2008); $N$ is not made explicit.

**Corollary 7** (p. 9), which the paper says is "also borrowed from [16]",
quoted: "Let $\mathcal A$ be a deterministic and strongly connected automaton
and let $\pi$ its distribution. Let $\rho$ the run of $\mathcal A$ on a normal
sequence $x$. Then for each state $q$
$\lim_{n\to\infty}|\rho[1{:}n]|_q/n=\pi_q$." Its proof cuts $x$ into aligned
blocks of length $k$, takes their frequencies from Theorem 4 of Álvarez and
Carton (arXiv:1807.07208, not read), and bounds the visits in each block from
below by $\min_{p\in Q}|p*w|_q$, the minimum over start states, using Lemma 6
on the blocks outside the bad set. The proof prints the size of the bad set
$B\subseteq A^k$ as $\varepsilon(\#A)^n$, which the corpus reads as a misprint
for the $\varepsilon(\#A)^k$ that Lemma 6 gives. Lemma 8 (p. 9), which the
paper calls "Satz 2.5 in [16]", states that a run on a normal sequence reaches
a recurrent strongly connected component.

**The snake automaton** (p. 10). For an automaton $\mathcal A$ with state set
$Q$, $\mathcal A^n$ has the states $p*w$ with $p\in Q$ and $w\in A^n$, and the
transitions $(p*bw)\xrightarrow{a}(q*wa)$ for each transition
$p\xrightarrow{b}q$ of $\mathcal A$, with $a,b\in A$ and $w\in A^{n-1}$. Its
state at a time is the state of $\mathcal A$ together with the next $n$
letters. The paper states, quoted: "It is pure routine to check that the
distribution $\xi$ of $\mathcal A^n$ is given by $\xi_{p*w}=\pi_p/(\#A)^n$ for
each state $p$ and each word $w$ of length $n$." The proof of Theorem 4
(pp. 10--11) applies Corollary 7 to $\mathcal A^n$. Page 10 does not check
that $\mathcal A^n$ is strongly connected, which Corollary 7 needs.

## Reading status and use

**Read status: claims checked; proofs not verified.** Lemma 6, Corollary 7,
Lemma 8 and the construction of p. 10 with its stationary law were read clause
by clause on the page images of pp. 8--10 of v3. The proof of Corollary 7 was
read for where the minimum over start states enters, and no step of it was
verified. Pages 1--11 (Sections 1--4 and the opening of Section 5), the
conclusion (p. 17) and the reference list (pp. 18--19) were read; the rest of
Section 5 (pp. 11--17) was not. Schnorr and Stimm (1972), to which the paper
attributes the idea of Lemma 6 and the statement of Corollary 7, was not read,
nor was Brémaud's textbook.

[[../wiki/theory/models_computation/guarded_mod8/L1235_large_order_finite_reader_normality/_index|L1235's
card]] credits Corollary 7 as the qualitative form of the finite-state transfer
in Section 2 of its proof, Lemma 6 for its maximum over start states, and the
automaton of p. 10, with its stationary law, as its enlarged reader. The card
consumes none of them. It also says that the finite bound of its display (3)
has the form of the proof of Corollary 7, with cyclic windows for the aligned
blocks and a mean over start states for the count of bad words, and follows
from that proof once Lemma 6 is made explicit (the corpus's reading, not
independently reviewed). What the card lists as the corpus's own was not
found here: the explicit form of Lemma 6, which the paper leaves with a
threshold $N$ that is not explicit, with the rate it gives; the reset-word
step; and the wall application.
